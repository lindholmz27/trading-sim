"""Shared fixtures for tradesim’s test suite."""

import shutil
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[1]


@pytest.fixture(autouse=True)
def example_repo(tmp_path):
    for relative_path in (
        "vault/Strategies/Example - MA Crossover.md",
        "vault/Strategies/Example - Buy and Hold Benchmark.md",
        "vault/Templates/Result.md",
        "vault/Home.md",
        "config/settings.yaml",
    ):
        destination = tmp_path / relative_path
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(REPO_ROOT / relative_path, destination)

    cache = tmp_path / "data" / "cache"
    cache.mkdir(parents=True)
    shutil.copy(REPO_ROOT / "tests" / "fixtures" / "SPY_1d.csv", cache)
