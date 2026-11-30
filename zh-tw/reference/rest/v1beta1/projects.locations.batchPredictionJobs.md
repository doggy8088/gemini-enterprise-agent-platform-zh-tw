---
title: "資源：BatchPredictionJob"
original_title: "Resource: BatchPredictionJob"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.batchPredictionJobs"
lastmod: "2026-09-04T18:40:49+00:00"
---

## 資源：BatchPredictionJob

使用 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.batchPredictionJobs#BatchPredictionJob.FIELDS.model` 產生多個 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.batchPredictionJobs#BatchPredictionJob.FIELDS.input_config` 的預測的作業。若有相當比例的執行個體預測失敗，作業可能會在尚未嘗試其餘所有執行個體的預測時即完成。
欄位 `name` `string` 僅供輸出。BatchPredictionJob 的資源名稱。
`displayName` `string` 必填。使用者定義的 BatchPredictionJob 名稱。
`model` `string` 透過此作業產生預測的 Model 資源名稱，必須與 Location 具有相同的上層祖系。啟動此作業不會影響 Model 的任何現有部署及其資源。model、unmanagedContainerModel 或 endpoint 必須且只能設定其中一個。

模型資源名稱可包含版本 ID 或版本別名，以指定版本。範例：`projects/{project}/locations/{location}/models/{model}@2` 或 `projects/{project}/locations/{location}/models/{model}@golden`；若未指定版本，將部署預設版本。

模型資源也可以是發布者模型。範例：`publishers/{publisher}/models/{model}` 或 `projects/{project}/locations/{location}/publishers/{publisher}/models/{model}`
`modelVersionId` `string` 僅供輸出。透過此作業產生預測的 Model 版本 ID。
`unmanagedContainerModel` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.batchPredictionJobs#UnmanagedContainerModel`)`` 包含執行批次預測所需的模型資訊，無須上傳至模型登錄檔。model、unmanagedContainerModel 或 endpoint 必須且只能設定其中一個。
`endpoint` `string` 針對自備端點（Bring-Your-Own-Endpoint，BYOE），透過此作業產生預測的 Endpoint 資源名稱，必須與 Location 具有相同的上層祖系。model、unmanagedContainerModel 或 endpoint 必須且只能設定其中一個。範例：`projects/193595526740/locations/us-central1/endpoints/4203439000301600768`
`inputConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.batchPredictionJobs#InputConfig`)`` 必填。執行預測的執行個體輸入設定。任何單一執行個體的結構描述可透過 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.batchPredictionJobs#BatchPredictionJob.FIELDS.model` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.models#Model.FIELDS.predict_schemata` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/PredictSchemata#FIELDS.instance_schema_uri` 指定。
`instanceConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.batchPredictionJobs#InstanceConfig`)`` 設定，說明如何將批次預測輸入執行個體轉換為傳送至 Model 的預測執行個體。
`modelParameters` ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` 控管預測的參數。參數的結構描述可透過 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.batchPredictionJobs#BatchPredictionJob.FIELDS.model` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.models#Model.FIELDS.predict_schemata` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/PredictSchemata#FIELDS.parameters_schema_uri` 指定。
`outputConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.batchPredictionJobs#OutputConfig`)`` 必填。指定應寫入輸出預測位置的設定。任何單一預測的結構描述可指定為 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.batchPredictionJobs#BatchPredictionJob.FIELDS.model` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.models#Model.FIELDS.predict_schemata` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/PredictSchemata#FIELDS.instance_schema_uri` 與 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/PredictSchemata#FIELDS.prediction_schema_uri` 的串連。
`dedicatedResources` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/BatchDedicatedResources`)`` 批次預測期間 Model 使用的資源設定。若 Model `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.models#Model.FIELDS.supported_deployment_resources_types` 為 DEDICATED_RESOURCES，可提供此設定（作業將使用這些資源）；若 Model 不支援 AUTOMATIC_RESOURCES，則必須提供此設定。
`serviceAccount` `string` DeployedModel 容器執行時所用的服務帳戶。若未指定，將使用系統產生的服務帳戶，其權限最小；若使用自訂容器，該容器可能沒有足夠權限存取其他 Google Cloud 資源。

