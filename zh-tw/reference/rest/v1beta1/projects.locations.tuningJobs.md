---
title: "資源：TuningJob"
original_title: "Resource: TuningJob"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs"
lastmod: "2026-10-01T22:01:54+00:00"
---

## 資源：TuningJob

代表使用 Google 自有模型執行的 TuningJob。
欄位 `name` `string` 僅供輸出。識別碼。TuningJob 的資源名稱。格式：`projects/{project}/locations/{location}/tuningJobs/{tuningJob}`
`tunedModelDisplayName` `string` 選填。`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models#Model` 的顯示名稱。名稱長度最多可達 128 個字元，且可包含任何 UTF-8 字元。進行連續微調時，tunedModelDisplayName 預設會使用與預先微調模型相同的顯示名稱。若提供新的顯示名稱，微調工作會建立新模型，而不是新版本。
`description` `string` 選填。`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.tuningJobs#TuningJob` 的說明。
`customBaseModel` `string` 選填。使用者提供的自訂模型權重路徑。設定此欄位即可微調自訂模型。路徑必須是 Cloud Storage 目錄，其中包含 .safetensors 格式的模型權重，以及相關的模型中繼資料檔案。若設定此欄位，仍必須設定 baseModel 欄位，以指出自訂模型衍生自哪個基礎模型。此功能僅適用於開放原始碼模型。
`state` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/JobState`)`` 僅供輸出。微調工作的詳細狀態。
`createTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.tuningJobs#TuningJob` 的建立時間。

使用 RFC 3339，產生的輸出一定會以 Z 為準進行正規化，並使用 0、3、6 或 9 位小數位數。除了 "Z" 以外的偏移量也可以接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`startTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.tuningJobs#TuningJob` 首次進入 `JOB_STATE_RUNNING` 狀態的時間。

使用 RFC 3339，產生的輸出一定會以 Z 為準進行正規化，並使用 0、3、6 或 9 位小數位數。除了 "Z" 以外的偏移量也可以接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`endTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。TuningJob 進入下列任一 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/JobState` 的時間：`JOB_STATE_SUCCEEDED`、`JOB_STATE_FAILED`、`JOB_STATE_CANCELLED`、`JOB_STATE_EXPIRED`。

使用 RFC 3339，產生的輸出一定會以 Z 為準進行正規化，並使用 0、3、6 或 9 位小數位數。除了 "Z" 以外的偏移量也可以接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`updateTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.tuningJobs#TuningJob` 最近一次更新的時間。

使用 RFC 3339，產生的輸出一定會以 Z 為準進行正規化，並使用 0、3、6 或 9 位小數位數。除了 "Z" 以外的偏移量也可以接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`error` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Status`)`` 僅供輸出。僅在工作狀態為 `JOB_STATE_FAILED` 或 `JOB_STATE_CANCELLED` 時才會填入。
`labels` `map (key: string, value: string)` 選填。用於整理 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.tuningJobs#TuningJob` 及所產生資源（例如 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models#Model` 和 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints#Endpoint`）的使用者定義中繼資料標籤。

標籤鍵與值不得超過 64 個字元（Unicode 碼點），且只能包含小寫字母、數字、底線和連字號。允許使用國際字元。

如需更多資訊與標籤範例，請參閱 <https://goo.gl/xmQnxf>。
`experiment` `string` 僅供輸出。與此 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.tuningJobs#TuningJob` 相關聯的 Experiment。
`gcsMetricsUri` `string` 僅供輸出。與此 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.tuningJobs#TuningJob` 相關聯的 Cloud Storage 指標 URI。
`tunedModel` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#TunedModel`)`` 僅供輸出。與此 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.tuningJobs#TuningJob` 相關聯的微調模型資源。
`tuningDataStats` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#TuningDataStats`)`` 僅供輸出。與此 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.tuningJobs#TuningJob` 相關聯的微調資料統計資料。
`pipelineJob
(deprecated)` `string`

> [!WARNING]
> This item is deprecated!

僅供輸出。與此 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.tuningJobs#TuningJob` 相關聯的 PipelineJob 資源名稱。格式：`projects/{project}/locations/{location}/pipelineJobs/{pipelineJob}`。
`encryptionSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/EncryptionSpec`)`` TuningJob 的客戶管理加密金鑰選項。若設定此項，TuningJob 建立的所有資源都會使用提供的加密金鑰加密。
`serviceAccount` `string` tuningJob 工作負載執行時所使用的服務帳戶。若未指定，將使用專案中的 Agent Platform Secure Fine-Tuned service Agent。請參閱 <https://cloud.google.com/iam/docs/service-agents#vertex-ai-secure-fine-tuning-service-agent>

啟動管線的使用者必須對此服務帳戶具備 `iam.serviceAccounts.actAs` 權限。
`outputUri` `string` 選填。微調工作輸出寫入的目錄之 Cloud Storage 路徑。此欄位僅適用於開放原始碼模型，且為必填欄位。
`evaluateDatasetRuns[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#EvaluateDatasetRun`)`` 僅供輸出。微調工作的評估執行。
`satisfiesPzs` `boolean` 僅供輸出。保留供日後使用。
`satisfiesPzi` `boolean` 僅供輸出。保留供日後使用。
`source_model` `Union type` 以下為互斥欄位清單。在回應中最多只會設定其中一個欄位：`baseModel` `string` 正在微調的基礎模型。請參閱[支援的模型](https://cloud.google.com/vertex-ai/generative-ai/docs/model-reference/tuning#supported_models)。
`preTunedModel` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#PreTunedModel`)`` 用於連續微調的預先微調模型。
互斥欄位結束。 `tuning_spec` `Union type` 以下為互斥欄位清單。在回應中最多只會設定其中一個欄位：`supervisedTuningSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#SupervisedTuningSpec`)`` 監督式微調的微調規格。
`distillationSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#DistillationSpec`)`` 蒸餾的微調規格。
`partnerModelTuningSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#PartnerModelTuningSpec`)`` 開放原始碼與第三方合作夥伴模型的微調規格。
`reinforcementTuningSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#ReinforcementTuningSpec`)`` 強化微調的微調規格。
`veoTuningSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#VeoTuningSpec`)`` Veo 微調的微調規格。
`veoLoraTuningSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#VeoLoraTuningSpec`)`` Veo LoRA 微調的微調規格。
互斥欄位結束。

| JSON 表示法 |
|---|
| ``` { "name": string, "tunedModelDisplayName": string, "description": string, "customBaseModel": string, "state": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/JobState`), "createTime": string, "startTime": string, "endTime": string, "updateTime": string, "error": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Status`) }, "labels": { string: string, ... }, "experiment": string, "gcsMetricsUri": string, "tunedModel": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#TunedModel`) }, "tuningDataStats": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#TuningDataStats`) }, "pipelineJob": string, "encryptionSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/EncryptionSpec`) }, "serviceAccount": string, "outputUri": string, "evaluateDatasetRuns": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#EvaluateDatasetRun`) } ], "satisfiesPzs": boolean, "satisfiesPzi": boolean, // source_model "baseModel": string, "preTunedModel": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#PreTunedModel`) } // Union type // tuning_spec "supervisedTuningSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#SupervisedTuningSpec`) }, "distillationSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#DistillationSpec`) }, "partnerModelTuningSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#PartnerModelTuningSpec`) }, "reinforcementTuningSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#ReinforcementTuningSpec`) }, "veoTuningSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#VeoTuningSpec`) }, "veoLoraTuningSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#VeoLoraTuningSpec`) } // Union type } ``` |

## PreTunedModel

用於連續微調的預先微調模型。
欄位 `tunedModelName` `string` 模型的資源名稱。例如，帶有指定版本 ID 或別名的模型資源名稱：

`projects/{project}/locations/{location}/models/{model}@{versionId}`

`projects/{project}/locations/{location}/models/{model}@{alias}`

或者，省略版本 ID 以使用預設版本：

`projects/{project}/locations/{location}/models/{model}`
`checkpointId` `string` 選填。來源檢查點 ID。若未指定，將使用預設檢查點。
`baseModel` `string` 僅供輸出。此 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#PreTunedModel` 微調來源的基礎模型名稱。

