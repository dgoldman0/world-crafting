"""The folders outside Git that the lab reads: Terluna's repository and research drive, whose records the
comparison tests read and the `terluna:` and `terluna-drive:` pins name; the lab's own store; the lab's
Python environment, which holds ExoPlaSim and netCDF4 (lab/requirements.txt); and the library AMD's Fortran compiler
links for the graphics processor, where the installed one lacks it (array_flights.py).

Each root comes from its environment variable, or from lab/local.toml ([roots], kept out of Git; see
lab/local.example.toml), a relative path there taken from lab/. A root counts as a folder that holds
something, so that an unmounted drive's empty mount point reads as absent; a writer that fills a root, as a
fetch fills the store, may accept an existing empty folder. A test that needs a root it lacks reports itself
skipped.
"""
from __future__ import annotations

import os
import tomllib
import warnings
from pathlib import Path

from .spec import LAB

VARIABLES = {'terluna': 'TERLUNA_REPO', 'terluna-drive': 'TERLUNA_DRIVE', 'store': 'WORLDLAB_STORE', 'env': 'WORLDLAB_ENV',
             'gpu-library': 'WORLDLAB_GPU_LIBRARY'}


def root(name: str, lab: Path = LAB, *, allow_empty: bool = False) -> Path | None:
    """The root's folder, or None where neither its variable nor lab/local.toml names one that holds anything.
    With `allow_empty`, an existing empty folder counts too, as the store does before its first write."""
    value = os.environ.get(VARIABLES[name]) or _local(lab).get(name)
    if not value:
        return None
    path = Path(value) if Path(value).is_absolute() else lab / value
    if not path.is_dir():
        return None
    return path if allow_empty or any(path.iterdir()) else None


def _local(lab: Path) -> dict:
    local = lab / 'local.toml'
    if not local.exists():
        return {}
    try:
        return tomllib.loads(local.read_text()).get('roots', {})
    except tomllib.TOMLDecodeError as error:
        warnings.warn(f'{local}: {error}; its roots are ignored')
        return {}
