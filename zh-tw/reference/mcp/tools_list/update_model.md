---
title: "MCP 工具參考：aiplatform.googleapis.com"
original_title: "MCP Tools Reference: aiplatform.googleapis.com"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/update_model"
lastmod: "2026-07-30T18:17:57+00:00"
---

# MCP 工具參考：aiplatform.googleapis.com

## Tool: `update_model`

更新現有 Model 或特定版本的特定中繼資料欄位（display_name、description、labels）。格式：'projects/{project_id}/locations/{region}/models/{model_id}'。重要事項：{region} 請使用目前上下文視窗中指定的區域。如果未指定區域，請提示使用者提供一個區域。請勿使用 'global'。使用 updateMask 參數指定欄位（例如 'display_name'、'description'）。使用模型名稱中的 '@' 格式指定特定版本。

下列範例示範如何使用 `curl` 呼叫 `update_model` MCP 工具。

| Curl 請求 |
|---|
| ```bash curl --location 'https://aiplatform.googleapis.com/mcp/generate' \ --header 'content-type: application/json' \ --header 'accept: application/json, text/event-stream' \ --data '{ "method": "tools/call", "params": { "name": "update_model", "arguments": { // provide these details according to the tool's MCP specification } }, "jsonrpc": "2.0", "id": 1 }' ``` |

## 輸入結構描述

`ModelService.UpdateModel` 的請求訊息。

### UpdateModelRequest

| JSON 表示法 |
|---|
| ``` { "model": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.Model`) }, "updateMask": string } ``` |

| 欄位 ||
|---|---|
| `model` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.Model`)`` 必填。取代伺服器上資源的 Model。啟用 Model Versioning 時，會使用 model.name 判斷要更新模型或模型版本。1. model.name 帶有 @ 值，例如 models/123@1，表示針對特定版本的更新。2. model.name 未帶 @ 值，例如 models/123，表示模型更新。3. model.name 帶有 @-，例如 models/123@-，表示模型更新。4. 支援的模型欄位：display_name、description；支援的版本專屬欄位：version_description。兩種情境皆支援標籤。傳回模型時，模型標籤與版本標籤會合併。更新標籤時，若請求是針對模型專屬更新，則更新模型標籤；否則更新版本標籤。5. 模型名稱或模型版本名稱欄位更新不符時，會造成前置條件錯誤。6. 一次請求無法同時更新模型與版本欄位，必須分開更新。 |
| `updateMask` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#field-mask` format)`` 必填。更新遮罩適用於此資源。如需 `FieldMask` 的定義，請參閱 `https://protobuf.dev/reference/protobuf/google.protobuf#field-mask`。這是以逗號分隔的完整欄位名稱清單。範例：`"user.displayName,photo"`。 |

### Model

| JSON 表示法 |
|---|
| ``` { "name": string, "versionId": string, "versionAliases": [ string ], "versionCreateTime": string, "versionUpdateTime": string, "displayName": string, "description": string, "versionDescription": string, "defaultCheckpointId": string, "predictSchemata": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.PredictSchemata`) }, "metadataSchemaUri": string, "metadata": value, "supportedExportFormats": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.ExportFormat`) } ], "trainingPipeline": string, "pipelineJob": string, "containerSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.ModelContainerSpec`) }, "artifactUri": string, "supportedDeploymentResourcesTypes": [ enum (`DeploymentResourcesType`) ], "supportedInputStorageFormats": [ string ], "supportedOutputStorageFormats": [ string ], "createTime": string, "updateTime": string, "deployedModels": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.DeployedModelRef`) } ], "explanationSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.ExplanationSpec`) }, "etag": string, "labels": { string: string, ... }, "dataStats": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.DataStats`) }, "encryptionSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.EncryptionSpec`) }, "modelSourceInfo": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.ModelSourceInfo`) }, "originalModelInfo": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.OriginalModelInfo`) }, "metadataArtifact": string, "baseModelSource": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.BaseModelSource`) }, "satisfiesPzs": boolean, "satisfiesPzi": boolean, "checkpoints": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.Checkpoint`) } ] } ``` |

| 欄位 ||
|---|---|
| `name` | `string` 識別碼。Model 的資源名稱。 |
| `versionId` | `string` 僅供輸出。不可變更。模型的版本 ID。當新的模型版本在現有 model id 下上傳或訓練時，會提交新版本。它是以字串表示的自動遞增十進位數字。 |
| `versionAliases[]` | `string` 使用者提供的版本別名，以便可透過別名參照模型版本（即 `projects/{project}/locations/{location}/models/{model_id}@{version_alias}` 而非自動產生的版本 ID（亦即 `projects/{project}/locations/{location}/models/{model_id}@{version_id})`。格式為 \[a-z\]\[a-zA-Z0-9-\]{0,126}\[a-z0-9\] 用於與 version_id 區分。系統會為模型的第一個版本建立預設版本別名，而且一個模型必須恰好有一個預設版本別名。 |
| `versionCreateTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此版本的建立時間戳記。使用 RFC 3339，產生的輸出一律會正規化為 Z，並使用 0、3、6 或 9 位小數。也接受 "Z" 以外的位移。範例： `"2014-10-02T15:01:23Z"`, `"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`. |
| `versionUpdateTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此版本最近更新時的時間戳記。使用 RFC 3339，其中產生的輸出一律會進行 Z 正規化，並使用 0、3、6 或 9 位小數。也接受「Z」以外的時區位移。範例： `"2014-10-02T15:01:23Z"`, `"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`. |
| `displayName` | `string` 必填。Model 的顯示名稱。名稱長度最多可達 128 個字元，且可包含任何 UTF-8 字元。 |
| `description` | `string` 模型的說明。 |
| `versionDescription` | `string` 此版本的說明。 |
| `defaultCheckpointId` | `string` 模型版本的預設檢查點 ID。 |
| `predictSchemata` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.PredictSchemata`)`` 描述 Model 預測與說明之格式的結構定義；這些格式係提供與傳回，經由 `PredictionService.Predict` 與 `PredictionService.Explain`. |
| `metadataSchemaUri` | `string` 不可變更。指向儲存在 Google Cloud Storage 上的 YAML 檔案，該檔案描述 Model 的額外資訊，且為該 Model 專屬。若 Model 沒有任何額外資訊，則未設定。結構定義定義為 OpenAPI 3.0.2 [結構描述物件](https://github.com/OAI/OpenAPI-Specification/blob/main/versions/3.0.2.md#schemaObject)。AutoML Models 一律會由 Agent Platform 填入此欄位；如果不需要其他中繼資料，此欄位會設為空字串。注意：輸出時提供的 URI 將不可變更，且可能與輸入時提供的 URI 不同，包括 URI scheme。輸出 URI 將指向使用者僅具有讀取權限的位置。 |
| `metadata` | ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` 不可變更。Model 的額外資訊；中繼資料的結構定義可於 `metadata_schema`。若 Model 沒有任何其他資訊，則為未設定。 |
| `supportedExportFormats[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.ExportFormat`)`` 僅供輸出。此 Model 可匯出的格式。若為空，則此 Model 無法匯出。 |
| `trainingPipeline` | `string` 僅供輸出。上傳此 Model 的 TrainingPipeline 資源名稱（若有）。 |
| `pipelineJob` | `string` 選填。若模型是由 pipeline job 產生，則會填入此欄位。 |
| `containerSpec` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.ModelContainerSpec`)`` 僅供輸入。部署此 Model 時要使用的容器規格。此規格會在呼叫 `ModelService.UploadModel` 時匯入，其包含的所有二進位檔都會由 Agent Platform 複製並儲存在內部。AutoML Models 不需要此項。 |
| `artifactUri` | `string` 不可變更。內含 Model artifact 及其任何支援檔案的目錄路徑。AutoML 模型不需要。 |
| `supportedDeploymentResourcesTypes[]` | ``enum (`DeploymentResourcesType`)`` 僅供輸出。部署此 Model 時，其預測資源會由下列項目描述 `prediction_resources` 的欄位 `Endpoint.deployed_models` object。因為並非所有 Models 都支援所有資源設定類型，此 Model 支援的設定類型會列於此處。若未列出任何設定類型，則此 Model 無法部署至一個 `Endpoint` 且不支援線上預測（`PredictionService.Predict` 或 `PredictionService.Explain`）。此類 Model 可透過使用一個 `BatchPredictionJob`，若其在各項中至少各有一筆項目 `supported_input_storage_formats` 與 `supported_output_storage_formats`. |
| `supportedInputStorageFormats[]` | `string` 僅供輸出。此 Model 於其中支援的格式 `BatchPredictionJob.input_config`。如果 `PredictSchemata.instance_schema_uri` 存在時，應依該結構描述提供執行個體。可能的格式包括： - `jsonl` JSON Lines 格式，其中每個執行個體皆為單一行。使用 `GcsSource`. - `csv` CSV 格式，其中每個執行個體是單一行以逗號分隔的資料列。檔案中的第一行是標頭，包含以逗號分隔的欄位名稱。使用 `GcsSource`. - `tf-record` TFRecord 格式，其中每個執行個體都是 tfrecord 語法中的單一記錄。使用 `GcsSource`. - `tf-record-gzip` 類似於 `tf-record`，但檔案已使用 gzip 壓縮。使用 `GcsSource`. - `bigquery` 每個執行個體都是 BigQuery 中的單一資料列。使用 `BigQuerySource`. - `file-list` 檔案的每一行是要處理之執行個體的位置，使用 `gcs_source` 的欄位 `InputConfig` 物件。如果此 Model 不支援這些格式中的任何一種，表示它無法搭配 `BatchPredictionJob`。不過，如果它具有 `supported_deployment_resources_types`，它可提供線上預測，藉由使用 `PredictionService.Predict` 或 `PredictionService.Explain`. |
| `supportedOutputStorageFormats[]` | `string` 僅供輸出。此 Model 於其中支援的格式 `BatchPredictionJob.output_config`。如果兩者都 `PredictSchemata.instance_schema_uri` 與 `PredictSchemata.prediction_schema_uri` 存在，預測會連同其執行個體一併傳回。換句話說，預測會先包含原始執行個體資料，接著是實際的預測內容（依結構描述）。可能的格式如下：- `jsonl` JSON Lines 格式，其中每個預測皆為單一行。使用 `GcsDestination`. - `csv` CSV 格式，其中每個預測是單一行以逗號分隔的資料列。檔案中的第一行是標頭，包含以逗號分隔的欄位名稱。使用 `GcsDestination`. - `bigquery` 每個預測是 BigQuery 資料表中的單一資料列，會使用 `BigQueryDestination` 。如果此 Model 不支援這些格式中的任何一種，表示它無法搭配 `BatchPredictionJob`。不過，如果它具有 `supported_deployment_resources_types`，它可提供線上預測，藉由使用 `PredictionService.Predict` 或 `PredictionService.Explain`. |
| `createTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 Model 上傳至 Agent Platform 時的時間戳記。使用 RFC 3339；其中產生的輸出一律會進行 Z 正規化，並使用 0、3、6 或 9 位小數。也接受 "Z" 以外的時區位移。範例： `"2014-10-02T15:01:23Z"`, `"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`. |
| `updateTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 Model 最近更新時的時間戳記。使用 RFC 3339，其中產生的輸出一律會進行 Z 正規化，並使用 0、3、6 或 9 位小數。也接受「Z」以外的時區位移。範例： `"2014-10-02T15:01:23Z"`, `"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`. |
| `deployedModels[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.DeployedModelRef`)`` 僅供輸出。指向從此 Model 建立的 DeployedModels 的指標。請注意，Model 可能已部署到不同 Locations 中的 Endpoints。 |
| `explanationSpec` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.ExplanationSpec`)`` 此 Model 的預設說明規格。此 Model 可用於 `requesting explanation` 在被 `deployed` 若已填入。Model 可用於 `batch explanation` 若已填入。explanation_spec 的所有欄位可由 `explanation_spec` 的 `DeployModelRequest.deployed_model`，或 `explanation_spec` 的 `BatchPredictionJob`。若未為此 Model 設定預設的解釋規格，此 Model 仍可用於 `requesting explanation` 透過設定 `explanation_spec` 的 `DeployModelRequest.deployed_model` 以及用於 `batch explanation` 透過設定 `explanation_spec` 的 `BatchPredictionJob`. |
| `etag` | `string` 用於執行一致的讀取-修改-寫入更新。如果未設定，將進行盲目「覆寫」更新。 |
| `labels` | `map (key: string, value: string)` 用來整理 Model 的使用者定義中繼資料標籤。標籤鍵與值長度不得超過 64 個字元（Unicode 碼點），只能包含小寫字母、數字字元、底線和連字號。允許使用國際字元。請參閱 <https://goo.gl/xmQnxf> 如需標籤的更多資訊與範例。包含清單的物件 `"key": value` 配對。範例： `{ "name": "wrench", "mass": "1.3kg", "count": "3" }`. |
| `dataStats` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.DataStats`)`` 用於訓練或評估 Model 的資料統計資料。僅在 Model 由 TrainingPipeline 搭配 `data_input_config`. |
| `encryptionSpec` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.EncryptionSpec`)`` Model 的客戶管理加密金鑰規格。若設定，此 Model 及其所有子資源將由此外金鑰保護。 |
| `modelSourceInfo` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.ModelSourceInfo`)`` 僅供輸出。模型的來源。可以是 AutoML 訓練管道、自訂訓練管道、BigQuery ML，或是從 Genie 或 Model Garden 儲存並微調。 |
| `originalModelInfo` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.OriginalModelInfo`)`` 僅供輸出。如果此 Model 是另一個 Model 的副本，這裡包含有關原始 Model 的資訊。 |
| `metadataArtifact` | `string` 僅供輸出。建立 Model 時在 MetadataStore 中建立的 Artifact 資源名稱。Artifact 資源名稱的模式為 `projects/{project}/locations/{location}/metadataStores/{metadata_store}/artifacts/{artifact}`. |
| `baseModelSource` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.BaseModelSource`)`` 選填。用於指定基礎模型來源的使用者輸入欄位。目前僅支援指定 Model Garden 模型與 Genie 模型。 |
| `satisfiesPzs` | `boolean` 僅供輸出。保留供日後使用。 |
| `satisfiesPzi` | `boolean` 僅供輸出。保留供日後使用。 |
| `checkpoints[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.Checkpoint`)`` 選填。僅供輸出。模型的檢查點。 |

### Timestamp

| JSON 表示法 |
|---|
| ``` { "seconds": string, "nanos": integer } ``` |

| 欄位 ||
|---|---|
| `seconds` | `string (https://developers.google.com/discovery/v1/type-format format)` 代表自 Unix 紀元 1970-01-01T00:00:00Z 起算的 UTC 時間秒數。必須介於 -62135596800 與 253402300799 之間（含兩端，相當於 0001-01-01T00:00:00Z 至 9999-12-31T23:59:59Z）。 |
| `nanos` | `integer` 以奈秒解析度表示的秒數非負小數部分。此欄位是持續時間的奈秒部分，而非秒數的替代值。帶有小數的負秒數值，其 nanos 值仍須為非負數，且以時間向前的方向計數。必須介於 0 與 999,999,999 之間（含兩端）。 |

### PredictSchemata

| JSON 表示法 |
|---|
| ``` { "instanceSchemaUri": string, "parametersSchemaUri": string, "predictionSchemaUri": string } ``` |