| JSON 表示法 |
|---|
| ``` { "tunedModelName": string, "checkpointId": string, "baseModel": string } ``` |

## SupervisedTuningSpec

第一方模型的監督式微調規格。
欄位 `trainingDatasetUri` `string` 必填。用於微調的訓練資料集。資料集可以指定為 JSONL 檔案的 Cloud Storage 路徑，或 Vertex Multimodal Dataset 的資源名稱。
`validationDatasetUri` `string` 選填。用於微調的驗證資料集。資料集可以指定為 JSONL 檔案的 Cloud Storage 路徑，或 Vertex Multimodal Dataset 的資源名稱。
`hyperParameters` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#SupervisedHyperParameters`)`` 選填。SFT 的超參數。
`exportLastCheckpointOnly` `boolean` 選填。若設為 true，停用 SFT 的中間檢查點，且只會匯出最後一個檢查點。否則，啟用 SFT 的中間檢查點。預設值為 false。
`evaluationConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#EvaluationConfig`)`` 選填。微調工作的評估設定。
`tuningMode` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#TuningMode`)`` 微調模式。

| JSON 表示法 |
|---|
| ``` { "trainingDatasetUri": string, "validationDatasetUri": string, "hyperParameters": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#SupervisedHyperParameters`) }, "exportLastCheckpointOnly": boolean, "evaluationConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#EvaluationConfig`) }, "tuningMode": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#TuningMode`) } ``` |

## SupervisedHyperParameters

SFT 的超參數。
欄位 `epochCount` `string (https://developers.google.com/discovery/v1/type-format format)` 選填。訓練期間模型對整個訓練資料集進行的完整遍數。
`learningRateMultiplier` `number` 選填。用於調整預設學習率的乘數。與 `learningRate` 互斥。此功能僅適用於 1P 模型。
`learningRate` `number` 選填。用於微調的學習率。與 `learningRateMultiplier` 互斥。此功能僅適用於開放原始碼模型。
`adapterSize` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#AdapterSize`)`` 選填。用於微調的配接器大小。
`batchSize` `string (https://developers.google.com/discovery/v1/type-format format)` 選填。用於微調的批次大小。此功能僅適用於開放原始碼模型。

| JSON 表示法 |
|---|
| ``` { "epochCount": string, "learningRateMultiplier": number, "learningRate": number, "adapterSize": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#AdapterSize`), "batchSize": string } ``` |

## AdapterSize

支援的微調配接器大小。

| 列舉 ||
|---|---|
| `ADAPTER_SIZE_UNSPECIFIED` | 未指定配接器大小。 |
| `ADAPTER_SIZE_ONE` | 配接器大小 1。 |
| `ADAPTER_SIZE_TWO` | 配接器大小 2。 |
| `ADAPTER_SIZE_FOUR` | 配接器大小 4。 |
| `ADAPTER_SIZE_EIGHT` | 配接器大小 8。 |
| `ADAPTER_SIZE_SIXTEEN` | 配接器大小 16。 |
| `ADAPTER_SIZE_THIRTY_TWO` | 配接器大小 32。 |

## EvaluationConfig

微調工作的評估設定。
欄位 `metrics[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Metric`)`` 必填。用於評估的指標。
`outputConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#OutputConfig`)`` 必填。評估輸出的設定。
`autoraterConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/AutoraterConfig`)`` 選填。用於評估的 Autorater 設定。
`inferenceGenerationConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/GeminiExample#GenerationConfig`)`` 選填。推論產生與輸出的設定選項。若未設定，則使用預設產生參數。

| JSON 表示法 |
|---|
| ``` { "metrics": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Metric`) } ], "outputConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#OutputConfig`) }, "autoraterConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/AutoraterConfig`) }, "inferenceGenerationConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/GeminiExample#GenerationConfig`) } } ``` |

## OutputConfig

評估輸出的設定。
欄位 `destination` `Union type` 評估輸出的目的地。以下為互斥欄位清單。在回應中最多只會設定其中一個欄位：`gcsDestination` ``object (`GcsDestination`)`` 評估輸出的 Cloud Storage 目的地。
互斥欄位結束。

| JSON 表示法 |
|---|
| ``` { // destination "gcsDestination": { object (`GcsDestination`) } // Union type } ``` |

## TuningMode

支援的微調模式。

| Enums ||
|---|---|
| `TUNING_MODE_UNSPECIFIED` | 未指定微調模式。 |
| `TUNING_MODE_FULL` | 完整微調模式。 |
| `TUNING_MODE_PEFT_ADAPTER` | PEFT 配接器微調模式。 |

## DistillationSpec

蒸餾的微調規格。
Fields `trainingDatasetUri
(deprecated)` `string`

> [!WARNING]
> This item is deprecated!

已淘汰。包含用於微調之訓練資料集的檔案的 Cloud Storage 路徑。資料集必須採用 JSONL 檔案格式。
`promptDatasetUri` `string` 選填。包含用於蒸餾之提示資料集的檔案的 Cloud Storage 路徑。資料集必須採用 JSONL 檔案格式。
`hyperParameters` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#DistillationHyperParameters`)`` 選填。蒸餾的超參數。
`studentModel
(deprecated)` `string`

> [!WARNING]
> This item is deprecated!

正在微調的學生模型，例如 "google/gemma-2b-1.1-it"。已淘汰。請改用 baseModel。
`pipelineRootDirectory
(deprecated)` `string`

> [!WARNING]
> This item is deprecated!

已淘汰。Cloud Storage 值區中的路徑，將視為蒸餾管線的根輸出目錄。系統會使用這個路徑產生輸出構件的路徑。
`tuningMode` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#TuningMode`)`` 選填。指定蒸餾的微調模式（SFT 部分）。此功能僅適用於開放原始碼模型。
`teacher_model` `Union type` 正在蒸餾的教師模型。請參閱[支援的模型](https://cloud.google.com/vertex-ai/generative-ai/docs/model-reference/tuning#supported_models)。以下為互斥欄位清單。在回應中最多只會設定其中一個欄位：`baseTeacherModel` `string` 正在蒸餾的基礎教師模型。請參閱[支援的模型](https://cloud.google.com/vertex-ai/generative-ai/docs/model-reference/tuning#supported_models)。
`tunedTeacherModelSource` `string` 微調教師模型的資源名稱。格式：`projects/{project}/locations/{location}/models/{model}`。
互斥欄位結束。`validationDatasetUri` `string` 選填。包含用於微調之驗證資料集的檔案的 Cloud Storage 路徑。資料集必須採用 JSONL 檔案格式。

| JSON 表示法 |
|---|
| ``` { "trainingDatasetUri": string, "promptDatasetUri": string, "hyperParameters": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#DistillationHyperParameters`) }, "studentModel": string, "pipelineRootDirectory": string, "tuningMode": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#TuningMode`), // teacher_model "baseTeacherModel": string, "tunedTeacherModelSource": string // Union type "validationDatasetUri": string } ``` |

## DistillationHyperParameters

蒸餾的超參數。
欄位 `adapterSize` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#AdapterSize`)`` 選填。用於蒸餾的配接器大小。
`learningRate` `number` 選填。指定用於微調的學習率。與 `learningRateMultiplier` 互斥。此功能僅適用於開放原始碼模型。
`batchSize` `string (https://developers.google.com/discovery/v1/type-format format)` 選填。用於微調的批次大小。此功能僅適用於開放原始碼模型。
`epochCount` `string (https://developers.google.com/discovery/v1/type-format format)` 選填。訓練期間模型對整個訓練資料集進行的完整遍數。
`learningRateMultiplier` `number` 選填。用於調整預設學習率的乘數。

