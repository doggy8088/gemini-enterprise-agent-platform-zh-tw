---
title: "REST 資源：projects.locations.modelDeploymentMonitoringJobs"
original_title: "REST Resource: projects.locations.modelDeploymentMonitoringJobs"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelDeploymentMonitoringJobs"
lastmod: "2026-06-09T17:56:45+00:00"
---

# REST 資源：projects.locations.modelDeploymentMonitoringJobs

## 資源：ModelDeploymentMonitoringJob

代表一項定期執行的工作，用於監控端點中已部署的模型。它會分析記錄的訓練 \& 預測資料，以偵測任何異常行為。
欄位 `name` `string` 僅供輸出。ModelDeploymentMonitoringJob 的資源名稱。
`displayName` `string` 必填。使用者定義的 ModelDeploymentMonitoringJob 名稱。名稱最長可為 128 個字元，可由任何 UTF-8 字元組成。ModelDeploymentMonitoringJob 的顯示名稱。
`endpoint` `string` 必填。端點資源名稱。格式：`projects/{project}/locations/{location}/endpoints/{endpoint}`
`state` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/JobState`)`` 僅供輸出。監控工作的詳細狀態。工作仍在建立時，狀態為 'PENDING'。工作建立成功後，狀態為 'RUNNING'。暫停工作時，狀態為 'PAUSED'。恢復工作時，狀態會回到 'RUNNING'。
`scheduleState` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelDeploymentMonitoringJobs#MonitoringScheduleState`)`` 僅供輸出。監控工作處於 Running 狀態時的排程狀態。
`latestMonitoringPipelineMetadata` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelDeploymentMonitoringJobs#LatestMonitoringPipelineMetadata`)`` 僅供輸出。最近觸發的監控管道中繼資料。
`modelDeploymentMonitoringObjectiveConfigs[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelDeploymentMonitoringJobs#ModelDeploymentMonitoringObjectiveConfig`)`` 必填。監控目標的設定。這是每個 DeployedModel 的設定。每個 DeployedModel 都需要分別設定。
`modelDeploymentMonitoringScheduleConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelDeploymentMonitoringJobs#ModelDeploymentMonitoringScheduleConfig`)`` 必填。執行監控工作的排程設定。
`loggingSamplingStrategy` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/SamplingStrategy`)`` 必填。記錄的取樣策略。
`modelMonitoringAlertConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelMonitoringAlertConfig`)`` 模型監控的快訊設定。
`predictInstanceSchemaUri` `string` 描述單一執行個體格式的 YAML 結構描述檔案 URI，這些執行個體會提供給此端點的預測（與解釋）設定格式。若未設定，我們會從收集的預測請求產生預測結構描述。
`samplePredictInstance` ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` 預測執行個體範例，格式與 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints/predict#body.request_body.FIELDS.instances` 相同，可設為 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelDeploymentMonitoringJobs#ModelDeploymentMonitoringJob.FIELDS.predict_instance_schema_uri` 的替代項目。若未設定，我們會從收集的預測請求產生預測結構描述。
`analysisInstanceSchemaUri` `string` 描述您希望 Tensorflow Data Validation（TFDV）分析的單一執行個體格式的 YAML 結構描述檔案 URI。

若此欄位為空，所有特徵資料類型都會從 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelDeploymentMonitoringJobs#ModelDeploymentMonitoringJob.FIELDS.predict_instance_schema_uri` 推斷，意思是 TFDV 會使用與預測請求／回應完全相同格式（資料類型）的資料。若預測執行個體與 TFDV 執行個體之間有任何資料類型差異，可使用此欄位覆寫結構描述。對於以 Agent Platform 訓練的模型，必須設定此欄位，因為預測執行個體中的所有欄位都會格式化為字串。
`bigqueryTables[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelDeploymentMonitoringJobs#ModelDeploymentMonitoringBigQueryTable`)`` 僅供輸出。為客戶專案中此工作建立的 BigQuery 資料表。客戶可以自行查詢 \& 分析。最多可能有 4 個記錄資料表：1. 訓練資料記錄預測請求／回應 2. 服務資料記錄預測請求／回應
`logTtl` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#duration` format)`` 使用者專案中儲存記錄的 BigQuery 資料表的 TTL。一天是 TTL 的基本單位，我們會取 TTL/86400（一日）的無條件進位值。例如 { second: 3600} 表示 TTL = 1 天。

