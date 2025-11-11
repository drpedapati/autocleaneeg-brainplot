# Lesson 02: Working with Real Data

Learn to load and visualize real neuroimaging data.

## Objectives

- Load data from parquet files
- Convert MNE format to atlas format
- Process DataFrames efficiently
- Visualize alpha power patterns

## Running the Lesson

```bash
uv run python tutorial/02_real_data/lesson.py
```

## What You'll Learn

### 1. Data Format

Sample data structure:
- **Format**: Parquet file (efficient columnar storage)
- **Rows**: 4,488 (66 epochs × 68 channels)
- **Columns**:
  - `epoch`: Time point (0-65)
  - `channel_index`: Channel number
  - `channel_name`: MNE format (e.g., "bankssts-lh")
  - `alpha_relative_power`: Alpha band power [0, 1]

### 2. Format Conversion

Converting channel names from MNE to atlas format:

```python
# MNE format
"bankssts-lh" → "ctx-lh-bankssts_"
"superiorfrontal-rh" → "ctx-rh-superiorfrontal_"
```

**Rule**: `{region}-{hemisphere}` → `ctx-{hemisphere}-{region}_`

### 3. Processing Pattern

```python
# 1. Load data
df = pd.read_parquet('data.parquet')

# 2. Select epoch
epoch_data = df[df['epoch'] == 0]

# 3. Convert format
for _, row in epoch_data.iterrows():
    ch_name = row['channel_name']
    if ch_name.endswith('-lh'):
        region = f"ctx-lh-{ch_name.replace('-lh', '')}_"
    # ... etc

# 4. Visualize
plot_brain(regions, values, limits=[0.0, 0.5])
```

### 4. Color Limits

For fair comparison across epochs:
- Use **fixed limits** (e.g., `[0.0, 0.5]`)
- Not automatic limits (different for each epoch)

### 5. Alpha Power Interpretation

Expected pattern:
- **Posterior regions**: Higher alpha power (0.2-0.4)
- **Frontal regions**: Lower alpha power (0.05-0.15)
- **Ratio**: Posterior/Frontal ≈ 2-3x

This reflects resting-state alpha rhythm distribution.

## Expected Output

4 brain visualization files in `output/`:
- `epoch_0_alpha_power_atlas-aparc.svg`
- `comparison_epoch_00_atlas-aparc.svg`
- `comparison_epoch_10_atlas-aparc.svg`
- `comparison_epoch_20_atlas-aparc.svg`

## Common Issues

**Issue**: No regions colored
**Solution**: Check region name format includes trailing underscore

**Issue**: Colors don't match across epochs
**Solution**: Ensure same `limits` parameter for all plots

## Next Steps

Proceed to Lesson 03 to learn about customization options.
