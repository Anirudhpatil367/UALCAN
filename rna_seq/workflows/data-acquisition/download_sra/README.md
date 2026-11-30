# download_sra.sh

[Source file](download_sra.sh)

## What it does

Slurm wrapper for SRA Toolkit `prefetch`. Reads one SRR accession per line and saves .sra files. Requires a separate FASTQ conversion step before combining reads.

## How to use it

After reviewing the path, modules, and resource settings, submit with `sbatch "download_sra.sh"`.

See the [workflow index](../../README.md) for setup.
