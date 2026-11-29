---
title: "MCP 工具參考：aiplatform.googleapis.com"
original_title: "MCP Tools Reference: aiplatform.googleapis.com"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/get_tuning_job"
lastmod: "2026-07-30T18:17:57+00:00"
---

# MCP 工具參考：aiplatform.googleapis.com

## Tool: `get_tuning_job`

擷取特定 GenAI 微調工作的完整中繼資料與目前狀態，包括正在微調的基礎模型、微調資料集、超參數，以及工作成功完成時的微調模型。使用此工具檢查模型是否已完成微調並可供部署。格式：'projects/{project_id}/locations/{region}'。重要：{region} 請使用目前上下文視窗中指定的區域。如果未指定區域，請提示使用者提供一個區域。請勿使用 'global'。重要：此參數需要 list 工具傳回的 19 位數數值 ID。如果提供較短的 ID，請先釐清資源類型或要求提供完整 ID，再嘗試探索其他服務類型。

下列範例示範如何使用 `curl` 呼叫 `get_tuning_job` MCP 工具。

| Curl 請求 |
|---|
| ```bash curl --location 'https://aiplatform.googleapis.com/mcp/generate' \ --header 'content-type: application/json' \ --header 'accept: application/json, text/event-stream' \ --data '{ "method": "tools/call", "params": { "name": "get_tuning_job", "arguments": { // provide these details according to the tool's MCP specification } }, "jsonrpc": "2.0", "id": 1 }' ``` |

## 輸入結構描述

`GenAiTuningService.GetTuningJob` 的請求訊息。

### GetTuningJobRequest

| JSON 表示法 |
|---|
| ``` { "name": string } ``` |

| 欄位 ||
|---|---|
| `name` | `string` 必填。要擷取的微調工作名稱。格式：`projects/{project}/locations/{location}/tuningJobs/{tuning_job}` |

## 輸出結構描述

代表使用 Google 自有模型執行的 TuningJob。

### TuningJob

| JSON 表示法 |
|---|
| ``` { "name": string, "tunedModelDisplayName": string, "description": string, "state": enum (`JobState`), "createTime": string, "startTime": string, "endTime": string, "updateTime": string, "error": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Output.Schema.Status`) }, "labels": { string: string, ... }, "experiment": string, "tunedModel": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs#Output.Schema.TunedModel`) }, "tuningDataStats": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs#Output.Schema.TuningDataStats`) }, "encryptionSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.EncryptionSpec`) }, "serviceAccount": string, // Union field `source_model` can be only one of the following: "baseModel": string, "preTunedModel": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs#Output.Schema.PreTunedModel`) } // End of list of possible types for union field `source_model`. // Union field `tuning_spec` can be only one of the following: "supervisedTuningSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs#Output.Schema.SupervisedTuningSpec`) } // End of list of possible types for union field `tuning_spec`. } ``` |

