"""
Lesson 05: Machine Learning Workflows

Learn to use structured file naming for ML applications.

Topics covered:
- Structured naming with metadata
- Subject/session/condition organization
- Parseable filenames
- Multi-subject processing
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
print("LESSON 05: Machine Learning Workflows")
print("=" * 70)

# Load sample data
data_path = Path(__file__).parent.parent.parent / "sample_data" / "alpha_power_sample.parquet"
df = pd.read_parquet(data_path)

# Section 1: Basic Structured Naming
print("\n[Section 1] Structured Naming with Epoch")
print("-" * 70)

for epoch_num in [0, 5]:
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
        save_path=str(output_dir / "analysis"),
        epoch=epoch_num,
        metric="alpha",
        limits=[0.0, 0.5]
    )

    print(f"✓ Epoch {epoch_num}: {Path(output).name}")

# Section 2: Subject-Level Organization
print("\n[Section 2] Multi-Subject Dataset")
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
    # Simulate slight subject variability
    values = np.array(values_base) + np.random.normal(0, 0.01, len(values_base))
    values = np.clip(values, 0, 1)

    output = plot_brain(
        regions,
        values,
        save_path=str(output_dir / "group"),
        subject=subject,
        epoch=epoch_num,
        metric="alpha",
        limits=[0.0, 0.5]
    )

    print(f"✓ {subject}: {Path(output).name}")

# Section 3: Condition Comparison
print("\n[Section 3] Experimental Conditions")
print("-" * 70)

conditions = {'rest': 0, 'task': 1}

for condition, epoch_num in conditions.items():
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
        save_path=str(output_dir / "conditions"),
        subject="sub01",
        condition=condition,
        metric="alpha",
        limits=[0.0, 0.5]
    )

    print(f"✓ {condition:4s}: {Path(output).name}")

# Section 4: Parsing Filenames
print("\n[Section 4] Parsing Structured Filenames")
print("-" * 70)

print("Structured filenames contain parseable metadata:")
print("  Format: basename_sub-{subject}_epoch-{NNNN}_cond-{condition}_atlas-{atlas}_metric-{metric}.svg")

all_files = list(output_dir.glob("*.svg"))
example_file = all_files[0].name

print(f"\nExample: {example_file}")
print("  Metadata extraction:")

import re
patterns = {
    'subject': r'sub-([^_]+)',
    'epoch': r'epoch-(\d{4})',
    'condition': r'cond-([^_]+)',
    'metric': r'metric-([^_.]+)'
}

for key, pattern in patterns.items():
    match = re.search(pattern, example_file)
    if match:
        print(f"    {key}: {match.group(1)}")

# Summary
print("\n" + "=" * 70)
print("LESSON 05 SUMMARY")
print("=" * 70)

all_outputs = list(output_dir.glob("*.svg"))
print(f"✓ Created {len(all_outputs)} ML-organized files")
print(f"✓ Output directory: {output_dir.absolute()}")

print("\nFile naming benefits:")
print("  • Sortable: Zero-padded epoch numbers")
print("  • Parseable: Extract metadata from filename")
print("  • Organized: Easy grouping by subject/condition")
print("  • BIDS-like: Compatible with neuroimaging standards")

print("\nUse cases:")
print("  • Training ML models on brain images")
print("  • Organizing large multi-subject datasets")
print("  • Automated data pipelines")
print("  • Cross-condition comparisons")

print("\n" + "=" * 70)
print("Tutorial complete! You've learned:")
print("  01. Basic usage and region naming")
print("  02. Working with real neuroimaging data")
print("  03. Customization with colormaps and atlases")
print("  04. Efficient batch processing")
print("  05. ML-ready structured file naming")
print("=" * 70)
