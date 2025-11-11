# Lesson 05: Machine Learning Workflows

Learn to use structured file naming for machine learning applications.

## Objectives

- Use structured naming with metadata
- Organize multi-subject datasets
- Parse filenames programmatically
- Prepare data for ML pipelines

## Running the Lesson

```bash
uv run python tutorial/05_ml_workflows/lesson.py
```

## Key Concepts

### Structured Naming Format

```
basename_sub-{subject}_ses-{session}_epoch-{NNNN}_cond-{condition}_atlas-{atlas}_metric-{metric}.svg
```

### New Parameters

```python
plot_brain(
    regions, values,
    subject='sub01',     # Subject ID
    session='baseline',  # Session name
    epoch=42,            # Epoch number (zero-padded to 4 digits)
    condition='rest',    # Experimental condition
    metric='alpha'       # Metric name
)
```

### Metadata Extraction

```python
import re

def parse_filename(filename):
    patterns = {
        'subject': r'sub-([^_]+)',
        'epoch': r'epoch-(\d{4})',
        'condition': r'cond-([^_]+)',
        'metric': r'metric-([^_.]+)'
    }
    metadata = {}
    for key, pattern in patterns.items():
        match = re.search(pattern, filename)
        if match:
            metadata[key] = match.group(1)
    return metadata
```

## ML Workflow Benefits

1. **Sortable**: Numerical sorting works correctly
2. **Parseable**: Extract metadata from filenames
3. **Organized**: Group by subject/condition/metric
4. **BIDS-compatible**: Neuroimaging standards

## Expected Output

Multiple files demonstrating structured naming:
- `analysis_epoch-0000_atlas-aparc_metric-alpha.svg`
- `group_sub-sub01_epoch-0000_atlas-aparc_metric-alpha.svg`
- `conditions_sub-sub01_cond-rest_atlas-aparc_metric-alpha.svg`

## Congratulations!

You've completed all 5 lessons. You now know how to create, customize, and organize brain visualizations for research and ML applications.
