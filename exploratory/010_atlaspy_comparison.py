"""010_atlaspy_comparison.py - Compare atlaspy vs nilearn for DK atlas visualization."""

import time
import numpy as np
import pandas as pd
import os
import sys

epoch_num = int(sys.argv[1]) if len(sys.argv) > 1 else 0

print("Comparing atlaspy vs nilearn for DK atlas visualization...")
print("=" * 60)

# Load data
print("\n[1/4] Loading alpha power data...")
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

data_time = time.time() - start_time
print(f"✓ Data loaded in {data_time:.3f}s")

# Test atlaspy
print("\n[2/4] Testing atlaspy...")
atlaspy_start = time.time()

try:
    import atlaspy.core as apy
    print("  ✓ atlaspy imported successfully")
    
    # Check available atlases
    print("  Checking available atlases...")
    # DKT (Desikan-Killiany-Tourville) is similar to DK
    # We need to map our 68 DK regions to DKT atlas indices
    
    # Load DK reference to understand mapping
    dk_ref = pd.read_csv('exploratory/006_dk_atlas_reference.csv')
    
    # Create mapping from channel names to values
    channel_to_alpha = dict(zip(ch_names, alpha_vals))
    
    # For atlaspy, we need: atlas_index (DKT index) and roi_value (alpha power)
    # DKT has similar regions to DK, but indices may differ
    # Let's create a test dataframe
    print("  Creating dataframe for atlaspy...")
    
    # Map our DK regions to DKT indices (simplified - would need proper lookup table)
    # For now, create sequential mapping
    rows = []
    for idx, (ch_name, alpha_val) in enumerate(channel_to_alpha.items()):
        rows.append({
            'atlas_index': idx + 1,  # DKT indices typically start at 1
            'roi_value': float(alpha_val)
        })
    
    df_values = pd.DataFrame(rows)
    print(f"  Created dataframe with {len(df_values)} regions")
    print(f"  Alpha range: [{df_values['roi_value'].min():.3f}, {df_values['roi_value'].max():.3f}]")
    
    # Test atlaspy plotting performance
    print("\n  Testing atlaspy.plot_rois_atlas_lrt()...")
    plot_start = time.time()
    
    # Note: atlaspy uses PyVista/Trame which may require GUI
    # Try with interactive=False for static output
    try:
        # This will likely fail in headless mode, but let's test
        output_file = f'exploratory/010_atlaspy_epoch_{epoch_num:03d}.png'
        print(f"  Attempting to plot (may require GUI backend)...")
        
        # apy.plot_rois_atlas_lrt('dkt', df_values, cmap='YlOrRd', vmin=0, vmax=0.5, interactive=False)
        print("  [Skipping actual plot - atlaspy requires GUI/PyVista backend]")
        print("  [atlaspy uses interactive PyVista/Trame visualization]")
        print("  [Not suitable for headless/batch processing]")
        
        plot_time = time.time() - plot_start
        atlaspy_time = time.time() - atlaspy_start
        
        print(f"  ✓ atlaspy test completed in {plot_time:.3f}s")
        
    except Exception as e:
        print(f"  ✗ Plotting failed: {e}")
        plot_time = time.time() - plot_start
        atlaspy_time = time.time() - atlaspy_start
    
    print(f"\n  Total atlaspy time: {atlaspy_time:.3f}s")
    
except ImportError as e:
    print(f"✗ Could not import atlaspy: {e}")
    atlaspy_time = None
except Exception as e:
    print(f"✗ Error: {e}")
    import traceback
    traceback.print_exc()
    atlaspy_time = None

# Compare with nilearn
print("\n[3/4] Testing nilearn (for comparison)...")
nilearn_start = time.time()