部署 Model 的使用者必須對此服務帳戶具備 `iam.serviceAccounts.actAs` 權限。
`manualBatchTuningParameters` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.batchPredictionJobs#ManualBatchTuningParameters`)`` 不可變更。設定批次行為的參數。目前僅在採用 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.batchPredictionJobs#BatchPredictionJob.FIELDS.dedicated_resources` 時適用（其他情況下，Agent Platform 會自行調整）。
`generateExplanation` `boolean` 隨批次預測結果產生解釋。

設為 `true` 時，批次預測輸出會根據 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.batchPredictionJobs#BatchPredictionJob.FIELDS.output_config` 物件的 `predictionsFormat` 欄位而有所不同：

- `bigquery`：輸出包含名為 `explanation` 的資料欄。該值為符合 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Explanation` 物件的結構。
- `jsonl`：每行的 JSON 物件會包含以 `explanation` 為鍵的額外項目。該項目的值為符合 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Explanation` 物件的 JSON 物件。
- `csv`：不支援為 CSV 格式產生解釋。

若此欄位設為 true，必須填入 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.models#Model.FIELDS.explanation_spec` 或 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.batchPredictionJobs#BatchPredictionJob.FIELDS.explanation_spec` 其中之一。
`explanationSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExplanationSpec`)`` 此 BatchPredictionJob 的解釋設定。僅可在 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.batchPredictionJobs#BatchPredictionJob.FIELDS.generate_explanation` 設為 `true` 時指定。

此值會覆寫 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.models#Model.FIELDS.explanation_spec` 的值。`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.batchPredictionJobs#BatchPredictionJob.FIELDS.explanation_spec` 物件的所有欄位在請求中皆為選填。若 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.batchPredictionJobs#BatchPredictionJob.FIELDS.explanation_spec` 物件的某個欄位未填入，則繼承 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.models#Model.FIELDS.explanation_spec` 物件的對應欄位。
`outputInfo` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.batchPredictionJobs#OutputInfo`)`` 僅供輸出。進一步描述此作業輸出的資訊。
`state` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/JobState`)`` 僅供輸出。作業的詳細狀態。
`error` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Status`)`` 僅供輸出。僅在作業狀態為 JOB_STATE_FAILED 或 JOB_STATE_CANCELLED 時填入。
`partialFailures[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Status`)`` 僅供輸出。遇到的部分失敗。例如，無法讀取的單一檔案。此欄位絕不超過 20 個項目。status 詳細資料欄位包含標準 Google Cloud 錯誤詳細資料。
`resourcesConsumed` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.batchPredictionJobs#ResourcesConsumed`)`` 僅供輸出。關於此作業已消耗資源的資訊。以即時盡力而為的方式提供，作業完成後亦會提供最終值。

注意：目前使用 AutoML 模型的批次預測可能不會填入此欄位。
`completionStats` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.batchPredictionJobs#CompletionStats`)`` 僅供輸出。已完成與失敗的預測執行個體統計資料。
`createTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。BatchPredictionJob 建立的時間。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的位移也接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`startTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。BatchPredictionJob 首次進入 `JOB_STATE_RUNNING` 狀態的時間。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的位移也接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`endTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。BatchPredictionJob 進入下列任一狀態的時間：`JOB_STATE_SUCCEEDED`、`JOB_STATE_FAILED`、`JOB_STATE_CANCELLED`。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的位移也接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`updateTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。BatchPredictionJob 最近一次更新的時間。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的位移也接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`labels` `map (key: string, value: string)` 用於組織 BatchPredictionJobs 的使用者定義中繼資料標籤。

標籤鍵與值不得超過 64 個字元（Unicode 碼位），只能包含小寫字母、數字字元、底線與連字號。允許國際字元。

