"""004_plot_two_segments.py - Plot all channels for two epochs."""

import mne
import matplotlib.pyplot as plt
import numpy as np
import os

data_file = os.path.join(os.path.dirname(os.path.dirname(__file__)), 
                         '1646_SLStructured_final_processed_data_dk_regions.set')

epochs = mne.io.read_epochs_eeglab(data_file, verbose=False)
epochs.load_data()

# Select two epochs
epoch_indices = [0, 1]
fig, axes = plt.subplots(2, 1, figsize=(14, 10))

for idx, epoch_idx in enumerate(epoch_indices):
    data = epochs[epoch_idx].get_data()[0]  # Shape: (channels, time)
    times = epochs[epoch_idx].times
    
    ax = axes[idx]
    for ch_idx in range(data.shape[0]):
        offset = ch_idx * 2e-10
        ax.plot(times, data[ch_idx] + offset, linewidth=0.5, alpha=0.7)
    
    ax.set_title(f'Epoch {epoch_idx} - All 68 Channels')
    ax.set_xlabel('Time (s)')
    ax.set_ylabel('Amplitude (pA·m²)')
    ax.grid(True, alpha=0.3)

plt.tight_layout()
output_file = 'exploratory/004_two_segments.png'
plt.savefig(output_file, dpi=150, bbox_inches='tight')
plt.close()

print(f"Plot saved: {output_file}")
