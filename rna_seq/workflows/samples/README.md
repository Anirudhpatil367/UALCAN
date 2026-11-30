# Synthetic inputs

- Use either `expression-a.tsv` or `expression-b.tsv` for the SCAN-B correlation scripts.
- Use either `mapped-expression-a.csv` or `mapped-expression-b.csv` for GSE183019 `job.py`.
- Put the two `correlations-*.txt` examples under a test cohort subfolder for `txt_to_json.py`. Run `zip_script.py` against the resulting JSON folder.
- The GEO downloader uses its embedded accession list. The configuration and logger modules have no input tables.
