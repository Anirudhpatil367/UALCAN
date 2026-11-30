# Correlation

Install the Python dependencies from the parent folder. Edit each script’s input and output paths before running it. For TSV scripts, use genes as rows and expression samples as numeric columns. Use separate output directories for each run and keep Slurm task counts fixed when resuming a GSE183019 run.

## File guide

- [`job.py`](job/README.md) — GSE183019 Pearson correlation from a mapped CSV. Column A is the gene identifier, column B is omitted, and columns C onward contain numeric expression. Writes per-gene JSON and per-task checkpoints.
- [`job_1.py`](job_1/README.md) — SCAN-B ER-negative FPKM Pearson correlation. Reads a gene-by-sample TSV and appends filtered correlations to per-gene text files.
- [`first_50.py`](first_50/README.md) — SCAN-B non-TNBC FPKM Pearson correlation from a filtered gene-by-sample TSV. The current loop traverses all gene pairs and writes per-gene text outputs.
- [`first_50 (1).py`](first_50-1/README.md) — Alternate path configuration for the non-TNBC FPKM correlation script. Reads a filtered TSV and writes per-gene text outputs.
- [`my_script_1.py`](my_script_1/README.md) — Computes pairwise Pearson correlations from a gene-by-sample TSV and streams raw and filtered results into separate CSV files.
- [`my_script_filtered_only.py`](my_script_filtered_only/README.md) — Computes pairwise Pearson correlations from a gene-by-sample TSV and writes only filtered results to CSV in batches.