| 欄位 ||
|---|---|
| `name` | `string` 僅供輸出。識別碼。TuningJob 的資源名稱。格式：`projects/{project}/locations/{location}/tuningJobs/{tuning_job}` |
| `tunedModelDisplayName` | `string` 選填。`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.Model` 的顯示名稱。名稱長度上限為 128 個字元，可使用任何 UTF-8 字元。對於連續微調，tuned_model_display_name 預設會使用與預微調模型相同的顯示名稱。如果提供新的顯示名稱，微調工作會建立新的模型，而非新的版本。 |
| `description` | `string` 選填。`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs#Output.Schema.TuningJob` 的描述。 |
| `state` | ``enum (`JobState`)`` 僅供輸出。工作的詳細狀態。 |
| `createTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs#Output.Schema.TuningJob` 建立的時間。使用 RFC 3339，產生的輸出一律會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。也接受 "Z" 以外的偏移。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。 |
| `startTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs#Output.Schema.TuningJob` 首次進入 `JOB_STATE_RUNNING` 狀態的時間。使用 RFC 3339，產生的輸出一律會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。也接受 "Z" 以外的偏移。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。 |
| `endTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。TuningJob 進入下列任一 `JobStates` 的時間：`JOB_STATE_SUCCEEDED`、`JOB_STATE_FAILED`、`JOB_STATE_CANCELLED`、`JOB_STATE_EXPIRED`。使用 RFC 3339，產生的輸出一律會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。也接受 "Z" 以外的偏移。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。 |
| `updateTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs#Output.Schema.TuningJob` 最近一次更新的時間。使用 RFC 3339，產生的輸出一律會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。也接受 "Z" 以外的偏移。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。 |
| `error` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Output.Schema.Status`)`` 僅供輸出。僅在工作狀態為 `JOB_STATE_FAILED` 或 `JOB_STATE_CANCELLED` 時填入。 |
| `labels` | `map (key: string, value: string)` 選填。含有使用者定義中繼資料的標籤，用於整理 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs#Output.Schema.TuningJob` 以及產生的資源，例如 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.Model` 與 `Endpoint`。標籤鍵與值的長度上限為 64 個字元（Unicode 碼點），只能包含小寫字母、數字字元、底線與連字號。允許使用國際字元。詳情與標籤範例請參閱 <https://goo.gl/xmQnxf>。包含 `"key": value` 配對清單的物件。範例：`{ "name": "wrench", "mass": "1.3kg", "count": "3" }`。 |
| `experiment` | `string` 僅供輸出。與此 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs#Output.Schema.TuningJob` 相關聯的 Experiment。 |
| `tunedModel` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs#Output.Schema.TunedModel`)`` 僅供輸出。與此 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs#Output.Schema.TuningJob` 相關聯的微調模型資源。 |
| `tuningDataStats` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs#Output.Schema.TuningDataStats`)`` 僅供輸出。與此 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs#Output.Schema.TuningJob` 相關聯的微調資料統計資料。 |
| `encryptionSpec` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/upload_model#Input.Schema.EncryptionSpec`)`` TuningJob 的客戶自管加密金鑰選項。如果設定此欄位，TuningJob 建立的所有資源都會使用提供的加密金鑰進行加密。 |
| `serviceAccount` | `string` tuningJob 工作負載執行時所使用的服務帳戶。如果未指定，將使用專案中的 Agent Platform Secure Fine-Tuned Service Agent。詳情請參閱 <https://cloud.google.com/iam/docs/service-agents#vertex-ai-secure-fine-tuning-service-agent> 啟動管道的使用者必須具備此服務帳戶的 `iam.serviceAccounts.actAs` 權限。 |
| Union field `source_model`。`source_model` 只能是下列其中一項： ||
| `baseModel` | `string` 正在微調的基礎模型。請參閱 [Supported models](https://cloud.google.com/vertex-ai/generative-ai/docs/model-reference/tuning#supported_models)。 |
| `preTunedModel` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs#Output.Schema.PreTunedModel`)`` 用於連續微調的預微調模型。 |
| Union field `tuning_spec`。`tuning_spec` 只能是下列其中一項： ||
| `supervisedTuningSpec` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs#Output.Schema.SupervisedTuningSpec`)`` Supervised Fine Tuning 的微調規格。 |

### PreTunedModel

| JSON 表示法 |
|---|
| ``` { "tunedModelName": string, "checkpointId": string, "baseModel": string } ``` |

| 欄位 ||
|---|---|
| `tunedModelName` | `string` Model 的資源名稱。例如，指定版本 ID 或別名的模型資源名稱：`projects/{project}/locations/{location}/models/{model}@{version_id}` `projects/{project}/locations/{location}/models/{model}@{alias}` 或者省略版本 ID 以使用預設版本：`projects/{project}/locations/{location}/models/{model}` |
| `checkpointId` | `string` 選填。來源檢查點 ID。如果未指定，將使用預設檢查點。 |
| `baseModel` | `string` 僅供輸出。此 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs#Output.Schema.PreTunedModel` 微調來源的基礎模型名稱。 |

### SupervisedTuningSpec

| JSON 表示法 |
|---|
| ``` { "trainingDatasetUri": string, "validationDatasetUri": string, "hyperParameters": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs#Output.Schema.SupervisedHyperParameters`) }, "exportLastCheckpointOnly": boolean } ``` |

| 欄位 ||
|---|---|
| `trainingDatasetUri` | `string` 必填。用於微調的訓練資料集。資料集可指定為指向 JSONL 檔案的 Cloud Storage 路徑，或 Vertex Multimodal Dataset 的資源名稱。 |
| `validationDatasetUri` | `string` 選填。用於微調的驗證資料集。資料集可指定為指向 JSONL 檔案的 Cloud Storage 路徑，或 Vertex Multimodal Dataset 的資源名稱。 |
| `hyperParameters` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs#Output.Schema.SupervisedHyperParameters`)`` 選填。SFT 的超參數。 |
| `exportLastCheckpointOnly` | `boolean` 選填。如果設為 true，停用 SFT 的中繼檢查點，只會匯出最後一個檢查點。否則，啟用 SFT 的中繼檢查點。預設值為 false。 |

