# REST Resource: projects.locations.tensorboards.experiments.runs.timeSeries

## Resource: TensorboardTimeSeries

TensorboardTimeSeries maps to times series produced in training runs
Fields `name` `string` Output only. name of the TensorboardTimeSeries.
`displayName` `string` Required. user provided name of this TensorboardTimeSeries. This value should be unique among all TensorboardTimeSeries resources belonging to the same TensorboardRun resource (parent resource).
`description` `string` description of this TensorboardTimeSeries.
`valueType` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards.experiments.runs.timeSeries#ValueType`)`` Required. Immutable. type of TensorboardTimeSeries value.
`createTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` Output only. timestamp when this TensorboardTimeSeries was created.

Uses RFC 3339, where generated output will always be Z-normalized and use 0, 3, 6 or 9 fractional digits. Offsets other than "Z" are also accepted. Examples: `"2014-10-02T15:01:23Z"`, `"2014-10-02T15:01:23.045123456Z"` or `"2014-10-02T15:01:23+05:30"`.
`updateTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` Output only. timestamp when this TensorboardTimeSeries was last updated.

Uses RFC 3339, where generated output will always be Z-normalized and use 0, 3, 6 or 9 fractional digits. Offsets other than "Z" are also accepted. Examples: `"2014-10-02T15:01:23Z"`, `"2014-10-02T15:01:23.045123456Z"` or `"2014-10-02T15:01:23+05:30"`.
`etag` `string` Used to perform a consistent read-modify-write updates. If not set, a blind "overwrite" update happens.
`pluginName` `string` Immutable. name of the plugin this time series pertain to. Such as Scalar, Tensor, blob
`pluginData` `string (https://developers.google.com/discovery/v1/type-format format)` data of the current plugin, with the size limited to 65KB.

A base64-encoded string.
`metadata` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards.experiments.runs.timeSeries#Metadata`)`` Output only. Scalar, Tensor, or blob metadata for this TensorboardTimeSeries.

| JSON representation |
|---|
| ``` { "name": string, "displayName": string, "description": string, "valueType": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards.experiments.runs.timeSeries#ValueType`), "createTime": string, "updateTime": string, "etag": string, "pluginName": string, "pluginData": string, "metadata": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards.experiments.runs.timeSeries#Metadata`) } } ``` |

## ValueType

An enum representing the value type of a TensorboardTimeSeries.

| Enums ||
|---|---|
| `VALUE_TYPE_UNSPECIFIED` | The value type is unspecified. |
| `SCALAR` | Used for TensorboardTimeSeries that is a list of scalars. E.g. accuracy of a model over epochs/time. |
| `TENSOR` | Used for TensorboardTimeSeries that is a list of tensors. E.g. histograms of weights of layer in a model over epoch/time. |
| `BLOB_SEQUENCE` | Used for TensorboardTimeSeries that is a list of blob sequences. E.g. set of sample images with labels over epochs/time. |

## Metadata

Describes metadata for a TensorboardTimeSeries.
Fields `maxStep` `string (https://developers.google.com/discovery/v1/type-format format)` Output only. Max step index of all data points within a TensorboardTimeSeries.
`maxWallTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` Output only. Max wall clock timestamp of all data points within a TensorboardTimeSeries.

Uses RFC 3339, where generated output will always be Z-normalized and use 0, 3, 6 or 9 fractional digits. Offsets other than "Z" are also accepted. Examples: `"2014-10-02T15:01:23Z"`, `"2014-10-02T15:01:23.045123456Z"` or `"2014-10-02T15:01:23+05:30"`.
`maxBlobSequenceLength` `string (https://developers.google.com/discovery/v1/type-format format)` Output only. The largest blob sequence length (number of blobs) of all data points in this time series, if its ValueType is BLOB_SEQUENCE.

| JSON representation |
|---|
| ``` { "maxStep": string, "maxWallTime": string, "maxBlobSequenceLength": string } ``` |

| ## Methods ||
|---|---|
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards.experiments.runs.timeSeries/create` | Creates a TensorboardTimeSeries. |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards.experiments.runs.timeSeries/delete` | Deletes a TensorboardTimeSeries. |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards.experiments.runs.timeSeries/exportTensorboardTimeSeries` | Exports a TensorboardTimeSeries' data. |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards.experiments.runs.timeSeries/get` | Gets a TensorboardTimeSeries. |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards.experiments.runs.timeSeries/list` | Lists TensorboardTimeSeries in a Location. |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards.experiments.runs.timeSeries/patch` | Updates a TensorboardTimeSeries. |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards.experiments.runs.timeSeries/read` | Reads a TensorboardTimeSeries' data. |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards.experiments.runs.timeSeries/readBlobData` | Gets bytes of TensorboardBlobs. |