#!/bin/bash
#SBATCH --job-name=pearson_correlation      # Job name
#SBATCH --output=job_output.txt             # Standard output file
#SBATCH --error=job_error.txt               # Standard error file
#SBATCH --time=48:00:00                     # Time limit (48 hours for long job)
#SBATCH --partition=long                    # Use the long partition for long-duration jobs
#SBATCH --ntasks=16                          # Increase number of tasks
#SBATCH --cpus-per-task=4                   # CPUs per task (adjust this based on how you want to distribute the workload)
#SBATCH --mem=64GB                          # Memory (adjust as needed)

# Load the Anaconda environment
module load Anaconda3/2023.07-2

# Activate the Conda environment
source activate myenv

# Run the Python script
python /path/to/research/my_script_1.py
