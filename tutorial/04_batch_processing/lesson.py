"""
Lesson 04: Batch Processing

Learn to efficiently process multiple time points or conditions.

Topics covered:
- Loop-based batch processing
- Consistent parameters across batches
- Performance measurement
- Output organization
"""

import sys
from pathlib import Path
import numpy as np
import pandas as pd
import time

sys.path.insert(0, str(Path(__file__).parent.parent.parent))
from autocleaneeg_brainplot import plot_brain

output_dir = Path(__file__).parent / "output"
output_dir.mkdir(exist_ok=True)

print("=" * 70)
print("LESSON 04: Batch Processing")
print("=" * 70)

# Load sample data
data_path = Path(__file__).parent.parent.parent / "sample_data" / "alpha_power_sample.parquet"
df = pd.read_parquet(data_path)

print(f"\nLoaded {df['epoch'].nunique()} epochs from sample data")

# Section 1: Processing Multiple Epochs
print("\n[Section 1] Processing First 10 Epochs")
print("-" * 70)

epochs_to_process = range(10)
processing_times = []

start_time = time.time()

for epoch_num in epochs_to_process:
    epoch_start = time.time()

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

    # Create plot with consistent parameters
    output = plot_brain(
        regions,
        np.array(values),
        save_path=str(output_dir / f"batch_epoch_{epoch_num:02d}"),
        limits=[0.0, 0.5],  # Consistent limits crucial for comparison
        cmap='YlOrRd'
    )

    epoch_time = time.time() - epoch_start
    processing_times.append(epoch_time)

    if (epoch_num + 1) % 5 == 0 or epoch_num == list(epochs_to_process)[-1]:
        print(f"✓ Epoch {epoch_num}: {epoch_time:.3f}s")

total_time = time.time() - start_time

# Section 2: Performance Analysis
print("\n[Section 2] Performance Analysis")
print("-" * 70)

print(f"Total processing time: {total_time:.2f}s")
print(f"  Average per epoch: {np.mean(processing_times):.3f}s")
print(f"  Median: {np.median(processing_times):.3f}s")
print(f"  Min/Max: {np.min(processing_times):.3f}s / {np.max(processing_times):.3f}s")
print(f"  Throughput: {len(epochs_to_process)/total_time:.1f} epochs/second")

# Section 3: Naming Convention for Batch Processing
print("\n[Section 3] File Naming Patterns")
print("-" * 70)

all_outputs = sorted(output_dir.glob("batch_epoch_*.svg"))
print(f"Generated {len(all_outputs)} files with sequential names:")
print(f"  First: {all_outputs[0].name}")
print(f"  Last:  {all_outputs[-1].name}")
print("\nZero-padded numbering ensures proper sorting")

# Section 4: Best Practices
print("\n[Section 4] Best Practices for Batch Processing")
print("-" * 70)

print("✓ Use consistent color limits across all epochs")
print("✓ Use zero-padded numbers for proper sorting (epoch_00, epoch_01, ...)")
print("✓ Keep colormap consistent within a batch")
print("✓ Organize outputs in dedicated directories")
print("✓ Consider using structured naming (see Lesson 05)")

# Summary
print("\n" + "=" * 70)
print("LESSON 04 SUMMARY")
print("=" * 70)

all_outputs = list(output_dir.glob("*.svg"))
print(f"✓ Processed {len(all_outputs)} epochs")
print(f"✓ Average speed: {np.mean(processing_times):.3f}s per epoch")
print(f"✓ Output directory: {output_dir.absolute()}")

print("\nKey takeaways:")
print("  1. Batch processing is fast (~0.01s per epoch)")
print("  2. Consistent parameters enable fair comparison")
print("  3. Zero-padded numbering ensures proper file sorting")
print("  4. Organize outputs in dedicated directories")

print("\n" + "=" * 70)
print("Next: Run lesson 05 to learn about ML workflow naming")
print("  uv run python tutorial/05_ml_workflows/lesson.py")
print("=" * 70)
