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

# Output file path for filtered correlations
filtered_output_file = '/path/to/research/data/Update_1.1/filtered_files/streaming_filtered_pearson_results_higher_node_only.csv'

# Write header for the filtered file
with open(filtered_output_file, 'w') as filtered_file:
    filtered_file.write('Feature1,Feature2,Pearson Coefficient,P-value\n')

# Store filtered results in a list for batch writing
filtered_results = []

# Iterate through feature pairs and compute Pearson correlation
for i, j in itertools.combinations(range(len(feature_names)), 2):
    feature1, feature2 = feature_names[i], feature_names[j]
    corr, p_value = pearsonr(data_array[i], data_array[j])

    # Apply filtering criteria and store in list
    if (0.3 < abs(corr) < 1.0 or -1.0 < corr < -0.3) and p_value < 0.05:
        filtered_results.append(f'{feature1},{feature2},{corr},{p_value}')

    # Write to file in batches of 10,000 for efficiency
    if len(filtered_results) >= 10000:
        with open(filtered_output_file, 'a') as filtered_file:
            filtered_file.write("\n".join(filtered_results) + "\n")
        filtered_results = []  # Clear buffer

    # Print progress every 5000 iterations
    if j % 500000 == 0:
        print(f'Processed up to feature pair: {feature1} vs {feature2}')

# Write any remaining results
if filtered_results:
    with open(filtered_output_file, 'a') as filtered_file:
        filtered_file.write("\n".join(filtered_results) + "\n")

# Calculate total execution time
end_time = time.time()
elapsed_time = end_time - start_time
print(f"Total time taken: {elapsed_time // 60:.0f} minutes and {elapsed_time % 60:.0f} seconds.")
print(f"Filtered results saved to '{filtered_output_file}'.")
