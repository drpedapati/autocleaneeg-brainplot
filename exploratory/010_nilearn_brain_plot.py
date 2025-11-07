"""010_nilearn_brain_plot.py - Plot single epoch alpha power mapped to DK ROIs (optimized with caching)."""

import time
import cProfile
import pstats
import io
import numpy as np
from nilearn import datasets, plotting
from nibabel.freesurfer import read_annot
from nibabel import load
import matplotlib
matplotlib.use('Agg')  # Non-interactive backend for speed
import matplotlib.pyplot as plt
import os
import sys
import pickle
from functools import lru_cache

# Module-level cache for expensive operations
_CACHE_DIR = 'exploratory/.cache'
os.makedirs(_CACHE_DIR, exist_ok=True)
_CACHE = {
    'surfaces': None,
    'annotations': None,
    'mapping_lookups': None
}

# Cache file paths
_SURFACES_CACHE = os.path.join(_CACHE_DIR, 'surfaces_fsaverage.pkl')
_ANNOTATIONS_CACHE = os.path.join(_CACHE_DIR, 'annotations_dk.pkl')

# Try to import numba and polars (optional optimizations)
try:
    from numba import jit
    NUMBA_AVAILABLE = True
except ImportError:
    NUMBA_AVAILABLE = False
    def jit(*args, **kwargs):
        def decorator(func):
            return func
        return decorator

try:
    import polars as pl
    POLARS_AVAILABLE = True
except ImportError:
    POLARS_AVAILABLE = False
    pl = None

# Get epoch number from command line or use default
epoch_num = int(sys.argv[1]) if len(sys.argv) > 1 else 0
profile_enabled = '--profile' in sys.argv

print(f"Plotting alpha power for epoch {epoch_num} mapped to DK ROIs...")
if profile_enabled:
    print("  [PROFILING ENABLED]")
print("=" * 60)

def profile_section(func):
    """Decorator to profile a function."""
    if profile_enabled:
        profiler = cProfile.Profile()
        profiler.enable()
        result = func()
        profiler.disable()
        s = io.StringIO()
        ps = pstats.Stats(profiler, stream=s).sort_stats('cumulative')
        ps.print_stats(10)
        print(f"\n--- Profile for {func.__name__} ---")
        print(s.getvalue())
        return result
    else:
        return func()

# Caching functions with persistent disk cache
def get_cached_surfaces():
    """Get or load cached surface meshes (with disk persistence)."""
    # Try memory cache first
    if _CACHE['surfaces'] is not None:
        print("  [Using memory-cached surfaces]")
        return _CACHE['surfaces']
    
    # Try disk cache
    if os.path.exists(_SURFACES_CACHE):
        try:
            print("  [Loading surfaces from disk cache]")
            with open(_SURFACES_CACHE, 'rb') as f:
                fsaverage = pickle.load(f)
            _CACHE['surfaces'] = fsaverage
            return fsaverage
        except Exception as e:
            print(f"  [Disk cache failed: {e}, reloading]")
    
    # Load and cache
    print("  [Loading surfaces - first run, will cache]")
    fsaverage = datasets.fetch_surf_fsaverage(mesh='fsaverage')
    _CACHE['surfaces'] = fsaverage
    
    # Save to disk
    try:
        with open(_SURFACES_CACHE, 'wb') as f:
            pickle.dump(fsaverage, f)
        print("  [Surfaces cached to disk]")
    except Exception as e:
        print(f"  [Warning: Could not save to disk cache: {e}]")
    
    return fsaverage

