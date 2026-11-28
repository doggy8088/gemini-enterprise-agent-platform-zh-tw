# ExportDataResponse

Response message for `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.datasets/export#google.cloud.aiplatform.v1beta1.DatasetService.ExportData`.
Fields `exportedFiles[]` `string` All of the files that are exported in this export operation. For custom code training export, only three (training, validation and test) Cloud Storage paths in wildcard format are populated (for example, gs://.../training-\*).

| JSON representation |
|---|
| ``` { "exportedFiles": [ string ] } ``` |