### SupervisedHyperParameters

| JSON 表示法 |
|---|
| ``` { "epochCount": string, "learningRateMultiplier": number, "adapterSize": enum (`AdapterSize`) } ``` |

| 欄位 ||
|---|---|
| `epochCount` | `string (https://developers.google.com/discovery/v1/type-format format)` 選填。訓練期間模型完整遍歷整個訓練資料集的次數。 |
| `learningRateMultiplier` | `number` 選填。用於調整預設學習率的乘數。與 `learning_rate` 互斥。此功能僅適用於 1P 模型。 |
| `adapterSize` | ``enum (`AdapterSize`)`` 選填。微調的配接器大小。 |

### Timestamp

| JSON 表示法 |
|---|
| ``` { "seconds": string, "nanos": integer } ``` |

| 欄位 ||
|---|---|
| `seconds` | `string (https://developers.google.com/discovery/v1/type-format format)` 代表自 Unix 紀元 1970-01-01T00:00:00Z 起算的 UTC 時間秒數。必須介於 -62135596800 與 253402300799 之間（含兩端，相當於 0001-01-01T00:00:00Z 至 9999-12-31T23:59:59Z）。 |
| `nanos` | `integer` 以奈秒解析度表示的秒數非負小數部分。此欄位是持續時間的奈秒部分，而非秒數的替代值。帶有小數的負秒數值，其 nanos 值仍須為非負數，且以時間向前的方向計數。必須介於 0 與 999,999,999 之間（含兩端）。 |

### Status

| JSON 表示法 |
|---|
| ``` { "code": integer, "message": string, "details": [ { "@type": string, field1: ..., ... } ] } ``` |

| 欄位 ||
|---|---|
| `code` | `integer` 狀態碼，應為 `google.rpc.Code` 的列舉值。 |
| `message` | `string` 面向開發人員的錯誤訊息，應以英文撰寫。任何面向使用者的錯誤訊息都應本地化，並在 `google.rpc.Status.details` 欄位中傳送，或由用戶端本地化。 |
| `details[]` | `object` 承載錯誤詳細資料的訊息清單。API 可使用一組常見的訊息類型。含有任意類型欄位的物件。額外欄位 `"@type"` 含有可識別類型的 URI。範例：`{ "id": 1234, "@type": "types.example.com/standard/id" }`。 |

### Any

| JSON 表示法 |
|---|
| ``` { "typeUrl": string, "value": string } ``` |

| 欄位 ||
|---|---|
| `typeUrl` | `string` 可識別已序列化 Protobuf 訊息的類型，使用由以斜線結尾的前置字元與完整類型名稱組成的 URI 參照。範例：type.googleapis.com/google.protobuf.StringValue 此字串必須至少包含一個 `/` 字元，且最後一個 `/` 之後的內容必須是該類型的標準形式完整名稱，不含前導點。請勿在這些 URI 參照上撰寫配置，以免用戶端嘗試連繫這些參照。前置字元是任意的，Protobuf 實作應直接去除最後一個 `/` 之前的所有內容（包含該斜線）以識別類型。`type.googleapis.com/` 是某些舊版實作要求的常見預設前置字元。此前置字元並不表示類型的來源，且含有此前置字元的 URI 不應回應任何請求。所有類型網址字串都必須是合法的 URI 參照，並有額外限制（就文字格式而言），參照內容只能包含英數字元、百分比編碼逸出字元，以及下列集合中的字元（不含外層反引號）：`/-.~_!$&()*+,;=`。儘管我們允許百分比編碼，實作不應將其還原逸出，以免與現有剖析器混淆。舉例來說，`type.googleapis.com%2FFoo` 應予以拒絕。在 `Any` 的原始設計中，曾考慮在這些類型網址上啟動類型解析服務，但 Protobuf 從未實作此服務，且認為連繫這些網址有問題並可能造成安全性問題。請勿嘗試連繫類型網址。 |
| `value` | `string (https://developers.google.com/discovery/v1/type-format format)` 保存由 type_url 描述之類型的 Protobuf 序列化內容。Base64 編碼的字串。 |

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
| `model` | `string` 僅供輸出。TunedModel 的資源名稱。格式：`projects/{project}/locations/{location}/models/{model}@{version_id}` 從基礎模型進行微調時，版本 ID 為 1。對於連續微調，如果提供的 tuned_model_display_name 已設定且與父模型的顯示名稱不同，微調模型會有版本為 1 的新父模型。否則版本 ID 會從父模型中最後一個版本 ID 加 1。例如：`projects/{project}/locations/{location}/models/{model}@{last_version_id + 1}` |
| `endpoint` | `string` 僅供輸出。Endpoint 的資源名稱。格式：`projects/{project}/locations/{location}/endpoints/{endpoint}`。 |
| `checkpoints[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs#Output.Schema.TunedModelCheckpoint`)`` 僅供輸出。與此 TunedModel 相關聯的檢查點。僅在啟用中繼檢查點的微調工作才會填入此欄位。 |

