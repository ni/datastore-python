"""Tests for configuring an isolated V2 service."""

import os
from pathlib import Path

from pytest import MonkeyPatch
from utilities import DataStoreContext


def test___default_context___configures_v2_and_restores_environment(
    tmp_path: Path, monkeypatch: MonkeyPatch
) -> None:
    monkeypatch.setenv("NIDATASTORE_APIMODE", "previous")
    monkeypatch.delenv("NIDATASTORE_V2DATASTORESETTINGS__SQLITEDATABASEPATH", raising=False)

    with DataStoreContext(tmp_path):
        assert os.environ["NIDATASTORE_APIMODE"] == "v2"
        assert os.environ["NIDATASTORE_V2DATASTORESETTINGS__SQLITEDATABASEPATH"] == str(
            tmp_path / "DataStore.db"
        )

    assert os.environ["NIDATASTORE_APIMODE"] == "previous"
    assert "NIDATASTORE_V2DATASTORESETTINGS__SQLITEDATABASEPATH" not in os.environ


def test___default_context___configures_all_v2_paths(
    tmp_path: Path, monkeypatch: MonkeyPatch
) -> None:
    for environment_variable in (
        "NIDATASTORE_APIMODE",
        "NIDATASTORE_V2DATASTORESETTINGS__SQLITEDATABASEPATH",
        "NIDATASTORE_V2DATASTORESETTINGS__DATAFILESDIRECTORY",
        "NIDATASTORE_V2DATASTORESETTINGS__INGESTDIRECTORY",
        "NIDATASTORE_V2DATASTORESETTINGS__FAILEDINGESTDIRECTORY",
    ):
        monkeypatch.delenv(environment_variable, raising=False)

    with DataStoreContext(tmp_path):
        assert os.environ["NIDATASTORE_APIMODE"] == "v2"
        assert os.environ["NIDATASTORE_V2DATASTORESETTINGS__SQLITEDATABASEPATH"] == str(
            tmp_path / "DataStore.db"
        )
        assert os.environ["NIDATASTORE_V2DATASTORESETTINGS__DATAFILESDIRECTORY"] == str(
            tmp_path / "DataFiles"
        )
        assert os.environ["NIDATASTORE_V2DATASTORESETTINGS__INGESTDIRECTORY"] == str(
            tmp_path / "Ingest"
        )
        assert os.environ["NIDATASTORE_V2DATASTORESETTINGS__FAILEDINGESTDIRECTORY"] == str(
            tmp_path / "FailedIngest"
        )


def test___explicit_cluster___preserves_cluster_id(
    tmp_path: Path, monkeypatch: MonkeyPatch
) -> None:
    monkeypatch.setenv("NIDISCOVERY_CLUSTERID", "datastore-python-v2-test")

    with DataStoreContext(tmp_path):
        assert os.environ["NIDISCOVERY_CLUSTERID"] == "datastore-python-v2-test"

    assert os.environ["NIDISCOVERY_CLUSTERID"] == "datastore-python-v2-test"


def test___no_explicit_cluster___isolates_by_directory(
    tmp_path: Path, monkeypatch: MonkeyPatch
) -> None:
    monkeypatch.delenv("NIDISCOVERY_CLUSTERID", raising=False)

    with DataStoreContext(tmp_path / "first"):
        first_cluster = os.environ["NIDISCOVERY_CLUSTERID"]

    assert "NIDISCOVERY_CLUSTERID" not in os.environ
    with DataStoreContext(tmp_path / "second"):
        assert os.environ["NIDISCOVERY_CLUSTERID"] != first_cluster

    assert "NIDISCOVERY_CLUSTERID" not in os.environ
