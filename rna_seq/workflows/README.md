# RNA-seq workflows

This folder contains UALCAN research code for acquiring public expression datasets, preparing gene expression tables, running pairwise Pearson correlations, and packaging results on Slurm. Each script and notebook has a dedicated folder containing its source file and a README covering its purpose and use.

| Area | Work captured |
| --- | --- |
| [Data acquisition](data-acquisition/) | GEO processed files, SRA archives, and FASTQ grouping |
| [Correlation](correlation/) | GSE183019 and SCAN-B expression correlation scripts |
| [Results](results/) | Tabular correlation results to JSON and ZIP packaging |
| [Slurm](slurm/) | Dataset and results-processing job launchers |
| [Notebooks](notebooks/) | Expression preprocessing and correlation experiments |
| [Pipeline scaffold](pipeline-scaffold/) | Configuration and logging for the proposed modular pipeline |
| [Synthetic inputs](samples/) | Small examples of the local table formats |
| [GSE201284](GSE201284/) | Study-specific Pearson correlation script, Slurm launcher, and synthetic inputs |

Install the Python dependencies inside a virtual environment.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Set local paths before running a script. Use a Slurm installation and the required cluster modules for batch jobs. Keep the original data, generated results, cluster logs, checkpoints, and credentials outside Git. Verify each workload with synthetic inputs before submitting full research datasets.

The source archive contained empty Python modules and an empty dataset list for the modular pipeline. Three historical Slurm launchers reference scripts absent from the archive. The research workflows require their local datasets and cluster configuration for full execution.
