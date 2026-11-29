---
title: "資源：Model"
original_title: "Resource: Model"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models"
lastmod: "2026-09-01T18:06:28+00:00"
---

## 資源：Model

已訓練的機器學習 Model。
欄位 `name` `string` 識別碼。Model 的資源名稱。
`versionId` `string` 僅供輸出。不可變更。模型的版本 ID。當新的模型版本在現有模型 ID 下上傳或訓練時，就會提交新版本。此為以字串表示的自動遞增十進位數字。
`versionAliases[]` `string` 使用者提供的版本別名，讓模型版本可透過別名參照（例如 `projects/{project}/locations/{location}/models/{modelId}@{version_alias}`，而非自動產生的版本 ID（例如 `projects/{project}/locations/{location}/models/{modelId}@{versionId})`）。格式為 \[a-z\]\[a-zA-Z0-9-\]{0,126}\[a-z0-9\]，以區別於 versionId。系統會為模型的第一個版本建立預設版本別名，且一個模型必須恰好有一個預設版本別名。
`versionCreateTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此版本建立的時間戳記。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的位移也接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`versionUpdateTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此版本最近一次更新的時間戳記。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的位移也接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`displayName` `string` 必填。Model 的顯示名稱。名稱最長可為 128 個字元，可由任何 UTF-8 字元組成。
`description` `string` Model 的說明。
`versionDescription` `string` 此版本的說明。
`defaultCheckpointId` `string` 模型版本的預設檢查點 ID。
`predictSchemata` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/PredictSchemata`)`` 描述 Model 預測與解釋格式的結構描述，如透過 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints/predict#google.cloud.aiplatform.v1.PredictionService.Predict` 與 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints/explain#google.cloud.aiplatform.v1.PredictionService.Explain` 提供與傳回者。
`metadataSchemaUri` `string` 不可變更。指向儲存在 Google Cloud Storage 上的 YAML 檔案，說明關於 Model 的其他資訊，且為該 Model 所特有。若 Model 沒有任何其他資訊，則不設定此欄位。結構描述定義為 OpenAPI 3.0.2 [Schema Object](https://github.com/OAI/OpenAPI-Specification/blob/main/versions/3.0.2.md#schemaObject)。AutoML Model 一律會由 Agent Platform 填入此欄位；若不需要其他中繼資料，則此欄位會設為空字串。注意：輸出時提供的 URI 將不可變更，且可能與輸入時提供的 URI 不同，包括 URI 配置；輸出 URI 將指向使用者僅具讀取權限的位置。
`metadata` ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` 不可變更。關於 Model 的其他資訊；中繼資料的結構描述可見於 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models#Model.FIELDS.metadata_schema_uri`。若 Model 沒有任何其他資訊，則不設定此欄位。
`supportedExportFormats[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models#Model.ExportFormat`)`` 僅供輸出。可匯出此 Model 的格式。若為空值，此 Model 不可匯出。
`trainingPipeline` `string` 僅供輸出。上傳此 Model 的 TrainingPipeline 的資源名稱（若有的話）。
`pipelineJob` `string` 選填。若模型由管線工作產生，則會填入此欄位。
`containerSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/ModelContainerSpec`)`` 部署此 Model 時所使用容器的規格。規格會在 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models/upload#google.cloud.aiplatform.v1.ModelService.UploadModel` 時擷取，且其包含的所有二進位檔都會由 Agent Platform 在內部複製並儲存。AutoML Model 不需要此欄位。
`artifactUri` `string` 不可變更。包含 Model 成果物及其任何支援檔案的目錄路徑。AutoML Model 不需要此欄位。
`supportedDeploymentResourcesTypes[]` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models#Model.DeploymentResourcesType`)`` 僅供輸出。部署此 Model 時，其預測資源由 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints#Endpoint.FIELDS.deployed_models` 物件的 `prediction_resources` 欄位描述。由於並非所有 Model 都支援所有資源設定類型，此 Model 支援的設定類型會列於此處。若未列出任何設定類型，則 Model 無法部署至 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints#Endpoint`，且不支援線上預測（`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints/predict#google.cloud.aiplatform.v1.PredictionService.Predict` 或 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints/explain#google.cloud.aiplatform.v1.PredictionService.Explain`）。此類 Model 可改用 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.batchPredictionJobs#BatchPredictionJob` 提供預測，前提是其在 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models#Model.FIELDS.supported_input_storage_formats` 與 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models#Model.FIELDS.supported_output_storage_formats` 中各至少有一個項目。
`supportedInputStorageFormats[]` `string` 僅供輸出。此 Model 在 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.batchPredictionJobs#BatchPredictionJob.FIELDS.input_config` 中支援的格式。若 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/PredictSchemata#FIELDS.instance_schema_uri` 存在，應依該結構描述提供執行個體。

