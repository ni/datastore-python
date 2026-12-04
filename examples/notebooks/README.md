# Example Notebooks

These notebooks demonstrate the V2 Measurement Data Store Python API
(`ni.datastore.data.v2`) and the metadata API (`ni.datastore.metadata`).
They require Python 3.11.5 or greater and Measurement Data Services running in
V2 mode. The examples create data and metadata in the selected service; use a
test service rather than a production data store.

To create the notebook environment from the repository root:

```powershell
cd examples\notebooks
poetry install
```

Select the environment Poetry creates as the notebook kernel. By default, the
clients use discovery. To connect to a specific service, set the
`MDS_V2_GRPC_TARGET` environment variable, for example to `[::1]:59606`, before
starting Jupyter.

## Notebooks

- `overview/publish_measurement.ipynb`: Create, query, and read a waveform.
- `query/publish_sample_data.ipynb`: Create data for the query examples; run it first.
- `query/query_data.ipynb`: Query test results, steps, measurements, and conditions.
- `query/query_metadata.ipynb`: Query metadata using OData.
- `batch-create/batch_create.ipynb`: Create resources in atomic batches.
- `measurement-values/measurement_values.ipynb`: Work with values, limits, and JSON conditions.
- `update-delete/update_delete.ipynb`: Update and delete resources and links.
- `structured-extensions/structured_extensions.ipynb`: Store structured extensions.
- `alias/alias.ipynb`: Create and use metadata aliases.
- `extension-attributes/extension_attributes.ipynb`: Register schemas and use extensions.
- `voltage-regulator/publish_waveforms.ipynb`: Publish and read simulated waveforms.