| JSON 表示法 |
|---|
| ``` { "adapterSize": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#AdapterSize`), "learningRate": number, "batchSize": string, "epochCount": string, "learningRateMultiplier": number } ``` |

## PartnerModelTuningSpec

合作夥伴模型的微調規格。
欄位 `trainingDatasetUri` `string` 必填。包含用於微調之訓練資料集的檔案的 Cloud Storage 路徑。資料集必須採用 JSONL 檔案格式。
`validationDatasetUri` `string` 選填。包含用於微調之驗證資料集的檔案的 Cloud Storage 路徑。資料集必須採用 JSONL 檔案格式。
`hyperParameters` ``map (key: string, value: value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format))`` 用於微調的超參數。接受的 hyperParameters 及其有效值範圍會因基礎模型而異。

| JSON 表示法 |
|---|
| ``` { "trainingDatasetUri": string, "validationDatasetUri": string, "hyperParameters": { string: value, ... } } ``` |

## ReinforcementTuningSpec

強化微調的微調規格。
欄位 `hyperParameters` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#ReinforcementTuningHyperParameters`)`` 選填。強化微調的超參數。
`training_dataset` `Union type` 要用於訓練的資料集。以下為互斥欄位清單。在回應中最多只會設定其中一個欄位：`trainingDatasetUri` `string` 包含用於微調之訓練資料集的檔案的 Cloud Storage 路徑。資料集必須採用 JSONL 檔案格式。
互斥欄位結束。`validation_dataset` `Union type` 要用於驗證的資料集。以下為互斥欄位清單。在回應中最多只會設定其中一個欄位：`validationDatasetUri` `string` 包含用於微調之驗證資料集的檔案的 Cloud Storage 路徑。資料集必須採用 JSONL 檔案格式。
互斥欄位結束。`reward_config` `Union type` 強化微調的獎勵函式設定。以下為互斥欄位清單。在回應中最多只會設定其中一個欄位：`singleRewardConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#SingleReinforcementTuningRewardConfig`)`` 強化微調的單一獎勵函式設定。
`compositeRewardConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#CompositeReinforcementTuningRewardConfig`)`` 強化微調的複合獎勵函式設定。
互斥欄位結束。

| JSON 表示法 |
|---|
| ``` { "hyperParameters": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#ReinforcementTuningHyperParameters`) }, // training_dataset "trainingDatasetUri": string // Union type // validation_dataset "validationDatasetUri": string // Union type // reward_config "singleRewardConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#SingleReinforcementTuningRewardConfig`) }, "compositeRewardConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#CompositeReinforcementTuningRewardConfig`) } // Union type } ``` |

## SingleReinforcementTuningRewardConfig

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#SingleReinforcementTuningRewardConfig` 會定義一項用於 RL 微調的單一獎勵函式設定。每次獎勵計算／評估包含兩個階段：

1. 第 1 階段：透過規則運算式擷取，從範例回應中剖析重要部分的資訊；或者直接採用未經修改的範例回應。
2. 第 2 階段：呼叫已設定的獎勵評分器來計算獎勵。
欄位 `rewardName` `string` 用於識別每個單一強化微調獎勵的專屬獎勵名稱。
`parseResponseConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#ReinforcementTuningParseResponseConfig`)`` 定義如何剖析範例回應。

舉例來說，假設有一個用於評估獎勵的範例回應，使用者可能只想擷取範例回應中 `<ans>` 與 `</ans>` 之間的文字，若有多個這類標記，則只保留最後一個。為了達成這個目的，使用者可以使用 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#ResponseParseType.ENUM_VALUES.REGEX_EXTRACT` 剖析類型定義規則運算式 `".*<ans>(.*?)</ans>"`。
`reward_scorer` `Union type` 剖析範例回應後，RL 微調會將原始訓練／驗證資料 `example` 與剖析後的回應傳遞給已設定的獎勵評分器，以評估獎勵。以下為互斥欄位清單。在回應中最多只會設定其中一個欄位：`codeExecutionRewardScorer` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#ReinforcementTuningCodeExecutionRewardScorer`)`` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#ReinforcementTuningCodeExecutionRewardScorer` 用於為程式碼執行使用案例評分剖析後的回應。
`stringMatchRewardScorer` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#ReinforcementTuningStringMatchRewardScorer`)`` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#ReinforcementTuningStringMatchRewardScorer` 用於為簡單字串比對使用案例評分剖析後的回應，以比對參照答案。
`autoraterScorer` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#ReinforcementTuningAutoraterScorer`)`` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#ReinforcementTuningAutoraterScorer` 用於根據自動評分器計算的分數，為剖析後的回應評分。
`cloudRunRewardScorer` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#ReinforcementTuningCloudRunRewardScorer`)`` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#ReinforcementTuningCloudRunRewardScorer` 用於透過呼叫 Cloud Run 服務，為剖析後的回應評分。
互斥欄位結束。

| JSON 表示法 |
|---|
| ``` { "rewardName": string, "parseResponseConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#ReinforcementTuningParseResponseConfig`) }, // reward_scorer "codeExecutionRewardScorer": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#ReinforcementTuningCodeExecutionRewardScorer`) }, "stringMatchRewardScorer": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#ReinforcementTuningStringMatchRewardScorer`) }, "autoraterScorer": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#ReinforcementTuningAutoraterScorer`) }, "cloudRunRewardScorer": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#ReinforcementTuningCloudRunRewardScorer`) } // Union type } ``` |

## ReinforcementTuningCodeExecutionRewardScorer

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#ReinforcementTuningCodeExecutionRewardScorer` 可讓使用者實作函式，以評估範例回應的獎勵。函式簽名如下：

    def evaluate(example: dict[str, Any], response: dict[str, Any]) -> float:
      ...

`example` 是 ProtoJSON 格式的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#ReinforcementTuningExample`（也就是說，格式與訓練／驗證資料集中的某一行相同，但鍵必須採用駝峰式大小寫）。系統指令（也就是 `example.get("systemInstruction")`）與參照（也就是 `example.get("references")`）也會包含在提供的 `example` 中，前提是這些內容已在訓練／驗證資料集中設定。

`response` 是 ProtoJSON 格式的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/Content`（也就是說，鍵必須採用駝峰式大小寫），與 Gemini 模型的線上預測回應相同。

注意：`evaluate` 函式輸出的獎勵會限制在 `[-1, 1]` 範圍內，也就是說，`reward = max(min(reward, 1.0), -1.0)`。
欄位 `pythonCodeSnippet` `string` 用於評估獎勵的 Python 程式碼片段，以字串表示。

以下是一個 Python 程式碼片段範例，當剖析後的回應與每個提示參照對應表中使用者提供的參照答案相符時，會傳回獎勵 `1.0`。

    def evaluate(example, response) -> float:
      response_str = response.get("parts", [])[0]["text"]
      references = example.get("references", {})

      if response_str == references.get("concise_answer"):
        return 1.0
      return -1.0

注意：evaluate 函式輸出的獎勵會限制在 `[-1, 1]` 範圍內，也就是說，`reward = max(min(reward, 1.0), -1.0)`。

| JSON 表示法 |
|---|
| ``` { "pythonCodeSnippet": string } ``` |

## ReinforcementTuningStringMatchRewardScorer

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#ReinforcementTuningStringMatchRewardScorer` 用於為字串比對使用案例評分剖析後的回應。舉例來說，對於數學問題，使用者可以使用字串比對評分器，檢查是否產生了正確的確切答案。

注意：如果 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#ReinforcementTuningStringMatchRewardScorer.FIELDS.wrong_answer_reward` 或 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#ReinforcementTuningStringMatchRewardScorer.FIELDS.correct_answer_reward` 超出範圍，字串比對獎勵函式傳回的獎勵會限制在 `[-1, 1]` 範圍內，也就是說，`reward = max(min(reward, 1.0), -1.0)`。
欄位 `expression` `Union type` 使用字串比對運算式或 JSON 比對運算式評估剖析後的回應。以下為互斥欄位清單。在回應中最多只會設定其中一個欄位：`stringMatchExpression` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#StringMatchExpression`)`` 使用字串比對運算式評估剖析後的回應。
`jsonMatchExpression` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#JsonMatchExpression`)`` 使用 JSON 比對運算式評估剖析後的回應。
互斥欄位結束。`wrongAnswerReward` `number` 若剖析後的回應評估為 `false`，則會傳回錯誤答案獎勵。所有錯誤答案都會獲得相同的獎勵。
`correctAnswerReward` `number` 若剖析後的回應評估為 `true`，則會傳回正確答案獎勵。所有正確答案都會獲得相同的獎勵。

| JSON 表示法 |
|---|
| ``` { // expression "stringMatchExpression": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#StringMatchExpression`) }, "jsonMatchExpression": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#JsonMatchExpression`) } // Union type "wrongAnswerReward": number, "correctAnswerReward": number } ``` |

