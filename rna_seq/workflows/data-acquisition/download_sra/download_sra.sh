#!/bin/bash
#SBATCH --job-name=download_sra
#SBATCH --partition=amperenodes-medium
#SBATCH --cpus-per-task=4
#SBATCH --mem-per-cpu=8G
#SBATCH --time=2-00:00:00
#SBATCH --output=download_sra_%j.log
#SBATCH --error=download_sra_%j.log

# Load modules
module purge
module load shared rc-base
module load SRA-Toolkit/3.0.0-centos_linux64

# Directory to store downloaded .sra files
mkdir -p /path/to/research/data/rna/GSE146402_SRA/sra_files
cd /path/to/research/data/rna/GSE146402_SRA/sra_files

# Loop through each SRR ID
while read srr_id; do
    echo "Prefetching $srr_id ..."
    prefetch $srr_id -O ./   # store all .sra files in sra_files/
done < /path/to/research/data/rna/GSE146402_SRA/SRR_Acc_List.txt

echo "All .sra files downloaded successfully!"
