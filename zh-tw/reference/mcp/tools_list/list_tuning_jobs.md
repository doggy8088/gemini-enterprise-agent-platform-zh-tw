---
title: "MCP 工具參考：aiplatform.googleapis.com"
original_title: "MCP Tools Reference: aiplatform.googleapis.com"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs"
lastmod: "2026-07-30T18:17:57+00:00"
---

# MCP 工具參考：aiplatform.googleapis.com

## Tool: `list_tuning_jobs`

列出指定 Google Cloud 位置中的所有 GenAI 微調工作。微調工作用於透過使用者提供的資料集進行訓練，調整基礎模型（例如 Gemini），使其在特定工作中表現更佳。使用此工具監控專案中各項微調工作的狀態與進度。格式：'projects/{project_id}/locations/{region}'。重要：{region} 請使用目前上下文視窗中指定的區域。如果未指定區域，請提示使用者提供區域。請勿使用 'global'。

下列範例示範如何使用 `curl` 呼叫 `list_tuning_jobs` MCP 工具。

| Curl 請求 |
|---|
| ```bash curl --location 'https://aiplatform.googleapis.com/mcp/generate' \ --header 'content-type: application/json' \ --header 'accept: application/json, text/event-stream' \ --data '{ "method": "tools/call", "params": { "name": "list_tuning_jobs", "arguments": { // provide these details according to the tool's MCP specification } }, "jsonrpc": "2.0", "id": 1 }' ``` |

## 輸入結構描述

`GenAiTuningService.ListTuningJobs` 的請求訊息。

### ListTuningJobsRequest

| JSON 表示法 |
|---|
| ``` { "parent": string, "filter": string, "pageSize": integer, "pageToken": string } ``` |

| 欄位 ||
|---|---|
| `parent` | `string` 必填。要從中列出微調工作的位置資源名稱。格式： `projects/{project}/locations/{location}` |
| `filter` | `string` 選填。標準清單篩選條件。|
| `pageSize` | `integer` 選填。標準清單頁面大小。|
| `pageToken` | `string` 選填。標準清單頁面 token。通常透過前一次 `GenAiTuningService.ListTuningJobs` 呼叫的 `ListTuningJobsResponse.next_page_token` 取得。|

## 輸出結構描述

`GenAiTuningService.ListTuningJobs` 的回應訊息。

### ListTuningJobsResponse

| JSON 表示法 |
|---|
| ``` { "tuningJobs": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs#Output.Schema.TuningJob`) } ], "nextPageToken": string } ``` |

| 欄位 ||
|---|---|
| `tuningJobs[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs#Output.Schema.TuningJob`)`` 符合請求的微調工作。|
| `nextPageToken` | `string` 用於擷取下一頁結果的 token。請在後續 \[GenAiTuningService.ListTuningJobs\] 呼叫中傳入此 token，以擷取下一頁結果。|

### TuningJob

| JSON 表示法 |
|---|
| ``` { "name": string, "tunedModelDisplayName": string, "description": string, "state": enum (`JobState`), "createTime": string, "startTime": string, "endTime": string, "updateTime": string, "error": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Output.Schema.Status`) }, "labels": { string: string, ... }, "experiment": string, "tunedModel": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs#Output.Schema.TunedModel`) }, "tuningDataStats": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs#Output.Schema.TuningDataStats`) }, "encryptionSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.EncryptionSpec`) }, "serviceAccount": string, // Union field `source_model` can be only one of the following: "baseModel": string, "preTunedModel": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs#Output.Schema.PreTunedModel`) } // End of list of possible types for union field `source_model`. // Union field `tuning_spec` can be only one of the following: "supervisedTuningSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs#Output.Schema.SupervisedTuningSpec`) } // End of list of possible types for union field `tuning_spec`. } ``` |

