# CSV Templates for AutoCleanEEG-BrainPlot

This directory contains CSV templates for each atlas showing the exact region name format required.

## Available Templates

- `aparc_template.csv` - Desikan-Killiany cortical atlas (68 regions)
- `aparc_aseg_template.csv` - DK + subcortical regions (82 regions)
- `lausanne120_template.csv` - Cammoun 120 sub-parcellation (120 regions)
- `lausanne120_aseg_template.csv` - Lausanne120 + subcortical (134 regions)
- `lausanne250_template.csv` - Cammoun 250 sub-parcellation (250 regions)
- `wbb47_template.csv` - Walker-von Bonin & Bailey macaque atlas (39 regions)

## How to Use

1. **Open the template** for your atlas (e.g., `aparc_template.csv`)

2. **Keep the `region_name` column EXACTLY as shown** - these are the exact strings needed

3. **Replace the `value` column** with your actual data

4. **Load and use**:
   ```python
   import pandas as pd
   from autocleaneeg_brainplot import plot_brain
   
   # Load your data
   df = pd.read_csv('templates/aparc_template.csv', comment='#')
   
   # Extract regions and values
   regions = df['region_name'].values
   values = df['value'].values
   
   # Create plot
   plot_brain(regions, values, atlas='aparc', save_path='output')
   ```

## Region Name Format

- **Left hemisphere**: `ctx-lh-{region_name}_` (e.g., `ctx-lh-bankssts_`)
- **Right hemisphere**: `ctx-rh-{region_name}_` (e.g., `ctx-rh-bankssts_`)
- **Note**: The trailing underscore `_` is required for `aparc`, `aparc_aseg`, and `wbb47` atlases

## Example

```csv
region_name,value,notes
ctx-lh-bankssts_,0.250,example
ctx-rh-bankssts_,0.350,example
ctx-lh-caudalanteriorcingulate_,0.450,example
```

## Important Notes

- Region names are case-sensitive
- The underscore suffix is required for certain atlases
- All regions in the template must be included (you can set unused regions to 0.0)
- Values can be any numeric type (float, int)
