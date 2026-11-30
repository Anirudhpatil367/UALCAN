#!/bin/bash
#SBATCH --job-name=combine_fastq
#SBATCH --partition=amd-hdr100
#SBATCH --cpus-per-task=4
#SBATCH --mem-per-cpu=16G
#SBATCH --time=5-00:00:00
#SBATCH --output=combine_fastq_%j.log
#SBATCH --error=combine_fastq_%j.log

cd /path/to/research/data/rna/GSE146402_SRA/fastq_files

# Output directory for combined FASTQs
mkdir -p combined_fastq

# Read mapping CSV (comma-separated) and combine by sample
tail -n +2 /path/to/research/data/rna/GSE146402_SRA/srr_to_sample_mapping.csv | \
while IFS=',' read -r srr gsm; do
    echo "Processing $gsm ..."

    r1="${srr}_1.fastq.gz"
    r2="${srr}_2.fastq.gz"

    if [[ -f "combined_fastq/${gsm}_1.fastq.gz" ]]; then
        cat "$r1" >> "combined_fastq/${gsm}_1.fastq.gz"
        cat "$r2" >> "combined_fastq/${gsm}_2.fastq.gz"
    else
        cp "$r1" "combined_fastq/${gsm}_1.fastq.gz"
        cp "$r2" "combined_fastq/${gsm}_2.fastq.gz"
    fi
done

echo "All SRRs combined by GSM sample!"
