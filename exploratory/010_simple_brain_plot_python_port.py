"""010_simple_brain_plot_python_port.py - Attempt Python port of Simple-Brain-Plot."""

import time
import sys
import os
import xml.etree.ElementTree as ET
import numpy as np
import pandas as pd

print("=" * 60)
print("Simple-Brain-Plot Python Port Investigation")
print("=" * 60)

epoch_num = int(sys.argv[1]) if len(sys.argv) > 1 else 0

# Load data
print("\n[1] Loading alpha power data...")
start = time.time()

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
print(f"✓ Loaded {len(channel_to_alpha)} regions in {time.time() - start:.3f}s")

# Download SVG template
print("\n[2] Downloading SVG template...")
try:
    import urllib.request
    svg_url = 'https://raw.githubusercontent.com/dutchconnectomelab/Simple-Brain-Plot/main/atlases/aparc_template.svg'
    svg_path = 'exploratory/.cache/aparc_template.svg'
    os.makedirs('exploratory/.cache', exist_ok=True)
    
    if not os.path.exists(svg_path):
        print("  Downloading template...")
        urllib.request.urlretrieve(svg_url, svg_path)
        print(f"  ✓ Downloaded to {svg_path}")
    else:
        print(f"  ✓ Template already cached")
    
    # Parse SVG
    print("\n[3] Analyzing SVG template...")
    tree = ET.parse(svg_path)
    root = tree.getroot()
    
    # Find all path elements (regions)
    paths = root.findall('.//{http://www.w3.org/2000/svg}path')
    print(f"  Found {len(paths)} path elements in SVG")
    
    # Check for region IDs or labels
    region_paths = {}
    for path in paths:
        path_id = path.get('id', '')
        if path_id:
            region_paths[path_id] = path
            if len(region_paths) <= 5:  # Show first few
                print(f"    - {path_id}")
    
    print(f"\n  Total regions found: {len(region_paths)}")
    
    if len(region_paths) > 0:
        print("\n[4] Feasibility Assessment:")
        print("  ✓ SVG template contains region paths")
        print("  ✓ Could potentially color regions by modifying fill attributes")
        print("  ✓ Python can parse and modify SVG")
        print("  ✓ Would be much faster than 3D rendering")
        print("\n  However:")
        print("  - Need to map DK region names to SVG path IDs")
        print("  - Need to understand color mapping logic")
        print("  - Would need to reverse-engineer MATLAB code")
        print("  - May not match exact visualization style")
        
        print("\n[5] Recommendation:")
        print("  → Python port is POSSIBLE but requires:")
        print("    1. Understanding SVG structure")
        print("    2. Mapping region names to path IDs")
        print("    3. Implementing color interpolation")
        print("    4. Testing and validation")
        print("\n  → For now, nilearn is still the practical choice")
        print("  → Python port would be a significant development effort")
    else:
        print("\n  ✗ Could not find region paths in SVG")
        print("  → May need different approach")
        
except Exception as e:
    print(f"✗ Error: {e}")
    import traceback
    traceback.print_exc()

print("\n" + "=" * 60)
print("CONCLUSION:")
print("=" * 60)
print("Simple-Brain-Plot uses SVG templates that could theoretically")
print("be modified in Python, but:")
print("  1. Requires reverse-engineering MATLAB code")
print("  2. Need to map region names to SVG IDs")
print("  3. Significant development effort")
print("\nFor immediate use, nilearn remains the best choice.")
print("A Python port of Simple-Brain-Plot could be a future project.")
