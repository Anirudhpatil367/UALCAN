# combining_fastq.sh

[Source file](combining_fastq.sh)

## What it does

Reads an SRR-to-GSM CSV and combines existing paired `_1.fastq.gz` and `_2.fastq.gz` files by sample. Use an empty output directory for each run because the script appends to existing files.

## How to use it

After reviewing the path, modules, and resource settings, submit with `sbatch "combining_fastq.sh"`.

See the [workflow index](../../README.md) for setup.
