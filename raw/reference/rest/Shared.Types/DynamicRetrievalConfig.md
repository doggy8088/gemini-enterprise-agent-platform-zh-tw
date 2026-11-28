# DynamicRetrievalConfig

Describes the options to customize dynamic retrieval.
Fields `mode` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/Mode`)`` The mode of the predictor to be used in dynamic retrieval.
`dynamicThreshold` `number` Optional. The threshold to be used in dynamic retrieval. If not set, a system default value is used.

| JSON representation |
|---|
| ``` { "mode": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/Mode`), "dynamicThreshold": number } ``` |