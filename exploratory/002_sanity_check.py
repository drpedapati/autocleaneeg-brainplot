"""002_sanity_check.py - Verify data quality: duration, amplitude scale, NaNs, zero channels, clipping."""

import mne
import numpy as np
import os

data_file = os.path.join(os.path.dirname(os.path.dirname(__file__)), 
                         '1646_SLStructured_final_processed_data_dk_regions.set')

epochs = mne.io.read_epochs_eeglab(data_file, verbose=False)
epochs.load_data()
data = epochs.get_data()

# Duration check
duration_per_epoch = epochs.times[-1] - epochs.times[0]
sfreq = epochs.info['sfreq']
expected_samples = int(duration_per_epoch * sfreq)
actual_samples = data.shape[2]
duration_ok = abs(expected_samples - actual_samples) <= 1

# Amplitude scale check (pA·m² should be in range ~1e-12 to 1e-8 for MEG)
min_amp, max_amp = np.min(data), np.max(data)
amplitude_ok = -1e-8 < min_amp < max_amp < 1e-8

# NaN check
has_nans = np.isnan(data).any()

# Zero channels check
channel_means = np.mean(np.abs(data), axis=(0, 2))
zero_channels = np.sum(channel_means < 1e-15)

# Clipping check (values exactly at min/max indicate saturation)
at_min = np.sum(data == min_amp)
at_max = np.sum(data == max_amp)
has_clipping = (at_min > data.size * 0.001) or (at_max > data.size * 0.001)

print(f"Duration: {duration_per_epoch:.2f}s ({actual_samples} samples @ {sfreq}Hz) - {'✓' if duration_ok else '✗'}")
print(f"Amplitude scale: [{min_amp:.2e}, {max_amp:.2e}] pA·m² - {'✓' if amplitude_ok else '✗'}")
print(f"NaNs: {'✗ Found' if has_nans else '✓ None'}")
print(f"Zero channels: {zero_channels} - {'✗' if zero_channels > 0 else '✓'}")
print(f"Clipping: {'✗ Detected' if has_clipping else '✓ None'}")

summary_file = 'exploratory/002_sanity_check.txt'
os.makedirs('exploratory', exist_ok=True)
with open(summary_file, 'w') as f:
    f.write(f"Duration check: {'PASS' if duration_ok else 'FAIL'}\n")
    f.write(f"Amplitude scale check: {'PASS' if amplitude_ok else 'FAIL'}\n")
    f.write(f"NaN check: {'PASS' if not has_nans else 'FAIL'}\n")
    f.write(f"Zero channels: {zero_channels}\n")
    f.write(f"Clipping check: {'PASS' if not has_clipping else 'FAIL'}\n")

print(f"\nSummary saved: {summary_file}")