### TunedModelCheckpoint

| JSON 表示法 |
|---|
| ``` { "checkpointId": string, "epoch": string, "step": string, "endpoint": string } ``` |

| 欄位 ||
|---|---|
| `checkpointId` | `string` 檢查點的 ID。 |
| `epoch` | `string (https://developers.google.com/discovery/v1/type-format format)` 檢查點的 epoch。 |
| `step` | `string (https://developers.google.com/discovery/v1/type-format format)` 檢查點的 step。 |
| `endpoint` | `string` 檢查點部署至的 Endpoint 資源名稱。格式：`projects/{project}/locations/{location}/endpoints/{endpoint}`。 |

### TuningDataStats

| JSON 表示法 |
|---|
| ``` { // Union field `tuning_data_stats` can be only one of the following: "supervisedTuningDataStats": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs#Output.Schema.SupervisedTuningDataStats`) } // End of list of possible types for union field `tuning_data_stats`. } ``` |

| 欄位 ||
|---|---|
| Union field `tuning_data_stats`。`tuning_data_stats` 只能是下列其中一項： ||
| `supervisedTuningDataStats` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs#Output.Schema.SupervisedTuningDataStats`)`` SFT 微調資料統計資料。 |

### SupervisedTuningDataStats

| JSON 表示法 |
|---|
| ``` { "tuningDatasetExampleCount": string, "totalTuningCharacterCount": string, "totalBillableCharacterCount": string, "totalBillableTokenCount": string, "tuningStepCount": string, "userInputTokenDistribution": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs#Output.Schema.SupervisedTuningDatasetDistribution`) }, "userOutputTokenDistribution": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs#Output.Schema.SupervisedTuningDatasetDistribution`) }, "userMessagePerExampleDistribution": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs#Output.Schema.SupervisedTuningDatasetDistribution`) }, "userDatasetExamples": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs#Output.Schema.Content`) } ], "totalTruncatedExampleCount": string, "truncatedExampleIndices": [ string ], "droppedExampleReasons": [ string ] } ``` |

| 欄位 ||
|---|---|
| `tuningDatasetExampleCount` | `string (https://developers.google.com/discovery/v1/type-format format)` 僅供輸出。微調資料集中的範例數量。 |
| `totalTuningCharacterCount` | `string (https://developers.google.com/discovery/v1/type-format format)` 僅供輸出。微調資料集中的微調字元數量。 |
| `totalBillableCharacterCount (deprecated)` | `string (https://developers.google.com/discovery/v1/type-format format)` > [!WARNING] > 此項目已淘汰！僅供輸出。微調資料集中計費字元的數量。 |
| `totalBillableTokenCount` | `string (https://developers.google.com/discovery/v1/type-format format)` 僅供輸出。微調資料集中計費 token 的數量。 |
| `tuningStepCount` | `string (https://developers.google.com/discovery/v1/type-format format)` 僅供輸出。此 Tuning Job 的微調步驟數量。 |
| `userInputTokenDistribution` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs#Output.Schema.SupervisedTuningDatasetDistribution`)`` 僅供輸出。使用者輸入 token 的資料集分佈。 |
| `userOutputTokenDistribution` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs#Output.Schema.SupervisedTuningDatasetDistribution`)`` 僅供輸出。使用者輸出 token 的資料集分佈。 |
| `userMessagePerExampleDistribution` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs#Output.Schema.SupervisedTuningDatasetDistribution`)`` 僅供輸出。每個範例訊息數量的資料集分佈。 |
| `userDatasetExamples[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs#Output.Schema.Content`)`` 僅供輸出。訓練資料集 URI 中的使用者訊息範例。 |
| `totalTruncatedExampleCount` | `string (https://developers.google.com/discovery/v1/type-format format)` 僅供輸出。資料集中已被捨棄的範例數量。範例可能因下列原因而被捨棄：token 過多、包含無效圖片、包含過多圖片等。 |
| `truncatedExampleIndices[]` | `string (https://developers.google.com/discovery/v1/type-format format)` 僅供輸出。已被捨棄範例的索引（從 1 開始）部分取樣。 |
| `droppedExampleReasons[]` | `string` 僅供輸出。針對 `truncated_example_indices` 中的每個索引，使用者可見的範例捨棄原因。 |

