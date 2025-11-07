"""001_load_inspect.py - Load and inspect SET file structure."""

import mne
import numpy as np
import os

data_file = os.path.join(os.path.dirname(os.path.dirname(__file__)), 
                         '1646_SLStructured_final_processed_data_dk_regions.set')

epochs = mne.io.read_epochs_eeglab(data_file, verbose=False)
epochs.load_data()

data = epochs.get_data()
sfreq = epochs.info['sfreq']
duration_per_epoch = epochs.times[-1] - epochs.times[0]

print(f"Data: {data.shape[0]} epochs × {data.shape[1]} channels × {data.shape[2]:,} time points")
print(f"Units: pA·m² | Sample rate: {sfreq} Hz | Duration: {duration_per_epoch:.2f}s per epoch")
print(f"Amplitude range: [{np.min(data):.2e}, {np.max(data):.2e}] pA·m²")

summary_file = 'exploratory/001_summary.txt'
os.makedirs('exploratory', exist_ok=True)
with open(summary_file, 'w') as f:
    f.write(f"Epochs: {data.shape[0]}\n")
    f.write(f"Channels: {data.shape[1]}\n")
    f.write(f"Time points: {data.shape[2]}\n")
    f.write(f"Sample rate: {sfreq} Hz\n")
    f.write(f"Duration per epoch: {duration_per_epoch:.2f}s\n")
    f.write(f"Amplitude range: [{np.min(data):.2e}, {np.max(data):.2e}] pA·m²\n")

print(f"Summary saved: {summary_file}")
