"""Carga los módulos de estudio cuyos nombres contienen guiones."""

import runpy
from functools import lru_cache
from pathlib import Path

import pytest


ROOT = Path(__file__).resolve().parents[1] / "python"


@pytest.fixture(scope="session")
def load_module():
    """Carga cada archivo una sola vez sin ejecutar su bloque __main__."""
    @lru_cache(maxsize=None)
    def load(topic: str, filename: str | None = None):
        path = ROOT / topic / (filename or f"{topic}.py")
        return runpy.run_path(str(path))

    return load