以秒為單位的持續時間，最多九位小數，以 '`s`' 結尾。範例：`"3.5s"`。
`labels` `map (key: string, value: string)` 含有使用者定義中繼資料的標籤，用於組織您的 ModelDeploymentMonitoringJob。

標籤鍵與值不得超過 64 個字元（Unicode 碼位），只能包含小寫字母、數字字元、底線與連字號。允許國際字元。

如需更多資訊與標籤範例，請參閱 <https://goo.gl/xmQnxf>。
`createTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 ModelDeploymentMonitoringJob 建立的時間。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的位移也接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`updateTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 ModelDeploymentMonitoringJob 最近一次更新的時間。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的位移也接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`nextScheduleTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此監控管道下一次排定執行的時間。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的位移也接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`statsAnomaliesBaseDirectory` ``object (`GcsDestination`)`` 統計資料異常的基準資料夾路徑。
`encryptionSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/EncryptionSpec`)`` ModelDeploymentMonitoringJob 的客戶自管加密金鑰規格。若設定此項目，此 ModelDeploymentMonitoringJob 及其所有子資源都將由這個金鑰保護。
`enableMonitoringPipelineLogs` `boolean` 若設為 true，排定的監控管道記錄會傳送至 Google Cloud Logging，包括管道狀態與偵測到的異常。請注意，這些記錄會產生費用，適用 [Cloud Logging 定價](https://cloud.google.com/logging#pricing)。
`error` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Status`)`` 僅供輸出。僅在工作狀態為 `JOB_STATE_FAILED` 或 `JOB_STATE_CANCELLED` 時填入。
`satisfiesPzs` `boolean` 僅供輸出。保留供日後使用。
`satisfiesPzi` `boolean` 僅供輸出。保留供日後使用。

| JSON 表示法 |
|---|
| ``` { "name": string, "displayName": string, "endpoint": string, "state": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/JobState`), "scheduleState": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelDeploymentMonitoringJobs#MonitoringScheduleState`), "latestMonitoringPipelineMetadata": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelDeploymentMonitoringJobs#LatestMonitoringPipelineMetadata`) }, "modelDeploymentMonitoringObjectiveConfigs": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelDeploymentMonitoringJobs#ModelDeploymentMonitoringObjectiveConfig`) } ], "modelDeploymentMonitoringScheduleConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelDeploymentMonitoringJobs#ModelDeploymentMonitoringScheduleConfig`) }, "loggingSamplingStrategy": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/SamplingStrategy`) }, "modelMonitoringAlertConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelMonitoringAlertConfig`) }, "predictInstanceSchemaUri": string, "samplePredictInstance": value, "analysisInstanceSchemaUri": string, "bigqueryTables": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelDeploymentMonitoringJobs#ModelDeploymentMonitoringBigQueryTable`) } ], "logTtl": string, "labels": { string: string, ... }, "createTime": string, "updateTime": string, "nextScheduleTime": string, "statsAnomaliesBaseDirectory": { object (`GcsDestination`) }, "encryptionSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/EncryptionSpec`) }, "enableMonitoringPipelineLogs": boolean, "error": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Status`) }, "satisfiesPzs": boolean, "satisfiesPzi": boolean } ``` |

## MonitoringScheduleState

指定監控管道的狀態。

| 列舉 ||
|---|---|
| `MONITORING_SCHEDULE_STATE_UNSPECIFIED` | 未指定狀態。 |
| `PENDING` | 管道已接手，等待執行。 |
| `OFFLINE` | 管道已離線，將排定於下一次執行。 |
| `RUNNING` | 管道執行中。 |

## LatestMonitoringPipelineMetadata

最近監控管道的所有中繼資料。
欄位 `runTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 與此次執行相關的最近監控管道的時間。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的位移也接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`status` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Status`)`` 最近監控管道的狀態。

