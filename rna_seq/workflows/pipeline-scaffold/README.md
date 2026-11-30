# Pipeline scaffold

This folder preserves the two implemented support modules. The archive contained empty entry points and empty analysis, core, common, scheduler, and worker modules. The scaffold requires those implementations before it can run end to end.

## File guide

- [`config.py`](config/README.md) — Defines dataset and runtime paths, Slurm environment settings, worker options, checkpoint flags, and logging settings for a planned pipeline.
- [`logger.py`](logger/README.md) — Provides common logger setup plus master, dataset, and worker loggers. Imports settings from `config.py`.
