# Examples

This directory contains tutorial materials and example scripts for using AutoCleanEEG-BrainPlot.

## Files

### Tutorial
- **`../TUTORIAL.html`** - Interactive HTML tutorial (open in browser)
  - Step-by-step guide for grad students
  - Includes visual examples and code snippets
  - Covers installation, basic usage, customization, and batch processing

### Example Scripts
- **`tutorial_examples.py`** - Generates all example brain plots used in the tutorial
- **`test_tutorial_code.py`** - Tests that all tutorial code examples work correctly

### Tutorial Outputs
- **`tutorial_outputs/`** - Contains example SVG brain plots:
  - `example1_simple_aparc.svg` - Basic 4-region example
  - `example2_alpha_power_aparc.svg` - Real alpha power data (YlOrRd)
  - `example3_viridis_aparc.svg` - Same data with viridis colormap
  - `example4_coolwarm_aparc.svg` - Same data with coolwarm colormap
  - `example5_contrast_aparc.svg` - Simulated contrast data (diverging colormap)

## Running the Examples

```bash
# Using uv (recommended)
uv run python examples/tutorial_examples.py
uv run python examples/test_tutorial_code.py

# Or if activated in virtual environment
python examples/tutorial_examples.py
python examples/test_tutorial_code.py
```

## Viewing the Tutorial

Open `TUTORIAL.html` in your web browser for the full interactive tutorial with visual examples.

```bash
# macOS
open TUTORIAL.html

# Linux
xdg-open TUTORIAL.html

# Windows
start TUTORIAL.html
```
