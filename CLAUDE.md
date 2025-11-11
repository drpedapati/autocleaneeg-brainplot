# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

**autocleaneeg-brainplot** is a Python package for fast SVG-based brain visualization of neuroimaging data. It's a Python port of the MATLAB [Simple-Brain-Plot](https://github.com/dutchconnectomelab/Simple-Brain-Plot) library, providing ~1000x faster rendering than 3D methods.

Key features:
- Fast: Processes 66 epochs in <1 second
- Simple: Clean API similar to MATLAB version
- Multiple atlases: DK (aparc), Lausanne, WBB47
- Vector graphics: Scalable SVG output

## Development Commands

### Installation
```bash
# Create virtual environment
uv venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Install package in development mode
uv pip install -e .

# Or using pip (if uv not available)
pip install -e .
```

### Code Quality
```bash
# Format code (black and ruff are dev dependencies)
uv run black autocleaneeg_brainplot/ tests/

# Lint code
uv run ruff check autocleaneeg_brainplot/ tests/

# Or if activated in venv:
black autocleaneeg_brainplot/ tests/
ruff check autocleaneeg_brainplot/ tests/
```

### Testing
```bash
# Run basic functionality test
uv run python tests/test_generate_images.py

# Run comprehensive alpha PSD test (all 66 epochs)
uv run python tests/test_alpha_psd.py

# Or if activated in venv:
python tests/test_generate_images.py
python tests/test_alpha_psd.py
```

## Repository Structure

```
mne_viz_part2/
├── autocleaneeg_brainplot/       # Main package
│   ├── __init__.py               # Exports plot_brain
│   ├── plot_brain.py             # Core plotting function
│   ├── atlases/                  # SVG templates
│   │   ├── aparc_template.svg
│   │   ├── aparc_aseg_template.svg
│   │   └── ... (other atlases)
│   └── generate_templates.py     # Template generation utility
├── sample_data/                  # Test data
│   └── alpha_power_sample.parquet  # 47KB sample (66 epochs × 68 channels)
├── tests/                        # Test scripts
│   ├── test_generate_images.py   # Basic functionality tests
│   └── test_alpha_psd.py         # Full alpha PSD visualization
├── templates/                    # CSV template references
├── examples/                     # Usage examples
├── archive/                      # Development history
│   ├── exploratory/              # Original analysis scripts
│   ├── autocleaneeg_brainplot_package/  # Original package structure
│   ├── Simple-Brain-Plot/        # MATLAB reference
│   └── *.set                     # Original EEG data files
├── pyproject.toml                # Package metadata
├── setup.py                      # Minimal setup config
├── README.md                     # User documentation
└── LICENSE                       # MIT License
```

## Package Architecture

### Main API

**`autocleaneeg_brainplot.plot_brain(regions, values, **kwargs)`**

The core function that maps brain region values to SVG visualizations.

**Parameters:**
- `regions` (list): Region names in format `'ctx-lh-bankssts_'` (note trailing underscore)
- `values` (array): Numeric values for each region
- `cmap` (str/array): Matplotlib colormap name or custom RGB array (default: 'YlOrRd')
- `atlas` (str): Atlas name - 'aparc', 'aparc_aseg', 'lausanne120', etc. (default: 'aparc')
- `save_path` (str): Output path without extension
- `limits` (tuple): Color limits [min, max]
- `scaling` (float): SVG scaling factor (default: 0.1)
- `viewer` (bool): Open in browser (default: False)

**Returns:** Path to generated SVG file

### SVG Rendering Pipeline

1. **Input Processing**: Convert region names and values to arrays
2. **Value Normalization**: Scale values to [0, 1] range (or custom limits)
3. **Colormap Application**: Map normalized values to RGB colors via matplotlib
4. **SVG Template Loading**: Load appropriate atlas template from `atlases/`
5. **Path Matching**: Find SVG paths with IDs matching region names
6. **Color Update**: Set `fill` attribute of matching paths to hex colors
7. **SVG Export**: Write modified SVG to output path

### Region Naming Convention

**Critical**: Region name format differs between data sources and SVG templates.

- **MNE/DataFrame format**: `"bankssts-lh"`, `"bankssts-rh"`
- **SVG template format**: `"ctx-lh-bankssts_"`, `"ctx-rh-bankssts_"` (note: ctx- prefix and trailing underscore)