### SupervisedTuningDatasetDistribution

| JSON 表示法 |
|---|
| ``` { "sum": string, "billableSum": string, "min": number, "max": number, "mean": number, "median": number, "p5": number, "p95": number, "buckets": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs#Output.Schema.DatasetBucket`) } ] } ``` |

| 欄位 ||
|---|---|
| `sum` | `string (https://developers.google.com/discovery/v1/type-format format)` 僅供輸出。指定母體值的總和。 |
| `billableSum` | `string (https://developers.google.com/discovery/v1/type-format format)` 僅供輸出。指定母體中計費值的總和。 |
| `min` | `number` 僅供輸出。母體值的最小值。 |
| `max` | `number` 僅供輸出。母體值的最大值。 |
| `mean` | `number` 僅供輸出。母體值的算術平均數。 |
| `median` | `number` 僅供輸出。母體值的中位數。 |
| `p5` | `number` 僅供輸出。母體值的第 5 百分位數。 |
| `p95` | `number` 僅供輸出。母體值的第 95 百分位數。 |
| `buckets[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs#Output.Schema.DatasetBucket`)`` 僅供輸出。定義直方圖的儲存格。 |

### DatasetBucket

| JSON 表示法 |
|---|
| ``` { "count": number, "left": number, "right": number } ``` |

| 欄位 ||
|---|---|
| `count` | `number` 僅供輸出。儲存格中的值數量。 |
| `left` | `number` 僅供輸出。儲存格的左界。 |
| `right` | `number` 僅供輸出。儲存格的右界。 |

### Content

| JSON 表示法 |
|---|
| ``` { "role": string, "parts": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs#Output.Schema.Part`) } ] } ``` |

| 欄位 ||
|---|---|
| `role` | `string` 選填。內容的產生者。必須是 'user' 或 'model'。如果未設定，服務預設會使用 'user'。 |
| `parts[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs#Output.Schema.Part`)`` 必填。組成單一訊息的 `Part` 物件清單。訊息的各部分可以有不同的 MIME 類型。`Content` 訊息至少必須有一個 `Part`。 |

### Part

| JSON 表示法 |
|---|
| ``` { "thought": boolean, "thoughtSignature": string, "mediaResolution": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs#Output.Schema.MediaResolution`) }, // Union field `data` can be only one of the following: "text": string, "inlineData": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs#Output.Schema.Blob`) }, "fileData": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs#Output.Schema.FileData`) }, "functionCall": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs#Output.Schema.FunctionCall`) }, "functionResponse": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs#Output.Schema.FunctionResponse`) }, "executableCode": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs#Output.Schema.ExecutableCode`) }, "codeExecutionResult": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs#Output.Schema.CodeExecutionResult`) } // End of list of possible types for union field `data`. // Union field `metadata` can be only one of the following: "videoMetadata": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs#Output.Schema.VideoMetadata`) } // End of list of possible types for union field `metadata`. } ``` |

