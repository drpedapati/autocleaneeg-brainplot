"""010_mne_brain_comparison.py - Compare MNE Brain vs nilearn for DK atlas visualization."""

import time
import numpy as np
import pandas as pd
import os
import sys
from nibabel.freesurfer import read_annot
import mne

# Get epoch number
epoch_num = int(sys.argv[1]) if len(sys.argv) > 1 else 0

print("Comparing MNE Brain vs nilearn for DK atlas visualization...")
print("=" * 60)

# Load data
print("\n[1/4] Loading data...")
start_time = time.time()

# Load alpha power data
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

# Create region-to-alpha mapping
region_to_alpha_lh = {}
region_to_alpha_rh = {}
for ch_name, alpha_val in zip(ch_names, alpha_vals):
    if ch_name.endswith('-lh'):
        region_to_alpha_lh[ch_name.replace('-lh', '')] = float(alpha_val)
    elif ch_name.endswith('-rh'):
        region_to_alpha_rh[ch_name.replace('-rh', '')] = float(alpha_val)

print(f"✓ Loaded data for epoch {epoch_num}")

# Load annotations
print("\n[2/4] Loading DK annotations...")
fs_dir = os.path.join(mne.datasets.sample.data_path(), 'subjects', 'fsaverage')
annot_lh_path = os.path.join(fs_dir, 'label', 'lh.aparc.annot')
annot_rh_path = os.path.join(fs_dir, 'label', 'rh.aparc.annot')

annot_lh = read_annot(annot_lh_path)
annot_rh = read_annot(annot_rh_path)
vertex_labels_lh, ctab_lh, region_names_lh = annot_lh
vertex_labels_rh, ctab_rh, region_names_rh = annot_rh

region_names_lh_str = [n.decode() if isinstance(n, bytes) else n for n in region_names_lh]
region_names_rh_str = [n.decode() if isinstance(n, bytes) else n for n in region_names_rh]

name_to_label_lh = {name: idx for idx, name in enumerate(region_names_lh_str)}
name_to_label_rh = {name: idx for idx, name in enumerate(region_names_rh_str)}

# Map regions to vertices (atlas-level: 1 value per region)
print("\n[3/4] Mapping regions to vertices...")
map_start = time.time()

max_label_lh = len(region_names_lh_str)
max_label_rh = len(region_names_rh_str)
label_to_alpha_lh = np.zeros(max_label_lh, dtype=np.float32)
label_to_alpha_rh = np.zeros(max_label_rh, dtype=np.float32)

for region_name, alpha_val in region_to_alpha_lh.items():
    if region_name in name_to_label_lh:
        label_to_alpha_lh[name_to_label_lh[region_name]] = float(alpha_val)

for region_name, alpha_val in region_to_alpha_rh.items():
    if region_name in name_to_label_rh:
        label_to_alpha_rh[name_to_label_rh[region_name]] = float(alpha_val)

# Vectorized mapping
vertex_data_lh = label_to_alpha_lh[vertex_labels_lh]
vertex_data_rh = label_to_alpha_rh[vertex_labels_rh]

mask_lh = (vertex_labels_lh >= 0) & (vertex_labels_lh < max_label_lh)
mask_rh = (vertex_labels_rh >= 0) & (vertex_labels_rh < max_label_rh)
vertex_data_lh[~mask_lh] = 0.0
vertex_data_rh[~mask_rh] = 0.0

map_time = time.time() - map_start
print(f"✓ Mapping completed in {map_time:.3f}s")

# Test MNE Brain visualization
print("\n[4/4] Testing MNE Brain visualization...")
plot_start = time.time()

try:
    from mne.viz import Brain
    
    # Create Brain instance
    brain = Brain(
        'fsaverage',
        hemi='split',
        surf='pial',
        subjects_dir=os.path.join(mne.datasets.sample.data_path(), 'subjects'),
        size=(1200, 600),
        background='white',
        show=False
    )
    
    # Add data to both hemispheres
    brain.add_data(
        vertex_data_lh,
        hemi='lh',
        fmin=0,
        fmax=0.5,
        colormap='YlOrRd',
        colorbar=True,
        time_label=None
    )
    
    brain.add_data(
        vertex_data_rh,
        hemi='rh',
        fmin=0,
        fmax=0.5,
        colormap='YlOrRd',
        colorbar=True,
        time_label=None
    )
    
    # Save screenshot
    output_file = f'exploratory/010_mne_brain_epoch_{epoch_num:03d}.png'
    brain.save_image(output_file)
    brain.close()
    
    plot_time = time.time() - plot_start
    total_time = time.time() - start_time
    
    print(f"✓ MNE Brain plot created in {plot_time:.2f}s")
    print(f"✓ Saved: {output_file}")
    print(f"\nTotal time: {total_time:.2f}s")
    print(f"  - Data loading: {time.time() - start_time - plot_time - map_time:.3f}s")
    print(f"  - Mapping: {map_time:.3f}s")
    print(f"  - Plotting: {plot_time:.2f}s")
    print("\n✓ MNE Brain visualization successful!")
    print("  This method may be faster and better for atlas-level visualization.")
    
except Exception as e:
    print(f"✗ MNE Brain visualization failed: {e}")
    import traceback
    traceback.print_exc()
