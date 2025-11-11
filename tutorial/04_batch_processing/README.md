# Lesson 04: Batch Processing

Learn to efficiently process multiple time points or experimental conditions.

## Objectives

- Process multiple epochs efficiently
- Maintain consistent parameters
- Measure performance
- Organize batch outputs

## Running the Lesson

```bash
uv run python tutorial/04_batch_processing/lesson.py
```

## Key Concepts

### Consistent Parameters

Critical for fair comparison:
```python
# Same limits for all epochs
limits=[0.0, 0.5]

# Same colormap for all epochs
cmap='YlOrRd'
```

### File Naming

Use zero-padded numbers:
```python
f"epoch_{num:02d}"  # → epoch_00, epoch_01, ..., epoch_99
f"epoch_{num:04d}"  # → epoch_0000, epoch_0001, ..., epoch_9999
```

### Performance

Expected speed:
- ~0.008-0.015s per epoch
- ~100-150 epochs/second
- Much faster than 3D rendering

## Expected Output

10 brain visualizations:
- `batch_epoch_00_atlas-aparc.svg`
- `batch_epoch_01_atlas-aparc.svg`
- ...
- `batch_epoch_09_atlas-aparc.svg`

## Next Steps

Proceed to Lesson 05 to learn about ML-friendly structured naming.
