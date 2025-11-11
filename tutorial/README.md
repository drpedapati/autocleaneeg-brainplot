# Brain Visualization Tutorial

Step-by-step tutorial for learning brain visualization with autocleaneeg-brainplot.

## Overview

This tutorial consists of 5 progressive lessons, each demonstrating key concepts and techniques.

## Tutorial Structure

```
tutorial/
├── 01_basic_usage/         - Creating your first brain plot
├── 02_real_data/           - Working with neuroimaging data
├── 03_customization/       - Colormaps, atlases, and parameters
├── 04_batch_processing/    - Processing multiple time points
└── 05_ml_workflows/        - Structured naming for ML applications
```

## Running the Tutorials

Each lesson is a self-contained script that can be run independently.

### Run Individual Lessons

```bash
# From repository root
uv run python tutorial/01_basic_usage/lesson.py
uv run python tutorial/02_real_data/lesson.py
uv run python tutorial/03_customization/lesson.py
uv run python tutorial/04_batch_processing/lesson.py
uv run python tutorial/05_ml_workflows/lesson.py
```

### Run All Lessons

```bash
# Run all lessons sequentially
bash tutorial/run_all.sh
```

## Lesson Descriptions

### Lesson 01: Basic Usage
- Creating simple brain plots
- Understanding region naming
- Basic parameters (cmap, save_path)
- Viewing outputs

**Duration:** ~5 minutes
**Concepts:** Regions, values, basic plotting

### Lesson 02: Real Data
- Loading neuroimaging data from files
- Converting MNE format to atlas format
- Working with pandas DataFrames
- Processing single epochs

**Duration:** ~10 minutes
**Concepts:** Data loading, format conversion, real-world data

### Lesson 03: Customization
- Choosing appropriate colormaps
- Setting color scale limits
- Using different brain atlases
- Adjusting visual parameters

**Duration:** ~10 minutes
**Concepts:** Sequential vs diverging colormaps, atlas selection, color limits

### Lesson 04: Batch Processing
- Processing multiple time points efficiently
- Maintaining consistent parameters
- Organizing output files
- Performance considerations

**Duration:** ~10 minutes
**Concepts:** Loops, consistent scaling, file organization

### Lesson 05: ML Workflows
- Structured file naming conventions
- Organizing data for machine learning
- Multi-subject processing
- Condition comparisons

**Duration:** ~15 minutes
**Concepts:** BIDS-like naming, metadata, ML-ready datasets

## Prerequisites

- Package installed: `uv pip install -e .`
- Sample data available in `sample_data/`

## Output

Each lesson creates visualizations in its own `output/` subdirectory:
- `01_basic_usage/output/`
- `02_real_data/output/`
- etc.

## Getting Help

- See main `TUTORIAL.html` for detailed explanations
- Check `NAMING_CONVENTION.md` for file naming details
- Refer to `README.md` for API documentation

## Learning Path

**Beginners**: Start with lessons 01-03
**Intermediate**: Focus on lessons 03-04
**ML Applications**: Jump to lesson 05
**Complete course**: Follow lessons 01-05 in order
