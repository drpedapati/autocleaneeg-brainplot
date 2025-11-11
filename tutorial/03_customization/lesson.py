"""
Lesson 03: Customization Options

Learn to customize visualizations with colormaps, atlases, and color limits.

Topics covered:
- Colormap selection (sequential vs diverging)
- Color scale limits
- Different brain atlases
"""

import sys
from pathlib import Path
import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).parent.parent.parent))
from autocleaneeg_brainplot import plot_brain

output_dir = Path(__file__).parent / "output"
output_dir.mkdir(exist_ok=True)

print("=" * 70)
print("LESSON 03: Customization Options")
print("=" * 70)

# Load sample data
data_path = Path(__file__).parent.parent.parent / "sample_data" / "alpha_power_sample.parquet"
df = pd.read_parquet(data_path)
epoch_data = df[df['epoch'] == 0]

# Prepare regions and values
regions = []
values = []
for _, row in epoch_data.iterrows():
    ch_name = row['channel_name']
    if ch_name.endswith('-lh'):
        regions.append(f"ctx-lh-{ch_name.replace('-lh', '')}_")
    elif ch_name.endswith('-rh'):
        regions.append(f"ctx-rh-{ch_name.replace('-rh', '')}_")
    values.append(row['alpha_relative_power'])

values = np.array(values)

# Section 1: Sequential Colormaps
print("\n[Section 1] Sequential Colormaps (for positive values)")
print("-" * 70)

sequential_cmaps = ['YlOrRd', 'viridis', 'plasma', 'magma']
for cmap_name in sequential_cmaps:
    output = plot_brain(
        regions, values,
        cmap=cmap_name,
        save_path=str(output_dir / f"colormap_sequential_{cmap_name}"),
        limits=[0.0, 0.5]
    )
    print(f"✓ {cmap_name:10s}: {Path(output).name}")

# Section 2: Diverging Colormaps
print("\n[Section 2] Diverging Colormaps (for contrasts)")
print("-" * 70)

# Create contrast-like data (centered at zero)
contrast_values = values - values.mean()

diverging_cmaps = ['RdBu_r', 'coolwarm', 'seismic']
for cmap_name in diverging_cmaps:
    output = plot_brain(
        regions, contrast_values,
        cmap=cmap_name,
        save_path=str(output_dir / f"colormap_diverging_{cmap_name}"),
        limits=[-0.2, 0.2]  # Symmetric limits for diverging
    )
    print(f"✓ {cmap_name:10s}: {Path(output).name}")

# Section 3: Color Limits
print("\n[Section 3] Effect of Color Limits")
print("-" * 70)

limit_configs = [
    ('auto', None),
    ('narrow', [0.1, 0.3]),
    ('wide', [0.0, 1.0])
]

for label, limits in limit_configs:
    output = plot_brain(
        regions, values,
        save_path=str(output_dir / f"limits_{label}"),
        limits=limits
    )
    limits_str = "automatic" if limits is None else f"[{limits[0]}, {limits[1]}]"
    print(f"✓ {label:6s} limits: {limits_str:20s} → {Path(output).name}")

# Section 4: Different Atlases
print("\n[Section 4] Different Brain Atlases")
print("-" * 70)

atlases = ['aparc', 'aparc_aseg']
for atlas_name in atlases:
    output = plot_brain(
        regions, values,
        atlas=atlas_name,
        save_path=str(output_dir / f"atlas_{atlas_name}"),
        limits=[0.0, 0.5]
    )
    print(f"✓ {atlas_name:12s}: {Path(output).name}")

# Summary
print("\n" + "=" * 70)
print("LESSON 03 SUMMARY")
print("=" * 70)

all_outputs = list(output_dir.glob("*.svg"))
print(f"✓ Created {len(all_outputs)} variations")
print(f"✓ Output directory: {output_dir.absolute()}")

print("\nColormap guidelines:")
print("  • Sequential (YlOrRd, viridis): Unidirectional data (power, activation)")
print("  • Diverging (RdBu_r, coolwarm): Bidirectional data (contrasts, differences)")

print("\nColor limit strategies:")
print("  • Automatic: Shows full data range (not comparable across conditions)")
print("  • Fixed: Enables fair comparison (recommended for batch processing)")

print("\n" + "=" * 70)
print("Next: Run lesson 04 to learn about batch processing")
print("  uv run python tutorial/04_batch_processing/lesson.py")
print("=" * 70)