| 欄位 ||
|---|---|
| `name` | `string` 僅供輸出。識別碼。TuningJob 的資源名稱。格式： `projects/{project}/locations/{location}/tuningJobs/{tuning_job}` |
| `tunedModelDisplayName` | `string` 選填。 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.Model`的顯示名稱。名稱長度上限為 128 個字元，可由任何 UTF-8 字元組成。對於持續微調，tuned_model_display_name 預設會使用與預微調模型相同的顯示名稱。如果提供新的顯示名稱，微調工作會建立新模型，而非新版本。|
| `description` | `string` 選填。 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs#Output.Schema.TuningJob` 的描述。|
| `state` | ``enum (`JobState`)`` 僅供輸出。工作的詳細狀態。|
| `createTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs#Output.Schema.TuningJob` 建立的時間。使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的偏移量也可以接受。範例： `"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。|
| `startTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs#Output.Schema.TuningJob` 首次進入 `JOB_STATE_RUNNING` 狀態的時間。使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的偏移量也可以接受。範例： `"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。|
| `endTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。TuningJob 進入下列任一 `JobStates`： `JOB_STATE_SUCCEEDED`、`JOB_STATE_FAILED`、`JOB_STATE_CANCELLED`、`JOB_STATE_EXPIRED`。使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的偏移量也可以接受。範例： `"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。|
| `updateTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs#Output.Schema.TuningJob` 最近一次更新的時間。使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的偏移量也可以接受。範例： `"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。|
| `error` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Output.Schema.Status`)`` 僅供輸出。僅在工作狀態為 `JOB_STATE_FAILED` 或 `JOB_STATE_CANCELLED`。|
| `labels` | `map (key: string, value: string)` 選填。使用者定義中繼資料的標籤，用於整理 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs#Output.Schema.TuningJob` 以及產生的資源，例如 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.Model` 與 `Endpoint`。標籤鍵與值的長度不得超過 64 個字元（Unicode 碼位），只能包含小寫字母、數字字元、底線與破折號。允許使用國際字元。請參閱 <https://goo.gl/xmQnxf> ，以取得更多標籤資訊與範例。物件包含 `"key": value` 鍵值組的清單。範例： `{ "name": "wrench", "mass": "1.3kg", "count": "3" }`。|
| `experiment` | `string` 僅供輸出。與此 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs#Output.Schema.TuningJob`相關聯的 Experiment。|
| `tunedModel` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs#Output.Schema.TunedModel`)`` 僅供輸出。與此 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs#Output.Schema.TuningJob`相關聯的微調模型資源。|
| `tuningDataStats` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs#Output.Schema.TuningDataStats`)`` 僅供輸出。與此 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs#Output.Schema.TuningJob`相關聯的微調資料統計資料。|
| `encryptionSpec` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.EncryptionSpec`)`` TuningJob 的客戶代管加密金鑰選項。如果已設定，TuningJob 建立的所有資源都會使用提供的加密金鑰加密。|
| `serviceAccount` | `string` tuningJob 工作負載執行時使用的服務帳戶。如果未指定，將使用專案中的 Agent Platform Secure Fine-Tuned Service Agent。請參閱 <https://cloud.google.com/iam/docs/service-agents#vertex-ai-secure-fine-tuning-service-agent> 啟動管道的使用者必須具備 `iam.serviceAccounts.actAs` 對此服務帳戶的權限。|
| Union field `source_model`。 `source_model` 只能是下列其中之一：||
| `baseModel` | `string` 正在微調的基礎模型。請參閱 [支援的模型](https://cloud.google.com/vertex-ai/generative-ai/docs/model-reference/tuning#supported_models)。|
| `preTunedModel` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs#Output.Schema.PreTunedModel`)`` 持續微調用的預微調模型。|
| Union field `tuning_spec`。 `tuning_spec` 只能是下列其中之一：||
| `supervisedTuningSpec` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs#Output.Schema.SupervisedTuningSpec`)`` 監督式微調的微調規格。|

### PreTunedModel

| JSON 表示法 |
|---|
| ``` { "tunedModelName": string, "checkpointId": string, "baseModel": string } ``` |

| 欄位 ||
|---|---|
| `tunedModelName` | `string` Model 的資源名稱。例如，具有指定版本 ID 或別名的模型資源名稱： `projects/{project}/locations/{location}/models/{model}@{version_id}` `projects/{project}/locations/{location}/models/{model}@{alias}` 或者，省略版本 ID 以使用預設版本： `projects/{project}/locations/{location}/models/{model}` |
| `checkpointId` | `string` 選填。來源檢查點 ID。如果未指定，將使用預設檢查點。|
| `baseModel` | `string` 僅供輸出。此 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs#Output.Schema.PreTunedModel` 所調校自的基礎模型名稱。|

### SupervisedTuningSpec

