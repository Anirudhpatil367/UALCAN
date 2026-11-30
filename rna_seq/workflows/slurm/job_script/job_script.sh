#!/bin/bash
#SBATCH --job-name=pearson_correlation      # Job name
#SBATCH --output=job_output.txt             # Standard output file
#SBATCH --error=job_error.txt               # Standard error file
#SBATCH --time=48:00:00                     # Time limit (48 hours for long job)
#SBATCH --partition=long                    # Use the long partition for long-duration jobs
#SBATCH --ntasks=1                          # Single task (serial execution)
#SBATCH --cpus-per-task=16                  # CPU cores per task (adjust based on resources needed)
#SBATCH --mem=64GB                          # Memory (adjust as needed)

# Load the Anaconda environment
module load Anaconda3/2023.07-2

# Activate the Conda environment
source activate myenv

# Run the Python script
python /path/to/research/my_script.py
