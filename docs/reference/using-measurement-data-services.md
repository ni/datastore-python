# Using Measurement Data Services

The Data Store links measurements and test execution results to metadata
describing the people, equipment, software, and units under test. Use the V2
data client with the shared metadata client.

## Set up metadata and publish data

The following example connects both clients to the same V2 service, registers
reusable metadata, creates a test result and step, and publishes a measurement.
Replace the target with the service's gRPC address.

```python
import grpc

from ni.datastore.data.v2 import DataStoreClient, Outcome, Status, StepField, TestResult
from ni.datastore.metadata import (
    HardwareItem,
    MetadataStoreClient,
    Operator,
    SoftwareItem,
    Test,
    TestDescription,
    TestStation,
    Uut,
    UutInstance,
)

with grpc.insecure_channel("[::1]:59606") as channel:
    with MetadataStoreClient(grpc_channel=channel) as metadata, DataStoreClient(
        grpc_channel=channel
    ) as data:
        operator = Operator(name="Example Operator", role="Test Engineer")
        operator_id = metadata.create_operator(operator)
        station_id = metadata.create_test_station(TestStation(name="Station A"))
        hardware_id = metadata.create_hardware_item(
            HardwareItem(manufacturer="NI", model="DMM", serial_number="DMM-001")
        )
        software_id = metadata.create_software_item(SoftwareItem(product="Test suite", version="1"))
        uut_id = metadata.create_uut(Uut(model_name="Power supply", family="Power"))
        instance_id = metadata.create_uut_instance(
            UutInstance(uut_id=uut_id, serial_number="PS-001")
        )
        description_id = metadata.create_test_description(
            TestDescription(uut_id=uut_id, name="Power supply validation")
        )
        test_id = metadata.create_test(Test(name="Voltage check"))

        result = data.create_test_result(
            TestResult(
                name="Power supply validation",
                uut_instance_id=instance_id,
                operator_id=operator_id,
                test_station_id=station_id,
                test_description_id=description_id,
                hardware_item_ids=[hardware_id],
                software_item_ids=[software_id],
                status=Status.RUNNING,
            )
        )
        step = data.create_step("Voltage check", test_result_id=result.id, test_id=test_id)
        data.add_condition(step.id, "Ambient temperature", 23.0, units="degC")
        measurement = data.create_measurement(
            "Output voltage", 5.02, step.id, units="V", hardware_item_ids=[hardware_id]
        )
        data.update_test_result(result.id, status=Status.DONE, outcome=Outcome.PASSED)

        matches = data.query_measurements(f"$filter=Id eq {measurement.id}")
        for item in matches:
            print(item.name, data.read_measurement_value(item))
        conditions = data.get_step(step.id, read_fields=[StepField.CONDITIONS]).conditions
        print(conditions)
```

Metadata can also be supplied inline on a test result or step, allowing the
service to find or create it. Register metadata once and reuse its ID when
possible. Associate hardware and software with the test result before
referencing them on a measurement.

## Schemas and aliases

Register a TOML or JSON extension schema with
`metadata.register_schema_from_file("schema.toml")`, then use its returned ID
and an extension dictionary when creating metadata. See the
[metadata reference](ni-metadata-store.md) for entity fields and schema examples.
After creating a metadata object, register a reusable name with
`metadata.create_alias("lead-operator", operator)`; the name can then be used
in supported metadata ID fields. Register aliases and schemas against the same
service as the data.

## Query and analyze

Use `query_test_results`, `query_steps`, and `query_measurements` with OData
filters to narrow results; use `get_step` with `StepField.CONDITIONS` to read
conditions. The client exposes pagination tokens, but some service versions
do not yet honor them. See the
[data reference](ni-data-store-v2.md) for the current limitation and API details.

For repeated measurements, use `batch_create_measurements` with `Measurement`
objects. Group related measurements in steps, record relevant conditions and
equipment, and use consistent names and outcomes to make queries useful.
Close clients and any externally supplied gRPC channel when finished.