如需更多資訊與標籤範例，請參閱 <https://goo.gl/xmQnxf>。
`encryptionSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/EncryptionSpec`)`` BatchPredictionJob 的客戶自管加密金鑰選項。若設定此項目，BatchPredictionJob 建立的所有資源都將使用提供的加密金鑰加密。
`modelMonitoringConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.batchPredictionJobs#ModelMonitoringConfig`)`` 模型監控設定將用於分析模型行為，依據批次預測作業的輸入與輸出，以及提供的訓練資料集。
`modelMonitoringStatsAnomalies[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.batchPredictionJobs#ModelMonitoringStatsAnomalies`)`` 取得批次預測作業監控統計資料。
`modelMonitoringStatus` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Status`)`` 僅供輸出。模型監控管線的執行狀態。
`disableContainerLogging` `boolean` 對於自訂訓練的 Model 與 AutoML 表格 Model，DeployedModel 執行個體的容器預設會將 `stderr` 與 `stdout` 串流傳送至 Cloud Logging。請注意，記錄會產生費用，適用 [Cloud Logging 定價](https://cloud.google.com/logging/pricing)。

使用者可將此旗標設為 true，以停用容器記錄。
`satisfiesPzs` `boolean` 僅供輸出。保留供日後使用。
`satisfiesPzi` `boolean` 僅供輸出。保留供日後使用。

| JSON 表示法 |
|---|
| | ``` { "name": string, "displayName": string, "model": string, "modelVersionId": string, "unmanagedContainerModel": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.batchPredictionJobs#UnmanagedContainerModel`) }, "endpoint": string, "inputConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.batchPredictionJobs#InputConfig`) }, "instanceConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.batchPredictionJobs#InstanceConfig`) }, "modelParameters": value, "outputConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.batchPredictionJobs#OutputConfig`) }, "dedicatedResources": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/BatchDedicatedResources`) }, "serviceAccount": string, "manualBatchTuningParameters": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.batchPredictionJobs#ManualBatchTuningParameters`) }, "generateExplanation": boolean, "explanationSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExplanationSpec`) }, "outputInfo": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.batchPredictionJobs#OutputInfo`) }, "state": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/JobState`), "error": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Status`) }, "partialFailures": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Status`) } ], "resourcesConsumed": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.batchPredictionJobs#ResourcesConsumed`) }, "completionStats": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.batchPredictionJobs#CompletionStats`) }, "createTime": string, "startTime": string, "endTime": string, "updateTime": string, "labels": { string: string, ... }, "encryptionSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/EncryptionSpec`) }, "modelMonitoringConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.batchPredictionJobs#ModelMonitoringConfig`) }, "modelMonitoringStatsAnomalies": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.batchPredictionJobs#ModelMonitoringStatsAnomalies`) } ], "modelMonitoringStatus": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Status`) }, "disableContainerLogging": boolean, "satisfiesPzs": boolean, "satisfiesPzi": boolean } ``` | |

## UnmanagedContainerModel

包含執行批次預測所需的模型資訊，無須完整匯入模型。
欄位 `artifactUri` `string` 包含 Model 構件及其任何支援檔案的目錄路徑。
`predictSchemata` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/PredictSchemata`)`` 包含 Model 預測與解釋所用的結構描述
`containerSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelContainerSpec`)`` 僅供輸入。部署此 Model 時要使用的容器規格。

| JSON 表示法 |
|---|
| | ``` { "artifactUri": string, "predictSchemata": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/PredictSchemata`) }, "containerSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelContainerSpec`) } } ``` | |

## InputConfig

設定 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.batchPredictionJobs#BatchPredictionJob` 的輸入。關於 Model 支援的輸入格式，以及應如何透過其中任何格式表達執行個體，請參閱 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.models#Model.FIELDS.supported_input_storage_formats`。
欄位 `instancesFormat` `string` 必填。提供執行個體的格式，必須是 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.batchPredictionJobs#BatchPredictionJob.FIELDS.model` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.models#Model.FIELDS.supported_input_storage_formats` 其中之一。
`source` `Union type` 必填。輸入來源。以下為互斥欄位清單。在回應中，最多只會設定其中一個欄位： `gcsSource` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/GcsSource`)`` 輸入執行個體的 Cloud Storage 位置。
`bigquerySource` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/BigQuerySource`)`` 輸入資料表的 BigQuery 位置。資料表的結構描述應符合所提供的上下文 OpenAPI 結構描述（如有提供）所述格式。資料表可能包含結構描述未描述的額外資料欄，這些資料欄會被忽略。
`vertexMultimodalDatasetSource` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.batchPredictionJobs#VertexMultimodalDatasetSource`)`` Vertex 代管資料集。目前僅支援 Multimodal 類型的資料集。
互斥欄位清單結束。

