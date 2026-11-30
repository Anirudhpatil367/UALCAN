
#!/usr/bin/env python3
"""
download_datasets.py

Downloads GEO processed_TPM and series_matrix files for all datasets
under datasets/, skipping files that already exist.

Run:
    python download_datasets.py
"""

from pathlib import Path
import urllib.request
import gzip
import shutil

ROOT = Path("datasets")

DATASETS = [
    "GSE54460","GSE80609","GSE95413","GSE111177","GSE120741",
    "GSE126078","GSE128749","GSE135879","GSE146402","GSE147493",
    "GSE148397","GSE197780","GSE201284","GSE220095",
    "GSE229904","GSE237995",
]

def series_folder(gse:str)->str:
    return f"GSE{gse.replace('GSE','')[:-3]}nnn"

def download(url: str, dest: Path):
    if dest.exists():
        print(f"  ✓ {dest.name} exists - skipping")
        return
    print(f"  ↓ Downloading {dest.name}")
    urllib.request.urlretrieve(url, dest)

def gunzip_file(src: Path):
    if not src.exists():
        return
    out = src.with_suffix("")
    if out.exists():
        print(f"  ✓ {out.name} extracted - skipping")
        return
    print(f"  ↳ Extracting {src.name}")
    with gzip.open(src, "rb") as fin, open(out, "wb") as fout:
        shutil.copyfileobj(fin, fout)

def process(gse: str):
    print(f"\n=== {gse} ===")
    raw = ROOT / gse / "raw_files"
    raw.mkdir(parents=True, exist_ok=True)

    tpm_gz = raw / f"{gse}_processed_TPM.txt.gz"
    matrix_gz = raw / f"{gse}_series_matrix.txt.gz"

    tpm_url = (
        f"https://www.ncbi.nlm.nih.gov/geo/download/"
        f"?acc={gse}&format=file&file={gse}_processed_TPM.txt.gz"
    )

    matrix_url = (
        f"https://ftp.ncbi.nlm.nih.gov/geo/series/"
        f"{series_folder(gse)}/{gse}/matrix/{gse}_series_matrix.txt.gz"
    )

    try:
        download(tpm_url, tpm_gz)
    except Exception as e:
        print(f"  ! TPM download failed: {e}")

    try:
        download(matrix_url, matrix_gz)
    except Exception as e:
        print(f"  ! Matrix download failed: {e}")

    gunzip_file(tpm_gz)
    gunzip_file(matrix_gz)

def main():
    ROOT.mkdir(exist_ok=True)
    for gse in DATASETS:
        process(gse)
    print("\nDone.")

if __name__ == "__main__":
    main()
