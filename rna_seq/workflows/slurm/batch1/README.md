# batch1.sh

[Source file](batch1.sh)

## What it does

Historical alternate launcher for `txt_to_json.py`. Fix the split script path in its `srun` line before submission.

## How to use it

After reviewing the path, modules, and resource settings, submit with `sbatch "batch1.sh"`.

The [Slurm index](../README.md) lists the launcher mappings. Point the command at the corresponding script in the workflow tree. Launchers marked historical require source files from outside this archive.
