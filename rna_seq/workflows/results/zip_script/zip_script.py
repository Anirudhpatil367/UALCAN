#!/usr/bin/env python3

#SBATCH --job-name=zip_json

#SBATCH --output=zip_json.out

#SBATCH --error=zip_json.err

#SBATCH --time=01:00:00

#SBATCH --mem=4G


import os

import zipfile



def zip_folder(folder_path, output_zip):

    with zipfile.ZipFile(output_zip, 'w', zipfile.ZIP_DEFLATED) as zipf:

        for root, dirs, files in os.walk(folder_path):

            for file in files:

                full_path = os.path.join(root, file)

                arcname = os.path.relpath(full_path, folder_path)

                zipf.write(full_path, arcname)



folder_to_zip = "/path/to/research/data/Feb_8_2025/13_march_2025/filtered_files_JSON"

output_zip_file = "/path/to/research/data/Feb_8_2025/13_march_2025/filtered_files_JSON.zip"



zip_folder(folder_to_zip, output_zip_file)

print("Zipping complete!")
