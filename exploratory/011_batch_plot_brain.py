"""011_batch_plot_brain.py - Batch plot all epochs using Simple-Brain-Plot Python port."""

import time
import sys
import os
import xml.etree.ElementTree as ET
import numpy as np
import pandas as pd
from pathlib import Path
from matplotlib.colors import LinearSegmentedColormap
from matplotlib import cm

print("=" * 60)
print("Batch Plotting All Epochs - Simple-Brain-Plot Python Port")
print("=" * 60)

# Create output directory
output_dir = Path('exploratory/011_brain_plots_batch')
output_dir.mkdir(exist_ok=True)
print(f"\nOutput directory: {output_dir}")

# Load all data
print("\n[1/4] Loading alpha power data...")
start_time = time.time()

try:
    import polars as pl
    alpha_df = pl.read_parquet('exploratory/008_alpha_relative_power.parquet')
    epochs = sorted(alpha_df['epoch'].unique().to_list())
    print(f"✓ Found {len(epochs)} epochs")
except:
    alpha_df = pd.read_parquet('exploratory/008_alpha_relative_power.parquet')
    epochs = sorted(alpha_df['epoch'].unique().tolist())
    print(f"✓ Found {len(epochs)} epochs")

load_time = time.time() - start_time
print(f"✓ Data loaded in {load_time:.3f}s")

# Load SVG template once
print("\n[2/4] Loading SVG template...")
template_start = time.time()

atlas = 'aparc'
template_path = Path('exploratory/simple_brain_plot/atlases') / f'{atlas}_template.svg'

if not template_path.exists():
    print(f"✗ Template not found: {template_path}")
    sys.exit(1)

# Parse template once
tree_template = ET.parse(template_path)
root_template = tree_template.getroot()
ns = {'svg': 'http://www.w3.org/2000/svg'}

template_time = time.time() - template_start
print(f"✓ Template loaded in {template_time:.3f}s")

# Create colormap once
print("\n[3/4] Creating colormap...")
cmap_start = time.time()

try:
    matplotlib_cmap = cm.get_cmap('YlOrRd', 256)
except:
    matplotlib_cmap = cm.colormaps['YlOrRd'].resampled(256)
cmap_colors = matplotlib_cmap(np.linspace(0, 1, 256))[:, :3]  # RGB only
n_color = len(cmap_colors)

cmap_time = time.time() - cmap_start
print(f"✓ Colormap created in {cmap_time:.3f}s")

# Process each epoch
print(f"\n[4/4] Processing {len(epochs)} epochs...")
batch_start = time.time()

times_per_epoch = []

for epoch_num in epochs:
    epoch_start = time.time()
    
    # Get epoch data
    try:
        epoch_data = alpha_df.filter(pl.col('epoch') == epoch_num)
        epoch_dict = epoch_data.to_dict(as_series=False)
        ch_names = epoch_dict['channel_name']
        alpha_vals = epoch_dict['alpha_relative_power']
    except:
        epoch_data = alpha_df[alpha_df['epoch'] == epoch_num]
        ch_names = epoch_data['channel_name'].values
        alpha_vals = epoch_data['alpha_relative_power'].values
    
    channel_to_alpha = dict(zip(ch_names, alpha_vals))
    
    # Prepare regions and values
    regions = []
    values = []
    
    for ch_name, alpha_val in channel_to_alpha.items():
        if ch_name.endswith('-lh'):
            region_base = ch_name.replace('-lh', '')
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
    
    # Normalize values and map to colors
    values_min = values.min()
    values_max = values.max()
    values_clipped = np.clip(values, values_min, values_max)
    
    if values_max > values_min:
        values_norm = (values_clipped - values_min) / (values_max - values_min)
    else:
        values_norm = np.zeros_like(values_clipped)
    
    values_color_idx = (values_norm * (n_color - 1)).astype(int)
    values_color_idx = np.clip(values_color_idx, 0, n_color - 1)
    coloring_rgb = cmap_colors[values_color_idx]
    
    # Convert to hex
    coloring_hex = []
    for rgb in coloring_rgb:
        r, g, b = rgb
        hex_color = f"#{int(r*255):02x}{int(g*255):02x}{int(b*255):02x}"
        coloring_hex.append(hex_color)
    
    region_to_color = dict(zip(regions, coloring_hex))
    
    # Create new tree from template
    tree = ET.parse(template_path)
    root = tree.getroot()
    
    # Update path colors
    paths_updated = 0
    for path in root.findall('.//svg:path', ns):
        path_id = path.get('id', '')
        if path_id:
            for region_name in regions:
                if path_id.startswith(region_name):
                    path.set('fill', region_to_color[region_name])
                    paths_updated += 1
                    break
    
    # Update SVG dimensions (scaling)
    scaling = 0.1
    root.set('height', f'{scaling * 1756}mm')
    root.set('width', f'{scaling * 4224.5}mm')
    
    # Save SVG
    output_path = output_dir / f'epoch_{epoch_num:03d}.svg'
    tree.write(output_path, encoding='utf-8', xml_declaration=True)
    
    epoch_time = time.time() - epoch_start
    times_per_epoch.append(epoch_time)
    
    if (epoch_num + 1) % 10 == 0 or epoch_num == epochs[-1]:
        print(f"  ✓ Epoch {epoch_num:3d}: {epoch_time:.3f}s ({paths_updated} paths)")

batch_time = time.time() - batch_start
total_time = time.time() - start_time

# Statistics
print("\n" + "=" * 60)
print("BATCH PROCESSING SUMMARY")
print("=" * 60)
print(f"Total epochs processed: {len(epochs)}")
print(f"Output directory: {output_dir}")
print(f"\nTiming:")
print(f"  - Data loading: {load_time:.3f}s")
print(f"  - Template loading: {template_time:.3f}s")
print(f"  - Colormap creation: {cmap_time:.3f}s")
print(f"  - Batch processing: {batch_time:.3f}s")
print(f"  - Total time: {total_time:.3f}s")
print(f"\nPer-epoch statistics:")
print(f"  - Average: {np.mean(times_per_epoch):.3f}s")
print(f"  - Median: {np.median(times_per_epoch):.3f}s")
print(f"  - Min: {np.min(times_per_epoch):.3f}s")
print(f"  - Max: {np.max(times_per_epoch):.3f}s")
print(f"\nThroughput:")
print(f"  - Epochs per second: {len(epochs) / batch_time:.1f}")
print(f"  - Time per epoch: {batch_time / len(epochs):.3f}s")
print(f"\nComparison with nilearn:")
print(f"  - nilearn estimate: {len(epochs) * 60:.0f}s ({len(epochs) * 60 / 60:.1f} minutes)")
print(f"  - Simple-Brain-Plot: {total_time:.3f}s ({total_time / 60:.2f} minutes)")
print(f"  - Speedup: ~{len(epochs) * 60 / total_time:.0f}x faster!")
print(f"\n✓ Batch processing complete!")
print(f"  All {len(epochs)} SVG files saved to: {output_dir}")
