import pandas as pd
import numpy as np
from scipy.stats import pearsonr
import os
import itertools
import json

# SLURM variables
slurm_task_id = int(os.getenv("SLURM_PROCID", 0))
slurm_ntasks = int(os.getenv("SLURM_NTASKS", 1))

# Input CSV
input_file = "/path/to/research/data/27_may_2026/GSE183019/master/GSE183019_TPM_GSM_MAPPED.csv"

# Output folders
output_dir = "/path/to/research/data/27_may_2026/GSE183019/output_json"
checkpoint_dir = "/path/to/research/data/27_may_2026/GSE183019/checkpoints"

# Create folders
os.makedirs(output_dir, exist_ok=True)
os.makedirs(checkpoint_dir, exist_ok=True)

# Checkpoint file
checkpoint_file = os.path.join(
    checkpoint_dir,
    f"task_{slurm_task_id}.txt"
)

# Load CSV
df = pd.read_csv(input_file)

print(f"Dataset loaded by Task {slurm_task_id}")

# Column A = gene names
feature_names = df.iloc[:, 0].astype(str).tolist()

# Drop ONLY column B
# Use column C onward for correlations
data_array = df.iloc[:, 2:].astype(np.float64).to_numpy()

print(f"Total genes: {len(feature_names)}")

# Resume support
last_processed = -1

if os.path.exists(checkpoint_file):

    try:

        with open(checkpoint_file, "r") as f:
            last_processed = int(f.read().strip())

        print(f"Resuming from pair {last_processed}")

    except:
        last_processed = -1

# Write JSON result
def write_results(gene, feature, corr, p_value):

    filename = os.path.join(
        output_dir,
        f"{gene}.json"
    )

    # Load existing JSON
    if os.path.exists(filename):

        try:

            with open(filename, "r") as f:
                data = json.load(f)

        except:
            data = []

    else:
        data = []

    # Append result
    data.append({

        "Feature1": gene,
        "Feature2": feature,
        "pearson_correlation": round(float(corr), 6),
        "p_value": format(float(p_value), ".6e")

    })

    # Save JSON
    with open(filename, "w") as f:

        json.dump(
            data,
            f,
            indent=4
        )

# Generate permutations
all_pairs = itertools.permutations(
    range(len(feature_names)),
    2
)

# Split work across SLURM tasks
pairs_for_this_task = (

    (idx, pair)

    for idx, pair in enumerate(all_pairs)

    if idx % slurm_ntasks == slurm_task_id
)

processed_count = 0
global_idx = -1

# Main loop
for global_idx, (i, j) in pairs_for_this_task:

    # Skip completed pairs
    if global_idx <= last_processed:
        continue

    feature1 = feature_names[i]
    feature2 = feature_names[j]

    try:

        corr, p_value = pearsonr(
            data_array[i],
            data_array[j]
        )

        # Filter correlations
        if abs(corr) > 0.3 and p_value < 0.05:

            write_results(
                feature1,
                feature2,
                corr,
                p_value
            )

    except Exception as e:

        print(
            f"Error processing "
            f"{feature1} vs {feature2}: {e}"
        )

    # Save checkpoint every 1000 pairs
    if processed_count % 1000 == 0:

        with open(checkpoint_file, "w") as f:
            f.write(str(global_idx))

    processed_count += 1

# Final checkpoint
if global_idx != -1:

    with open(checkpoint_file, "w") as f:
        f.write(str(global_idx))

print(f"Task {slurm_task_id} completed")
