# Lesson 01: Basic Usage

Learn to create your first brain visualization with minimal code.

## Objectives

- Understand region naming format
- Create simple brain plots
- Use different colormaps
- View SVG outputs

## Running the Lesson

```bash
uv run python tutorial/01_basic_usage/lesson.py
```

## What You'll Learn

### 1. Region Naming Format

For the Desikan-Killiany (aparc) atlas:
- Format: `ctx-{hemisphere}-{region}_`
- Hemisphere: `lh` (left) or `rh` (right)
- Trailing underscore required

Example:
- `ctx-lh-bankssts_` → Left superior temporal sulcus
- `ctx-rh-superiorfrontal_` → Right superior frontal cortex

### 2. Basic Plotting

Minimum required:
```python
regions = ['ctx-lh-bankssts_', 'ctx-rh-bankssts_']
values = np.array([0.2, 0.5])
plot_brain(regions, values, save_path='output')
```

### 3. Colormaps

Common options:
- `YlOrRd` (default) - Yellow-Orange-Red
- `viridis` - Purple-Green
- `plasma` - Purple-Yellow

### 4. Outputs

Files are created as SVG (Scalable Vector Graphics):
- Infinitely scalable without quality loss
- Can be opened in browsers or vector editors
- Suitable for publications

## Expected Output

4 brain visualization files in `output/`:
- `example1_minimal_atlas-aparc.svg`
- `example2_four_regions_atlas-aparc.svg`
- `example3_viridis_atlas-aparc.svg`
- `example4_plasma_atlas-aparc.svg`

## Next Steps

Proceed to Lesson 02 to learn about working with real neuroimaging data.