def get_cached_annotations():
    """Get or load cached annotations (with disk persistence)."""
    # Try memory cache first
    if _CACHE['annotations'] is not None:
        print("  [Using memory-cached annotations]")
        return _CACHE['annotations']
    
    # Try disk cache
    if os.path.exists(_ANNOTATIONS_CACHE):
        try:
            print("  [Loading annotations from disk cache]")
            with open(_ANNOTATIONS_CACHE, 'rb') as f:
                annot_lh, annot_rh = pickle.load(f)
            _CACHE['annotations'] = (annot_lh, annot_rh)
            return annot_lh, annot_rh
        except Exception as e:
            print(f"  [Disk cache failed: {e}, reloading]")
    
    # Load and cache
    print("  [Loading annotations - first run, will cache]")
    import mne
    fs_dir = os.path.join(mne.datasets.sample.data_path(), 'subjects', 'fsaverage')
    annot_lh_path = os.path.join(fs_dir, 'label', 'lh.aparc.annot')
    annot_rh_path = os.path.join(fs_dir, 'label', 'rh.aparc.annot')
    annot_lh = read_annot(annot_lh_path)
    annot_rh = read_annot(annot_rh_path)
    _CACHE['annotations'] = (annot_lh, annot_rh)
    
    # Save to disk
    try:
        with open(_ANNOTATIONS_CACHE, 'wb') as f:
            pickle.dump((annot_lh, annot_rh), f)
        print("  [Annotations cached to disk]")
    except Exception as e:
        print(f"  [Warning: Could not save to disk cache: {e}]")
    
    return annot_lh, annot_rh

def get_cached_mapping_lookups(region_names_lh_str, region_names_rh_str):
    """Get or create cached mapping lookups."""
    cache_key = (tuple(region_names_lh_str), tuple(region_names_rh_str))
    if _CACHE['mapping_lookups'] is None or _CACHE['mapping_lookups'][0] != cache_key:
        print("  [Creating mapping lookups - will cache]")
        name_to_label_lh = {name: idx for idx, name in enumerate(region_names_lh_str)}
        name_to_label_rh = {name: idx for idx, name in enumerate(region_names_rh_str)}
        _CACHE['mapping_lookups'] = (cache_key, name_to_label_lh, name_to_label_rh)
    else:
        print("  [Using cached mapping lookups]")
    return _CACHE['mapping_lookups'][1], _CACHE['mapping_lookups'][2]

start_time = time.time()

# Load surfaces with caching
print("\n[1/5] Loading surface datasets (with caching)...")
load_start = time.time()
fsaverage = get_cached_surfaces()
load_time = time.time() - load_start
print(f"✓ Loaded surfaces in {load_time:.2f}s")
print(f"  - Using fsaverage (full resolution) to preserve whole atlas regions")
print(f"  - Left pial: {fsaverage['pial_left']}")
print(f"  - Right pial: {fsaverage['pial_right']}")

# Load annotations with caching
print("\n[2/5] Loading DK atlas annotations (with caching)...")
annot_start = time.time()
annot_lh, annot_rh = get_cached_annotations()
annot_time = time.time() - annot_start
print(f"✓ Loaded DK annotations in {annot_time:.2f}s")
print(f"  - Left: {len(annot_lh[0])} vertices, {len(annot_lh[2])} labels")
print(f"  - Right: {len(annot_rh[0])} vertices, {len(annot_rh[2])} labels")

# Load alpha power data (optimized with polars if available)
print(f"\n[3/5] Loading alpha power data for epoch {epoch_num}...")
data_start = time.time()

if POLARS_AVAILABLE:
    # Use polars for faster parquet reading
    alpha_df = pl.read_parquet('exploratory/008_alpha_relative_power.parquet')
    epoch_data = alpha_df.filter(pl.col('epoch') == epoch_num)
    
    if len(epoch_data) == 0:
        print(f"⚠ Epoch {epoch_num} not found. Using epoch 0...")
        epoch_data = alpha_df.filter(pl.col('epoch') == 0)
        epoch_num = 0
    
    # Convert to dict for faster access
    epoch_dict = epoch_data.to_dict(as_series=False)
    ch_names = epoch_dict['channel_name']
    alpha_vals = epoch_dict['alpha_relative_power']
