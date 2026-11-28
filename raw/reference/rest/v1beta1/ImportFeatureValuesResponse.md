# ImportFeatureValuesResponse

Response message for `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featurestores.entityTypes/importFeatureValues#google.cloud.aiplatform.v1beta1.FeaturestoreService.ImportFeatureValues`.
Fields `importedEntityCount` `string (https://developers.google.com/discovery/v1/type-format format)` Number of entities that have been imported by the operation.
`importedFeatureValueCount` `string (https://developers.google.com/discovery/v1/type-format format)` Number of feature values that have been imported by the operation.
`invalidRowCount` `string (https://developers.google.com/discovery/v1/type-format format)` The number of rows in input source that weren't imported due to either \* Not having any featureValues. \* Having a null entityId. \* Having a null timestamp. \* Not being parsable (applicable for CSV sources).
`timestampOutsideRetentionRowsCount` `string (https://developers.google.com/discovery/v1/type-format format)` The number rows that weren't ingested due to having feature timestamps outside the retention boundary.

| JSON representation |
|---|
| ``` { "importedEntityCount": string, "importedFeatureValueCount": string, "invalidRowCount": string, "timestampOutsideRetentionRowsCount": string } ``` |