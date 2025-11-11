# autocleaneeg-brainplot

Fast SVG-based brain visualization for neuroimaging data.

A Python port of the [Simple-Brain-Plot](https://github.com/dutchconnectomelab/Simple-Brain-Plot) MATLAB library (Lucas & Davis, 2023), providing efficient, scalable brain atlas visualizations for EEG, MEG, and fMRI source localization results.

## Quick Start

```python
from autocleaneeg_brainplot import plot_brain
import numpy as np

# Define regions and values
regions = ['ctx-lh-bankssts_', 'ctx-rh-bankssts_']
values = np.array([0.2, 0.5])

# Create brain plot
plot_brain(regions, values, save_path='brain_visualization')
```

## Installation

```bash
# Using uv (recommended - faster)
uv pip install autocleaneeg-brainplot

# Or using pip
pip install autocleaneeg-brainplot
```

For development installation:
```bash
git clone <repository>
cd mne_viz_part2

# Create virtual environment with uv
uv venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Install in development mode
uv pip install -e .
```

**Note**: Install uv from [https://github.com/astral-sh/uv](https://github.com/astral-sh/uv)

## Features

- **Performance**: Approximately 1000x faster than 3D rendering methods
- **Scalability**: SVG output suitable for publication
- **Multiple atlases**: Desikan-Killiany, Lausanne, WBB47 parcellations
- **API compatibility**: Similar interface to MATLAB version
- **Python integration**: Works with MNE-Python and pandas workflows

## Tutorial

For a comprehensive step-by-step guide, see [TUTORIAL.html](TUTORIAL.html).

## Documentation

### Basic Usage

```python
from autocleaneeg_brainplot import plot_brain
import numpy as np

# Prepare region data
regions = [
    'ctx-lh-bankssts_',
    'ctx-lh-caudalanteriorcingulate_',
    'ctx-rh-bankssts_',
    'ctx-rh-caudalanteriorcingulate_'
]
values = np.array([0.2, 0.5, 0.3, 0.4])

# Generate visualization
output = plot_brain(regions, values, save_path='brain_plot')
print(f"Created: {output}")
```

### Integration with MNE-Python

```python
from autocleaneeg_brainplot import plot_brain
import mne
import numpy as np

# Load MNE data
raw = mne.io.read_raw_fif('data.fif')

# Extract regional values (e.g., alpha power)
regions = ['ctx-lh-bankssts_', 'ctx-rh-bankssts_']
alpha_power = np.array([0.2, 0.5])

# Visualize
plot_brain(regions, alpha_power,
           cmap='YlOrRd',
           atlas='aparc',
           save_path='alpha_power')
```

### Colormap Options

```python
# Sequential colormap (for unidirectional data)
plot_brain(regions, values, cmap='viridis')

# Diverging colormap (for contrasts)
plot_brain(regions, values, cmap='RdBu_r', limits=[-1.0, 1.0])

# Custom RGB array
custom_cmap = np.array([[1.0, 0.0, 0.0], [0.0, 1.0, 0.0], [0.0, 0.0, 1.0]])
plot_brain(regions, values, cmap=custom_cmap)
```

### Atlas Selection

```python
# Desikan-Killiany (68 cortical regions)
plot_brain(regions, values, atlas='aparc')

# DK with subcortical structures (82 regions)
plot_brain(regions, values, atlas='aparc_aseg')

# Lausanne parcellations (120 or 250 regions)
plot_brain(regions, values, atlas='lausanne120')
plot_brain(regions, values, atlas='lausanne250')
```

### Batch Processing

```python
from autocleaneeg_brainplot import plot_brain
import pandas as pd
import numpy as np
from pathlib import Path

# Load analysis results
df = pd.read_parquet('analysis_results.parquet')

# Process multiple epochs
output_dir = Path('visualizations')
output_dir.mkdir(exist_ok=True)

for epoch_num in df['epoch'].unique():
    epoch_data = df[df['epoch'] == epoch_num]

    regions = epoch_data['region_name'].values
    values = epoch_data['value'].values

    plot_brain(regions, values,
               save_path=str(output_dir / 'brain'),
               subject='sub01',
               epoch=epoch_num,
               metric='alpha',
               limits=[0.0, 0.5])  # Consistent scaling

# Creates structured filenames:
# visualizations/brain_sub-sub01_epoch-0000_atlas-aparc_metric-alpha.svg
# visualizations/brain_sub-sub01_epoch-0001_atlas-aparc_metric-alpha.svg
# ...
```

### Structured Naming for Machine Learning

For ML workflows, use structured filenames with embedded metadata:

```python
# Single subject, multiple epochs
plot_brain(regions, values,
           save_path='output/analysis',
           subject='001',
           epoch=42,
           condition='rest',
           metric='alpha')
# Creates: output/analysis_sub-001_epoch-0042_cond-rest_atlas-aparc_metric-alpha.svg

# Multiple subjects
for subject in ['001', '002', '003']:
    plot_brain(regions, values,
               save_path='group/brain',
               subject=subject,
               condition='task',
               metric='beta')
```

See [NAMING_CONVENTION.md](NAMING_CONVENTION.md) for complete documentation.

## API Reference

### plot_brain()

```python
plot_brain(regions, values, cmap='YlOrRd', atlas='aparc',
           save_path=None, limits=None, scaling=0.1, viewer=False)
```

Generate SVG brain visualization from regional data.

**Parameters:**

- `regions` (list): Region names following atlas convention
  - Format: `['ctx-lh-region_', 'ctx-rh-region_', ...]` for aparc atlas
  - Trailing underscore required for aparc, aparc_aseg, wbb47

- `values` (array-like): Numeric values per region (same length as regions)

- `cmap` (str or array, optional): Colormap specification
  - String: matplotlib colormap name (default: 'YlOrRd')
  - Array: Custom RGB array with shape (N, 3)

- `atlas` (str, optional): Brain atlas
  - Options: 'aparc', 'aparc_aseg', 'lausanne120', 'lausanne120_aseg', 'lausanne250', 'wbb47'
  - Default: 'aparc'

- `save_path` (str, optional): Output path without extension
  - Output filename: `{save_path}_{atlas}.svg`
  - If None, uses temporary directory

- `limits` (tuple, optional): Color scale limits [min, max]
  - If None, uses data range [min(values), max(values)]

- `scaling` (float, optional): SVG scaling factor (0 < scaling <= 1)
  - Default: 0.1

- `viewer` (bool, optional): Open output in browser
  - Default: False

**Returns:**
- `str`: Path to created SVG file

## Available Atlases

| Atlas | Regions | Description |
|-------|---------|-------------|
| `aparc` | 68 | Desikan-Killiany cortical parcellation |
| `aparc_aseg` | 82 | DK with subcortical structures |
| `lausanne120` | 120 | Cammoun 120-region parcellation |
| `lausanne120_aseg` | 134 | Lausanne120 with subcortical |
| `lausanne250` | 250 | Cammoun 250-region parcellation |
| `wbb47` | 39 | Walker-von Bonin & Bailey (macaque) |

## Performance

Typical processing speed on standard hardware:
- Single visualization: ~0.008 seconds
- 66 epochs: ~0.6 seconds
- Throughput: ~100-150 visualizations/second

Approximately 1000x faster than 3D rendering methods (e.g., nilearn, pysurfer).

## Requirements

- Python >= 3.8
- numpy >= 1.20.0
- matplotlib >= 3.5.0

## Citation

If you use this package, please cite the original MATLAB implementation:

```
Lucas, A., & Davis, K. A. (2023). Simple-Brain-Plot: A python library
for visualizing volumetric brain data. Zenodo.
https://doi.org/10.5281/zenodo.8083548
```

## Attribution

**Original MATLAB implementation:**
- Authors: Alfredo Lucas & Kathryn A. Davis
- Institution: Dutch Connectome Lab
- Repository: https://github.com/dutchconnectomelab/Simple-Brain-Plot

**Python port:**
- Developer: AutoCleanEEG Team
- Year: 2024
- License: MIT (same as original)

## License

MIT License. See LICENSE file for details.

## Contributing

Contributions are welcome. Please submit issues and pull requests via the GitHub repository.

## Additional Resources

- **Tutorial**: See `TUTORIAL.html` for comprehensive guide
- **Naming Convention**: See `NAMING_CONVENTION.md` for ML-friendly file naming
- **Examples**: Check `examples/` directory for usage examples
  - `examples/ml_structured_naming.py` - Structured naming for ML workflows
- **Test data**: Sample datasets available in `sample_data/`
- **MATLAB version**: https://github.com/dutchconnectomelab/Simple-Brain-Plot
