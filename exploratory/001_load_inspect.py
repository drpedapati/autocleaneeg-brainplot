"""
001_load_inspect.py

Step 1: Load and inspect raw SET file
- Define data structure (time × channel, units = pA·m²)
- Confirm sample rate, duration, and amplitude range
"""

import mne
import numpy as np
import os

# File path
data_file = os.path.join(os.path.dirname(os.path.dirname(__file__)), 
                         '1646_SLStructured_final_processed_data_dk_regions.set')

print("=" * 80)
print("Step 1: Loading and Inspecting SET File")
print("=" * 80)

# Load the SET file (contains epochs, not raw data)
print(f"\nLoading file: {data_file}")
try:
    epochs = mne.io.read_epochs_eeglab(data_file, verbose=False)
    epochs.load_data()  # Load data into memory
    print("✓ File loaded successfully (epochs format)")
    print(f"  - Number of epochs: {len(epochs)}")
except Exception as e:
    print(f"✗ Error loading file: {e}")
    raise

# Basic information
print("\n" + "=" * 80)
print("DATA STRUCTURE")
print("=" * 80)
data = epochs.get_data()
print(f"Data shape: {data.shape}")
print(f"  - Epochs: {data.shape[0]}")
print(f"  - Channels: {data.shape[1]}")
print(f"  - Time points per epoch: {data.shape[2]:,}")
print(f"Units: pA·m² (picoamperes × square meters)")
print(f"Data type: {data.dtype}")

# Sample rate
print("\n" + "=" * 80)
print("SAMPLE RATE")
print("=" * 80)
sfreq = epochs.info['sfreq']
print(f"Sample rate: {sfreq} Hz")

# Duration
print("\n" + "=" * 80)
print("DURATION")
print("=" * 80)
duration_per_epoch = epochs.times[-1] - epochs.times[0]
total_duration = duration_per_epoch * len(epochs)
total_duration_min = total_duration / 60
print(f"Duration per epoch: {duration_per_epoch:.2f} seconds")
print(f"Total duration (all epochs): {total_duration:.2f} seconds ({total_duration_min:.2f} minutes)")
print(f"Time range per epoch: {epochs.times[0]:.3f} s to {epochs.times[-1]:.3f} s")

# Amplitude range
print("\n" + "=" * 80)
print("AMPLITUDE RANGE")
print("=" * 80)
data = epochs.get_data()
min_amplitude = np.min(data)
max_amplitude = np.max(data)
mean_amplitude = np.mean(data)
std_amplitude = np.std(data)

print(f"Minimum amplitude: {min_amplitude:.2e} pA·m²")
print(f"Maximum amplitude: {max_amplitude:.2e} pA·m²")
print(f"Mean amplitude: {mean_amplitude:.2e} pA·m²")
print(f"Std deviation: {std_amplitude:.2e} pA·m²")
print(f"Amplitude range: [{min_amplitude:.2e}, {max_amplitude:.2e}] pA·m²")

# Channel information
print("\n" + "=" * 80)
print("CHANNEL INFORMATION")
print("=" * 80)
print(f"Number of channels: {len(epochs.ch_names)}")
print(f"Channel names (first 10): {epochs.ch_names[:10]}")
if len(epochs.ch_names) > 10:
    print(f"... and {len(epochs.ch_names) - 10} more")

# Channel types
if hasattr(epochs.info, 'chs'):
    ch_types = [epochs.info['chs'][i]['kind'] for i in range(len(epochs.ch_names))]
    unique_types = list(set(ch_types))
    print(f"\nChannel types: {unique_types}")

# Summary
print("\n" + "=" * 80)
print("SUMMARY")
print("=" * 80)
print(f"✓ Data structure: {data.shape[0]} epochs × {data.shape[1]} channels × {data.shape[2]:,} time points")
print(f"✓ Units: pA·m²")
print(f"✓ Sample rate: {sfreq} Hz")
print(f"✓ Duration per epoch: {duration_per_epoch:.2f} s")
print(f"✓ Total duration: {total_duration:.2f} s ({total_duration_min:.2f} min)")
print(f"✓ Amplitude range: [{min_amplitude:.2e}, {max_amplitude:.2e}] pA·m²")
print("=" * 80)

# Save summary to file
summary_file = 'exploratory/001_summary.txt'
os.makedirs('exploratory', exist_ok=True)
with open(summary_file, 'w') as f:
    f.write("Step 1: Load and Inspect Epochs File\n")
    f.write("=" * 80 + "\n\n")
    f.write(f"Data structure: {data.shape[0]} epochs × {data.shape[1]} channels × {data.shape[2]:,} time points\n")
    f.write(f"Units: pA·m² (picoamperes × square meters)\n")
    f.write(f"Sample rate: {sfreq} Hz\n")
    f.write(f"Duration per epoch: {duration_per_epoch:.2f} seconds\n")
    f.write(f"Total duration: {total_duration:.2f} seconds ({total_duration_min:.2f} minutes)\n")
    f.write(f"Time range per epoch: {epochs.times[0]:.3f} s to {epochs.times[-1]:.3f} s\n")
    f.write(f"Amplitude range: [{min_amplitude:.2e}, {max_amplitude:.2e}] pA·m²\n")
    f.write(f"Mean amplitude: {mean_amplitude:.2e} pA·m²\n")
    f.write(f"Std deviation: {std_amplitude:.2e} pA·m²\n")
    f.write(f"Number of channels: {len(epochs.ch_names)}\n")
    f.write(f"Channel names: {', '.join(epochs.ch_names)}\n")

print(f"\n✓ Summary saved to: {summary_file}")
