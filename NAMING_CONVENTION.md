# File Naming Convention

This document describes the structured file naming convention for brain visualizations, designed to support machine learning workflows and automated data processing.

## Overview

The package supports two naming modes:

1. **Legacy mode** (backward compatible): Simple naming for basic use
2. **Structured mode** (ML-friendly): BIDS-like naming with embedded metadata

## Legacy Naming (Default)

When no metadata parameters are provided:

```
{basename}_atlas-{atlas}.svg
```

**Example:**
```python
plot_brain(regions, values, save_path="brain_plot")
# Creates: brain_plot_atlas-aparc.svg
```

## Structured Naming (ML Workflows)

When any metadata parameter is provided (subject, session, epoch, condition, metric):

```
{basename}_sub-{subject}_ses-{session}_epoch-{epoch:04d}_cond-{condition}_atlas-{atlas}_metric-{metric}.svg
```

**Parameters:**
- `basename`: From `save_path` parameter
- `sub-{subject}`: Subject identifier (optional)
- `ses-{session}`: Session identifier (optional)
- `epoch-{epoch:04d}`: Zero-padded 4-digit epoch number (optional)
- `cond-{condition}`: Experimental condition (optional)
- `atlas-{atlas}`: Brain atlas (always included)
- `metric-{metric}`: Measurement metric (optional)

**Example:**
```python
plot_brain(
    regions, values,
    save_path="results/analysis",
    subject="001",
    epoch=42,
    condition="rest",
    metric="alpha"
)
# Creates: results/analysis_sub-001_epoch-0042_cond-rest_atlas-aparc_metric-alpha.svg
```

## Component Order

Components always appear in this order when present:
1. Basename
2. Subject
3. Session
4. Epoch
5. Condition
6. Atlas
7. Metric

This ordering ensures consistent alphabetical sorting and easy parsing.

## Use Cases

### Single Subject, Multiple Epochs

```python
for epoch_num in range(100):
    plot_brain(
        regions, values,
        save_path="output/brain",
        subject="sub01",
        epoch=epoch_num,
        metric="alpha"
    )
# Creates: output/brain_sub-sub01_epoch-0000_atlas-aparc_metric-alpha.svg
#          output/brain_sub-sub01_epoch-0001_atlas-aparc_metric-alpha.svg
#          ...
```

### Multiple Conditions

```python
for condition in ["rest", "task"]:
    plot_brain(
        regions, values,
        save_path="comparison/brain",
        subject="sub01",
        condition=condition,
        metric="beta"
    )
# Creates: comparison/brain_sub-sub01_cond-rest_atlas-aparc_metric-beta.svg
#          comparison/brain_sub-sub01_cond-task_atlas-aparc_metric-beta.svg
```

### Longitudinal Study

```python
for session in ["baseline", "followup"]:
    plot_brain(
        regions, values,
        save_path="longitudinal/brain",
        subject="sub01",
        session=session,
        epoch=0,
        metric="gamma"
    )
# Creates: longitudinal/brain_sub-sub01_ses-baseline_epoch-0000_atlas-aparc_metric-gamma.svg
#          longitudinal/brain_sub-sub01_ses-followup_epoch-0000_atlas-aparc_metric-gamma.svg
```

### Group Analysis

```python
subjects = ["sub01", "sub02", "sub03"]
for subject in subjects:
    plot_brain(
        regions, values,
        save_path="group/brain",
        subject=subject,
        condition="rest",
        metric="theta"
    )
# Creates: group/brain_sub-sub01_cond-rest_atlas-aparc_metric-theta.svg
#          group/brain_sub-sub02_cond-rest_atlas-aparc_metric-theta.svg
#          group/brain_sub-sub03_cond-rest_atlas-aparc_metric-theta.svg
```

## Benefits for Machine Learning

### 1. Sortable Filenames
Zero-padded epoch numbers ensure proper numerical sorting:
```
brain_sub-001_epoch-0001_atlas-aparc.svg
brain_sub-001_epoch-0002_atlas-aparc.svg
brain_sub-001_epoch-0010_atlas-aparc.svg
brain_sub-001_epoch-0100_atlas-aparc.svg
```

