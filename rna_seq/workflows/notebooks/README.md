# Notebooks

Open the notebooks with Jupyter. Set the paths in the relevant cells before running. Saved cell outputs and execution counts were cleared. Review exploratory cells individually before running the entire notebook.

## File guide

- [`Untitled.ipynb`](Untitled/README.md) — Preprocesses FPKM tables using an Ensembl-to-gene-name mapping, retains protein-coding entries, and filters low-expression rows.
- [`batch.ipynb`](batch/README.md) — Explores loading expression matrices, calculating Pearson correlations, partitioning pairs by Slurm task, and writing intermediate outputs. Contains several prototype variants.
