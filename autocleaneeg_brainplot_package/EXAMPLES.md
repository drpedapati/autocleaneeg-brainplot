# AutoCleanEEG-BrainPlot Examples

## Example 1: Basic Brain Plot

```python
from autocleaneeg_brainplot import plot_brain
import numpy as np

# Define regions (DK atlas format)
regions = [
    'ctx-lh-bankssts_',
    'ctx-lh-caudalanteriorcingulate_',
    'ctx-lh-caudalmiddlefrontal_',
    'ctx-rh-bankssts_',
    'ctx-rh-caudalanteriorcingulate_',
    'ctx-rh-caudalmiddlefrontal_',
]

# Define values (e.g., alpha power, connectivity, etc.)
values = np.array([0.2, 0.5, 0.3, 0.4, 0.6, 0.25])

# Create plot
output = plot_brain(regions, values, save_path='example_basic')
print(f"Created: {output}")
```

## Example 2: Visualizing Alpha Power from MNE Data

```python
from autocleaneeg_brainplot import plot_brain
import pandas as pd
import numpy as np

# Load alpha power data (e.g., from parquet file)
df = pd.read_parquet('alpha_power_data.parquet')

# Get data for a specific epoch
epoch_data = df[df['epoch'] == 0]

# Map channel names to region format
regions = []
values = []
for _, row in epoch_data.iterrows():
    ch_name = row['channel_name']
    alpha_val = row['alpha_relative_power']
    
    # Convert to DK atlas format
    if ch_name.endswith('-lh'):
        region = f"ctx-lh-{ch_name.replace('-lh', '')}_"
    elif ch_name.endswith('-rh'):
        region = f"ctx-rh-{ch_name.replace('-rh', '')}_"
    else:
        continue
    
    regions.append(region)
    values.append(alpha_val)

# Create visualization
plot_brain(regions, np.array(values), 
           cmap='YlOrRd', 
           atlas='aparc',
           save_path='alpha_power_epoch_0',
           limits=[0.0, 0.5])
```

## Example 3: Batch Processing All Epochs

```python
from autocleaneeg_brainplot import plot_brain
import pandas as pd
import numpy as np
from pathlib import Path

# Load data
df = pd.read_parquet('alpha_power_data.parquet')

# Create output directory
output_dir = Path('brain_plots')
output_dir.mkdir(exist_ok=True)

# Process each epoch
for epoch_num in sorted(df['epoch'].unique()):
    epoch_data = df[df['epoch'] == epoch_num]
    
    # Prepare regions and values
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
    output = plot_brain(
        regions, 
        np.array(values),
        cmap='YlOrRd',
        atlas='aparc',
        save_path=str(output_dir / f'epoch_{epoch_num:03d}')
    )
    
    print(f"Epoch {epoch_num}: {output}")
```

## Example 4: Custom Colormap

```python
from autocleaneeg_brainplot import plot_brain
import numpy as np
import matplotlib.pyplot as plt

regions = ['ctx-lh-bankssts_', 'ctx-rh-bankssts_']
values = np.array([0.2, 0.5])

# Option 1: Use matplotlib colormap
plot_brain(regions, values, cmap='viridis', save_path='example_viridis')

# Option 2: Custom RGB colormap
custom_cmap = np.array([
    [0.0, 0.0, 1.0],  # Blue (low)
    [0.0, 1.0, 0.0],  # Green (medium)
    [1.0, 0.0, 0.0],  # Red (high)
])
plot_brain(regions, values, cmap=custom_cmap, save_path='example_custom')
```

## Example 5: Different Atlases

```python
from autocleaneeg_brainplot import plot_brain
import numpy as np

regions_dk = ['ctx-lh-bankssts_', 'ctx-rh-bankssts_']
values = np.array([0.2, 0.5])

# Desikan-Killiany (68 regions)
plot_brain(regions_dk, values, atlas='aparc', save_path='dk_atlas')

# Lausanne 120 regions
plot_brain(regions_dk, values, atlas='lausanne120', save_path='lausanne120')

# With subcortical regions
plot_brain(regions_dk, values, atlas='aparc_aseg', save_path='dk_aseg')
```

## Example 6: Setting Color Limits

```python
from autocleaneeg_brainplot import plot_brain
import numpy as np

regions = ['ctx-lh-bankssts_', 'ctx-rh-bankssts_']
values = np.array([-0.5, 0.3, 0.8])  # Some negative values

# Center colormap around zero
plot_brain(regions, values, 
           limits=[-1.0, 1.0],
           save_path='centered_colormap')

# Use data min/max (default)
plot_brain(regions, values, save_path='auto_limits')
```

## Example 7: Adjusting Image Size

```python
from autocleaneeg_brainplot import plot_brain
import numpy as np

regions = ['ctx-lh-bankssts_', 'ctx-rh-bankssts_']
values = np.array([0.2, 0.5])

# Smaller image (faster, less detail)
plot_brain(regions, values, scaling=0.05, save_path='small_image')

# Larger image (slower, more detail)
plot_brain(regions, values, scaling=0.2, save_path='large_image')

# Default (balanced)
plot_brain(regions, values, scaling=0.1, save_path='default_size')
```

## Example 8: Opening in Browser

```python
from autocleaneeg_brainplot import plot_brain
import numpy as np

regions = ['ctx-lh-bankssts_', 'ctx-rh-bankssts_']
values = np.array([0.2, 0.5])

# Automatically open in browser
plot_brain(regions, values, viewer=True, save_path='auto_open')
```
