<!--
Draft GitHub release body for ni/datastore-python.
Tag: 3.0.0 (create on publish)  Target: main  Title: ni.datastore 3.0.0
Not a pre-release. Set as the latest release.
Publish only after:
- Measurement Data Services 2027 Q1 is available on NI Package Manager. To
  publish earlier, coordinate with @hunter-ni first (impact on the released
  nigel skills).
- ni.protobuf.types 1.4.0, ni.measurements.metadata.v1.proto 1.1.0,
  ni.measurements.metadata.v1.client 1.1.0, ni.measurements.data.v2.proto
  1.0.0 and ni.measurements.data.v2.client 1.0.0 are on PyPI, and the
  dependency PR is merged.

Before saving the draft:
- E2 (AB#4188790): keep ONE of the two module bullets under "Breaking
  Changes". If the module is renamed, add the rename PR.
- Replace #NNN with the dependency/version PR.
- Same format as 2.1.0: "What's Changed" with PR titles grouped by type.
- In the release form, click "Generate release notes" with previous tag
  2.1.0, keep only its "Full Changelog" line, and paste it at the end.
Reviewer: Priya. Remove this comment before saving the draft.
-->

## What's Changed
### Breaking Changes
* Requires Measurement Data Services (MDS) 2027 Q1 or later. MDS 2027 Q1 runs in V2 mode by default (`"ApiMode": "v2"`); `ni.datastore` 2.x uses the MDS V1 API and works only with MDS 2026 Q4 or earlier.
* The V1 data client was removed. Data published through the V1 API isn't accessible using `ni.datastore` 3.0.0.
* <!-- E2 option A --> The data API is now `ni.datastore.data.v2`. Update imports to `from ni.datastore.data.v2 import DataStoreClient, ...`.
* <!-- E2 option B --> `ni.datastore.data` now contains the V2 API. 2.x imports still resolve but use the V2 API, so review every call site.
* Python 3.10 is no longer supported.

### New Features
* Update Python support to drop 3.10 and add 3.15 (#201)
* Add high-level Python wrapper for the MDS V2 Data Store API (#196)
* Add Metadata V1 deletion APIs and Data V2 pagination (#204)
* Remove the V1 Data Store client (#220)

### Documentation and Examples
* Create a separate pyproject.toml for the jupyter notebooks (#191)
* Cleanup example dependencies (#192)
* Update example readmes to reflect python requirements (#208)
* Update docs and tests for allowing non-UTC timestamps (#218)
* Update examples to the V2 data API (#215)

### Bug Fixes / CVE Remediation
* Update python deps to address dependabot issues (#185)
* Address dependabot issues in example notebooks (#207)

### Release Tasks
* Update examples to use ni.datastore 3.0.0.dev4 (#231)
* Update package version and dependencies for release (#NNN)