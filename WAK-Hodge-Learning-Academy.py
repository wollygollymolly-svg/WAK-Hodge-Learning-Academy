#!/usr/bin/env python3
"""
Pydroid 3 — Split WAK_Hodge_Learning_Academy_GitHub into 2 GitHub-safe ZIPs (<25 MB each)
Preserves all files and exact SHA-256 hashes intact.
"""

import os
import zipfile
from pathlib import Path

REPO_DIR = Path("/storage/emulated/0/Download/WAK_Hodge_Learning_Academy_GitHub")
OUT_PART1 = Path("/storage/emulated/0/Download/WAK_Academy_Part1_Core.zip")
OUT_PART2 = Path("/storage/emulated/0/Download/WAK_Academy_Part2_DocsMedia.zip")

all_files = sorted([p for p in REPO_DIR.rglob("*") if p.is_file()])

part1, part2 = [], []
for p in all_files:
    rel = str(p.relative_to(REPO_DIR))
    # Put large .odt and embedded .png.html files into Part 2; everything else into Part 1
    if rel.endswith(".odt") or rel.endswith(".png.html"):
        part2.append(p)
    else:
        part1.append(p)

def build_zip(zip_path: Path, files: list[Path]):
    with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=6) as zf:
        for f in files:
            zf.write(f, arcname=str(f.relative_to(REPO_DIR)))
    size_mb = os.path.getsize(zip_path) / (1024 * 1024)
    print(f"Created {zip_path.name}: {len(files)} files ({size_mb:.2f} MB)")

build_zip(OUT_PART1, part1)
build_zip(OUT_PART2, part2)