| JSON 表示法 |
|---|
| | ``` { "instancesFormat": string, // source "gcsSource": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/GcsSource`) }, "bigquerySource": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/BigQuerySource`) }, "vertexMultimodalDatasetSource": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.batchPredictionJobs#VertexMultimodalDatasetSource`) } // Union type } ``` | |

## VertexMultimodalDatasetSource

輸入內容的 Vertex Multimodal 資料集。
欄位 `datasetName` `string` 必填。Vertex 資料集的資源名稱。格式：`projects/{project}/locations/{location}/datasets/{dataset}`

| JSON 表示法 |
|---|
| | ``` { "datasetName": string } ``` | |

## InstanceConfig

設定，定義如何將批次預測輸入執行個體轉換為 Model 接受的執行個體。
欄位 `instanceType` `string` Model 接受的執行個體格式。Agent Platform 會將相容的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.batchPredictionJobs#InputConfig.FIELDS.instances_format` 轉換為指定格式。

支援的值包括：

- `object`：每個輸入都會轉換為 JSON 物件格式。

  - 對於 `bigquery`，每列都會轉換為物件。
  - 對於 `jsonl`，JSONL 輸入的每行都必須是物件。
  - 不適用於 `csv`、`file-list`、`tf-record` 或 `tf-record-gzip`。
- `array`：每個輸入都會轉換為 JSON 陣列格式。

  - 對於 `bigquery`，每列都會轉換為陣列。資料欄順序由 BigQuery 資料欄順序決定，除非填入 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.batchPredictionJobs#InstanceConfig.FIELDS.included_fields`。指定欄位順序時，必須填入 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.batchPredictionJobs#InstanceConfig.FIELDS.included_fields`。
  - 對於 `jsonl`，若 JSONL 輸入的每行都是物件，指定欄位順序時，必須填入 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.batchPredictionJobs#InstanceConfig.FIELDS.included_fields`。
  - 不適用於 `csv`、`file-list`、`tf-record` 或 `tf-record-gzip`。

若未指定，Agent Platform 會依下列方式轉換批次預測輸入：

- 對於 `bigquery` 與 `csv`，行為與 `array` 相同。資料欄順序與檔案或資料表中定義的順序相同，除非填入 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.batchPredictionJobs#InstanceConfig.FIELDS.included_fields`。
- 對於 `jsonl`，預測執行個體格式由輸入的每行決定。
- 對於 `tf-record`／`tf-record-gzip`，每筆記錄都會轉換為 `{"b64": <value>}` 格式的物件，其中 `<value>` 是該記錄內容的 Base64 編碼字串。
- 對於 `file-list`，清單中的每個檔案都會轉換為 `{"b64": <value>}` 格式的物件，其中 `<value>` 是該檔案內容的 Base64 編碼字串。
`keyField` `string` 視為鍵的欄位名稱。

鍵欄位所識別的值不會包含在傳送至 Model 的轉換後執行個體中。這類似於在 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.batchPredictionJobs#InstanceConfig.FIELDS.excluded_fields` 中指定此欄位名稱。此外，批次預測輸出將不包含執行個體，輸出只會包含鍵欄位的值，位於輸出中名為 `key` 的欄位：

- 對於 `jsonl` 輸出格式，輸出會有 `key` 欄位，而非 `instance` 欄位。
- 對於 `csv`／`bigquery` 輸出格式，輸出會有 `key` 資料欄，而非執行個體特徵資料欄。

輸入必須是每行皆為物件的 JSONL、CSV、BigQuery 或 TfRecord。
`includedFields[]` `string` 將包含在傳送至 Model 的預測執行個體中的欄位。

若 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.batchPredictionJobs#InstanceConfig.FIELDS.instance_type` 為 `array`，includedFields 中欄位名稱的順序也會決定陣列中值的順序。

填入 includedFields 時，`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.batchPredictionJobs#InstanceConfig.FIELDS.excluded_fields` 必須為空。

