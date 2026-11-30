# RNA-seq analysis

- [RNA-seq workflow guides](workflows/README.md) cover GEO and SRA acquisition, expression preprocessing, gene correlations, Slurm jobs, and results conversion.
- [GSE201284 analysis script](workflows/GSE201284/scripts/GSE201284_all_feature_correlations.py) computes pairwise Pearson correlations within groups defined by sample metadata.
- [GSE201284 Slurm launcher](workflows/GSE201284/scripts/GSE201284.sh) provides a cluster job template. Set the project path, Python environment, input files, and cluster settings before submitting it.

## Run the GSE201284 example

The [expression matrix](workflows/GSE201284/raw_files/GSE201284_processed_TPM_sample.txt) and [metadata table](workflows/GSE201284/raw_files/sample_metadata_sample.tsv) are entirely synthetic. The metadata field `expression_sample_id` matches the sample columns in the matrix. The required `geo_accession` field uses fictional IDs in this example.

Run from the repository root.

```bash
python -m pip install numpy pandas scipy
python rna_seq/workflows/GSE201284/scripts/GSE201284_all_feature_correlations.py \
  --tpm rna_seq/workflows/GSE201284/raw_files/GSE201284_processed_TPM_sample.txt \
  --metadata rna_seq/workflows/GSE201284/raw_files/sample_metadata_sample.tsv \
  --output-root /tmp/GSE201284_example \
  --max-genes 3
```

The analysis writes per-group expression JSON to `genes/` and correlation JSON to `features/`. Correlations use at least three paired observations by default. The output root also contains run parameters, state, a manifest, and a success marker when the run completes. For an interrupted run, repeat the same command and output path to reuse completed files.

## Work with study data locally

Obtain the original inputs through the [GEO study record](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE201284). Keep full expression matrices, sample-level clinical metadata, submitter contact information, and generated outputs outside the repository. Pass local input paths using the required `--tpm` and `--metadata` options.
