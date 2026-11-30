# Results

Run these after correlation outputs exist. Point the scripts at your working directory and keep generated files out of Git.

## File guide

- [`txt_to_json.py`](txt_to_json/README.md) — Walks cohort output folders, converts tab-separated correlation tables to JSON records, and stores them in a JSON output folder.
- [`zip_script.py`](zip_script/README.md) — Packages the generated JSON output directory into a ZIP archive. Set the source folder and destination ZIP before running.
