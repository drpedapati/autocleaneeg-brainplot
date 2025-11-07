"""011_plot_brain.py - Python port of Simple-Brain-Plot plotBrain function."""

import time
import sys
import os
import xml.etree.ElementTree as ET
import numpy as np
import pandas as pd
from pathlib import Path
from matplotlib.colors import LinearSegmentedColormap
from matplotlib import cm
from PIL import Image

# Get epoch number from command line or use default
epoch_num = int(sys.argv[1]) if len(sys.argv) > 1 else 0

print(f"Python port of Simple-Brain-Plot - Plotting epoch {epoch_num}")
print("=" * 60)

# Load data
print("\n[1/5] Loading alpha power data...")
start_time = time.time()

try:
    import polars as pl
    alpha_df = pl.read_parquet('exploratory/008_alpha_relative_power.parquet')
    epoch_data = alpha_df.filter(pl.col('epoch') == epoch_num)
    if len(epoch_data) == 0:
        epoch_data = alpha_df.filter(pl.col('epoch') == 0)
        epoch_num = 0
    epoch_dict = epoch_data.to_dict(as_series=False)
    ch_names = epoch_dict['channel_name']
    alpha_vals = epoch_dict['alpha_relative_power']
except:
    alpha_df = pd.read_parquet('exploratory/008_alpha_relative_power.parquet')
    epoch_data = alpha_df[alpha_df['epoch'] == epoch_num]
    if len(epoch_data) == 0:
        epoch_data = alpha_df[alpha_df['epoch'] == 0]
        epoch_num = 0
    ch_names = epoch_data['channel_name'].values
    alpha_vals = epoch_data['alpha_relative_power'].values

channel_to_alpha = dict(zip(ch_names, alpha_vals))
print(f"✓ Loaded {len(channel_to_alpha)} regions in {time.time() - start_time:.3f}s")

# Prepare regions and values for plotting
print("\n[2/5] Preparing region mapping...")
prep_start = time.time()

# Load DK atlas reference
dk_ref = pd.read_csv('exploratory/006_dk_atlas_reference.csv')

# Create region names list (matching MATLAB format)
# MATLAB uses format like "ctx-lh-{region_name}_{number}" in SVG
# We need to map our channel names to this format
regions = []
values = []

for ch_name, alpha_val in channel_to_alpha.items():
    # Extract region name from channel (e.g., "bankssts-lh" -> "bankssts")
    if ch_name.endswith('-lh'):
        region_base = ch_name.replace('-lh', '')
        # MATLAB adds underscore for aparc atlas
        region_name = f"ctx-lh-{region_base}_"
    elif ch_name.endswith('-rh'):
        region_base = ch_name.replace('-rh', '')
        region_name = f"ctx-rh-{region_base}_"
    else:
        continue
    
    regions.append(region_name)
    values.append(float(alpha_val))

regions = np.array(regions)
values = np.array(values)

print(f"✓ Prepared {len(regions)} regions in {time.time() - prep_start:.3f}s")
print(f"  Alpha range: [{values.min():.3f}, {values.max():.3f}]")

# Create colormap (YlOrRd similar to nilearn)
print("\n[3/5] Creating colormap...")
cmap_start = time.time()

# Use matplotlib colormap
try:
    matplotlib_cmap = cm.get_cmap('YlOrRd', 256)
except:
    matplotlib_cmap = cm.colormaps['YlOrRd'].resampled(256)
cmap_colors = matplotlib_cmap(np.linspace(0, 1, 256))[:, :3]  # RGB only

cmap_time = time.time() - cmap_start
print(f"✓ Colormap created in {cmap_time:.3f}s")

# Normalize values and map to colors
print("\n[4/5] Mapping values to colors...")
map_start = time.time()

values_min = values.min()
values_max = values.max()

# Clip values
values_clipped = np.clip(values, values_min, values_max)

# Normalize to [0, 1]
if values_max > values_min:
    values_norm = (values_clipped - values_min) / (values_max - values_min)
else:
    values_norm = np.zeros_like(values_clipped)

# Map to colormap indices (0 to n_color-1)
n_color = len(cmap_colors)
values_color_idx = (values_norm * (n_color - 1)).astype(int)
values_color_idx = np.clip(values_color_idx, 0, n_color - 1)

# Get RGB colors
coloring_rgb = cmap_colors[values_color_idx]

# Convert to hex
coloring_hex = []
for rgb in coloring_rgb:
    r, g, b = rgb
    hex_color = f"#{int(r*255):02x}{int(g*255):02x}{int(b*255):02x}"
    coloring_hex.append(hex_color)

# Create mapping: region_name -> hex_color
region_to_color = dict(zip(regions, coloring_hex))

print(f"✓ Mapped {len(region_to_color)} regions to colors in {time.time() - map_start:.3f}s")

# Load and modify SVG
print("\n[5/5] Creating SVG visualization...")
svg_start = time.time()

# Path to SVG template
atlas = 'aparc'
template_path = Path('exploratory/simple_brain_plot/atlases') / f'{atlas}_template.svg'
output_path = f'exploratory/011_brain_plot_epoch_{epoch_num:03d}.svg'

if not template_path.exists():
    print(f"✗ Template not found: {template_path}")
    sys.exit(1)

# Parse SVG
tree = ET.parse(template_path)
root = tree.getroot()

# Define namespace
ns = {'svg': 'http://www.w3.org/2000/svg'}

# Find all path elements and update fill colors
paths_updated = 0
for path in root.findall('.//svg:path', ns):
    path_id = path.get('id', '')
    if path_id:
        # Check if this path ID matches any of our regions
        # SVG IDs are like "ctx-lh-bankssts_24 " (note trailing space)
        # Our regions are like "ctx-lh-bankssts_"
        for region_name in regions:
            if path_id.startswith(region_name):
                # Update fill color
                path.set('fill', region_to_color[region_name])
                paths_updated += 1
                break

print(f"✓ Updated {paths_updated} path elements")

# Update SVG dimensions (scaling)
scaling = 0.1
root.set('height', f'{scaling * 1756}mm')
root.set('width', f'{scaling * 4224.5}mm')

# Save SVG
tree.write(output_path, encoding='utf-8', xml_declaration=True)
print(f"✓ Saved SVG: {output_path}")

svg_time = time.time() - svg_start
total_time = time.time() - start_time

# Calculate individual timings
data_time = prep_start - start_time
prep_time = cmap_start - prep_start
map_time = svg_start - map_start

print("\n" + "=" * 60)
print("SUMMARY")
print("=" * 60)
print(f"Total time: {total_time:.3f}s")
print(f"  - Data loading: {data_time:.3f}s")
print(f"  - Preparation: {prep_time:.3f}s")
print(f"  - Color mapping: {map_time:.3f}s")
print(f"  - SVG creation: {svg_time:.3f}s")
print(f"\n✓ Python port successful!")
print(f"  Output: {output_path}")
print(f"  Format: SVG (vector graphics)")
print(f"  Speed: {total_time:.3f}s (vs nilearn ~60-67s)")
print(f"  Speedup: ~{60/total_time:.0f}x faster!")