可能的格式如下：

- `jsonl` JSON Lines 格式，其中每個執行個體為單一行。使用 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.batchPredictionJobs#InputConfig.FIELDS.gcs_source`。

- `csv` CSV 格式，其中每個執行個體為單一逗號分隔行。檔案的第一行為標頭，包含逗號分隔的欄位名稱。使用 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.batchPredictionJobs#InputConfig.FIELDS.gcs_source`。

- `tf-record` TFRecord 格式，其中每個執行個體為 tfrecord 語法中的單一記錄。使用 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.batchPredictionJobs#InputConfig.FIELDS.gcs_source`。

- `tf-record-gzip` 與 `tf-record` 類似，但檔案經過 gzip 壓縮。使用 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.batchPredictionJobs#InputConfig.FIELDS.gcs_source`。

- `bigquery` 每個執行個體為 BigQuery 中的單一資料列。使用 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.batchPredictionJobs#InputConfig.FIELDS.bigquery_source`。

- `file-list` 檔案的每一行為要處理的執行個體位置，使用 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.batchPredictionJobs#InputConfig` 物件的 `gcsSource` 欄位。

若此 Model 不支援上述任何格式，表示無法搭配 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.batchPredictionJobs#BatchPredictionJob` 使用。不過，若其具備 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models#Model.FIELDS.supported_deployment_resources_types`，則可改用 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints/predict#google.cloud.aiplatform.v1.PredictionService.Predict` 或 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints/explain#google.cloud.aiplatform.v1.PredictionService.Explain` 提供線上預測。
`supportedOutputStorageFormats[]` `string` 僅供輸出。此 Model 在 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.batchPredictionJobs#BatchPredictionJob.FIELDS.output_config` 中支援的格式。若 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/PredictSchemata#FIELDS.instance_schema_uri` 與 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/PredictSchemata#FIELDS.prediction_schema_uri` 皆存在，預測會與其執行個體一併傳回。換言之，預測會先包含原始執行個體資料，其後為實際預測內容（依結構描述）。

可能的格式如下：

- `jsonl` JSON Lines 格式，其中每個預測為單一行。使用 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.batchPredictionJobs#OutputConfig.FIELDS.gcs_destination`。

- `csv` CSV 格式，其中每個預測為單一逗號分隔行。檔案的第一行為標頭，包含逗號分隔的欄位名稱。使用 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.batchPredictionJobs#OutputConfig.FIELDS.gcs_destination`。

- `bigquery` 每個預測為 BigQuery 資料表中的單一資料列，使用 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.batchPredictionJobs#OutputConfig.FIELDS.bigquery_destination` 。

若此 Model 不支援上述任何格式，表示無法搭配 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.batchPredictionJobs#BatchPredictionJob` 使用。不過，若其具備 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models#Model.FIELDS.supported_deployment_resources_types`，則可改用 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints/predict#google.cloud.aiplatform.v1.PredictionService.Predict` 或 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints/explain#google.cloud.aiplatform.v1.PredictionService.Explain` 提供線上預測。
`createTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 Model 上傳至 Agent Platform 的時間戳記。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的位移也接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`updateTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 Model 最近一次更新的時間戳記。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的位移也接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`deployedModels[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models#Model.DeployedModelRef`)`` 僅供輸出。指向由此 Model 建立的 DeployedModels 的指標。請注意，Model 可能已部署至不同 Location 的端點。
`explanationSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/ExplanationSpec`)`` 此 Model 的預設解釋規格。

若已填入此欄位，Model 在經由 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints/deployModel#google.cloud.aiplatform.v1.EndpointService.DeployModel` 部署後，可用於 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints/explain#google.cloud.aiplatform.v1.PredictionService.Explain`；若已填入此欄位，Model 亦可用於 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.batchPredictionJobs#BatchPredictionJob.FIELDS.generate_explanation`。

