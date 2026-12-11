# Overview Example

`overview` contains sample Python code for writing to and reading from
the NI Measurement Data Store.

Data is published with `ni.datastore.data.v2`, and metadata is created with
`ni.datastore.metadata`.

## Required Software

`overview` requires Python 3.11 or greater, and NI Measurement Data
Services 2027 Q1 or newer.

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