| 欄位 ||
|---|---|
| `thought` | `boolean` 選填。表示 `part` 是否代表模型的思考過程或推理。 |
| `thoughtSignature` | `string (https://developers.google.com/discovery/v1/type-format format)` 選填。思考內容的不透明簽名，可在後續請求中重複使用。Base64 編碼的字串。 |
| `mediaResolution` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs#Output.Schema.MediaResolution`)`` 每個部分的媒體解析度。輸入媒體的媒體解析度。 |
| Union field `data`。  `data` 只能是下列其中一項：||
| `text` | `string` 選填。 此部分的文字內容。從 VSCode Gemini Code Assist 擴充功能傳送時，對 @提及項目的參照會轉換為 Markdown 粗體文字。例如 `@my-repo` 會轉換為並傳送為 `**my-repo**`，由 IDE 代理傳送。 |
| `inlineData` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs#Output.Schema.Blob`)`` 選填。此部分的內嵌資料內容。可用來在請求中加入圖片、音訊或影片。 |
| `fileData` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs#Output.Schema.FileData`)`` 選填。此部分的 URI 式資料。可用來加入來自 Google Cloud Storage 的檔案。 |
| `functionCall` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs#Output.Schema.FunctionCall`)`` 選填。模型傳回的預測函式呼叫。其中包含要呼叫的函式名稱，以及要傳遞給該函式的引數。 |
| `functionResponse` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs#Output.Schema.FunctionResponse`)`` 選填。函式呼叫的結果。用於向模型提供其預測之函式呼叫的結果。 |
| `executableCode` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs#Output.Schema.ExecutableCode`)`` 選填。模型產生的程式碼，預計會被執行。 |
| `codeExecutionResult` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs#Output.Schema.CodeExecutionResult`)`` 選填。執行 `ExecutableCode` 的結果。 |
| Union field `metadata`。  `metadata` 只能是下列其中一項：||
| `videoMetadata` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs#Output.Schema.VideoMetadata`)`` 選填。影片中繼資料。只有在影片資料以 inline_data 或 file_data 形式呈現時，才應指定中繼資料。 |

### Blob

| JSON 表示法 |
|---|
| ``` { "mimeType": string, "data": string, "displayName": string } ``` |

| 欄位 ||
|---|---|
| `mimeType` | `string` 必填。來源資料的 IANA 標準 MIME 類型。 |
| `data` | `string (https://developers.google.com/discovery/v1/type-format format)` 必填。資料的原始位元組。Base64 編碼的字串。 |
| `displayName` | `string` 選填。Blob 的顯示名稱。用於提供標籤或檔名，以區分不同的 Blob。此欄位僅會在 `PromptMessage` 中傳回，供提示詞管理使用。只有在伺服器端工具（`code_execution`、`google_search` 和 `url_context`）啟用時，才會用於 Gemini 呼叫。 |

### FileData

| JSON 表示法 |
|---|
| ``` { "mimeType": string, "fileUri": string, "displayName": string } ``` |

| 欄位 ||
|---|---|
| `mimeType` | `string` 必填。來源資料的 IANA 標準 MIME 類型。 |
| `fileUri` | `string` 必填。Google Cloud Storage 中檔案的 URI。 |
| `displayName` | `string` 選填。檔案的顯示名稱。用於提供標籤或檔名，以區分不同的檔案。此欄位僅會在 `PromptMessage` 中傳回，供提示詞管理使用。只有在伺服器端工具（`code_execution`、`google_search` 和 `url_context`）啟用時，才會用於 Gemini 呼叫。 |

### FunctionCall

| JSON 表示法 |
|---|
| ``` { "name": string, "args": { object }, "partialArgs": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs#Output.Schema.PartialArg`) } ], "willContinue": boolean } ``` |

| 欄位 ||
|---|---|
| `name` | `string` 選填。要呼叫的函式名稱。與 `FunctionDeclaration.name` 相符。 |
| `args` | ``object (`https://protobuf.dev/reference/protobuf/google.protobuf#struct` format)`` 選填。JSON 物件格式的函式參數與值。請參閱 `FunctionDeclaration.parameters`，瞭解參數詳細資料。 |
| `partialArgs[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs#Output.Schema.PartialArg`)`` 選填。函式呼叫的部分引數值。如果提供，代表以增量方式串流的引數／欄位。 |
| `willContinue` | `boolean` 選填。是否為 FunctionCall 的最後一部分。如果為 true，預期接著會有另一個針對目前 FunctionCall 的部分訊息。 |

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

### Value

| JSON 表示法 |
|---|
| ``` { // Union field `kind` can be only one of the following: "nullValue": null, "numberValue": number, "stringValue": string, "boolValue": boolean, "structValue": { object }, "listValue": array // End of list of possible types for union field `kind`. } ``` |

