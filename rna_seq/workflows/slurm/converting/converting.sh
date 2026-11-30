#!/bin/bash
#SBATCH --job-name=txt_to_json
#SBATCH --output=job_output.txt
#SBATCH --error=job_error.txt
#SBATCH --time=48:00:00
#SBATCH --partition=intel-dcb
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=16
#SBATCH --mem=64G

module load Anaconda3/2023.07-2
source activate myenv

python /path/to/research/data/02April2025/raw_filtered/txt_to_json.py