## StringMatchExpression

使用比對類型，根據運算式評估剖析後的回應。如果 `MatchOperation(target, expression)` 評估為 `true`，則傳回 `true`，否則傳回 `false`。
欄位 `matchOperation` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#MatchOperation`)`` 用於評估獎勵的比對運算。
`expression` `string` 要用於評估獎勵比對的字串或規則運算式。

使用者也可以提供 `{key: value}` 格式的參照對應表，其 `value` 會用來取代 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#StringMatchExpression.FIELDS.expression` 中的預留位置 {{references.key}}。

舉例來說，如果在訓練／驗證資料集中定義了以下 `references`：

    {
      "systemInstruction": ...,
      "contents": ...,
      "references": {
        "concise_answer": "Yes",
        "verbose_answer": "The answer is <ans>Yes</ans>"
      }
    }

如果使用者定義了以下 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#StringMatchExpression`：

    {
      "matchOperation": "REGEX_CONTAINS",
      "expression":
        ".*{{references.concise_answer}}.*"
    }

在評估每個範例回應的獎勵時，這個 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#StringMatchExpression` 會替換如下：

    {
      "matchOperation": "REGEX_CONTAINS",
      "expression": ".*Yes.*"
    }

| JSON 表示法 |
|---|
| ``` { "matchOperation": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#MatchOperation`), "expression": string } ``` |

## MatchOperation

用於評估獎勵的比對運算。

| Enums ||
|---|---|
| `MATCH_OPERATION_UNSPECIFIED` | 預設值。若未設定，將會傳回使用者錯誤。 |
| `REGEX_CONTAINS` | 相當於 [GoogleSQL](https://cloud.google.com/bigquery/docs/reference/standard-sql/string_functions#regexp_contains) `REGEX_CONTAINS(target, expression)`。 |
| `PARTIAL_MATCH` | 如果 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#StringMatchExpression.FIELDS.expression` 是目標的子字串，比對運算會傳回 `true`。 |
| `EXACT_MATCH` | 如果 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#StringMatchExpression.FIELDS.expression` 與目標完全相符，比對運算會傳回 `true`。 |

## JsonMatchExpression

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#JsonMatchExpression` 支援將剖析後的回應轉換為 JSON 格式、找出 JSON 回應中與第一層 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#JsonMatchExpression.FIELDS.key_name` 相符的值，並對相符的 JSON 值執行 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#StringMatchExpression` 運算。
欄位 `valueStringMatchExpression` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#StringMatchExpression`)`` 用於比對從剖析後回應的 JSON 表示法中擷取的值的字串比對運算式。
`keyName` `string` 要在 JSON 格式的剖析後回應中尋找值的鍵名稱。僅支援第一層鍵比對。

| JSON 表示法 |
|---|
| ``` { "valueStringMatchExpression": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#StringMatchExpression`) }, "keyName": string } ``` |

## ReinforcementTuningAutoraterScorer

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#ReinforcementTuningAutoraterScorer` 用於為以分類為基礎的自動評分器使用案例評分剖析後的回應。舉例來說，對於數學問題，使用者可以使用以分類為基礎的自動評分器，根據自動評分器剖析後的回應與參照答案的比對結果計算獎勵。
欄位 `autoraterPrompt` `string` 提供給自動評分器、用於為剖析後的範例回應評分的提示詞。此欄位支援下列預留位置，系統會在評分前加以取代：

- `{{prompt}}`
- `{{response}}`
- `{{system_instruction}}`
- `{{references.key}}`
`autoraterConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/AutoraterConfig`)`` 以分類為基礎的自動評分器的 Autorater 設定
`autoraterResponseParseConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#ReinforcementTuningParseResponseConfig`)`` 剖析自動評分器傳回的回應以進行評分。舉例來說，如果自動評分器的回應將獎勵儲存在 `<ans>2.0</ans>` 區塊中，只要定義使用規則運算式 `".*<ans>(.*?)</ans>"` 的剖析回應設定，就會傳回分數 `"2.0"`。
`autorater_scorer` `Union type` 用於為自動評分器回應評分的評分器。以下為互斥欄位清單。在回應中最多只會設定其中一個欄位：`parsedResponseConversionScorer` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#ParsedResponseConversionScorer`)`` 透過將剖析後的自動評分器回應直接轉換為浮點數獎勵，為自動評分器回應評分。

注意：獎勵會限制在 `[-1, 1]` 範圍內，也就是說，`reward = max(min(reward, 1.0), -1.0)`。
`exactMatchScorer` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#ExactMatchScorer`)`` 透過使用字串比對獎勵評分器，為自動評分器回應評分。
互斥欄位結束。

| JSON 表示法 |
|---|
| ``` { "autoraterPrompt": string, "autoraterConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/AutoraterConfig`) }, "autoraterResponseParseConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#ReinforcementTuningParseResponseConfig`) }, // autorater_scorer "parsedResponseConversionScorer": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#ParsedResponseConversionScorer`) }, "exactMatchScorer": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#ExactMatchScorer`) } // Union type } ``` |

## ParsedResponseConversionScorer

此型別沒有任何欄位。
透過將剖析後的自動評分器回應直接轉換為浮點數獎勵，為回應評分。

注意：獎勵會限制在 `[-1, 1]` 範圍內，也就是說，`reward = max(min(reward, 1.0), -1.0)`。

## ExactMatchScorer

透過使用完全字串比對獎勵評分器，為自動評分器回應評分。
欄位 `correctAnswerReward` `number` 如果剖析後的回應字串等於運算式，就指派此獎勵分數。
`wrongAnswerReward` `number` 如果剖析後的獎勵值不等於運算式，就指派此獎勵分數。
`expression` `string` 要比對以進行評分的字串運算式。此欄位支援 {{references.key}} 格式的預留位置，系統會在比對前加以取代。這個 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#ExactMatchScorer.FIELDS.expression` 不支援規則運算式。

舉例來說，使用者可以依下列方式定義 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#ExactMatchScorer`：

    {
      "correctAnswerReward": 1.0,
      "wrongAnswerReward": -1.0,
      "expression":
        "{{references.concise_answer}}"
    }

在評估每個剖析後的自動評分器回應的獎勵時，如果訓練／驗證資料集中的提示參照包含下列欄位：

    {
      "example": ...,
      "references": {
        "concise_ansser": "Yes",
        "verbose_answer": "The answer is <ans>Yes</ans>"
      }
    }

上述 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#ExactMatchScorer` 在評分時會替換如下：

    {
      "correctAnswerReward": 1.0,
      "wrongAnswerReward": -1.0,
      "expression": "Yes"
    }

如果*剖析後*的自動評分器回應等於字串 `"Yes"`，則獎勵為 `1.0`，否則獎勵為 `-1.0`。

| JSON 表示法 |
|---|
| ``` { "correctAnswerReward": number, "wrongAnswerReward": number, "expression": string } ``` |

## ReinforcementTuningParseResponseConfig

定義如何剖析用於強化微調的範例回應設定。剖析後的回應（也就是子字串）會傳遞給獎勵函式。

舉例來說，輸入提示詞可能是：
> "先針對問題 A 逐步思考，最後在 \<ans\> \</ans\> 區塊中輸出答案。"

微調中模型的範例回應可能如下所示：
> "\<ans\>Yes\</ans\>"

在此情況下，使用者可以定義下列剖析設定：

    {
      "parseType": "REGEX_EXTRACT",
      "regexExtractExpression": ".*<ans>(.*?)</ans>"
    }

產生的剖析後回應會是 `"Yes"`，並會傳遞給獎勵函式以評估獎勵。
欄位 `parseType` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#ResponseParseType`)`` 定義剖析範例回應的類型。
`regexExtractExpression` `string` 定義用於擷取範例回應重要部分的規則運算式。只有在 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#ReinforcementTuningParseResponseConfig.FIELDS.parse_type` 為 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#ResponseParseType.ENUM_VALUES.REGEX_EXTRACT` 時，才會使用這個欄位。

