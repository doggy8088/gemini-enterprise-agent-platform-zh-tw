---
title: "MCP 工具參考：aiplatform.googleapis.com"
original_title: "MCP Tools Reference: aiplatform.googleapis.com"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model"
lastmod: "2026-07-30T18:17:57+00:00"
---

# MCP 工具參考：aiplatform.googleapis.com

## Tool: `upload_model`

將 Model 構件註冊至 Agent Platform Model Registry。使用此工具建立新的 Model 資源，或上傳現有 Model 的新版本。這是長時間執行的作業。格式：'projects/{project_id}/locations/{region}'。重要：{region} 請使用目前上下文視窗中指定的區域。如果未指定區域，請提示使用者提供區域。請勿使用 'global'。上傳現有模型的新版本時，請使用 'parent_model'。

下列範例示範如何使用 `curl` 呼叫 `upload_model` MCP 工具。

| Curl 請求 |
|---|
| ```bash curl --location 'https://aiplatform.googleapis.com/mcp/generate' \ --header 'content-type: application/json' \ --header 'accept: application/json, text/event-stream' \ --data '{ "method": "tools/call", "params": { "name": "upload_model", "arguments": { // provide these details according to the tool's MCP specification } }, "jsonrpc": "2.0", "id": 1 }' ``` |

## 輸入結構描述

`ModelService.UploadModel` 的請求訊息。

### UploadModelRequest

