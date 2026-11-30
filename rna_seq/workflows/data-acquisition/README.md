# Data acquisition

Use Python 3 for GEO downloads. The SRA scripts require Bash, Slurm, and the SRA Toolkit for download. Review study accessions and choose your local download directory before running.

## File guide

- [`download_datasets.py`](download_datasets/README.md) — Downloads expected processed TPM and series matrix files for the GEO accessions listed in the script. Stores them under `datasets/<accession>/raw_files/`. Availability and filenames vary by study.
- [`download_sra.sh`](download_sra/README.md) — Slurm wrapper for SRA Toolkit `prefetch`. Reads one SRR accession per line and saves .sra files. Requires a separate FASTQ conversion step before combining reads.
- [`combining_fastq.sh`](combining_fastq/README.md) — Reads an SRR-to-GSM CSV and combines existing paired `_1.fastq.gz` and `_2.fastq.gz` files by sample. Use an empty output directory for each run because the script appends to existing files.