| JSON 表示法 |
|---|
| ``` { "trainingDatasetUri": string, "validationDatasetUri": string, "hyperParameters": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs#Output.Schema.SupervisedHyperParameters`) }, "exportLastCheckpointOnly": boolean } ``` |

| 欄位 ||
|---|---|
| `trainingDatasetUri` | `string` 必填。微調用的訓練資料集。資料集可指定為 Cloud Storage 中 JSONL 檔案的路徑，或 Vertex Multimodal Dataset 的資源名稱。|
| `validationDatasetUri` | `string` 選填。微調用的驗證資料集。資料集可指定為 Cloud Storage 中 JSONL 檔案的路徑，或 Vertex Multimodal Dataset 的資源名稱。|
| `hyperParameters` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs#Output.Schema.SupervisedHyperParameters`)`` 選填。SFT 的超參數。|
| `exportLastCheckpointOnly` | `boolean` 選填。如果設為 true，停用 SFT 的中繼檢查點，僅匯出最後一個檢查點。否則，啟用 SFT 的中繼檢查點。預設為 false。|

### SupervisedHyperParameters

| JSON 表示法 |
|---|
| ``` { "epochCount": string, "learningRateMultiplier": number, "adapterSize": enum (`AdapterSize`) } ``` |

| 欄位 ||
|---|---|
| `epochCount` | `string (https://developers.google.com/discovery/v1/type-format format)` 選填。模型在訓練期間完整遍歷整個訓練資料集的次數。|
| `learningRateMultiplier` | `number` 選填。用於調整預設學習速率的乘數。與 `learning_rate`。此功能僅適用於 1P 模型。|
| `adapterSize` | ``enum (`AdapterSize`)`` 選填。微調用的轉接器大小。|

### Timestamp

| JSON 表示法 |
|---|
| ``` { "seconds": string, "nanos": integer } ``` |

| 欄位 ||
|---|---|
| `seconds` | `string (https://developers.google.com/discovery/v1/type-format format)` 表示自 Unix 紀元 1970-01-01T00:00:00Z 起算的 UTC 時間秒數。必須介於 -62135596800 與 253402300799 之間（含）（相當於 0001-01-01T00:00:00Z 至 9999-12-31T23:59:59Z）。|
| `nanos` | `integer` 以奈秒解析度表示的非負秒小數。此欄位是持續時間的奈秒部分，而非秒數的替代值。帶有小數的負秒數值仍必須具有向前計時的非負 nanos 值。必須介於 0 與 999,999,999 之間（含）。|

### Status

| JSON 表示法 |
|---|
| ``` { "code": integer, "message": string, "details": [ { "@type": string, field1: ..., ... } ] } ``` |

| 欄位 ||
|---|---|
| `code` | `integer` 狀態碼，應為 `google.rpc.Code`的列舉值。|
| `message` | `string` 供開發人員閱讀的錯誤訊息，應以英文撰寫。任何供使用者閱讀的錯誤訊息都應本地化，並以 `google.rpc.Status.details` 欄位傳送，或由用戶端本地化。|
| `details[]` | `object` 承載錯誤詳細資訊的訊息清單。API 可使用一組通用的訊息類型。包含任意類型欄位的物件。額外的欄位 `"@type"` 包含用於識別類型的 URI。範例： `{ "id": 1234, "@type": "types.example.com/standard/id" }`。|

### Any

| JSON 表示法 |
|---|
| ``` { "typeUrl": string, "value": string } ``` |

| 欄位 ||
|---|---|
| `typeUrl` | `string` 使用由結尾為斜線的前置詞與完整類型名稱組成的 URI 參照，識別已序列化的 Protobuf 訊息類型。範例：type.googleapis.com/google.protobuf.StringValue 此字串必須至少包含一個 `/` 字元，且最後一個 `/` 必須是標準形式、不含前導圓點的完整類型名稱。請勿在這些 URI 參照上寫入配置，以免用戶端嘗試聯繫它們。前置詞可任意指定，Protobuf 實作預期會直接去除最後一個 `/` 之前的所有內容，以識別類型。 `type.googleapis.com/` 是某些舊版實作要求的常見預設前置詞。此前置詞並不表示類型的來源，且包含它的 URI 預期不會回應任何請求。所有類型網址字串都必須是合法的 URI 參照，並有額外限制（就文字格式而言）：參照內容只能由英數字元、百分比編碼跳脫字元，以及下列集合中的字元組成（不含外層反引號）： `/-.~_!$&()*+,;=`。儘管我們允許百分比編碼，實作不應將其反跳脫，以免與現有剖析器混淆。例如， `type.googleapis.com%2FFoo` 應予以拒絕。在原始設計中， `Any`，當時曾考慮在這些類型網址上啟動類型解析服務，但 Protobuf 從未實作，且認為聯繫這些網址有問題並有潛在安全疑慮。請勿嘗試聯繫類型網址。|
| `value` | `string (https://developers.google.com/discovery/v1/type-format format)` 保存由 type_url 描述的類型的 Protobuf 序列化內容。base64 編碼的字串。|