| JSON 表示法 |
|---|
| ``` { "parseType": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#ResponseParseType`), "regexExtractExpression": string } ``` |

## ResponseParseType

定義剖析範例回應的類型。

| Enums ||
|---|---|
| `RESPONSE_PARSE_TYPE_UNSPECIFIED` | 預設值。改用 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#ResponseParseType.ENUM_VALUES.IDENTITY`。 |
| `IDENTITY` | 原樣傳回範例回應。 |
| `REGEX_EXTRACT` | 使用規則運算式擷取範例回應的重要部分。類似於 [GoogleSQL](https://cloud.google.com/bigquery/docs/reference/standard-sql/string_functions#regexp_extract) `REGEX_EXTRACT(response, regexExtractExpression)`，但不同之處在於，如果有多個相符項目，將會傳回最後一個相符項目。 |

## ReinforcementTuningCloudRunRewardScorer

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#ReinforcementTuningCloudRunRewardScorer` 可讓使用者透過 GCP Cloud Run 實作獎勵函式。相較於在沙箱中執行且無法存取網際網路的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#ReinforcementTuningCodeExecutionRewardScorer`，Cloud Run 獎勵評分器完全由使用者控制。

Cloud Run 服務應實作下列 HTTP API：

HTTP 方法：`POST`

HTTP 要求主體：

    {
      "example": ReinforcementTuningExample,
      "response": Content,
      "metadata": {
        "step": int
        "tuning_job_id": int64
      }
    }

- `example` 是 ProtoJSON 格式的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#ReinforcementTuningExample`（也就是說，格式與訓練／驗證資料集中的某一行相同，但鍵必須採用駝峰式大小寫）。系統指令（也就是 `example.get("systemInstruction")`）與參照（也就是 `example.get("references")`）也會包含在提供的 `example` 中，前提是這些內容已在訓練／驗證資料集中設定。
- `response` 是 ProtoJSON 格式的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/Content`（也就是說，鍵必須採用駝峰式大小寫），與 Gemini 模型的線上預測回應相同。

HTTP 回應主體：

    {
      "reward": float,
      "user_requested_aux_info": str // Optional
    }

`
`

其中 "user_requested_aux_info" 欄位是使用者提供的任何（選填）字串，用於協助偵錯。這個欄位採用蛇形命名法。在呼叫 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs/validateReinforcementTuningReward#google.cloud.aiplatform.v1beta1.GenAiTuningService.ValidateReinforcementTuningReward` API 時，這個欄位特別有用，因為如果 Cloud Run 獎勵函式在 HTTP 回應中設定了這個欄位，proto 欄位（而非 Cloud Run HTTP 回應主體）`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs/validateReinforcementTuningReward#ReinforcementTuningRewardInfo.FIELDS.user_requested_aux_info` 就會填入值。

以下是 HTTP 要求與回應主體的範例。

HTTP 要求主體範例：

    {
      "example": {
        "contents": [
          {
            "role": "user",
            "parts": [
              {
                "text": "What is the capital of France?"
              }
            ]
          }
        ],
        "references": {
          "answer": "Paris"
        }
      },
      "response": {
        "parts": [
          {
            "text": "London"
          }
        ]
      },
      "metadata": {
        "step": 1,
        "tuning_job_id": 123456789
      }
    }

HTTP 回應主體範例：

    {
      "reward": -1.0
    }

注意：Cloud Run 獎勵函式輸出的獎勵會限制在 `[-1, 1]` 範圍內，也就是說，`reward = max(min(reward, 1.0), -1.0)`。
欄位 `cloudRunUri` `string` 將用於計算獎勵的 Cloud Run 服務 URI。[Agent Platform Secure Fine Tuning service Agent](https://docs.cloud.google.com/iam/docs/service-agents#vertex-ai-secure-fine-tuning-service-agent)（`service-<PROJECT_NUMBER>@gcp-sa-vertex-tune.iam.gserviceaccount.com`）必須獲得權限（例如在 IAM 中授予 `roles/run.invoker`），才能呼叫 Cloud Run 服務。

| JSON 表示法 |
|---|
| ``` { "cloudRunUri": string } ``` |

## CompositeReinforcementTuningRewardConfig

強化微調的複合獎勵函式設定。
欄位 `weightedRewardConfigs[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#WeightedRewardConfig`)`` 具權重的獎勵函式設定清單。

| JSON 表示法 |
|---|
| ``` { "weightedRewardConfigs": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#WeightedRewardConfig`) } ] } ``` |

## WeightedRewardConfig

具權重的獎勵函式設定。權重會用於將獎勵與其他獎勵合併。
欄位 `rewardConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#SingleReinforcementTuningRewardConfig`)`` 單一獎勵設定。
`weight` `number` 這個單一獎勵對總獎勵的貢獻程度。

總獎勵是單一獎勵與其對應權重的線性組合，也就是說：

    total_reward = (
        weight_a * reward_a + weight_b * reward_b + ...
    ) / (weight_a + weight_b + ...)

| JSON 表示法 |
|---|
| ``` { "rewardConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#SingleReinforcementTuningRewardConfig`) }, "weight": number } ``` |

## ReinforcementTuningHyperParameters

強化微調的超參數。
欄位 `adapterSize` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#AdapterSize`)`` 選填。用於強化微調的配接器大小。
`checkpoint_config` `Union type` 訓練期間的檢查點設定。以下為互斥欄位清單。在回應中最多只會設定其中一個欄位：`checkpointInterval` `integer` 選填。訓練期間每隔多少步驟儲存檢查點。若未設定，每個週期會設定一個檢查點。

`totalSteps = epochCount *
samplesPerPrompt / total_prompts_in_dataset`
互斥欄位結束。`epochCount` `string (https://developers.google.com/discovery/v1/type-format format)` 選填。微調工作的訓練週期數。
`stepCount` `string (https://developers.google.com/discovery/v1/type-format format)` 選填。微調工作的步驟數（與 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#ReinforcementTuningHyperParameters.FIELDS.epoch_count` 互斥）。
`learningRateMultiplier` `number` 選填。強化微調的學習率乘數。
`samplesPerPrompt` `integer` 選填。微調期間每個提示詞要產生的不同回應數量。
`thinkingBudget` `integer` 選填。微調工作要最佳化的思考預算（僅適用於 Gemini 2.5）。

- -1 表示動態思考
- 0 表示不思考
- \> 0 表示以 token 為單位的思考預算

若未設定，預設為 -1（動態思考）。
`batchSize` `integer` 選填。微調工作的批次大小。指在一個訓練步驟中要處理的提示詞數量。若未設定，系統會自動決定批次大小。
`evaluateInterval` `integer` 選填。訓練期間每隔多少步驟評估微調工作。若未設定，每個週期會執行一次評估。`totalSteps = epochCount * samplesPerPrompt / total_prompts_in_dataset`
`maxOutputTokens` `integer` 選填。每個提示詞要產生的 token 數量上限。預設值為 32768。
`thinkingLevel` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#ReinforcementTuningThinkingLevel`)`` 表示微調期間的思考深度上限。從 Gemini 3.5 模型開始，舊的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#ReinforcementTuningHyperParameters.FIELDS.thinking_budget` 將不再受到支援；若設定此參數，將會導致使用者錯誤。使用者應改用 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#ReinforcementTuningHyperParameters.FIELDS.thinking_level` 參數來控制思考深度上限。

| JSON 表示法 |
|---|
| ``` { "adapterSize": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#AdapterSize`), // checkpoint_config "checkpointInterval": integer // Union type "epochCount": string, "stepCount": string, "learningRateMultiplier": number, "samplesPerPrompt": integer, "thinkingBudget": integer, "batchSize": integer, "evaluateInterval": integer, "maxOutputTokens": integer, "thinkingLevel": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#ReinforcementTuningThinkingLevel`) } ``` |

## ReinforcementTuningThinkingLevel

表示微調工作的思考程度。

| Enums ||
|---|---|
| `REINFORCEMENT_TUNING_THINKING_LEVEL_UNSPECIFIED` | 未指定思考等級。 |
| `MINIMAL` | 幾乎不思考或完全不思考。 |
| `LOW` | 低思考等級。 |
| `MEDIUM` | 中思考等級。 |
| `HIGH` | 高思考等級。 |

## VeoTuningSpec

