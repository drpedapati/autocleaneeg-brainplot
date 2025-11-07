"""AutoCleanEEG-BrainPlot - Python port of Simple-Brain-Plot.

This package is a Python port of the MATLAB Simple-Brain-Plot library created by
the Dutch Connectome Lab. It provides fast SVG-based brain visualization for
neuroimaging data.

Original MATLAB version:
    Alfredo Lucas & Kathryn A. Davis (2023). Simple-Brain-Plot: A MATLAB library
    for visualizing volumetric brain data.
    https://github.com/dutchconnectomelab/Simple-Brain-Plot

Python port:
    AutoCleanEEG Team (2024)
"""

__version__ = "0.1.0"
__author__ = "AutoCleanEEG Team"
__license__ = "MIT"

# Attribution to original creators
__original_authors__ = "Alfredo Lucas & Kathryn A. Davis (Dutch Connectome Lab)"
__original_repository__ = "https://github.com/dutchconnectomelab/Simple-Brain-Plot"

from .plot_brain import plot_brain

__all__ = ["plot_brain"]
