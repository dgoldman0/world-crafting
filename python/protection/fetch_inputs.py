#!/usr/bin/env python3
"""Restore the shield tools' outside inputs into protection/sources by size and SHA-256.

    python -m protection.fetch_inputs                      # report each file's state
    python -m protection.fetch_inputs --source DIR         # copy matching files from a folder
    python -m protection.fetch_inputs --download           # fetch the missing files from their URLs

inputs.json lists the seven files with their sources, terms, credits and hashes: the CXRO scattering factors, the
TSIS-1 spectrum and the DE440s kernel stay outside Git, and the two refractiveindex.info files, under CC0, are
committed. A copied or downloaded file of another size or hash stops the restore before that file is written.
This file is the lab's, in place of Terluna's restorer from its archive (Terluna protection/fetch_inputs.py).
"""
from __future__ import annotations
from pathlib import Path
import sys

from shared.external_inputs import Inputs

INPUTS = Inputs(Path(__file__).resolve().parent / 'inputs.json')
manifest, input_dir, path, restore = INPUTS.manifest, INPUTS.input_dir, INPUTS.path, INPUTS.restore

if __name__ == '__main__':
    sys.exit(INPUTS.main(description=__doc__.splitlines()[0]))
