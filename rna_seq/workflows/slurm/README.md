# Slurm

These launchers reflect the original HPC setup. Set the partition, resources, environment modules, and path to the matching script before submission. Start with a small test allocation. Python launched directly runs once, even when a job requests multiple tasks.

## File guide

- [`job_script.sh`](job_script/README.md) — Historical launcher for `my_script.py`, whose source is absent from the archive.
- [`job_script_second.sh`](job_script_second/README.md) — Launcher for `my_script_1.py`. Invokes Python directly inside the allocation.
- [`job_script_sixth_sh`](job_script_sixth_sh/README.md) — Launcher for `my_script_filtered_only.py`. Retains its original filename and runs with `sbatch`.
- [`my_code_1.sh`](my_code_1/README.md) — Historical launcher for `my_code_test.py`, whose source is absent.
- [`my_file_1.sh`](my_file_1/README.md) — Historical launcher for `my_code_test_only_txt.py`, whose source is absent.
- [`job_1.sh`](job_1/README.md) — Launcher for the SCAN-B ER-negative `job_1.py` script.
- [`first_50.sh`](first_50/README.md) — Launcher for the non-TNBC `first_50.py` script.
- [`first_50 (1).sh`](first_50-1/README.md) — Alternate launcher for `first_50.py`. The command targets the same script as the other launcher.
- [`converting.sh`](converting/README.md) — Launcher for `txt_to_json.py` after correlation outputs are available.
- [`batch1.sh`](batch1/README.md) — Historical alternate launcher for `txt_to_json.py`. Fix the split script path in its `srun` line before submission.
- [`gse183019_job.sh`](gse183019_job/README.md) — Bash/Slurm launcher for GSE183019 `job.py`, despite the original Python extension. Submit via `sbatch`.
