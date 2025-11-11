# Lesson 03: Customization Options

Learn to customize brain visualizations with colormaps, atlases, and color limits.

## Objectives

- Choose appropriate colormaps
- Set effective color limits
- Use different brain atlases
- Understand sequential vs diverging colormaps

## Running the Lesson

```bash
uv run python tutorial/03_customization/lesson.py
```

## Key Concepts

### Colormap Types

**Sequential** (unidirectional data):
- `YlOrRd` - Yellow-Orange-Red
- `viridis` - Purple-Green (perceptually uniform)
- `plasma` - Purple-Yellow
- Use for: Power, activation strength, positive values

**Diverging** (bidirectional data):
- `RdBu_r` - Red-Blue (reversed)
- `coolwarm` - Cool to Warm
- `seismic` - Blue-White-Red
- Use for: Contrasts, differences, centered-at-zero data

### Color Limits

- **Automatic**: `limits=None` - Uses data range
- **Fixed**: `limits=[0.0, 0.5]` - Fixed range
- **Symmetric**: `limits=[-0.5, 0.5]` - For diverging colormaps

Use fixed limits when comparing multiple conditions or time points.

## Expected Output

12+ visualization files demonstrating various customization options.

## Next Steps

Proceed to Lesson 04 to learn about efficient batch processing.
