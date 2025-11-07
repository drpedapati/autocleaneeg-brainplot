"""003_segment_epochs.py - Segment continuous data into fixed-length epochs."""

import mne
import numpy as np
import os

data_file = os.path.join(os.path.dirname(os.path.dirname(__file__)), 
                         '1646_SLStructured_final_processed_data_dk_regions.set')

epochs = mne.io.read_epochs_eeglab(data_file, verbose=False)
epochs.load_data()

# Convert epochs to continuous raw
raw = epochs.copy().get_data().reshape(epochs.get_data().shape[1], -1)
info = epochs.info.copy()
raw = mne.io.RawArray(raw, info)

# Segment parameters
epoch_length = 2.0  # seconds
tmin = 0.0
overlap = 0.0  # non-overlapping

# Create fixed-length epochs
new_epochs = mne.make_fixed_length_epochs(raw, duration=epoch_length, 
                                           overlap=overlap, preload=True)

# Verification
n_epochs = len(new_epochs)
expected_epochs = int(raw.times[-1] / epoch_length)
duration_per_epoch = new_epochs.times[-1] - new_epochs.times[0]
epoch_lengths = [len(new_epochs[i]) for i in range(n_epochs)]
all_same_length = len(set(epoch_lengths)) == 1

# Time continuity check
first_times = [new_epochs[i].times[0] for i in range(n_epochs)]
time_diffs = np.diff(first_times)
# Check if differences are consistent (non-overlapping means all should be ~same)
time_continuous = len(set(np.round(time_diffs[:-1], decimals=2))) == 1 if len(time_diffs) > 1 else True

print(f"Epoch length: {epoch_length}s")
print(f"Number of epochs: {n_epochs} (expected: ~{expected_epochs}) - {'✓' if abs(n_epochs - expected_epochs) <= 1 else '✗'}")
print(f"All epochs same length: {'✓' if all_same_length else '✗'} ({duration_per_epoch:.3f}s)")
print(f"Time continuity: {'✓' if time_continuous else '✗'}")

summary_file = 'exploratory/003_segmentation.txt'
os.makedirs('exploratory', exist_ok=True)
with open(summary_file, 'w') as f:
    f.write(f"Epoch length: {epoch_length}s\n")
    f.write(f"Number of epochs: {n_epochs}\n")
    f.write(f"Expected epochs: ~{expected_epochs}\n")
    f.write(f"All same length: {all_same_length}\n")
    f.write(f"Time continuity: {time_continuous}\n")

print(f"\nSummary saved: {summary_file}")