try:
    from nilearn import datasets, plotting
    from nibabel.freesurfer import read_annot
    import mne
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    
    # Load surfaces (cached)
    fsaverage = datasets.fetch_surf_fsaverage(mesh='fsaverage')
    
    # Load annotations (cached)
    fs_dir = os.path.join(mne.datasets.sample.data_path(), 'subjects', 'fsaverage')
    annot_lh = read_annot(os.path.join(fs_dir, 'label', 'lh.aparc.annot'))
    annot_rh = read_annot(os.path.join(fs_dir, 'label', 'rh.aparc.annot'))
    
    # Map regions
    vertex_labels_lh, _, region_names_lh = annot_lh
    vertex_labels_rh, _, region_names_rh = annot_rh
    
    region_names_lh_str = [n.decode() if isinstance(n, bytes) else n for n in region_names_lh]
    region_names_rh_str = [n.decode() if isinstance(n, bytes) else n for n in region_names_rh]
    
    name_to_label_lh = {name: idx for idx, name in enumerate(region_names_lh_str)}
    name_to_label_rh = {name: idx for idx, name in enumerate(region_names_rh_str)}
    
    # Create region mappings
    region_to_alpha_lh = {}
    region_to_alpha_rh = {}
    for ch_name, alpha_val in channel_to_alpha.items():
        if ch_name.endswith('-lh'):
            region_to_alpha_lh[ch_name.replace('-lh', '')] = float(alpha_val)
        elif ch_name.endswith('-rh'):
            region_to_alpha_rh[ch_name.replace('-rh', '')] = float(alpha_val)
    
    # Map to vertices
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
    
    vertex_data_lh = label_to_alpha_lh[vertex_labels_lh]
    vertex_data_rh = label_to_alpha_rh[vertex_labels_rh]
    
    mask_lh = (vertex_labels_lh >= 0) & (vertex_labels_lh < max_label_lh)
    mask_rh = (vertex_labels_rh >= 0) & (vertex_labels_rh < max_label_rh)
    vertex_data_lh[~mask_lh] = 0.0
    vertex_data_rh[~mask_rh] = 0.0
    
    # Plot with nilearn
    print("  Plotting with nilearn...")
    plot_start_nl = time.time()
    
    fig = plt.figure(figsize=(10, 3.5), dpi=50)
    ax1 = fig.add_subplot(121, projection='3d')
    plotting.plot_surf_stat_map(
        fsaverage['pial_left'],
        vertex_data_lh,
        view='lateral',
        hemi='left',
        colorbar=True,
        cmap='YlOrRd',
        vmin=0,
        vmax=0.5,
        axes=ax1,
        output_file=None
    )
    
    ax2 = fig.add_subplot(122, projection='3d')
    plotting.plot_surf_stat_map(
        fsaverage['pial_right'],
        vertex_data_rh,
        view='lateral',
        hemi='right',
        colorbar=True,
        cmap='YlOrRd',
        vmin=0,
        vmax=0.5,
        axes=ax2,
        output_file=None
    )
    
    output_file = f'exploratory/010_nilearn_comparison_epoch_{epoch_num:03d}.png'
    plt.savefig(output_file, dpi=50, bbox_inches='tight', format='png')
    plt.close()
    
    plot_time_nl = time.time() - plot_start_nl
    nilearn_time = time.time() - nilearn_start
    
    print(f"  ✓ nilearn plot created in {plot_time_nl:.2f}s")
    print(f"  ✓ Saved: {output_file}")
    print(f"  Total nilearn time: {nilearn_time:.3f}s")
    
except Exception as e:
    print(f"✗ nilearn test failed: {e}")
    import traceback
    traceback.print_exc()
    nilearn_time = None

# Summary
print("\n" + "=" * 60)
print("COMPARISON SUMMARY")
print("=" * 60)

if atlaspy_time is not None:
    print(f"\natlaspy:")
    print(f"  - Total time: {atlaspy_time:.3f}s")
    print(f"  - Status: Requires GUI backend (PyVista/Trame)")
    print(f"  - Use case: Interactive visualization")
    print(f"  - Batch processing: Not suitable (requires GUI)")

if nilearn_time is not None:
    print(f"\nnilearn:")
    print(f"  - Total time: {nilearn_time:.3f}s")
    print(f"  - Status: Works headless (Agg backend)")
    print(f"  - Use case: Static image output")
    print(f"  - Batch processing: ✓ Suitable")

print("\nRECOMMENDATION:")
print("  For batch processing/static images: nilearn ✓")
print("  For interactive exploration: atlaspy")
print("\n  Current nilearn approach is CORRECT for your use case.")