| JSON 表示法 |
|---|
| ``` { "runTime": string, "status": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Status`) } } ``` |

## ModelDeploymentMonitoringObjectiveConfig

ModelDeploymentMonitoringObjectiveConfig 包含 deployedModelId 與 ModelMonitoringObjectiveConfig 的配對。
欄位 `deployedModelId` `string` 目標設定的 DeployedModel ID。
`objectiveConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelMonitoringObjectiveConfig`)`` 此已部署模型的模型監控工作的目標設定。

| JSON 表示法 |
|---|
| ``` { "deployedModelId": string, "objectiveConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelMonitoringObjectiveConfig`) } } ``` |

## ModelDeploymentMonitoringScheduleConfig

排程監控工作的設定。
欄位 `monitorInterval` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#duration` format)`` 必填。模型監控工作的排程間隔。此間隔會無條件進位至下一個完整小時。此欄位定義監控工作的觸發頻率。

以秒為單位的持續時間，最多九位小數，以 '`s`' 結尾。範例：`"3.5s"`。
`monitorWindow` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#duration` format)`` 每個預測資料集中納入的預測資料時間窗口。此窗口指定每次執行應從歷史模型結果收集資料的時間長度。若未設定，將使用 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelDeploymentMonitoringJobs#ModelDeploymentMonitoringScheduleConfig.FIELDS.monitor_interval`。例如，若目前的截止時間為 2022-01-08 14:30:00，且 monitorWindow 設為 3600，則會擷取並彙總 2022-01-08 13:30:00 至 2022-01-08 14:30:00 的資料，以計算監控統計資料。

以秒為單位的持續時間，最多九位小數，以 '`s`' 結尾。範例：`"3.5s"`。

| JSON 表示法 |
|---|
| ``` { "monitorInterval": string, "monitorWindow": string } ``` |

## ModelDeploymentMonitoringBigQueryTable

ModelDeploymentMonitoringBigQueryTable 會指定 BigQuery 資料表名稱，以及儲存在此資料表中的記錄的一些資訊。
欄位 `logSource` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelDeploymentMonitoringJobs#LogSource`)`` 記錄的來源。
`logType` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelDeploymentMonitoringJobs#LogType`)`` 記錄所屬的流量類型。
`bigqueryTablePath` `string` 建立用於儲存記錄的 BigQuery 資料表。客戶可以自行查詢 \& 分析。格式：`bq://<projectId>.model_deployment_monitoring_<endpointId>.<tolower(logSource)>_<tolower(logType)>`
`requestResponseLoggingSchemaVersion` `string` 僅供輸出。請求／回應記錄 BigQuery 資料表的結構描述版本。若未設定，預設為 v1。

| JSON 表示法 |
|---|
| ``` { "logSource": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelDeploymentMonitoringJobs#LogSource`), "logType": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelDeploymentMonitoringJobs#LogType`), "bigqueryTablePath": string, "requestResponseLoggingSchemaVersion": string } ``` |

## LogSource

指出記錄的來源。

| 列舉 ||
|---|---|
| `LOG_SOURCE_UNSPECIFIED` | 未指定來源。 |
| `TRAINING` | 來自訓練資料集的記錄。 |
| `SERVING` | 來自服務流量的記錄。 |

## LogType

指出記錄屬於何種流量類型。

| 列舉 ||
|---|---|
| `LOG_TYPE_UNSPECIFIED` | 未指定類型。 |
| `PREDICT` | 預測記錄。 |
| `EXPLAIN` | 解釋記錄。 |

| ## 方法 ||
|---|---|
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelDeploymentMonitoringJobs/create` | 建立 ModelDeploymentMonitoringJob。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelDeploymentMonitoringJobs/delete` | 刪除 ModelDeploymentMonitoringJob。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelDeploymentMonitoringJobs/get` | 取得 ModelDeploymentMonitoringJob。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelDeploymentMonitoringJobs/list` | 列出某個 Location 中的 ModelDeploymentMonitoringJobs。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelDeploymentMonitoringJobs/patch` | 更新 ModelDeploymentMonitoringJob。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelDeploymentMonitoringJobs/pause` | 暫停 ModelDeploymentMonitoringJob。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelDeploymentMonitoringJobs/resume` | 恢復已暫停的 ModelDeploymentMonitoringJob。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelDeploymentMonitoringJobs/searchModelDeploymentMonitoringStatsAnomalies` | 搜尋在指定時間窗口內產生的模型監控統計資料。 |