| 欄位 ||
|---|---|
| `instanceSchemaUri` | `string` 不可變更。指向儲存在 Google Cloud Storage 上、描述單一執行個體格式的 YAML 檔案，這些執行個體用於 `PredictRequest.instances`, `ExplainRequest.instances` 與 `BatchPredictionJob.input_config`. 結構定義為 OpenAPI 3.0.2 [結構描述物件](https://github.com/OAI/OpenAPI-Specification/blob/main/versions/3.0.2.md#schemaObject)。AutoML Models 一律由 Agent Platform 填入此欄位。注意：輸出時提供的 URI 將不可變更，且可能與輸入時提供的 URI 不同，包括 URI 配置。輸出 URI 將指向使用者僅具有讀取權限的位置。 |
| `parametersSchemaUri` | `string` 不可變更。指向儲存在 Google Cloud Storage 上的 YAML 檔案，該檔案描述預測與解釋的參數，透過 `PredictRequest.parameters`, `ExplainRequest.parameters` 與 `BatchPredictionJob.model_parameters`. 結構定義為 OpenAPI 3.0.2 [結構描述物件](https://github.com/OAI/OpenAPI-Specification/blob/main/versions/3.0.2.md#schemaObject). AutoML Models 的此欄位一律由 Agent Platform 填入；若不支援任何參數，則會將其設為空字串。注意：輸出時提供的 URI 將不可變更，且可能與輸入時提供的 URI 不同（包括 URI scheme）。輸出 URI 將指向使用者僅具有讀取權限的位置。 |
| `predictionSchemaUri` | `string` 不可變更。指向儲存在 Google Cloud Storage 上的 YAML 檔案，該檔案說明此 Model 所產生之單一預測的格式，這些預測會透過 `PredictResponse.predictions`, `ExplainResponse.explanations`，和 `BatchPredictionJob.output_config`. 結構定義為 OpenAPI 3.0.2 [結構描述物件](https://github.com/OAI/OpenAPI-Specification/blob/main/versions/3.0.2.md#schemaObject)。AutoML Models 一律由 Agent Platform 填入此欄位。注意：輸出時提供的 URI 將不可變更，且可能與輸入時提供的 URI 不同，包括 URI 配置。輸出 URI 將指向使用者僅具有讀取權限的位置。 |

### Value

| JSON 表示法 |
|---|
| ``` { // Union field `kind` can be only one of the following: "nullValue": null, "numberValue": number, "stringValue": string, "boolValue": boolean, "structValue": { object }, "listValue": array // End of list of possible types for union field `kind`. } ``` |

| 欄位 ||
|---|---|
| Union field `kind`。值的種類。 `kind` 只能是下列其中之一： ||
| `nullValue` | `null` 代表 JSON `null`。 |
| `numberValue` | `number` 代表 JSON 數字。不得為 `NaN`, `Infinity` 或 `-Infinity`，因為 JSON 不支援這些項目。這也無法表示大型 Int64 值，因為 JSON 格式的數字類型通常不支援這些值。 |
| `stringValue` | `string` 代表 JSON 字串。 |
| `boolValue` | `boolean` 代表 JSON 布林值（JSON 中的 `true` 或 `false` 字面值）。 |
| `structValue` | ``object (`https://protobuf.dev/reference/protobuf/google.protobuf#struct` format)`` 代表 JSON 物件。 |
| `listValue` | ``array (`https://protobuf.dev/reference/protobuf/google.protobuf#list-value` format)`` 代表 JSON 陣列。 |

### Struct

| JSON 表示法 |
|---|
| ``` { "fields": { string: value, ... } } ``` |

| 欄位 ||
|---|---|
| `fields` | ``map (key: string, value: value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format))`` 動態類型值的無序對應表。包含 `"key": value` 配對清單的物件。範例：`{ "name": "wrench", "mass": "1.3kg", "count": "3" }`。 |

### FieldsEntry

| JSON 表示法 |
|---|
| ``` { "key": string, "value": value } ``` |

| 欄位 ||
|---|---|
| `key` | `string` |
| `value` | ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` |

### ListValue

| JSON 表示法 |
|---|
| ``` { "values": [ value ] } ``` |

| 欄位 ||
|---|---|
| `values[]` | ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` 動態型別值的重複欄位。 |

### ExportFormat

| JSON 表示法 |
|---|
| ``` { "id": string, "exportableContents": [ enum (`ExportableContent`) ] } ``` |

| 欄位 ||
|---|---|
| `id` | `string` 僅供輸出。匯出格式的 ID。可能的格式 ID 如下：- `tflite` 用於 Android 行動裝置。 - `edgetpu-tflite` 用於 [Edge TPU](https://cloud.google.com/edge-tpu/) 裝置。 - `tf-saved-model` SavedModel 格式的 tensorflow 模型。- `tf-js` A [TensorFlow.js](https://www.tensorflow.org/js) 可在瀏覽器及 Node.js 中使用 JavaScript 的模型。- `core-ml` 用於 iOS 行動裝置。 - `custom-trained` 由自訂程式碼上傳或訓練的 Model。 - `genie` 已微調的 Model Garden 模型。 |
| `exportableContents[]` | ``enum (`ExportableContent`)`` 僅供輸出。此 Model 可匯出的內容。 |

### ModelContainerSpec

| JSON 表示法 |
|---|
| ``` { "imageUri": string, "command": [ string ], "args": [ string ], "env": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.EnvVar`) } ], "ports": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.Port`) } ], "predictRoute": string, "healthRoute": string, "invokeRoutePrefix": string, "grpcPorts": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.Port`) } ], "deploymentTimeout": string, "sharedMemorySizeMb": string, "startupProbe": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.Probe`) }, "healthProbe": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.Probe`) }, "livenessProbe": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.Probe`) } } ``` |

| 欄位 ||
|---|---|
| `imageUri` | `string` 必填。不可變更。做為提供預測服務之自訂容器所用的 Docker 映像檔 URI。此 URI 必須識別 Artifact Registry 中的映像檔。進一步瞭解 [容器發布需求](https://cloud.google.com/vertex-ai/docs/predictions/custom-container-requirements#publishing)，包括 Agent Platform Service Agent 的權限需求。容器映像會於 `ModelService.UploadModel`，儲存在內部，且之後不會使用此原始路徑。若要瞭解 Docker 映像檔本身的需求，請參閱 [自訂容器需求](https://cloud.google.com/vertex-ai/docs/predictions/custom-container-requirements#)。您可以使用 URI 指向 Agent Platform 的其中一個 [用於預測的預先建構容器映像](https://cloud.google.com/vertex-ai/docs/predictions/pre-built-containers) 在此欄位中。 |
| `command[]` | `string` 不可變更。指定容器啟動時執行的指令。這會覆寫容器的 [ENTRYPOINT](https://docs.docker.com/engine/reference/builder/#entrypoint)。將此欄位指定為可執行檔與引數的陣列，類似於 Docker `ENTRYPOINT`的「exec」形式，而非其「shell」形式。若未指定此欄位，則容器的 `ENTRYPOINT` 執行，並搭配 `args` 欄位或容器的 [`CMD`](https://docs.docker.com/engine/reference/builder/#cmd)，若任一者存在。若未指定此欄位，且容器沒有 `ENTRYPOINT`，然後參閱 Docker 說明文件中有關 [`CMD` 與 `ENTRYPOINT` 如何互動](https://docs.docker.com/engine/reference/builder/#understand-how-cmd-and-entrypoint-interact)。若您指定此欄位，則您也可以指定 `args` 欄位可用於為此指令提供其他引數。然而，若指定此欄位，則容器的 `CMD` 會被忽略。請參閱 [關於 `command` 與 `args` 欄位如何與容器的 `ENTRYPOINT` 和 `CMD` 互動的 Kubernetes 文件](https://kubernetes.io/docs/tasks/inject-data-application/define-command-argument-container/#notes)。在此欄位中，您可以參照 [由 Agent Platform 設定的環境變數](https://cloud.google.com/vertex-ai/docs/predictions/custom-container-requirements#aip-variables) 以及在該處設定的環境變數 `env` 欄位。您無法參照在 Docker 映像檔中設定的環境變數。若要展開環境變數，請使用下列語法參照它們： `$(VARIABLE_NAME)` 請注意，這與 Bash 變數展開不同，後者不使用括號。如果無法解析變數，輸入字串中的參照會原樣使用。若要避免變數展開，您可以使用下列方式逸出此語法： `$$`；例如： `$$(VARIABLE_NAME)` 此欄位對應於 `command` Kubernetes 容器的欄位 [v1 核心 API](https://kubernetes.io/docs/reference/generated/kubernetes-api/v1.23/#container-v1-core). |
| `args[]` | `string` 不可變更。指定容器啟動時所執行命令的引數。這會覆寫容器的 [`CMD`](https://docs.docker.com/engine/reference/builder/#cmd)。將此欄位指定為可執行檔與引數的陣列，類似於 Docker `CMD` 的「預設參數」形式。若未指定此欄位，但有指定 `command` 欄位，則執行 `command` 欄位中的指令，且不帶任何其他引數。請參閱[關於 `command` 與 `args` 欄位如何與容器的 `ENTRYPOINT` 和 `CMD` 互動的 Kubernetes 文件](https://kubernetes.io/docs/tasks/inject-data-application/define-command-argument-container/#notes)。若未指定此欄位，且未指定 `command` 欄位，則容器的 [`ENTRYPOINT`](https://docs.docker.com/engine/reference/builder/#cmd) 與 `CMD` 會根據其預設行為決定執行哪些內容。請參閱 Docker 文件中有關 [`CMD` 與 `ENTRYPOINT` 如何互動](https://docs.docker.com/engine/reference/builder/#understand-how-cmd-and-entrypoint-interact)的說明。在此欄位中，您可以參照[由 Agent Platform 設定的環境變數](https://cloud.google.com/vertex-ai/docs/predictions/custom-container-requirements#aip-variables)，以及在 `env` 欄位中設定的環境變數。您無法參照在 Docker 映像檔中設定的環境變數。若要展開環境變數，請使用下列語法參照它們：`$(VARIABLE_NAME)`。請注意，這與 Bash 變數展開不同，後者不使用括號。如果無法解析變數，輸入字串中的參照會原樣使用。若要避免變數展開，您可以使用下列方式逸出此語法：`$$`；例如：`$$(VARIABLE_NAME)`。此欄位對應於 Kubernetes Containers [v1 核心 API](https://kubernetes.io/docs/reference/generated/kubernetes-api/v1.23/#container-v1-core) 的 `args` 欄位。 |
| `env[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.EnvVar`)`` 不可變更。要在容器中設定的環境變數清單。容器開始執行後，容器中執行的程式碼可以讀取這些環境變數。此外， `command` 與 `args` 欄位可參照這些變數。此清單中較後面的項目也可以參照較前面的項目。例如，下列範例會設定變數 `VAR_2` 使其值為 `foo bar`： [ { "name": "VAR_1", "value": "foo" }, { "name": "VAR_2", "value": "$(VAR_1) bar" } ] 如果您調換範例中變數的順序，則不會發生展開。此欄位對應至 `env` Kubernetes 容器的欄位 [v1 核心 API](https://kubernetes.io/docs/reference/generated/kubernetes-api/v1.23/#container-v1-core). |
| `ports[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.Port`)`` 不可變更。要從容器公開的連接埠清單。Agent Platform 會將收到的任何預測請求傳送到此清單中的第一個連接埠。Agent Platform 也會傳送 [存活與健康檢查](https://cloud.google.com/vertex-ai/docs/predictions/custom-container-requirements#liveness) 到此連接埠。如果您未指定此欄位，則預設為下列值： [ { "containerPort": 8080 } ] Agent Platform 不會使用所列第一個以外的連接埠。此欄位對應至 `ports` Kubernetes 容器的欄位 [v1 核心 API](https://kubernetes.io/docs/reference/generated/kubernetes-api/v1.23/#container-v1-core). |
| `predictRoute` | `string` 不可變更。容器上用來傳送預測請求的 HTTP 路徑。Agent Platform 會轉送使用 `projects.locations.endpoints.predict` 至此路徑（位於容器的 IP 位址與連接埠上）。Agent Platform 接著會在 API 回應中傳回容器的回應。例如，如果您將此欄位設為 `/foo`，則當 Agent Platform 收到預測請求時，會將請求主體透過 POST 請求轉送至 `/foo` 此項的第一個值所指定之容器連接埠上的路徑 `ModelContainerSpec`'s `ports` 欄位。若您未指定此欄位，其會預設為下列值，當您 `deploy this Model to an Endpoint`: `/v1/endpoints/ENDPOINT/deployedModels/DEPLOYED_MODEL:predict` 此值中的預留位置會依下列方式取代： - <var translate="no">ENDPOINT</var>：最後一個區段（接在 `endpoints/`)的 Endpoint.name\]\[\] 已部署此 Model 之端點的欄位。（Agent Platform 會將此值提供給您的容器程式碼作為 [`AIP_ENDPOINT_ID` 環境變數](https://cloud.google.com/vertex-ai/docs/predictions/custom-container-requirements#aip-variables)。） - <var translate="no">DEPLOYED_MODEL</var>： `DeployedModel.id` 的 `DeployedModel`。（Agent Platform 會讓您的容器程式碼取得此值，作為 [`AIP_DEPLOYED_MODEL_ID` 環境變數](https://cloud.google.com/vertex-ai/docs/predictions/custom-container-requirements#aip-variables).) |
| `healthRoute` | `string` 不可變更。容器上用來傳送健康狀態檢查的 HTTP 路徑。Agent Platform 會間歇性地將 GET 請求傳送至容器 IP 位址與連接埠上的此路徑，以檢查容器是否健康。進一步瞭解 [健康檢查](https://cloud.google.com/vertex-ai/docs/predictions/custom-container-requirements#health)。例如，若您將此欄位設為 `/bar`，則 Agent Platform 會間歇性地傳送 GET 請求至 `/bar` 此項的第一個值所指定之容器連接埠上的路徑 `ModelContainerSpec`'s `ports` 欄位。若您未指定此欄位，其會預設為下列值，當您 `deploy this Model to an Endpoint`: `/v1/endpoints/ENDPOINT/deployedModels/DEPLOYED_MODEL:predict` 此值中的預留位置會依下列方式取代： - <var translate="no">ENDPOINT</var>：最後一個區段（接在 `endpoints/`)的 Endpoint.name\]\[\] 已部署此 Model 之端點的欄位。（Agent Platform 會將此值提供給您的容器程式碼作為 [`AIP_ENDPOINT_ID` 環境變數](https://cloud.google.com/vertex-ai/docs/predictions/custom-container-requirements#aip-variables)。） - <var translate="no">DEPLOYED_MODEL</var>： `DeployedModel.id` 的 `DeployedModel`。（Agent Platform 會讓您的容器程式碼取得此值，作為 [`AIP_DEPLOYED_MODEL_ID` 環境變數](https://cloud.google.com/vertex-ai/docs/predictions/custom-container-requirements#aip-variables).) |
| `invokeRoutePrefix` | `string` 不可變更。自訂容器的 invoke 路由前置字元。「/\*」目前是唯一支援的值。設定此欄位後，此模型上的任何非根路由都可透過 invoke HTTP 呼叫存取，例如：「/invoke/foo/bar」，但是 \[PredictionService.Invoke\] 尚未支援 RPC。只能是其中一個 `predict_route` 或 `invoke_route_prefix` 可以設定，且我們預設使用 `predict_route` 如果未設定此欄位。若已設定此欄位，Model 只能部署至專用端點。 |
| `grpcPorts[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.Port`)`` 不可變更。要從容器公開的連接埠清單。Agent Platform 會將其接收到的 gRPC 預測請求傳送至本清單的第一個連接埠。Agent Platform 也會將存活與健康檢查傳送至這個連接埠。若未指定此欄位，對容器的 gRPC 請求將停用。Agent Platform 不會使用所列第一個以外的連接埠。此欄位對應於 `ports` Kubernetes Containers v1 core API 的欄位。 |
| `deploymentTimeout` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#duration` format)`` 不可變更。部署逾時。部署逾時的上限為 2 小時。持續時間以秒為單位，最多可包含九位小數，結尾為 '`s`」。範例： `"3.5s"`. |
| `sharedMemorySizeMb` | `string (https://developers.google.com/discovery/v1/type-format format)` 不可變更。要保留作為模型共用記憶體的 VM 記憶體數量，以 MB 為單位。 |
| `startupProbe` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.Probe`)`` 不可變更。Kubernetes 啟動探測的規格。 |
| `healthProbe` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.Probe`)`` 不可變更。Kubernetes 就緒探針的規格。 |
| `livenessProbe` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.Probe`)`` 不可變更。Kubernetes 存活探針的規格。 |

### EnvVar

| JSON 表示法 |
|---|
| ``` { "name": string, "value": string } ``` |

| 欄位 ||
|---|---|
| `name` | `string` 必填。環境變數的名稱。必須是有效的 C 識別碼。 |
| `value` | `string` 必填。參照 $(VAR_NAME) 的變數會使用容器中先前定義的環境變數，以及任何服務環境變數進行展開。如果無法解析變數，輸入字串中的參照將維持不變。$(VAR_NAME) 語法可以使用雙 $$ 逸出，例如：$$(VAR_NAME)。逸出的參照一律不會展開，無論變數是否存在。 |

### Port

| JSON 表示法 |
|---|
| ``` { "containerPort": integer } ``` |

| 欄位 ||
|---|---|
| `containerPort` | `integer` 要在 Pod 的 IP 位址上公開的埠號。必須是有效的埠號，介於 1 到 65535（含）之間。 |

### Duration

| JSON 表示法 |
|---|
| ``` { "seconds": string, "nanos": integer } ``` |

| 欄位 ||
|---|---|
| `seconds` | `string (https://developers.google.com/discovery/v1/type-format format)` 時間跨度的帶正負號秒數。必須介於 -315,576,000,000 至 +315,576,000,000 之間（含兩端）。注意：這些界限是依下列方式計算：60 sec/min \* 60 min/hr \* 24 hr/day \* 365.25 days/year \* 10000 years |
| `nanos` | `integer` 時間跨度以奈秒解析度表示的帶正負號秒數小數部分。小於一秒的持續時間以 0 的 `seconds` 欄位與正數或負數的 `nanos` 欄位表示。持續時間為一秒或以上時，`nanos` 欄位的非零值必須與 `seconds` 欄位同號。必須介於 -999,999,999 至 +999,999,999 之間（含兩端）。 |

### Probe

| JSON 表示法 |
|---|
| ``` { "periodSeconds": integer, "timeoutSeconds": integer, "failureThreshold": integer, "successThreshold": integer, "initialDelaySeconds": integer, // Union field `probe_type` can be only one of the following: "exec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.ExecAction`) }, "httpGet": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.HttpGetAction`) }, "grpc": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.GrpcAction`) }, "tcpSocket": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.TcpSocketAction`) } // End of list of possible types for union field `probe_type`. } ``` |

