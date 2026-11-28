# TimeSeriesData

All the data stored in a TensorboardTimeSeries.
Fields `tensorboardTimeSeriesId` `string` Required. The id of the TensorboardTimeSeries, which will become the final component of the TensorboardTimeSeries' resource name
`valueType` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards.experiments.runs.timeSeries#ValueType`)`` Required. Immutable. The value type of this time series. All the values in this time series data must match this value type.
`values[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/TimeSeriesDataPoint`)`` Required. data points in this time series.

| JSON representation |
|---|
| ``` { "tensorboardTimeSeriesId": string, "valueType": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards.experiments.runs.timeSeries#ValueType`), "values": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/TimeSeriesDataPoint`) } ] } ``` |