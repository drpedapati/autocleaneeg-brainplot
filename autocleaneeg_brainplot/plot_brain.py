"""plot_brain - Main function for creating brain plots.

This module provides the plot_brain function, which creates SVG brain plots
similar to the MATLAB Simple-Brain-Plot library.

Original MATLAB version by:
    Alfredo Lucas & Kathryn A. Davis (Dutch Connectome Lab)
    https://github.com/dutchconnectomelab/Simple-Brain-Plot

Python port by:
    AutoCleanEEG Team (2024)
"""

import os
import tempfile
import webbrowser
from pathlib import Path
from typing import Optional, Tuple, Union

import matplotlib
import matplotlib.cm as cm
import numpy as np
import xml.etree.ElementTree as ET


def plot_brain(
    regions: Union[list[str], np.ndarray],
    values: Union[list[float], np.ndarray],
    cmap: Union[str, np.ndarray] = "YlOrRd",
    atlas: str = "aparc",
    save_path: Optional[str] = None,
    limits: Optional[Tuple[float, float]] = None,
    scaling: float = 0.1,
    viewer: bool = False,
    # Metadata for structured naming (ML workflows)
    subject: Optional[str] = None,
    session: Optional[str] = None,
    epoch: Optional[int] = None,
    condition: Optional[str] = None,
    metric: Optional[str] = None,
) -> str:
    """Create simple line-art SVG brain plots.

    Parameters
    ----------
    regions : list or array-like
        List of region names (e.g., ['ctx-lh-bankssts_', 'ctx-rh-bankssts_']).
        For 'aparc', 'aparc_aseg', and 'wbb47' atlases, regions should end with '_'.
    values : list or array-like
        Numeric values corresponding to each region (same length as regions).
    cmap : str or array-like, optional
        Colormap name (matplotlib colormap) or custom colormap array (Nx3 RGB).
        Default: 'YlOrRd'
    atlas : str, optional
        Atlas name. Options: 'aparc', 'aparc_aseg', 'lausanne120',
        'lausanne120_aseg', 'lausanne250', 'wbb47'. Default: 'aparc'
    save_path : str, optional
        Output file path (without extension). If None, uses temporary directory.
        Default: None
    limits : tuple of float, optional
        Color limits [cmin, cmax]. If None, uses min/max of values.
        Default: None
    scaling : float, optional
        Scaling factor for image (0 < scaling <= 1). Default: 0.1
    viewer : bool, optional
        Whether to open the SVG in a web browser. Default: False
    subject : str, optional
        Subject identifier for structured naming (e.g., 'sub-01'). Default: None
    session : str, optional
        Session identifier for structured naming (e.g., 'ses-01'). Default: None
    epoch : int, optional
        Epoch/time point number for structured naming. Default: None
    condition : str, optional
        Experimental condition for structured naming (e.g., 'rest', 'task'). Default: None
    metric : str, optional
        Metric name for structured naming (e.g., 'alpha', 'beta'). Default: None

    Returns
    -------
    str
        Path to the created SVG file.

    Examples
    --------
    >>> import numpy as np
    >>> from autocleaneeg_brainplot import plot_brain
    >>>
    >>> # Example 1: Basic usage (legacy naming)
    >>> regions = [
    ...     "ctx-lh-bankssts_",
    ...     "ctx-lh-caudalanteriorcingulate_",
    ...     "ctx-rh-bankssts_",
    ...     "ctx-rh-caudalanteriorcingulate_",
    ... ]
    >>> values = np.random.rand(4)
    >>> output = plot_brain(regions, values, save_path="brain_plot")
    >>> # Creates: brain_plot_atlas-aparc.svg
    >>>
    >>> # Example 2: Structured naming for ML workflows
    >>> output = plot_brain(
    ...     regions, values,
    ...     save_path="visualizations/brain",
    ...     subject="001",
    ...     epoch=42,
    ...     condition="rest",
    ...     metric="alpha"
    ... )
    >>> # Creates: visualizations/brain_sub-001_epoch-0042_cond-rest_atlas-aparc_metric-alpha.svg
    >>>
    >>> # Example 3: Batch processing with structured names
    >>> for epoch_num in range(10):
    ...     output = plot_brain(
    ...         regions, values,
    ...         save_path="results/analysis",
    ...         subject="001",
    ...         epoch=epoch_num,
    ...         metric="alpha"
    ...     )
    >>> # Creates: results/analysis_sub-001_epoch-0000_atlas-aparc_metric-alpha.svg, etc.
    """
    # Validate inputs
    regions = np.asarray(regions).flatten()
    values = np.asarray(values).flatten()

    if len(regions) != len(values):
        raise ValueError(
            f"regions and values must have the same length. "
            f"Got {len(regions)} regions and {len(values)} values."
        )

    if not (0 < scaling <= 1):
        raise ValueError(f"scaling must be between 0 and 1. Got {scaling}")

    # Get package directory
    package_dir = Path(__file__).parent
    atlas_dir = package_dir / "atlases"

    # Validate atlas
    valid_atlases = [
        "aparc",
        "aparc_aseg",
        "lausanne120",
        "lausanne120_aseg",
        "lausanne250",
        "wbb47",
    ]
    atlas = atlas.lower()
    if atlas not in valid_atlases:
        raise ValueError(f"Invalid atlas '{atlas}'. Must be one of: {valid_atlases}")

    # Load template
    template_path = atlas_dir / f"{atlas}_template.svg"
    if not template_path.exists():
        raise FileNotFoundError(f"Atlas template not found: {template_path}")

    # Handle region names (add underscore for certain atlases)
    if atlas in ["aparc", "aparc_aseg", "wbb47"]:
        regions_processed = []
        for r in regions:
            if not r.endswith("_"):
                regions_processed.append(r + "_")
            else:
                regions_processed.append(r)
        regions = np.array(regions_processed)

    # Set up output path
    if save_path is None:
        tmp_dir = tempfile.mkdtemp(prefix="autocleaneeg_brainplot_")
        save_path = os.path.join(tmp_dir, "plot")

    # Build structured filename with metadata
    # Format: {basename}_sub-{subject}_ses-{session}_epoch-{epoch:04d}_cond-{condition}_atlas-{atlas}_metric-{metric}.svg
    filename_parts = []

    # Extract basename from save_path
    save_dir = os.path.dirname(save_path)
    basename = os.path.basename(save_path)

    # Start with basename
    if basename:
        filename_parts.append(basename)

    # Add metadata in BIDS-like format (key-value pairs)
    if subject is not None:
        filename_parts.append(f"sub-{subject}")
    if session is not None:
        filename_parts.append(f"ses-{session}")
    if epoch is not None:
        filename_parts.append(f"epoch-{epoch:04d}")
    if condition is not None:
        filename_parts.append(f"cond-{condition}")

    # Always include atlas
    filename_parts.append(f"atlas-{atlas}")

    # Add metric if provided
    if metric is not None:
        filename_parts.append(f"metric-{metric}")

    # Build final filename
    if len(filename_parts) > 1 or any([subject, session, epoch, condition, metric]):
        # Structured naming
        filename = "_".join(filename_parts) + ".svg"
    else:
        # Legacy naming for backward compatibility
        filename = f"{basename}_{atlas}.svg"

    output_path = os.path.join(save_dir, filename) if save_dir else filename

    # Prepare colormap
    if isinstance(cmap, str):
        # Use matplotlib colormap
        try:
            matplotlib_cmap = cm.get_cmap(cmap, 256)
        except AttributeError:
            matplotlib_cmap = matplotlib.colormaps[cmap].resampled(256)
        cmap_colors = matplotlib_cmap(np.linspace(0, 1, 256))[:, :3]
    else:
        # Custom colormap array
        cmap_colors = np.asarray(cmap)
        if cmap_colors.shape[1] != 3:
            raise ValueError("Custom colormap must have 3 columns (RGB)")

    n_color = len(cmap_colors)

    # Set limits
    if limits is None:
        values_min = np.nanmin(values)
        values_max = np.nanmax(values)
    else:
        values_min, values_max = limits

    # Clip and normalize values
    values_clipped = np.clip(values, values_min, values_max)

    if values_max > values_min:
        values_norm = (values_clipped - values_min) / (values_max - values_min)
    else:
        values_norm = np.zeros_like(values_clipped)

    # Map to colormap
    if len(np.unique(values_norm)) > 1:
        values_color_idx = (values_norm * (n_color - 1)).astype(int)
        values_color_idx = np.clip(values_color_idx, 0, n_color - 1)
        coloring_rgb = cmap_colors[values_color_idx]
    else:
        # Single value - use last color
        coloring_rgb = cmap_colors[[n_color - 1] * len(values)]

    # Convert to hex
    coloring_hex = []
    for rgb in coloring_rgb:
        r, g, b = rgb
        hex_color = f"#{int(r*255):02x}{int(g*255):02x}{int(b*255):02x}"
        coloring_hex.append(hex_color)

    # Create region to color mapping
    region_to_color = dict(zip(regions, coloring_hex))

    # Load and modify SVG
    tree = ET.parse(template_path)
    root = tree.getroot()

    # Define namespace
    ns = {"svg": "http://www.w3.org/2000/svg"}

    # Update path colors
    for path in root.findall(".//svg:path", ns):
        path_id = path.get("id", "")
        if path_id:
            # Check if this path matches any region
            for region_name in regions:
                if path_id.startswith(region_name):
                    path.set("fill", region_to_color[region_name])
                    break

    # Update SVG dimensions (scaling)
    root.set("height", f"{scaling * 1756}mm")
    root.set("width", f"{scaling * 4224.5}mm")

    # Save SVG
    tree.write(output_path, encoding="utf-8", xml_declaration=True)

    # Optionally open in viewer
    if viewer:
        abs_path = os.path.abspath(output_path)
        webbrowser.open(f"file://{abs_path}")

    return output_path
