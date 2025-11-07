"""Comprehensive test - Generate multiple brain plot images."""

import time
import sys
from pathlib import Path

import numpy as np
import pandas as pd

# Add package to path
sys.path.insert(0, str(Path(__file__).parent))

from autocleaneeg_brainplot import plot_brain

print("=" * 60)
print("AutoCleanEEG-BrainPlot Comprehensive Test")
print("=" * 60)

# Create output directory
output_dir = Path("test_output")
output_dir.mkdir(exist_ok=True)
print(f"\nOutput directory: {output_dir}")

start_time = time.time()

# Test 1: Generate plots for multiple epochs
print("\n[1/4] Test 1: Generating plots for multiple epochs...")
test1_start = time.time()

# Load alpha power data
script_dir = Path(__file__).parent
data_path = script_dir.parent / "exploratory" / "008_alpha_relative_power.parquet"

try:
    import polars as pl

    alpha_df = pl.read_parquet(str(data_path))
    epochs = sorted(alpha_df["epoch"].unique().to_list())
except ImportError:
    alpha_df = pd.read_parquet(str(data_path))
    epochs = sorted(alpha_df["epoch"].unique().tolist())

num_epochs = min(20, len(epochs))
test_epochs = epochs[:num_epochs]

times_per_plot = []
for epoch_num in test_epochs:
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

    # Create plot
    output_path = output_dir / f"epoch_{epoch_num:03d}"
    output = plot_brain(
        regions,
        np.array(values),
        cmap="YlOrRd",
        atlas="aparc",
        save_path=str(output_path),
        limits=[0.0, 0.5],
    )

    epoch_time = time.time() - epoch_start
    times_per_plot.append(epoch_time)

    if (epoch_num + 1) % 5 == 0 or epoch_num == test_epochs[-1]:
        print(f"  ✓ Epoch {epoch_num:3d}: {epoch_time:.3f}s")

test1_time = time.time() - test1_start
print(f"✓ Generated {num_epochs} plots in {test1_time:.3f}s")

# Test 2: Different colormaps
print(f"\n[2/4] Test 2: Testing different colormaps...")
test2_start = time.time()

# Get one epoch for colormap testing
epoch_data = (
    alpha_df.filter(pl.col("epoch") == 0)
    if hasattr(alpha_df, "filter")
    else alpha_df[alpha_df["epoch"] == 0]
)
if hasattr(epoch_data, "to_dict"):
    epoch_dict = epoch_data.to_dict(as_series=False)
    ch_names = epoch_dict["channel_name"]
    alpha_vals = epoch_dict["alpha_relative_power"]
else:
    ch_names = epoch_data["channel_name"].values
    alpha_vals = epoch_data["alpha_relative_power"].values

regions = []
values = []
for ch_name, alpha_val in zip(ch_names, alpha_vals):
    if ch_name.endswith("-lh"):
        regions.append(f"ctx-lh-{ch_name.replace('-lh', '')}_")
    elif ch_name.endswith("-rh"):
        regions.append(f"ctx-rh-{ch_name.replace('-rh', '')}_")
    values.append(float(alpha_val))

colormaps = ["YlOrRd", "viridis", "plasma", "coolwarm", "RdYlBu"]
for cmap_name in colormaps:
    output = plot_brain(
        regions,
        np.array(values),
        cmap=cmap_name,
        atlas="aparc",
        save_path=str(output_dir / f"colormap_{cmap_name}"),
    )
    print(f"  ✓ {cmap_name}: {Path(output).name}")

test2_time = time.time() - test2_start
print(f"✓ Generated {len(colormaps)} colormap variants in {test2_time:.3f}s")

# Test 3: Different atlases
print(f"\n[3/4] Test 3: Testing different atlases...")
test3_start = time.time()

atlases = ["aparc", "aparc_aseg"]
for atlas_name in atlases:
    try:
        output = plot_brain(
            regions,
            np.array(values),
            cmap="YlOrRd",
            atlas=atlas_name,
            save_path=str(output_dir / f"atlas_{atlas_name}"),
        )
        print(f"  ✓ {atlas_name}: {Path(output).name}")
    except Exception as e:
        print(f"  ✗ {atlas_name}: {e}")

test3_time = time.time() - test3_start

# Test 4: Using CSV templates
print(f"\n[4/4] Test 4: Testing CSV template usage...")
test4_start = time.time()

try:
    df = pd.read_csv("templates/aparc_template.csv", comment="#")
    template_regions = df["region_name"].values
    # Use first 68 regions (matching our data)
    template_regions_subset = template_regions[: len(regions)]
    template_values = np.linspace(0.1, 0.5, len(template_regions_subset))

    output = plot_brain(
        template_regions_subset,
        template_values,
        atlas="aparc",
        save_path=str(output_dir / "from_template"),
    )
    print(f"  ✓ CSV template: {Path(output).name}")
except Exception as e:
    print(f"  ✗ CSV template: {e}")

test4_time = time.time() - test4_start

total_time = time.time() - start_time

# Summary
print("\n" + "=" * 60)
print("TEST SUMMARY")
print("=" * 60)
print(f"Total images generated: {num_epochs + len(colormaps) + len(atlases) + 1}")
print(f"Output directory: {output_dir}")
print(f"\nTiming breakdown:")
print(f"  - Test 1 ({num_epochs} epochs): {test1_time:.3f}s")
print(f"  - Test 2 ({len(colormaps)} colormaps): {test2_time:.3f}s")
print(f"  - Test 3 ({len(atlases)} atlases): {test3_time:.3f}s")
print(f"  - Test 4 (CSV template): {test4_time:.3f}s")
print(f"  - Total time: {total_time:.3f}s")
print(f"\nPer-plot average: {np.mean(times_per_plot):.3f}s")
print(f"Throughput: {num_epochs / test1_time:.1f} plots/second")
print(f"\n✓ All tests complete! Generated images in {output_dir}")

# List all generated files
print(f"\nGenerated files ({len(list(output_dir.glob('*.svg')))} total):")
for svg_file in sorted(output_dir.glob("*.svg"))[:10]:
    print(f"  - {svg_file.name}")
if len(list(output_dir.glob("*.svg"))) > 10:
    print(f"  ... and {len(list(output_dir.glob('*.svg'))) - 10} more")
