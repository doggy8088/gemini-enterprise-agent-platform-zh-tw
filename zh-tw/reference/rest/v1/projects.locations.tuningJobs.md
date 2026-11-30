---
title: "資源：TuningJob"
original_title: "Resource: TuningJob"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.tuningJobs"
lastmod: "2026-11-13T21:15:42+00:00"
---

## 資源：TuningJob

代表使用 Google 自有模型執行的 TuningJob。
欄位 `name` `string` 僅供輸出。識別碼。TuningJob 的資源名稱。格式：`projects/{project}/locations/{location}/tuningJobs/{tuningJob}`
`tunedModelDisplayName` `string` 選填。`TunedModel` 的顯示名稱。名稱長度最多可達 128 個字元，且可包含任何 UTF-8 字元。進行連續微調時，tunedModelDisplayName 預設會使用與預先微調模型相同的顯示名稱。若提供新的顯示名稱，微調工作會建立新模型，而不是新版本。
`description` `string` 選填。`TuningJob` 的說明。
`state` ``enum (`JobState`)`` 僅供輸出。微調工作的詳細狀態。
`createTime` ``string (`Timestamp` format)`` 僅供輸出。`TuningJob` 的建立時間。

使用 RFC 3339，產生的輸出一定會以 Z 為準進行正規化，並使用 0、3、6 或 9 位小數位數。除了 "Z" 以外的偏移量也可以接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`startTime` ``string (`Timestamp` format)`` 僅供輸出。`TuningJob` 首次進入 `JOB_STATE_RUNNING` 狀態的時間。

使用 RFC 3339，產生的輸出一定會以 Z 為準進行正規化，並使用 0、3、6 或 9 位小數位數。除了 "Z" 以外的偏移量也可以接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`endTime` ``string (`Timestamp` format)`` 僅供輸出。TuningJob 進入下列任一 `JobStates` 的時間：`JOB_STATE_SUCCEEDED`、`JOB_STATE_FAILED`、`JOB_STATE_CANCELLED`、`JOB_STATE_EXPIRED`。

使用 RFC 3339，產生的輸出一定會以 Z 為準進行正規化，並使用 0、3、6 或 9 位小數位數。除了 "Z" 以外的偏移量也可以接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`updateTime` ``string (`Timestamp` format)`` 僅供輸出。`TuningJob` 最近一次更新的時間。

使用 RFC 3339，產生的輸出一定會以 Z 為準進行正規化，並使用 0、3、6 或 9 位小數位數。除了 "Z" 以外的偏移量也可以接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`error` ``object (`Status`)`` 僅供輸出。僅在工作狀態為 `JOB_STATE_FAILED` 或 `JOB_STATE_CANCELLED` 時才會填入。
`labels` `map (key: string, value: string)` 選填。用於整理 `TuningJob` 及所產生資源（例如 `Model` 和 `Endpoint`）的使用者定義中繼資料標籤。

標籤鍵與值不得超過 64 個字元（Unicode 碼點），且只能包含小寫字母、數字、底線和連字號。允許使用國際字元。

如需更多資訊與標籤範例，請參閱 <https://goo.gl/xmQnxf>。
`experiment` `string` 僅供輸出。與此 `TuningJob` 相關聯的 Experiment。
`gcsMetricsUri` `string` 僅供輸出。與此 `TuningJob` 相關聯的 Cloud Storage 指標 URI。
`tunedModel` ``object (`TunedModel`)`` 僅供輸出。與此 `TuningJob` 相關聯的微調模型資源。
`tuningDataStats` ``object (`TuningDataStats`)`` 僅供輸出。與此 `TuningJob` 相關聯的微調資料統計資料。
`encryptionSpec` ``object (`EncryptionSpec`)`` TuningJob 的客戶管理加密金鑰選項。若設定此項，TuningJob 建立的所有資源都會使用提供的加密金鑰加密。
`serviceAccount` `string` tuningJob 工作負載執行時所使用的服務帳戶。若未指定，將使用專案中的 Agent Platform Secure Fine-Tuned service Agent。請參閱 <https://cloud.google.com/iam/docs/service-agents#vertex-ai-secure-fine-tuning-service-agent>