### LabelsEntry

| JSON 表示法 |
|---|
| ``` { "key": string, "value": string } ``` |

| 欄位 ||
|---|---|
| `key` | `string` |
| `value` | `string` |

### TunedModel

| JSON 表示法 |
|---|
| ``` { "model": string, "endpoint": string, "checkpoints": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs#Output.Schema.TunedModelCheckpoint`) } ] } ``` |

| 欄位 ||
|---|---|
| `model` | `string` 僅供輸出。TunedModel 的資源名稱。格式： `projects/{project}/locations/{location}/models/{model}@{version_id}` 從基礎模型進行微調時，版本 ID 為 1。對於持續微調，如果提供的 tuned_model_display_name 已設定且與父系模型的顯示名稱不同，微調模型將具有版本為 1 的新父系模型。否則，版本 ID 會從父系模型中最後一個版本 ID 遞增 1。例如， `projects/{project}/locations/{location}/models/{model}@{last_version_id + 1}` |
| `endpoint` | `string` 僅供輸出。Endpoint 的資源名稱。格式： `projects/{project}/locations/{location}/endpoints/{endpoint}`。|
| `checkpoints[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs#Output.Schema.TunedModelCheckpoint`)`` 僅供輸出。與此 TunedModel 相關聯的檢查點。此欄位僅針對啟用中繼檢查點的微調工作填入。|

### TunedModelCheckpoint

| JSON 表示法 |
|---|
| ``` { "checkpointId": string, "epoch": string, "step": string, "endpoint": string } ``` |

| 欄位 ||
|---|---|
| `checkpointId` | `string` 檢查點的 ID。|
| `epoch` | `string (https://developers.google.com/discovery/v1/type-format format)` 檢查點的 epoch。|
| `step` | `string (https://developers.google.com/discovery/v1/type-format format)` 檢查點的步驟。|
| `endpoint` | `string` 檢查點部署到的 Endpoint 資源名稱。格式： `projects/{project}/locations/{location}/endpoints/{endpoint}`。|

### TuningDataStats

| JSON 表示法 |
|---|
| ``` { // Union field `tuning_data_stats` can be only one of the following: "supervisedTuningDataStats": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs#Output.Schema.SupervisedTuningDataStats`) } // End of list of possible types for union field `tuning_data_stats`. } ``` |

| 欄位 ||
|---|---|
| Union field `tuning_data_stats`。 `tuning_data_stats` 只能是下列其中之一：||
| `supervisedTuningDataStats` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs#Output.Schema.SupervisedTuningDataStats`)`` SFT 微調資料統計資料。|

### SupervisedTuningDataStats

| JSON 表示法 |
|---|
| ``` { "tuningDatasetExampleCount": string, "totalTuningCharacterCount": string, "totalBillableCharacterCount": string, "totalBillableTokenCount": string, "tuningStepCount": string, "userInputTokenDistribution": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs#Output.Schema.SupervisedTuningDatasetDistribution`) }, "userOutputTokenDistribution": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs#Output.Schema.SupervisedTuningDatasetDistribution`) }, "userMessagePerExampleDistribution": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs#Output.Schema.SupervisedTuningDatasetDistribution`) }, "userDatasetExamples": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs#Output.Schema.Content`) } ], "totalTruncatedExampleCount": string, "truncatedExampleIndices": [ string ], "droppedExampleReasons": [ string ] } ``` |

