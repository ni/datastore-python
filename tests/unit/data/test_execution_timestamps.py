"""Tests for timezone handling of data store timestamps."""

from __future__ import annotations

import datetime as std_datetime
from typing import Literal

import pytest
from hightime import datetime
from ni.protobuf.types.precision_timestamp_conversion import hightime_datetime_to_protobuf

from ni.datastore.data import PublishedMeasurement, Step, TestResult
from ni.datastore.data.v2 import Measurement
from ni.datastore.data.v2 import Step as V2Step
from ni.datastore.data.v2 import TestResult as V2TestResult


@pytest.mark.parametrize(
    "model_type",
    [Step, TestResult, PublishedMeasurement, V2Step, V2TestResult, Measurement],
    ids=[
        "step",
        "test_result",
        "published_measurement",
        "v2_step",
        "v2_test_result",
        "measurement",
    ],
)
@pytest.mark.parametrize("field", ["start_date_time", "end_date_time"])
@pytest.mark.parametrize(
    "offset",
    [
        std_datetime.timedelta(),
        std_datetime.timedelta(hours=5, minutes=30),
        std_datetime.timedelta(hours=-7),
    ],
    ids=["utc", "positive_offset", "negative_offset"],
)
def test___aware_execution_datetime___to_protobuf___converts_to_utc(
    model_type: type[
        Step | TestResult | PublishedMeasurement | V2Step | V2TestResult | Measurement
    ],
    field: Literal["start_date_time", "end_date_time"],
    offset: std_datetime.timedelta,
) -> None:
    expected_utc = datetime(2026, 1, 2, 0, 15, 30, 123456, tzinfo=std_datetime.timezone.utc)
    local_datetime = expected_utc.astimezone(std_datetime.timezone(offset))
    item = model_type(
        name="execution",
        start_date_time=local_datetime if field == "start_date_time" else None,
        end_date_time=local_datetime if field == "end_date_time" else None,
    )

    proto = item.to_protobuf()

    assert proto.HasField(field)
    assert getattr(proto, field) == hightime_datetime_to_protobuf(expected_utc)
    unset_field: Literal["start_date_time", "end_date_time"] = (
        "end_date_time" if field == "start_date_time" else "start_date_time"
    )
    assert not proto.HasField(unset_field)
    assert getattr(item, field) is local_datetime


@pytest.mark.parametrize(
    "model_type",
    [Step, TestResult, PublishedMeasurement, V2Step, V2TestResult, Measurement],
    ids=[
        "step",
        "test_result",
        "published_measurement",
        "v2_step",
        "v2_test_result",
        "measurement",
    ],
)
@pytest.mark.parametrize("field", ["start_date_time", "end_date_time"])
def test___naive_execution_datetime___to_protobuf___raises_value_error(
    model_type: type[
        Step | TestResult | PublishedMeasurement | V2Step | V2TestResult | Measurement
    ],
    field: Literal["start_date_time", "end_date_time"],
) -> None:
    naive_datetime = datetime(2026, 1, 2, 0, 15, 30, 123456)
    item = model_type(
        name="execution",
        start_date_time=naive_datetime if field == "start_date_time" else None,
        end_date_time=naive_datetime if field == "end_date_time" else None,
    )

    with pytest.raises(ValueError, match="must be timezone-aware"):
        item.to_protobuf()