| 欄位 ||
|---|---|
| `periodSeconds` | `integer` 執行探測的頻率（秒）。預設為 10 秒。最小值為 1。必須小於 timeout_seconds。對應至 Kubernetes 探測引數 'periodSeconds'。 |
| `timeoutSeconds` | `integer` 探測逾時後的秒數。預設為 1 秒。最小值為 1。必須大於或等於 period_seconds。對應至 Kubernetes 探測引數「timeoutSeconds」。 |
| `failureThreshold` | `integer` 探測被視為失敗前的連續失敗次數。預設為 3。最小值為 1。對應至 Kubernetes 探測引數 'failureThreshold'。 |
| `successThreshold` | `integer` 探測被視為成功前的連續成功次數。預設為 1。最小值為 1。對應至 Kubernetes 探測引數 'successThreshold'。 |
| `initialDelaySeconds` | `integer` 啟動探測前要等待的秒數。預設為 0。最小值為 0。對應至 Kubernetes 探測引數 'initialDelaySeconds'。 |
| Union field `probe_type`. `probe_type` 只能是下列其中之一： ||
| `exec` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.ExecAction`)`` ExecAction 會透過執行命令來探查容器的健康狀態。 |
| `httpGet` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.HttpGetAction`)`` HttpGetAction 會透過傳送 HTTP GET 請求來探查容器的健康狀態。 |
| `grpc` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.GrpcAction`)`` GrpcAction 會傳送 gRPC 請求來探查容器的健康狀態。 |
| `tcpSocket` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.TcpSocketAction`)`` TcpSocketAction 會透過開啟 TCP socket 連線來探查容器的健康狀態。 |

### ExecAction

| JSON 表示法 |
|---|
| ``` { "command": [ string ] } ``` |

| 欄位 ||
|---|---|
| `command[]` | `string` 要在容器內執行的命令列，該命令的工作目錄是容器檔案系統中的 root（'/'）。此命令會直接以 exec 執行，不會在 shell 內執行，因此傳統 shell 指令（'\|' 等）無法運作。若要使用 shell，必須明確呼叫該 shell。結束狀態為 0 會視為存活／健康，非零則視為不健康。 |

### HttpGetAction

| JSON 表示法 |
|---|
| ``` { "path": string, "port": integer, "host": string, "scheme": string, "httpHeaders": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.HttpHeader`) } ] } ``` |

| 欄位 ||
|---|---|
| `path` | `string` 在 HTTP 伺服器上存取的路徑。 |
| `port` | `integer` 容器上要存取的連接埠號碼。號碼必須介於 1 到 65535 的範圍內。 |
| `host` | `string` 要連線的主機名稱，預設為模型服務容器的 IP。您可能想要改為在 httpHeaders 中設定「Host」。 |
| `scheme` | `string` 用於連線至主機的配置。預設為 HTTP。可接受的值為「HTTP」或「HTTPS」。 |
| `httpHeaders[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.HttpHeader`)`` 要在請求中設定的自訂標頭。HTTP 允許重複的標頭。 |

### HttpHeader

| JSON 表示法 |
|---|
| ``` { "name": string, "value": string } ``` |

| 欄位 ||
|---|---|
| `name` | `string` 標頭欄位名稱。此名稱在輸出時會經過正規化，因此大小寫變體名稱會視為相同的標頭。 |
| `value` | `string` 標頭欄位值 |

### GrpcAction

| JSON 表示法 |
|---|
| ``` { "port": integer, "service": string } ``` |

| 欄位 ||
|---|---|
| `port` | `integer` gRPC 服務的埠號。數字必須介於 1 到 65535 的範圍內。 |
| `service` | `string` Service 是要放入 gRPC HealthCheckRequest 中的服務名稱。請參閱 <https://github.com/grpc/grpc/blob/master/doc/health-checking.md>。若未指定此項，預設行為由 gRPC 定義。 |

### TcpSocketAction

| JSON 表示法 |
|---|
| ``` { "port": integer, "host": string } ``` |

| 欄位 ||
|---|---|
| `port` | `integer` 容器上要存取的連接埠號碼。號碼必須介於 1 到 65535 的範圍內。 |
| `host` | `string` 選填：要連線的主機名稱，預設為模型服務容器的 IP。 |

### DeployedModelRef

| JSON 表示法 |
|---|
| ``` { "endpoint": string, "deployedModelId": string, "checkpointId": string } ``` |

| 欄位 ||
|---|---|
| `endpoint` | `string` 不可變更。Endpoint 的資源名稱。 |
| `deployedModelId` | `string` 不可變更。上述 Endpoint 中 DeployedModel 的 ID。 |
| `checkpointId` | `string` 不可變更。部署於 DeployedModel 中的 Checkpoint 的 ID。 |

### ExplanationSpec

| JSON 表示法 |
|---|
| ``` { "parameters": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.ExplanationParameters`) }, "metadata": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.ExplanationMetadata`) } } ``` |

| 欄位 ||
|---|---|
| `parameters` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.ExplanationParameters`)`` 必填。設定解釋模型預測方式的參數。 |
| `metadata` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.ExplanationMetadata`)`` 選填。描述模型輸入與輸出以供解釋的中繼資料。 |

### ExplanationParameters

| JSON 表示法 |
|---|
| ``` { "topK": integer, "outputIndices": array, // Union field `method` can be only one of the following: "sampledShapleyAttribution": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.SampledShapleyAttribution`) }, "integratedGradientsAttribution": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.IntegratedGradientsAttribution`) }, "xraiAttribution": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.XraiAttribution`) }, "examples": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.Examples`) } // End of list of possible types for union field `method`. } ``` |

| 欄位 ||
|---|---|
| `topK` | `integer` 如果填入，系統會傳回輸出中前 K 個索引的歸因（預設為 1）。僅適用於預測多個輸出的模型（例如多類別模型）。如果設為 -1，系統會傳回所有輸出的解釋。 |
| `outputIndices` | ``array (`https://protobuf.dev/reference/protobuf/google.protobuf#list-value` format)`` 如果填入，僅傳回 `output_index` 包含在 output_indices 中的歸因。必須是整數的 ndarray，且形狀與所解釋的輸出相同。如果未填入，系統會傳回輸出中 `top_k` 個索引的歸因。如果 top_k 和 output_indices 皆未填入，系統會傳回輸出的 argmax 索引。僅適用於預測多個輸出的模型（例如預測多個類別的多類別模型）。 |
| Union field `method`. `method` 只能是下列其中之一： ||
| `sampledShapleyAttribution` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.SampledShapleyAttribution`)`` 一種歸因方法，可近似計算對預測標籤有貢獻之特徵的 Shapley 值。系統會使用取樣策略來近似該值，而不是考量特徵的所有子集。如要瞭解模型詳細資料，請參閱這篇論文：<https://arxiv.org/abs/1306.4265>。 |
| `integratedGradientsAttribution` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.IntegratedGradientsAttribution`)`` 一種歸因方法，可計算 Aumann-Shapley 值，並利用模型完全可微分的結構。如要進一步瞭解，請參閱這篇論文：<https://arxiv.org/abs/1703.01365> |
| `xraiAttribution` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.XraiAttribution`)`` 一種歸因方法，可將 Integrated Gradients 歸因重新分配至分割區域，並利用模型完全可微分的結構。如要進一步瞭解，請參閱這篇論文：<https://arxiv.org/abs/1906.02825> XRAI 目前在自然圖片（例如房屋或動物的照片）上的表現較佳。如果圖片是在人工環境（例如實驗室或製造產線）中拍攝，或來自診斷設備（例如 X 光或品質控管攝影機），請改用 Integrated Gradients。 |
| `examples` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.Examples`)`` 範例式解釋，會傳回提供的資料集中最近的鄰近項目。 |

### SampledShapleyAttribution

| JSON 表示法 |
|---|
| ``` { "pathCount": integer } ``` |

| 欄位 ||
|---|---|
| `pathCount` | `integer` 必填。在近似 Shapley 值時，要考量的特徵排列數量。其值的有效範圍為 \[1, 50\]（包含兩端）。 |

### IntegratedGradientsAttribution

| JSON 表示法 |
|---|
| ``` { "stepCount": integer, "smoothGradConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.SmoothGradConfig`) }, "blurBaselineConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.BlurBaselineConfig`) } } ``` |

| 欄位 ||
|---|---|
| `stepCount` | `integer` 必填。近似路徑積分的步驟數。建議從 50 開始，並逐漸增加，直到 sum to diff 屬性落在期望的誤差範圍內。其值的有效範圍為 \[1, 100\]（包含兩端）。 |
| `smoothGradConfig` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.SmoothGradConfig`)`` SmoothGrad 梯度近似的設定。啟用後，系統會透過平均輸入附近雜訊樣本的梯度來近似梯度。加入雜訊有助於改善計算出的梯度。如要進一步瞭解，請參閱這篇論文：<https://arxiv.org/pdf/1706.03825.pdf> |
| `blurBaselineConfig` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.BlurBaselineConfig`)`` 使用模糊基準線的 IG 設定。啟用後，系統會建立一條從最大程度模糊的圖片到輸入圖片的線性路徑。使用模糊基準線而非零值（黑色圖片）的動機，源自此處說明的 BlurIG 方法：<https://arxiv.org/abs/2004.03383> |

### SmoothGradConfig

| JSON 表示法 |
|---|
| ``` { "noisySampleCount": integer, // Union field `GradientNoiseSigma` can be only one of the following: "noiseSigma": number, "featureNoiseSigma": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.FeatureNoiseSigma`) } // End of list of possible types for union field `GradientNoiseSigma`. } ``` |

| 欄位 ||
|---|---|
| `noisySampleCount` | `integer` 要用於近似的梯度樣本數量。此數字越大，梯度越準確，但執行階段複雜度也會以此倍數增加。其值的有效範圍為 \[1, 50\]。預設值為 3。 |
| Union field `GradientNoiseSigma`。代表高斯核的標準差，此標準差將用於在計算梯度之前對插值輸入加入雜訊。 `GradientNoiseSigma` 只能是下列其中之一： ||
| `noiseSigma` | `number` 這是單一浮點值，會用於為所有特徵加入雜訊。當所有特徵都已正規化為具有相同分佈時，請使用此欄位：縮放至範圍 \[0, 1\]、\[-1, 1\] 或 z-score（特徵正規化為 0 平均值和 1 變異數）。如要進一步瞭解，請參閱[正規化](https://developers.google.com/machine-learning/data-prep/transform/normalization)。為了獲得最佳結果，建議值約為輸入特徵標準差的 10% - 20%。請參閱 SmoothGrad 論文第 3.2 節：<https://arxiv.org/pdf/1706.03825.pdf>。預設值為 0.1。如果每個特徵的分佈不同，請改為為每個特徵設定 `feature_noise_sigma`。 |
| `featureNoiseSigma` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.FeatureNoiseSigma`)`` 這與 `noise_sigma` 類似，但提供更大的彈性。可以為每個特徵提供不同的雜訊 sigma，這在各特徵分佈不同時很有用。未設定的特徵不會加入雜訊。如果未設定此欄位，`noise_sigma` 會套用至所有特徵。 |

### FeatureNoiseSigma

| JSON 表示法 |
|---|
| ``` { "noiseSigma": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.NoiseSigmaForFeature`) } ] } ``` |

| 欄位 ||
|---|---|
| `noiseSigma[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.NoiseSigmaForFeature`)`` 每個特徵的雜訊 sigma。未設定的特徵不會加入雜訊。 |

### NoiseSigmaForFeature

| JSON 表示法 |
|---|
| ``` { "name": string, "sigma": number } ``` |

| 欄位 ||
|---|---|
| `name` | `string` 提供雜訊 sigma 之輸入特徵的名稱。這些特徵定義於 `explanation metadata inputs` 中。 |
| `sigma` | `number` 這表示高斯核心的標準差，此核心會在計算梯度之前，用於對特徵加入雜訊。與 `noise_sigma` 類似，但表示加入目前特徵的雜訊。預設值為 0.1。 |

### BlurBaselineConfig

| JSON 表示法 |
|---|
| ``` { "maxBlurSigma": number } ``` |

| 欄位 ||
|---|---|
| `maxBlurSigma` | `number` 模糊基準線的模糊核心標準差。高度與寬度維度使用相同的模糊參數。如果未設定，方法預設使用零值（圖片為黑色）基準線。 |

### XraiAttribution

| JSON 表示法 |
|---|
| ``` { "stepCount": integer, "smoothGradConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.SmoothGradConfig`) }, "blurBaselineConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.BlurBaselineConfig`) } } ``` |

| 欄位 ||
|---|---|
| `stepCount` | `integer` 必填。近似路徑積分的步驟數。建議從 50 開始，並逐漸增加，直到 sum to diff 屬性在期望的誤差範圍內。其值的有效範圍為 \[1, 100\]（包含兩端）。 |
| `smoothGradConfig` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.SmoothGradConfig`)`` SmoothGrad 梯度近似的設定。啟用後，系統會透過平均輸入附近雜訊樣本的梯度來近似梯度。加入雜訊有助於改善計算出的梯度。如要進一步瞭解，請參閱這篇論文：<https://arxiv.org/pdf/1706.03825.pdf> |
| `blurBaselineConfig` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.BlurBaselineConfig`)`` XRAI 模糊基準線的設定。啟用後，系統會建立一條從最大程度模糊的圖片到輸入圖片的線性路徑。使用模糊基準線而非零值（黑色圖片）的動機，源自此處說明的 BlurIG 方法：<https://arxiv.org/abs/2004.03383> |

### Examples

| JSON 表示法 |
|---|
| ``` { "neighborCount": integer, // Union field `source` can be only one of the following: "exampleGcsSource": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.ExampleGcsSource`) } // End of list of possible types for union field `source`. // Union field `config` can be only one of the following: "nearestNeighborSearchConfig": value, "presets": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.Presets`) } // End of list of possible types for union field `config`. } ``` |