| 欄位 ||
|---|---|
| `tuningDatasetExampleCount` | `string (https://developers.google.com/discovery/v1/type-format format)` 僅供輸出。微調資料集中的範例數量。|
| `totalTuningCharacterCount` | `string (https://developers.google.com/discovery/v1/type-format format)` 僅供輸出。微調資料集中的微調字元數。|
| `totalBillableCharacterCount (deprecated)` | `string (https://developers.google.com/discovery/v1/type-format format)` > [!WARNING] > 此項目已淘汰！僅供輸出。微調資料集中可計費的字元數。|
| `totalBillableTokenCount` | `string (https://developers.google.com/discovery/v1/type-format format)` 僅供輸出。微調資料集中可計費的 token 數量。|
| `tuningStepCount` | `string (https://developers.google.com/discovery/v1/type-format format)` 僅供輸出。此 Tuning Job 的微調步驟數。|
| `userInputTokenDistribution` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs#Output.Schema.SupervisedTuningDatasetDistribution`)`` 僅供輸出。使用者輸入 token 的資料集分佈。|
| `userOutputTokenDistribution` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs#Output.Schema.SupervisedTuningDatasetDistribution`)`` 僅供輸出。使用者輸出 token 的資料集分佈。|
| `userMessagePerExampleDistribution` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs#Output.Schema.SupervisedTuningDatasetDistribution`)`` 僅供輸出。每個範例的訊息資料集分佈。|
| `userDatasetExamples[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs#Output.Schema.Content`)`` 僅供輸出。訓練資料集 uri 中的使用者訊息樣本。|
| `totalTruncatedExampleCount` | `string (https://developers.google.com/discovery/v1/type-format format)` 僅供輸出。資料集中遭到捨棄的範例數量。範例可能因下列原因遭到捨棄：token 過多、包含無效圖片、包含過多圖片等。|
| `truncatedExampleIndices[]` | `string (https://developers.google.com/discovery/v1/type-format format)` 僅供輸出。遭到捨棄的範例索引（從 1 開始）的部分樣本。|
| `droppedExampleReasons[]` | `string` 僅供輸出。對於 `truncated_example_indices`中的每個索引，範例遭到捨棄的使用者可見原因。|

### SupervisedTuningDatasetDistribution

| JSON 表示法 |
|---|
| ``` { "sum": string, "billableSum": string, "min": number, "max": number, "mean": number, "median": number, "p5": number, "p95": number, "buckets": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs#Output.Schema.DatasetBucket`) } ] } ``` |

| 欄位 ||
|---|---|
| `sum` | `string (https://developers.google.com/discovery/v1/type-format format)` 僅供輸出。給定母體值的總和。|
| `billableSum` | `string (https://developers.google.com/discovery/v1/type-format format)` 僅供輸出。給定母體中可計費值的總和。|
| `min` | `number` 僅供輸出。母體值的最小值。|
| `max` | `number` 僅供輸出。母體值的最大值。|
| `mean` | `number` 僅供輸出。母體值的算術平均數。|
| `median` | `number` 僅供輸出。母體值的中位數。|
| `p5` | `number` 僅供輸出。母體值的第 5 百分位數。|
| `p95` | `number` 僅供輸出。母體值的第 95 百分位數。|
| `buckets[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs#Output.Schema.DatasetBucket`)`` 僅供輸出。定義直方圖 bucket。|

### DatasetBucket

| JSON 表示法 |
|---|
| ``` { "count": number, "left": number, "right": number } ``` |

| 欄位 ||
|---|---|
| `count` | `number` 僅供輸出。bucket 中的值數量。|
| `left` | `number` 僅供輸出。bucket 的左界。|
| `right` | `number` 僅供輸出。bucket 的右界。|

### Content

| JSON 表示法 |
|---|
| ``` { "role": string, "parts": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs#Output.Schema.Part`) } ] } ``` |

| 欄位 ||
|---|---|
| `role` | `string` 選填。內容的產生者。必須為 'user' 或 'model'。如果未設定，服務預設為 'user'。|
| `parts[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs#Output.Schema.Part`)`` 必填。 `Part` 物件清單，組成單一訊息。訊息的 Parts 可能具有不同的 MIME 類型。 `Content` 訊息必須至少有一個 `Part`。|

### Part

| JSON 表示法 |
|---|
| ``` { "thought": boolean, "thoughtSignature": string, "mediaResolution": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs#Output.Schema.MediaResolution`) }, // Union field `data` can be only one of the following: "text": string, "inlineData": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs#Output.Schema.Blob`) }, "fileData": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs#Output.Schema.FileData`) }, "functionCall": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs#Output.Schema.FunctionCall`) }, "functionResponse": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs#Output.Schema.FunctionResponse`) }, "executableCode": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs#Output.Schema.ExecutableCode`) }, "codeExecutionResult": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs#Output.Schema.CodeExecutionResult`) } // End of list of possible types for union field `data`. // Union field `metadata` can be only one of the following: "videoMetadata": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs#Output.Schema.VideoMetadata`) } // End of list of possible types for union field `metadata`. } ``` |