else:
    # Fallback to pandas
    import pandas as pd
    alpha_df = pd.read_parquet('exploratory/008_alpha_relative_power.parquet')
    epoch_data = alpha_df[alpha_df['epoch'] == epoch_num].copy()
    
    if len(epoch_data) == 0:
        print(f"⚠ Epoch {epoch_num} not found. Using epoch 0...")
        epoch_data = alpha_df[alpha_df['epoch'] == 0].copy()
        epoch_num = 0
    
    ch_names = epoch_data['channel_name'].values
    alpha_vals = epoch_data['alpha_relative_power'].values

# Create region-to-alpha mapping (vectorized)
region_to_alpha_lh = {}
region_to_alpha_rh = {}
for ch_name, alpha_val in zip(ch_names, alpha_vals):
    if ch_name.endswith('-lh'):
        region_to_alpha_lh[ch_name.replace('-lh', '')] = float(alpha_val)
    elif ch_name.endswith('-rh'):
        region_to_alpha_rh[ch_name.replace('-rh', '')] = float(alpha_val)

data_time = time.time() - data_start
print(f"✓ Data prepared in {data_time:.3f}s")
print(f"  - {len(region_to_alpha_lh)} left hemisphere regions")
print(f"  - {len(region_to_alpha_rh)} right hemisphere regions")

# Map regions to vertices (optimized)
print("\n[4/5] Mapping 68 DK regions to surface vertices...")
map_start = time.time()

vertex_labels_lh, ctab_lh, region_names_lh = annot_lh
vertex_labels_rh, ctab_rh, region_names_rh = annot_rh

# Convert region names to strings
region_names_lh_str = [n.decode() if isinstance(n, bytes) else n for n in region_names_lh]
region_names_rh_str = [n.decode() if isinstance(n, bytes) else n for n in region_names_rh]

# Get cached mapping lookups
name_to_label_lh, name_to_label_rh = get_cached_mapping_lookups(region_names_lh_str, region_names_rh_str)

# Removed numba function - using vectorized numpy indexing instead
# This is faster and simpler: one value per region, mapped to all vertices at once

# Map to fsaverage vertices (full resolution for accuracy)
vertex_data_lh_fs = np.zeros(len(vertex_labels_lh), dtype=np.float32)
vertex_data_rh_fs = np.zeros(len(vertex_labels_rh), dtype=np.float32)

# Map at atlas level: ONE value per region, assign to all vertices in that region
# This is much more efficient than vertex-by-vertex mapping
vertex_data_lh_fs = np.zeros(len(vertex_labels_lh), dtype=np.float32)
vertex_data_rh_fs = np.zeros(len(vertex_labels_rh), dtype=np.float32)

# Create label-to-alpha lookup arrays (one value per label index)
max_label_lh = len(region_names_lh_str)
max_label_rh = len(region_names_rh_str)
label_to_alpha_lh = np.zeros(max_label_lh, dtype=np.float32)
label_to_alpha_rh = np.zeros(max_label_rh, dtype=np.float32)

# Map each of the 68 regions to its alpha value (one operation per region)
for region_name, alpha_val in region_to_alpha_lh.items():
    if region_name in name_to_label_lh:
        label_idx = name_to_label_lh[region_name]
        label_to_alpha_lh[label_idx] = float(alpha_val)

for region_name, alpha_val in region_to_alpha_rh.items():
    if region_name in name_to_label_rh:
        label_idx = name_to_label_rh[region_name]
        label_to_alpha_rh[label_idx] = float(alpha_val)

# Vectorized assignment: map all vertices at once using advanced indexing
# This assigns ONE value per region to ALL vertices in that region simultaneously
vertex_data_lh_fs = label_to_alpha_lh[vertex_labels_lh]
vertex_data_rh_fs = label_to_alpha_rh[vertex_labels_rh]

# Handle out-of-bounds labels (unknown/medial wall regions get 0)
mask_lh = (vertex_labels_lh >= 0) & (vertex_labels_lh < max_label_lh)
mask_rh = (vertex_labels_rh >= 0) & (vertex_labels_rh < max_label_rh)
vertex_data_lh_fs[~mask_lh] = 0.0
vertex_data_rh_fs[~mask_rh] = 0.0

