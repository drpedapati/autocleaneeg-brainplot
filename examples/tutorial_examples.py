"""Generate example brain plots for the tutorial."""

import numpy as np
import pandas as pd
from pathlib import Path
import sys

# Add package to path
sys.path.insert(0, str(Path(__file__).parent.parent))
from autocleaneeg_brainplot import plot_brain

# Create output directory
output_dir = Path(__file__).parent / "tutorial_outputs"
output_dir.mkdir(exist_ok=True)

print("Generating tutorial examples...")
print("=" * 60)

# Example 1: Simple usage with mock data
print("\n[1/5] Example 1: Simple usage with 4 regions...")
regions_simple = [
    'ctx-lh-bankssts_',
    'ctx-rh-bankssts_',
    'ctx-lh-superiorfrontal_',
    'ctx-rh-superiorfrontal_'
]
values_simple = np.array([0.2, 0.25, 0.15, 0.18])

output1 = plot_brain(
    regions_simple,
    values_simple,
    save_path=str(output_dir / "example1_simple"),
    cmap='YlOrRd'
)
print(f"✓ Created: {Path(output1).name}")

# Example 2: Real alpha power data (one epoch)
print("\n[2/5] Example 2: Real alpha power data...")
data_path = Path(__file__).parent.parent / "sample_data" / "alpha_power_sample.parquet"
df = pd.read_parquet(data_path)
epoch_0 = df[df['epoch'] == 0]

regions_real = []
values_real = []
for _, row in epoch_0.iterrows():
    ch_name = row['channel_name']
    if ch_name.endswith('-lh'):
        regions_real.append(f"ctx-lh-{ch_name.replace('-lh', '')}_")
    elif ch_name.endswith('-rh'):
        regions_real.append(f"ctx-rh-{ch_name.replace('-rh', '')}_")
    values_real.append(row['alpha_relative_power'])

output2 = plot_brain(
    regions_real,
    np.array(values_real),
    save_path=str(output_dir / "example2_alpha_power"),
    cmap='YlOrRd',
    limits=[0.0, 0.5]
)
print(f"✓ Created: {Path(output2).name}")

# Example 3: Different colormap (viridis)
print("\n[3/5] Example 3: Different colormap (viridis)...")
output3 = plot_brain(
    regions_real,
    np.array(values_real),
    save_path=str(output_dir / "example3_viridis"),
    cmap='viridis',
    limits=[0.0, 0.5]
)
print(f"✓ Created: {Path(output3).name}")

# Example 4: Different colormap (coolwarm)
print("\n[4/5] Example 4: Different colormap (coolwarm)...")
output4 = plot_brain(
    regions_real,
    np.array(values_real),
    save_path=str(output_dir / "example4_coolwarm"),
    cmap='coolwarm',
    limits=[0.0, 0.5]
)
print(f"✓ Created: {Path(output4).name}")

# Example 5: Simulated contrast (positive and negative values)
print("\n[5/5] Example 5: Simulated contrast (positive/negative)...")
# Create contrast-like data centered at zero
np.random.seed(42)
values_contrast = np.random.randn(len(regions_real)) * 0.3

output5 = plot_brain(
    regions_real,
    values_contrast,
    save_path=str(output_dir / "example5_contrast"),
    cmap='RdBu_r',  # Red-Blue, good for diverging data
    limits=[-0.6, 0.6]
)
print(f"✓ Created: {Path(output5).name}")

print("\n" + "=" * 60)
print(f"✓ All tutorial examples generated in {output_dir}")
print(f"\nGenerated files:")
for svg in sorted(output_dir.glob("*.svg")):
    print(f"  - {svg.name}")
