<!--
Draft GitHub release body for ni/datastore-python.
Tag: 3.0.0 (create on publish)  Target: main  Title: ni.datastore 3.0.0
Not a pre-release. Set as the latest release.
Publish only after ni.measurements.data.v2.proto 1.0.0,
ni.measurements.data.v2.client 1.0.0, ni.measurements.metadata.v1.proto 1.1.0,
ni.measurements.metadata.v1.client 1.1.0, and ni.protobuf.types 1.4.0 are on
PyPI, and after the dependency PR is merged.

Before saving the draft:
- E2 (AB#4188790): keep ONE of the two "Module name" bullets below and delete
  the other. Then search this file for "ni.datastore.data.v2" and update it.
- Replace 9.23.N with the released service version.
- Confirm AB#4216317 (V2 pagination) status in the 9.23 build; drop the known
  issue if it's fixed.
- Optional: append the "Full Changelog" line from "Generate release notes".
Reviewer: Priya. Remove this comment before saving the draft.
-->

# ni.datastore 3.0.0

`ni.datastore` 3.0.0 targets the Data Store V2 API in Measurement Data Services
(MDS) 9.23 and later. It replaces the V1 data API with a V2 data API and keeps
the metadata API.

## Breaking changes

- MDS 9.23 or later is required (#196, #220). MDS 9.23 runs in V2 mode by
  default (`"ApiMode": "v2"`), and `ni.datastore` 3.0.0 uses only the V2 data
  API. `ni.datastore` 2.x uses the V1 API and works only with MDS 9.22 or
  earlier; to keep using MDS 9.22 or earlier, pin `ni.datastore<3`.
- The V1 data client was removed (#220). `PublishedMeasurement`,
  `PublishedCondition`, and the V1 `DataStoreClient` methods aren't available.
  Code written for 2.x must be ported to the V2 API.
- <!-- E2 option A: keep the v2 module --> The data API moved from
  `ni.datastore.data` to `ni.datastore.data.v2` (#196). Update imports to
  `from ni.datastore.data.v2 import DataStoreClient, ...`.
- <!-- E2 option B: rename; replace #NNN with the rename PR --> The data API
  stays at `ni.datastore.data`, but `ni.datastore.data.DataStoreClient` and the
  types exported from `ni.datastore.data` are now the V2 API (#NNN). Existing
  2.x imports still resolve but fail or behave differently at runtime, so
  review every call site.
- Data published through the V1 API isn't migrated to the V2 data store and
  isn't visible through 3.0.0 (#220).
- Python 3.10 is no longer supported (#201).

## What's new

- A Python-native client for the Data Store V2 API (#196). It uses typed
  objects (`TestResult`, `Step`, `Measurement`, `Condition`), `hightime`
  timestamps and durations, and dictionaries for extensions. The client
  constructs the gRPC request messages for you.
- Create, get, query, update, and delete for test results, steps, and
  measurements, and reading measurement values (#196). Queries accept an OData
  filter and optional `read_fields`.
- Update methods build the protobuf update mask from keyword fields, an update
  builder (`StepUpdateBuilder` and others), or a whole object (#196).
- Optional `Measurement.keywords` and the output-only `Step.has_children`
  field (#204).
- Query pagination with `page_size`, `page_token`, and `next_page_token`
  (#204). `QueryResults.next_link` remains as an alias.
- Single and batch delete methods for Metadata V1 entities, with optional
  `force` handling (#204).
- Timestamps in non-UTC time zones are accepted when publishing (#218).
- Python 3.15 support (#201).
- Examples and notebooks use the V2 data API (#215, #231).

## Known issues

- Some MDS builds ignore `page_size` and don't return a `next_page_token`
  (AB#4216317). Don't rely on pagination until the service supports it.

## Compatibility

- Requires MDS 9.23.N or later.
- Supports CPython 3.11 through 3.15 on Windows and Linux.
- Depends on `ni.measurements.data.v2.client>=1.0.0`,
  `ni.measurements.data.v2.proto>=1.0.0`,
  `ni.measurements.metadata.v1.client>=1.1.0`, and
  `ni.protobuf.types>=1.4.0`.

## Upgrading from 2.x

1. Install MDS 9.23 or later.
1. Upgrade with `pip install --upgrade "ni.datastore>=3"`.
1. Replace V1 calls with the V2 `DataStoreClient` and types. See
   [NI Data Store V2 Python API](https://datastorepython.readthedocs.io/en/stable/reference/ni-data-store-v2.html)
   and the [examples](https://github.com/ni/datastore-python/tree/main/examples).

## Documentation

- [ni.datastore documentation](https://datastorepython.readthedocs.io/en/stable/)