# Use fsaverage surfaces directly to preserve whole atlas regions
# Downsampling breaks region boundaries - we need full resolution for correct visualization
fsaverage = datasets.fetch_surf_fsaverage(mesh='fsaverage')
vertex_data_lh = vertex_data_lh_fs
vertex_data_rh = vertex_data_rh_fs
fsaverage5 = fsaverage  # Use full resolution surfaces

map_time = time.time() - map_start
print(f"✓ Mapping completed in {map_time:.3f}s")
print(f"  - Mapped {len(region_to_alpha_lh)} left hemisphere regions")
print(f"  - Mapped {len(region_to_alpha_rh)} right hemisphere regions")
print(f"  - Using full fsaverage resolution to preserve whole atlas regions")

# Optimized plotting with further speedups
print("\n[5/5] Creating brain plot (ultra-optimized)...")
plot_start = time.time()

# Further reduce DPI and figure size for maximum speed
fig = plt.figure(figsize=(10, 3.5), dpi=50)  # Smaller, lower DPI for speed
ax1 = fig.add_subplot(121, projection='3d')

# Plot left hemisphere - using fsaverage for whole regions
plotting.plot_surf_stat_map(
    fsaverage['pial_left'],
    vertex_data_lh_fs,
    view='lateral',
    hemi='left',
    colorbar=True,
    cmap='YlOrRd',
    vmin=0,
    vmax=0.5,
    axes=ax1,
    output_file=None
)

# Plot right hemisphere
ax2 = fig.add_subplot(122, projection='3d')
plotting.plot_surf_stat_map(
    fsaverage['pial_right'],
    vertex_data_rh_fs,
    view='lateral',
    hemi='right',
    colorbar=True,
    cmap='YlOrRd',
    vmin=0,
    vmax=0.5,
    axes=ax2,
    output_file=None
)

plt.suptitle(f'Alpha Relative Power - Epoch {epoch_num} (68 DK ROIs)', fontsize=11, fontweight='bold')

output_file = f'exploratory/010_brain_plot_epoch_{epoch_num:03d}.png'
# Use faster PNG compression
plt.savefig(output_file, dpi=50, bbox_inches='tight', format='png')
plt.close()

plot_time = time.time() - plot_start
total_time = time.time() - start_time

print(f"✓ Plot created in {plot_time:.2f}s")
print(f"✓ Saved: {output_file}")

print("\n" + "=" * 60)
print("PERFORMANCE SUMMARY")
print("=" * 60)
print(f"  Dataset loading:  {load_time:.2f}s")
print(f"  Annotation load:  {annot_time:.2f}s")
print(f"  Data preparation: {data_time:.3f}s")
print(f"  Vertex mapping:   {map_time:.3f}s")
print(f"  Plotting:         {plot_time:.2f}s")
print(f"  ────────────────────────────")
print(f"  TOTAL TIME:       {total_time:.2f}s")
print("\nOptimizations applied:")
print("  ✓ Using fsaverage (full resolution to preserve whole atlas regions)")
print("  ✓ Atlas-level mapping (1 value per region, not per vertex)")
print("  ✓ Vectorized numpy indexing (all vertices mapped at once)")
print("  ✓ Lower DPI (50)")
print("  ✓ Smaller figure size (10x3.5)")
if POLARS_AVAILABLE:
    print("  ✓ Polars fast parquet reading")
print("  ✓ Persistent disk caching (surfaces & annotations)")
print("\nNote: Using full fsaverage ensures whole atlas regions (e.g., 'superior temporal')")
print("      are displayed correctly as single colored regions, not fragmented.")
print("\nCaching performance:")
print(f"  - Surfaces: {load_time:.3f}s (cached: ~0.00s, first run: ~0.09s)")
print(f"  - Annotations: {annot_time:.3f}s (cached: ~0.00s, first run: ~0.20s)")
print("  - Mapping lookups: cached in memory")
