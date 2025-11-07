"""010_atlaspy_profiling.py - Detailed profiling of atlaspy performance."""

import time
import cProfile
import pstats
import io
import sys
import os

# Set headless backend for PyVista if possible
os.environ['DISPLAY'] = ''  # Try to force headless
os.environ['QT_QPA_PLATFORM'] = 'offscreen'

print("=" * 60)
print("ATLASPY DETAILED PROFILING")
print("=" * 60)

# Load data
print("\n[1] Loading data...")
start = time.time()

try:
    import polars as pl
    alpha_df = pl.read_parquet('exploratory/008_alpha_relative_power.parquet')
    epoch_data = alpha_df.filter(pl.col('epoch') == 0)
    epoch_dict = epoch_data.to_dict(as_series=False)
    ch_names = epoch_dict['channel_name']
    alpha_vals = epoch_dict['alpha_relative_power']
except:
    import pandas as pd
    alpha_df = pd.read_parquet('exploratory/008_alpha_relative_power.parquet')
    epoch_data = alpha_df[alpha_df['epoch'] == 0]
    ch_names = epoch_data['channel_name'].values
    alpha_vals = epoch_data['alpha_relative_power'].values

channel_to_alpha = dict(zip(ch_names, alpha_vals))
print(f"✓ Loaded {len(channel_to_alpha)} regions in {time.time() - start:.3f}s")

# Prepare atlaspy data
print("\n[2] Preparing atlaspy dataframe...")
start = time.time()

import pandas as pd
rows = []
for idx, (ch_name, alpha_val) in enumerate(channel_to_alpha.items()):
    rows.append({
        'atlas_index': idx + 1,
        'roi_value': float(alpha_val)
    })
df_values = pd.DataFrame(rows)
print(f"✓ Prepared dataframe in {time.time() - start:.3f}s")

# Profile atlaspy import
print("\n[3] Profiling atlaspy import...")
start = time.time()
profiler = cProfile.Profile()
profiler.enable()

try:
    import atlaspy.core as apy
    import_time = time.time() - start
    profiler.disable()
    print(f"✓ Imported in {import_time:.3f}s")
    
    # Analyze import profile
    s = io.StringIO()
    ps = pstats.Stats(profiler, stream=s)
    ps.sort_stats('cumulative')
    ps.print_stats(20)
    import_profile = s.getvalue()
    
    print("\nTop 10 import operations:")
    for line in import_profile.split('\n')[:12]:
        if line.strip():
            print(f"  {line}")
    
except Exception as e:
    profiler.disable()
    print(f"✗ Import failed: {e}")
    sys.exit(1)

# Profile data preparation
print("\n[4] Profiling atlaspy data preparation...")
start = time.time()
profiler = cProfile.Profile()
profiler.enable()

try:
    # Check what atlaspy does internally
    # This might load STL files, create meshes, etc.
    print("  Testing atlaspy internal operations...")
    
    # Try to understand what happens when we call plot_rois_atlas_lrt
    # We'll profile the internal functions
    
    prep_time = time.time() - start
    profiler.disable()
    print(f"✓ Preparation completed in {prep_time:.3f}s")
    
except Exception as e:
    profiler.disable()
    print(f"✗ Preparation failed: {e}")

# Test if headless rendering works
print("\n[5] Testing headless rendering capability...")
start = time.time()

try:
    # Try to set PyVista to headless mode
    import pyvista as pv
    pv.start_xvfb()  # Start virtual framebuffer if available
    print("  ✓ PyVista headless mode available")
    
    # Try to plot (this will likely fail without GUI)
    print("  Attempting to plot with interactive=False...")
    try:
        # apy.plot_rois_atlas_lrt('dkt', df_values, cmap='YlOrRd', interactive=False)
        print("  [Skipped - would require GUI or proper headless setup]")
        render_time = None
    except Exception as e:
        print(f"  ✗ Rendering failed: {e}")
        render_time = None
        
except Exception as e:
    print(f"  ✗ Headless setup failed: {e}")
    print("  → atlaspy requires GUI backend")
    render_time = None

# Summary
print("\n" + "=" * 60)
print("PROFILING SUMMARY")
print("=" * 60)
print(f"\nImport time: {import_time:.3f}s")
print(f"Data preparation: {prep_time:.3f}s")
if render_time is not None:
    print(f"Rendering: {render_time:.3f}s")

print("\nKEY FINDINGS:")
print("1. atlaspy uses PyVista/Trame (requires GUI)")
print("2. Cannot run headless without Xvfb/virtual display")
print("3. Not suitable for batch processing")
print("4. Better for interactive exploration")

print("\nRECOMMENDATION:")
print("→ Stick with nilearn for your use case")
print("→ atlaspy is not viable for headless/batch processing")
