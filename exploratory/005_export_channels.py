"""005_export_channels.py - Export channel names to CSV."""

import mne
import pandas as pd
import os

data_file = os.path.join(os.path.dirname(os.path.dirname(__file__)), 
                         '1646_SLStructured_final_processed_data_dk_regions.set')

epochs = mne.io.read_epochs_eeglab(data_file, verbose=False)
epochs.load_data()

# Create DataFrame with channel information
df = pd.DataFrame({
    'channel_index': range(len(epochs.ch_names)),
    'channel_name': epochs.ch_names
})

# Add hemisphere and region info if parseable
df['hemisphere'] = df['channel_name'].str.extract(r'-(lh|rh)$')
df['region'] = df['channel_name'].str.replace(r'-(lh|rh)$', '', regex=True)

output_file = 'exploratory/005_channels.csv'
df.to_csv(output_file, index=False)

print(f"Exported {len(df)} channels to: {output_file}")
print(f"\nFirst 10 channels:")
print(df.head(10).to_string(index=False))
