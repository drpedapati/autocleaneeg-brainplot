"""007_compute_psd.py - Compute PSD per label per epoch, output long format parquet."""

import mne
import numpy as np
import pandas as pd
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
for epoch_idx in range(len(epochs)):
    psd, freqs = mne.time_frequency.psd_array_welch(
        epochs[epoch_idx].get_data()[0],
        sfreq=epochs.info['sfreq'],
        fmin=fmin,
        fmax=fmax,
        n_fft=n_fft,
        n_overlap=n_overlap,
        verbose=False
    )
    psds_list.append(psd)

psds = np.array(psds_list)  # Shape: (epochs, channels, frequencies)

# Convert to long format
rows = []
for epoch_idx in range(psds.shape[0]):
    for ch_idx in range(psds.shape[1]):
        for freq_idx in range(psds.shape[2]):
            rows.append({
                'epoch': epoch_idx,
                'channel_index': ch_idx,
                'channel_name': epochs.ch_names[ch_idx],
                'frequency': freqs[freq_idx],
                'power': psds[epoch_idx, ch_idx, freq_idx]
            })

df = pd.DataFrame(rows)

# Save as parquet
output_file = 'exploratory/007_psd_long.parquet'
df.to_parquet(output_file, compression='snappy', index=False)

print(f"PSD computed: {len(df):,} rows")
print(f"  - {psds.shape[0]} epochs × {psds.shape[1]} channels × {len(freqs)} frequencies")
print(f"  - Frequency range: {fmin}-{fmax} Hz, resolution: {freqs[1]-freqs[0]:.2f} Hz")
print(f"Saved: {output_file} ({os.path.getsize(output_file) / 1024 / 1024:.2f} MB)")
