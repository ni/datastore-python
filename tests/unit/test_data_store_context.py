"""Tests for configuring an isolated V2 service."""

import os
from pathlib import Path

from pytest import MonkeyPatch
from utilities import DataStoreContext


def test_context_configures_v2_and_restores_environment(
    tmp_path: Path, monkeypatch: MonkeyPatch
) -> None:
    monkeypatch.setenv("NIDATASTORE_APIMODE", "previous")
    monkeypatch.delenv("NIDATASTORE_V2DATASTORESETTINGS__SQLITEDATABASEPATH", raising=False)

    with DataStoreContext(tmp_path):
        assert os.environ["NIDATASTORE_APIMODE"] == "v2"
        assert os.environ["NIDATASTORE_V2DATASTORESETTINGS__SQLITEDATABASEPATH"] == str(
            tmp_path / "MetadataStore.db"
        )
        assert os.environ["NIDATASTORE_DATASTORESETTINGS__SQLITEDATABASEPATH"] == "legacy-db"

    assert os.environ["NIDATASTORE_APIMODE"] == "previous"
    assert "NIDATASTORE_V2DATASTORESETTINGS__SQLITEDATABASEPATH" not in os.environ