| 欄位 ||
|---|---|
| `thought` | `boolean` 選填。表示 `part` 是否代表模型的思考過程或推理。|
| `thoughtSignature` | `string (https://developers.google.com/discovery/v1/type-format format)` 選填。思考的不透明簽章，可在後續請求中重複使用。base64 編碼的字串。|
| `mediaResolution` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs#Output.Schema.MediaResolution`)`` 每個部分的媒體解析度。輸入媒體的媒體解析度。|
| Union field `data`。 `data` 只能是下列其中之一：||
| `text` | `string` 選填。部分的文字內容。從 VSCode Gemini Code Assist 擴充功能傳送時，對 @提及項目的參照會轉換為 Markdown 粗體文字。例如 `@my-repo` 將轉換為 `**my-repo**` 並由 IDE 代理傳送。|
| `inlineData` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs#Output.Schema.Blob`)`` 選填。部分的內嵌資料內容。可用於在請求中納入圖片、音訊或影片。|
| `fileData` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs#Output.Schema.FileData`)`` 選填。部分的 URI 式資料。可用於納入 Google Cloud Storage 中的檔案。|
| `functionCall` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs#Output.Schema.FunctionCall`)`` 選填。模型傳回的預測函式呼叫。包含要呼叫的函式名稱與要傳遞的引數。|
| `functionResponse` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs#Output.Schema.FunctionResponse`)`` 選填。函式呼叫的結果。用於向模型提供其預測的函式呼叫結果。|
| `executableCode` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs#Output.Schema.ExecutableCode`)`` 選填。模型產生的程式碼，用於執行。|
| `codeExecutionResult` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs#Output.Schema.CodeExecutionResult`)`` 選填。執行 `ExecutableCode`的結果。|
| Union field `metadata`。 `metadata` 只能是下列其中之一：||
| `videoMetadata` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs#Output.Schema.VideoMetadata`)`` 選填。影片中繼資料。僅應在 inline_data 或 file_data 中提供影片資料時指定中繼資料。|

### Blob

| JSON 表示法 |
|---|
| ``` { "mimeType": string, "data": string, "displayName": string } ``` |

| 欄位 ||
|---|---|
| `mimeType` | `string` 必填。來源資料的 IANA 標準 MIME 類型。|
| `data` | `string (https://developers.google.com/discovery/v1/type-format format)` 必填。資料的原始位元組。base64 編碼的字串。|
| `displayName` | `string` 選填。blob 的顯示名稱。用於提供標籤或檔名以區分 blob。此欄位僅在 `PromptMessage` 用於提示詞管理時傳回。僅在 Gemini 呼叫中啟用伺服器端工具（`code_execution`、`google_search`、`url_context`）已啟用。|

### FileData

| JSON 表示法 |
|---|
| ``` { "mimeType": string, "fileUri": string, "displayName": string } ``` |

| 欄位 ||
|---|---|
| `mimeType` | `string` 必填。來源資料的 IANA 標準 MIME 類型。|
| `fileUri` | `string` 必填。Google Cloud Storage 中檔案的 URI。|
| `displayName` | `string` 選填。檔案的顯示名稱。用於提供標籤或檔名以區分檔案。此欄位僅在 `PromptMessage` 用於提示詞管理時傳回。僅在 Gemini 呼叫中啟用伺服器端工具（`code_execution`、`google_search`、`url_context`）已啟用。|

### FunctionCall

| JSON 表示法 |
|---|
| ``` { "name": string, "args": { object }, "partialArgs": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs#Output.Schema.PartialArg`) } ], "willContinue": boolean } ``` |

| 欄位 ||
|---|---|
| `name` | `string` 選填。要呼叫的函式名稱。相符於 `FunctionDeclaration.name`。|
| `args` | ``object (`https://protobuf.dev/reference/protobuf/google.protobuf#struct` format)`` 選填。JSON 物件格式的函式參數與值。請參閱 `FunctionDeclaration.parameters` ，以查看參數詳細資訊。|
| `partialArgs[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs#Output.Schema.PartialArg`)`` 選填。函式呼叫的部分引數值。如果已提供，代表以增量方式串流的引數／欄位。|
| `willContinue` | `boolean` 選填。這是否為 FunctionCall 的最後一部分。如果為 true，預期後面還會有另一個針對目前 FunctionCall 的部分訊息。|

### Struct

| JSON 表示法 |
|---|
| ``` { "fields": { string: value, ... } } ``` |

| 欄位 ||
|---|---|
| `fields` | ``map (key: string, value: value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format))`` 動態類型值的無序對應。物件包含 `"key": value` 鍵值組的清單。範例： `{ "name": "wrench", "mass": "1.3kg", "count": "3" }`。|

