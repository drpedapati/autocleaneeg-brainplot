"""
Lesson 01: Basic Usage

Learn to create your first brain visualization with minimal code.

Topics covered:
- Region naming format
- Basic plotting
- Viewing outputs
"""

import sys
from pathlib import Path
import numpy as np

# Add package to path
sys.path.insert(0, str(Path(__file__).parent.parent.parent))
from autocleaneeg_brainplot import plot_brain

# Create output directory
output_dir = Path(__file__).parent / "output"
output_dir.mkdir(exist_ok=True)

print("=" * 70)
print("LESSON 01: Basic Usage")
print("=" * 70)

# ============================================================================
# Section 1: Minimal Example
# ============================================================================
print("\n[Section 1] Minimal Example")
print("-" * 70)
print("Creating a brain plot with just 2 regions...")

# Define regions (must use atlas format with trailing underscore)
regions = [
    'ctx-lh-bankssts_',      # Left hemisphere: superior temporal
    'ctx-rh-bankssts_'       # Right hemisphere: superior temporal
]

# Define values for each region
values = np.array([0.2, 0.5])

# Create the plot
output1 = plot_brain(
    regions,
    values,
    save_path=str(output_dir / "example1_minimal")
)

print(f"✓ Created: {Path(output1).name}")
print(f"  Left hemisphere value:  {values[0]}")
print(f"  Right hemisphere value: {values[1]}")

# ============================================================================
# Section 2: More Regions
# ============================================================================
print("\n[Section 2] Multiple Regions")
print("-" * 70)
print("Creating a plot with 4 cortical regions...")

regions = [
    'ctx-lh-bankssts_',              # Left temporal
    'ctx-rh-bankssts_',              # Right temporal
    'ctx-lh-superiorfrontal_',       # Left frontal
    'ctx-rh-superiorfrontal_'        # Right frontal
]

values = np.array([0.25, 0.30, 0.15, 0.18])

output2 = plot_brain(
    regions,
    values,
    save_path=str(output_dir / "example2_four_regions")
)

print(f"✓ Created: {Path(output2).name}")
print(f"  Temporal regions: {values[0]:.2f}, {values[1]:.2f}")
print(f"  Frontal regions:  {values[2]:.2f}, {values[3]:.2f}")

# ============================================================================
# Section 3: Specifying Colormap
# ============================================================================
print("\n[Section 3] Specifying Colormap")
print("-" * 70)
print("Creating plots with different colormaps...")

# Use a different colormap
output3 = plot_brain(
    regions,
    values,
    cmap='viridis',  # Purple to green colormap
    save_path=str(output_dir / "example3_viridis")
)

print(f"✓ Created with 'viridis' colormap: {Path(output3).name}")

# Try another colormap
output4 = plot_brain(
    regions,
    values,
    cmap='plasma',  # Purple to yellow colormap
    save_path=str(output_dir / "example4_plasma")
)

print(f"✓ Created with 'plasma' colormap: {Path(output4).name}")

# ============================================================================
# Section 4: Understanding Region Names
# ============================================================================
print("\n[Section 4] Understanding Region Names")
print("-" * 70)
print("Region naming format for aparc (Desikan-Killiany) atlas:")
print("  Format: ctx-{hemisphere}-{region}_")
print("  Hemisphere: 'lh' (left) or 'rh' (right)")
print("  Region: anatomical name (e.g., 'bankssts', 'superiorfrontal')")
print("  Trailing underscore: Required for aparc atlas")

print("\nExample regions:")
print("  'ctx-lh-bankssts_'           → Left banks of superior temporal sulcus")
print("  'ctx-rh-superiorfrontal_'    → Right superior frontal cortex")
print("  'ctx-lh-lateraloccipital_'   → Left lateral occipital cortex")

# ============================================================================
# Summary
# ============================================================================
print("\n" + "=" * 70)
print("LESSON 01 SUMMARY")
print("=" * 70)

all_outputs = list(output_dir.glob("*.svg"))
print(f"✓ Created {len(all_outputs)} brain visualizations")
print(f"✓ Output directory: {output_dir.absolute()}")

print("\nKey concepts learned:")
print("  1. Region names use format: ctx-{hemisphere}-{region}_")
print("  2. Values array must match regions array length")
print("  3. Default colormap is 'YlOrRd' (yellow-orange-red)")
print("  4. Output files are SVG format (scalable vector graphics)")

print("\nGenerated files:")
for output in sorted(all_outputs):
    print(f"  • {output.name}")

print("\n" + "=" * 70)
print("Next: Run lesson 02 to learn about working with real data")
print("  uv run python tutorial/02_real_data/lesson.py")
print("=" * 70)
