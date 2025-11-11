"""Test that the tutorial code examples work correctly."""

import sys
from pathlib import Path
import numpy as np

# Add package to path
sys.path.insert(0, str(Path(__file__).parent.parent))

print("Testing Tutorial Code Examples")
print("=" * 60)

# Test 1: Simple example from tutorial
print("\n[Test 1] Simple 4-region example...")
try:
    from autocleaneeg_brainplot import plot_brain

    regions = [
        'ctx-lh-bankssts_',
        'ctx-rh-bankssts_',
        'ctx-lh-superiorfrontal_',
        'ctx-rh-superiorfrontal_'
    ]
    values = np.array([0.2, 0.25, 0.15, 0.18])

    output_path = plot_brain(
        regions,
        values,
        save_path='test_tutorial_simple',
        cmap='YlOrRd'
    )
    print(f"✓ Success! Created: {Path(output_path).name}")
except Exception as e:
    print(f"✗ Failed: {e}")
    sys.exit(1)

# Test 2: Loading and processing sample data
print("\n[Test 2] Loading sample data...")
try:
    import pandas as pd

    df = pd.read_parquet('sample_data/alpha_power_sample.parquet')
    epoch_0 = df[df['epoch'] == 0]

    regions = []
    values = []
    for _, row in epoch_0.iterrows():
        ch_name = row['channel_name']
        if ch_name.endswith('-lh'):
            regions.append(f"ctx-lh-{ch_name.replace('-lh', '')}_")
        elif ch_name.endswith('-rh'):
            regions.append(f"ctx-rh-{ch_name.replace('-rh', '')}_")
        values.append(row['alpha_relative_power'])

    output = plot_brain(
        regions,
        np.array(values),
        save_path='test_tutorial_alpha',
        cmap='YlOrRd',
        limits=[0.0, 0.5]
    )
    print(f"✓ Success! Processed {len(regions)} regions")
    print(f"  Created: {Path(output).name}")
except Exception as e:
    print(f"✗ Failed: {e}")
    sys.exit(1)

# Test 3: Different colormaps
print("\n[Test 3] Testing different colormaps...")
try:
    colormaps = ['viridis', 'plasma', 'coolwarm']
    for cmap in colormaps:
        output = plot_brain(
            regions,
            np.array(values),
            save_path=f'test_tutorial_{cmap}',
            cmap=cmap,
            limits=[0.0, 0.5]
        )
        print(f"✓ {cmap}: {Path(output).name}")
except Exception as e:
    print(f"✗ Failed: {e}")
    sys.exit(1)

# Test 4: Batch processing concept
print("\n[Test 4] Mini batch processing (3 epochs)...")
try:
    test_epochs = [0, 1, 2]
    outputs = []

    for epoch_num in test_epochs:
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
            save_path=f'test_tutorial_batch_epoch_{epoch_num:03d}',
            cmap='YlOrRd',
            limits=[0.0, 0.5]
        )
        outputs.append(output)

    print(f"✓ Success! Processed {len(outputs)} epochs")
except Exception as e:
    print(f"✗ Failed: {e}")
    sys.exit(1)

print("\n" + "=" * 60)
print("✓ All tutorial code examples work correctly!")
print("\nGenerated test files:")
import glob
test_files = glob.glob("test_tutorial_*.svg")
for f in sorted(test_files)[:5]:
    print(f"  - {f}")
if len(test_files) > 5:
    print(f"  ... and {len(test_files) - 5} more")
