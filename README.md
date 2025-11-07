# Brain Image Generation from SET Files for Machine Learning

This project aims to generate brain images from EEG/MEG SET files for use in machine learning applications.

## Overview

The project processes SET files (EEGLAB format) containing brain data and converts them into visual representations suitable for machine learning model training. The current dataset includes processed data with Desikan-Killiany (DK) atlas regions.

## Data File

- **File**: `1646_SLStructured_final_processed_data_dk_regions.set`
- **Format**: SET file (EEGLAB/MATLAB format)
- **Content**: Processed brain data with DK atlas regions
- **Note**: Large data files are excluded from git tracking (see `.gitignore`)

## Goals

1. Load and parse SET files using MNE-Python or similar tools
2. Extract brain activity data and spatial information
3. Generate 2D/3D brain images or topographic maps
4. Create a dataset suitable for machine learning model training
5. Implement preprocessing pipelines for consistent image generation

## Setup

### Prerequisites

- Python 3.8+
- MNE-Python for EEG/MEG data processing
- NumPy, SciPy for numerical operations
- Matplotlib/Plotly for visualization
- scikit-learn or PyTorch/TensorFlow for ML (as needed)

### Installation

```bash
# Create virtual environment (recommended)
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install required packages
pip install mne numpy scipy matplotlib scikit-learn
# For deep learning (optional)
pip install torch torchvision  # or tensorflow
```

## Workflow

1. **Data Loading**: Load SET files using MNE-Python's `mne.io.read_raw_eeglab()` or similar functions
2. **Preprocessing**: Apply necessary filters, artifact removal, and normalization
3. **Image Generation**: 
   - Create topographic maps showing brain activity
   - Generate time-series visualizations
   - Extract spatial-temporal features
4. **Dataset Creation**: Organize images with appropriate labels/metadata
5. **ML Pipeline**: Prepare data loaders and train models

## Project Structure

```
.
├── README.md
├── .gitignore
├── 1646_SLStructured_final_processed_data_dk_regions.set  # Data file (gitignored)
├── scripts/          # Processing scripts (to be created)
├── notebooks/        # Jupyter notebooks for exploration (to be created)
├── src/              # Source code modules (to be created)
└── output/           # Generated images and datasets (to be created)
```

## Next Steps

- [ ] Create data loading utilities for SET files
- [ ] Implement brain image generation functions
- [ ] Develop preprocessing pipeline
- [ ] Create visualization tools
- [ ] Build ML dataset preparation scripts
- [ ] Train and evaluate models

## Resources

- [MNE-Python Documentation](https://mne.tools/stable/index.html)
- [EEGLAB Documentation](https://eeglab.org/)
- [Desikan-Killiany Atlas](https://surfer.nmr.mgh.harvard.edu/fswiki/CorticalParcellation)

## Notes

- Large data files are excluded from version control
- Ensure sufficient disk space for generated images
- Consider using data augmentation techniques for ML training