explanationSpec 的所有欄位皆可由 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints/deployModel#body.request_body.FIELDS.deployed_model` 的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints#DeployedModel.FIELDS.explanation_spec`，或 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.batchPredictionJobs#BatchPredictionJob` 的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.batchPredictionJobs#BatchPredictionJob.FIELDS.explanation_spec` 覆寫。

若未為此 Model 設定預設解釋規格，仍可透過設定 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints/deployModel#body.request_body.FIELDS.deployed_model` 的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints#DeployedModel.FIELDS.explanation_spec`，將此 Model 用於 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints/explain#google.cloud.aiplatform.v1.PredictionService.Explain`；並可透過設定 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.batchPredictionJobs#BatchPredictionJob` 的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.batchPredictionJobs#BatchPredictionJob.FIELDS.explanation_spec`，將其用於 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.batchPredictionJobs#BatchPredictionJob.FIELDS.generate_explanation`。
`etag` `string` 用於執行一致的讀取-修改-寫入更新。若未設定，則會執行盲目「overwrite」更新。
`labels` `map (key: string, value: string)` 用於組織您的 Model 的使用者定義中繼資料標籤。

標籤鍵與值不得超過 64 個字元（Unicode 碼位），只能包含小寫字母、數字字元、底線與連字號。允許國際字元。

如需更多資訊與標籤範例，請參閱 <https://goo.gl/xmQnxf>。
`dataStats` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models#Model.DataStats`)`` 用於訓練或評估 Model 的資料統計資料。

僅在 Model 由具備 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.trainingPipelines#TrainingPipeline.FIELDS.input_data_config` 的 TrainingPipeline 訓練時才會填入。
`encryptionSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/EncryptionSpec`)`` Model 的客戶自管加密金鑰規格。若已設定，此 Model 及其所有子資源皆會由此金鑰保護。
`modelSourceInfo` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models#Model.ModelSourceInfo`)`` 僅供輸出。模型的來源。可能是 AutoML 訓練管線、自訂訓練管線、BigQuery ML，或自 Genie 或 Model Garden 儲存並微調而來。
`originalModelInfo` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models#Model.OriginalModelInfo`)`` 僅供輸出。若此 Model 為另一個 Model 的複本，此欄位包含原始模型的相關資訊。
`metadataArtifact` `string` 僅供輸出。建立 Model 時在 MetadataStore 中建立的 Artifact 的資源名稱。Artifact 資源名稱的格式為 `projects/{project}/locations/{location}/metadataStores/{metadataStore}/artifacts/{artifact}`。
`baseModelSource` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models#Model.BaseModelSource`)`` 選填。使用者輸入欄位，用於指定基礎模型來源。目前僅支援指定 Model Garden 模型與 Genie 模型。
`satisfiesPzs` `boolean` 僅供輸出。保留供日後使用。
`satisfiesPzi` `boolean` 僅供輸出。保留供日後使用。
`checkpoints[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models#Model.Checkpoint`)`` 選填。僅供輸出。模型的檢查點。

| JSON 表示法 |
|---|
| ``` { "name": string, "versionId": string, "versionAliases": [ string ], "versionCreateTime": string, "versionUpdateTime": string, "displayName": string, "description": string, "versionDescription": string, "defaultCheckpointId": string, "predictSchemata": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/PredictSchemata`) }, "metadataSchemaUri": string, "metadata": value, "supportedExportFormats": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models#Model.ExportFormat`) } ], "trainingPipeline": string, "pipelineJob": string, "containerSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/ModelContainerSpec`) }, "artifactUri": string, "supportedDeploymentResourcesTypes": [ enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models#Model.DeploymentResourcesType`) ], "supportedInputStorageFormats": [ string ], "supportedOutputStorageFormats": [ string ], "createTime": string, "updateTime": string, "deployedModels": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models#Model.DeployedModelRef`) } ], "explanationSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/ExplanationSpec`) }, "etag": string, "labels": { string: string, ... }, "dataStats": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models#Model.DataStats`) }, "encryptionSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/EncryptionSpec`) }, "modelSourceInfo": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models#Model.ModelSourceInfo`) }, "originalModelInfo": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models#Model.OriginalModelInfo`) }, "metadataArtifact": string, "baseModelSource": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models#Model.BaseModelSource`) }, "satisfiesPzs": boolean, "satisfiesPzi": boolean, "checkpoints": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models#Model.Checkpoint`) } ] } ``` |

### ExportFormat

