# job.py

[Source file](job.py)

## What it does

GSE183019 Pearson correlation from a mapped CSV. Column A is the gene identifier, column B is omitted, and columns C onward contain numeric expression. Writes per-gene JSON and per-task checkpoints.

## How to use it

Run `python "job.py"` from this directory after installing the workflow dependencies and reviewing the paths used by the script.

[Synthetic expression inputs](../../samples/README.md) show the expected TSV or mapped CSV layout.