| 欄位 ||
|---|---|
| `neighborCount` | `integer` 查詢範例時要傳回的鄰近項目數量。 |
| Union field `source`. `source` 只能是下列其中之一： ||
| `exampleGcsSource` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.ExampleGcsSource`)`` Cloud Storage 輸入執行個體。 |
| Union field `config`. `config` 只能是下列其中之一： ||
| `nearestNeighborSearchConfig` | ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` 產生索引的完整設定，其語意與 `metadata` 相同，且應符合 [NearestNeighborSearchConfig](https://cloud.google.com/vertex-ai/docs/explainable-ai/configuring-explanations-example-based#nearest-neighbor-search-config). |
| `presets` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.Presets`)`` 簡化的預設設定，會根據查詢時期望的速度與精確度取捨以及模態，自動設定設定值。 |

### ExampleGcsSource

| JSON 表示法 |
|---|
| ``` { "dataFormat": enum (`DataFormat`), "gcsSource": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.GcsSource`) } } ``` |

| 欄位 ||
|---|---|
| `dataFormat` | ``enum (`DataFormat`)`` 提供執行個體的格式，如果未指定，假設為 JSONL 格式。目前僅支援 JSONL 格式。 |
| `gcsSource` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.GcsSource`)`` 輸入執行個體的 Cloud Storage 位置。 |

### GcsSource

| JSON 表示法 |
|---|
| ``` { "uris": [ string ] } ``` |

| 欄位 ||
|---|---|
| `uris[]` | `string` 必填。指向輸入檔案的 Google Cloud Storage URI（可為多個）。可能包含萬用字元。如要進一步瞭解萬用字元，請參閱 <https://cloud.google.com/storage/docs/wildcards>。 |

### Presets

| JSON 表示法 |
|---|
| ``` { "modality": enum (`Modality`), // Union field `_query` can be only one of the following: "query": enum (`Query`) // End of list of possible types for union field `_query`. } ``` |

| 欄位 ||
|---|---|
| `modality` | ``enum (`Modality`)`` 上傳模型的模態，會自動為基礎範例索引與查詢設定距離量測與特徵正規化。如果您的模型無法完全符合其中一種類型，選擇最接近的類型即可。 |
| Union field `_query`。  `_query` 只能是下列其中之一： ||
| `query` | ``enum (`Query`)`` 預設選項，用於控制查詢範例時的速度與精確度取捨參數。如果省略，預設為 `PRECISE`。 |

### ExplanationMetadata

| JSON 表示法 |
|---|
| ``` { "inputs": { string: { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.InputMetadata`) }, ... }, "outputs": { string: { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.OutputMetadata`) }, ... }, "featureAttributionsSchemaUri": string, "latentSpaceSource": string } ``` |

| 欄位 ||
|---|---|
| `inputs` | ``map (key: string, value: object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.InputMetadata`))`` 必填。從特徵名稱對應至特徵輸入中繼資料。索引鍵是特徵的名稱。值是特徵的規格。空白的 InputMetadata 是有效的。它描述一個文字特徵，其名稱即為 `ExplanationMetadata.inputs` 中指定的索引鍵。空白特徵的基準線由 Agent Platform 選擇。對於 Agent Platform 提供的 Tensorflow 圖片，索引鍵可以是特徵的任何友善名稱。指定後，`featureAttributions` 會以此索引鍵作為鍵（如果未與另一個特徵分組）。對於自訂圖片，索引鍵必須與 `instance` 中的索引鍵相符。包含 `"key": value` 配對清單的物件。範例：`{ "name": "wrench", "mass": "1.3kg", "count": "3" }`。 |
| `outputs` | ``map (key: string, value: object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.OutputMetadata`))`` 必填。從輸出名稱對應至輸出中繼資料。對於 Agent Platform 提供的 Tensorflow 圖片，索引鍵可以是任何由 UTF-8 字元組成的使用者定義字串。對於自訂圖片，索引鍵是要解釋的預測中輸出欄位的名稱。目前僅允許一個索引鍵。包含 `"key": value` 配對清單的物件。範例：`{ "name": "wrench", "mass": "1.3kg", "count": "3" }`。 |
| `featureAttributionsSchemaUri` | `string` 指向儲存在 Google Cloud Storage 上的 YAML 檔案，說明 `feature attributions` 的格式。結構描述定義為 OpenAPI 3.0.2 [結構描述物件](https://github.com/OAI/OpenAPI-Specification/blob/main/versions/3.0.2.md#schemaObject)。AutoML 表格模型一律由 Agent Platform 填入此欄位。注意：輸出時提供的 URI 可能與輸入時提供的不同，包括 URI 配置。輸出 URI 會指向使用者僅有讀取權限的位置。 |
| `latentSpaceSource` | `string` 產生嵌入的來源名稱，供範例式解釋使用。 |

### InputsEntry

| JSON 表示法 |
|---|
| ``` { "key": string, "value": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.InputMetadata`) } } ``` |

| 欄位 ||
|---|---|
| `key` | `string` |
| `value` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.InputMetadata`)`` |

### InputMetadata

| JSON 表示法 |
|---|
| ``` { "inputBaselines": [ value ], "inputTensorName": string, "encoding": enum (`Encoding`), "modality": string, "featureValueDomain": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.FeatureValueDomain`) }, "indicesTensorName": string, "denseShapeTensorName": string, "indexFeatureMapping": [ string ], "encodedTensorName": string, "encodedBaselines": [ value ], "visualization": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.Visualization`) }, "groupName": string } ``` |

| 欄位 ||
|---|---|
| `inputBaselines[]` | ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` 此特徵的基準線輸入。如果未指定基準線，Agent Platform 會為此特徵選擇基準線。如果指定了多個基準線，Agent Platform 會在 `Attribution.feature_attributions` 中傳回這些基準線的平均歸因。對於 Agent Platform 提供的 Tensorflow 圖片（1.x 和 2.x），每個基準線的形狀必須與輸入張量的形狀相符。如果提供純量，系統會廣播至與輸入張量相同的形狀。對於自訂圖片，基準線元素的格式必須與 `instance`\[\] 中特徵輸入的格式相同。任何單一執行個體的結構描述可透過 Endpoint 的 DeployedModels 的 `Model's` `PredictSchemata's` `instance_schema_uri` 指定。 |
| `inputTensorName` | `string` 此特徵的輸入張量名稱。必填，僅適用於 Agent Platform 提供的 Tensorflow 圖片。 |
| `encoding` | ``enum (`Encoding`)`` 定義特徵如何編碼至輸入張量。預設為 IDENTITY。 |
| `modality` | `string` 特徵的模態。有效值為：numeric、image。預設為 numeric。 |
| `featureValueDomain` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.FeatureValueDomain`)`` 輸入特徵值的網域詳細資料。例如最小值／最大值、如果已正規化則為原始平均值或標準差。 |
| `indicesTensorName` | `string` 指定輸入張量值的索引。只有在輸入張量為稀疏表示時才需要。如要進一步瞭解，請參閱 Tensorflow 說明文件：<https://www.tensorflow.org/api_docs/python/tf/sparse/SparseTensor>。 |
| `denseShapeTensorName` | `string` 指定輸入值在輸入為稀疏表示時的形狀。如要進一步瞭解，請參閱 Tensorflow 說明文件：<https://www.tensorflow.org/api_docs/python/tf/sparse/SparseTensor>。 |
| `indexFeatureMapping[]` | `string` 輸入張量中每個索引的特徵名稱清單。當輸入 `InputMetadata.encoding` 為 BAG_OF_FEATURES、BAG_OF_FEATURES_SPARSE、INDICATOR 時為必填。 |
| `encodedTensorName` | `string` 編碼張量是輸入張量的轉換。如果選擇 `Integrated Gradients attribution` 或 `XRAI attribution`，且輸入張量不可微分，則必須提供。編碼張量會在輸入張量由查詢表編碼時產生。 |
| `encodedBaselines[]` | ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` 編碼張量的基準線清單。每個基準線的形狀應與編碼張量的形狀相符。如果提供純量，Agent Platform 會廣播至與編碼張量相同的形狀。 |
| `visualization` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.Visualization`)`` 圖片解釋的視覺化設定。 |
| `groupName` | `string` 輸入所屬群組的名稱。具有相同群組名稱的特徵在計算歸因時會被視為一個特徵。分組在一起的特徵在值上可以有不同的形狀。如果提供此欄位，`Attribution.feature_attributions` 中會產生一個以群組名稱為鍵的單一歸因。 |

### FeatureValueDomain

| JSON 表示法 |
|---|
| ``` { "minValue": number, "maxValue": number, "originalMean": number, "originalStddev": number } ``` |

| 欄位 ||
|---|---|
| `minValue` | `number` 此特徵允許的最小值。 |
| `maxValue` | `number` 此特徵允許的最大值。 |
| `originalMean` | `number` 如果此輸入特徵已正規化為平均值 0，original_mean 會指定正規化之前網域的平均值。 |
| `originalStddev` | `number` 如果此輸入特徵已正規化為標準差 1.0，original_stddev 會指定正規化之前網域的標準差。 |

### Visualization

| JSON 表示法 |
|---|
| ``` { "type": enum (`Type`), "polarity": enum (`Polarity`), "colorMap": enum (`ColorMap`), "clipPercentUpperbound": number, "clipPercentLowerbound": number, "overlayType": enum (`OverlayType`) } ``` |

| 欄位 ||
|---|---|
| `type` | ``enum (`Type`)`` 圖片視覺化的類型。僅適用於 `Integrated Gradients attribution`。OUTLINES 會顯示歸因區域，PIXELS 則顯示每個像素的歸因。預設為 OUTLINES。 |
| `polarity` | ``enum (`Polarity`)`` 是否只突顯具有正貢獻、負貢獻或兩者皆有的像素。預設為 POSITIVE。 |
| `colorMap` | ``enum (`ColorMap`)`` 用於突顯區域的色彩配置。`Integrated Gradients attribution` 預設為 PINK_GREEN，以綠色顯示正歸因，以粉紅色顯示負歸因。`XRAI attribution` 預設為 VIRIDIS，以黃色突顯最具影響力的區域，以藍色突顯影響力最小的區域。 |
| `clipPercentUpperbound` | `number` 從突顯區域中排除高於指定百分位數的歸因。將 clip_percent_upperbound 與 clip_percent_lowerbound 一起使用，有助於過濾雜訊，並更容易看到強烈歸因的區域。預設值為 99.9。 |
| `clipPercentLowerbound` | `number` 從突顯區域中排除低於指定百分位數的歸因。預設值為 62。 |
| `overlayType` | ``enum (`OverlayType`)`` 原始圖片在視覺化中的顯示方式。調整覆蓋層有助於提高視覺清晰度（如果原始圖片使視覺化難以查看）。預設為 NONE。 |

### OutputsEntry

| JSON 表示法 |
|---|
| ``` { "key": string, "value": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.OutputMetadata`) } } ``` |

| 欄位 ||
|---|---|
| `key` | `string` |
| `value` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.OutputMetadata`)`` |

### OutputMetadata

| JSON 表示法 |
|---|
| ``` { "outputTensorName": string, // Union field `display_name_mapping` can be only one of the following: "indexDisplayNameMapping": value, "displayNameMappingKey": string // End of list of possible types for union field `display_name_mapping`. } ``` |

| 欄位 ||
|---|---|
| `outputTensorName` | `string` 輸出張量的名稱。必填，僅適用於 Agent Platform 提供的 Tensorflow 圖片。 |
| Union field `display_name_mapping`。定義如何對應 `Attribution.output_index` 至 `Attribution.output_display_name`。若這些欄位皆未指定， `Attribution.output_display_name` 不會填入。 `display_name_mapping` 只能是下列其中之一： ||
| `indexDisplayNameMapping` | ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` 索引與顯示名稱之間的靜態對應。如果輸出是確定性的 n 維陣列（例如多類別模型中，所有類別分數依預先定義順序排列的清單），請使用此欄位。如果輸出是非確定性的（例如模型產生前 K 個類別，或依值排序輸出），則不可行。值的形狀必須是字串的 n 維陣列。維度數量必須與要解釋的輸出相符。`Attribution.output_display_name` 是透過 `Attribution.output_index` 在對應表中定位來填入。 |
| `displayNameMappingKey` | `string` 指定預測中要用來尋找顯示名稱的欄位名稱。如果預測包含輸出的顯示名稱，請使用此欄位。預測中的顯示名稱必須與輸出具有相同的形狀，以便透過 `Attribution.output_index` 為特定輸出定位。 |

### LabelsEntry

| JSON 表示法 |
|---|
| ``` { "key": string, "value": string } ``` |

| 欄位 ||
|---|---|
| `key` | `string` |
| `value` | `string` |

### DataStats

| JSON 表示法 |
|---|
| ``` { "trainingDataItemsCount": string, "validationDataItemsCount": string, "testDataItemsCount": string, "trainingAnnotationsCount": string, "validationAnnotationsCount": string, "testAnnotationsCount": string } ``` |

| 欄位 ||
|---|---|
| `trainingDataItemsCount` | `string (https://developers.google.com/discovery/v1/type-format format)` 用於訓練此 Model 的 DataItems 數量。 |
| `validationDataItemsCount` | `string (https://developers.google.com/discovery/v1/type-format format)` 訓練期間用於驗證此 Model 的 DataItems 數量。 |
| `testDataItemsCount` | `string (https://developers.google.com/discovery/v1/type-format format)` 用於評估此 Model 的 DataItems 數量。若此 Model 經過多次評估，這會是第一次評估所使用的測試 DataItems 數量。若此 Model 未經評估，則數量為 0。 |
| `trainingAnnotationsCount` | `string (https://developers.google.com/discovery/v1/type-format format)` 用於訓練此 Model 的 Annotations 數量。 |
| `validationAnnotationsCount` | `string (https://developers.google.com/discovery/v1/type-format format)` 訓練期間用於驗證此 Model 的 Annotations 數量。 |
| `testAnnotationsCount` | `string (https://developers.google.com/discovery/v1/type-format format)` 用於評估此 Model 的 Annotations 數量。若此 Model 經過多次評估，這會是第一次評估所使用的測試 Annotations 數量。若此 Model 未經評估，則數量為 0。 |

### EncryptionSpec

| JSON 表示法 |
|---|
| ``` { "kmsKeyName": string } ``` |

| 欄位 ||
|---|---|
| `kmsKeyName` | `string` 必填。用來保護資源的 Cloud KMS 金鑰資源名稱。Cloud KMS 金鑰必須與資源位於同一區域。格式必須為 `projects/{project}/locations/{location}/keyRings/{key_ring}/cryptoKeys/{crypto_key}`。 |

### ModelSourceInfo

| JSON 表示法 |
|---|
| ``` { "sourceType": enum (`ModelSourceType`), "copy": boolean } ``` |

| 欄位 ||
|---|---|
| `sourceType` | ``enum (`ModelSourceType`)`` 模型來源的類型。 |
| `copy` | `boolean` 若此 Model 是另一個 Model 的副本。若為 true，則 `source_type` 與原始項目相關。 |

### OriginalModelInfo

| JSON 表示法 |
|---|
| ``` { "model": string } ``` |

| 欄位 ||
|---|---|
| `model` | `string` 僅供輸出。此 Model 所複製之 Model 的資源名稱，包含修訂版本。格式： `projects/{project}/locations/{location}/models/{model_id}@{version_id}` |

### BaseModelSource

| JSON 表示法 |
|---|
| ``` { // Union field `source` can be only one of the following: "modelGardenSource": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.ModelGardenSource`) }, "genieSource": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.GenieSource`) } // End of list of possible types for union field `source`. } ``` |

| 欄位 ||
|---|---|
| Union field `source`. `source` 只能是下列其中之一： ||
| `modelGardenSource` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.ModelGardenSource`)`` Model Garden 模型的來源資訊。 |
| `genieSource` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.GenieSource`)`` Genie 模型基礎模型的相關資訊。 |

