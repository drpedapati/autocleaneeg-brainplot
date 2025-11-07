"""010_simple_brain_plot_investigation.py - Investigate Simple-Brain-Plot library."""

import time
import sys
import os

print("=" * 60)
print("Simple-Brain-Plot Investigation")
print("=" * 60)

print("\n[1] Library Analysis...")
print("  - Repository: https://github.com/dutchconnectomelab/Simple-Brain-Plot")
print("  - Language: MATLAB (not Python)")
print("  - Output: SVG files (line-art style)")
print("  - Atlases: DK (aparc), DK+subcortical, Lausanne120, Lausanne250, WBB47")

print("\n[2] Key Features:")
print("  - Creates simple line-art brain plots")
print("  - Outputs SVG files (vector graphics)")
print("  - Supports Desikan-Killiany atlas (aparc)")
print("  - Much simpler than 3D rendering")
print("  - Potentially much faster (no 3D rendering)")

print("\n[3] Checking MATLAB availability...")
try:
    import matlab.engine
    print("  ✓ MATLAB Engine for Python is available")
    matlab_available = True
except ImportError:
    print("  ✗ MATLAB Engine for Python not installed")
    print("    Install with: pip install matlabengine")
    matlab_available = False

# Check if MATLAB is installed
import subprocess
try:
    result = subprocess.run(['which', 'matlab'], capture_output=True, text=True)
    if result.returncode == 0:
        matlab_path = result.stdout.strip()
        print(f"  ✓ MATLAB found at: {matlab_path}")
        matlab_installed = True
    else:
        print("  ✗ MATLAB not found in PATH")
        matlab_installed = False
except:
    print("  ✗ Could not check for MATLAB")
    matlab_installed = False

print("\n[4] Assessment:")
if not matlab_installed:
    print("  ✗ Cannot use Simple-Brain-Plot directly (requires MATLAB)")
    print("  → Would need MATLAB installation")
    print("  → Would need MATLAB Engine for Python")
    print("  → Would need to clone the repository")
    print("\n  ALTERNATIVE: Look for Python equivalents or ports")
else:
    if matlab_available:
        print("  ✓ Could potentially use MATLAB Engine")
        print("  → Would need to clone repository")
        print("  → Would need to adapt data format")
        print("  → Could be faster (SVG vs 3D rendering)")
    else:
        print("  ⚠ MATLAB installed but Engine not available")
        print("  → Install MATLAB Engine: pip install matlabengine")

print("\n[5] Comparison with nilearn:")
print("  Simple-Brain-Plot:")
print("    + SVG output (vector, scalable)")
print("    + Line-art style (simpler, faster)")
print("    + Designed specifically for atlas visualization")
print("    - Requires MATLAB")
print("    - Not Python-native")
print("    - Would need MATLAB Engine wrapper")
print("\n  nilearn:")
print("    + Python-native")
print("    + Works headless")
print("    + No external dependencies")
print("    + Already implemented and working")
print("    - 3D rendering (slower)")
print("    - Raster output (PNG)")

print("\n[6] Recommendation:")
if not matlab_installed:
    print("  → Simple-Brain-Plot requires MATLAB installation")
    print("  → Not practical for Python-only workflow")
    print("  → Stick with nilearn (already working)")
else:
    print("  → Could test Simple-Brain-Plot if MATLAB Engine is available")
    print("  → May be faster (SVG vs 3D rendering)")
    print("  → But adds MATLAB dependency")
    print("  → nilearn is still more practical (Python-native)")

print("\n" + "=" * 60)
print("CONCLUSION:")
print("=" * 60)
print("Simple-Brain-Plot is a MATLAB library, not Python.")
print("It would require:")
print("  1. MATLAB installation")
print("  2. MATLAB Engine for Python")
print("  3. Cloning the repository")
print("  4. Adapting data format")
print("\nFor a Python-only workflow, nilearn remains the best choice.")
print("However, if MATLAB is available, Simple-Brain-Plot could be")
print("tested as it may be faster (SVG vs 3D rendering).")