輸入必須是每行皆為物件的 JSONL、BigQuery 或 TfRecord。
`excludedFields[]` `string` 將從傳送至 Model 的預測執行個體中排除的欄位。

若未指定 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.batchPredictionJobs#InstanceConfig.FIELDS.key_field`，排除的欄位將附加至批次預測輸出。

填入 excludedFields 時，`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.batchPredictionJobs#InstanceConfig.FIELDS.included_fields` 必須為空。

輸入必須是每行皆為物件的 JSONL、BigQuery 或 TfRecord。

| JSON 表示法 |
|---|
| | ``` { "instanceType": string, "keyField": string, "includedFields": [ string ], "excludedFields": [ string ] } ``` | |

## OutputConfig

設定 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.batchPredictionJobs#BatchPredictionJob` 的輸出。關於支援的輸出格式，以及應如何透過其中任何格式表達預測，請參閱 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.models#Model.FIELDS.supported_output_storage_formats`。
欄位 `predictionsFormat` `string` 必填。Agent Platform 提供預測的格式，必須是 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.batchPredictionJobs#BatchPredictionJob.FIELDS.model` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.models#Model.FIELDS.supported_output_storage_formats` 其中之一。
`destination` `Union type` 必填。輸出目的地。以下為互斥欄位清單。在回應中，最多只會設定其中一個欄位： `gcsDestination` ``object (`GcsDestination`)`` 輸出應寫入的目錄之 Cloud Storage 位置。在指定目錄中會建立新的目錄，名稱為 `prediction-<model-display-name>-<job-create-time>`，其中時間戳記採用 YYYY-MM-DDThh:mm:ss.sssZ ISO-8601 格式。在其中會建立 `predictions_0001.<extension>`、`predictions_0002.<extension>`、…、`predictions_N.<extension>` 等檔案，其中 `<extension>` 取決於所選的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.batchPredictionJobs#OutputConfig.FIELDS.predictions_format`，N 可能等於 0001，取決於成功預測的執行個體總數。若 Model 同時定義了 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/PredictSchemata#FIELDS.instance_schema_uri` 與 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/PredictSchemata#FIELDS.parameters_schema_uri` 結構描述，則每個檔案都會依 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.batchPredictionJobs#OutputConfig.FIELDS.predictions_format` 包含預測。若任何執行個體的預測失敗（部分或完全失敗），則會另外建立 `errors_0001.<extension>`、`errors_0002.<extension>`、…、`errors_N.<extension>` 等檔案（N 取決於預測失敗總數）。這些檔案包含失敗的執行個體（依其結構描述），後面再加上額外的 `error` 欄位，其值為僅包含 `code` 與 `message` 欄位的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Status`。
`bigqueryDestination` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/BigQueryDestination`)`` 輸出應寫入的 BigQuery 專案或資料集位置。若提供專案，會建立名為 `prediction_<model-display-name>_<job-create-time>` 的新資料集，其中名稱會改為與 BigQuery 資料集名稱相容（例如，大多數特殊字元會變成底線），時間戳記採用 YYYY_MM_DDThh_mm_ss_sssZ「以 ISO-8601 為基礎」的格式。資料集中會建立兩個資料表：`predictions` 與 `errors`。若 Model 同時定義了 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/PredictSchemata#FIELDS.instance_schema_uri` 與 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/PredictSchemata#FIELDS.parameters_schema_uri` 結構描述，則資料表的資料欄如下：`predictions` 資料表包含預測成功的執行個體，其資料欄為 Model 執行個體與預測結構描述的串連。`errors` 資料表包含預測失敗的資料列，其資料欄為依執行個體結構描述的執行個體資料欄，後面再加上單一「errors」資料欄，其值為以 STRUCT 表示、僅包含 `code` 與 `message` 的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Status`。
`vertexMultimodalDatasetDestination` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.batchPredictionJobs#VertexMultimodalDatasetDestination`)`` 將為輸出建立的 Vertex Multimodal 資料集詳細資料。
互斥欄位清單結束。

