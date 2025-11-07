"""009_visualize_alpha.py - Visualize alpha relative power with heatmap showing posterior vs frontal pattern."""

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import os

# Load alpha relative power data
df = pd.read_parquet('exploratory/008_alpha_relative_power.parquet')

# Identify posterior and frontal regions
posterior_regions = ['cuneus', 'lingual', 'pericalcarine', 'lateraloccipital', 
                     'superiorparietal', 'inferiorparietal', 'precuneus']
frontal_regions = ['superiorfrontal', 'rostralmiddlefrontal', 'caudalmiddlefrontal',
                   'parsopercularis', 'parstriangularis', 'parsorbitalis', 'frontalpole']

df['region_base'] = df['channel_name'].str.replace(r'-(lh|rh)$', '', regex=True)
df['region_type'] = 'other'
df.loc[df['region_base'].isin(posterior_regions), 'region_type'] = 'posterior'
df.loc[df['region_base'].isin(frontal_regions), 'region_type'] = 'frontal'

# Create pivot table: channels (rows) × epochs (columns)
pivot = df.pivot_table(
    values='alpha_relative_power',
    index='channel_name',
    columns='epoch',
    aggfunc='mean'
)

# Sort channels: posterior first, then frontal, then others
region_order = df.groupby('channel_name')['region_type'].first()
pivot = pivot.loc[region_order.sort_values(key=lambda x: x.map({'posterior': 0, 'frontal': 1, 'other': 2})).index]

# Create figure with subplots
fig, axes = plt.subplots(2, 1, figsize=(16, 12))

# Heatmap: channels × epochs
im1 = axes[0].imshow(pivot.values, aspect='auto', cmap='YlOrRd', vmin=0, vmax=0.3)
axes[0].set_title('Alpha Relative Power: Channels × Epochs', fontsize=14, fontweight='bold')
axes[0].set_xlabel('Epoch')
axes[0].set_ylabel('Channel')
axes[0].set_yticks(range(len(pivot.index)))
axes[0].set_yticklabels(pivot.index, fontsize=6)
plt.colorbar(im1, ax=axes[0], label='Alpha Relative Power')

# Bar plot: mean alpha by region type
region_means = df.groupby('region_type')['alpha_relative_power'].mean().sort_values(ascending=False)
colors = ['#d73027' if r == 'posterior' else '#4575b4' if r == 'frontal' else '#999999' 
          for r in region_means.index]
bars = axes[1].bar(region_means.index, region_means.values, color=colors, alpha=0.7, edgecolor='black')
axes[1].set_title('Mean Alpha Relative Power by Region Type', fontsize=14, fontweight='bold')
axes[1].set_ylabel('Alpha Relative Power')
axes[1].set_ylim(0, max(region_means.values) * 1.2)
axes[1].grid(axis='y', alpha=0.3)

# Add value labels on bars
for bar in bars:
    height = bar.get_height()
    axes[1].text(bar.get_x() + bar.get_width()/2., height,
                f'{height:.3f}',
                ha='center', va='bottom', fontweight='bold')

plt.tight_layout()
output_file = 'exploratory/009_alpha_heatmap.png'
plt.savefig(output_file, dpi=150, bbox_inches='tight')
plt.close()

print(f"Visualization saved: {output_file}")
print(f"\nRegion means:")
for region, mean_val in region_means.items():
    print(f"  {region}: {mean_val:.3f}")