Veo 模型微調的微調規格。
欄位 `trainingDatasetUri` `string` 必填。用於微調的訓練資料集。資料集可以指定為 JSONL 檔案的 Cloud Storage 路徑，或 Vertex Multimodal Dataset 的資源名稱。
`validationDatasetUri` `string` 選填。用於微調的驗證資料集。資料集可以指定為 JSONL 檔案的 Cloud Storage 路徑，或 Vertex Multimodal Dataset 的資源名稱。
`hyperParameters` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#VeoHyperParameters`)`` 選填。Veo 的超參數。

| JSON 表示法 |
|---|
| ``` { "trainingDatasetUri": string, "validationDatasetUri": string, "hyperParameters": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#VeoHyperParameters`) } } ``` |

## VeoHyperParameters

Veo 的超參數。
欄位 `epochCount` `string (https://developers.google.com/discovery/v1/type-format format)` 選填。訓練期間模型對整個訓練資料集進行的完整遍數。
`learningRateMultiplier` `number` 選填。用於調整預設學習率的乘數。
`tuningTask` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#TuningTask`)`` Veo 的微調工作。
`adapterSize` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#AdapterSize_1`)`` 選填。LoRA 微調的配接器大小。
`veoDataMixtureRatio` `number` 選填。要在訓練混合資料中使用的 Google 內部資料集比例，範圍為 `[0, 1)`。如果設為 `0.2`，表示訓練時會使用 20% 的 Google 內部資料集和 80% 的使用者資料集。若未設定，預設值為 0.1。
`tuningSpeed` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#TuningSpeed`)`` 微調工作的速度。僅支援 Veo 3.0 模型。

| JSON 表示法 |
|---|
| ``` { "epochCount": string, "learningRateMultiplier": number, "tuningTask": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#TuningTask`), "adapterSize": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#AdapterSize_1`), "veoDataMixtureRatio": number, "tuningSpeed": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#TuningSpeed`) } ``` |

## TuningTask

定義用於 Veo 的微調工作的列舉。

| 列舉 ||
|---|---|
| `TUNING_TASK_UNSPECIFIED` | 預設值。此值未使用。 |
| `TUNING_TASK_I2V` | 影像轉影片的微調工作。 |
| `TUNING_TASK_T2V` | 文字轉影片的微調工作。 |
| `TUNING_TASK_R2V` | 參照轉影片的微調工作。 |

## TuningSpeed

微調工作的速度。僅支援 Veo 3.0 模型。

| Enums ||
|---|---|
| `TUNING_SPEED_UNSPECIFIED` | 預設值／未設定值。對於 Veo 3.0 模型，預設為 FAST。 |
| `REGULAR` | 一般微調速度。 |
| `FAST` | 快速微調速度。 |

## AdapterSize

LoRA 微調的配接器大小。

| 列舉 ||
|---|---|
| `ADAPTER_SIZE_UNSPECIFIED` | 未指定配接器大小。 |
| `ADAPTER_SIZE_EIGHT` | 配接器大小 8。這是 Veo LoRA 微調的預設配接器大小。 |
| `ADAPTER_SIZE_SIXTEEN` | 配接器大小 16。 |
| `ADAPTER_SIZE_THIRTY_TWO` | 配接器大小 32。 |

## VeoLoraTuningSpec

Veo LoRA 模型微調的微調規格。
欄位 `trainingDatasetUri` `string` 必填。用於微調的訓練資料集。資料集可以指定為 JSONL 檔案的 Cloud Storage 路徑，或 Vertex Multimodal Dataset 的資源名稱。
`validationDatasetUri` `string` 選填。用於微調的驗證資料集。資料集可以指定為 JSONL 檔案的 Cloud Storage 路徑，或 Vertex Multimodal Dataset 的資源名稱。
`hyperParameters` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#VeoHyperParameters`)`` 選填。Veo LoRA 的超參數。

| JSON 表示法 |
|---|
| ``` { "trainingDatasetUri": string, "validationDatasetUri": string, "hyperParameters": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#VeoHyperParameters`) } } ``` |

## TunedModel

與此 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.tuningJobs#TuningJob` 相關聯的 Model Registry 模型與線上預測端點。
欄位 `model` `string` 僅供輸出。TunedModel 的資源名稱。格式：

`projects/{project}/locations/{location}/models/{model}@{versionId}`

從基礎模型進行微調時，版本 ID 會是 1。

進行連續微調時，若已設定提供的 tunedModelDisplayName，且與父模型的顯示名稱不同，微調後的模型會有一個版本為 1 的新父模型。否則，版本 ID 會從父模型的最後版本 ID 遞增 1。例如，

`projects/{project}/locations/{location}/models/{model}@{last_version_id +
1}`
欄位 `endpoint` `string` 僅供輸出。Endpoint 的資源名稱。格式：`projects/{project}/locations/{location}/endpoints/{endpoint}`。
欄位 `checkpoints[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#TunedModelCheckpoint`)`` 僅供輸出。與此 TunedModel 相關聯的檢查點。此欄位只會為啟用中繼檢查點的微調工作填入。

| JSON 表示法 |
|---|
| ``` { "model": string, "endpoint": string, "checkpoints": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#TunedModelCheckpoint`) } ] } ``` |

## TunedModelCheckpoint

微調工作之微調模型的 TunedModelCheckpoint。
欄位 `checkpointId` `string` 檢查點的 ID。
欄位 `epoch` `string (https://developers.google.com/discovery/v1/type-format format)` 檢查點的 epoch。
欄位 `step` `string (https://developers.google.com/discovery/v1/type-format format)` 檢查點的步驟。
欄位 `endpoint` `string` 檢查點所部署至的 Endpoint 資源名稱。格式：`projects/{project}/locations/{location}/endpoints/{endpoint}`。

| JSON 表示法 |
|---|
| ``` { "checkpointId": string, "epoch": string, "step": string, "endpoint": string } ``` |

## TuningDataStats

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.tuningJobs#TuningJob` 的微調資料統計值。
欄位 `tuning_data_stats` `Union type` 以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `supervisedTuningDataStats` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#SupervisedTuningDataStats`)`` SFT 微調資料統計資料。
`distillationDataStats` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#DistillationDataStats`)`` 僅供輸出。 蒸餾提示資料集的統計資料。這些統計資料不包含從教師模型取樣的回應。
互斥欄位結束。

| JSON 表示法 |
|---|
| ``` { // tuning_data_stats "supervisedTuningDataStats": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#SupervisedTuningDataStats`) }, "distillationDataStats": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#DistillationDataStats`) } // Union type } ``` |

## SupervisedTuningDataStats

Supervised Tuning 的微調資料統計資料。
欄位 `tuningDatasetExampleCount` `string (https://developers.google.com/discovery/v1/type-format format)` 僅供輸出。 微調資料集中的範例數。
欄位 `totalTuningCharacterCount` `string (https://developers.google.com/discovery/v1/type-format format)` 僅供輸出。 微調資料集中的微調字元數。
欄位 `totalBillableCharacterCount
(deprecated)` `string (https://developers.google.com/discovery/v1/type-format format)`

> [!WARNING]
> This item is deprecated!

僅供輸出。 微調資料集中可計費字元數。
欄位 `totalBillableTokenCount` `string (https://developers.google.com/discovery/v1/type-format format)` 僅供輸出。 微調資料集中可計費 token 數。
欄位 `tuningStepCount` `string (https://developers.google.com/discovery/v1/type-format format)` 僅供輸出。 此微調工作的微調步驟數。
欄位 `userInputTokenDistribution` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#SupervisedTuningDatasetDistribution`)`` 僅供輸出。 使用者輸入 token 的資料集分布。
欄位 `userOutputTokenDistribution` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#SupervisedTuningDatasetDistribution`)`` 僅供輸出。 使用者輸出 token 的資料集分布。
欄位 `userMessagePerExampleDistribution` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#SupervisedTuningDatasetDistribution`)`` 僅供輸出。 每個範例的訊息資料集分布。
欄位 `userDatasetExamples[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/Content`)`` 僅供輸出。 訓練資料集 URI 中的範例使用者訊息。
欄位 `totalTruncatedExampleCount` `string (https://developers.google.com/discovery/v1/type-format format)` 僅供輸出。 資料集中已捨棄的範例數。 範例可能因下列原因遭到捨棄：token 過多、包含無效影像、包含過多影像等。
欄位 `truncatedExampleIndices[]` `string (https://developers.google.com/discovery/v1/type-format format)` 僅供輸出。 已捨棄範例索引的部分取樣（從 1 開始）。
欄位 `droppedExampleReasons[]` `string` 僅供輸出。 針對 `truncatedExampleIndices` 中的每個索引，提供範例遭捨棄的使用者可見原因。