| JSON 表示法 |
|---|
| | ``` { "predictionsFormat": string, // destination "gcsDestination": { object (`GcsDestination`) }, "bigqueryDestination": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/BigQueryDestination`) }, "vertexMultimodalDatasetDestination": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.batchPredictionJobs#VertexMultimodalDatasetDestination`) } // Union type } ``` | |

## VertexMultimodalDatasetDestination

Vertex Multimodal 資料集輸出的詳細資料。
欄位 `bigqueryDestination` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/BigQueryDestination`)`` 選填。將為輸出 Multimodal 資料集建立的底層 BigQuery 資料表目的地。若未指定，BigQuery 資料表將建立於預設 BigQuery 資料集中。
`displayName` `string` 選填。輸出資料集的顯示名稱。

| JSON 表示法 |
|---|
| | ``` { "bigqueryDestination": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/BigQueryDestination`) }, "displayName": string } ``` | |

## ManualBatchTuningParameters

手動批次調整參數。
欄位 `batchSize` `integer` 不可變更。每次批次提供給機器副本的記錄（例如執行個體）數量。設定此參數時應考量機器類型與單一記錄的大小；較高的值可加快批次作業的執行速度，但過高的值會導致整個批次無法放入機器的記憶體，進而使整個作業失敗。預設值為 64。

| JSON 表示法 |
|---|
| | ``` { "batchSize": integer } ``` | |

## OutputInfo

進一步描述此作業的輸出。補充 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.batchPredictionJobs#BatchPredictionJob.FIELDS.output_config`。
欄位 `bigqueryOutputTable` `string` 僅供輸出。建立的 BigQuery 資料表名稱，格式為 `predictions_<timestamp>`，預測輸出會寫入其中。例如，可供 UI 用來產生 BigQuery 輸出路徑。
`output_location` `Union type` 預測輸出寫入的輸出位置。以下為互斥欄位清單。在回應中，最多只會設定其中一個欄位： `gcsOutputDirectory` `string` 僅供輸出。建立的 Cloud Storage 目錄完整路徑，預測輸出會寫入其中。
`bigqueryOutputDataset` `string` 僅供輸出。建立的 BigQuery 資料集路徑，格式為 `bq://projectId.bqDatasetId`，預測輸出會寫入其中。
`vertexMultimodalDatasetName` `string` 僅供輸出。建立的 Vertex 代管資料集資源名稱，預測輸出會寫入其中。格式：`projects/{project}/locations/{location}/datasets/{dataset}`
互斥欄位清單結束。

| JSON 表示法 |
|---|
| | ``` { "bigqueryOutputTable": string, // output_location "gcsOutputDirectory": string, "bigqueryOutputDataset": string, "vertexMultimodalDatasetName": string // Union type } ``` | |

## ResourcesConsumed

關於資源消耗的統計資訊。
欄位 `replicaHours` `number` 僅供輸出。使用的副本時數。請注意，許多副本可能平行執行，此外任何工作都可能排隊一段時間。因此，此值與實際經過時間並無嚴格關聯。

| JSON 表示法 |
|---|
| | ``` { "replicaHours": number } ``` | |

## CompletionStats

批次處理多個實體（例如 DataItems 或結構化資料列）的成功與錯誤統計資料。
欄位 `successfulCount` `string (https://developers.google.com/discovery/v1/type-format format)` 僅供輸出。已成功處理的實體數量。
`failedCount` `string (https://developers.google.com/discovery/v1/type-format format)` 僅供輸出。遇到任何錯誤的實體數量。
`incompleteCount` `string (https://developers.google.com/discovery/v1/type-format format)` 僅供輸出。當遇到足夠多的錯誤時，作業、管線或作業可能會整體失敗。以下為尚未完成處理（無論是成功或失敗狀態）的實體數量。若數量未知（例如，作業在收集到實體總數之前即失敗），則設為 -1。
`successfulForecastPointCount` `string (https://developers.google.com/discovery/v1/type-format format)` 僅供輸出。預測模型產生的成功預測點數量。僅供預測批次預測使用。

| JSON 表示法 |
|---|
| | ``` { "successfulCount": string, "failedCount": string, "incompleteCount": string, "successfulForecastPointCount": string } ``` | |

## ModelMonitoringConfig

用於 Batch Prediction Job 的模型監控設定。
欄位 `objectiveConfigs[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelMonitoringObjectiveConfig`)`` 模型監控目標設定。
`alertConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelMonitoringAlertConfig`)`` 模型監控的快訊設定。
`analysisInstanceSchemaUri` `string` Cloud Storage 中描述您希望 Tensorflow Data Validation（TFDV）分析的單一執行個體格式的 YAML 結構描述檔案 URI。

