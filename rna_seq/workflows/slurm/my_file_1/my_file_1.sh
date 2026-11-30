#!/bin/bash
#SBATCH --job-name=pearson_correlation      # Job name
#SBATCH --output=job_output.txt             # Standard output file
#SBATCH --error=job_error.txt               # Standard error file
#SBATCH --time=48:00:00                     # Time limit (48 hours for long job)
#SBATCH --partition=medium                    # Use the long partition for long-duration jobs
#SBATCH --ntasks=2                          # Number of tasks (helps in parallelism)
#SBATCH --cpus-per-task=8                  # CPU cores per task (total: 64 cores)
#SBATCH --mem=64GB                          # Allocate 64GB RAM (adjust if needed)

# Load the Anaconda environment
module load Anaconda3/2023.07-2

# Activate the Conda environment
source activate myenv

# Print job details for debugging
echo "Starting Pearson correlation job"
echo "Running on $(hostname)"
echo "Allocated CPUs: $SLURM_CPUS_ON_NODE"
echo "Job started at $(date)"

# Run the Python script with srun for better Slurm resource management
srun python /path/to/research/my_code_test_only_txt.py

# Print completion message
echo "Job completed at $(date)"
