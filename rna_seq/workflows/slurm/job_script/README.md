# job_script.sh

[Source file](job_script.sh)

## What it does

Historical launcher for `my_script.py`, whose source is absent from the archive.

## How to use it

After reviewing the path, modules, and resource settings, submit with `sbatch "job_script.sh"`.

The [Slurm index](../README.md) lists the launcher mappings. Point the command at the corresponding script in the workflow tree. Launchers marked historical require source files from outside this archive.