| JSON 表示法 |
|---|
| ``` { "parent": string, "parentModel": string, "modelId": string, "model": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.Model`) }, "serviceAccount": string } ``` |

| 欄位 ||
|---|---|
| `parent` | `string` 必填。要上傳 Model 的 Location 資源名稱。格式：`projects/{project}/locations/{location}` |
| `parentModel` | `string` 選填。要上傳新版本的模型資源名稱。僅在上傳新版本時指定此欄位。 |
| `modelId` | `string` 選填。要用於上傳之 Model 的 ID，此 ID 將成為模型資源名稱的最後一個組成部分。此值最多可為 63 個字元，有效字元為 `[a-z0-9_-]`。第一個字元不得為數字或連字號。 |
| `model` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.Model`)`` 必填。要建立的 Model。 |
| `serviceAccount` | `string` 選填。使用者提供的自訂服務帳戶，用於執行模型上傳。若留空，將使用 [Agent Platform Service Agent](https://cloud.google.com/vertex-ai/docs/general/access-control#service-agents) 存取上傳模型所需的資源。此帳戶必須屬於要上傳模型的目標專案，亦即此請求 `parent` 欄位中指定的專案，且須具備必要的讀取權限（可存取 Google Cloud Storage、Artifact Registry 等）。 |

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
| `containerSpec` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.ModelContainerSpec`)`` 僅供輸入。部署此 Model 時要使用的容器規格。此規格會於……時匯入 `ModelService.UploadModel`，以及其包含的所有二進位檔都會由 Agent Platform 複製並儲存在內部。AutoML Models 不需要此項。 |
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
| Union field `kind`. The kind of value. `kind` can be only one of the following: ||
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
| `args[]` | `string` 不可變更。指定容器啟動時所執行命令的引數。這會覆寫容器的 [`CMD`](https://docs.docker.com/engine/reference/builder/#cmd)。將此欄位指定為可執行檔與引數的陣列，類似於 Docker `CMD`的「預設參數」形式。若未指定此欄位，但有指定 `command` 欄位，然後是來自……的指令 `command` 欄位執行時不帶任何其他引數。請參閱 [關於 `command` 與 `args` 欄位如何與容器的 `ENTRYPOINT` 和 `CMD` 互動的 Kubernetes 文件](https://kubernetes.io/docs/tasks/inject-data-application/define-command-argument-container/#notes)。如果您未指定此欄位，且未指定 `command` 欄位，則容器的 [`ENTRYPOINT`](https://docs.docker.com/engine/reference/builder/#cmd) 與 `CMD` 根據其預設行為決定執行哪些內容。請參閱 Docker 文件中有關 [`CMD` 與 `ENTRYPOINT` 如何互動](https://docs.docker.com/engine/reference/builder/#understand-how-cmd-and-entrypoint-interact)。在此欄位中，您可以參照 [由 Agent Platform 設定的環境變數](https://cloud.google.com/vertex-ai/docs/predictions/custom-container-requirements#aip-variables) 以及在該處設定的環境變數 `env` 欄位。您無法參照在 Docker 映像檔中設定的環境變數。若要展開環境變數，請使用下列語法參照它們： `$(VARIABLE_NAME)` 請注意，這與 Bash 變數展開不同，後者不使用括號。如果無法解析變數，輸入字串中的參照會原樣使用。若要避免變數展開，您可以使用下列方式逸出此語法： `$$`；例如： `$$(VARIABLE_NAME)` 此欄位對應於 `args` Kubernetes 容器的欄位 [v1 核心 API](https://kubernetes.io/docs/reference/generated/kubernetes-api/v1.23/#container-v1-core). |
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
| Union field `probe_type`. `probe_type` can be only one of the following: ||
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
| `command[]` | `string` Command 是要在容器內執行的命令列，該命令的工作目錄是容器檔案系統中的 root（'/'）。此命令會直接以 exec 執行，不會在 shell 內執行，因此傳統 shell 指令（'\|' 等）無法運作。若要使用 shell，必須明確呼叫該 shell。結束狀態為 0 會視為存活／健康，非零則視為不健康。 |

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
| `parameters` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.ExplanationParameters`)`` 必填。用於設定 Model 預測說明的參數。 |
| `metadata` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.ExplanationMetadata`)`` 選填。描述用於解釋的 Model 輸入與輸出的中繼資料。 |

### ExplanationParameters

| JSON 表示法 |
|---|
| ``` { "topK": integer, "outputIndices": array, // Union field `method` can be only one of the following: "sampledShapleyAttribution": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.SampledShapleyAttribution`) }, "integratedGradientsAttribution": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.IntegratedGradientsAttribution`) }, "xraiAttribution": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.XraiAttribution`) }, "examples": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.Examples`) } // End of list of possible types for union field `method`. } ``` |

| 欄位 ||
|---|---|
| `topK` | `integer` 若有填入，會傳回輸出前 K 個索引的歸因（預設為 1）。僅適用於預測多個輸出的 Models（例如多類別 Models）。設為 -1 時，會傳回所有輸出的說明。 |
| `outputIndices` | ``array (`https://protobuf.dev/reference/protobuf/google.protobuf#list-value` format)`` 若有填值，僅傳回具有……的歸因 `output_index` 包含於 output_indices。它必須是整數的 ndarray，且形狀與其正在解釋的輸出相同。若未填入，則傳回歸因，針對 `top_k` 輸出的索引。若 top_k 與 output_indices 皆未填入，則傳回輸出的 argmax 索引。僅適用於會預測多個輸出的 Model（例如：會預測多個類別的多類別 Model）。 |
| Union field `method`. `method` can be only one of the following: ||
| `sampledShapleyAttribution` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.SampledShapleyAttribution`)`` 一種歸因方法，會針對有助於預測標籤的特徵近似 Shapley values。會使用取樣策略來近似該值，而不是考慮所有特徵子集。如需模型詳細資訊，請參閱這篇論文：<https://arxiv.org/abs/1306.4265>. |
| `integratedGradientsAttribution` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.IntegratedGradientsAttribution`)`` 一種歸因方法，會利用模型完全可微的結構來計算 Aumann-Shapley 值。詳情請參閱此論文：<https://arxiv.org/abs/1703.01365> |
| `xraiAttribution` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.XraiAttribution`)`` 一種歸因方法，會將 Integrated Gradients 歸因重新分配到分割區域，並利用模型完全可微的結構。如需更多詳細資訊，請參閱這篇論文：<https://arxiv.org/abs/1906.02825> XRAI 目前在自然影像上的表現較好，例如房屋或動物的圖片。若影像是在人工環境中拍攝，例如實驗室或生產線，或來自診斷設備，例如 X 光或品質控制攝影機，請改用 Integrated Gradients。 |
| `examples` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.Examples`)`` 會從提供的資料集傳回最近鄰的範例式說明。 |

### SampledShapleyAttribution

| JSON 表示法 |
|---|
| ``` { "pathCount": integer } ``` |

| 欄位 ||
|---|---|
| `pathCount` | `integer` 必填。近似 Shapley 值時要考慮的特徵排列數。其值的有效範圍為 \[1, 50\]，包含在內。 |

### IntegratedGradientsAttribution

| JSON 表示法 |
|---|
| ``` { "stepCount": integer, "smoothGradConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.SmoothGradConfig`) }, "blurBaselineConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.BlurBaselineConfig`) } } ``` |