表示 Model 支援的匯出格式。所有格式皆會匯出至 Google Cloud Storage。
欄位 `id` `string` 僅供輸出。匯出格式的 ID。可能的格式 ID 如下：

- `tflite` 適用於 Android 行動裝置。

- `edgetpu-tflite` 適用於 [Edge TPU](https://cloud.google.com/edge-tpu/) 裝置。

- `tf-saved-model` SavedModel 格式的 TensorFlow 模型。

- `tf-js` 可在瀏覽器與 Node.js 中使用 JavaScript 的 [TensorFlow.js](https://www.tensorflow.org/js) 模型。

- `core-ml` 適用於 iOS 行動裝置。

- `custom-trained` 由自訂程式碼上傳或訓練的 Model。

- `genie` 經微調的 Model Garden 模型。

`exportableContents[]` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models#Model.ExportableContent`)`` 僅供輸出。此 Model 可匯出的內容。

| JSON 表示法 |
|---|
| ``` { "id": string, "exportableContents": [ enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models#Model.ExportableContent`) ] } ``` |

### ExportableContent

可匯出的 Model 內容。

| 列舉 ||
|---|---|
| `EXPORTABLE_CONTENT_UNSPECIFIED` | 不應使用。 |
| `ARTIFACT` | Model 成果物及其任何支援檔案。將匯出至 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models/export#body.request_body.FIELDS.output_config` 物件的 `artifactDestination` 欄位所指定的位置。 |
| `IMAGE` | 部署此 Model 時所使用的容器映像。將匯出至 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models/export#body.request_body.FIELDS.output_config` 物件的 `imageDestination` 欄位所指定的位置。 |

### DeploymentResourcesType

識別 Model 預測資源的類型。

| 列舉 ||
|---|---|
| `DEPLOYMENT_RESOURCES_TYPE_UNSPECIFIED` | 不應使用。 |
| `DEDICATED_RESOURCES` | 專屬於 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints#DeployedModel` 的資源，需要較高程度的手動設定。 |
| `AUTOMATIC_RESOURCES` | 在很大程度上由 Agent Platform 決定的資源，僅需少量額外設定。 |
| `SHARED_RESOURCES` | 可供多個 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints#DeployedModel` 共用的資源。需要預先設定的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.deploymentResourcePools#DeploymentResourcePool`。 |

### DeployedModelRef

指向 DeployedModel。
欄位 `endpoint` `string` 不可變更。Endpoint 的資源名稱。
`deployedModelId` `string` 不可變更。上述 Endpoint 中 DeployedModel 的 ID。
`checkpointId` `string` 不可變更。在 DeployedModel 中部署的 Checkpoint 的 ID。

| JSON 表示法 |
|---|
| ``` { "endpoint": string, "deployedModelId": string, "checkpointId": string } ``` |

### DataStats

用於訓練或評估 Model 的資料統計資料。
欄位 `trainingDataItemsCount` `string (https://developers.google.com/discovery/v1/type-format format)` 用於訓練此 Model 的 DataItems 數量。
`validationDataItemsCount` `string (https://developers.google.com/discovery/v1/type-format format)` 用於在訓練期間驗證此 Model 的 DataItems 數量。
`testDataItemsCount` `string (https://developers.google.com/discovery/v1/type-format format)` 用於評估此 Model 的 DataItems 數量。若 Model 經多次評估，此數量為第一次評估所使用的測試 DataItems 數量。若 Model 未經評估，數量為 0。
`trainingAnnotationsCount` `string (https://developers.google.com/discovery/v1/type-format format)` 用於訓練此 Model 的 Annotations 數量。
`validationAnnotationsCount` `string (https://developers.google.com/discovery/v1/type-format format)` 用於在訓練期間驗證此 Model 的 Annotations 數量。
`testAnnotationsCount` `string (https://developers.google.com/discovery/v1/type-format format)` 用於評估此 Model 的 Annotations 數量。若 Model 經多次評估，此數量為第一次評估所使用的測試 Annotations 數量。若 Model 未經評估，數量為 0。

| JSON 表示法 |
|---|
| ``` { "trainingDataItemsCount": string, "validationDataItemsCount": string, "testDataItemsCount": string, "trainingAnnotationsCount": string, "validationAnnotationsCount": string, "testAnnotationsCount": string } ``` |

### ModelSourceInfo

