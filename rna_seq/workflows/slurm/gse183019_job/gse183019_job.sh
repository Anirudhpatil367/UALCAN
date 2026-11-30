#!/bin/bash
#SBATCH --job-name=pearson_json
#SBATCH --output=pearson_%j.out
#SBATCH --error=pearson_%j.err
#SBATCH --nodes=1
#SBATCH --ntasks=16
#SBATCH --cpus-per-task=1
#SBATCH --mem=0
#SBATCH --time=6-00:00:00
#SBATCH --partition=intel-dcb
#SBATCH --requeue

# Activate environment
source /path/to/research/GSE_venv/bin/activate

# Move to working directory
cd /path/to/research/data/27_may_2026/GSE183019/codes/

# Run job
srun python job.py
