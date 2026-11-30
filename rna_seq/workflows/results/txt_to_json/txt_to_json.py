import os
import pandas as pd

# Source folder
source_root = "/path/to/research/data/02April2025/raw_filtered"

# Output json folder
json_root = os.path.join(source_root, "json")
os.makedirs(json_root, exist_ok=True)

# Walk through all folders/subfolders
for root, dirs, files in os.walk(source_root):

    # Skip json output folder itself
    if root.startswith(json_root):
        continue

    # Preserve folder structure
    relative_path = os.path.relpath(root, source_root)
    target_folder = os.path.join(json_root, relative_path)
    os.makedirs(target_folder, exist_ok=True)

    # Convert all txt files
    for file in files:
        if file.endswith(".txt"):

            txt_path = os.path.join(root, file)
            json_name = file[:-4] + ".json"
            json_path = os.path.join(target_folder, json_name)

            try:
                df = pd.read_csv(txt_path, sep="\t", engine="python")
                df.to_json(json_path, orient="records", indent=4)
                print("Converted:", txt_path)

            except Exception as e:
                print("Skipped:", txt_path, e)

print("All txt files converted to json.")
