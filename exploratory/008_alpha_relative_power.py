"""008_alpha_relative_power.py - Extract alpha band relative power per epoch per channel.

Rationale:
Alpha band (8-13 Hz) is a prominent EEG/MEG rhythm associated with relaxed wakefulness.
Relative power = alpha_power / total_power normalizes by total spectral power, making
values comparable across epochs and channels.

Equation:
  alpha_relative_power = sum(PSD[8:13 Hz]) / sum(PSD[1:40 Hz])

Where:
  - PSD[8:13 Hz] = power spectral density in alpha frequency range
  - PSD[1:40 Hz] = total power spectral density across full band
  - Result is dimensionless, ranges [0, 1]

Expected patterns:
  - Posterior regions (occipital, parietal) typically show higher alpha (0.2-0.4)
  - Frontal regions typically show lower alpha (0.05-0.15)
  - This reflects the posterior-dominant alpha rhythm in human brain
"""

import pandas as pd
import numpy as np
import os

# Load PSD data
psd_file = 'exploratory/007_psd_long.parquet'
df = pd.read_parquet(psd_file)

# Alpha band definition
alpha_min, alpha_max = 8.0, 13.0
total_min, total_max = 1.0, 40.0

# Compute relative power per epoch per channel
results = []
for epoch in df['epoch'].unique():
    epoch_data = df[df['epoch'] == epoch]
    
    for ch_name in epoch_data['channel_name'].unique():
        ch_data = epoch_data[epoch_data['channel_name'] == ch_name]
        
        # Alpha power: sum of power in 8-13 Hz range
        alpha_mask = (ch_data['frequency'] >= alpha_min) & (ch_data['frequency'] <= alpha_max)
        alpha_power = ch_data[alpha_mask]['power'].sum()
        
        # Total power: sum of power in 1-40 Hz range
        total_mask = (ch_data['frequency'] >= total_min) & (ch_data['frequency'] <= total_max)
        total_power = ch_data[total_mask]['power'].sum()
        
        # Relative power = alpha / total
        relative_power = alpha_power / total_power if total_power > 0 else 0.0
        
        results.append({
            'epoch': epoch,
            'channel_index': ch_data['channel_index'].iloc[0],
            'channel_name': ch_name,
            'alpha_power': alpha_power,
            'total_power': total_power,
            'alpha_relative_power': relative_power
        })

df_alpha = pd.DataFrame(results)

# Sanity checks
relative_power_valid = (df_alpha['alpha_relative_power'] >= 0).all() & (df_alpha['alpha_relative_power'] <= 1).all()

# Check posterior vs frontal pattern
posterior_regions = ['cuneus', 'lingual', 'pericalcarine', 'lateraloccipital', 
                     'superiorparietal', 'inferiorparietal', 'precuneus']
frontal_regions = ['superiorfrontal', 'rostralmiddlefrontal', 'caudalmiddlefrontal',
                   'parsopercularis', 'parstriangularis', 'parsorbitalis', 'frontalpole']

df_alpha['is_posterior'] = df_alpha['channel_name'].str.replace(r'-(lh|rh)$', '', regex=True).isin(posterior_regions)
df_alpha['is_frontal'] = df_alpha['channel_name'].str.replace(r'-(lh|rh)$', '', regex=True).isin(frontal_regions)

posterior_mean = df_alpha[df_alpha['is_posterior']]['alpha_relative_power'].mean()
frontal_mean = df_alpha[df_alpha['is_frontal']]['alpha_relative_power'].mean()
posterior_higher = posterior_mean > frontal_mean

print(f"Alpha relative power computed: {len(df_alpha):,} rows")
print(f"  - {df_alpha['epoch'].nunique()} epochs × {df_alpha['channel_name'].nunique()} channels")
print(f"  - Alpha band: {alpha_min}-{alpha_max} Hz")
print(f"  - Total band: {total_min}-{total_max} Hz")
print(f"\nSanity checks:")
print(f"  Relative power in [0, 1]: {'✓' if relative_power_valid else '✗'}")
print(f"  Posterior mean alpha: {posterior_mean:.3f}")
print(f"  Frontal mean alpha: {frontal_mean:.3f}")
print(f"  Posterior > Frontal: {'✓' if posterior_higher else '✗'}")

# Save parquet
output_file = 'exploratory/008_alpha_relative_power.parquet'
df_alpha[['epoch', 'channel_index', 'channel_name', 'alpha_relative_power']].to_parquet(
    output_file, compression='snappy', index=False
)

print(f"\nSaved: {output_file} ({os.path.getsize(output_file) / 1024:.2f} KB)")

# Create sample CSV
sample_file = 'exploratory/008_alpha_sample.csv'
df_alpha.head(30)[['epoch', 'channel_index', 'channel_name', 'alpha_relative_power']].to_csv(
    sample_file, index=False
)
print(f"Sample CSV: {sample_file}")
