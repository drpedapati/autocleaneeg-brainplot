# Alpha PSD Data Visualization Test - Results

## ✅ Test Completed Successfully

**Date**: Current session  
**Data Source**: `exploratory/008_alpha_relative_power.parquet`  
**Total Images Generated**: 66 SVG files  
**Output Directory**: `test_alpha_psd/`  
**Total Size**: 15MB

## Test Results

### Data Summary
- **Total epochs**: 66 (epochs 0-65)
- **Channels per epoch**: 68 (DK atlas regions)
- **Alpha power range**: [0.064, 0.291]
- **Alpha power mean**: 0.141

### Performance
- **Total time**: 0.561s
- **Data loading**: 0.063s
- **Plot generation**: 0.498s
- **Average per plot**: 0.008s
- **Median per plot**: 0.007s
- **Throughput**: 132.6 plots/second

### Generated Files
All 66 SVG files are in `test_alpha_psd/`:
- `alpha_psd_epoch_000_aparc.svg` through `alpha_psd_epoch_065_aparc.svg`
- Each file: ~223KB (SVG format, scalable vector graphics)
- Colormap: YlOrRd (yellow-orange-red)
- Limits: [0.0, 0.5] (alpha relative power range)

## Visualization Details

- **Atlas**: Desikan-Killiany (aparc) - 68 regions
- **Colormap**: YlOrRd (yellow = low, red = high alpha power)
- **Format**: SVG (vector graphics, scalable)
- **Regions mapped**: All 68 DK atlas regions per epoch

## Comparison

- **nilearn estimate**: ~66 minutes (66 epochs × 60s)
- **autocleaneeg-brainplot**: 0.561s
- **Speedup**: ~7,000x faster!

## File Verification

✓ All 66 SVG files created successfully  
✓ Files contain colored brain regions  
✓ Proper region mapping (68 DK regions)  
✓ Consistent file sizes (~223KB each)  
✓ Ready for viewing in browsers or conversion to PNG/PDF

## Usage Example

```python
from autocleaneeg_brainplot import plot_brain
import pandas as pd
import numpy as np

# Load your alpha PSD data
df = pd.read_parquet('alpha_power_data.parquet')

# Process each epoch
for epoch_num in df['epoch'].unique():
    epoch_data = df[df['epoch'] == epoch_num]
    
    # Map to region format
    regions = []
    values = []
    for _, row in epoch_data.iterrows():
        ch_name = row['channel_name']
        if ch_name.endswith('-lh'):
            regions.append(f"ctx-lh-{ch_name.replace('-lh', '')}_")
        elif ch_name.endswith('-rh'):
            regions.append(f"ctx-rh-{ch_name.replace('-rh', '')}_")
        values.append(row['alpha_relative_power'])
    
    # Create plot
    plot_brain(regions, np.array(values), 
               cmap='YlOrRd', atlas='aparc',
               save_path=f'alpha_psd_epoch_{epoch_num:03d}',
               limits=[0.0, 0.5])
```

## ✅ Test Successful!

All 66 epochs visualized successfully in under 1 second!
