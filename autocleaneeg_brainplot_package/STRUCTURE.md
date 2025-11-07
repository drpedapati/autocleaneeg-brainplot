# AutoCleanEEG-BrainPlot

## Clean Package Structure

```
autocleaneeg_brainplot_package/
├── autocleaneeg_brainplot/          # Main package
│   ├── __init__.py                  # Package initialization
│   ├── plot_brain.py                 # Main plotting function
│   └── atlases/                      # SVG templates
│       ├── __init__.py
│       ├── aparc_template.svg
│       ├── aparc_aseg_template.svg
│       ├── lausanne120_template.svg
│       ├── lausanne120_aseg_template.svg
│       ├── lausanne250_template.svg
│       └── wbb47_template.svg
├── README.md                         # Main documentation
├── EXAMPLES.md                       # Usage examples
├── LICENSE                           # MIT License
├── pyproject.toml                    # Package configuration
├── setup.py                          # Setuptools config
└── MANIFEST.in                       # Include SVG files
```

## Code Quality

- ✅ Formatted with black (line length 88)
- ✅ Linted with ruff
- ✅ Clean imports (sorted with isort)
- ✅ Type hints included
- ✅ Consistent naming

## Package Naming

- **PyPI name**: `autocleaneeg-brainplot`
- **Module name**: `autocleaneeg_brainplot`
- **Function name**: `plot_brain`

## Usage

```python
from autocleaneeg_brainplot import plot_brain
import numpy as np

regions = ['ctx-lh-bankssts_', 'ctx-rh-bankssts_']
values = np.array([0.2, 0.5])

plot_brain(regions, values, save_path='output')
```
