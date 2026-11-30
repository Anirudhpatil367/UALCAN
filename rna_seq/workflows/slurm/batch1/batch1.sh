#!/bin/bash
#SBATCH --job-name=pearson_correlation      # Job name
#SBATCH --output=job_output.txt             # Standard output file
#SBATCH --error=job_error.txt               # Standard error file
#SBATCH --time=96:00:00                     # Time limit (48 hours for long job)
#SBATCH --partition=long                    # Use the long partition for long-duration jobs
#SBATCH --ntasks=1                          # Number of tasks (helps in parallelism)
#SBATCH --cpus-per-task=16                  # CPU cores per task (total: 64 cores)
#SBATCH --mem=64GB                          # Allocate 64GB RAM (adjust if needed)

# Load the Anaconda environment
module load Anaconda3/2023.07-2

# Activate the Conda environment
source activate myenv

# Run the Python script with srun for better Slurm resource management
srun python /path/to/research/data/02April2025 /raw_filtered/txt_to_json.py

# Print completion message
echo "Job completed at $(date)"
