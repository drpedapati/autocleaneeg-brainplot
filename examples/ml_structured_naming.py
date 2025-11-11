"""Demonstrate structured naming for machine learning workflows.

This example shows how to use the new structured file naming system
for organizing brain visualizations for machine learning applications.
"""

import sys
from pathlib import Path
import numpy as np
import pandas as pd

# Add package to path
sys.path.insert(0, str(Path(__file__).parent.parent))
from autocleaneeg_brainplot import plot_brain

print("=" * 70)
print("Structured Naming for Machine Learning Workflows")
print("=" * 70)

# Load sample data
data_path = Path(__file__).parent.parent / "sample_data" / "alpha_power_sample.parquet"
df = pd.read_parquet(data_path)

# Create output directory
output_dir = Path("ml_structured_output")
output_dir.mkdir(exist_ok=True)

print(f"\nOutput directory: {output_dir}")
print(f"Loaded {len(df['epoch'].unique())} epochs from sample data")

# Example 1: Single subject, multiple epochs
print("\n[Example 1] Single subject, multiple epochs with structured naming")
print("-" * 70)

subject_id = "sub01"
epochs_to_process = [0, 5, 10]

for epoch_num in epochs_to_process:
    epoch_data = df[df['epoch'] == epoch_num]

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

    # Create visualization with structured naming
    output = plot_brain(
        regions,
        np.array(values),
        save_path=str(output_dir / "alpha_analysis"),
        subject=subject_id,
        epoch=epoch_num,
        metric="alpha_power",
        cmap='YlOrRd',
        limits=[0.0, 0.5]
    )

    filename = Path(output).name
    print(f"  Epoch {epoch_num:3d}: {filename}")

# Example 2: Multiple conditions
print("\n[Example 2] Multiple conditions (rest vs task)")
print("-" * 70)

conditions = {
    'rest': [0, 1, 2],
    'task': [3, 4, 5]
}

for condition, epoch_nums in conditions.items():
    for epoch_num in epoch_nums:
        epoch_data = df[df['epoch'] == epoch_num]

        regions = []
        values = []
        for _, row in epoch_data.iterrows():
            ch_name = row['channel_name']
            if ch_name.endswith('-lh'):
                regions.append(f"ctx-lh-{ch_name.replace('-lh', '')}_")
            elif ch_name.endswith('-rh'):
                regions.append(f"ctx-rh-{ch_name.replace('-rh', '')}_")
            values.append(row['alpha_relative_power'])

        output = plot_brain(
            regions,
            np.array(values),
            save_path=str(output_dir / "condition_comparison"),
            subject="sub01",
            epoch=epoch_num,
            condition=condition,
            metric="alpha",
            limits=[0.0, 0.5]
        )

        filename = Path(output).name
        print(f"  {condition:4s} epoch {epoch_num:2d}: {filename}")

# Example 3: Multiple subjects (simulated)
print("\n[Example 3] Multiple subjects, single epoch")
print("-" * 70)

subjects = ['sub01', 'sub02', 'sub03']
epoch_num = 0
epoch_data = df[df['epoch'] == epoch_num]

# Prepare data once
regions = []
values_base = []
for _, row in epoch_data.iterrows():
    ch_name = row['channel_name']
    if ch_name.endswith('-lh'):
        regions.append(f"ctx-lh-{ch_name.replace('-lh', '')}_")
    elif ch_name.endswith('-rh'):
        regions.append(f"ctx-rh-{ch_name.replace('-rh', '')}_")
    values_base.append(row['alpha_relative_power'])

for subject in subjects:
    # Simulate subject variability
    values = np.array(values_base) + np.random.normal(0, 0.02, len(values_base))
    values = np.clip(values, 0, 1)

    output = plot_brain(
        regions,
        values,
        save_path=str(output_dir / "group_analysis"),
        subject=subject,
        epoch=epoch_num,
        condition="rest",
        metric="alpha",
        limits=[0.0, 0.5]
    )

    filename = Path(output).name
    print(f"  {subject}: {filename}")

# Example 4: Session-based naming
print("\n[Example 4] Multiple sessions (longitudinal study)")
print("-" * 70)

sessions = ['baseline', 'week1', 'week2']
epoch_num = 0

for session in sessions:
    epoch_data = df[df['epoch'] == epoch_num]

    regions = []
    values = []
    for _, row in epoch_data.iterrows():
        ch_name = row['channel_name']
        if ch_name.endswith('-lh'):
            regions.append(f"ctx-lh-{ch_name.replace('-lh', '')}_")
        elif ch_name.endswith('-rh'):
            regions.append(f"ctx-rh-{ch_name.replace('-rh', '')}_")
        values.append(row['alpha_relative_power'])

    output = plot_brain(
        regions,
        np.array(values),
        save_path=str(output_dir / "longitudinal"),
        subject="sub01",
        session=session,
        epoch=epoch_num,
        metric="alpha",
        limits=[0.0, 0.5]
    )

    filename = Path(output).name
    print(f"  {session:8s}: {filename}")

# Summary
print("\n" + "=" * 70)
print("SUMMARY")
print("=" * 70)

all_files = sorted(output_dir.glob("*.svg"))
print(f"Total files created: {len(all_files)}")
print(f"Output directory: {output_dir.absolute()}")

print("\nFile naming structure:")
print("  basename_sub-{subject}_ses-{session}_epoch-{epoch:04d}_cond-{condition}_atlas-{atlas}_metric-{metric}.svg")

print("\nBenefits for ML workflows:")
print("  • Easy sorting by subject, session, epoch")
print("  • Parseable metadata from filename")
print("  • Compatible with BIDS-like conventions")
print("  • Machine-readable for automated processing")

print("\nFile listing (first 10):")
for f in all_files[:10]:
    print(f"  {f.name}")
if len(all_files) > 10:
    print(f"  ... and {len(all_files) - 10} more")

print("\n✓ Examples complete!")
