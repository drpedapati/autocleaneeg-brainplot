"""007_compute_psd.py - Compute power spectral density per label per epoch (1-40 Hz)."""

import mne
import numpy as np
import os

data_file = os.path.join(os.path.dirname(os.path.dirname(__file__)), 
                         '1646_SLStructured_final_processed_data_dk_regions.set')

epochs = mne.io.read_epochs_eeglab(data_file, verbose=False)
epochs.load_data()

# PSD parameters
fmin, fmax = 1.0, 40.0
n_fft = int(epochs.info['sfreq'])  # 1 Hz resolution
n_overlap = n_fft // 2

# Compute PSD per epoch
psds_list = []
freqs_list = []

for epoch_idx in range(len(epochs)):
    psd, freqs = mne.time_frequency.psd_array_welch(
        epochs[epoch_idx].get_data()[0],  # Shape: (channels, time)
        sfreq=epochs.info['sfreq'],
        fmin=fmin,
        fmax=fmax,
        n_fft=n_fft,
        n_overlap=n_overlap,
        verbose=False
    )
    psds_list.append(psd)
    freqs_list.append(freqs)

psds = np.array(psds_list)  # Shape: (epochs, channels, frequencies)
freqs = freqs_list[0]

# Sanity checks
total_power = np.sum(psds, axis=2)  # Sum across frequencies
power_positive = np.all(total_power > 0)
power_stable = np.std(total_power) / np.mean(total_power) < 0.5  # CV < 50%

freq_resolution = freqs[1] - freqs[0] if len(freqs) > 1 else 0
freq_res_ok = 0.8 < freq_resolution < 1.2  # ≈ 1 Hz

# Check log-power smoothness (mean across channels)
log_psd = np.log10(psds + 1e-20)  # Add small value to avoid log(0)
log_psd_mean = np.mean(log_psd, axis=1)  # Average across channels
# Compute second derivative to check smoothness
smoothness = np.mean(np.abs(np.diff(log_psd_mean, n=2, axis=1)), axis=1)
smooth = np.mean(smoothness) < 0.1  # Threshold for smoothness

print(f"PSD computed: {psds.shape[0]} epochs × {psds.shape[1]} channels × {len(freqs)} frequencies")
print(f"Frequency range: {fmin}-{fmax} Hz | Resolution: {freq_resolution:.2f} Hz - {'✓' if freq_res_ok else '✗'}")
print(f"Total power positive: {'✓' if power_positive else '✗'}")
print(f"Power stable across epochs: {'✓' if power_stable else '✗'} (CV: {np.std(total_power)/np.mean(total_power):.2%})")
print(f"Log-power spectra smooth: {'✓' if smooth else '✗'} (mean 2nd deriv: {np.mean(smoothness):.3f})")

# Save summary
summary_file = 'exploratory/007_psd_summary.txt'
os.makedirs('exploratory', exist_ok=True)
with open(summary_file, 'w') as f:
    f.write(f"PSD shape: {psds.shape}\n")
    f.write(f"Frequency range: {fmin}-{fmax} Hz\n")
    f.write(f"Frequency resolution: {freq_resolution:.2f} Hz\n")
    f.write(f"Total power positive: {power_positive}\n")
    f.write(f"Power stable: {power_stable}\n")
    f.write(f"Log-power smooth: {smooth}\n")

print(f"\nSummary saved: {summary_file}")
