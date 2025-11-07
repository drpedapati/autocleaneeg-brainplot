# Brain Image Generation from SET Files for Machine Learning

Generate brain images from EEG/MEG SET files for machine learning applications.

## Script Catalogue

### 001_load_inspect.py
Load and inspect SET file structure.
- Confirms data structure: 66 epochs × 68 channels × 2,700 time points
- Units: pA·m² | Sample rate: 250 Hz | Duration: 10.80s per epoch
- Output: `001_summary.txt`

### 002_sanity_check.py
Verify data quality: duration, amplitude scale, NaNs, zero channels, and clipping.
- All checks pass: duration ✓, amplitude scale ✓, no NaNs ✓, no zero channels ✓, no clipping ✓
- Output: `002_sanity_check.txt`

### 003_segment_epochs.py
Segment continuous data into fixed-length epochs.
- Creates 2.0s non-overlapping epochs (356 total)
- Verifies: epoch count ✓, uniform length ✓, time continuity ✓
- Output: `003_segmentation.txt`

### 004_plot_two_segments.py
Visualize all channels for two epochs.
- Plots all 68 channels for epochs 0 and 1
- Output: `004_two_segments.png`