### ModelGardenSource

| JSON 表示法 |
|---|
| ``` { "publicModelName": string, "versionId": string, "skipHfModelCache": boolean } ``` |

| 欄位 ||
|---|---|
| `publicModelName` | `string` 必填。Model Garden 來源模型資源名稱。 |
| `versionId` | `string` 選填。Model Garden 來源模型版本 ID。 |
| `skipHfModelCache` | `boolean` 選填。是否避免從 HF 快取提取模型。 |

### GenieSource

| JSON 表示法 |
|---|
| ``` { "baseModelUri": string } ``` |

| 欄位 ||
|---|---|
| `baseModelUri` | `string` 必填。公開基礎模型 URI。 |

### Checkpoint

| JSON 表示法 |
|---|
| ``` { "checkpointId": string, "epoch": string, "step": string } ``` |

| 欄位 ||
|---|---|
| `checkpointId` | `string` 檢查點的 ID。 |
| `epoch` | `string (https://developers.google.com/discovery/v1/type-format format)` 檢查點的 epoch。 |
| `step` | `string (https://developers.google.com/discovery/v1/type-format format)` 檢查點的 step。 |

### FieldMask

| JSON 表示法 |
|---|
| ``` { "paths": [ string ] } ``` |

| 欄位 ||
|---|---|
| `paths[]` | `string` 欄位遮罩路徑的集合。 |

## 輸出結構描述

已訓練的機器學習模型。

### Model

| JSON 表示法 |
|---|
| ``` { "name": string, "versionId": string, "versionAliases": [ string ], "versionCreateTime": string, "versionUpdateTime": string, "displayName": string, "description": string, "versionDescription": string, "defaultCheckpointId": string, "predictSchemata": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.PredictSchemata`) }, "metadataSchemaUri": string, "metadata": value, "supportedExportFormats": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.ExportFormat`) } ], "trainingPipeline": string, "pipelineJob": string, "containerSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.ModelContainerSpec`) }, "artifactUri": string, "supportedDeploymentResourcesTypes": [ enum (`DeploymentResourcesType`) ], "supportedInputStorageFormats": [ string ], "supportedOutputStorageFormats": [ string ], "createTime": string, "updateTime": string, "deployedModels": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.DeployedModelRef`) } ], "explanationSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.ExplanationSpec`) }, "etag": string, "labels": { string: string, ... }, "dataStats": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.DataStats`) }, "encryptionSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.EncryptionSpec`) }, "modelSourceInfo": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.ModelSourceInfo`) }, "originalModelInfo": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.OriginalModelInfo`) }, "metadataArtifact": string, "baseModelSource": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.BaseModelSource`) }, "satisfiesPzs": boolean, "satisfiesPzi": boolean, "checkpoints": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.Checkpoint`) } ] } ``` |

| 欄位 ||
|---|---|
| `name` | `string` 識別碼。Model 的資源名稱。 |
| `versionId` | `string` 僅供輸出。不可變更。模型的版本 ID。當新的模型版本在現有 model id 下上傳或訓練時，會提交新版本。它是以字串表示的自動遞增十進位數字。 |
| `versionAliases[]` | `string` 使用者提供的版本別名，以便可透過別名參照模型版本（即 `projects/{project}/locations/{location}/models/{model_id}@{version_alias}` 而非自動產生的版本 ID（亦即 `projects/{project}/locations/{location}/models/{model_id}@{version_id})`。格式為 \[a-z\]\[a-zA-Z0-9-\]{0,126}\[a-z0-9\] 用於與 version_id 區分。系統會為模型的第一個版本建立預設版本別名，而且一個模型必須恰好有一個預設版本別名。 |
| `versionCreateTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此版本的建立時間戳記。使用 RFC 3339，產生的輸出一律會正規化為 Z，並使用 0、3、6 或 9 位小數。也接受 "Z" 以外的位移。範例： `"2014-10-02T15:01:23Z"`, `"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`. |
| `versionUpdateTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此版本最近更新時的時間戳記。使用 RFC 3339，其中產生的輸出一律會進行 Z 正規化，並使用 0、3、6 或 9 位小數。也接受「Z」以外的時區位移。範例： `"2014-10-02T15:01:23Z"`, `"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`. |
| `displayName` | `string` 必填。Model 的顯示名稱。名稱長度最多可達 128 個字元，且可包含任何 UTF-8 字元。 |
| `description` | `string` 模型的說明。 |
| `versionDescription` | `string` 此版本的說明。 |
| `defaultCheckpointId` | `string` 模型版本的預設檢查點 ID。 |
| `predictSchemata` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.PredictSchemata`)`` 描述 Model 預測與說明之格式的結構定義；這些格式係提供與傳回，經由 `PredictionService.Predict` 與 `PredictionService.Explain`. |
| `metadataSchemaUri` | `string` 不可變更。指向儲存在 Google Cloud Storage 上的 YAML 檔案，該檔案描述 Model 的額外資訊，且為該 Model 專屬。若 Model 沒有任何額外資訊，則未設定。結構定義定義為 OpenAPI 3.0.2 [結構描述物件](https://github.com/OAI/OpenAPI-Specification/blob/main/versions/3.0.2.md#schemaObject)。AutoML Models 一律會由 Agent Platform 填入此欄位；如果不需要其他中繼資料，此欄位會設為空字串。注意：輸出時提供的 URI 將不可變更，且可能與輸入時提供的 URI 不同，包括 URI scheme。輸出 URI 將指向使用者僅具有讀取權限的位置。 |
| `metadata` | ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` 不可變更。Model 的額外資訊；中繼資料的結構定義可於 `metadata_schema`。若 Model 沒有任何其他資訊，則為未設定。 |
| `supportedExportFormats[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.ExportFormat`)`` 僅供輸出。此 Model 可匯出的格式。若為空，則此 Model 無法匯出。 |
| `trainingPipeline` | `string` 僅供輸出。上傳此 Model 的 TrainingPipeline 資源名稱（若有）。 |
| `pipelineJob` | `string` 選填。若模型是由 pipeline job 產生，則會填入此欄位。 |
| `containerSpec` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.ModelContainerSpec`)`` 僅供輸入。部署此 Model 時要使用的容器規格。此規格會在呼叫 `ModelService.UploadModel` 時匯入，其包含的所有二進位檔都會由 Agent Platform 複製並儲存在內部。AutoML Models 不需要此項。 |
| `artifactUri` | `string` 不可變更。內含 Model artifact 及其任何支援檔案的目錄路徑。AutoML 模型不需要。 |
| `supportedDeploymentResourcesTypes[]` | ``enum (`DeploymentResourcesType`)`` 僅供輸出。部署此 Model 時，其預測資源會由下列項目描述 `prediction_resources` 的欄位 `Endpoint.deployed_models` object。因為並非所有 Models 都支援所有資源設定類型，此 Model 支援的設定類型會列於此處。若未列出任何設定類型，則此 Model 無法部署至一個 `Endpoint` 且不支援線上預測（`PredictionService.Predict` 或 `PredictionService.Explain`）。此類 Model 可透過使用一個 `BatchPredictionJob`，若其在各項中至少各有一筆項目 `supported_input_storage_formats` 與 `supported_output_storage_formats`. |
| `supportedInputStorageFormats[]` | `string` 僅供輸出。此 Model 於其中支援的格式 `BatchPredictionJob.input_config`。如果 `PredictSchemata.instance_schema_uri` 存在時，應依該結構描述提供執行個體。可能的格式包括： - `jsonl` JSON Lines 格式，其中每個執行個體皆為單一行。使用 `GcsSource`. - `csv` CSV 格式，其中每個執行個體是單一行以逗號分隔的資料列。檔案中的第一行是標頭，包含以逗號分隔的欄位名稱。使用 `GcsSource`. - `tf-record` TFRecord 格式，其中每個執行個體都是 tfrecord 語法中的單一記錄。使用 `GcsSource`. - `tf-record-gzip` 類似於 `tf-record`，但檔案已使用 gzip 壓縮。使用 `GcsSource`. - `bigquery` 每個執行個體都是 BigQuery 中的單一資料列。使用 `BigQuerySource`. - `file-list` 檔案的每一行是要處理之執行個體的位置，使用 `gcs_source` 的欄位 `InputConfig` 物件。如果此 Model 不支援這些格式中的任何一種，表示它無法搭配 `BatchPredictionJob`。不過，如果它具有 `supported_deployment_resources_types`，它可提供線上預測，藉由使用 `PredictionService.Predict` 或 `PredictionService.Explain`. |
| `supportedOutputStorageFormats[]` | `string` 僅供輸出。此 Model 於其中支援的格式 `BatchPredictionJob.output_config`。如果兩者都 `PredictSchemata.instance_schema_uri` 與 `PredictSchemata.prediction_schema_uri` 存在，預測會連同其執行個體一併傳回。換句話說，預測會先包含原始執行個體資料，接著是實際的預測內容（依結構描述）。可能的格式如下：- `jsonl` JSON Lines 格式，其中每個預測皆為單一行。使用 `GcsDestination`. - `csv` CSV 格式，其中每個預測是單一行以逗號分隔的資料列。檔案中的第一行是標頭，包含以逗號分隔的欄位名稱。使用 `GcsDestination`. - `bigquery` 每個預測是 BigQuery 資料表中的單一資料列，會使用 `BigQueryDestination` 。如果此 Model 不支援這些格式中的任何一種，表示它無法搭配 `BatchPredictionJob`。不過，如果它具有 `supported_deployment_resources_types`，它可提供線上預測，藉由使用 `PredictionService.Predict` 或 `PredictionService.Explain`. |
| `createTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 Model 上傳至 Agent Platform 時的時間戳記。使用 RFC 3339；其中產生的輸出一律會進行 Z 正規化，並使用 0、3、6 或 9 位小數。也接受 "Z" 以外的時區位移。範例： `"2014-10-02T15:01:23Z"`, `"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`. |
| `updateTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 Model 最近更新時的時間戳記。使用 RFC 3339，其中產生的輸出一律會進行 Z 正規化，並使用 0、3、6 或 9 位小數。也接受「Z」以外的時區位移。範例： `"2014-10-02T15:01:23Z"`, `"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`. |
| `deployedModels[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.DeployedModelRef`)`` 僅供輸出。指向從此 Model 建立的 DeployedModels 的指標。請注意，Model 可能已部署到不同 Locations 中的 Endpoints。 |
| `explanationSpec` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.ExplanationSpec`)`` 此 Model 的預設說明規格。此 Model 可用於 `requesting explanation` 在被 `deployed` 若已填入。Model 可用於 `batch explanation` 若已填入。explanation_spec 的所有欄位可由 `explanation_spec` 的 `DeployModelRequest.deployed_model`，或 `explanation_spec` 的 `BatchPredictionJob`。若未為此 Model 設定預設的解釋規格，此 Model 仍可用於 `requesting explanation` 透過設定 `explanation_spec` 的 `DeployModelRequest.deployed_model` 以及用於 `batch explanation` 透過設定 `explanation_spec` 的 `BatchPredictionJob`. |
| `etag` | `string` 用於執行一致的讀取-修改-寫入更新。如果未設定，將進行盲目「覆寫」更新。 |
| `labels` | `map (key: string, value: string)` 用來整理 Model 的使用者定義中繼資料標籤。標籤鍵與值長度不得超過 64 個字元（Unicode 碼點），只能包含小寫字母、數字字元、底線和連字號。允許使用國際字元。請參閱 <https://goo.gl/xmQnxf> 如需標籤的更多資訊與範例。包含清單的物件 `"key": value` 配對。範例： `{ "name": "wrench", "mass": "1.3kg", "count": "3" }`. |
| `dataStats` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.DataStats`)`` 用於訓練或評估 Model 的資料統計資料。僅在 Model 由 TrainingPipeline 搭配 `data_input_config`. |
| `encryptionSpec` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.EncryptionSpec`)`` Model 的客戶管理加密金鑰規格。若設定，此 Model 及其所有子資源將由此外金鑰保護。 |
| `modelSourceInfo` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.ModelSourceInfo`)`` 僅供輸出。模型的來源。可以是 AutoML 訓練管道、自訂訓練管道、BigQuery ML，或是從 Genie 或 Model Garden 儲存並微調。 |
| `originalModelInfo` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.OriginalModelInfo`)`` 僅供輸出。如果此 Model 是另一個 Model 的副本，這裡包含有關原始 Model 的資訊。 |
| `metadataArtifact` | `string` 僅供輸出。建立 Model 時在 MetadataStore 中建立的 Artifact 資源名稱。Artifact 資源名稱的模式為 `projects/{project}/locations/{location}/metadataStores/{metadata_store}/artifacts/{artifact}`. |
| `baseModelSource` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.BaseModelSource`)`` 選填。用於指定基礎模型來源的使用者輸入欄位。目前僅支援指定 Model Garden 模型與 Genie 模型。 |
| `satisfiesPzs` | `boolean` 僅供輸出。保留供日後使用。 |
| `satisfiesPzi` | `boolean` 僅供輸出。保留供日後使用。 |
| `checkpoints[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.Checkpoint`)`` 選填。僅供輸出。模型的檢查點。 |

### Timestamp

| JSON 表示法 |
|---|
| ``` { "seconds": string, "nanos": integer } ``` |

| 欄位 ||
|---|---|
| `seconds` | `string (https://developers.google.com/discovery/v1/type-format format)` 代表自 Unix 紀元 1970-01-01T00:00:00Z 起算的 UTC 時間秒數。必須介於 -62135596800 與 253402300799 之間（含兩端，相當於 0001-01-01T00:00:00Z 至 9999-12-31T23:59:59Z）。 |
| `nanos` | `integer` 以奈秒解析度表示的秒數非負小數部分。此欄位是持續時間的奈秒部分，而非秒數的替代值。帶有小數的負秒數值，其 nanos 值仍須為非負數，且以時間向前的方向計數。必須介於 0 與 999,999,999 之間（含兩端）。 |

### PredictSchemata

| JSON 表示法 |
|---|
| ``` { "instanceSchemaUri": string, "parametersSchemaUri": string, "predictionSchemaUri": string } ``` |