啟動管線的使用者必須對此服務帳戶具備 `iam.serviceAccounts.actAs` 權限。
`evaluateDatasetRuns[]` ``object (`EvaluateDatasetRun`)`` 僅供輸出。微調工作的評估執行。
`source_model` `Union type` 以下為互斥欄位清單。在回應中最多只會設定其中一個欄位：`baseModel` `string` 正在微調的基礎模型。請參閱[支援的模型](https://cloud.google.com/vertex-ai/generative-ai/docs/model-reference/tuning#supported_models)。
`preTunedModel` ``object (`PreTunedModel`)`` 用於連續微調的預先微調模型。
互斥欄位結束。 `tuning_spec` `Union type` 以下為互斥欄位清單。在回應中最多只會設定其中一個欄位：`supervisedTuningSpec` ``object (`SupervisedTuningSpec`)`` 監督式微調的微調規格。
互斥欄位結束。

| JSON 表示法 |
|---|
| ``` { "name": string, "tunedModelDisplayName": string, "description": string, "state": enum (`JobState`), "createTime": string, "startTime": string, "endTime": string, "updateTime": string, "error": { object (`Status`) }, "labels": { string: string, ... }, "experiment": string, "gcsMetricsUri": string, "tunedModel": { object (`TunedModel`) }, "tuningDataStats": { object (`TuningDataStats`) }, "encryptionSpec": { object (`EncryptionSpec`) }, "serviceAccount": string, "evaluateDatasetRuns": [ { object (`EvaluateDatasetRun`) } ], // source_model "baseModel": string, "preTunedModel": { object (`PreTunedModel`) } // Union type // tuning_spec "supervisedTuningSpec": { object (`SupervisedTuningSpec`) } // Union type } ``` |

## PreTunedModel

用於連續微調的預先微調模型。
欄位 `tunedModelName` `string` 模型的資源名稱。例如，帶有指定版本 ID 或別名的模型資源名稱：

`projects/{project}/locations/{location}/models/{model}@{versionId}`

`projects/{project}/locations/{location}/models/{model}@{alias}`

或者，省略版本 ID 以使用預設版本：

`projects/{project}/locations/{location}/models/{model}`
`checkpointId` `string` 選填。來源檢查點 ID。若未指定，將使用預設檢查點。
`baseModel` `string` 僅供輸出。此 `PreTunedModel` 微調來源的基礎模型名稱。

| JSON 表示法 |
|---|
| ``` { "tunedModelName": string, "checkpointId": string, "baseModel": string } ``` |

## SupervisedTuningSpec

第一方模型的監督式微調規格。
欄位 `trainingDatasetUri` `string` 必填。用於微調的訓練資料集。資料集可以指定為 JSONL 檔案的 Cloud Storage 路徑，或 Vertex Multimodal Dataset 的資源名稱。
`validationDatasetUri` `string` 選填。用於微調的驗證資料集。資料集可以指定為 JSONL 檔案的 Cloud Storage 路徑，或 Vertex Multimodal Dataset 的資源名稱。
`hyperParameters` ``object (`SupervisedHyperParameters`)`` 選填。SFT 的超參數。
`exportLastCheckpointOnly` `boolean` 選填。若設為 true，停用 SFT 的中間檢查點，且只會匯出最後一個檢查點。否則，啟用 SFT 的中間檢查點。預設值為 false。
`evaluationConfig` ``object (`EvaluationConfig`)`` 選填。微調工作的評估設定。

| JSON 表示法 |
|---|
| ``` { "trainingDatasetUri": string, "validationDatasetUri": string, "hyperParameters": { object (`SupervisedHyperParameters`) }, "exportLastCheckpointOnly": boolean, "evaluationConfig": { object (`EvaluationConfig`) } } ``` |

## SupervisedHyperParameters

SFT 的超參數。
欄位 `epochCount` `string (int64 format)` 選填。訓練期間模型對整個訓練資料集進行的完整遍數。
`learningRateMultiplier` `number` 選填。用於調整預設學習率的乘數。與 `learningRate` 互斥。此功能僅適用於 1P 模型。
`adapterSize` ``enum (`AdapterSize`)`` 選填。用於微調的配接器大小。

| JSON 表示法 |
|---|
| ``` { "epochCount": string, "learningRateMultiplier": number, "adapterSize": enum (`AdapterSize`) } ``` |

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
欄位 `metrics[]` ``object (`Metric`)`` 必填。用於評估的指標。
`outputConfig` ``object (`OutputConfig`)`` 必填。評估輸出的設定。
`autoraterConfig` ``object (`AutoraterConfig`)`` 選填。用於評估的 Autorater 設定。
`inferenceGenerationConfig` ``object (`GenerationConfig`)`` 選填。推論產生與輸出的設定選項。若未設定，則使用預設產生參數。

| JSON 表示法 |
|---|
| ``` { "metrics": [ { object (`Metric`) } ], "outputConfig": { object (`OutputConfig`) }, "autoraterConfig": { object (`AutoraterConfig`) }, "inferenceGenerationConfig": { object (`GenerationConfig`) } } ``` |

## Metric

用於執行評估的指標。
欄位 `aggregationMetrics[]` ``enum (`AggregationMetric`)`` 選填。要使用的彙總指標。
`metric_spec` `Union type` 指標的規格。 它會是預先定義的指標，或內嵌的指標規格。 以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `predefinedMetricSpec` ``object (`PredefinedMetricSpec`)`` 預先定義指標的規格。
`computationBasedMetricSpec` ``object (`ComputationBasedMetricSpec`)`` 以運算為基礎之指標的規格。
`llmBasedMetricSpec` ``object (`LLMBasedMetricSpec`)`` 以 LLM 為基礎之指標的規格。
`pointwiseMetricSpec` ``object (`PointwiseMetricSpec`)`` 逐點指標的規格。
`pairwiseMetricSpec` ``object (`PairwiseMetricSpec`)`` 成對指標的規格。
`exactMatchSpec` ``object (`ExactMatchSpec`)`` 完全比對指標的規格。
`bleuSpec` ``object (`BleuSpec`)`` BLEU 指標的規格。
`rougeSpec` ``object (`RougeSpec`)`` ROUGE 指標的規格。
互斥欄位結束。

| JSON 表示法 |
|---|
| ``` { "aggregationMetrics": [ enum (`AggregationMetric`) ], // metric_spec "predefinedMetricSpec": { object (`PredefinedMetricSpec`) }, "computationBasedMetricSpec": { object (`ComputationBasedMetricSpec`) }, "llmBasedMetricSpec": { object (`LLMBasedMetricSpec`) }, "pointwiseMetricSpec": { object (`PointwiseMetricSpec`) }, "pairwiseMetricSpec": { object (`PairwiseMetricSpec`) }, "exactMatchSpec": { object (`ExactMatchSpec`) }, "bleuSpec": { object (`BleuSpec`) }, "rougeSpec": { object (`RougeSpec`) } // Union type } ``` |

## PredefinedMetricSpec

預先定義指標的規格。
欄位 `metricSpecName` `string` 必填。預先定義指標的名稱，例如 "instruction_following_v1" 或 "text_quality_v1"。
欄位 `metricSpecParameters` ``object (`Struct` format)`` 選填。執行預先定義指標所需的參數。

| JSON 表示法 |
|---|
| ``` { "metricSpecName": string, "metricSpecParameters": { object } } ``` |

## ComputationBasedMetricSpec

以運算為基礎之指標的規格。
欄位 `type` ``enum (`ComputationBasedMetricType`)`` 必填。以運算為基礎之指標的類型。
欄位 `parameters` ``object (`Struct` format)`` 選填。指標的參數對應表，例如 {"rougeType": "rougeL"}。

| JSON 表示法 |
|---|
| ``` { "type": enum (`ComputationBasedMetricType`), "parameters": { object } } ``` |

## ComputationBasedMetricType

以運算為基礎之指標的類型。

| Enums ||
|---|---|
| `COMPUTATION_BASED_METRIC_TYPE_UNSPECIFIED` | 未指定以運算為基礎之指標的類型。 |
| `EXACT_MATCH` | 完全比對指標。 |
| `BLEU` | BLEU 指標。 |
| `ROUGE` | ROUGE 指標。 |

## LLMBasedMetricSpec

以 LLM 為基礎之指標的規格。
欄位 `resultParserConfig` ``object (`EvaluationParserConfig`)`` 選填。指標結果的解析器設定。
`rubrics_source` `Union type` 要用於評估的評分規則來源。 以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `rubricGroupKey` `string` 使用與輸入相關聯的預先定義評分規則群組。 參照 EvaluationInstance 的 rubricGroups 對應表中的鍵。
`predefinedRubricGenerationSpec` ``object (`PredefinedMetricSpec`)`` 使用預先定義的規格動態產生評分規則。
互斥欄位結束。 `metricPromptTemplate` `string` 必填。 傳送給評審模型的提示詞範本。
`systemInstruction` `string` 選填。 評審模型的系統指令。
`judgeAutoraterConfig` ``object (`AutoraterConfig`)`` 選填。 評審 LLM（Autorater）的選填設定。
`additionalConfig` ``object (`Struct` format)`` 選填。 指標的選填額外設定。

| JSON 表示法 |
|---|
| ``` { "resultParserConfig": { object (`EvaluationParserConfig`) }, // rubrics_source "rubricGroupKey": string, "predefinedRubricGenerationSpec": { object (`PredefinedMetricSpec`) } // Union type "metricPromptTemplate": string, "systemInstruction": string, "judgeAutoraterConfig": { object (`AutoraterConfig`) }, "additionalConfig": { object } } ``` |

## AutoraterConfig

autorater 的設定。 這適用於 EvaluateInstances 與 EvaluateDataset。
欄位 `autoraterModel` `string` 選填。 要使用的發布者模型或微調後 autorater 端點的完整名稱。

發布者模型格式：`projects/{project}/locations/{location}/publishers/*/models/*`

微調模型端點格式：`projects/{project}/locations/{location}/endpoints/{endpoint}`
`generationConfig` ``object (`GenerationConfig`)`` 選填。 模型產生與輸出的設定選項。
`samplingCount` `integer` 選填。 資料集中每個執行個體的樣本數。 若未指定，預設值為 4。 最小值為 1，最大值為 32。
`flipEnabled` `boolean` 選填。 預設值為 true。 是否翻轉候選與基準回應。 這僅適用於成對指標。 若啟用，也請提供 PairwiseMetricSpec.candidate_response_field_name 與 PairwiseMetricSpec.baseline_response_field_name。 呈現 PairwiseMetricSpec.metric_prompt_template 時，會針對一半的樣本翻轉候選與基準欄位，以降低偏差。

| JSON 表示法 |
|---|
| ``` { "autoraterModel": string, "generationConfig": { object (`GenerationConfig`) }, "samplingCount": integer, "flipEnabled": boolean } ``` |

## GenerationConfig

內容生成設定。

此訊息包含所有控制模型如何生成內容的參數。 它可讓您影響輸出的隨機性、長度與結構。
欄位 `stopSequences[]` `string` 選填。 字元序列清單，會讓模型停止生成後續 token。 如果產生停止序列，輸出會在該處結束。 這有助於控制輸出的長度與結構。 例如，您可以使用 \["\\n", "###"\] 在新行或特定標記處停止生成。
`responseMimeType
(deprecated)` `string`

> [!WARNING]
> This item is deprecated!

選填。 回應的 IANA 標準 MIME 類型。 模型會產生符合此 MIME 類型的輸出。 支援的值包括 'text/plain'（預設）和 'application/json'。 需要提示模型輸出適當的回應類型，否則行為未定義。 已淘汰：請改用 `responseFormat`。
欄位 `responseModalities[]` ``enum (`Modality`)`` 選填。 回應的模態。 模型會產生包含所有指定模態的回應。 例如，如果設為 `[TEXT, IMAGE]`，回應會同時包含文字和影像。
欄位 `thinkingConfig` ``object (`ThinkingConfig`)`` 選填。 思考特徵的設定。 如果為不支援思考的模型設定此欄位，將會傳回錯誤。
欄位 `responseFormat[]` ``object (`ResponseFormat`)`` 選填。 新的回應格式欄位，供模型設定輸出格式與傳遞方式。
欄位 `temperature` `number` 選填。 控制輸出的隨機性。 較高的溫度會產生更有創意且多樣的回應，而較低的溫度會讓輸出更可預測且更聚焦。 有效範圍是 (0.0, 2.0\]。
欄位 `topP` `number` 選填。 指定核取樣閾值。 模型只會考慮累積機率至少為 `topP` 的最小 token 集合。 這有助於產生更多樣且較不重複的回應。 例如，`topP` 為 0.9 表示模型會考慮 token，直到可選 token 的累積機率達到 0.9。 建議調整溫度或 `topP` 其中一個，但不要兩者都調整。
欄位 `topK` `number` 選填。 指定 top-k 取樣閾值。 模型只會考慮下一個 token 最可能的前 k 個 token。 這有助於產生更連貫且較不隨機的文字。 例如，`topK` 為 40 表示模型會從最可能的 40 個單字中選擇下一個單字。
欄位 `candidateCount` `integer` 選填。 要產生的候選回應數量。

較高的 `candidateCount` 可提供更多選項可供選擇，但也會消耗更多資源。 這有助於產生多樣的回應並從中選擇最佳的一個。
欄位 `maxOutputTokens` `integer` 選填。 回應中要產生的最大 token 數量。

一個 token 約為四個字元。 預設值因模型而異。 此參數可用來控制生成文字的長度，並避免回應過長。
欄位 `responseLogprobs` `boolean` 選填。 如果設為 true，會傳回輸出 token 的對數機率。

對數機率是 token 出現在輸出中的機率取對數。 較高的對數機率表示該 token 更可能被生成。 這有助於分析模型對其自身輸出的信心，以及進行除錯。
欄位 `logprobs` `integer` 選填。 要為每個 token 傳回的前幾個對數機率數量。

這可用來查看指定位置還有哪些其他 token 被視為可能候選。 較高的值會傳回更多選項，但也會增加回應的大小。
欄位 `presencePenalty` `number` 選填。 對已出現在生成文字中的 token 施加懲罰。 正值會鼓勵模型產生更多樣且較不重複的文字。 有效值範圍可從 \[-2.0, 2.0\]。
欄位 `frequencyPenalty` `number` 選填。 根據 token 在生成文字中的頻率對其施加懲罰。 正值有助於減少單字與詞組的重複。 有效值範圍可從 \[-2.0, 2.0\]。
欄位 `seed` `integer` 選填。 隨機數產生器的種子。

設定種子可讓模型的輸出大致上具有確定性。 對於給定的提示詞與參數（例如溫度、topP 等），模型每次都會產生相同的回應。 然而，這並非保證絕對的確定性行為。 這與 `temperature` 等控制隨機性 *程度* 的參數不同。 `seed` 可確保模型所做的「隨機」選擇在每次執行時都相同，這對測試與確保可重現的結果至關重要。
`responseSchema
(deprecated)` ``object (`Schema`)``

> [!WARNING]
> This item is deprecated!

選填。 可讓您為模型回應指定結構定義，確保輸出符合特定結構。 這有助於產生 JSON 等結構化資料。 此結構定義是 [OpenAPI 3.0 schema object](https://spec.openapis.org/oas/v3.0.3#schema) 物件的子集。

設定此欄位時，您也必須將 `responseMimeType` 設為 `application/json`。 已淘汰：請改用 `responseFormat`。
`responseJsonSchema
(deprecated)` ``value (`Value` format)``

> [!WARNING]
> This item is deprecated!

選填。 設定此欄位時，必須省略 `responseSchema`，並將 `responseMimeType` 設為 `application/json`。 已淘汰：請改用 `responseFormat`。
欄位 `routingConfig` ``object (`RoutingConfig`)`` 選填。 路由設定。
欄位 `audioTimestamp` `boolean` 選填。 如果啟用，音訊時間戳記會包含在傳送至模型的請求中。 這有助於將音訊與回應中的其他模態同步。
欄位 `mediaResolution` ``enum (`MediaResolution`)`` 選填。 取樣輸入媒體內容時使用的 token 解析度。 這用來控制回應品質與表示媒體所用 token 數量之間的取捨。 較高的解析度可讓模型感知更多細節，這可能帶來更細緻的回應，但也會使用更多 token。 這不會影響傳送至模型的影像尺寸。
欄位 `speechConfig` ``object (`SpeechConfig`)`` 選填。 語音生成設定。
欄位 `enableAffectiveDialog` `boolean` 選填。 如果啟用，模型會偵測情緒並據此調整回應。 例如，如果模型偵測到使用者感到沮喪，可能會提供更具同理心的回應。
`imageConfig
(deprecated)` ``object (`ImageConfig`)``

> [!WARNING]
> This item is deprecated!

選填。 用於影像生成特徵的設定。 已淘汰：請改用 `responseFormat.image`。

| JSON 表示法 |
|---|
| ``` { "stopSequences": [ string ], "responseMimeType": string, "responseModalities": [ enum (`Modality`) ], "thinkingConfig": { object (`ThinkingConfig`) }, "responseFormat": [ { object (`ResponseFormat`) } ], "temperature": number, "topP": number, "topK": number, "candidateCount": integer, "maxOutputTokens": integer, "responseLogprobs": boolean, "logprobs": integer, "presencePenalty": number, "frequencyPenalty": number, "seed": integer, "responseSchema": { object (`Schema`) }, "responseJsonSchema": value, "routingConfig": { object (`RoutingConfig`) }, "audioTimestamp": boolean, "mediaResolution": enum (`MediaResolution`), "speechConfig": { object (`SpeechConfig`) }, "enableAffectiveDialog": boolean, "imageConfig": { object (`ImageConfig`) } } ``` |

## RoutingConfig

將請求路由到特定模型的設定。這可用來控制生成時要使用哪個模型，無論是自動選取或是指定模型名稱。
欄位 `routing_config` `Union type` 請求的路由模式。以下為互斥欄位清單。在回應中最多只會設定其中一個欄位：`autoMode` ``object (`AutoRoutingMode`)`` 在此模式下，會根據請求內容自動選取模型。
`manualMode` ``object (`ManualRoutingMode`)`` 在此模式下，會手動指定模型。
互斥欄位結束。

| JSON 表示法 |
|---|
| ``` { // routing_config "autoMode": { object (`AutoRoutingMode`) }, "manualMode": { object (`ManualRoutingMode`) } // Union type } ``` |

## AutoRoutingMode

自動路由的設定。

指定自動路由時，路由會由預先訓練的路由模型以及客戶提供的模型路由偏好來決定。
欄位 `modelRoutingPreference` ``enum (`ModelRoutingPreference`)`` 模型路由偏好。

| JSON 表示法 |
|---|
| ``` { "modelRoutingPreference": enum (`ModelRoutingPreference`) } ``` |

## ModelRoutingPreference

模型路由偏好。

| Enums ||
|---|---|
| `UNKNOWN` | 未指定的模型路由偏好。 |
| `PRIORITIZE_QUALITY` | 將選取模型以優先考量回應品質。 |
| `BALANCED` | 將選取模型以平衡品質與成本。 |
| `PRIORITIZE_COST` | 將選取模型以優先考量請求成本。 |

## ManualRoutingMode

手動路由的設定。

指定手動路由時，會根據提供的模型名稱選取模型。
欄位 `modelName` `string` 要使用的模型名稱。僅接受公開的 LLM 模型。

| JSON 表示法 |
|---|
| ``` { "modelName": string } ``` |

## Modality

回應的模態。

| Enums ||
|---|---|
| `MODALITY_UNSPECIFIED` | 未指定的模態。將以文字處理。 |
| `TEXT` | 文字模態。 |
| `IMAGE` | 圖片模態。 |
| `AUDIO` | 音訊模態。 |
| `VIDEO` | 影片模態。 |

## MediaResolution

輸入媒體的媒體解析度。

| Enums ||
|---|---|
| `MEDIA_RESOLUTION_UNSPECIFIED` | 尚未設定媒體解析度。 |
| `MEDIA_RESOLUTION_LOW` | 媒體解析度設為低（64 個 token）。 |
| `MEDIA_RESOLUTION_MEDIUM` | 媒體解析度設為中（256 個 token）。 |
| `MEDIA_RESOLUTION_HIGH` | 媒體解析度設為高（以 256 個 token 進行縮放重新取景）。 |

## SpeechConfig

語音生成的設定。
欄位 `voiceConfig` ``object (`VoiceConfig`)`` 要使用之語音的設定。
欄位 `languageCode` `string` 選填。語音合成用的語言代碼（ISO 639-1）。
欄位 `multiSpeakerVoiceConfig` ``object (`MultiSpeakerVoiceConfig`)`` 多說話者文字轉語音請求的設定。此欄位與 `voiceConfig` 互斥。

| JSON 表示法 |
|---|
| ``` { "voiceConfig": { object (`VoiceConfig`) }, "languageCode": string, "multiSpeakerVoiceConfig": { object (`MultiSpeakerVoiceConfig`) } } ``` |

## VoiceConfig

語音的設定。
欄位 `voice_config` `Union type` 要使用之說話者的設定。以下為互斥欄位清單。在回應中最多只會設定其中一個欄位：`prebuiltVoiceConfig` ``object (`PrebuiltVoiceConfig`)`` 預建語音的設定。
`replicatedVoiceConfig` ``object (`ReplicatedVoiceConfig`)`` 選填。複製語音的設定。這可讓使用者從音訊樣本複製語音。
互斥欄位結束。

| JSON 表示法 |
|---|
| ``` { // voice_config "prebuiltVoiceConfig": { object (`PrebuiltVoiceConfig`) }, "replicatedVoiceConfig": { object (`ReplicatedVoiceConfig`) } // Union type } ``` |

## PrebuiltVoiceConfig

預建語音的設定。
欄位 `voiceName` `string` 要使用的預建語音名稱。

| JSON 表示法 |
|---|
| ``` { "voiceName": string } ``` |

## ReplicatedVoiceConfig

要使用之複製語音的設定。
欄位 `mimeType` `string` 選填。 語音樣本的 MIME 類型。 目前唯一支援的值是 `audio/wav`。 這代表 16 位元帶正負號小端序 wav 資料，取樣率為 24kHz。 若未設定，`mimeType` 會預設為 `audio/wav`。
欄位 `voiceSampleAudio` `string (bytes format)` 選填。 自訂語音的樣本。

Base64 編碼的字串。

| JSON 表示法 |
|---|
| ``` { "mimeType": string, "voiceSampleAudio": string } ``` |

## MultiSpeakerVoiceConfig

多說話者文字轉語音要求的設定。
欄位 `speakerVoiceConfigs[]` ``object (`SpeakerVoiceConfig`)`` 必填。 說話者語音的設定清單。 必須提供 2 到 10 個說話者語音設定。

| JSON 表示法 |
|---|
| ``` { "speakerVoiceConfigs": [ { object (`SpeakerVoiceConfig`) } ] } ``` |

## SpeakerVoiceConfig

多說話者設定中單一說話者的設定。
欄位 `speaker` `string` 必填。 說話者的名稱。 這應與提示詞中使用的說話者名稱相同。
欄位 `voiceConfig` ``object (`VoiceConfig`)`` 必填。 此說話者語音的設定。

| JSON 表示法 |
|---|
| ``` { "speaker": string, "voiceConfig": { object (`VoiceConfig`) } } ``` |

## ThinkingConfig

模型思考功能的設定。

"Thinking" 是模型將複雜任務拆解成較小、可管理步驟的過程。 這讓模型能夠對任務進行推理、規劃做法，並執行計畫以產生高品質的回應。
欄位 `includeThoughts` `boolean` 選填。 若為 true，模型會在回應中包含其思考。 "Thoughts" 是模型得出最終回應所採取的中間步驟。 它們可提供模型推理過程的洞見，並有助於偵錯。 若此值為 true，思考內容僅在可用時傳回。
欄位 `thinkingBudget` `integer` 選填。 模型思考過程的 token 預算。 模型會盡最大努力維持在此預算內。 這可用來控制回應品質與延遲之間的取捨。
欄位 `thinkingLevel` ``enum (`ThinkingLevel`)`` 選填。 模型應產生的思考 token 數。

| JSON 表示法 |
|---|
| ``` { "includeThoughts": boolean, "thinkingBudget": integer, "thinkingLevel": enum (`ThinkingLevel`) } ``` |

## ThinkingLevel

模型的思考等級。

| Enums ||
|---|---|
| `THINKING_LEVEL_UNSPECIFIED` | 未指定的思考等級。 |
| `LOW` | 低思考等級。 |
| `MEDIUM` | 中等思考等級。 |
| `HIGH` | 高思考等級。 |
| `MINIMAL` | MINIMAL 思考等級。 |
| `XHIGH` | XHIGH 思考等級。 |

## ImageConfig

圖片產生的設定。

此訊息可讓您控制圖片產生的各個層面，例如輸出格式、長寬比，以及模型是否可以產生人物圖片。
欄位 `prominentPeople` ``enum (`ProminentPeople`)`` 選填。 控制是否允許產生知名人物（名人）。 若與 personGeneration 一起使用，personGeneration 列舉值會優先。 例如，若設定為 ALLOW_NONE，則所有人物產生都會被封鎖。 若未指定此欄位，預設行為是允許知名人物。
欄位 `imageOutputOptions` ``object (`ImageOutputOptions`)`` 選填。 所產生圖片的輸出格式。
欄位 `aspectRatio` `string` 選填。 所產生圖片所需的長寬比。 支援下列長寬比：

"1:1" "2:3", "3:2" "3:4", "4:3" "4:5", "5:4" "9:16", "16:9" "21:9"
欄位 `personGeneration` ``enum (`PersonGeneration`)`` 選填。 控制模型是否可以產生人物。
欄位 `imageSize` `string` 選填。 指定產生圖片的大小。 支援的值為 `1K`、`2K`、`4K`。 若未指定，模型會使用預設值 `1K`。

| JSON 表示法 |
|---|
| ``` { "prominentPeople": enum (`ProminentPeople`), "imageOutputOptions": { object (`ImageOutputOptions`) }, "aspectRatio": string, "personGeneration": enum (`PersonGeneration`), "imageSize": string } ``` |

## ImageOutputOptions

所生成圖片的輸出格式。
欄位 `mimeType` `string` 選填。輸出應儲存成的圖片格式。
欄位 `compressionQuality` `integer` 選填。輸出圖片的壓縮品質。

| JSON 表示法 |
|---|
| ``` { "mimeType": string, "compressionQuality": integer } ``` |

## PersonGeneration

用於控制圖片中人物生成的列舉。

| Enums ||
|---|---|
| `PERSON_GENERATION_UNSPECIFIED` | 預設行為未指定。模型將決定是否生成人物圖片。 |
| `ALLOW_ALL` | 允許模型生成人物圖片，包括成人與兒童。 |
| `ALLOW_ADULT` | 允許模型生成成人圖片，但不可生成兒童圖片。 |
| `ALLOW_NONE` | 禁止模型生成人物圖片。 |

## ProminentPeople

用於控制模型是否能生成知名人物 (名人) 圖片的列舉。

| Enums ||
|---|---|
| `PROMINENT_PEOPLE_UNSPECIFIED` | 未指定值。模型將採用預設行為，即允許生成知名人物。 |
| `ALLOW_PROMINENT_PEOPLE` | 允許模型生成知名人物圖片。 |
| `BLOCK_PROMINENT_PEOPLE` | 禁止模型生成知名人物圖片。 |

## ResponseFormat

供模型設定輸出格式與傳遞方式的設定。
欄位 `format` `Union type` 輸出內容的格式。以下為互斥欄位清單。在回應中最多只會設定其中一個欄位：`text` ``object (`TextResponseFormat`)`` 文字輸出格式。
欄位 `audio` ``object (`AudioResponseFormat`)`` 音訊輸出格式。
欄位 `image` ``object (`ImageResponseFormat`)`` 圖片輸出格式。
欄位 `video` ``object (`VideoResponseFormat`)`` 影片輸出格式。
互斥欄位結束。

| JSON 表示法 |
|---|
| ``` { // format "text": { object (`TextResponseFormat`) }, "audio": { object (`AudioResponseFormat`) }, "image": { object (`ImageResponseFormat`) }, "video": { object (`VideoResponseFormat`) } // Union type } ``` |

## TextResponseFormat

文字專用輸出格式的設定。
欄位 `mimeType` ``enum (`MimeType`)`` 選填。回應的 IANA 標準 MIME 類型。
欄位 `schema` ``value (`Value` format)`` 選填。輸出應符合的 JSON schema。僅適用於 mimeType 為 APPLICATION_JSON 時。

| JSON 表示法 |
|---|
| ``` { "mimeType": enum (`MimeType`), "schema": value } ``` |

## MimeType

文字輸出支援的 MIME 類型。

| Enums ||
|---|---|
| `MIME_TYPE_UNSPECIFIED` | 預設值。此值未使用。 |
| `APPLICATION_JSON` | JSON 輸出格式。 |
| `TEXT_PLAIN` | 純文字輸出格式。 |

## AudioResponseFormat

音訊專用輸出格式的設定。
欄位 `delivery` ``enum (`DeliveryMode`)`` 選填。生成內容的傳遞模式。
欄位 `mimeType` ``enum (`MimeType`)`` 選填。音訊輸出的 MIME 類型。
欄位 `sampleRate` `integer` 選填。生成音訊的取樣率，單位為赫茲。
欄位 `bitRate` `integer` 選填。位元率，單位為每秒位元數 (bps)。僅適用於壓縮格式 (MP3, Opus)。

| JSON 表示法 |
|---|
| ``` { "delivery": enum (`DeliveryMode`), "mimeType": enum (`MimeType`), "sampleRate": integer, "bitRate": integer } ``` |

## MimeType

音訊輸出支援的 MIME 類型。

| Enums ||
|---|---|
| `MIME_TYPE_UNSPECIFIED` | 預設值。此值未使用。 |
| `AUDIO_MP3` | MP3 音訊格式。 |
| `AUDIO_OGG_OPUS` | OGG Opus 音訊格式。 |
| `AUDIO_L16` | 原始 PCM (L16) 音訊格式。 |
| `AUDIO_WAV` | WAV 音訊格式。 |
| `AUDIO_ALAW` | A-law 音訊格式。 |
| `AUDIO_MULAW` | Mu-law 音訊格式。 |

## DeliveryMode

輸出內容的傳遞模式。

| Enums ||
|---|---|
| `DELIVERY_UNSPECIFIED` | 預設值。此值未使用。 |
| `INLINE` | 生成的位元組會內嵌於回應中傳回。 |
| `URI` | 生成的內容會儲存，並傳回 URI。 |

## ImageResponseFormat

影像特定輸出格式化的設定。
欄位 `delivery` ``enum (`DeliveryMode`)`` 選填。產生內容的交付模式。
`mimeType` ``enum (`MimeType`)`` 選填。影像輸出的 MIME 類型。
`aspectRatio` ``enum (`AspectRatio`)`` 選填。影像輸出的長寬比。
`imageSize` ``enum (`ImageSize`)`` 選填。影像輸出的尺寸。

| JSON 表示法 |
|---|
| ``` { "delivery": enum (`DeliveryMode`), "mimeType": enum (`MimeType`), "aspectRatio": enum (`AspectRatio`), "imageSize": enum (`ImageSize`) } ``` |

## MimeType

影像輸出支援的 MIME 類型。

| Enums ||
|---|---|
| `MIME_TYPE_UNSPECIFIED` | 預設值。此值未使用。 |
| `IMAGE_JPEG` | JPEG 影像格式。 |

## AspectRatio

影像輸出支援的長寬比。

| Enums ||
|---|---|
| `ASPECT_RATIO_UNSPECIFIED` | 預設值。此值未使用。 |
| `ASPECT_RATIO_ONE_BY_ONE` | 1:1 長寬比。 |
| `ASPECT_RATIO_TWO_BY_THREE` | 2:3 長寬比。 |
| `ASPECT_RATIO_THREE_BY_TWO` | 3:2 長寬比。 |
| `ASPECT_RATIO_THREE_BY_FOUR` | 3:4 長寬比。 |
| `ASPECT_RATIO_FOUR_BY_THREE` | 4:3 長寬比。 |
| `ASPECT_RATIO_FOUR_BY_FIVE` | 4:5 長寬比。 |
| `ASPECT_RATIO_FIVE_BY_FOUR` | 5:4 長寬比。 |
| `ASPECT_RATIO_NINE_BY_SIXTEEN` | 9:16 長寬比。 |
| `ASPECT_RATIO_SIXTEEN_BY_NINE` | 16:9 長寬比。 |
| `ASPECT_RATIO_TWENTY_ONE_BY_NINE` | 21:9 長寬比。 |
| `ASPECT_RATIO_ONE_BY_EIGHT` | 1:8 長寬比。 |
| `ASPECT_RATIO_EIGHT_BY_ONE` | 8:1 長寬比。 |
| `ASPECT_RATIO_ONE_BY_FOUR` | 1:4 長寬比。 |
| `ASPECT_RATIO_FOUR_BY_ONE` | 4:1 長寬比。 |

## ImageSize

影像輸出支援的影像尺寸。

| Enums ||
|---|---|
| `IMAGE_SIZE_UNSPECIFIED` | 預設值。此值未使用。 |
| `IMAGE_SIZE_FIVE_TWELVE` | 512px 影像尺寸。 |
| `IMAGE_SIZE_ONE_K` | 1K 影像尺寸。 |
| `IMAGE_SIZE_TWO_K` | 2K 影像尺寸。 |
| `IMAGE_SIZE_FOUR_K` | 4K 影像尺寸。 |

## VideoResponseFormat

影片特定輸出格式化的設定。
欄位 `delivery` ``enum (`DeliveryMode`)`` 選填。產生內容的交付模式。
`gcsUri` `string` 選填。用於儲存影片輸出的 Google Cloud Storage URI。若 delivery 為 URI，則 Vertex 必須提供此項。
`aspectRatio` ``enum (`AspectRatio`)`` 影片輸出的長寬比。
`resolution` `string` 選填。影片輸出解析度。支援的值："360p", "720p", "1080p", "4k"。
`duration` ``string (`Duration` format)`` 選填。影片輸出的持續時間。

以秒為單位的持續時間，最多可包含九位小數，並以 '`s`' 結尾。範例：`"3.5s"`。

| JSON 表示法 |
|---|
| ``` { "delivery": enum (`DeliveryMode`), "gcsUri": string, "aspectRatio": enum (`AspectRatio`), "resolution": string, "duration": string } ``` |

## AspectRatio

影片輸出支援的長寬比。

| Enums ||
|---|---|
| `ASPECT_RATIO_UNSPECIFIED` | 預設值。此值未使用。 |
| `ASPECT_RATIO_SIXTEEN_BY_NINE` | 16:9 長寬比。 |
| `ASPECT_RATIO_NINE_BY_SIXTEEN` | 9:16 長寬比。 |

## EvaluationParserConfig

用於剖析 LLM 回應的設定。其可用於剖析待評估的 LLM 回應，或來自以 LLM 為基礎的指標/Autoraters 的 LLM 回應。
欄位 `parser` `Union type` 要使用的剖析器。以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `customCodeParserConfig` ``object (`CustomCodeParserConfig`)`` 選填。使用自訂程式碼剖析 LLM 回應。
互斥欄位結束。

| JSON 表示法 |
|---|
| ``` { // parser "customCodeParserConfig": { object (`CustomCodeParserConfig`) } // Union type } ``` |

## CustomCodeParserConfig

使用自訂程式碼解析 LLM 回應的設定。
欄位 `parsingFunction` `string` 必填。用於解析結果的 Python 函式。此函式應定義於此字串內。

此函式接受字串清單（LLM 回應），並應傳回字典清單（用於評分規準）或單一字典（用於指標結果）。

函式簽章範例： def parse(responses: list\[str\]) -\> list\[dict\[str, Any\]\] \| dict\[str, Any\]:

解析評分規準時，傳回字典清單，其中每個字典代表一個 Rubric。評分規準範例：\[ { "content": {"property": {"description": "The response is factual."}}, "type": "FACTUALITY", "importance": "HIGH" }, { "content": {"property": {"description": "The response is fluent."}}, "type": "FLUENCY", "importance": "MEDIUM" } \]

解析評論結果時，傳回代表 MetricResult 的字典。指標結果範例： { "score": 0.8, "explanation": "The model followed most instructions.", "rubricVerdicts": \[...\] }

... 用於結果擷取與彙總的程式碼

| JSON 表示法 |
|---|
| ``` { "parsingFunction": string } ``` |

## PointwiseMetricSpec

pointwise 指標的規格。
欄位 `customOutputFormatConfig` ``object (`CustomOutputFormatConfig`)`` 選填。CustomOutputFormatConfig 允許自訂指標輸出。根據預設，指標會傳回分數與說明。設定此設定時，預設輸出會以下列其中一種取代：- 原始輸出字串。- 根據使用者定義結構描述的解析輸出。若選擇自訂格式，對應指標結果中的 `score` 與 `explanation` 欄位將會是空的。
欄位 `metricPromptTemplate` `string` 必填。pointwise 指標的指標提示詞範本。
欄位 `systemInstruction` `string` 選填。pointwise 指標的系統指令。

| JSON 表示法 |
|---|
| ``` { "customOutputFormatConfig": { object (`CustomOutputFormatConfig`) }, "metricPromptTemplate": string, "systemInstruction": string } ``` |

## CustomOutputFormatConfig

自訂輸出格式設定的規格。
欄位 `custom_output_format_config` `Union type` 自訂輸出格式設定。以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `returnRawOutput` `boolean` 選填。是否傳回原始輸出。
互斥欄位結束。

| JSON 表示法 |
|---|
| ``` { // custom_output_format_config "returnRawOutput": boolean // Union type } ``` |

## PairwiseMetricSpec

pairwise 指標的規格。
欄位 `candidateResponseFieldName` `string` 選填。候選回應的欄位名稱。
欄位 `baselineResponseFieldName` `string` 選填。基準回應的欄位名稱。
欄位 `customOutputFormatConfig` ``object (`CustomOutputFormatConfig`)`` 選填。CustomOutputFormatConfig 允許自訂指標輸出。設定此設定時，預設輸出會以原始輸出字串取代。若選擇自訂格式，對應指標結果中的 `pairwiseChoice` 與 `explanation` 欄位將會是空的。
欄位 `metricPromptTemplate` `string` 必填。pairwise 指標的指標提示詞範本。
欄位 `systemInstruction` `string` 選填。pairwise 指標的系統指令。

| JSON 表示法 |
|---|
| ``` { "candidateResponseFieldName": string, "baselineResponseFieldName": string, "customOutputFormatConfig": { object (`CustomOutputFormatConfig`) }, "metricPromptTemplate": string, "systemInstruction": string } ``` |

## ExactMatchSpec

此型別沒有任何欄位。
完全相符指標的規格 - 若預測與參考完全相符則傳回 1，否則傳回 0。

## BleuSpec

bleu 分數指標的規格 - 計算預測中 n-gram 相較於參考的精確率 - 傳回介於 0 到 1 的分數。
欄位 `useEffectiveOrder` `boolean` 選填。是否使用 useEffectiveOrder 計算 bleu 分數。

| JSON 表示法 |
|---|
| ``` { "useEffectiveOrder": boolean } ``` |

## RougeSpec

Rouge 分數指標的規格 - 計算預測中 n-grams 相較於參考的召回率 - 傳回介於 0 與 1 之間的分數。
欄位 `rougeType` `string` 選填。支援的 rouge 類型為 rougen\[1-9\]、rougeL 與 rougeLsum。
欄位 `useStemmer` `boolean` 選填。是否使用詞幹擷取器計算 rouge 分數。
欄位 `splitSummaries` `boolean` 選填。使用 rougeLsum 時是否分割摘要。

| JSON 表示法 |
|---|
| ``` { "rougeType": string, "useStemmer": boolean, "splitSummaries": boolean } ``` |

## AggregationMetric

由 `EvaluationService.EvaluateDataset` 支援的評估結果之各指標統計資料。

| 列舉 ||
|---|---|
| `AGGREGATION_METRIC_UNSPECIFIED` | 未指定的聚合指標。 |
| `AVERAGE` | 平均聚合指標。不支援 Pairwise 指標。 |
| `MODE` | 眾數聚合指標。 |
| `STANDARD_DEVIATION` | 標準差聚合指標。不支援 Pairwise 指標。 |
| `VARIANCE` | 變異數聚合指標。不支援 Pairwise 指標。 |
| `MINIMUM` | 最小值聚合指標。不支援 Pairwise 指標。 |
| `MAXIMUM` | 最大值聚合指標。不支援 Pairwise 指標。 |
| `MEDIAN` | 中位數聚合指標。不支援 Pairwise 指標。 |
| `PERCENTILE_P90` | 第 90 百分位數聚合指標。不支援 Pairwise 指標。 |
| `PERCENTILE_P95` | 第 95 百分位數聚合指標。不支援 Pairwise 指標。 |
| `PERCENTILE_P99` | 第 99 百分位數聚合指標。不支援 Pairwise 指標。 |

## OutputConfig

評估輸出的設定。
欄位 `destination` `Union type` 評估輸出的目的地。以下為互斥欄位清單。在回應中最多只會設定其中一個欄位：`gcsDestination` ``object (`GcsDestination`)`` 評估輸出的 Cloud Storage 目的地。
互斥欄位結束。

| JSON 表示法 |
|---|
| ``` { // destination "gcsDestination": { object (`GcsDestination`) } // Union type } ``` |

## TunedModel

與此 `TuningJob` 相關聯的 Model Registry 模型與線上預測端點。
欄位 `model` `string` 僅供輸出。TunedModel 的資源名稱。格式：

`projects/{project}/locations/{location}/models/{model}@{versionId}`

從基礎模型進行微調時，版本 ID 會是 1。

進行連續微調時，若已設定提供的 tunedModelDisplayName，且與父模型的顯示名稱不同，微調後的模型會有一個版本為 1 的新父模型。否則，版本 ID 會從父模型的最後版本 ID 遞增 1。例如，

`projects/{project}/locations/{location}/models/{model}@{last_version_id +
1}`
欄位 `endpoint` `string` 僅供輸出。Endpoint 的資源名稱。格式：`projects/{project}/locations/{location}/endpoints/{endpoint}`。
欄位 `checkpoints[]` ``object (`TunedModelCheckpoint`)`` 僅供輸出。與此 TunedModel 相關聯的檢查點。此欄位只會為啟用中繼檢查點的微調工作填入。

| JSON 表示法 |
|---|
| ``` { "model": string, "endpoint": string, "checkpoints": [ { object (`TunedModelCheckpoint`) } ] } ``` |

## TunedModelCheckpoint

微調工作之微調模型的 TunedModelCheckpoint。
欄位 `checkpointId` `string` 檢查點的 ID。
欄位 `epoch` `string (int64 format)` 檢查點的 epoch。
欄位 `step` `string (int64 format)` 檢查點的步驟。
欄位 `endpoint` `string` 檢查點所部署至的 Endpoint 資源名稱。格式：`projects/{project}/locations/{location}/endpoints/{endpoint}`。

| JSON 表示法 |
|---|
| ``` { "checkpointId": string, "epoch": string, "step": string, "endpoint": string } ``` |

## TuningDataStats

`TuningJob` 的微調資料統計值。
欄位 `tuning_data_stats` `Union type` 以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `supervisedTuningDataStats` ``object (`SupervisedTuningDataStats`)`` SFT 微調資料統計資料。
互斥欄位結束。

| JSON 表示法 |
|---|
| ``` { // tuning_data_stats "supervisedTuningDataStats": { object (`SupervisedTuningDataStats`) } // Union type } ``` |

## SupervisedTuningDataStats

Supervised Tuning 的微調資料統計資料。
欄位 `tuningDatasetExampleCount` `string (int64 format)` 僅供輸出。 微調資料集中的範例數。
欄位 `totalTuningCharacterCount` `string (int64 format)` 僅供輸出。 微調資料集中的微調字元數。
欄位 `totalBillableCharacterCount
(deprecated)` `string (int64 format)`

> [!WARNING]
> This item is deprecated!

僅供輸出。 微調資料集中可計費字元數。
欄位 `totalBillableTokenCount` `string (int64 format)` 僅供輸出。 微調資料集中可計費 token 數。
欄位 `tuningStepCount` `string (int64 format)` 僅供輸出。 此微調工作的微調步驟數。
欄位 `userInputTokenDistribution` ``object (`SupervisedTuningDatasetDistribution`)`` 僅供輸出。 使用者輸入 token 的資料集分布。
欄位 `userOutputTokenDistribution` ``object (`SupervisedTuningDatasetDistribution`)`` 僅供輸出。 使用者輸出 token 的資料集分布。
欄位 `userMessagePerExampleDistribution` ``object (`SupervisedTuningDatasetDistribution`)`` 僅供輸出。 每個範例的訊息資料集分布。
欄位 `userDatasetExamples[]` ``object (`Content`)`` 僅供輸出。 訓練資料集 URI 中的範例使用者訊息。
欄位 `totalTruncatedExampleCount` `string (int64 format)` 僅供輸出。 資料集中已捨棄的範例數。 範例可能因下列原因遭到捨棄：token 過多、包含無效影像、包含過多影像等。
欄位 `truncatedExampleIndices[]` `string (int64 format)` 僅供輸出。 已捨棄範例索引的部分取樣（從 1 開始）。
欄位 `droppedExampleReasons[]` `string` 僅供輸出。 針對 `truncatedExampleIndices` 中的每個索引，提供範例遭捨棄的使用者可見原因。

| JSON 表示法 |
|---|
| ``` { "tuningDatasetExampleCount": string, "totalTuningCharacterCount": string, "totalBillableCharacterCount": string, "totalBillableTokenCount": string, "tuningStepCount": string, "userInputTokenDistribution": { object (`SupervisedTuningDatasetDistribution`) }, "userOutputTokenDistribution": { object (`SupervisedTuningDatasetDistribution`) }, "userMessagePerExampleDistribution": { object (`SupervisedTuningDatasetDistribution`) }, "userDatasetExamples": [ { object (`Content`) } ], "totalTruncatedExampleCount": string, "truncatedExampleIndices": [ string ], "droppedExampleReasons": [ string ] } ``` |

## SupervisedTuningDatasetDistribution

Supervised Tuning 的資料集分布。
欄位 `sum` `string (int64 format)` 僅供輸出。 指定值母體的總和。
欄位 `billableSum` `string (int64 format)` 僅供輸出。 指定值母體中可計費值的總和。
欄位 `min` `number` 僅供輸出。 母體值的最小值。
欄位 `max` `number` 僅供輸出。 母體值的最大值。
欄位 `mean` `number` 僅供輸出。 母體值的算術平均數。
欄位 `median` `number` 僅供輸出。 母體值的中位數。
欄位 `p5` `number` 僅供輸出。 母體值的第 5 百分位數。
欄位 `p95` `number` 僅供輸出。 母體值的第 95 百分位數。
欄位 `buckets[]` ``object (`DatasetBucket`)`` 僅供輸出。 定義直方圖桶。

| JSON 表示法 |
|---|
| ``` { "sum": string, "billableSum": string, "min": number, "max": number, "mean": number, "median": number, "p5": number, "p95": number, "buckets": [ { object (`DatasetBucket`) } ] } ``` |

## DatasetBucket

用於為給定值母體的分布建立直方圖的資料集值區間。
欄位 `count` `number` 僅供輸出。值區間中的值數量。
`left` `number` 僅供輸出。值區間的下界。
`right` `number` 僅供輸出。值區間的上界。

| JSON 表示法 |
|---|
| ``` { "count": number, "left": number, "right": number } ``` |

## EvaluateDatasetRun

微調工作的 Evaluate Dataset Run 結果。
欄位 `operationName
(deprecated)` `string`

> [!WARNING]
> This item is deprecated!

僅供輸出。已淘汰：更新後的架構改用 evaluationRun。
`evaluationRun` `string` 僅供輸出。評估執行作業的資源名稱。格式：`projects/{project}/locations/{location}/evaluationRuns/{evaluation_run_id}`。
`checkpointId` `string` 僅供輸出。評估執行作業中使用的檢查點 ID。僅在評估檢查點時填入。
`evaluateDatasetResponse` ``object (`EvaluateDatasetResponse`)`` 僅供輸出。EvaluationService 的結果。
`error` ``object (`Status`)`` 僅供輸出。評估執行作業的錯誤（若有）。

| JSON 表示法 |
|---|
| ``` { "operationName": string, "evaluationRun": string, "checkpointId": string, "evaluateDatasetResponse": { object (`EvaluateDatasetResponse`) }, "error": { object (`Status`) } } ``` |

## EvaluateDatasetResponse

由 EvaluationService 執行的評估執行作業所得的結果。
`aggregationOutput` ``object (`AggregationOutput`)`` 僅供輸出。從 EvaluationService 的結果衍生的彙總統計資料。
`outputInfo` ``object (`OutputInfo`)`` 僅供輸出。EvaluationService 的輸出資訊。

| JSON 表示法 |
|---|
| ``` { "aggregationOutput": { object (`AggregationOutput`) }, "outputInfo": { object (`OutputInfo`) } } ``` |

## AggregationOutput

整個資料集與所有指標的彙總結果。
`dataset` ``object (`EvaluationDataset`)`` 用於評估 \& 彙總的資料集。
`aggregationResults[]` ``object (`AggregationResult`)`` 每個指標一個 AggregationResult。

| JSON 表示法 |
|---|
| ``` { "dataset": { object (`EvaluationDataset`) }, "aggregationResults": [ { object (`AggregationResult`) } ] } ``` |

## EvaluationDataset

用於評估的資料集。
`source` `Union type` 資料集的來源。以下為互斥欄位清單。在回應中最多只會設定其中一個欄位：`gcsSource` ``object (`GcsSource`)`` 雲端儲存空間來源會保存資料集。目前僅支援一個 Cloud Storage 檔案路徑。
`bigquerySource` ``object (`BigQuerySource`)`` BigQuery 來源會保存資料集。
互斥欄位結束。

| JSON 表示法 |
|---|
| ``` { // source "gcsSource": { object (`GcsSource`) }, "bigquerySource": { object (`BigQuerySource`) } // Union type } ``` |

## AggregationResult

單一指標的彙總結果。
`aggregation_result` `Union type` 彙總結果。以下為互斥欄位清單。在回應中最多只會設定其中一個欄位：`pointwiseMetricResult` ``object (`PointwiseMetricResult`)`` 逐點指標的結果。
`pairwiseMetricResult` ``object (`PairwiseMetricResult`)`` 成對指標的結果。
`exactMatchMetricValue` ``object (`ExactMatchMetricValue`)`` 完全符合指標的結果。
`bleuMetricValue` ``object (`BleuMetricValue`)`` BLEU 指標的結果。
`rougeMetricValue` ``object (`RougeMetricValue`)`` ROUGE 指標的結果。
互斥欄位結束。

| JSON 表示法 |
|---|
| ``` { // aggregation_result "pointwiseMetricResult": { object (`PointwiseMetricResult`) }, "pairwiseMetricResult": { object (`PairwiseMetricResult`) }, "exactMatchMetricValue": { object (`ExactMatchMetricValue`) }, "bleuMetricValue": { object (`BleuMetricValue`) }, "rougeMetricValue": { object (`RougeMetricValue`) } // Union type } ``` |

## PointwiseMetricResult

逐點指標結果的規格。
欄位 `explanation` `string` 僅供輸出。逐點指標分數的說明。
欄位 `customOutput` ``object (`CustomOutput`)`` 僅供輸出。自訂輸出的規格。
欄位 `score` `number` 僅供輸出。逐點指標分數。

| JSON 表示法 |
|---|
| ``` { "explanation": string, "customOutput": { object (`CustomOutput`) }, "score": number } ``` |

## CustomOutput

自訂輸出的規格。
欄位 `custom_output` `Union type` 自訂輸出。以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `rawOutputs` ``object (`RawOutput`)`` 僅供輸出。原始輸出字串清單。
互斥欄位結束。

| JSON 表示法 |
|---|
| ``` { // custom_output "raw Outputs": { object (`RawOutput`) } // Union type } ``` |

## RawOutput

原始輸出。
欄位 `rawOutput[]` `string` 僅供輸出。原始輸出字串。

| JSON 表示法 |
|---|
| ``` { "rawOutput": [ string ] } ``` |

## PairwiseMetricResult

成對指標結果的規格。
欄位 `pairwiseChoice` ``enum (`PairwiseChoice`)`` 僅供輸出。成對指標選擇。
欄位 `explanation` `string` 僅供輸出。成對指標分數的說明。
欄位 `customOutput` ``object (`CustomOutput`)`` 僅供輸出。自訂輸出的規格。

| JSON 表示法 |
|---|
| ``` { "pairwiseChoice": enum (`PairwiseChoice`), "explanation": string, "customOutput": { object (`CustomOutput`) } } ``` |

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

## OutputInfo

說明 EvaluationService 的輸出資訊。
欄位 `output_location` `Union type` 寫入評估輸出的輸出位置。以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `gcsOutputDirectory` `string` 僅供輸出。所建立 Cloud Storage 目錄的完整路徑，評估結果與彙總結果會寫入該目錄。
互斥欄位結束。

| JSON 表示法 |
|---|
| ``` { // output_location "gcsOutputDirectory": string // Union type } ``` |

| ## 方法 ||
|---|---|
| ### `cancel` | 取消微調工作。 |
| ### `create` | 建立微調工作。 |
| ### `get` | 取得微調工作。 |
| ### `list` | 列出某個位置中的微調工作。 |
| ### `rebaseTunedModel` | 重新建立微調模型的基準。 |
