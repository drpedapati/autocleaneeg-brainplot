"""Create comprehensive CSV templates with instructions."""

import csv
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

# Get script directory
script_dir = Path(__file__).parent
atlas_dir = script_dir / "autocleaneeg_brainplot" / "atlases"
output_dir = script_dir / "templates"
output_dir.mkdir(exist_ok=True)

atlases = ["aparc", "aparc_aseg", "lausanne120", "lausanne120_aseg", "lausanne250", "wbb47"]
ns = {"svg": "http://www.w3.org/2000/svg"}

# Atlas descriptions
atlas_descriptions = {
    "aparc": "Desikan-Killiany cortical atlas (68 regions)",
    "aparc_aseg": "Desikan-Killiany + subcortical regions (82 regions)",
    "lausanne120": "Cammoun 120 sub-parcellation (120 regions)",
    "lausanne120_aseg": "Lausanne120 + subcortical (134 regions)",
    "lausanne250": "Cammoun 250 sub-parcellation (250 regions)",
    "wbb47": "Walker-von Bonin & Bailey macaque atlas (39 regions)",
}

print("=" * 60)
print("Generating CSV Templates for Atlas Region Mapping")
print("=" * 60)

for atlas in atlases:
    print(f"\n[{atlas}] Processing...")
    template_path = atlas_dir / f"{atlas}_template.svg"

    if not template_path.exists():
        print(f"  ✗ Template not found: {template_path}")
        continue

    # Parse SVG and extract region names
    tree = ET.parse(template_path)
    root = tree.getroot()

    # Extract unique region names from path IDs
    regions = set()
    for path in root.findall(".//svg:path", ns):
        path_id = path.get("id", "")
        if path_id:
            # Extract base region name
            parts = path_id.strip().split("_")
            if len(parts) >= 2:
                base = "_".join(parts[:-1]) + "_"
                regions.add(base)

    regions_sorted = sorted(regions)

    # Create CSV template with instructions
    csv_path = output_dir / f"{atlas}_template.csv"
    with open(csv_path, "w", newline="") as f:
        writer = csv.writer(f)

        # Header with instructions
        writer.writerow(["# AutoCleanEEG-BrainPlot CSV Template"])
        writer.writerow([f"# Atlas: {atlas}"])
        writer.writerow([f"# Description: {atlas_descriptions[atlas]}"])
        writer.writerow(["#"])
        writer.writerow(["# INSTRUCTIONS:"])
        writer.writerow(["# 1. Keep the 'region_name' column EXACTLY as shown"])
        writer.writerow(["# 2. Replace the 'value' column with your actual data"])
        writer.writerow(["# 3. The 'notes' column is optional (you can delete it)"])
        writer.writerow(["# 4. Save as CSV and use with plot_brain() function"])
        writer.writerow(["#"])
        writer.writerow(["region_name", "value", "notes"])

        # Add example values
        import numpy as np

        example_values = np.linspace(0.1, 0.9, len(regions_sorted))
        for region, value in zip(regions_sorted, example_values):
            writer.writerow([region, f"{value:.3f}", "example"])

    print(f"  ✓ Created: {csv_path} ({len(regions_sorted)} regions)")

print("\n" + "=" * 60)
print("Template Generation Complete!")
print("=" * 60)
print(f"\nTemplates saved to: {output_dir}/")
print("\nUsage Example:")
print("  import pandas as pd")
print("  from autocleaneeg_brainplot import plot_brain")
print("  ")
print("  # Load your data")
print("  df = pd.read_csv('templates/aparc_template.csv', comment='#')")
print("  ")
print("  # Extract regions and values")
print("  regions = df['region_name'].values")
print("  values = df['value'].values")
print("  ")
print("  # Create plot")
print("  plot_brain(regions, values, atlas='aparc', save_path='output')")