| 欄位 ||
|---|---|
| `instanceSchemaUri` | `string` 不可變更。指向儲存在 Google Cloud Storage 上、描述單一執行個體格式的 YAML 檔案，這些執行個體用於 `PredictRequest.instances`, `ExplainRequest.instances` 與 `BatchPredictionJob.input_config`. 結構定義為 OpenAPI 3.0.2 [結構描述物件](https://github.com/OAI/OpenAPI-Specification/blob/main/versions/3.0.2.md#schemaObject)。AutoML Models 一律由 Agent Platform 填入此欄位。注意：輸出時提供的 URI 將不可變更，且可能與輸入時提供的 URI 不同，包括 URI 配置。輸出 URI 將指向使用者僅具有讀取權限的位置。 |
| `parametersSchemaUri` | `string` 不可變更。指向儲存在 Google Cloud Storage 上的 YAML 檔案，該檔案描述預測與解釋的參數，透過 `PredictRequest.parameters`, `ExplainRequest.parameters` 與 `BatchPredictionJob.model_parameters`. 結構定義為 OpenAPI 3.0.2 [結構描述物件](https://github.com/OAI/OpenAPI-Specification/blob/main/versions/3.0.2.md#schemaObject). AutoML Models 的此欄位一律由 Agent Platform 填入；若不支援任何參數，則會將其設為空字串。注意：輸出時提供的 URI 將不可變更，且可能與輸入時提供的 URI 不同（包括 URI scheme）。輸出 URI 將指向使用者僅具有讀取權限的位置。 |
| `predictionSchemaUri` | `string` 不可變更。指向儲存在 Google Cloud Storage 上的 YAML 檔案，該檔案說明此 Model 所產生之單一預測的格式，這些預測會透過 `PredictResponse.predictions`, `ExplainResponse.explanations`，和 `BatchPredictionJob.output_config`. 結構定義為 OpenAPI 3.0.2 [結構描述物件](https://github.com/OAI/OpenAPI-Specification/blob/main/versions/3.0.2.md#schemaObject)。AutoML Models 一律由 Agent Platform 填入此欄位。注意：輸出時提供的 URI 將不可變更，且可能與輸入時提供的 URI 不同，包括 URI 配置。輸出 URI 將指向使用者僅具有讀取權限的位置。 |

### Value

| JSON 表示法 |
|---|
| ``` { // Union field `kind` can be only one of the following: "nullValue": null, "numberValue": number, "stringValue": string, "boolValue": boolean, "structValue": { object }, "listValue": array // End of list of possible types for union field `kind`. } ``` |

| 欄位 ||
|---|---|
| Union field `kind`。值的種類。 `kind` 只能是下列其中之一： ||
| `nullValue` | `null` 代表 JSON `null`。 |
| `numberValue` | `number` 代表 JSON 數字。不得為 `NaN`, `Infinity` 或 `-Infinity`，因為 JSON 不支援這些項目。這也無法表示大型 Int64 值，因為 JSON 格式的數字類型通常不支援這些值。 |
| `stringValue` | `string` 代表 JSON 字串。 |
| `boolValue` | `boolean` 代表 JSON 布林值（JSON 中的 `true` 或 `false` 字面值）。 |
| `structValue` | ``object (`https://protobuf.dev/reference/protobuf/google.protobuf#struct` format)`` 代表 JSON 物件。 |
| `listValue` | ``array (`https://protobuf.dev/reference/protobuf/google.protobuf#list-value` format)`` 代表 JSON 陣列。 |

### Struct

| JSON 表示法 |
|---|
| ``` { "fields": { string: value, ... } } ``` |

| 欄位 ||
|---|---|
| `fields` | ``map (key: string, value: value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format))`` 動態類型值的無序對應表。包含 `"key": value` 配對清單的物件。範例：`{ "name": "wrench", "mass": "1.3kg", "count": "3" }`。 |

### FieldsEntry

| JSON 表示法 |
|---|
| ``` { "key": string, "value": value } ``` |

| 欄位 ||
|---|---|
| `key` | `string` |
| `value` | ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` |

### ListValue

| JSON 表示法 |
|---|
| ``` { "values": [ value ] } ``` |

| 欄位 ||
|---|---|
| `values[]` | ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` 動態型別值的重複欄位。 |

### ExportFormat

| JSON 表示法 |
|---|
| ``` { "id": string, "exportableContents": [ enum (`ExportableContent`) ] } ``` |

| 欄位 ||
|---|---|
| `id` | `string` 僅供輸出。匯出格式的 ID。可能的格式 ID 如下：- `tflite` 用於 Android 行動裝置。 - `edgetpu-tflite` 用於 [Edge TPU](https://cloud.google.com/edge-tpu/) 裝置。 - `tf-saved-model` SavedModel 格式的 tensorflow 模型。- `tf-js` A [TensorFlow.js](https://www.tensorflow.org/js) 可在瀏覽器及 Node.js 中使用 JavaScript 的模型。- `core-ml` 用於 iOS 行動裝置。 - `custom-trained` 由自訂程式碼上傳或訓練的 Model。 - `genie` 已微調的 Model Garden 模型。 |
| `exportableContents[]` | ``enum (`ExportableContent`)`` 僅供輸出。此 Model 可匯出的內容。 |

### ModelContainerSpec

| JSON 表示法 |
|---|
| ``` { "imageUri": string, "command": [ string ], "args": [ string ], "env": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.EnvVar`) } ], "ports": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.Port`) } ], "predictRoute": string, "healthRoute": string, "invokeRoutePrefix": string, "grpcPorts": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.Port`) } ], "deploymentTimeout": string, "sharedMemorySizeMb": string, "startupProbe": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.Probe`) }, "healthProbe": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.Probe`) }, "livenessProbe": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.Probe`) } } ``` |

| 欄位 ||
|---|---|
| `imageUri` | `string` 必填。不可變更。做為提供預測服務之自訂容器所用的 Docker 映像檔 URI。此 URI 必須識別 Artifact Registry 中的映像檔。進一步瞭解 [容器發布需求](https://cloud.google.com/vertex-ai/docs/predictions/custom-container-requirements#publishing)，包括 Agent Platform Service Agent 的權限需求。容器映像會於 `ModelService.UploadModel`，儲存在內部，且之後不會使用此原始路徑。若要瞭解 Docker 映像檔本身的需求，請參閱 [自訂容器需求](https://cloud.google.com/vertex-ai/docs/predictions/custom-container-requirements#)。您可以使用 URI 指向 Agent Platform 的其中一個 [用於預測的預先建構容器映像](https://cloud.google.com/vertex-ai/docs/predictions/pre-built-containers) 在此欄位中。 |
| `command[]` | `string` 不可變更。指定容器啟動時執行的指令。這會覆寫容器的 [ENTRYPOINT](https://docs.docker.com/engine/reference/builder/#entrypoint)。將此欄位指定為可執行檔與引數的陣列，類似於 Docker `ENTRYPOINT`的「exec」形式，而非其「shell」形式。若未指定此欄位，則容器的 `ENTRYPOINT` 執行，並搭配 `args` 欄位或容器的 [`CMD`](https://docs.docker.com/engine/reference/builder/#cmd)，若任一者存在。若未指定此欄位，且容器沒有 `ENTRYPOINT`，然後參閱 Docker 說明文件中有關 [`CMD` 與 `ENTRYPOINT` 如何互動](https://docs.docker.com/engine/reference/builder/#understand-how-cmd-and-entrypoint-interact)。若您指定此欄位，則您也可以指定 `args` 欄位可用於為此指令提供其他引數。然而，若指定此欄位，則容器的 `CMD` 會被忽略。請參閱 [關於 `command` 與 `args` 欄位如何與容器的 `ENTRYPOINT` 和 `CMD` 互動的 Kubernetes 文件](https://kubernetes.io/docs/tasks/inject-data-application/define-command-argument-container/#notes)。在此欄位中，您可以參照 [由 Agent Platform 設定的環境變數](https://cloud.google.com/vertex-ai/docs/predictions/custom-container-requirements#aip-variables) 以及在該處設定的環境變數 `env` 欄位。您無法參照在 Docker 映像檔中設定的環境變數。若要展開環境變數，請使用下列語法參照它們： `$(VARIABLE_NAME)` 請注意，這與 Bash 變數展開不同，後者不使用括號。如果無法解析變數，輸入字串中的參照會原樣使用。若要避免變數展開，您可以使用下列方式逸出此語法： `$$`；例如： `$$(VARIABLE_NAME)` 此欄位對應於 `command` Kubernetes 容器的欄位 [v1 核心 API](https://kubernetes.io/docs/reference/generated/kubernetes-api/v1.23/#container-v1-core). |
| `args[]` | `string` 不可變更。指定容器啟動時所執行命令的引數。這會覆寫容器的 [`CMD`](https://docs.docker.com/engine/reference/builder/#cmd)。將此欄位指定為可執行檔與引數的陣列，類似於 Docker `CMD` 的「預設參數」形式。若未指定此欄位，但有指定 `command` 欄位，則執行 `command` 欄位中的指令，且不帶任何其他引數。請參閱[關於 `command` 與 `args` 欄位如何與容器的 `ENTRYPOINT` 和 `CMD` 互動的 Kubernetes 文件](https://kubernetes.io/docs/tasks/inject-data-application/define-command-argument-container/#notes)。若未指定此欄位，且未指定 `command` 欄位，則容器的 [`ENTRYPOINT`](https://docs.docker.com/engine/reference/builder/#cmd) 與 `CMD` 會根據其預設行為決定執行哪些內容。請參閱 Docker 文件中有關 [`CMD` 與 `ENTRYPOINT` 如何互動](https://docs.docker.com/engine/reference/builder/#understand-how-cmd-and-entrypoint-interact)的說明。在此欄位中，您可以參照[由 Agent Platform 設定的環境變數](https://cloud.google.com/vertex-ai/docs/predictions/custom-container-requirements#aip-variables)，以及在 `env` 欄位中設定的環境變數。您無法參照在 Docker 映像檔中設定的環境變數。若要展開環境變數，請使用下列語法參照它們：`$(VARIABLE_NAME)`。請注意，這與 Bash 變數展開不同，後者不使用括號。如果無法解析變數，輸入字串中的參照會原樣使用。若要避免變數展開，您可以使用下列方式逸出此語法：`$$`；例如：`$$(VARIABLE_NAME)`。此欄位對應於 Kubernetes Containers [v1 核心 API](https://kubernetes.io/docs/reference/generated/kubernetes-api/v1.23/#container-v1-core) 的 `args` 欄位。 |
| `env[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.EnvVar`)`` 不可變更。要在容器中設定的環境變數清單。容器開始執行後，容器中執行的程式碼可以讀取這些環境變數。此外， `command` 與 `args` 欄位可參照這些變數。此清單中較後面的項目也可以參照較前面的項目。例如，下列範例會設定變數 `VAR_2` 使其值為 `foo bar`： [ { "name": "VAR_1", "value": "foo" }, { "name": "VAR_2", "value": "$(VAR_1) bar" } ] 如果您調換範例中變數的順序，則不會發生展開。此欄位對應至 `env` Kubernetes 容器的欄位 [v1 核心 API](https://kubernetes.io/docs/reference/generated/kubernetes-api/v1.23/#container-v1-core). |
| `ports[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.Port`)`` 不可變更。要從容器公開的連接埠清單。Agent Platform 會將收到的任何預測請求傳送到此清單中的第一個連接埠。Agent Platform 也會傳送 [存活與健康檢查](https://cloud.google.com/vertex-ai/docs/predictions/custom-container-requirements#liveness) 到此連接埠。如果您未指定此欄位，則預設為下列值： [ { "containerPort": 8080 } ] Agent Platform 不會使用所列第一個以外的連接埠。此欄位對應至 `ports` Kubernetes 容器的欄位 [v1 核心 API](https://kubernetes.io/docs/reference/generated/kubernetes-api/v1.23/#container-v1-core). |
| `predictRoute` | `string` 不可變更。容器上用來傳送預測請求的 HTTP 路徑。Agent Platform 會轉送使用 `projects.locations.endpoints.predict` 至此路徑（位於容器的 IP 位址與連接埠上）。Agent Platform 接著會在 API 回應中傳回容器的回應。例如，如果您將此欄位設為 `/foo`，則當 Agent Platform 收到預測請求時，會將請求主體透過 POST 請求轉送至 `/foo` 此項的第一個值所指定之容器連接埠上的路徑 `ModelContainerSpec`'s `ports` 欄位。若您未指定此欄位，其會預設為下列值，當您 `deploy this Model to an Endpoint`: `/v1/endpoints/ENDPOINT/deployedModels/DEPLOYED_MODEL:predict` 此值中的預留位置會依下列方式取代： - <var translate="no">ENDPOINT</var>：最後一個區段（接在 `endpoints/`)的 Endpoint.name\]\[\] 已部署此 Model 之端點的欄位。（Agent Platform 會將此值提供給您的容器程式碼作為 [`AIP_ENDPOINT_ID` 環境變數](https://cloud.google.com/vertex-ai/docs/predictions/custom-container-requirements#aip-variables)。） - <var translate="no">DEPLOYED_MODEL</var>： `DeployedModel.id` 的 `DeployedModel`。（Agent Platform 會讓您的容器程式碼取得此值，作為 [`AIP_DEPLOYED_MODEL_ID` 環境變數](https://cloud.google.com/vertex-ai/docs/predictions/custom-container-requirements#aip-variables).) |
| `healthRoute` | `string` 不可變更。容器上用來傳送健康狀態檢查的 HTTP 路徑。Agent Platform 會間歇性地將 GET 請求傳送至容器 IP 位址與連接埠上的此路徑，以檢查容器是否健康。進一步瞭解 [健康檢查](https://cloud.google.com/vertex-ai/docs/predictions/custom-container-requirements#health)。例如，若您將此欄位設為 `/bar`，則 Agent Platform 會間歇性地傳送 GET 請求至 `/bar` 此項的第一個值所指定之容器連接埠上的路徑 `ModelContainerSpec`'s `ports` 欄位。若您未指定此欄位，其會預設為下列值，當您 `deploy this Model to an Endpoint`: `/v1/endpoints/ENDPOINT/deployedModels/DEPLOYED_MODEL:predict` 此值中的預留位置會依下列方式取代： - <var translate="no">ENDPOINT</var>：最後一個區段（接在 `endpoints/`)的 Endpoint.name\]\[\] 已部署此 Model 之端點的欄位。（Agent Platform 會將此值提供給您的容器程式碼作為 [`AIP_ENDPOINT_ID` 環境變數](https://cloud.google.com/vertex-ai/docs/predictions/custom-container-requirements#aip-variables)。） - <var translate="no">DEPLOYED_MODEL</var>： `DeployedModel.id` 的 `DeployedModel`。（Agent Platform 會讓您的容器程式碼取得此值，作為 [`AIP_DEPLOYED_MODEL_ID` 環境變數](https://cloud.google.com/vertex-ai/docs/predictions/custom-container-requirements#aip-variables).) |
| `invokeRoutePrefix` | `string` 不可變更。自訂容器的 invoke 路由前置字元。「/\*」目前是唯一支援的值。設定此欄位後，此模型上的任何非根路由都可透過 invoke HTTP 呼叫存取，例如：「/invoke/foo/bar」，但是 \[PredictionService.Invoke\] 尚未支援 RPC。只能是其中一個 `predict_route` 或 `invoke_route_prefix` 可以設定，且我們預設使用 `predict_route` 如果未設定此欄位。若已設定此欄位，Model 只能部署至專用端點。 |
| `grpcPorts[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.Port`)`` 不可變更。要從容器公開的連接埠清單。Agent Platform 會將其接收到的 gRPC 預測請求傳送至本清單的第一個連接埠。Agent Platform 也會將存活與健康檢查傳送至這個連接埠。若未指定此欄位，對容器的 gRPC 請求將停用。Agent Platform 不會使用所列第一個以外的連接埠。此欄位對應於 `ports` Kubernetes Containers v1 core API 的欄位。 |
| `deploymentTimeout` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#duration` format)`` 不可變更。部署逾時。部署逾時的上限為 2 小時。持續時間以秒為單位，最多可包含九位小數，結尾為 '`s`」。範例： `"3.5s"`. |
| `sharedMemorySizeMb` | `string (https://developers.google.com/discovery/v1/type-format format)` 不可變更。要保留作為模型共用記憶體的 VM 記憶體數量，以 MB 為單位。 |
| `startupProbe` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.Probe`)`` 不可變更。Kubernetes 啟動探測的規格。 |
| `healthProbe` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.Probe`)`` 不可變更。Kubernetes 就緒探針的規格。 |
| `livenessProbe` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.Probe`)`` 不可變更。Kubernetes 存活探針的規格。 |

### EnvVar

| JSON 表示法 |
|---|
| ``` { "name": string, "value": string } ``` |

| 欄位 ||
|---|---|
| `name` | `string` 必填。環境變數的名稱。必須是有效的 C 識別碼。 |
| `value` | `string` 必填。參照 $(VAR_NAME) 的變數會使用容器中先前定義的環境變數，以及任何服務環境變數進行展開。如果無法解析變數，輸入字串中的參照將維持不變。$(VAR_NAME) 語法可以使用雙 $$ 逸出，例如：$$(VAR_NAME)。逸出的參照一律不會展開，無論變數是否存在。 |

### Port

| JSON 表示法 |
|---|
| ``` { "containerPort": integer } ``` |

| 欄位 ||
|---|---|
| `containerPort` | `integer` 要在 Pod 的 IP 位址上公開的埠號。必須是有效的埠號，介於 1 到 65535（含）之間。 |

### Duration

| JSON 表示法 |
|---|
| ``` { "seconds": string, "nanos": integer } ``` |

| 欄位 ||
|---|---|
| `seconds` | `string (https://developers.google.com/discovery/v1/type-format format)` 時間跨度的帶正負號秒數。必須介於 -315,576,000,000 至 +315,576,000,000 之間（含兩端）。注意：這些界限是依下列方式計算：60 sec/min \* 60 min/hr \* 24 hr/day \* 365.25 days/year \* 10000 years |
| `nanos` | `integer` 時間跨度以奈秒解析度表示的帶正負號秒數小數部分。小於一秒的持續時間以 0 的 `seconds` 欄位與正數或負數的 `nanos` 欄位表示。持續時間為一秒或以上時，`nanos` 欄位的非零值必須與 `seconds` 欄位同號。必須介於 -999,999,999 至 +999,999,999 之間（含兩端）。 |

### Probe

| JSON 表示法 |
|---|
| ``` { "periodSeconds": integer, "timeoutSeconds": integer, "failureThreshold": integer, "successThreshold": integer, "initialDelaySeconds": integer, // Union field `probe_type` can be only one of the following: "exec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.ExecAction`) }, "httpGet": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.HttpGetAction`) }, "grpc": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.GrpcAction`) }, "tcpSocket": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.TcpSocketAction`) } // End of list of possible types for union field `probe_type`. } ``` |

