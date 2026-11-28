# SamplingStrategy

Sampling Strategy for logging, can be for both training and prediction dataset.
Fields `randomSampleConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/SamplingStrategy#RandomSampleConfig`)`` Random sample config. Will support more sampling strategies later.

| JSON representation |
|---|
| ``` { "randomSampleConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/SamplingStrategy#RandomSampleConfig`) } } ``` |

## RandomSampleConfig

Requests are randomly selected.
Fields `sampleRate` `number` Sample rate (0, 1\]

| JSON representation |
|---|
| ``` { "sampleRate": number } ``` |