模型來源資訊的詳細說明。
欄位 `sourceType` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models#Model.ModelSourceType`)`` 模型來源的類型。
`copy` `boolean` 若此 Model 為另一個 Model 的複本，則為 true。若為 true，`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models#Model.ModelSourceInfo.FIELDS.source_type` 指的是原始模型。

| JSON 表示法 |
|---|
| ``` { "sourceType": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models#Model.ModelSourceType`), "copy": boolean } ``` |

### ModelSourceType

模型的來源。與 `objective` 欄位不同，此 `ModelSourceType` 列舉表示存取或取得模型的來源，而 `objective` 表示此模型的整體目標或功能。

| 列舉 ||
|---|---|
| `MODEL_SOURCE_TYPE_UNSPECIFIED` | 不應使用。 |
| `AUTOML` | Model 由 AutoML 訓練管線所上傳。 |
| `CUSTOM` | Model 由使用者或自訂訓練管線所上傳。 |
| `BQML` | Model 自 BigQuery ML 註冊並同步。 |
| `MODEL_GARDEN` | Model 自 Model Garden 儲存或微調而來。 |
| `GENIE` | Model 自 Genie 儲存或微調而來。 |
| `CUSTOM_TEXT_EMBEDDING` | Model 由文字嵌入微調管線所上傳。 |
| `MARKETPLACE` | Model 自 Marketplace 儲存或微調而來。 |

### OriginalModelInfo

若此 Model 為複本，包含原始 Model 的相關資訊。
欄位 `model` `string` 僅供輸出。此 Model 所複製的 Model 的資源名稱，包含修訂版本。格式：`projects/{project}/locations/{location}/models/{modelId}@{versionId}`

| JSON 表示法 |
|---|
| ``` { "model": string } ``` |

### BaseModelSource

用於指定基礎模型來源的使用者輸入欄位。目前僅支援指定 Model Garden 模型與 Genie 模型。
欄位 `source` `Union type` 以下為互斥欄位清單。在回應中，最多只會設定其中一個欄位：`modelGardenSource` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models#Model.ModelGardenSource`)`` Model Garden 模型的來源資訊。
`genieSource` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models#Model.GenieSource`)`` Genie 模型基礎模型的相關資訊。
互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { // source "modelGardenSource": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models#Model.ModelGardenSource`) }, "genieSource": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models#Model.GenieSource`) } // Union type } ``` |

### ModelGardenSource

包含自 Model Garden 產生的模型來源相關資訊。
欄位 `publicModelName` `string` 必填。Model Garden 來源模型的資源名稱。
`versionId` `string` 選填。Model Garden 來源模型的版本 ID。
`skipHfModelCache` `boolean` 選填。是否避免從 HF 快取提取模型。

| JSON 表示法 |
|---|
| ``` { "publicModelName": string, "versionId": string, "skipHfModelCache": boolean } ``` |

### GenieSource

包含自 Generative AI Studio 產生的模型來源相關資訊。
欄位 `baseModelUri` `string` 必填。公開基礎模型的 URI。

| JSON 表示法 |
|---|
| ``` { "baseModelUri": string } ``` |

### Checkpoint

描述機器學習模型版本的檢查點。
欄位 `checkpointId` `string` 檢查點的 ID。
`epoch` `string (https://developers.google.com/discovery/v1/type-format format)` 檢查點的 epoch。
`step` `string (https://developers.google.com/discovery/v1/type-format format)` 檢查點的 step。

| JSON 表示法 |
|---|
| ``` { "checkpointId": string, "epoch": string, "step": string } ``` |

| ## 方法 ||
|---|---|
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models/copy` | 將已存在的 Agent Platform Model 複製到指定的 Location。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models/delete` | 刪除 Model。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models/deleteVersion` | 刪除 Model 版本。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models/export` | 將已訓練、可匯出的 Model 匯出至使用者指定的位置。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models/get` | 取得 Model。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models/getIamPolicy` | 取得資源的存取控制政策。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models/list` | 列出 Location 中的 Models。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models/listCheckpoints` | 列出指定模型版本的檢查點。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models/listVersions` | 列出指定模型的版本。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models/mergeVersionAliases` | 合併 Model 版本的一組別名。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models/patch` | 更新 Model。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models/setIamPolicy` | 在指定資源上設定存取控制政策。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models/testIamPermissions` | 傳回呼叫者在指定資源上擁有的權限。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models/updateExplanationDataset` | 以增量方式更新用於範例模型的資料集。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models/upload` | 將 Model 成果物上傳至 Agent Platform。 |
