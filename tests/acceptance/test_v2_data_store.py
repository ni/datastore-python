"""V2 data store round-trip against an isolated service."""

from nitypes.scalar import Scalar
from utilities import DataStoreContext

from ni.datastore.data.v2 import DataStoreClient


def test_measurement_round_trip(acceptance_test_context: DataStoreContext) -> None:
    with DataStoreClient() as client:
        result = client.create_test_result("Python acceptance test")
        try:
            step = client.create_step("Voltage", test_result_id=result.id)
            measurement = client.create_measurement("Voltage", 5.0, step.id)
            print(measurement.value)

            assert client.get_test_result(result.id).name == "Python acceptance test"
            assert client.read_measurement_value(measurement) == Scalar(5.0)
        finally:
            client.delete_test_result(result.id, force=True)
