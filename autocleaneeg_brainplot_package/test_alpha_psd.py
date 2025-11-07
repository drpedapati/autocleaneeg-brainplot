"""Test script - Generate brain plots from alpha PSD data."""

import time
import sys
from pathlib import Path

import numpy as np
import pandas as pd

# Add package to path
sys.path.insert(0, str(Path(__file__).parent))

from autocleaneeg_brainplot import plot_brain

print("=" * 60)
print("AutoCleanEEG-BrainPlot Test - Alpha PSD Data Visualization")
print("=" * 60)

# Create output directory
output_dir = Path("test_alpha_psd")
output_dir.mkdir(exist_ok=True)
print(f"\nOutput directory: {output_dir}")

# Load alpha power data
print("\n[1/3] Loading alpha PSD data...")
start_time = time.time()

script_dir = Path(__file__).parent
data_path = script_dir.parent / "exploratory" / "008_alpha_relative_power.parquet"

try:
    import polars as pl

    alpha_df = pl.read_parquet(str(data_path))
    epochs = sorted(alpha_df["epoch"].unique().to_list())
    print(f"✓ Found {len(epochs)} epochs")
except ImportError:
    alpha_df = pd.read_parquet(str(data_path))
    epochs = sorted(alpha_df["epoch"].unique().tolist())
    print(f"✓ Found {len(epochs)} epochs")

load_time = time.time() - start_time
print(f"✓ Data loaded in {load_time:.3f}s")

# Show data summary
print("\n[2/3] Data summary...")
try:
    sample_data = alpha_df.filter(pl.col("epoch") == 0)
    sample_dict = sample_data.to_dict(as_series=False)
    ch_names = sample_dict["channel_name"]
    alpha_vals = sample_dict["alpha_relative_power"]
except:
    sample_data = alpha_df[alpha_df["epoch"] == 0]
    ch_names = sample_data["channel_name"].values
    alpha_vals = sample_data["alpha_relative_power"].values

print(f"  Channels per epoch: {len(ch_names)}")
print(f"  Alpha power range: [{np.min(alpha_vals):.3f}, {np.max(alpha_vals):.3f}]")
print(f"  Alpha power mean: {np.mean(alpha_vals):.3f}")

# Generate plots for all epochs
print(f"\n[3/3] Generating brain plots for all {len(epochs)} epochs...")
plot_start = time.time()

times_per_plot = []
outputs = []

for epoch_num in epochs:
    epoch_start = time.time()

    # Get epoch data
    try:
        epoch_data = alpha_df.filter(pl.col("epoch") == epoch_num)
        epoch_dict = epoch_data.to_dict(as_series=False)
        ch_names = epoch_dict["channel_name"]
        alpha_vals = epoch_dict["alpha_relative_power"]
    except:
        epoch_data = alpha_df[alpha_df["epoch"] == epoch_num]
        ch_names = epoch_data["channel_name"].values
        alpha_vals = epoch_data["alpha_relative_power"].values

    # Map channel names to region format
    regions = []
    values = []
    for ch_name, alpha_val in zip(ch_names, alpha_vals):
        if ch_name.endswith("-lh"):
            region_base = ch_name.replace("-lh", "")
            region_name = f"ctx-lh-{region_base}_"
        elif ch_name.endswith("-rh"):
            region_base = ch_name.replace("-rh", "")
            region_name = f"ctx-rh-{region_base}_"
        else:
            continue

        regions.append(region_name)
        values.append(float(alpha_val))

    # Create plot - use absolute path to ensure files are saved correctly
    output_path = output_dir.absolute() / f"alpha_psd_epoch_{epoch_num:03d}"
    output = plot_brain(
        regions,
        np.array(values),
        cmap="YlOrRd",
        atlas="aparc",
        save_path=str(output_path),
        limits=[0.0, 0.5],  # Alpha relative power typically 0-0.5
    )

    epoch_time = time.time() - epoch_start
    times_per_plot.append(epoch_time)
    outputs.append(output)

    # Progress indicator
    if (epoch_num + 1) % 10 == 0 or epoch_num == epochs[-1]:
        print(f"  ✓ Epoch {epoch_num:3d}/{epochs[-1]}: {epoch_time:.3f}s -> {Path(output).name}")

plot_time = time.time() - plot_start
total_time = time.time() - start_time

# Summary
print("\n" + "=" * 60)
print("TEST RESULTS")
print("=" * 60)
print(f"Epochs processed: {len(epochs)}")
print(f"Output directory: {output_dir}")
print(f"\nTiming:")
print(f"  - Data loading: {load_time:.3f}s")
print(f"  - Plot generation: {plot_time:.3f}s")
print(f"  - Total time: {total_time:.3f}s")
print(f"\nPer-plot statistics:")
print(f"  - Average: {np.mean(times_per_plot):.3f}s")
print(f"  - Median: {np.median(times_per_plot):.3f}s")
print(f"  - Min: {np.min(times_per_plot):.3f}s")
print(f"  - Max: {np.max(times_per_plot):.3f}s")
print(f"\nThroughput:")
print(f"  - Plots per second: {len(epochs) / plot_time:.1f}")
print(f"\n✓ Test complete! Generated {len(epochs)} SVG files in {output_dir}")

# Show sample of generated files
print(f"\nSample generated files:")
for output in sorted(outputs)[:5]:
    print(f"  - {Path(output).name}")
if len(outputs) > 5:
    print(f"  ... and {len(outputs) - 5} more")