| 欄位 ||
|---|---|
| Union field `kind`。值的種類。`kind` 只能是下列其中一項： ||
| `nullValue` | `null` 代表 JSON `null`。 |
| `numberValue` | `number` 代表 JSON 數字。不得為 `NaN`, `Infinity` 或 `-Infinity`，因為 JSON 不支援這些項目。這也無法表示大型 Int64 值，因為 JSON 格式的數字類型通常不支援這些值。 |
| `stringValue` | `string` 代表 JSON 字串。 |
| `boolValue` | `boolean` 代表 JSON 布林值（`true` 或 `false` JSON 中的常值）。 |
| `structValue` | ``object (`https://protobuf.dev/reference/protobuf/google.protobuf#struct` format)`` 代表 JSON 物件。 |
| `listValue` | ``array (`https://protobuf.dev/reference/protobuf/google.protobuf#list-value` format)`` 代表 JSON 陣列。 |

### ListValue

| JSON 表示法 |
|---|
| ``` { "values": [ value ] } ``` |

| 欄位 ||
|---|---|
| `values[]` | ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` 動態型別值的重複欄位。 |

### PartialArg

| JSON 表示法 |
|---|
| ``` { "jsonPath": string, "willContinue": boolean, // Union field `delta` can be only one of the following: "nullValue": null, "numberValue": number, "stringValue": string, "boolValue": boolean // End of list of possible types for union field `delta`. } ``` |

| 欄位 ||
|---|---|
| `jsonPath` | `string` 必填。要串流之引數的 JSON Path (RFC 9535)。<https://datatracker.ietf.org/doc/html/rfc9535>。例如："$.foo.bar\[0\].data"。 |
| `willContinue` | `boolean` 選填。是否不是相同 json_path 的最後一部分。如果為 true，預期接著會有另一個針對目前 json_path 的 PartialArg 訊息。 |
| Union field `delta`。 串流傳輸中欄位值的差異量。 `delta` 只能是下列其中一項：||
| `nullValue` | `null` 選填。代表 Null 值。 |
| `numberValue` | `number` 選填。代表雙精度浮點數值。 |
| `stringValue` | `string` 選填。代表字串值。 |
| `boolValue` | `boolean` 選填。代表布林值。 |

### FunctionResponse

| JSON 表示法 |
|---|
| ``` { "name": string, "response": { object }, "parts": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs#Output.Schema.FunctionResponsePart`) } ] } ``` |

| 欄位 ||
|---|---|
| `name` | `string` 必填。要呼叫的函式名稱。與 `FunctionDeclaration.name` 和 `FunctionCall.name` 相符。 |
| `response` | ``object (`https://protobuf.dev/reference/protobuf/google.protobuf#struct` format)`` 必填。JSON 物件格式的函式回應。使用 "output" 索引鍵指定函式輸出，使用 "error" 索引鍵指定錯誤詳細資料（如有）。如果未指定 "output" 和 "error" 索引鍵，則整個 "response" 會被視為函式輸出。 |
| `parts[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs#Output.Schema.FunctionResponsePart`)`` 選填。構成函式回應的有序 `Parts`。各部分可以有不同的 IANA MIME 類型。 |

### FunctionResponsePart

| JSON 表示法 |
|---|
| ``` { // Union field `data` can be only one of the following: "inlineData": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs#Output.Schema.FunctionResponseBlob`) }, "fileData": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs#Output.Schema.FunctionResponseFileData`) } // End of list of possible types for union field `data`. } ``` |

| 欄位 ||
|---|---|
| Union field `data`。 函式回應部分的資料。 `data` 只能是下列其中一項：||
| `inlineData` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs#Output.Schema.FunctionResponseBlob`)`` 內嵌媒體位元組。 |
| `fileData` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_tuning_jobs#Output.Schema.FunctionResponseFileData`)`` URI 式資料。 |

### FunctionResponseBlob

| JSON 表示法 |
|---|
| ``` { "mimeType": string, "data": string, "displayName": string } ``` |

