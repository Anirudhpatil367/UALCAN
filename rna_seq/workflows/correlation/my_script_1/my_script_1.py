import pandas as pd
import numpy as np
from scipy.stats import pearsonr
import itertools
import time

# Start time for performance monitoring
start_time = time.time()

# Load the data from the file
df = pd.read_csv('/path/to/research/data/Update_1.1/SCANB_9206-Non_TNBC-FPKM.txt', delimiter='\t', index_col=0, header=0)
print("File loaded successfully")

# Convert dataframe to NumPy array for faster computation
data_array = df.to_numpy()
feature_names = df.index.to_list()

# Prepare output file paths
raw_output_file = '/path/to/research/data/Update_1.1/Raw_files/streaming_raw_pearson_results_higher_node.csv'
filtered_output_file = '/path/to/research/data/Update_1.1/filtered_files/streaming_filtered_pearson_results_higher_node.csv'

# Write headers to the raw and filtered CSV files
with open(raw_output_file, 'w') as raw_file:
    raw_file.write('Feature1,Feature2,Pearson Coefficient,P-value\n')
with open(filtered_output_file, 'w') as filtered_file:
    filtered_file.write('Feature1,Feature2,Pearson Coefficient,P-value\n')

# Iterate through all feature pairs and compute Pearson correlation
for i, j in itertools.combinations(range(len(feature_names)), 2):
    feature1, feature2 = feature_names[i], feature_names[j]
    corr, p_value = pearsonr(data_array[i], data_array[j])

    # Write raw results to the CSV file
    with open(raw_output_file, 'a') as raw_file:
        raw_file.write(f'{feature1},{feature2},{corr},{p_value}\n')

    # Apply filtering criteria and write to filtered CSV file
    if (0.3 < abs(corr) < 1.0 or -1.0 < corr < -0.3) and p_value < 0.05:
        with open(filtered_output_file, 'a') as filtered_file:
            filtered_file.write(f'{feature1},{feature2},{corr},{p_value}\n')

    # Print progress every 1000 iterations (you can adjust this as needed)
    if j % 5000 == 0:
        print(f'Processed up to feature pair: {feature1} vs {feature2}')

# Calculate total execution time
end_time = time.time()
elapsed_time = end_time - start_time
print(f"Total time taken: {elapsed_time // 60:.0f} minutes and {elapsed_time % 60:.0f} seconds.")
print(f"Results saved to '{raw_output_file}' and '{filtered_output_file}'.")