**Conversion logic** (tests/test_alpha_psd.py:86-93):
```python
if ch_name.endswith("-lh"):
    region_base = ch_name.replace("-lh", "")
    region_name = f"ctx-lh-{region_base}_"
elif ch_name.endswith("-rh"):
    region_base = ch_name.replace("-rh", "")
    region_name = f"ctx-rh-{region_base}_"
```

### Atlas Support

| Atlas | Description | Regions | Template File |
|-------|-------------|---------|---------------|
| `aparc` | Desikan-Killiany cortical | 68 | `aparc_template.svg` |
| `aparc_aseg` | DK + subcortical | 82 | `aparc_aseg_template.svg` |
| `lausanne120` | Cammoun 120 sub-parcellation | 120 | `lausanne120_template.svg` |
| `lausanne120_aseg` | Lausanne120 + subcortical | 134 | `lausanne120_aseg_template.svg` |
| `lausanne250` | Cammoun 250 sub-parcellation | 250 | `lausanne250_template.svg` |
| `wbb47` | Walker-von Bonin & Bailey (macaque) | 39 | `wbb47_template.svg` |

## Data Format

### Sample Data Structure

`sample_data/alpha_power_sample.parquet`:
- Format: Parquet (snappy compression)
- Shape: 4,488 rows (66 epochs × 68 channels)
- Columns:
  - `epoch` (int): Epoch index (0-65)
  - `channel_index` (int): Channel index (0-67)
  - `channel_name` (str): Channel name in MNE format (e.g., "bankssts-lh")
  - `alpha_relative_power` (float): Alpha band relative power [0, 1]

### Alpha Relative Power

The sample data contains alpha band (8-13 Hz) relative power computed as:

```
alpha_relative = sum(PSD[8-13 Hz]) / sum(PSD[1-40 Hz])
```

**Expected patterns:**
- Posterior regions (occipital, parietal): 0.2-0.4
- Frontal regions: 0.05-0.15
- Reflects posterior-dominant alpha rhythm in human brain

## Testing Strategy

### test_generate_images.py
Tests core functionality across multiple scenarios:
1. Multiple epochs (20 epochs)
2. Different colormaps (YlOrRd, viridis, plasma, coolwarm, RdYlBu)
3. Different atlases (aparc, aparc_aseg)
4. CSV template usage

### test_alpha_psd.py
Comprehensive test with full dataset:
- Processes all 66 epochs
- Reports timing statistics (avg, median, min, max)
- Demonstrates real-world usage with neuroimaging data
- Expected throughput: ~100 plots/second

## Important Implementation Details

### SVG Path Matching
- SVG paths have IDs like `"ctx-lh-bankssts_24"` (region name + number + space)
- Matching uses `startswith()` to match region prefix (autocleaneeg_brainplot/plot_brain.py)
- Multiple paths may match one region (different views/components)

### Colormap Handling
- Accepts matplotlib colormap names (string) or custom RGB arrays
- RGB arrays should have shape (N, 3) with values in [0, 1]
- Default 256 color levels for smooth gradients

### Performance Optimization
- Uses `xml.etree.ElementTree` for fast XML parsing
- Namespace-aware path finding: `{'svg': 'http://www.w3.org/2000/svg'}`
- In-memory SVG modification (no temporary files)
- Direct hex color conversion: `#{int(r*255):02x}{int(g*255):02x}{int(b*255):02x}`

## Archive Contents

The `archive/` directory contains the development history:
- **exploratory/**: Numbered pipeline scripts (001-011) showing data processing workflow
- **Original data**: 1646_SLStructured_final_processed_data_dk_regions.set (46MB MNE SET file)
- **Analysis outputs**: PSD data, visualizations, performance comparisons
- **Reference**: Original MATLAB Simple-Brain-Plot repository

See `archive/exploratory/` README.md for details on the analysis pipeline that generated the sample data.

## Attribution

This package is a Python port of the MATLAB Simple-Brain-Plot library:

**Original MATLAB version:**
- Created by: Alfredo Lucas & Kathryn A. Davis (Dutch Connectome Lab)
- Repository: https://github.com/dutchconnectomelab/Simple-Brain-Plot
- Citation: Alfredo Lucas, & Kathryn A. Davis. (2023). Simple-Brain-Plot: A python library for visualizing volumetric brain data. Zenodo. https://doi.org/10.5281/zenodo.8083548

**Python port:**
- Created by: AutoCleanEEG Team (2024)
- Maintains the same MIT License
