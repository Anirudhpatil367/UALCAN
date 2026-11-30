"""
config.py

Global configuration for the Gene Correlation Pipeline.

Only framework-level settings belong here.

Analysis-specific parameters (race, age, stage, p-value, etc.)
belong inside analysis/*.py
"""

from pathlib import Path
import os

###############################################################################
# PATHS
###############################################################################

PIPELINE_ROOT = Path(__file__).resolve().parent

DATASETS_ROOT = PIPELINE_ROOT.parent / "datasets"

OUTPUT_ROOT = PIPELINE_ROOT / "output"

LOG_ROOT = PIPELINE_ROOT / "logs"

STATE_ROOT = PIPELINE_ROOT / "state"

CHECKPOINT_ROOT = STATE_ROOT / "checkpoints"

WORKER_STATE_ROOT = STATE_ROOT / "workers"

CONFIG_ROOT = PIPELINE_ROOT / "configs"

###############################################################################
# DATASET
###############################################################################

DATASET_LIST_FILE = PIPELINE_ROOT / "datasets.txt"

###############################################################################
# SLURM
###############################################################################

SLURM_JOB_ID = os.getenv("SLURM_JOB_ID", "")

SLURM_JOB_NAME = os.getenv("SLURM_JOB_NAME", "")

SLURM_NODELIST = os.getenv("SLURM_JOB_NODELIST", "")

SLURM_CPUS = int(
    os.getenv(
        "SLURM_CPUS_PER_TASK",
        "8"
    )
)

###############################################################################
# WORKERS
###############################################################################

MAX_DATASET_WORKERS = 5

GENE_WORKERS = SLURM_CPUS

###############################################################################
# CHECKPOINTING
###############################################################################

RESUME_ENABLED = True

CHECKPOINT_INTERVAL = 25

ATOMIC_WRITES = True

###############################################################################
# SKIP OPTIONS
###############################################################################

SKIP_COMPLETED_DATASETS = True

SKIP_COMPLETED_ANALYSES = True

SKIP_COMPLETED_GENES = True

###############################################################################
# RESUME
###############################################################################

AUTO_RESUME = True

VERIFY_EXISTING_OUTPUT = True

OVERWRITE_EXISTING = False

SKIP_EXISTING_OUTPUTS = True

FORCE_RERUN = False

###############################################################################
# STATE FILES
###############################################################################

MASTER_STATE_FILE = STATE_ROOT / "master_state.json"

WORKER_STATE_FILE = STATE_ROOT / "workers.json"

###############################################################################
# LOGGING
###############################################################################

LOG_LEVEL = "INFO"

ENABLE_CONSOLE_LOG = True

ENABLE_FILE_LOG = True

###############################################################################
# DIRECTORY CREATION
###############################################################################

REQUIRED_DIRECTORIES = [

    OUTPUT_ROOT,

    LOG_ROOT,

    STATE_ROOT,

    CHECKPOINT_ROOT,

    WORKER_STATE_ROOT

]


def initialize_directories():

    for directory in REQUIRED_DIRECTORIES:

        directory.mkdir(
            parents=True,
            exist_ok=True
        )


initialize_directories()
