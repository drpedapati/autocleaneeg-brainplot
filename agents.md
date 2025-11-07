# Agent Instructions

## Pre-Hook: Exploratory Workflow Control

1. **Script numbering system**
   – Scripts are numbered sequentially `001–100` for exploratory phase.
   – When instructed to advance ("increase the series by 100"), the next block is `101–200`, etc.
   – Each new script or major variant must carry its numeric prefix in filename and in any derived outputs.
     Example: script `003_explore_psd.py` produces output files named `003_output_alpha_map.png`, `003_results.csv`, etc.

2. **Directory structure**
   – `exploratory/` folder: holds all scripts and outputs from the exploratory phase.
   – `production/` folder: empty placeholder until production transition.
   – No crossover of files between these directories.

3. **Execution behavior**
   – The pre-hook is invoked before any AI-assisted generation or modification of scripts.
   – It ensures numbering continuity, directory routing, and naming conformity before execution begins.
   – The AI refers to the pre-hook before generating, editing, or saving exploratory code.

4. **Progression protocol**
   – "Increase the series by 100" signals promotion to the next script block.
   – Upon that signal, create new numbered range and maintain the same directory conventions.

5. **Output convention**
   – All outputs inherit the prefix of their source script.
   – Outputs with identical numeric prefix are considered derivatives of the same exploratory step.

6. **Git commit protocol**
   – Commit after every step or significant change.
   – Use descriptive commit messages that reference the script number and what was accomplished.
   – Example: `git commit -m "003: Add PSD exploration script and initial alpha map output"`

7. **Gitignore maintenance**
   – Update `.gitignore` proactively when generating large files (images, datasets, models, etc.).
   – Common patterns to ignore: `*.png`, `*.jpg`, `*.pdf`, `*.h5`, `*.pkl`, `*.npy`, `*.npz`, `*.pt`, `*.pth`, `output/`, `results/`, `models/`, `data/processed/`, etc.
   – Ensure all generated outputs that are large or binary are excluded from git tracking.
   – Review `.gitignore` before each commit to prevent accidentally committing large files.

---

Use this pre-hook as a standing directive before any script creation or modification.
