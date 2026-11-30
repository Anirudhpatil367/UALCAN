#fianl 100@mast code
import pandas as pd
import numpy as np
from scipy.stats import pearsonr
import time
import os
import itertools

# Start time for performance monitoring
start_time = time.time()

# Load SLURM environment variables
slurm_task_id = int(os.getenv("SLURM_PROCID", 0))  # Task ID (0, 1, 2, 3 for 4 tasks)
slurm_ntasks = int(os.getenv("SLURM_NTASKS", 1))  # Total tasks (4 in this case)

# Load the dataset (ensure the first row is treated as the header)
df = pd.read_csv('/path/to/research/data/Feb_8_2025/filtered_raw_files/filtered_rawSCANB_9206-ER_0-FPKM/SCANB_9206-ER_0-FPKM_filtered_1.1.txt', delimiter='\t', index_col=0)
print(f"File loaded successfully by Task {slurm_task_id}")

# Convert dataframe to NumPy array for faster computation
data_array = df.to_numpy()
feature_names = df.index.to_list()  # Gene names are in the index of the dataframe

# Check if data_array and feature_names match in size
assert len(feature_names) == data_array.shape[0], "Mismatch between data array and feature names!"

# Ensure the output directory exists
output_dir = '/path/to/research/data/Feb_8_2025/filtered_raw_files/filtered_rawSCANB_9206-ER_0-FPKM/'
if not os.path.exists(output_dir):
    os.makedirs(output_dir)

# Function to write the results into a gene-specific text file with scientific notation for p-value
def write_results(gene, feature, corr, p_value):
    # Create a filename using the gene's name (e.g., TSPAN6.txt)
    filename = os.path.join(output_dir, f'{gene}.txt')

    # If the file does not exist, write a header first
    file_exists = os.path.exists(filename)
    with open(filename, 'a') as f:
        if not file_exists:
            f.write('Feature1\tFeature2\tpc\tp-value\n')  # Write header only once
        # Use scientific notation for p-value formatting
        f.write(f'{gene}\t{feature}\t{corr:12f}\t{p_value:.6e}\n')  # 6 digits for scientific notation
        f.flush()  # Ensure the result is immediately written to the file

# Iterate through all feature pairs and write to file progressively
for i, j in itertools.combinations(range(len(feature_names)), 2):
    feature1, feature2 = feature_names[i], feature_names[j]
    corr, p_value = pearsonr(data_array[i], data_array[j])

    # Apply filtering criteria and write to filtered CSV file
    if (0.3 < abs(corr) < 1.0 or -1.0 < corr < -0.3) and p_value < 0.05:
        # Write results for this comparison into the file for feature1
        write_results(feature1, feature2, corr, p_value)

# Calculate total execution time
end_time = time.time()
elapsed_time = end_time - start_time
print(f"Task {slurm_task_id} completed in {elapsed_time // 60:.0f} min {elapsed_time % 60:.0f} sec.")