若預測執行個體與 TFDV 執行個體之間有任何資料類型差異，可使用此欄位覆寫結構描述。對於以 Agent Platform 訓練的模型，必須設定此欄位，因為預測執行個體中的所有欄位都會格式化為字串。
`statsAnomaliesBaseDirectory` ``object (`GcsDestination`)`` 供批次預測模型監控傾印統計資料與異常的 Google Cloud Storage 位置。若未提供，將在客戶專案中建立資料夾，以存放統計資料與異常。

| JSON 表示法 |
|---|
| | ``` { "objectiveConfigs": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelMonitoringObjectiveConfig`) } ], "alertConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelMonitoringAlertConfig`) }, "analysisInstanceSchemaUri": string, "statsAnomaliesBaseDirectory": { object (`GcsDestination`) } } ``` | |

## ModelMonitoringStatsAnomalies

由 Model Monitoring 產生的統計資料與異常。
欄位 `objective` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.batchPredictionJobs#ModelDeploymentMonitoringObjectiveType`)`` 這些統計資料與異常所屬的 Model Monitoring 目標。
`deployedModelId` `string` 已部署模型的 ID。
`anomalyCount` `integer` 所有統計資料中的異常數量。
`featureStats[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.batchPredictionJobs#FeatureHistoricStatsAnomalies`)`` 針對所有特徵產生的歷史統計資料與異常清單。

| JSON 表示法 |
|---|
| | ``` { "objective": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.batchPredictionJobs#ModelDeploymentMonitoringObjectiveType`), "deployedModelId": string, "anomalyCount": integer, "featureStats": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.batchPredictionJobs#FeatureHistoricStatsAnomalies`) } ] } ``` | |

## ModelDeploymentMonitoringObjectiveType

Model Monitoring 目標類型。

| 列舉 ||
|---|---
| `MODEL_DEPLOYMENT_MONITORING_OBJECTIVE_TYPE_UNSPECIFIED` | 預設值，不應設定。 |
| `RAW_FEATURE_SKEW` | 原始特徵值的統計資料，用於偵測訓練與預測資料集之間的偏斜。 |
| `RAW_FEATURE_DRIFT` | 原始特徵值的統計資料，用於偵測服務與預測資料集之間的漂移。 |
| `FEATURE_ATTRIBUTION_SKEW` | 特徵歸因分數，用於偵測訓練與預測資料集之間的偏斜。 |
| `FEATURE_ATTRIBUTION_DRIFT` | 特徵歸因分數，用於偵測在不同時間範圍內收集的預測資料集之間的偏斜。 |

## FeatureHistoricStatsAnomalies

特定特徵的歷史統計資料（與異常）。
欄位 `featureDisplayName` `string` 特徵的顯示名稱。
`threshold` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ThresholdConfig`)`` 異常偵測的閾值。
`trainingStats` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FeatureStatsAnomaly`)`` 針對訓練資料集計算的統計資料。
`predictionStats[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FeatureStatsAnomaly`)`` 由不同時間範圍的預測資料集產生的歷史統計資料清單。

| JSON 表示法 |
|---|
| | ``` { "featureDisplayName": string, "threshold": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ThresholdConfig`) }, "trainingStats": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FeatureStatsAnomaly`) }, "predictionStats": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FeatureStatsAnomaly`) } ] } ``` | |

| ## 方法 ||
|---|---|
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.batchPredictionJobs/cancel` | 取消 BatchPredictionJob。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.batchPredictionJobs/create` | 建立 BatchPredictionJob。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.batchPredictionJobs/delete` | 刪除 BatchPredictionJob。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.batchPredictionJobs/get` | 取得 BatchPredictionJob |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.batchPredictionJobs/list` | 列出某個位置中的 BatchPredictionJobs。 |