| 欄位 ||
|---|---|
| `mimeType` | `string` 必填。來源資料的 IANA 標準 MIME 類型。 |
| `data` | `string (https://developers.google.com/discovery/v1/type-format format)` 必填。原始位元組。Base64 編碼的字串。 |
| `displayName` | `string` 選填。Blob 的顯示名稱。用於提供標籤或檔名，以區分不同的 Blob。此欄位僅會在 PromptMessage 中傳回，供提示詞管理使用。目前只有在伺服器端工具 (code_execution、google_search 和 url_context) 啟用時，才會用於 Gemini GenerateContent 呼叫。 |

### FunctionResponseFileData

| JSON 表示法 |
|---|
| ``` { "mimeType": string, "fileUri": string, "displayName": string } ``` |

| 欄位 ||
|---|---|
| `mimeType` | `string` 必填。來源資料的 IANA 標準 MIME 類型。 |
| `fileUri` | `string` 必填。URI。 |
| `displayName` | `string` 選填。檔案資料的顯示名稱。用於提供標籤或檔名，以區分不同的檔案資料。此欄位僅會在 PromptMessage 中傳回，供提示詞管理使用。目前只有在伺服器端工具 (code_execution、google_search 和 url_context) 啟用時，才會用於 Gemini GenerateContent 呼叫。 |

### ExecutableCode

| JSON 表示法 |
|---|
| ``` { "language": enum (`Language`), "code": string } ``` |

| 欄位 ||
|---|---|
| `language` | ``enum (`Language`)`` 必填。`code` 的程式設計語言。 |
| `code` | `string` 必填。要執行的程式碼。 |

### CodeExecutionResult

| JSON 表示法 |
|---|
| ``` { "outcome": enum (`Outcome`), "output": string } ``` |

| 欄位 ||
|---|---|
| `outcome` | ``enum (`Outcome`)`` 必填。程式碼執行的結果。 |
| `output` | `string` 選填。程式碼執行成功時包含 stdout，否則包含 stderr 或其他說明。 |

### VideoMetadata

| JSON 表示法 |
|---|
| ``` { "startOffset": string, "endOffset": string, "fps": number } ``` |

| 欄位 ||
|---|---|
| `startOffset` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#duration` format)`` 選填。影片的開始偏移量。以秒為單位的持續時間，最多九位小數，以 '`s`' 結尾。範例：`"3.5s"`. |
| `endOffset` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#duration` format)`` 選填。影片的結束偏移量。以秒為單位的持續時間，最多九位小數，以 '`s`' 結尾。範例：`"3.5s"`. |
| `fps` | `number` 選填。傳送給模型的影片影格率。如果未指定，預設值為 1.0。有效範圍為 (0.0, 24.0\]。 |

### Duration

| JSON 表示法 |
|---|
| ``` { "seconds": string, "nanos": integer } ``` |

| 欄位 ||
|---|---|
| `seconds` | `string (https://developers.google.com/discovery/v1/type-format format)` 時間跨度的帶正負號秒數。必須介於 -315,576,000,000 至 +315,576,000,000 之間（含兩端）。注意：這些界限是依下列方式計算：60 sec/min \* 60 min/hr \* 24 hr/day \* 365.25 days/year \* 10000 years |
| `nanos` | `integer` 時間跨度以奈秒解析度表示的帶正負號秒數小數部分。小於一秒的持續時間以 0 的 `seconds` 欄位與正數或負數的 `nanos` 欄位表示。持續時間為一秒或以上時，`nanos` 欄位的非零值必須與 `seconds` 欄位同號。必須介於 -999,999,999 至 +999,999,999 之間（含兩端）。 |

### MediaResolution

| JSON 表示法 |
|---|
| ``` { // Union field `value` can be only one of the following: "level": enum (`Level`) // End of list of possible types for union field `value`. } ``` |

| 欄位 ||
|---|---|
| Union field `value`。  `value` 只能是下列其中一項：||
| `level` | ``enum (`Level`)`` 指定媒體所用的 tokenization 品質。 |

### EncryptionSpec

| JSON 表示法 |
|---|
| ``` { "kmsKeyName": string } ``` |

| 欄位 ||
|---|---|
| `kmsKeyName` | `string` 必填。用來保護資源的 Cloud KMS 金鑰資源名稱。Cloud KMS 金鑰必須與資源位於同一區域。格式必須為 `projects/{project}/locations/{location}/keyRings/{key_ring}/cryptoKeys/{crypto_key}`。 |

### 工具註解

破壞性提示：❌ \| 冪等提示：✅ \| 唯讀提示：✅ \| 開放世界提示：❌