| 欄位 ||
|---|---|
| `stepCount` | `integer` 必填。用於近似路徑積分的步數。建議起始值為 50，並逐漸增加，直到 sum to diff 屬性落在所需的誤差範圍內。其值的有效範圍為 \[1, 100\]，包含在內。 |
| `smoothGradConfig` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.SmoothGradConfig`)`` SmoothGrad 梯度近似的設定。啟用時，會透過平均輸入附近雜訊樣本的梯度來近似梯度。加入雜訊有助於改善計算出的梯度。如需更多詳細資料，請參閱此論文：<https://arxiv.org/pdf/1706.03825.pdf> |
| `blurBaselineConfig` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.BlurBaselineConfig`)`` 使用模糊基準的 IG 設定。啟用時，會建立從最大模糊影像到輸入影像的線性路徑。使用模糊基準而非零（黑色影像）的動機，來自此處說明的 BlurIG 方法：<https://arxiv.org/abs/2004.03383> |

### SmoothGradConfig

| JSON 表示法 |
|---|
| ``` { "noisySampleCount": integer, // Union field `GradientNoiseSigma` can be only one of the following: "noiseSigma": number, "featureNoiseSigma": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.FeatureNoiseSigma`) } // End of list of possible types for union field `GradientNoiseSigma`. } ``` |

| 欄位 ||
|---|---|
| `noisySampleCount` | `integer` 要用於近似計算的梯度樣本數。此數值越高，梯度越準確，但執行階段複雜度也會依此因數增加。其值的有效範圍為 \[1, 50\]。預設為 3。 |
| Union field `GradientNoiseSigma`. Represents the standard deviation of the gaussian kernel that will be used to add noise to the interpolated inputs prior to computing gradients. `GradientNoiseSigma` can be only one of the following: ||
| `noiseSigma` | `number` 這是單一 float 值，會用來將雜訊加入所有特徵。當所有特徵都正規化為具有相同分佈時，請使用此欄位：縮放至範圍 \[0, 1\], \[-1, 1\] 或 z-scoring，其中特徵會經過正規化，使其平均值為 0、變異數為 1。進一步瞭解 [正規化](https://developers.google.com/machine-learning/data-prep/transform/normalization)。為獲得最佳結果，建議值約為輸入特徵標準差的 10% - 20%。請參閱 SmoothGrad 論文第 3.2 節：<https://arxiv.org/pdf/1706.03825.pdf>。預設為 0.1。如果各特徵的分布不同，請設定 `feature_noise_sigma` 改為針對每個特徵。 |
| `featureNoiseSigma` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.FeatureNoiseSigma`)`` 這類似於 `noise_sigma`，但提供額外的彈性。可為每個特徵提供個別的 noise sigma，這在其分佈不同時很有用。未設定的特徵不會加入雜訊。如果此欄位未設定， `noise_sigma` 將用於所有功能。 |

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
| `name` | `string` 提供 noise sigma 的輸入特徵名稱。這些特徵定義於 `explanation metadata inputs`. |
| `sigma` | `number` 這代表 Gaussian 核心的標準差，該核心將用於在計算梯度前對特徵加入雜訊。類似於 `noise_sigma` 但代表加入目前特徵的雜訊。預設為 0.1。 |

### BlurBaselineConfig

| JSON 表示法 |
|---|
| ``` { "maxBlurSigma": number } ``` |

| 欄位 ||
|---|---|
| `maxBlurSigma` | `number` 模糊基準所用模糊核的標準差。高度與寬度維度會使用相同的模糊參數。若未設定，此方法會預設為零基準（亦即影像中的黑色）。 |

### XraiAttribution

| JSON 表示法 |
|---|
| ``` { "stepCount": integer, "smoothGradConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.SmoothGradConfig`) }, "blurBaselineConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.BlurBaselineConfig`) } } ``` |

| 欄位 ||
|---|---|
| `stepCount` | `integer` 必填。用於近似路徑積分的步數。建議的起始值為 50，並逐漸增加，直到在所需誤差範圍內滿足 sum to diff 屬性。其有效值範圍為 \[1, 100\]，包含在內。 |
| `smoothGradConfig` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.SmoothGradConfig`)`` SmoothGrad 梯度近似的設定。啟用時，會透過平均輸入附近雜訊樣本的梯度來近似梯度。加入雜訊有助於改善計算出的梯度。如需更多詳細資料，請參閱此論文：<https://arxiv.org/pdf/1706.03825.pdf> |
| `blurBaselineConfig` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.BlurBaselineConfig`)`` XRAI 搭配模糊基準的設定。啟用時，會建立從最大模糊影像到輸入影像的線性路徑。使用模糊基準而非零（黑色影像）的動機，來自此處說明的 BlurIG 方法：<https://arxiv.org/abs/2004.03383> |

### 範例

| JSON 表示法 |
|---|
| ``` { "neighborCount": integer, // Union field `source` can be only one of the following: "exampleGcsSource": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.ExampleGcsSource`) } // End of list of possible types for union field `source`. // Union field `config` can be only one of the following: "nearestNeighborSearchConfig": value, "presets": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.Presets`) } // End of list of possible types for union field `config`. } ``` |

