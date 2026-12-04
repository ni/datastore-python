# Overview Example

`overview` contains sample Python code for writing to and reading from
the NI Measurement Data Store when the service runs in V2 mode.

Data is published with `ni.datastore.data.v2`, and metadata is created with
`ni.datastore.metadata`.

## Required Software

`overview` requires Python 3.11 or greater, and a Measurement Data
Services instance started in V2 mode.

## Usage

```python
poetry install
poetry run overview
```

By default, the clients use discovery to find the service. To connect to a
specific service instance, pass its gRPC target:

```python
poetry run overview --grpc-target "[::1]:59606"
```