| JSON 表示法 |
|---|
| ``` { "tuningDatasetExampleCount": string, "totalTuningCharacterCount": string, "totalBillableCharacterCount": string, "totalBillableTokenCount": string, "tuningStepCount": string, "userInputTokenDistribution": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#SupervisedTuningDatasetDistribution`) }, "userOutputTokenDistribution": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#SupervisedTuningDatasetDistribution`) }, "userMessagePerExampleDistribution": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#SupervisedTuningDatasetDistribution`) }, "userDatasetExamples": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/Content`) } ], "totalTruncatedExampleCount": string, "truncatedExampleIndices": [ string ], "droppedExampleReasons": [ string ] } ``` |

## SupervisedTuningDatasetDistribution

Supervised Tuning 的資料集分布。
欄位 `sum` `string (https://developers.google.com/discovery/v1/type-format format)` 僅供輸出。 指定值母體的總和。
欄位 `billableSum` `string (https://developers.google.com/discovery/v1/type-format format)` 僅供輸出。 指定值母體中可計費值的總和。
欄位 `min` `number` 僅供輸出。 母體值的最小值。
欄位 `max` `number` 僅供輸出。 母體值的最大值。
欄位 `mean` `number` 僅供輸出。 母體值的算術平均數。
欄位 `median` `number` 僅供輸出。 母體值的中位數。
欄位 `p5` `number` 僅供輸出。 母體值的第 5 百分位數。
欄位 `p95` `number` 僅供輸出。 母體值的第 95 百分位數。
欄位 `buckets[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#DatasetBucket`)`` 僅供輸出。 定義直方圖桶。

| JSON 表示法 |
|---|
| ``` { "sum": string, "billableSum": string, "min": number, "max": number, "mean": number, "median": number, "p5": number, "p95": number, "buckets": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#DatasetBucket`) } ] } ``` |

## DatasetBucket

用於為給定值母體的分布建立直方圖的資料集值區間。
欄位 `count` `number` 僅供輸出。值區間中的值數量。
`left` `number` 僅供輸出。值區間的下界。
`right` `number` 僅供輸出。值區間的上界。

| JSON 表示法 |
|---|
| ``` { "count": number, "left": number, "right": number } ``` |

## DistillationDataStats

蒸餾提示資料集的統計資料。這些統計資料不包含從教師模型取樣的回應。
欄位 `trainingDatasetStats` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#DatasetStats`)`` 僅供輸出。 針對訓練資料集計算的統計資料。

| JSON 表示法 |
|---|
| ``` { "trainingDatasetStats": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#DatasetStats`) } } ``` |

## DatasetStats

對微調資料集計算的統計資料。
欄位 `tuningDatasetExampleCount` `string (https://developers.google.com/discovery/v1/type-format format)` 僅供輸出。 微調資料集中的範例數。
欄位 `totalBillableTokenCount` `string (https://developers.google.com/discovery/v1/type-format format)` 僅供輸出。 微調資料集中可計費 token 數。
欄位 `totalTuningCharacterCount` `string (https://developers.google.com/discovery/v1/type-format format)` 僅供輸出。 微調資料集中的微調字元數。
欄位 `totalBillableCharacterCount` `string (https://developers.google.com/discovery/v1/type-format format)` 僅供輸出。 微調資料集中可計費字元數。
欄位 `tuningStepCount` `string (https://developers.google.com/discovery/v1/type-format format)` 僅供輸出。 此微調工作的微調步驟數。
欄位 `userInputTokenDistribution` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#DatasetDistribution`)`` 僅供輸出。 使用者輸入 token 的資料集分布。
欄位 `userMessagePerExampleDistribution` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#DatasetDistribution`)`` 僅供輸出。 每個範例的訊息資料集分布。
欄位 `userDatasetExamples[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/Content`)`` 僅供輸出。 訓練資料集 URI 中的範例使用者訊息。
欄位 `droppedExampleIndices[]` `string (https://developers.google.com/discovery/v1/type-format format)` 僅供輸出。 已捨棄範例索引的部分取樣（從 1 開始）。
欄位 `droppedExampleReasons[]` `string` 僅供輸出。 針對 `droppedExampleIndices` 中的每個索引，提供範例遭捨棄的使用者可見原因。
`dataset_examples` `Union type` 訓練資料集 URI 中的範例使用者資料集範例。這將取代舊的 `user_dataset_examples` 欄位。以下為互斥欄位清單。在回應中最多只會設定其中一個欄位：`reinforcementTuningUserDatasetExamples` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#ReinforcementTuningUserDatasetExamples`)`` 僅供輸出。 強化微調的訓練資料集 URI 中的範例使用者資料集範例。
互斥欄位結束。`userOutputTokenDistribution` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#DatasetDistribution`)`` 僅供輸出。 使用者輸出 token 的資料集分布。

| JSON 表示法 |
|---|
| ``` { "tuningDatasetExampleCount": string, "totalBillableTokenCount": string, "totalTuningCharacterCount": string, "totalBillableCharacterCount": string, "tuningStepCount": string, "userInputTokenDistribution": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#DatasetDistribution`) }, "userMessagePerExampleDistribution": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#DatasetDistribution`) }, "userDatasetExamples": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/Content`) } ], "droppedExampleIndices": [ string ], "droppedExampleReasons": [ string ], // dataset_examples "reinforcementTuningUserDatasetExamples": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#ReinforcementTuningUserDatasetExamples`) } // Union type "userOutputTokenDistribution": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#DatasetDistribution`) } } ``` |

## ReinforcementTuningUserDatasetExamples

訓練資料集中的強化微調使用者資料範例。內容經過截斷，以便在使用者介面中更清楚地顯示。
欄位 `userDatasetExamples[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#ReinforcementTuningExample`)`` 顯示給使用者的使用者資料集範例清單。

| JSON 表示法 |
|---|
| ``` { "userDatasetExamples": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#ReinforcementTuningExample`) } ] } ``` |

## ReinforcementTuningExample

Vertex 上 Gemini 強化微調範例的使用者可見格式。
欄位 `contents[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/Content`)`` 代表提示詞的多輪內容。
`references` `map (key: string, value: string)` 指定提示詞的參照。鍵是參照的名稱，值就是參照本身。使用者可以將這個欄位與獎勵設定搭配使用，為強化微調計算獎勵。舉例來說，使用者可以設定下列參照：

    {
      "concise_answer": "Yes",
      "verbose_answer": "The answer is <ans>Yes</ans>"
    }

接著，在 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#ReinforcementTuningCodeExecutionRewardScorer` 獎勵函式設定中，舉例來說，使用者可以依下列方式定義 Python 程式碼片段：

    def evaluate(example, response) -> float:
      response_str = response.get("parts", [])[0]["text"]
      references = example.get("references", {})

      if response_str == references.get("concise_answer"):
        return 1.0
      return -1.0

在這種情況下，`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#ReinforcementTuningExample.FIELDS.references` 可用於保存訓練／驗證資料集中這個範例的真實答案。
`systemInstruction` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/Content`)`` 對應使用者可見 `GenerateContentRequest` 中的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#ReinforcementTuningExample.FIELDS.system_instruction`。

| JSON 表示法 |
|---|
| ``` { "contents": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/Content`) } ], "references": { string: string, ... }, "systemInstruction": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/Content`) } } ``` |

## DatasetDistribution

對微調資料集計算的分布。
欄位 `sum` `number` 僅供輸出。 指定值母體的總和。
欄位 `min` `number` 僅供輸出。 母體值的最小值。
欄位 `max` `number` 僅供輸出。 母體值的最大值。
欄位 `mean` `number` 僅供輸出。 母體值的算術平均數。
欄位 `median` `number` 僅供輸出。 母體值的中位數。
欄位 `p5` `number` 僅供輸出。 母體值的第 5 百分位數。
欄位 `p95` `number` 僅供輸出。 母體值的第 95 百分位數。
欄位 `buckets[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#DistributionBucket`)`` 僅供輸出。 定義直方圖桶。