### FieldsEntry

| JSON 表示法 |
|---|
| ``` { "key": string, "value": value } ``` |

| 欄位 ||
|---|---|
| `key` | `string` |
| `value` | ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` |

### Value

| JSON 表示法 |
|---|
| ``` { // Union field `kind` can be only one of the following: "nullValue": null, "numberValue": number, "stringValue": string, "boolValue": boolean, "structValue": { object }, "listValue": array // End of list of possible types for union field `kind`. } ``` |

| 欄位 ||
|---|---|
| Union field `kind`。值的種類。 `kind` 只能是下列其中之一：||
| `nullValue` | `null` 代表 JSON `null`。|
| `numberValue` | `number` 代表 JSON 數字。不得為 `NaN`、`Infinity` 或 `-Infinity`，因為 JSON 不支援這些值。這也無法表示大型 Int64 值，因為 JSON 格式通常不在其數字類型中支援這些值。|
| `stringValue` | `string` 代表 JSON 字串。|
| `boolValue` | `boolean` 代表 JSON 布林值（`true` 或 `false` 的 JSON 字面值）。|
| `structValue` | ``object (`https://protobuf.dev/reference/protobuf/google.protobuf#struct` format)`` 代表 JSON 物件。|
| `listValue` | ``array (`https://protobuf.dev/reference/protobuf/google.protobuf#list-value` format)`` 代表 JSON 陣列。|

### ListValue

| JSON 表示法 |
|---|
| ``` { "values": [ value ] } ``` |

| 欄位 ||
|---|---|
| `values[]` | ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` 動態類型值的重複欄位。|

### PartialArg

| JSON 表示法 |
|---|
| ``` { "jsonPath": string, "willContinue": boolean, // Union field `delta` can be only one of the following: "nullValue": null, "numberValue": number, "stringValue": string, "boolValue": boolean // End of list of possible types for union field `delta`. } ``` |

| 欄位 ||
|---|---|
| `jsonPath` | `string` 必填。指向正在串流的引數的 JSON Path（RFC 9535）。 <https://datatracker.ietf.org/doc/html/rfc9535>。例如 "$.foo.bar\[0\].data"。|
| `willContinue` | `boolean` 選填。這是否不是同一 json_path 的最後一部分。如果為 true，預期後面還會有另一個針對目前 json_path 的 PartialArg 訊息。|
| Union field `delta`。正在串流的欄位值差異。 `delta` 只能是下列其中之一：||
| `nullValue` | `null` 選填。代表 null 值。|
| `numberValue` | `number` 選填。代表雙精度浮點數值。|
| `stringValue` | `string` 選填。代表字串值。|
| `boolValue` | `boolean` 選填。代表布林值。|

### FunctionResponse

| JSON 表示法 |
|---|
| ``` { "name": string, "response": { object }, "parts": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs#Output.Schema.FunctionResponsePart`) } ] } ``` |

| 欄位 ||
|---|---|
| `name` | `string` 必填。要呼叫的函式名稱。相符於 `FunctionDeclaration.name` 與 `FunctionCall.name`。|
| `response` | ``object (`https://protobuf.dev/reference/protobuf/google.protobuf#struct` format)`` 必填。JSON 物件格式的函式回應。使用 "output" 鍵指定函式輸出，並使用 "error" 鍵指定錯誤詳細資訊（如果有）。如果未指定 "output" 與 "error" 鍵，整個 "response" 會視為函式輸出。|
| `parts[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs#Output.Schema.FunctionResponsePart`)`` 選填。依序排列的 `Parts` ，構成函式回應。Parts 可能具有不同的 IANA MIME 類型。|

### FunctionResponsePart

| JSON 表示法 |
|---|
| ``` { // Union field `data` can be only one of the following: "inlineData": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs#Output.Schema.FunctionResponseBlob`) }, "fileData": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs#Output.Schema.FunctionResponseFileData`) } // End of list of possible types for union field `data`. } ``` |

| 欄位 ||
|---|---|
| Union field `data`。函式回應部分的資料。 `data` 只能是下列其中之一：||
| `inlineData` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs#Output.Schema.FunctionResponseBlob`)`` 內嵌媒體位元組。|
| `fileData` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs#Output.Schema.FunctionResponseFileData`)`` URI 式資料。|

### FunctionResponseBlob

| JSON 表示法 |
|---|
| ``` { "mimeType": string, "data": string, "displayName": string } ``` |

