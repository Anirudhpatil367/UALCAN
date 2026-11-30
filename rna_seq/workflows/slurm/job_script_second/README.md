# job_script_second.sh

[Source file](job_script_second.sh)

## What it does

Launcher for `my_script_1.py`. Invokes Python directly inside the allocation.

## How to use it

After reviewing the path, modules, and resource settings, submit with `sbatch "job_script_second.sh"`.

The [Slurm index](../README.md) lists the launcher mappings. Point the command at the corresponding script in the workflow tree. Launchers marked historical require source files from outside this archive.
