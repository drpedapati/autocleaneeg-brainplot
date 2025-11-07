"""006_dk_atlas_reference.py - Create DK Atlas reference with full names, short names, and channel names."""

import mne
import pandas as pd
import os

# DK Atlas formal definitions (from Desikan et al., 2006 and FreeSurfer documentation)
dk_regions = {
    'bankssts': {'full_name': 'Banks of the Superior Temporal Sulcus', 'short': 'bankssts'},
    'caudalanteriorcingulate': {'full_name': 'Caudal Anterior Cingulate', 'short': 'caudalanteriorcingulate'},
    'caudalmiddlefrontal': {'full_name': 'Caudal Middle Frontal', 'short': 'caudalmiddlefrontal'},
    'cuneus': {'full_name': 'Cuneus', 'short': 'cuneus'},
    'entorhinal': {'full_name': 'Entorhinal', 'short': 'entorhinal'},
    'fusiform': {'full_name': 'Fusiform', 'short': 'fusiform'},
    'inferiorparietal': {'full_name': 'Inferior Parietal', 'short': 'inferiorparietal'},
    'inferiortemporal': {'full_name': 'Inferior Temporal', 'short': 'inferiortemporal'},
    'isthmuscingulate': {'full_name': 'Isthmus Cingulate', 'short': 'isthmuscingulate'},
    'lateraloccipital': {'full_name': 'Lateral Occipital', 'short': 'lateraloccipital'},
    'lateralorbitofrontal': {'full_name': 'Lateral Orbitofrontal', 'short': 'lateralorbitofrontal'},
    'lingual': {'full_name': 'Lingual', 'short': 'lingual'},
    'medialorbitofrontal': {'full_name': 'Medial Orbitofrontal', 'short': 'medialorbitofrontal'},
    'middletemporal': {'full_name': 'Middle Temporal', 'short': 'middletemporal'},
    'parahippocampal': {'full_name': 'Parahippocampal', 'short': 'parahippocampal'},
    'paracentral': {'full_name': 'Paracentral', 'short': 'paracentral'},
    'parsopercularis': {'full_name': 'Pars Opercularis', 'short': 'parsopercularis'},
    'parsorbitalis': {'full_name': 'Pars Orbitalis', 'short': 'parsorbitalis'},
    'parstriangularis': {'full_name': 'Pars Triangularis', 'short': 'parstriangularis'},
    'pericalcarine': {'full_name': 'Pericalcarine', 'short': 'pericalcarine'},
    'postcentral': {'full_name': 'Postcentral', 'short': 'postcentral'},
    'posteriorcingulate': {'full_name': 'Posterior Cingulate', 'short': 'posteriorcingulate'},
    'precentral': {'full_name': 'Precentral', 'short': 'precentral'},
    'precuneus': {'full_name': 'Precuneus', 'short': 'precuneus'},
    'rostralanteriorcingulate': {'full_name': 'Rostral Anterior Cingulate', 'short': 'rostralanteriorcingulate'},
    'rostralmiddlefrontal': {'full_name': 'Rostral Middle Frontal', 'short': 'rostralmiddlefrontal'},
    'superiorfrontal': {'full_name': 'Superior Frontal', 'short': 'superiorfrontal'},
    'superiorparietal': {'full_name': 'Superior Parietal', 'short': 'superiorparietal'},
    'superiortemporal': {'full_name': 'Superior Temporal', 'short': 'superiortemporal'},
    'supramarginal': {'full_name': 'Supramarginal', 'short': 'supramarginal'},
    'frontalpole': {'full_name': 'Frontal Pole', 'short': 'frontalpole'},
    'temporalpole': {'full_name': 'Temporal Pole', 'short': 'temporalpole'},
    'transversetemporal': {'full_name': 'Transverse Temporal', 'short': 'transversetemporal'},
    'insula': {'full_name': 'Insula', 'short': 'insula'},
}

data_file = os.path.join(os.path.dirname(os.path.dirname(__file__)), 
                         '1646_SLStructured_final_processed_data_dk_regions.set')

epochs = mne.io.read_epochs_eeglab(data_file, verbose=False)
epochs.load_data()

# Build reference dataframe
rows = []
for ch_name in epochs.ch_names:
    region = ch_name.replace('-lh', '').replace('-rh', '')
    hemisphere = 'lh' if '-lh' in ch_name else 'rh'
    
    if region in dk_regions:
        rows.append({
            'channel_name': ch_name,
            'region_short': dk_regions[region]['short'],
            'region_full': dk_regions[region]['full_name'],
            'hemisphere': hemisphere,
            'hemisphere_full': 'Left Hemisphere' if hemisphere == 'lh' else 'Right Hemisphere'
        })
    else:
        rows.append({
            'channel_name': ch_name,
            'region_short': region,
            'region_full': region.replace('-', ' ').title(),
            'hemisphere': hemisphere,
            'hemisphere_full': 'Left Hemisphere' if hemisphere == 'lh' else 'Right Hemisphere'
        })

df = pd.DataFrame(rows)
df = df.sort_values(['region_short', 'hemisphere'])

output_file = 'exploratory/006_dk_atlas_reference.csv'
df.to_csv(output_file, index=False)

print(f"DK Atlas reference exported: {output_file}")
print(f"\nTotal regions: {len(df)} channels ({len(df)//2} regions × 2 hemispheres)")
print(f"\nFirst 10 entries:")
print(df.head(10).to_string(index=False))