| 欄位 ||
|---|---|
| `mimeType` | `string` 必填。來源資料的 IANA 標準 MIME 類型。|
| `data` | `string (https://developers.google.com/discovery/v1/type-format format)` 必填。原始位元組。base64 編碼的字串。|
| `displayName` | `string` 選填。blob 的顯示名稱。用於提供標籤或檔名以區分 blob。此欄位僅在用於提示詞管理的 PromptMessage 中傳回。目前僅在啟用伺服器端工具（code_execution、google_search 與 url_context）時，才會用於 Gemini GenerateContent 呼叫。|

### FunctionResponseFileData

| JSON 表示法 |
|---|
| ``` { "mimeType": string, "fileUri": string, "displayName": string } ``` |

| 欄位 ||
|---|---|
| `mimeType` | `string` 必填。來源資料的 IANA 標準 MIME 類型。|
| `fileUri` | `string` 必填。URI。|
| `displayName` | `string` 選填。檔案資料的顯示名稱。用於提供標籤或檔名以區分檔案資料。此欄位僅在用於提示詞管理的 PromptMessage 中傳回。目前僅在啟用伺服器端工具（code_execution、google_search 與 url_context）時，才會用於 Gemini GenerateContent 呼叫。|

### ExecutableCode

| JSON 表示法 |
|---|
| ``` { "language": enum (`Language`), "code": string } ``` |

| 欄位 ||
|---|---|
| `language` | ``enum (`Language`)`` 必填。 `code`的程式設計語言。|
| `code` | `string` 必填。要執行的程式碼。|

### CodeExecutionResult

| JSON 表示法 |
|---|
| ``` { "outcome": enum (`Outcome`), "output": string } ``` |

| 欄位 ||
|---|---|
| `outcome` | ``enum (`Outcome`)`` 必填。程式碼執行的結果。|
| `output` | `string` 選填。程式碼執行成功時包含 stdout，否則包含 stderr 或其他描述。|

### VideoMetadata

| JSON 表示法 |
|---|
| ``` { "startOffset": string, "endOffset": string, "fps": number } ``` |

| 欄位 ||
|---|---|
| `startOffset` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#duration` format)`` 選填。影片的開始偏移量。以不超過九位小數的秒數表示的持續時間，結尾為「`s`」。範例： `"3.5s"`。|
| `endOffset` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#duration` format)`` 選填。影片的結束偏移量。以不超過九位小數的秒數表示的持續時間，結尾為「`s`」。範例： `"3.5s"`。|
| `fps` | `number` 選填。傳送給模型的影片影格率。如果未指定，預設值為 1.0。有效範圍為 (0.0, 24.0\]。|

### Duration

| JSON 表示法 |
|---|
| ``` { "seconds": string, "nanos": integer } ``` |

| 欄位 ||
|---|---|
| `seconds` | `string (https://developers.google.com/discovery/v1/type-format format)` 時間跨度的帶正負號秒數。必須介於 -315,576,000,000 與 +315,576,000,000 之間（含）。注意：這些邊界值的計算方式為：60 sec/min \* 60 min/hr \* 24 hr/day \* 365.25 days/year \* 10000 years |
| `nanos` | `integer` 以奈秒解析度表示的時間跨度的帶正負號秒小數。不到一秒的持續時間以 0 `seconds` 欄位，以及正值或負值的 `nanos` 欄位。對於持續時間達一秒以上的情況， `nanos` 欄位的值必須與 `seconds` 欄位的正負號相同。必須介於 -999,999,999 與 +999,999,999 之間（含）。|

### MediaResolution

| JSON 表示法 |
|---|
| ``` { // Union field `value` can be only one of the following: "level": enum (`Level`) // End of list of possible types for union field `value`. } ``` |

| 欄位 ||
|---|---|
| Union field `value`。 `value` 只能是下列其中之一：||
| `level` | ``enum (`Level`)`` 用於指定媒體的 tokenization 品質。|

### EncryptionSpec

| JSON 表示法 |
|---|
| ``` { "kmsKeyName": string } ``` |

| 欄位 ||
|---|---|
| `kmsKeyName` | `string` 必填。用於保護資源的 Cloud KMS 金鑰資源名稱。Cloud KMS 金鑰必須與資源位於同一區域。格式必須為 `projects/{project}/locations/{location}/keyRings/{key_ring}/cryptoKeys/{crypto_key}`。|

### Tool Annotations

破壞性提示：❌ | 冪等性提示：✅ | 唯讀提示：✅ | 開放世界提示：❌