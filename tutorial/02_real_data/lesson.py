"""
Lesson 02: Working with Real Data

Learn to load and visualize real neuroimaging data.

Topics covered:
- Loading data from files
- Converting MNE format to atlas format
- Processing DataFrame rows
- Visualizing alpha power
"""

import sys
from pathlib import Path
import numpy as np
import pandas as pd

# Add package to path
sys.path.insert(0, str(Path(__file__).parent.parent.parent))
from autocleaneeg_brainplot import plot_brain

# Create output directory
output_dir = Path(__file__).parent / "output"
output_dir.mkdir(exist_ok=True)

print("=" * 70)
print("LESSON 02: Working with Real Data")
print("=" * 70)

# ============================================================================
# Section 1: Loading Data
# ============================================================================
print("\n[Section 1] Loading Alpha Power Data")
print("-" * 70)

# Load sample data
data_path = Path(__file__).parent.parent.parent / "sample_data" / "alpha_power_sample.parquet"
print(f"Loading data from: {data_path.name}")

df = pd.read_parquet(data_path)

print(f"✓ Loaded {len(df)} rows")
print(f"  Columns: {list(df.columns)}")
print(f"  Epochs: {df['epoch'].nunique()}")
print(f"  Channels: {df['channel_name'].nunique()}")

# ============================================================================
# Section 2: Understanding the Data
# ============================================================================
print("\n[Section 2] Understanding the Data")
print("-" * 70)

# Show first few rows
print("Sample data:")
print(df.head(5))

print("\nData characteristics:")
print(f"  Epoch range: {df['epoch'].min()} to {df['epoch'].max()}")
print(f"  Alpha power range: {df['alpha_relative_power'].min():.3f} to {df['alpha_relative_power'].max():.3f}")
print(f"  Alpha power mean: {df['alpha_relative_power'].mean():.3f}")

# ============================================================================
# Section 3: Processing a Single Epoch
# ============================================================================
print("\n[Section 3] Visualizing Epoch 0")
print("-" * 70)

# Select first epoch
epoch_num = 0
epoch_data = df[df['epoch'] == epoch_num]

print(f"Processing epoch {epoch_num}...")
print(f"  Number of channels: {len(epoch_data)}")

# Convert channel names to atlas format
regions = []
values = []

for _, row in epoch_data.iterrows():
    ch_name = row['channel_name']

    # Convert MNE format (e.g., "bankssts-lh") to atlas format (e.g., "ctx-lh-bankssts_")
    if ch_name.endswith('-lh'):
        region_base = ch_name.replace('-lh', '')
        region_name = f"ctx-lh-{region_base}_"
    elif ch_name.endswith('-rh'):
        region_base = ch_name.replace('-rh', '')
        region_name = f"ctx-rh-{region_base}_"
    else:
        continue  # Skip if format doesn't match

    regions.append(region_name)
    values.append(row['alpha_relative_power'])

print(f"✓ Converted {len(regions)} channel names to atlas format")

# Create visualization
output1 = plot_brain(
    regions,
    np.array(values),
    save_path=str(output_dir / "epoch_0_alpha_power"),
    cmap='YlOrRd',
    limits=[0.0, 0.5]  # Set consistent limits for alpha power
)

print(f"✓ Created: {Path(output1).name}")
print(f"  Color limits: [0.0, 0.5]")
print(f"  Colormap: YlOrRd (yellow-orange-red)")

# ============================================================================
# Section 4: Comparing Multiple Epochs
# ============================================================================
print("\n[Section 4] Comparing Multiple Epochs")
print("-" * 70)

epochs_to_plot = [0, 10, 20]

for epoch_num in epochs_to_plot:
    # Get epoch data
    epoch_data = df[df['epoch'] == epoch_num]

    # Convert to regions and values
    regions = []
    values = []
    for _, row in epoch_data.iterrows():
        ch_name = row['channel_name']
        if ch_name.endswith('-lh'):
            regions.append(f"ctx-lh-{ch_name.replace('-lh', '')}_")
        elif ch_name.endswith('-rh'):
            regions.append(f"ctx-rh-{ch_name.replace('-rh', '')}_")
        values.append(row['alpha_relative_power'])

    # Create plot
    output = plot_brain(
        regions,
        np.array(values),
        save_path=str(output_dir / f"comparison_epoch_{epoch_num:02d}"),
        limits=[0.0, 0.5]  # Use same limits for all epochs
    )

    print(f"✓ Epoch {epoch_num:2d}: {Path(output).name}")

print("\nNote: Using consistent color limits allows fair comparison across epochs")

# ============================================================================
# Section 5: Data Interpretation
# ============================================================================
print("\n[Section 5] Data Interpretation")
print("-" * 70)

# Calculate summary statistics
epoch_0 = df[df['epoch'] == 0]

# Identify posterior vs frontal regions
posterior_keywords = ['cuneus', 'lingual', 'pericalcarine', 'lateraloccipital', 'precuneus']
frontal_keywords = ['frontal', 'parsorbitalis', 'parstriangularis', 'parsopercularis']

posterior_mask = epoch_0['channel_name'].str.contains('|'.join(posterior_keywords), case=False)
frontal_mask = epoch_0['channel_name'].str.contains('|'.join(frontal_keywords), case=False)

posterior_mean = epoch_0[posterior_mask]['alpha_relative_power'].mean()
frontal_mean = epoch_0[frontal_mask]['alpha_relative_power'].mean()

print("Alpha power distribution:")
print(f"  Posterior regions: {posterior_mean:.3f} (average)")
print(f"  Frontal regions:   {frontal_mean:.3f} (average)")
print(f"  Posterior/Frontal ratio: {posterior_mean/frontal_mean:.2f}x")

print("\nExpected pattern:")
print("  ✓ Alpha power is higher in posterior regions")
print("  ✓ This matches typical resting-state EEG/MEG patterns")

# ============================================================================
# Summary
# ============================================================================
print("\n" + "=" * 70)
print("LESSON 02 SUMMARY")
print("=" * 70)

all_outputs = list(output_dir.glob("*.svg"))
print(f"✓ Created {len(all_outputs)} brain visualizations")
print(f"✓ Output directory: {output_dir.absolute()}")

print("\nKey concepts learned:")
print("  1. Load data from parquet files using pandas")
print("  2. Convert MNE format (region-lh) to atlas format (ctx-lh-region_)")
print("  3. Use consistent color limits for fair comparison")
print("  4. Alpha power shows posterior-dominant pattern")

print("\nData format conversion:")
print("  MNE format:   'bankssts-lh'")
print("  Atlas format: 'ctx-lh-bankssts_'")

print("\nGenerated files:")
for output in sorted(all_outputs):
    print(f"  • {output.name}")

print("\n" + "=" * 70)
print("Next: Run lesson 03 to learn about customization options")
print("  uv run python tutorial/03_customization/lesson.py")
print("=" * 70)
