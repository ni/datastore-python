"""Tests for importing the V2 data API."""

import subprocess
import sys


def test___v2_import___does_not_require_v1_data_client() -> None:
    script = """
import importlib.abc
import sys

class BlockV1Data(importlib.abc.MetaPathFinder):
    def find_spec(self, fullname, path=None, target=None):
        if fullname == "ni.measurements.data.v1" or fullname.startswith("ni.measurements.data.v1."):
            raise ModuleNotFoundError("V1 data client is unavailable")
        return None

sys.meta_path.insert(0, BlockV1Data())
from ni.datastore.data.v2 import DataStoreClient, TestResult
from ni.datastore.metadata import Operator

assert DataStoreClient
assert TestResult("test", operator=Operator(name="operator"))
"""
    result = subprocess.run(
        [sys.executable, "-c", script], capture_output=True, text=True, check=False, timeout=60
    )
    assert result.returncode == 0, result.stderr
