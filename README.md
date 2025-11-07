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

### 005_export_channels.py
Export channel names to CSV with parsed hemisphere and region info.
- Output: `005_channels.csv`

### 006_dk_atlas_reference.py
Create DK Atlas reference with full names, short names, and channel names.
- Output: `006_dk_atlas_reference.csv`

### 007_compute_psd.py
Compute power spectral density per label per epoch (1-40 Hz).
- Long format: 179,520 rows (66 epochs × 68 channels × 40 frequencies)
- Output: `007_psd_long.parquet` (1.65 MB)
- Sample verification: `007_psd_sample.csv` (first 30 rows)

### 008_alpha_relative_power.py
Extract alpha band relative power per epoch per channel.
- Equation: alpha_relative = sum(PSD[8-13 Hz]) / sum(PSD[1-40 Hz])
- Output: `008_alpha_relative_power.parquet` (4,488 rows: 66 epochs × 68 channels)
- Sanity checks: relative power [0,1] ✓, posterior > frontal alpha ✓
- Sample verification: `008_alpha_sample.csv`
