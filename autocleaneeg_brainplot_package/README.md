# AutoCleanEEG-BrainPlot

**Fast SVG-based brain visualization for neuroimaging data**

A Python port of the [Simple-Brain-Plot](https://github.com/dutchconnectomelab/Simple-Brain-Plot) MATLAB library, providing fast, scalable brain atlas visualizations.

## 🚀 Quick Start

```python
from autocleaneeg_brainplot import plot_brain
import numpy as np

# Define regions and values
regions = ['ctx-lh-bankssts_', 'ctx-rh-bankssts_']
values = np.array([0.2, 0.5])

# Create brain plot
plot_brain(regions, values, save_path='my_brain_plot')
```

## 📦 Installation

```bash
pip install autocleaneeg-brainplot
```

## ✨ Features

- ⚡ **Fast**: ~1000x faster than 3D rendering (processes 66 epochs in <1 second)
- 🎨 **Simple**: Clean API similar to MATLAB version
- 🗺️ **Multiple Atlases**: DK, Lausanne, WBB47 support
- 📐 **Vector Graphics**: SVG output (scalable, no quality loss)
- 🐍 **Python-native**: No MATLAB dependency

## 📖 Documentation

### Basic Usage

```python
from autocleaneeg_brainplot import plot_brain
import numpy as np

# Prepare your data
regions = [
    'ctx-lh-bankssts_',
    'ctx-lh-caudalanteriorcingulate_',
    'ctx-rh-bankssts_',
    'ctx-rh-caudalanteriorcingulate_'
]
values = np.array([0.2, 0.5, 0.3, 0.4])

# Create plot
output = plot_brain(regions, values, save_path='brain_plot')
print(f"Created: {output}")
```

### Working with MNE-Python Data

```python
from autocleaneeg_brainplot import plot_brain
import mne
import numpy as np

# Load your MNE data
raw = mne.io.read_raw_fif('your_data.fif')

# Extract alpha power for DK regions
# (assuming you have region names and values)
regions = ['ctx-lh-bankssts_', 'ctx-rh-bankssts_', ...]
alpha_power = np.array([0.2, 0.5, ...])

# Visualize
plot_brain(regions, alpha_power, cmap='YlOrRd', atlas='aparc', 
           save_path='alpha_power_visualization')
```

### Custom Colormap

```python
# Use matplotlib colormap
plot_brain(regions, values, cmap='viridis')

# Or custom RGB array
custom_cmap = np.array([
    [1.0, 0.0, 0.0],  # Red
    [0.0, 1.0, 0.0],  # Green
    [0.0, 0.0, 1.0],  # Blue
])
plot_brain(regions, values, cmap=custom_cmap)
```

### Set Color Limits

```python
# Center colormap around zero
plot_brain(regions, values, limits=[-1.0, 1.0])
```

### Different Atlases

```python
# Desikan-Killiany (68 regions)
plot_brain(regions, values, atlas='aparc')

# Lausanne 120 regions
plot_brain(regions, values, atlas='lausanne120')

# With subcortical regions
plot_brain(regions, values, atlas='aparc_aseg')
```

### Batch Processing Multiple Epochs

```python
from autocleaneeg_brainplot import plot_brain
import pandas as pd
import numpy as np

# Load your data (e.g., from parquet)
df = pd.read_parquet('alpha_power_data.parquet')

# Process each epoch
for epoch_num in df['epoch'].unique():
    epoch_data = df[df['epoch'] == epoch_num]
    
    # Prepare regions and values
    regions = epoch_data['region_name'].values
    values = epoch_data['alpha_power'].values
    
    # Create plot
    plot_brain(regions, values, save_path=f'epoch_{epoch_num:03d}')
```

## 📚 API Reference

### `plot_brain(regions, values, cmap='YlOrRd', atlas='aparc', save_path=None, limits=None, scaling=0.1, viewer=False)`

Create a simple line-art SVG brain plot.

**Parameters:**

- **regions** (list or array): Region names  
  - Format: `['ctx-lh-bankssts_', 'ctx-rh-bankssts_', ...]`
  - For `aparc`, `aparc_aseg`, and `wbb47` atlases, regions should end with `_`
  
- **values** (list or array): Numeric values for each region  
  - Must have same length as `regions`
  
- **cmap** (str or array, optional): Colormap  
  - String: matplotlib colormap name (default: `'YlOrRd'`)
  - Array: Custom RGB array with shape `(N, 3)`
  
- **atlas** (str, optional): Atlas name  
  - Options: `'aparc'`, `'aparc_aseg'`, `'lausanne120'`, `'lausanne120_aseg'`, `'lausanne250'`, `'wbb47'`  
  - Default: `'aparc'`
  
- **save_path** (str, optional): Output file path (without extension)  
  - If `None`, uses temporary directory  
  - Output will be: `{save_path}_{atlas}.svg`
  
- **limits** (tuple, optional): Color limits `[cmin, cmax]`  
  - If `None`, uses `[min(values), max(values)]`
  
- **scaling** (float, optional): Image scaling factor  
  - Range: `0 < scaling <= 1`  
  - Default: `0.1` (10% of original size)
  
- **viewer** (bool, optional): Open SVG in browser  
  - Default: `False`

**Returns:**

- **str**: Path to created SVG file

## 🗺️ Available Atlases

| Atlas | Description | Regions |
|-------|-------------|---------|
| `aparc` | Desikan-Killiany cortical atlas | 68 |
| `aparc_aseg` | DK + subcortical regions | 82 |
| `lausanne120` | Cammoun 120 sub-parcellation | 120 |
| `lausanne120_aseg` | Lausanne120 + subcortical | 134 |
| `lausanne250` | Cammoun 250 sub-parcellation | 250 |
| `wbb47` | Walker-von Bonin & Bailey (macaque) | 39 |

## ⚡ Performance

- **Single epoch**: ~0.008s
- **66 epochs**: ~0.6s
- **Speedup**: ~1000x faster than 3D rendering methods

## 🔄 Comparison with MATLAB Version

The Python port maintains API compatibility:

**MATLAB:**
```matlab
plotBrain(regions, values, cm, 'atlas', 'aparc', 'savePath', 'output')
```

**Python:**
```python
plot_brain(regions, values, cmap='YlOrRd', atlas='aparc', save_path='output')
```

## 📋 Requirements

- Python >= 3.8
- numpy >= 1.20.0
- matplotlib >= 3.5.0

## 🙏 Attribution

This package is a Python port of the MATLAB Simple-Brain-Plot library:

**Original MATLAB version:**
- Created by: **Alfredo Lucas & Kathryn A. Davis** (Dutch Connectome Lab)
- Repository: https://github.com/dutchconnectomelab/Simple-Brain-Plot
- Citation:
  ```
  Alfredo Lucas, & Kathryn A. Davis. (2023). Simple-Brain-Plot: A python library 
  for visualizing volumetric brain data. Zenodo. 
  https://doi.org/10.5281/zenodo.8083548
  ```

**Python port:**
- Created by: **AutoCleanEEG Team** (2024)
- Maintains the same MIT License

## 📄 License

MIT License (same as original MATLAB version)

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 🐛 Issues

If you encounter any issues, please report them on the GitHub issue tracker.

## 📚 Examples

See the `EXAMPLES.md` file for more detailed examples including:
- Basic brain plots
- Working with MNE-Python data
- Batch processing multiple epochs
- Custom colormaps
- Different atlases
- Setting color limits
- Adjusting image size

## 🔗 Links

- Original MATLAB version: https://github.com/dutchconnectomelab/Simple-Brain-Plot
- Documentation: See README.md and EXAMPLES.md
- PyPI: https://pypi.org/project/autocleaneeg-brainplot/