| JSON 表示法 |
|---|
| ``` { "sum": number, "min": number, "max": number, "mean": number, "median": number, "p5": number, "p95": number, "buckets": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#DistributionBucket`) } ] } ``` |

## DistributionBucket

用於為給定值母體的分布建立直方圖的資料集值區間。
欄位 `count` `string (https://developers.google.com/discovery/v1/type-format format)` 僅供輸出。值區間中的值數量。
`left` `number` 僅供輸出。值區間的下界。
`right` `number` 僅供輸出。值區間的上界。

| JSON 表示法 |
|---|
| ``` { "count": string, "left": number, "right": number } ``` |

## EvaluateDatasetRun

微調工作的 Evaluate Dataset Run 結果。
欄位 `operationName
(deprecated)` `string`

> [!WARNING]
> This item is deprecated!

僅供輸出。已淘汰：更新後的架構改用 evaluationRun。
`evaluationRun` `string` 僅供輸出。評估執行作業的資源名稱。格式：`projects/{project}/locations/{location}/evaluationRuns/{evaluation_run_id}`。
`checkpointId` `string` 僅供輸出。評估執行作業中使用的檢查點 ID。僅在評估檢查點時填入。
`evaluateDatasetResponse` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#EvaluateDatasetResponse`)`` 僅供輸出。EvaluationService 的結果。
`error` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Status`)`` 僅供輸出。評估執行作業的錯誤（若有）。

| JSON 表示法 |
|---|
| ``` { "operationName": string, "evaluationRun": string, "checkpointId": string, "evaluateDatasetResponse": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#EvaluateDatasetResponse`) }, "error": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Status`) } } ``` |

## EvaluateDatasetResponse

由 EvaluationService 執行的評估執行作業所得的結果。
`aggregationOutput` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#AggregationOutput`)`` 僅供輸出。從 EvaluationService 的結果衍生的彙總統計資料。
`outputInfo` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#OutputInfo`)`` 僅供輸出。EvaluationService 的輸出資訊。

| JSON 表示法 |
|---|
| ``` { "aggregationOutput": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#AggregationOutput`) }, "outputInfo": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#OutputInfo`) } } ``` |

## AggregationOutput

整個資料集與所有指標的彙總結果。
`dataset` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#EvaluationDataset`)`` 用於評估 \& 彙總的資料集。
`aggregationResults[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#AggregationResult`)`` 每個指標一個 AggregationResult。

| JSON 表示法 |
|---|
| ``` { "dataset": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#EvaluationDataset`) }, "aggregationResults": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#AggregationResult`) } ] } ``` |

## EvaluationDataset

用於評估的資料集。
`source` `Union type` 資料集的來源。以下為互斥欄位清單。在回應中最多只會設定其中一個欄位：`gcsSource` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/GcsSource`)`` 雲端儲存空間來源會保存資料集。目前僅支援一個 Cloud Storage 檔案路徑。
`bigquerySource` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/BigQuerySource`)`` BigQuery 來源會保存資料集。
互斥欄位結束。

| JSON 表示法 |
|---|
| ``` { // source "gcsSource": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/GcsSource`) }, "bigquerySource": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/BigQuerySource`) } // Union type } ``` |

## AggregationResult

單一指標的彙總結果。
欄位 `aggregationMetric` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/AggregationMetric`)`` 彙總指標。
`aggregation_result` `Union type` 彙總結果。以下為互斥欄位清單。在回應中最多只會設定其中一個欄位：`pointwiseMetricResult` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#PointwiseMetricResult`)`` 逐點指標的結果。
`pairwiseMetricResult` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#PairwiseMetricResult`)`` 成對指標的結果。
`exactMatchMetricValue` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#ExactMatchMetricValue`)`` 完全符合指標的結果。
`bleuMetricValue` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#BleuMetricValue`)`` BLEU 指標的結果。
`rougeMetricValue` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#RougeMetricValue`)`` ROUGE 指標的結果。
`customCodeExecutionResult` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#CustomCodeExecutionResult`)`` 程式碼執行指標的結果。
互斥欄位結束。

| JSON 表示法 |
|---|
| ``` { "aggregationMetric": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/AggregationMetric`), // aggregation_result "pointwiseMetricResult": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#PointwiseMetricResult`) }, "pairwiseMetricResult": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#PairwiseMetricResult`) }, "exactMatchMetricValue": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#ExactMatchMetricValue`) }, "bleuMetricValue": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#BleuMetricValue`) }, "rougeMetricValue": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#RougeMetricValue`) }, "customCodeExecutionResult": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#CustomCodeExecutionResult`) } // Union type } ``` |

## PointwiseMetricResult

逐點指標結果的規格。
欄位 `explanation` `string` 僅供輸出。逐點指標分數的說明。
欄位 `customOutput` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#CustomOutput`)`` 僅供輸出。自訂輸出的規格。
欄位 `score` `number` 僅供輸出。逐點指標分數。

| JSON 表示法 |
|---|
| ``` { "explanation": string, "customOutput": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#CustomOutput`) }, "score": number } ``` |

## CustomOutput

自訂輸出的規格。
欄位 `custom_output` `Union type` 自訂輸出。以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `rawOutputs` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#RawOutput`)`` 僅供輸出。原始輸出字串清單。
互斥欄位結束。

| JSON 表示法 |
|---|
| ``` { // custom_output "rawOutputs": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#RawOutput`) } // Union type } ``` |

## RawOutput

原始輸出。
欄位 `rawOutput[]` `string` 僅供輸出。原始輸出字串。

| JSON 表示法 |
|---|
| ``` { "rawOutput": [ string ] } ``` |

## PairwiseMetricResult

成對指標結果的規格。
欄位 `pairwiseChoice` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#PairwiseChoice`)`` 僅供輸出。成對指標選擇。
欄位 `explanation` `string` 僅供輸出。成對指標分數的說明。
欄位 `customOutput` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#CustomOutput`)`` 僅供輸出。自訂輸出的規格。

| JSON 表示法 |
|---|
| ``` { "pairwiseChoice": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#PairwiseChoice`), "explanation": string, "customOutput": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#CustomOutput`) } } ``` |

## PairwiseChoice

成對預測自動評分器偏好。

| Enums ||
|---|---|
| `PAIRWISE_CHOICE_UNSPECIFIED` | 未指定的預測選擇。 |
| `BASELINE` | 基準預測勝出 |
| `CANDIDATE` | 候選預測勝出 |
| `TIE` | 無法判定勝出者 |

## ExactMatchMetricValue

執行個體的精確比對指標值。
欄位 `score` `number` 僅供輸出。精確比對分數。

| JSON 表示法 |
|---|
| ``` { "score": number } ``` |

## BleuMetricValue

執行個體的 Bleu 指標值。
欄位 `score` `number` 僅供輸出。Bleu 分數。

| JSON 表示法 |
|---|
| ``` { "score": number } ``` |

## RougeMetricValue

執行個體的 Rouge 指標值。
欄位 `score` `number` 僅供輸出。Rouge 分數。

| JSON 表示法 |
|---|
| ``` { "score": number } ``` |

## CustomCodeExecutionResult

自訂程式碼執行指標的結果。
欄位 `score` `number` 僅供輸出。自訂程式碼執行分數。

| JSON 表示法 |
|---|
| ``` { "score": number } ``` |

## OutputInfo

說明 EvaluationService 的輸出資訊。
欄位 `output_location` `Union type` 寫入評估輸出的輸出位置。以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `gcsOutputDirectory` `string` 僅供輸出。所建立 Cloud Storage 目錄的完整路徑，評估結果與彙總結果會寫入該目錄。
互斥欄位結束。

| JSON 表示法 |
|---|
| ``` { // output_location "gcsOutputDirectory": string // Union type } ``` |

| ## 方法 ||
|---|---|
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs/cancel` | 取消微調工作。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs/create` | 建立微調工作。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs/get` | 取得微調工作。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs/list` | 列出某個位置中的微調工作。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs/rebaseTunedModel` | 重新建立微調模型的基準。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs/validateReinforcementTuningReward` | 驗證指定範例的獎勵。 |