| 欄位 ||
|---|---|
| `periodSeconds` | `integer` 執行探測的頻率（秒）。預設為 10 秒。最小值為 1。必須小於 timeout_seconds。對應至 Kubernetes 探測引數 'periodSeconds'。 |
| `timeoutSeconds` | `integer` 探測逾時後的秒數。預設為 1 秒。最小值為 1。必須大於或等於 period_seconds。對應至 Kubernetes 探測引數「timeoutSeconds」。 |
| `failureThreshold` | `integer` 探測被視為失敗前的連續失敗次數。預設為 3。最小值為 1。對應至 Kubernetes 探測引數 'failureThreshold'。 |
| `successThreshold` | `integer` 探測被視為成功前的連續成功次數。預設為 1。最小值為 1。對應至 Kubernetes 探測引數 'successThreshold'。 |
| `initialDelaySeconds` | `integer` 啟動探測前要等待的秒數。預設為 0。最小值為 0。對應至 Kubernetes 探測引數 'initialDelaySeconds'。 |
| Union field `probe_type`. `probe_type` 只能是下列其中之一： ||
| `exec` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.ExecAction`)`` ExecAction 會透過執行命令來探查容器的健康狀態。 |
| `httpGet` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.HttpGetAction`)`` HttpGetAction 會透過傳送 HTTP GET 請求來探查容器的健康狀態。 |
| `grpc` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.GrpcAction`)`` GrpcAction 會傳送 gRPC 請求來探查容器的健康狀態。 |
| `tcpSocket` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.TcpSocketAction`)`` TcpSocketAction 會透過開啟 TCP socket 連線來探查容器的健康狀態。 |

### ExecAction

| JSON 表示法 |
|---|
| ``` { "command": [ string ] } ``` |

| 欄位 ||
|---|---|
| `command[]` | `string` 要在容器內執行的命令列，該命令的工作目錄是容器檔案系統中的 root（'/'）。此命令會直接以 exec 執行，不會在 shell 內執行，因此傳統 shell 指令（'\|' 等）無法運作。若要使用 shell，必須明確呼叫該 shell。結束狀態為 0 會視為存活／健康，非零則視為不健康。 |

### HttpGetAction

| JSON 表示法 |
|---|
| ``` { "path": string, "port": integer, "host": string, "scheme": string, "httpHeaders": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.HttpHeader`) } ] } ``` |

| 欄位 ||
|---|---|
| `path` | `string` 在 HTTP 伺服器上存取的路徑。 |
| `port` | `integer` 容器上要存取的連接埠號碼。號碼必須介於 1 到 65535 的範圍內。 |
| `host` | `string` 要連線的主機名稱，預設為模型服務容器的 IP。您可能想要改為在 httpHeaders 中設定「Host」。 |
| `scheme` | `string` 用於連線至主機的配置。預設為 HTTP。可接受的值為「HTTP」或「HTTPS」。 |
| `httpHeaders[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.HttpHeader`)`` 要在請求中設定的自訂標頭。HTTP 允許重複的標頭。 |

### HttpHeader

| JSON 表示法 |
|---|
| ``` { "name": string, "value": string } ``` |

| 欄位 ||
|---|---|
| `name` | `string` 標頭欄位名稱。此名稱在輸出時會經過正規化，因此大小寫變體名稱會視為相同的標頭。 |
| `value` | `string` 標頭欄位值 |

### GrpcAction

| JSON 表示法 |
|---|
| ``` { "port": integer, "service": string } ``` |

| 欄位 ||
|---|---|
| `port` | `integer` gRPC 服務的埠號。數字必須介於 1 到 65535 的範圍內。 |
| `service` | `string` Service 是要放入 gRPC HealthCheckRequest 中的服務名稱。請參閱 <https://github.com/grpc/grpc/blob/master/doc/health-checking.md>。若未指定此項，預設行為由 gRPC 定義。 |

### TcpSocketAction

| JSON 表示法 |
|---|
| ``` { "port": integer, "host": string } ``` |

| 欄位 ||
|---|---|
| `port` | `integer` 容器上要存取的連接埠號碼。號碼必須介於 1 到 65535 的範圍內。 |
| `host` | `string` 選填：要連線的主機名稱，預設為模型服務容器的 IP。 |

### DeployedModelRef

| JSON 表示法 |
|---|
| ``` { "endpoint": string, "deployedModelId": string, "checkpointId": string } ``` |

| 欄位 ||
|---|---|
| `endpoint` | `string` 不可變更。Endpoint 的資源名稱。 |
| `deployedModelId` | `string` 不可變更。上述 Endpoint 中 DeployedModel 的 ID。 |
| `checkpointId` | `string` 不可變更。部署於 DeployedModel 中的 Checkpoint 的 ID。 |

### ExplanationSpec

| JSON 表示法 |
|---|
| ``` { "parameters": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.ExplanationParameters`) }, "metadata": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.ExplanationMetadata`) } } ``` |

| 欄位 ||
|---|---|
| `parameters` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.ExplanationParameters`)`` 必填。設定解釋模型預測方式的參數。 |
| `metadata` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.ExplanationMetadata`)`` 選填。描述模型輸入與輸出以供解釋的中繼資料。 |

### ExplanationParameters

| JSON 表示法 |
|---|
| ``` { "topK": integer, "outputIndices": array, // Union field `method` can be only one of the following: "sampledShapleyAttribution": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.SampledShapleyAttribution`) }, "integratedGradientsAttribution": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.IntegratedGradientsAttribution`) }, "xraiAttribution": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.XraiAttribution`) }, "examples": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.Examples`) } // End of list of possible types for union field `method`. } ``` |

| 欄位 ||
|---|---|
| `topK` | `integer` 如果填入，系統會傳回輸出中前 K 個索引的歸因（預設為 1）。僅適用於預測多個輸出的模型（例如多類別模型）。如果設為 -1，系統會傳回所有輸出的解釋。 |
| `outputIndices` | ``array (`https://protobuf.dev/reference/protobuf/google.protobuf#list-value` format)`` 如果填入，僅傳回 `output_index` 包含在 output_indices 中的歸因。必須是整數的 ndarray，且形狀與所解釋的輸出相同。如果未填入，系統會傳回輸出中 `top_k` 個索引的歸因。如果 top_k 和 output_indices 皆未填入，系統會傳回輸出的 argmax 索引。僅適用於預測多個輸出的模型（例如預測多個類別的多類別模型）。 |
| Union field `method`. `method` 只能是下列其中之一： ||
| `sampledShapleyAttribution` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.SampledShapleyAttribution`)`` 一種歸因方法，可近似計算對預測標籤有貢獻之特徵的 Shapley 值。系統會使用取樣策略來近似該值，而不是考量特徵的所有子集。如要瞭解模型詳細資料，請參閱這篇論文：<https://arxiv.org/abs/1306.4265>。 |
| `integratedGradientsAttribution` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.IntegratedGradientsAttribution`)`` 一種歸因方法，可計算 Aumann-Shapley 值，並利用模型完全可微分的結構。如要進一步瞭解，請參閱這篇論文：<https://arxiv.org/abs/1703.01365> |
| `xraiAttribution` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.XraiAttribution`)`` 一種歸因方法，可將 Integrated Gradients 歸因重新分配至分割區域，並利用模型完全可微分的結構。如要進一步瞭解，請參閱這篇論文：<https://arxiv.org/abs/1906.02825> XRAI 目前在自然圖片（例如房屋或動物的照片）上的表現較佳。如果圖片是在人工環境（例如實驗室或製造產線）中拍攝，或來自診斷設備（例如 X 光或品質控管攝影機），請改用 Integrated Gradients。 |
| `examples` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.Examples`)`` 範例式解釋，會傳回提供的資料集中最近的鄰近項目。 |

### SampledShapleyAttribution

| JSON 表示法 |
|---|
| ``` { "pathCount": integer } ``` |

| 欄位 ||
|---|---|
| `pathCount` | `integer` 必填。在近似 Shapley 值時，要考量的特徵排列數量。其值的有效範圍為 \[1, 50\]（包含兩端）。 |

### IntegratedGradientsAttribution

| JSON 表示法 |
|---|
| ``` { "stepCount": integer, "smoothGradConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.SmoothGradConfig`) }, "blurBaselineConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.BlurBaselineConfig`) } } ``` |

| 欄位 ||
|---|---|
| `stepCount` | `integer` 必填。近似路徑積分的步驟數。建議從 50 開始，並逐漸增加，直到 sum to diff 屬性落在期望的誤差範圍內。其值的有效範圍為 \[1, 100\]（包含兩端）。 |
| `smoothGradConfig` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.SmoothGradConfig`)`` SmoothGrad 梯度近似的設定。啟用後，系統會透過平均輸入附近雜訊樣本的梯度來近似梯度。加入雜訊有助於改善計算出的梯度。如要進一步瞭解，請參閱這篇論文：<https://arxiv.org/pdf/1706.03825.pdf> |
| `blurBaselineConfig` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.BlurBaselineConfig`)`` 使用模糊基準線的 IG 設定。啟用後，系統會建立一條從最大程度模糊的圖片到輸入圖片的線性路徑。使用模糊基準線而非零值（黑色圖片）的動機，源自此處說明的 BlurIG 方法：<https://arxiv.org/abs/2004.03383> |

### SmoothGradConfig

| JSON 表示法 |
|---|
| ``` { "noisySampleCount": integer, // Union field `GradientNoiseSigma` can be only one of the following: "noiseSigma": number, "featureNoiseSigma": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.FeatureNoiseSigma`) } // End of list of possible types for union field `GradientNoiseSigma`. } ``` |

| 欄位 ||
|---|---|
| `noisySampleCount` | `integer` 要用於近似的梯度樣本數量。此數字越大，梯度越準確，但執行階段複雜度也會以此倍數增加。其值的有效範圍為 \[1, 50\]。預設值為 3。 |
| Union field `GradientNoiseSigma`。代表高斯核的標準差，此標準差將用於在計算梯度之前對插值輸入加入雜訊。 `GradientNoiseSigma` 只能是下列其中之一： ||
| `noiseSigma` | `number` 這是單一浮點值，會用於為所有特徵加入雜訊。當所有特徵都已正規化為具有相同分佈時，請使用此欄位：縮放至範圍 \[0, 1\]、\[-1, 1\] 或 z-score（特徵正規化為 0 平均值和 1 變異數）。如要進一步瞭解，請參閱[正規化](https://developers.google.com/machine-learning/data-prep/transform/normalization)。為了獲得最佳結果，建議值約為輸入特徵標準差的 10% - 20%。請參閱 SmoothGrad 論文第 3.2 節：<https://arxiv.org/pdf/1706.03825.pdf>。預設值為 0.1。如果每個特徵的分佈不同，請改為為每個特徵設定 `feature_noise_sigma`。 |
| `featureNoiseSigma` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.FeatureNoiseSigma`)`` 這與 `noise_sigma` 類似，但提供更大的彈性。可以為每個特徵提供不同的雜訊 sigma，這在各特徵分佈不同時很有用。未設定的特徵不會加入雜訊。如果未設定此欄位，`noise_sigma` 會套用至所有特徵。 |

### FeatureNoiseSigma

| JSON 表示法 |
|---|
| ``` { "noiseSigma": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.NoiseSigmaForFeature`) } ] } ``` |

| 欄位 ||
|---|---|
| `noiseSigma[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.NoiseSigmaForFeature`)`` 每個特徵的雜訊 sigma。未設定的特徵不會加入雜訊。 |

### NoiseSigmaForFeature

| JSON 表示法 |
|---|
| ``` { "name": string, "sigma": number } ``` |

| 欄位 ||
|---|---|
| `name` | `string` 提供雜訊 sigma 之輸入特徵的名稱。這些特徵定義於 `explanation metadata inputs` 中。 |
| `sigma` | `number` 這表示高斯核心的標準差，此核心會在計算梯度之前，用於對特徵加入雜訊。與 `noise_sigma` 類似，但表示加入目前特徵的雜訊。預設值為 0.1。 |

### BlurBaselineConfig

| JSON 表示法 |
|---|
| ``` { "maxBlurSigma": number } ``` |

| 欄位 ||
|---|---|
| `maxBlurSigma` | `number` 模糊基準線的模糊核心標準差。高度與寬度維度使用相同的模糊參數。如果未設定，方法預設使用零值（圖片為黑色）基準線。 |

### XraiAttribution

| JSON 表示法 |
|---|
| ``` { "stepCount": integer, "smoothGradConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.SmoothGradConfig`) }, "blurBaselineConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.BlurBaselineConfig`) } } ``` |

| 欄位 ||
|---|---|
| `stepCount` | `integer` 必填。近似路徑積分的步驟數。建議從 50 開始，並逐漸增加，直到 sum to diff 屬性在期望的誤差範圍內。其值的有效範圍為 \[1, 100\]（包含兩端）。 |
| `smoothGradConfig` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.SmoothGradConfig`)`` SmoothGrad 梯度近似的設定。啟用後，系統會透過平均輸入附近雜訊樣本的梯度來近似梯度。加入雜訊有助於改善計算出的梯度。如要進一步瞭解，請參閱這篇論文：<https://arxiv.org/pdf/1706.03825.pdf> |
| `blurBaselineConfig` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.BlurBaselineConfig`)`` XRAI 模糊基準線的設定。啟用後，系統會建立一條從最大程度模糊的圖片到輸入圖片的線性路徑。使用模糊基準線而非零值（黑色圖片）的動機，源自此處說明的 BlurIG 方法：<https://arxiv.org/abs/2004.03383> |

### Examples

| JSON 表示法 |
|---|
| ``` { "neighborCount": integer, // Union field `source` can be only one of the following: "exampleGcsSource": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.ExampleGcsSource`) } // End of list of possible types for union field `source`. // Union field `config` can be only one of the following: "nearestNeighborSearchConfig": value, "presets": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.Presets`) } // End of list of possible types for union field `config`. } ``` |