| 欄位 ||
|---|---|
| `neighborCount` | `integer` 查詢範例時要傳回的鄰近項目數量。 |
| Union field `source`. `source` can be only one of the following: ||
| `exampleGcsSource` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.ExampleGcsSource`)`` Cloud Storage 輸入執行個體。 |
| Union field `config`. `config` can be only one of the following: ||
| `nearestNeighborSearchConfig` | ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` 所產生索引的完整設定，其語意等同於 `metadata` 且應符合 [NearestNeighborSearchConfig](https://cloud.google.com/vertex-ai/docs/explainable-ai/configuring-explanations-example-based#nearest-neighbor-search-config). |
| `presets` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.Presets`)`` 簡化的預設配置，會根據所需的查詢速度與精確度取捨及模態，自動設定配置值。 |

### ExampleGcsSource

| JSON 表示法 |
|---|
| ``` { "dataFormat": enum (`DataFormat`), "gcsSource": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.GcsSource`) } } ``` |

| 欄位 ||
|---|---|
| `dataFormat` | ``enum (`DataFormat`)`` 提供執行個體所用的格式；若未指定，假設為 JSONL 格式。目前僅支援 JSONL 格式。 |
| `gcsSource` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.GcsSource`)`` 輸入執行個體的 Cloud Storage 位置。 |

### GcsSource

| JSON 表示法 |
|---|
| ``` { "uris": [ string ] } ``` |

| 欄位 ||
|---|---|
| `uris[]` | `string` 必填。輸入檔案的 Google Cloud Storage URI(-s)。可包含萬用字元。如需萬用字元的詳細資訊，請參閱 <https://cloud.google.com/storage/docs/wildcards>. |

### Presets

| JSON 表示法 |
|---|
| ``` { "modality": enum (`Modality`), // Union field `_query` can be only one of the following: "query": enum (`Query`) // End of list of possible types for union field `_query`. } ``` |

| 欄位 ||
|---|---|
| `modality` | ``enum (`Modality`)`` 所上傳模型的模態，會自動為底層的範例索引與查詢設定距離量測與特徵正規化。若您的模型未完全符合其中一種類型，可以選擇最接近的類型。 |
| Union field `_query`. `_query` can be only one of the following: ||
| `query` | ``enum (`Query`)`` 預設選項，用於控制查詢範例時速度與精確度取捨的參數。若省略，預設為 `PRECISE`. |

### ExplanationMetadata

| JSON 表示法 |
|---|
| ``` { "inputs": { string: { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.InputMetadata`) }, ... }, "outputs": { string: { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.OutputMetadata`) }, ... }, "featureAttributionsSchemaUri": string, "latentSpaceSource": string } ``` |

| 欄位 ||
|---|---|
| `inputs` | ``map (key: string, value: object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.InputMetadata`))`` 必填。從特徵名稱到特徵輸入中繼資料的對應。鍵是特徵的名稱。值是特徵的規格。空的 InputMetadata 是有效的。它描述一個文字特徵，其名稱在 `ExplanationMetadata.inputs`。空白特徵的基準值由 Agent Platform 選擇。對於 Agent Platform 提供的 TensorFlow 映像，鍵可以是該特徵的任何易記名稱。一旦指定， `featureAttributions` 會以此鍵作為索引鍵（若未與其他特徵分組）。對於自訂圖片，此鍵必須與……中的鍵相符 `instance`。包含……清單的物件 `"key": value` 配對。範例： `{ "name": "wrench", "mass": "1.3kg", "count": "3" }`. |
| `outputs` | ``map (key: string, value: object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.OutputMetadata`))`` 必填。從輸出名稱到輸出中繼資料的對應。對於 Agent Platform 提供的 Tensorflow 映像，鍵可以是任何使用者定義且由任意 UTF-8 字元組成的字串。對於自訂映像，鍵是預測中要解釋的輸出欄位名稱。目前僅允許一個鍵。一個包含下列清單的物件 `"key": value` 配對。範例： `{ "name": "wrench", "mass": "1.3kg", "count": "3" }`. |
| `featureAttributionsSchemaUri` | `string` 指向儲存在 Google Cloud Storage 上的 YAML 檔案，該檔案描述……的格式 `feature attributions`. 結構定義為 OpenAPI 3.0.2 [結構描述物件](https://github.com/OAI/OpenAPI-Specification/blob/main/versions/3.0.2.md#schemaObject)AutoML 表格模型一律會由 Agent Platform 填入此欄位。注意：輸出時提供的 URI 可能與輸入時提供的 URI 不同，包括 URI scheme 在內。輸出 URI 將指向使用者僅具有讀取存取權的位置。 |
| `latentSpaceSource` | `string` 要為以範例為基礎的說明產生 embeddings 的來源名稱。 |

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
| `inputBaselines[]` | ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` 此功能的基準輸入。如果未指定基準，Agent Platform 會為此功能選擇基準。如果指定多個基準，Agent Platform 會傳回跨這些基準的平均歸因，於 `Attribution.feature_attributions`。對於 Agent Platform 提供的 Tensorflow 映像（1.x 和 2.x 兩者），每個 baseline 的 shape 必須符合輸入 tensor 的 shape。若提供純量，我們會廣播成與輸入 tensor 相同的 shape。對於自訂映像，baselines 的元素格式必須與特徵在……中的輸入相同 `instance`\[\]。任何單一執行個體的結構定義可經由 Endpoint 的 DeployedModels 的 `Model's` `PredictSchemata's` `instance_schema_uri`. |
| `inputTensorName` | `string` 此特徵的輸入張量名稱。必填，且僅適用於 Agent Platform 提供的 TensorFlow 映像檔。 |
| `encoding` | ``enum (`Encoding`)`` 定義特徵如何編碼至輸入張量。預設為 IDENTITY。 |
| `modality` | `string` 特徵的模態。有效值為：numeric、image。預設為 numeric。 |
| `featureValueDomain` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.FeatureValueDomain`)`` 輸入特徵值的定義域詳細資料。例如最小值/最大值、原始平均值，或正規化後的標準差。 |
| `indicesTensorName` | `string` 指定輸入張量值的索引。當輸入張量為稀疏表示法時，此項為必填。如需更多詳細資訊，請參閱 Tensorflow 文件：<https://www.tensorflow.org/api_docs/python/tf/sparse/SparseTensor>. |
| `denseShapeTensorName` | `string` 若輸入為稀疏表示法，指定輸入值的形狀。如需更多詳細資訊，請參閱 Tensorflow 文件：<https://www.tensorflow.org/api_docs/python/tf/sparse/SparseTensor>. |
| `indexFeatureMapping[]` | `string` 輸入 tensor 中每個索引的特徵名稱清單。必填，當輸入 `InputMetadata.encoding` 為 BAG_OF_FEATURES、BAG_OF_FEATURES_SPARSE、INDICATOR。 |
| `encodedTensorName` | `string` 編碼後的張量是輸入張量的轉換。若選擇時必須提供 `Integrated Gradients attribution` 或 `XRAI attribution` 且輸入張量不可微。若輸入張量是透過查閱表編碼，則會產生編碼後的張量。 |
| `encodedBaselines[]` | ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` 編碼張量的基準值清單。每個基準值的形狀應與編碼張量的形狀相符。如果提供純量，Agent Platform 會廣播成與編碼張量相同的形狀。 |
| `visualization` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.Visualization`)`` 用於圖片說明的視覺化設定。 |
| `groupName` | `string` 輸入所屬群組的名稱。在計算歸因時，具有相同群組名稱的特徵會視為同一個特徵。群組在一起的特徵在值上可以有不同的形狀。若提供，將會有單一歸因產生於 `Attribution.feature_attributions`，以群組名稱為鍵。 |

