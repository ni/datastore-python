# System Example

`system` contains sample Python code for detecting system hardware
and software resources and publishing their metadata to the
NI Measurement Data Store.

## Required Software

`system` requires Python 3.11 or greater and the
[NI System Configuration API](https://www.ni.com/en/support/downloads/drivers/download.system-configuration.html).
Alternatively, install at least one NI driver like NI-DAQmx or NI-SCOPE.
It also requires NI Measurement Data Services 2027 Q1 or newer.

## Usage

```python
poetry install
poetry run system
```

By default, the clients use discovery. To connect to a specific service instance:

```powershell
poetry run system --grpc-target "[::1]:59606"
```