| 欄位 ||
|---|---|
| `neighborCount` | `integer` 查詢範例時要傳回的鄰近項目數量。 |
| Union field `source`. `source` 只能是下列其中之一： ||
| `exampleGcsSource` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.ExampleGcsSource`)`` Cloud Storage 輸入執行個體。 |
| Union field `config`. `config` 只能是下列其中之一： ||
| `nearestNeighborSearchConfig` | ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` 產生索引的完整設定，其語意與 `metadata` 相同，且應符合 [NearestNeighborSearchConfig](https://cloud.google.com/vertex-ai/docs/explainable-ai/configuring-explanations-example-based#nearest-neighbor-search-config). |
| `presets` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.Presets`)`` 簡化的預設設定，會根據查詢時期望的速度與精確度取捨以及模態，自動設定設定值。 |

### ExampleGcsSource

| JSON 表示法 |
|---|
| ``` { "dataFormat": enum (`DataFormat`), "gcsSource": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.GcsSource`) } } ``` |

| 欄位 ||
|---|---|
| `dataFormat` | ``enum (`DataFormat`)`` 提供執行個體的格式，如果未指定，假設為 JSONL 格式。目前僅支援 JSONL 格式。 |
| `gcsSource` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.GcsSource`)`` 輸入執行個體的 Cloud Storage 位置。 |

### GcsSource

| JSON 表示法 |
|---|
| ``` { "uris": [ string ] } ``` |

| 欄位 ||
|---|---|
| `uris[]` | `string` 必填。指向輸入檔案的 Google Cloud Storage URI（可為多個）。可能包含萬用字元。如要進一步瞭解萬用字元，請參閱 <https://cloud.google.com/storage/docs/wildcards>。 |

### Presets

| JSON 表示法 |
|---|
| ``` { "modality": enum (`Modality`), // Union field `_query` can be only one of the following: "query": enum (`Query`) // End of list of possible types for union field `_query`. } ``` |

| 欄位 ||
|---|---|
| `modality` | ``enum (`Modality`)`` 上傳模型的模態，會自動為基礎範例索引與查詢設定距離量測與特徵正規化。如果您的模型無法完全符合其中一種類型，選擇最接近的類型即可。 |
| Union field `_query`。  `_query` 只能是下列其中之一： ||
| `query` | ``enum (`Query`)`` 預設選項，用於控制查詢範例時的速度與精確度取捨參數。如果省略，預設為 `PRECISE`。 |

### ExplanationMetadata

| JSON 表示法 |
|---|
| ``` { "inputs": { string: { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.InputMetadata`) }, ... }, "outputs": { string: { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.OutputMetadata`) }, ... }, "featureAttributionsSchemaUri": string, "latentSpaceSource": string } ``` |

| 欄位 ||
|---|---|
| `inputs` | ``map (key: string, value: object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.InputMetadata`))`` 必填。從特徵名稱對應至特徵輸入中繼資料。索引鍵是特徵的名稱。值是特徵的規格。空白的 InputMetadata 是有效的。它描述一個文字特徵，其名稱即為 `ExplanationMetadata.inputs` 中指定的索引鍵。空白特徵的基準線由 Agent Platform 選擇。對於 Agent Platform 提供的 Tensorflow 圖片，索引鍵可以是特徵的任何友善名稱。指定後，`featureAttributions` 會以此索引鍵作為鍵（如果未與另一個特徵分組）。對於自訂圖片，索引鍵必須與 `instance` 中的索引鍵相符。包含 `"key": value` 配對清單的物件。範例：`{ "name": "wrench", "mass": "1.3kg", "count": "3" }`。 |
| `outputs` | ``map (key: string, value: object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.OutputMetadata`))`` 必填。從輸出名稱對應至輸出中繼資料。對於 Agent Platform 提供的 Tensorflow 圖片，索引鍵可以是任何由 UTF-8 字元組成的使用者定義字串。對於自訂圖片，索引鍵是要解釋的預測中輸出欄位的名稱。目前僅允許一個索引鍵。包含 `"key": value` 配對清單的物件。範例：`{ "name": "wrench", "mass": "1.3kg", "count": "3" }`。 |
| `featureAttributionsSchemaUri` | `string` 指向儲存在 Google Cloud Storage 上的 YAML 檔案，說明 `feature attributions` 的格式。結構描述定義為 OpenAPI 3.0.2 [結構描述物件](https://github.com/OAI/OpenAPI-Specification/blob/main/versions/3.0.2.md#schemaObject)。AutoML 表格模型一律由 Agent Platform 填入此欄位。注意：輸出時提供的 URI 可能與輸入時提供的不同，包括 URI 配置。輸出 URI 會指向使用者僅有讀取權限的位置。 |
| `latentSpaceSource` | `string` 產生嵌入的來源名稱，供範例式解釋使用。 |

### InputsEntry

| JSON 表示法 |
|---|
| ``` { "key": string, "value": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.InputMetadata`) } } ``` |

| 欄位 ||
|---|---|
| `key` | `string` |
| `value` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.InputMetadata`)`` |

### InputMetadata

| JSON 表示法 |
|---|
| ``` { "inputBaselines": [ value ], "inputTensorName": string, "encoding": enum (`Encoding`), "modality": string, "featureValueDomain": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.FeatureValueDomain`) }, "indicesTensorName": string, "denseShapeTensorName": string, "indexFeatureMapping": [ string ], "encodedTensorName": string, "encodedBaselines": [ value ], "visualization": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.Visualization`) }, "groupName": string } ``` |

| 欄位 ||
|---|---|
| `inputBaselines[]` | ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` 此特徵的基準線輸入。如果未指定基準線，Agent Platform 會為此特徵選擇基準線。如果指定了多個基準線，Agent Platform 會在 `Attribution.feature_attributions` 中傳回這些基準線的平均歸因。對於 Agent Platform 提供的 Tensorflow 圖片（1.x 和 2.x），每個基準線的形狀必須與輸入張量的形狀相符。如果提供純量，系統會廣播至與輸入張量相同的形狀。對於自訂圖片，基準線元素的格式必須與 `instance`\[\] 中特徵輸入的格式相同。任何單一執行個體的結構描述可透過 Endpoint 的 DeployedModels 的 `Model's` `PredictSchemata's` `instance_schema_uri` 指定。 |
| `inputTensorName` | `string` 此特徵的輸入張量名稱。必填，僅適用於 Agent Platform 提供的 Tensorflow 圖片。 |
| `encoding` | ``enum (`Encoding`)`` 定義特徵如何編碼至輸入張量。預設為 IDENTITY。 |
| `modality` | `string` 特徵的模態。有效值為：numeric、image。預設為 numeric。 |
| `featureValueDomain` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.FeatureValueDomain`)`` 輸入特徵值的網域詳細資料。例如最小值／最大值、如果已正規化則為原始平均值或標準差。 |
| `indicesTensorName` | `string` 指定輸入張量值的索引。只有在輸入張量為稀疏表示時才需要。如要進一步瞭解，請參閱 Tensorflow 說明文件：<https://www.tensorflow.org/api_docs/python/tf/sparse/SparseTensor>。 |
| `denseShapeTensorName` | `string` 指定輸入值在輸入為稀疏表示時的形狀。如要進一步瞭解，請參閱 Tensorflow 說明文件：<https://www.tensorflow.org/api_docs/python/tf/sparse/SparseTensor>。 |
| `indexFeatureMapping[]` | `string` 輸入張量中每個索引的特徵名稱清單。當輸入 `InputMetadata.encoding` 為 BAG_OF_FEATURES、BAG_OF_FEATURES_SPARSE、INDICATOR 時為必填。 |
| `encodedTensorName` | `string` 編碼張量是輸入張量的轉換。如果選擇 `Integrated Gradients attribution` 或 `XRAI attribution`，且輸入張量不可微分，則必須提供。編碼張量會在輸入張量由查詢表編碼時產生。 |
| `encodedBaselines[]` | ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` 編碼張量的基準線清單。每個基準線的形狀應與編碼張量的形狀相符。如果提供純量，Agent Platform 會廣播至與編碼張量相同的形狀。 |
| `visualization` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.Visualization`)`` 圖片解釋的視覺化設定。 |
| `groupName` | `string` 輸入所屬群組的名稱。具有相同群組名稱的特徵在計算歸因時會被視為一個特徵。分組在一起的特徵在值上可以有不同的形狀。如果提供此欄位，`Attribution.feature_attributions` 中會產生一個以群組名稱為鍵的單一歸因。 |

### FeatureValueDomain

| JSON 表示法 |
|---|
| ``` { "minValue": number, "maxValue": number, "originalMean": number, "originalStddev": number } ``` |

| 欄位 ||
|---|---|
| `minValue` | `number` 此特徵允許的最小值。 |
| `maxValue` | `number` 此特徵允許的最大值。 |
| `originalMean` | `number` 如果此輸入特徵已正規化為平均值 0，original_mean 會指定正規化之前網域的平均值。 |
| `originalStddev` | `number` 如果此輸入特徵已正規化為標準差 1.0，original_stddev 會指定正規化之前網域的標準差。 |

### Visualization

| JSON 表示法 |
|---|
| ``` { "type": enum (`Type`), "polarity": enum (`Polarity`), "colorMap": enum (`ColorMap`), "clipPercentUpperbound": number, "clipPercentLowerbound": number, "overlayType": enum (`OverlayType`) } ``` |

| 欄位 ||
|---|---|
| `type` | ``enum (`Type`)`` 圖片視覺化的類型。僅適用於 `Integrated Gradients attribution`。OUTLINES 會顯示歸因區域，PIXELS 則顯示每個像素的歸因。預設為 OUTLINES。 |
| `polarity` | ``enum (`Polarity`)`` 是否只突顯具有正貢獻、負貢獻或兩者皆有的像素。預設為 POSITIVE。 |
| `colorMap` | ``enum (`ColorMap`)`` 用於突顯區域的色彩配置。`Integrated Gradients attribution` 預設為 PINK_GREEN，以綠色顯示正歸因，以粉紅色顯示負歸因。`XRAI attribution` 預設為 VIRIDIS，以黃色突顯最具影響力的區域，以藍色突顯影響力最小的區域。 |
| `clipPercentUpperbound` | `number` 從突顯區域中排除高於指定百分位數的歸因。將 clip_percent_upperbound 與 clip_percent_lowerbound 一起使用，有助於過濾雜訊，並更容易看到強烈歸因的區域。預設值為 99.9。 |
| `clipPercentLowerbound` | `number` 從突顯區域中排除低於指定百分位數的歸因。預設值為 62。 |
| `overlayType` | ``enum (`OverlayType`)`` 原始圖片在視覺化中的顯示方式。調整覆蓋層有助於提高視覺清晰度（如果原始圖片使視覺化難以查看）。預設為 NONE。 |

### OutputsEntry

| JSON 表示法 |
|---|
| ``` { "key": string, "value": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.OutputMetadata`) } } ``` |

| 欄位 ||
|---|---|
| `key` | `string` |
| `value` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.OutputMetadata`)`` |

### OutputMetadata

| JSON 表示法 |
|---|
| ``` { "outputTensorName": string, // Union field `display_name_mapping` can be only one of the following: "indexDisplayNameMapping": value, "displayNameMappingKey": string // End of list of possible types for union field `display_name_mapping`. } ``` |

| 欄位 ||
|---|---|
| `outputTensorName` | `string` 輸出張量的名稱。必填，僅適用於 Agent Platform 提供的 Tensorflow 圖片。 |
| Union field `display_name_mapping`。定義如何對應 `Attribution.output_index` 至 `Attribution.output_display_name`。若這些欄位皆未指定， `Attribution.output_display_name` 不會填入。 `display_name_mapping` 只能是下列其中之一： ||
| `indexDisplayNameMapping` | ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` 索引與顯示名稱之間的靜態對應。如果輸出是確定性的 n 維陣列（例如多類別模型中，所有類別分數依預先定義順序排列的清單），請使用此欄位。如果輸出是非確定性的（例如模型產生前 K 個類別，或依值排序輸出），則不可行。值的形狀必須是字串的 n 維陣列。維度數量必須與要解釋的輸出相符。`Attribution.output_display_name` 是透過 `Attribution.output_index` 在對應表中定位來填入。 |
| `displayNameMappingKey` | `string` 指定預測中要用來尋找顯示名稱的欄位名稱。如果預測包含輸出的顯示名稱，請使用此欄位。預測中的顯示名稱必須與輸出具有相同的形狀，以便透過 `Attribution.output_index` 為特定輸出定位。 |

### LabelsEntry

| JSON 表示法 |
|---|
| ``` { "key": string, "value": string } ``` |

| 欄位 ||
|---|---|
| `key` | `string` |
| `value` | `string` |

### DataStats

| JSON 表示法 |
|---|
| ``` { "trainingDataItemsCount": string, "validationDataItemsCount": string, "testDataItemsCount": string, "trainingAnnotationsCount": string, "validationAnnotationsCount": string, "testAnnotationsCount": string } ``` |

| 欄位 ||
|---|---|
| `trainingDataItemsCount` | `string (https://developers.google.com/discovery/v1/type-format format)` 用於訓練此 Model 的 DataItems 數量。 |
| `validationDataItemsCount` | `string (https://developers.google.com/discovery/v1/type-format format)` 訓練期間用於驗證此 Model 的 DataItems 數量。 |
| `testDataItemsCount` | `string (https://developers.google.com/discovery/v1/type-format format)` 用於評估此 Model 的 DataItems 數量。若此 Model 經過多次評估，這會是第一次評估所使用的測試 DataItems 數量。若此 Model 未經評估，則數量為 0。 |
| `trainingAnnotationsCount` | `string (https://developers.google.com/discovery/v1/type-format format)` 用於訓練此 Model 的 Annotations 數量。 |
| `validationAnnotationsCount` | `string (https://developers.google.com/discovery/v1/type-format format)` 訓練期間用於驗證此 Model 的 Annotations 數量。 |
| `testAnnotationsCount` | `string (https://developers.google.com/discovery/v1/type-format format)` 用於評估此 Model 的 Annotations 數量。若此 Model 經過多次評估，這會是第一次評估所使用的測試 Annotations 數量。若此 Model 未經評估，則數量為 0。 |

### EncryptionSpec

| JSON 表示法 |
|---|
| ``` { "kmsKeyName": string } ``` |

| 欄位 ||
|---|---|
| `kmsKeyName` | `string` 必填。用來保護資源的 Cloud KMS 金鑰資源名稱。Cloud KMS 金鑰必須與資源位於同一區域。格式必須為 `projects/{project}/locations/{location}/keyRings/{key_ring}/cryptoKeys/{crypto_key}`。 |

### ModelSourceInfo

| JSON 表示法 |
|---|
| ``` { "sourceType": enum (`ModelSourceType`), "copy": boolean } ``` |

| 欄位 ||
|---|---|
| `sourceType` | ``enum (`ModelSourceType`)`` 模型來源的類型。 |
| `copy` | `boolean` 若此 Model 是另一個 Model 的副本。若為 true，則 `source_type` 與原始項目相關。 |

### OriginalModelInfo

| JSON 表示法 |
|---|
| ``` { "model": string } ``` |

| 欄位 ||
|---|---|
| `model` | `string` 僅供輸出。此 Model 所複製之 Model 的資源名稱，包含修訂版本。格式： `projects/{project}/locations/{location}/models/{model_id}@{version_id}` |

### BaseModelSource

| JSON 表示法 |
|---|
| ``` { // Union field `source` can be only one of the following: "modelGardenSource": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.ModelGardenSource`) }, "genieSource": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.GenieSource`) } // End of list of possible types for union field `source`. } ``` |

| 欄位 ||
|---|---|
| Union field `source`. `source` 只能是下列其中之一： ||
| `modelGardenSource` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.ModelGardenSource`)`` Model Garden 模型的來源資訊。 |
| `genieSource` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.GenieSource`)`` Genie 模型基礎模型的相關資訊。 |

### ModelGardenSource

| JSON 表示法 |
|---|
| ``` { "publicModelName": string, "versionId": string, "skipHfModelCache": boolean } ``` |

| 欄位 ||
|---|---|
| `publicModelName` | `string` 必填。Model Garden 來源模型資源名稱。 |
| `versionId` | `string` 選填。Model Garden 來源模型版本 ID。 |
| `skipHfModelCache` | `boolean` 選填。是否避免從 HF 快取提取模型。 |

### GenieSource

| JSON 表示法 |
|---|
| ``` { "baseModelUri": string } ``` |

| 欄位 ||
|---|---|
| `baseModelUri` | `string` 必填。公開基礎模型 URI。 |

### Checkpoint

| JSON 表示法 |
|---|
| ``` { "checkpointId": string, "epoch": string, "step": string } ``` |

| 欄位 ||
|---|---|
| `checkpointId` | `string` 檢查點的 ID。 |
| `epoch` | `string (https://developers.google.com/discovery/v1/type-format format)` 檢查點的 epoch。 |
| `step` | `string (https://developers.google.com/discovery/v1/type-format format)` 檢查點的 step。 |

### 工具註解

Destructive Hint: ✅ \| Idempotent Hint: ✅ \| Read Only Hint: ❌ \| Open World Hint: ❌