### FeatureValueDomain

| JSON 表示法 |
|---|
| ``` { "minValue": number, "maxValue": number, "originalMean": number, "originalStddev": number } ``` |

| 欄位 ||
|---|---|
| `minValue` | `number` 此功能允許的最小值。 |
| `maxValue` | `number` 此功能允許的最大值。 |
| `originalMean` | `number` 如果此輸入特徵已正規化為平均值 0，則 original_mean 會指定正規化前領域的平均值。 |
| `originalStddev` | `number` 如果此輸入特徵已正規化為標準差 1.0，則 original_stddev 會指定正規化前領域的標準差。 |

### Visualization

| JSON 表示法 |
|---|
| ``` { "type": enum (`Type`), "polarity": enum (`Polarity`), "colorMap": enum (`ColorMap`), "clipPercentUpperbound": number, "clipPercentLowerbound": number, "overlayType": enum (`OverlayType`) } ``` |

| 欄位 ||
|---|---|
| `type` | ``enum (`Type`)`` 圖片視覺化的類型。僅適用於 `Integrated Gradients attribution`。OUTLINES 會顯示歸因區域，而 PIXELS 會顯示逐像素歸因。預設為 OUTLINES。 |
| `polarity` | ``enum (`Polarity`)`` 是否僅醒目顯示具正向貢獻、負向貢獻或兩者的像素。預設為 POSITIVE。 |
| `colorMap` | ``enum (`ColorMap`)`` 用於醒目提示區域的配色方案。預設為 PINK_GREEN，用於 `Integrated Gradients attribution`，其會以綠色顯示正向歸因，並以粉紅色顯示負向歸因。預設為 VIRIDIS，用於 `XRAI attribution`，其會以黃色標示影響最大的區域，並以藍色標示影響最小的區域。 |
| `clipPercentUpperbound` | `number` 從醒目顯示區域中排除高於指定百分位數的歸因。同時使用 clip_percent_upperbound 與 clip_percent_lowerbound 有助於濾除雜訊，並讓強烈歸因的區域更容易看出。預設值為 99.9。 |
| `clipPercentLowerbound` | `number` 從醒目顯示區域排除低於指定百分位數的歸因。預設為 62。 |
| `overlayType` | ``enum (`OverlayType`)`` 原始影像在視覺化中的顯示方式。如果原始影像導致視覺化難以檢視，調整疊加層有助於提高視覺清晰度。預設為 NONE。 |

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
| `outputTensorName` | `string` 輸出張量的名稱。必填，且僅適用於 Agent Platform 提供的 TensorFlow 映像。 |
| Union field `display_name_mapping`. Defines how to map `Attribution.output_index` to `Attribution.output_display_name`. If neither of the fields are specified, `Attribution.output_display_name` will not be populated. `display_name_mapping` can be only one of the following: ||
| `indexDisplayNameMapping` | ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` 索引與顯示名稱之間的靜態對應。若輸出是確定性的 n 維陣列，例如多分類 Model 中依預先定義順序排列的所有類別分數清單，請使用此項。若輸出為非確定性，例如 Model 產生 top-k 類別，或依值排序輸出，則不可行。值的形狀必須是字串的 n 維陣列。維度數量必須與要說明的輸出之維度數量相符。此 `Attribution.output_display_name` 會藉由在對應中定位來填入，使用 `Attribution.output_index`. |
| `displayNameMappingKey` | `string` 在 prediction 中指定欄位名稱，以尋找顯示名稱。若 prediction 包含 outputs 的顯示名稱，請使用此項。prediction 中的顯示名稱必須與 outputs 具有相同的形狀，以便可由 `Attribution.output_index` 用於特定輸出。 |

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
| Union field `source`. `source` can be only one of the following: ||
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

## 輸出結構描述

此資源代表長時間執行的作業，是網路 API 呼叫的結果。

### Operation

| JSON 表示法 |
|---|
| ``` { "name": string, "metadata": { "@type": string, field1: ..., ... }, "done": boolean, // Union field `result` can be only one of the following: "error": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Output.Schema.Status`) }, "response": { "@type": string, field1: ..., ... } // End of list of possible types for union field `result`. } ``` |

| 欄位 ||
|---|---|
| `name` | `string` 伺服器指派的名稱，僅在最初傳回該名稱的同一服務內具有唯一性。如果使用預設 HTTP 對應，`name` 應為以 `operations/{unique_id}` 結尾的資源名稱。 |
| `metadata` | `object` 與作業相關的服務專屬中繼資料。通常包含進度資訊與常見中繼資料，例如建立時間。某些服務可能不會提供此類中繼資料。任何傳回長時間執行作業的方法都應記錄中繼資料類型（如果有的話）。含有任意類型欄位的物件。額外欄位 `"@type"` 含有可識別類型的 URI。範例：`{ "id": 1234, "@type": "types.example.com/standard/id" }`。 |
| `done` | `boolean` 如果值為 `false`，表示作業仍在進行中。如果為 `true`，表示作業已完成，且 `error` 或 `response` 可用。 |
| Union field `result`. The operation result, which can be either an `error` or a valid `response`. If `done` == `false`, neither `error` nor `response` is set. If `done` == `true`, exactly one of `error` or `response` can be set. Some services might not provide the result. `result` can be only one of the following: ||
| `error` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Output.Schema.Status`)`` 作業在失敗或取消時的錯誤結果。 |
| `response` | `object` 作業的一般成功回應。如果原始方法在成功時不傳回任何資料（例如 `Delete`），回應為 `google.protobuf.Empty`。如果原始方法是標準的 `Get`/`Create`/`Update`，回應應為該資源。對於其他方法，回應的類型應為 `XxxResponse`，其中 `Xxx` 為原始方法名稱。舉例來說，如果原始方法名稱為 `TakeSnapshot()`，推斷的回應類型為 `TakeSnapshotResponse`。含有任意類型欄位的物件。額外欄位 `"@type"` 含有可識別類型的 URI。範例：`{ "id": 1234, "@type": "types.example.com/standard/id" }`。 |

### Any

| JSON 表示法 |
|---|
| ``` { "typeUrl": string, "value": string } ``` |

| 欄位 ||
|---|---|
| `typeUrl` | `string` 可識別已序列化 Protobuf 訊息的類型，使用由以斜線結尾的前置字元與完整類型名稱組成的 URI 參照。範例：type.googleapis.com/google.protobuf.StringValue 此字串必須至少包含一個 `/` 字元，且最後一個 `/` 之後的內容必須是該類型的標準形式完整名稱，不含前導點。請勿在這些 URI 參照上撰寫配置，以免用戶端嘗試連繫這些參照。前置字元是任意的，Protobuf 實作應直接去除最後一個 `/` 之前的所有內容（包含該斜線）以識別類型。`type.googleapis.com/` 是某些舊版實作要求的常見預設前置字元。此前置字元並不表示類型的來源，且含有此前置字元的 URI 不應回應任何請求。所有類型網址字串都必須是合法的 URI 參照，並有額外限制（就文字格式而言），參照內容只能包含英數字元、百分比編碼逸出字元，以及下列集合中的字元（不含外層反引號）：`/-.~_!$&()*+,;=`。儘管我們允許百分比編碼，實作不應將其還原逸出，以免與現有剖析器混淆。舉例來說，`type.googleapis.com%2FFoo` 應予以拒絕。在 `Any` 的原始設計中，曾考慮在這些類型網址上啟動類型解析服務，但 Protobuf 從未實作此服務，且認為連繫這些網址有問題並可能造成安全性問題。請勿嘗試連繫類型網址。 |
| `value` | `string (https://developers.google.com/discovery/v1/type-format format)` 保存由 type_url 描述之類型的 Protobuf 序列化內容。Base64 編碼的字串。 |

### Status

| JSON 表示法 |
|---|
| ``` { "code": integer, "message": string, "details": [ { "@type": string, field1: ..., ... } ] } ``` |

| 欄位 ||
|---|---|
| `code` | `integer` 狀態碼，應為 `google.rpc.Code` 的列舉值。 |
| `message` | `string` 面向開發人員的錯誤訊息，應以英文撰寫。任何面向使用者的錯誤訊息都應本地化，並在 `google.rpc.Status.details` 欄位中傳送，或由用戶端本地化。 |
| `details[]` | `object` 承載錯誤詳細資料的訊息清單。API 可使用一組常見的訊息類型。含有任意類型欄位的物件。額外欄位 `"@type"` 含有可識別類型的 URI。範例：`{ "id": 1234, "@type": "types.example.com/standard/id" }`。 |

### 工具註解

破壞性提示： ❌ \| 冪等性提示： ❌ \| 唯讀提示： ❌ \| 開放世界提示： ❌