### 2. Parseable Metadata
Metadata can be extracted from filenames programmatically:

```python
import re

def parse_filename(filename):
    """Extract metadata from structured filename."""
    metadata = {}

    patterns = {
        'subject': r'sub-([^_]+)',
        'session': r'ses-([^_]+)',
        'epoch': r'epoch-(\d{4})',
        'condition': r'cond-([^_]+)',
        'atlas': r'atlas-([^_]+)',
        'metric': r'metric-([^_.]+)'
    }

    for key, pattern in patterns.items():
        match = re.search(pattern, filename)
        if match:
            metadata[key] = match.group(1)

    return metadata

# Usage
filename = "brain_sub-001_epoch-0042_cond-rest_atlas-aparc_metric-alpha.svg"
metadata = parse_filename(filename)
# Returns: {'subject': '001', 'epoch': '0042', 'condition': 'rest',
#           'atlas': 'aparc', 'metric': 'alpha'}
```

### 3. Data Organization
Files naturally group by subject, condition, or metric:

```bash
# Group by subject
ls output/brain_sub-001*.svg
ls output/brain_sub-002*.svg

# Group by condition
ls output/*_cond-rest_*.svg
ls output/*_cond-task_*.svg

# Group by metric
ls output/*_metric-alpha_*.svg
ls output/*_metric-beta_*.svg
```

### 4. BIDS Compatibility
The naming convention follows BIDS (Brain Imaging Data Structure) principles:
- Key-value pairs separated by hyphens
- Components separated by underscores
- Consistent ordering
- Machine-readable format

## Best Practices

### 1. Consistent Metadata
Use the same metadata fields across all files in a dataset:

```python
# Good: Consistent use of metadata
for epoch in range(100):
    plot_brain(regions, values, subject="001", epoch=epoch, metric="alpha")

# Avoid: Inconsistent metadata
plot_brain(regions, values, subject="001", epoch=0)
plot_brain(regions, values, epoch=1)  # Missing subject!
```

### 2. Descriptive Basenames
Use meaningful basenames that describe the analysis:

```python
# Good: Descriptive
save_path="connectivity_analysis/alpha_power"
save_path="task_comparison/working_memory"

# Less helpful: Generic
save_path="output/brain"
save_path="results/plot"
```

### 3. Zero-Padded Numbers
Epochs are automatically zero-padded to 4 digits. Use integer values:

```python
# Correct
plot_brain(regions, values, epoch=5)    # -> epoch-0005
plot_brain(regions, values, epoch=999)  # -> epoch-0999

# Type error
plot_brain(regions, values, epoch="5")  # Will raise TypeError
```

### 4. Valid Identifiers
Use alphanumeric characters and hyphens in metadata values:

```python
# Good
subject="sub-001", session="baseline", condition="rest"

# Avoid special characters
subject="sub_001"  # Underscores may cause parsing issues
condition="rest/active"  # Slashes invalid in filenames
```

## Migration from Legacy Naming

Existing code using legacy naming continues to work:

```python
# Old code (still works)
plot_brain(regions, values, save_path="brain_plot")
# Creates: brain_plot_atlas-aparc.svg

# New code (structured naming)
plot_brain(regions, values, save_path="brain_plot", epoch=0)
# Creates: brain_plot_epoch-0000_atlas-aparc.svg
```

To adopt structured naming, simply add metadata parameters to existing calls.

## Examples

See `examples/ml_structured_naming.py` for comprehensive examples demonstrating:
- Single subject, multiple epochs
- Multiple conditions comparison
- Multi-subject group analysis
- Longitudinal (multi-session) studies

## Reference

**Function signature:**
```python
plot_brain(
    regions, values,
    save_path=None,
    subject=None,     # Structured naming
    session=None,     # Structured naming
    epoch=None,       # Structured naming
    condition=None,   # Structured naming
    metric=None,      # Structured naming
    **kwargs
)
```

See `plot_brain()` docstring for complete API documentation.
