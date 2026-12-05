---
title: "Interaction"
original_title: "Interaction"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Interaction"
lastmod: "2026-12-01T21:37:31+00:00"
---

InteractionService.CreateInteraction 的回應。
欄位 `id` `string` 必填。僅供輸出。 互動完成的唯一識別碼。
`status` ``enum (`Status`)`` 必填。僅供輸出。 互動的狀態。
`created` `string` 必填。僅供輸出。 回應建立的時間，採用 ISO 8601 格式 (YYYY-MM-DDThh:mm:ssZ)。
`updated` `string` 必填。僅供輸出。 回應上次更新的時間，採用 ISO 8601 格式 (YYYY-MM-DDThh:mm:ssZ)。
`systemInstruction` `string` 互動的系統指示。
`tools[]` ``object (`Tool`)`` 互動期間模型可呼叫的工具宣告清單。
`usage` ``object (`Usage`)`` 僅供輸出。 互動請求的 token 使用量統計資料。
`responseModalities[]
(deprecated)` ``enum (`ResponseModality`)``

> [!WARNING]
> This item is deprecated!

回應要求的模態（TEXT、IMAGE、AUDIO）。
`responseMimeType
(deprecated)` `string`

> [!WARNING]
> This item is deprecated!

回應的 MIME 類型。若已設定 responseFormat，則必須提供此欄位。
`previousInteractionId` `string` 前一次互動的 ID（若有）。
`environmentId` `string` 僅供輸出。 互動的環境 ID。僅在請求中設定環境設定時才會填入。
`steps[]` ``object (`Step`)`` 必填。僅供輸出。 組成互動的步驟（包含在回應中時）。
`safetySettings[]` ``object (`SafetySetting`)`` 互動的安全設定。
`labels` `map (key: string, value: string)` 請求的使用者定義中繼資料標籤。

標籤鍵與值的長度不得超過 63 個字元（Unicode 碼位），且只能包含小寫字母、數字字元、底線與連字號。允許使用國際字元。標籤值為選填。標籤鍵必須以字母開頭。
`errors[]` ``object (`Error`)`` 僅供輸出。 記錄於此互動的診斷錯誤／平台錯誤。
`input` `Union type` 互動的輸入。 以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `contentList
(deprecated)` ``object (`ContentList`)``

> [!WARNING]
> This item is deprecated!

互動的輸入。
`stringContent` `string` 互動的字串輸入，將作為單一文字輸入處理。
`turnList
(deprecated)` ``object (`TurnList`)``

> [!WARNING]
> This item is deprecated!

互動的回合。
`stepList` ``object (`StepList`)`` 僅供輸入。 互動的步驟。
`content` ``object (`Content`)`` 互動的內容。
互斥欄位清單結束。 `response_format_config` `Union type` 強制產生的回應為符合此欄位指定 JSON 結構描述的 JSON 物件。 以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `responseFormatList` ``object (`ResponseFormatList`)`` `responseFormatSingleton` ``object (`ResponseFormat`)`` 互斥欄位清單結束。 `request_type` `Union type` 互動的請求類型。 以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `modelInteraction` ``object (`ModelInteraction`)`` 使用模型產生完成內容的互動。
`agentInteraction` ``object (`AgentInteraction`)`` 使用代理產生完成內容的互動。
互斥欄位清單結束。 `environment` `Union type` 互動的環境設定。可以是指定遠端環境來源的物件，或參照現有環境 ID 的字串。 以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `envId` `string` 互動的環境 ID。可使用 'remote' 表示預設環境。
`remoteEnvironment` ``object (`EnvironmentConfig`)`` `localEnvironment` ``object (`LocalEnvironmentConfig`)`` 代理程式的環境位於用戶端連線上：其內建環境作業（檔案系統作業與執行命令）會交由用戶端執行，而非在伺服器管理的沙箱中執行。與 `remoteEnvironment` 互斥。（與用戶端宣告的函式工具無關，這些工具無論此欄位為何，一律在用戶端執行。）
互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { "id": string, "status": enum (`Status`), "created": string, "updated": string, "systemInstruction": string, "tools": [ { object (`Tool`) } ], "usage": { object (`Usage`) }, "responseModalities": [ enum (`ResponseModality`) ], "responseMimeType": string, "previousInteractionId": string, "environmentId": string, "steps": [ { object (`Step`) } ], "safetySettings": [ { object (`SafetySetting`) } ], "labels": { string: string, ... }, "errors": [ { object (`Error`) } ], // input "contentList": { object (`ContentList`) }, "stringContent": string, "turnList": { object (`TurnList`) }, "stepList": { object (`StepList`) }, "content": { object (`Content`) } // Union type // response_format_config "responseFormatList": { object (`ResponseFormatList`) }, "responseFormatSingleton": { object (`ResponseFormat`) } // Union type // request_type "modelInteraction": { object (`ModelInteraction`) }, "agentInteraction": { object (`AgentInteraction`) } // Union type // environment "envId": string, "remoteEnvironment": { object (`EnvironmentConfig`) }, "localEnvironment": { object (`LocalEnvironmentConfig`) } // Union type } ``` |

## Tool

可供模型使用的工具。
欄位 `type` `Union type` 要使用的工具。 以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `function` ``object (`Function`)`` 可供模型使用的函式。
`codeExecution` ``object (`CodeExecution`)`` 可供模型用來執行程式碼的工具。
`urlContext` ``object (`UrlContext`)`` 可供模型用來擷取網址上下文的工具。
`computerUse` ``object (`ComputerUse`)`` 支援模型直接與電腦互動的工具。
`mcpServer` ``object (`McpServer`)`` MCPServer 是可供模型呼叫以執行動作的伺服器。
`googleSearch` ``object (`GoogleSearch`)`` 可供模型用來搜尋 Google 的工具。
`fileSearch` ``object (`FileSearch`)`` 可供模型用來搜尋檔案的工具。
`googleMaps` ``object (`GoogleMaps`)`` 可供模型用來搜尋 Google 地圖的工具。
`retrieval` ``object (`Retrieval`)`` 可供模型用來擷取檔案的工具。
互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { // type "function": { object (`Function`) }, "codeExecution": { object (`CodeExecution`) }, "urlContext": { object (`UrlContext`) }, "computerUse": { object (`ComputerUse`) }, "mcpServer": { object (`McpServer`) }, "googleSearch": { object (`GoogleSearch`) }, "fileSearch": { object (`FileSearch`) }, "googleMaps": { object (`GoogleMaps`) }, "retrieval": { object (`Retrieval`) } // Union type } ``` |

## Function

可供模型使用的工具。
欄位 `name` `string` 函式的名稱。
`description` `string` 函式的說明。
`parameters` ``object (`Value`)`` 函式參數的 JSON 結構描述。

支援 JSON 結構描述的子集。`minLength`、`maxLength`、`minProperties`、`maxProperties`、`uniqueItems`、`contains`、`minContains` 與 `maxContains` 將被忽略且不會強制執行。

| JSON 表示法 |
|---|
| ``` { "name": string, "description": string, "parameters": { object (`Value`) } } ``` |

## CodeExecution

此型別沒有任何欄位。
可供模型用來執行程式碼的工具。

## UrlContext

此型別沒有任何欄位。
可供模型用來擷取網址上下文的工具。

## ComputerUse

可供模型用來與電腦互動的工具。
欄位 `environment` ``enum (`Environment`)`` 正在操作的環境。
`excludedPredefinedFunctions[]` `string` 模型呼叫中排除的預先定義函式清單。
`enablePromptInjectionDetection` `boolean` 是否在電腦使用請求上啟用提示詞注入偵測檢查。
`disabledSafetyPolicies[]` ``enum (`SafetyPolicy`)`` 選填。電腦使用時停用的安全政策。

| JSON 表示法 |
|---|
| ``` { "environment": enum (`Environment`), "excludedPredefinedFunctions": [ string ], "enablePromptInjectionDetection": boolean, "disabledSafetyPolicies": [ enum (`SafetyPolicy`) ] } ``` |

## Environment

表示正在操作的環境，例如網頁瀏覽器。

| 列舉 ||
|---|---|
| `ENVIRONMENT_UNSPECIFIED` | 預設為瀏覽器。 |
| `BROWSER` | 在網頁瀏覽器中運作。 |
| `MOBILE` | 在行動環境中運作。 |
| `DESKTOP` | 在桌面環境中運作。 |

## SafetyPolicy

| 列舉 ||
|---|---|
| `SAFETY_POLICY_UNSPECIFIED` | 未指定的安全政策。 |
| `FINANCIAL_TRANSACTIONS` | 金融交易的安全政策。 |
| `SENSITIVE_DATA_MODIFICATION` | 敏感資料修改的安全政策。 |
| `COMMUNICATION_TOOL` | 通訊工具的安全政策（例如 Gmail、Chat、Meet）。 |
| `ACCOUNT_CREATION` | 帳戶建立的安全政策。 |
| `DATA_MODIFICATION` | 資料修改的安全政策。 |
| `USER_CONSENT_MANAGEMENT` | 使用者同意管理的安全政策。 |
| `LEGAL_TERMS_AND_AGREEMENTS` | 法律條款與協議的安全政策。 |

## McpServer

MCPServer 是可供模型呼叫以執行動作的伺服器。
欄位 `name` `string` MCPServer 的名稱。
`headers` `map (key: string, value: string)` 選填：驗證標頭、逾時等欄位（若需要）。
`allowedTools[]` ``object (`AllowedTools`)`` 允許的工具。
`transport` `Union type` 以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `url` `string` MCPServer 端點的完整網址。範例："https://api.example.com/mcp"
互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { "name": string, "headers": { string: string, ... }, "allowedTools": [ { object (`AllowedTools`) } ], // transport "url": string // Union type } ``` |

## AllowedTools

允許工具的設定。
欄位 `mode` ``enum (`ToolChoiceType`)`` 工具選擇的模式。
`tools[]` `string` 允許工具的名稱。

| JSON 表示法 |
|---|
| ``` { "mode": enum (`ToolChoiceType`), "tools": [ string ] } ``` |

## ToolChoiceType

工具選擇的類型。

| 列舉 ||
|---|---|
| `TOOL_CHOICE_TYPE_UNSPECIFIED` | 預設值。此值未使用。 |
| `AUTO` | 自動工具選擇。 |
| `ANY` | 任意工具選擇。 |
| `NONE` | 不使用工具選擇。 |
| `VALIDATED` | 經驗證的工具選擇。 |

## GoogleSearch

可供模型用來搜尋 Google 的工具。
欄位 `searchTypes[]` ``enum (`SearchType`)`` 要啟用的搜尋接地類型。

| JSON 表示法 |
|---|
| ``` { "searchTypes": [ enum (`SearchType`) ] } ``` |

## FileSearch

可供模型用來搜尋檔案的工具。
欄位 `fileSearchStoreNames[]` `string` 要搜尋的檔案搜尋存放區名稱。
`topK` `integer` 要擷取的語意檢索區塊數量。
`metadataFilter` `string` 套用至語意檢索文件與區塊的中繼資料篩選條件。

| JSON 表示法 |
|---|
| ``` { "fileSearchStoreNames": [ string ], "topK": integer, "metadataFilter": string } ``` |

## GoogleMaps

可供模型用來呼叫 Google 地圖的工具。
欄位 `enableWidget` `boolean` 是否在回應的工具呼叫結果中傳回小工具上下文 token。
`latitude` `number` 使用者位置的緯度。
`longitude` `number` 使用者位置的經度。

| JSON 表示法 |
|---|
| ``` { "enableWidget": boolean, "latitude": number, "longitude": number } ``` |

## Retrieval

可供模型用來擷取檔案的工具。
欄位 `retrievalTypes[]` ``enum (`RetrievalType`)`` 要啟用的檔案擷取類型。
`vertexAiSearchConfig` ``object (`VertexAISearchConfig`)`` 用於指定 VertexAISearch 的設定。
`exaAiSearchConfig` ``object (`ExaAISearchConfig`)`` 用於指定 ExaAISearch 的設定。
`parallelAiSearchConfig` ``object (`ParallelAISearchConfig`)`` 用於指定 ParallelAISearch 的設定。
`ragStoreConfig` ``object (`RagStoreConfig`)`` 用於指定 RagStore 的設定。

| JSON 表示法 |
|---|
| ``` { "retrievalTypes": [ enum (`RetrievalType`) ], "vertexAiSearchConfig": { object (`VertexAISearchConfig`) }, "exaAiSearchConfig": { object (`ExaAISearchConfig`) }, "parallelAiSearchConfig": { object (`ParallelAISearchConfig`) }, "ragStoreConfig": { object (`RagStoreConfig`) } } ``` |

## VertexAISearchConfig

用於指定 VertexAISearch 的設定。
欄位 `engine` `string` 選填。用於指定 Agent Platform Search 引擎。
`datastores[]` `string` 選填。用於指定 Agent Platform Search 資料存放區。

| JSON 表示法 |
|---|
| ``` { "engine": string, "datastores": [ string ] } ``` |

## ExaAISearchConfig

用於指定 ExaAISearch 的設定。
欄位 `apiKey` `string` 必填。ExaAiSearch 的 API 金鑰。
`customConfig` ``object (`Struct` format)`` 選填。此欄位可用於傳遞 Exa.ai Search API 的任何參數。

| JSON 表示法 |
|---|
| ``` { "apiKey": string, "customConfig": { object } } ``` |

## ParallelAISearchConfig

用於指定 ParallelAISearch 的設定。
欄位 `apiKey` `string` 選填。ParallelAiSearch 的 API 金鑰。
`customConfig` ``object (`Struct` format)`` 選填。ParallelAiSearch 的自訂設定。

| JSON 表示法 |
|---|
| ``` { "apiKey": string, "customConfig": { object } } ``` |

## RagStoreConfig

用於指定 RAG Store 的設定。
欄位 `ragResources[]` ``object (`RagResource`)`` 選填。Rag 來源的表示法。
`similarityTopK
(deprecated)` `integer`

> [!WARNING]
> This item is deprecated!

選填。要從選取的語料庫傳回的前 k 個結果數量。
`vectorDistanceThreshold
(deprecated)` `number`

> [!WARNING]
> This item is deprecated!

選填。僅傳回向量距離小於臨界值的結果。
`ragRetrievalConfig` ``object (`RagRetrievalConfig`)`` 選填。Rag 查詢的檢索設定。

| JSON 表示法 |
|---|
| ``` { "ragResources": [ { object (`RagResource`) } ], "similarityTopK": integer, "vectorDistanceThreshold": number, "ragRetrievalConfig": { object (`RagRetrievalConfig`) } } ``` |

## RagResource

Rag 資源的定義。
欄位 `ragCorpus` `string` 選填。RagCorpora 資源名稱。
`ragFileIds[]` `string` 選填。ragFileId。檔案應位於 ragCorpus 欄位中設定的同一 ragCorpus 內。

| JSON 表示法 |
|---|
| ``` { "ragCorpus": string, "ragFileIds": [ string ] } ``` |

## RagRetrievalConfig

指定上下文檢索設定。
欄位 `topK` `integer` 選填。要擷取的上下文數量。
`hybridSearch` ``object (`HybridSearch`)`` 選填。Hybrid Search 的設定。
`filter` ``object (`Filter`)`` 選填。篩選條件的設定。
`ranking` ``object (`Ranking`)`` 選填。排名與重新排名的設定。

| JSON 表示法 |
|---|
| ``` { "topK": integer, "hybridSearch": { object (`HybridSearch`) }, "filter": { object (`Filter`) }, "ranking": { object (`Ranking`) } } ``` |

## HybridSearch

Hybrid Search 的設定。
欄位 `alpha` `number` 選填。Alpha 值控制密集向量與稀疏向量搜尋結果之間的權重。

| JSON 表示法 |
|---|
| ``` { "alpha": number } ``` |

## Filter

篩選條件的設定。
欄位 `metadataFilter` `string` 選填。用於中繼資料篩選的字串。
`vector_db_threshold` `Union type` 根據向量距離或向量相似度，篩選從向量資料庫擷取的上下文。 以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `vectorDistanceThreshold` `number` 選填。僅傳回向量距離小於門檻的上下文。
`vectorSimilarityThreshold` `number` 選填。僅傳回向量相似度大於門檻的上下文。
互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { "metadataFilter": string, // vector_db_threshold "vectorDistanceThreshold": number, "vectorSimilarityThreshold": number // Union type } ``` |

## Ranking

排名與重新排名的設定。
欄位 `ranking_config` `Union type` 排名的設定選項。 以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `rankService` ``object (`RankService`)`` Rank 服務的設定。
互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { // ranking_config "rankService": { object (`RankService`) } // Union type } ``` |

## RankService

Rank 服務的設定。
欄位 `modelName` `string` 選填。Rank 服務的模型名稱。

| JSON 表示法 |
|---|
| ``` { "modelName": string } ``` |

## StepList

Steps 的清單。
欄位 `steps[]` ``object (`Step`)`` 清單中的步驟。

| JSON 表示法 |
|---|
| ``` { "steps": [ { object (`Step`) } ] } ``` |

## ResponseFormatList

欄位 `responseFormats[]` ``object (`ResponseFormat`)``

| JSON 表示法 |
|---|
| ``` { "responseFormats": [ { object (`ResponseFormat`) } ] } ``` |

## ResponseFormat

欄位 `type` `Union type` 以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `audio` ``object (`AudioResponseFormat`)`` `text` ``object (`TextResponseFormat`)`` `image` ``object (`ImageResponseFormat`)`` `video` ``object (`VideoResponseFormat`)`` `structValue` ``object (`Struct`)`` 多重判別值已在 GAOS 中啟用。
互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { // type "audio": { object (`AudioResponseFormat`) }, "text": { object (`TextResponseFormat`) }, "image": { object (`ImageResponseFormat`) }, "video": { object (`VideoResponseFormat`) }, "structValue": { object (`Struct`) } // Union type } ``` |

## AudioResponseFormat

音訊輸出格式的設定。
欄位 `mimeType` ``enum (`MimeType`)`` 音訊輸出的 MIME 類型。
`delivery` ``enum (`Delivery`)`` 音訊輸出的傳遞模式。
`sampleRate` `integer` 以 Hz 為單位的取樣率。
`bitRate` `integer` 以每秒位元數（bps）為單位的位元速率。僅適用於壓縮格式（MP3、Opus）。

| JSON 表示法 |
|---|
| ``` { "mimeType": enum (`MimeType`), "delivery": enum (`Delivery`), "sampleRate": integer, "bitRate": integer } ``` |

## MimeType

支援的音訊輸出 MIME 類型。

| 列舉 ||
|---|---|
| `TYPE_UNSPECIFIED` | 預設值。此值未使用。 |
| `TYPE_MP3` | MP3 音訊格式。 |
| `TYPE_OGG_OPUS` | OGG Opus 音訊格式。 |
| `TYPE_L16` | 原始 PCM（L16）音訊格式。 |
| `TYPE_WAV` | WAV 音訊格式。 |
| `TYPE_ALAW` | A-law 音訊格式。 |
| `TYPE_MULAW` | Mu-law 音訊格式。 |

## Delivery

音訊輸出的傳遞模式。

| 列舉 ||
|---|---|
| `DELIVERY_UNSPECIFIED` | 預設值。此值未使用。 |
| `INLINE` | 音訊資料會以內嵌方式在回應中傳回。 |
| `URI` | 音訊資料會以 URI 形式傳回。 |

## TextResponseFormat

文字輸出格式的設定。
欄位 `mimeType` ``enum (`MimeType`)`` 文字輸出的 MIME 類型。
`schema` ``object (`Struct`)`` 輸出應符合的 JSON 結構描述。僅在 mimeType 為 application/json 時適用。

支援 JSON 結構描述的子集。`minLength`、`maxLength`、`minProperties`、`maxProperties`、`uniqueItems`、`contains`、`minContains` 與 `maxContains` 將被忽略且不會強制執行；請在應用程式中自行驗證。`minItems` 與 `maxItems` 會強制執行。過於複雜而無法強制執行的結構描述（例如巢狀陣列上的大型 `maxItems`）會傳回 400 INVALID_ARGUMENT 錯誤。

| JSON 表示法 |
|---|
| ``` { "mimeType": enum (`MimeType`), "schema": { object (`Struct`) } } ``` |

## MimeType

支援的文字輸出 MIME 類型。

| 列舉 ||
|---|---|
| `TYPE_UNSPECIFIED` | 預設值。此值未使用。 |
| `TYPE_APPLICATION_JSON` | JSON 輸出格式。 |
| `TYPE_TEXT_PLAIN` | 純文字輸出格式。 |

## ImageResponseFormat

圖片輸出格式的設定。
欄位 `mimeType` ``enum (`MimeType`)`` 圖片輸出的 MIME 類型。
`delivery` ``enum (`Delivery`)`` 圖片輸出的傳遞模式。
`aspectRatio` ``enum (`AspectRatio`)`` 圖片輸出的長寬比。
`imageSize` ``enum (`ImageSize`)`` 圖片輸出的大小。

| JSON 表示法 |
|---|
| ``` { "mimeType": enum (`MimeType`), "delivery": enum (`Delivery`), "aspectRatio": enum (`AspectRatio`), "imageSize": enum (`ImageSize`) } ``` |

## MimeType

支援的圖片輸出 MIME 類型。

| 列舉 ||
|---|---|
| `TYPE_UNSPECIFIED` | 預設值。此值未使用。 |
| `TYPE_JPEG` | JPEG 圖片格式。 |

## Delivery

圖片輸出的傳遞模式。

| 列舉 ||
|---|---|
| `DELIVERY_UNSPECIFIED` | 預設值。此值未使用。 |
| `INLINE` | 圖片資料會以內嵌方式在回應中傳回。 |
| `URI` | 圖片資料會以 URI 形式傳回。 |

## AspectRatio

支援的圖片輸出長寬比。

| 列舉 ||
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

支援的圖片輸出大小。

| 列舉 ||
|---|---|
| `IMAGE_SIZE_UNSPECIFIED` | 預設值。此值未使用。 |
| `IMAGE_SIZE_FIVE_TWELVE` | 512px 圖片大小。 |
| `IMAGE_SIZE_ONE_K` | 1K 圖片大小。 |
| `IMAGE_SIZE_TWO_K` | 2K 圖片大小。 |
| `IMAGE_SIZE_FOUR_K` | 4K 圖片大小。 |

## VideoResponseFormat

影片輸出格式的設定。
欄位 `delivery` ``enum (`Delivery`)`` 影片輸出的傳遞模式。
`gcsUri` `string` 用於儲存影片輸出的 Cloud Storage URI。若傳遞模式為 URI，Vertex 需要此欄位。
`aspectRatio` ``enum (`AspectRatio`)`` 影片輸出的長寬比。
`duration` ``string (`Duration` format)`` 影片輸出的持續時間。

以秒為單位的持續時間，最多九位小數，以 '`s`' 結尾。範例：`"3.5s"`。
`resolution` ``enum (`Resolution`)`` 影片輸出解析度。預設為 720p。

| JSON 表示法 |
|---|
| ``` { "delivery": enum (`Delivery`), "gcsUri": string, "aspectRatio": enum (`AspectRatio`), "duration": string, "resolution": enum (`Resolution`) } ``` |

## Delivery

影片輸出的傳遞模式。

| 列舉 ||
|---|---|
| `DELIVERY_UNSPECIFIED` | 預設值。此值未使用。 |
| `INLINE` | 影片資料會以內嵌方式在回應中傳回。 |
| `URI` | 影片資料會以 URI 形式傳回。 |

## AspectRatio

支援的影片輸出長寬比。

| 列舉 ||
|---|---|
| `ASPECT_RATIO_UNSPECIFIED` | 預設值。此值未使用。 |
| `ASPECT_RATIO_SIXTEEN_BY_NINE` | 16:9 長寬比。 |
| `ASPECT_RATIO_NINE_BY_SIXTEEN` | 9:16 長寬比。 |

## Resolution

支援的影片輸出解析度。

| 列舉 ||
|---|---|
| `RESOLUTION_UNSPECIFIED` | 預設值。此值未使用。 |
| `RESOLUTION_THREE_SIXTY_P` | 360p 解析度。 |
| `RESOLUTION_SEVEN_TWENTY_P` | 720p 解析度。 |
| `RESOLUTION_TEN_EIGHTY_P` | 1080p 解析度。 |
| `RESOLUTION_FOUR_K` | 4K 解析度。 |

## ModelInteraction

使用模型產生完成內容的互動。
欄位 `model` `string` `Model` 的名稱，用於產生完成內容。
`generationConfig` ``object (`GenerationConfig`)`` 僅供輸入。 模型互動的設定參數。

| JSON 表示法 |
|---|
| ``` { "model": string, "generationConfig": { object (`GenerationConfig`) } } ``` |

## GenerationConfig

模型互動的設定參數。
欄位 `temperature
(deprecated)` `number`

> [!WARNING]
> This item is deprecated!

控制輸出的隨機性。
`topP
(deprecated)` `number`

> [!WARNING]
> This item is deprecated!

取樣時要考慮的 token 最大累積機率。
`seed` `integer` 解碼時用於重現結果的種子。
`stopSequences[]` `string` 將停止輸出互動的字元序列清單。
`thinkingLevel` ``enum (`ThinkingLevel`)`` 模型應產生的思考 token 等級。
`thinkingSummaries` ``enum (`ThinkingSummaries`)`` 是否在回應中包含思考摘要。
`maxOutputTokens` `integer` 回應中要包含的 token 數量上限。
`imageConfig
(deprecated)` ``object (`ImageConfig`)``

> [!WARNING]
> This item is deprecated!

圖片互動的設定。
`videoConfig` ``object (`VideoConfig`)`` 影片產生的設定。
`transcriptionConfig` ``object (`TranscriptionConfig`)`` 選填。語音辨識（轉錄）的設定。若有設定，即啟用 ASR。
`tool_choice` `Union type` 工具選擇設定。 以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `toolChoiceMode` ``enum (`ToolChoiceType`)`` 工具選擇的模式。
`toolChoiceConfig` ``object (`ToolChoiceConfig`)`` 工具選擇的設定。
互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { "temperature": number, "topP": number, "seed": integer, "stopSequences": [ string ], "thinkingLevel": enum (`ThinkingLevel`), "thinkingSummaries": enum (`ThinkingSummaries`), "maxOutputTokens": integer, "imageConfig": { object (`ImageConfig`) }, "videoConfig": { object (`VideoConfig`) }, "transcriptionConfig": { object (`TranscriptionConfig`) }, // tool_choice "toolChoiceMode": enum (`ToolChoiceType`), "toolChoiceConfig": { object (`ToolChoiceConfig`) } // Union type } ``` |

## ToolChoiceConfig

包含允許工具的工具選擇設定。
欄位 `allowedTools` ``object (`AllowedTools`)`` 允許的工具。

| JSON 表示法 |
|---|
| ``` { "allowedTools": { object (`AllowedTools`) } } ``` |

## ThinkingLevel

模型應產生的思考 token 等級。

| 列舉 ||
|---|---|
| `THINKING_LEVEL_UNSPECIFIED` | 預設值。此值未使用。 |
| `THINKING_LEVEL_MINIMAL` | 幾乎不進行思考。 |
| `THINKING_LEVEL_LOW` | 低思考等級。 |
| `THINKING_LEVEL_MEDIUM` | 中思考等級。 |
| `THINKING_LEVEL_HIGH` | 高思考等級。 |
| `THINKING_LEVEL_XHIGH` | 超高思考等級，高於 `high`. |

## ThinkingSummaries

是否在回應中包含思考摘要。

| 列舉 ||
|---|---|
| `THINKING_SUMMARIES_UNSPECIFIED` | 預設值。此值未使用。 |
| `THINKING_SUMMARIES_AUTO` | 自動產生思考摘要。 |
| `THINKING_SUMMARIES_NONE` | 不包含思考摘要。 |

## ImageConfig

> [!WARNING]
> This item is deprecated!

圖片互動的設定。
欄位 `aspectRatio` `string` 要產生圖片的長寬比。支援的長寬比：1:1、2:3、3:2、3:4、4:3、9:16、16:9、21:9。

若未指定，模型會根據提供的任何參考圖片選擇預設長寬比。
`imageSize` `string` 指定產生圖片的大小。支援的值為 `1K`、`2K`、`4K`。若未指定，模型會使用預設值 `1K`。

| JSON 表示法 |
|---|
| ``` { "aspectRatio": string, "imageSize": string } ``` |

## VideoConfig

影片產生的設定選項。
欄位 `task` ``enum (`Task`)`` 選填。影片產生的工作模式。若未指定，模型會根據提供的文字提示詞與輸入媒體自動決定適當的模式。

| JSON 表示法 |
|---|
| ``` { "task": enum (`Task`) } ``` |

## Task

支援的影片產生工作。

| 列舉 ||
|---|---|
| `TASK_UNSPECIFIED` | 未指定的工作。系統會根據輸入提示詞與媒體推斷工作。 |
| `TEXT_TO_VIDEO` | 僅根據文字提示詞產生影片。 |
| `IMAGE_TO_VIDEO` | 根據一或兩張來源圖片產生影片。第一張圖片定義起始影格，選填的第二張圖片定義結束影格。 |
| `REFERENCE_TO_VIDEO` | 使用參考媒體（例如圖片、音訊或影片）產生影片。 |
| `EDIT` | 修改現有的輸入影片。 |
| `EXTEND` | 延伸現有的輸入影片。 |

## TranscriptionConfig

語音辨識（轉錄）的設定。
欄位 `languageCodes[]` `string` 選填。提供音訊中所含語言提示的 BCP-47 語言代碼。若省略或為空，預設為自動語言偵測。
`customVocabulary[]` `string` 選填。自訂詞彙片語清單，用於引導語音辨識模型辨識特定詞彙。
`timestampGranularities[]
(deprecated)` `string`

> [!WARNING]
> This item is deprecated!

選填。要在轉錄輸出中包含的時間戳記精細程度。支援的值："word"。若為空，則不會產生時間戳記。
`diarizationMode
(deprecated)` `string`

> [!WARNING]
> This item is deprecated!

選填。設定說話者分離。支援的值："speaker".
`adaptationPhrases[]
(deprecated)` `string`

> [!WARNING]
> This item is deprecated!

選填。用於引導 ASR 模型的片語清單。

| JSON 表示法 |
|---|
| ``` { "languageCodes": [ string ], "customVocabulary": [ string ], "timestampGranularities": [ string ], "diarizationMode": string, "adaptationPhrases": [ string ] } ``` |

## AgentInteraction

使用代理產生完成內容的互動。
欄位 `agent` `string` `Agent` 的名稱，用於產生完成內容。
`agent_config` `Union type` 代理互動的設定參數。 以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `dynamicConfig` ``object (`DynamicAgentConfig`)`` `deepResearchConfig` ``object (`DeepResearchAgentConfig`)`` `codeMenderConfig` ``object (`CodeMenderAgentConfig`)`` `antigravityConfig` ``object (`AntigravityAgentConfig`)`` Antigravity 代理程式設定。此設定為工作階段層級的設定，會以每個請求為單位傳遞給代理程式執行階段。
互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { "agent": string, // agent_config "dynamicConfig": { object (`DynamicAgentConfig`) }, "deepResearchConfig": { object (`DeepResearchAgentConfig`) }, "codeMenderConfig": { object (`CodeMenderAgentConfig`) }, "antigravityConfig": { object (`AntigravityAgentConfig`) } // Union type } ``` |

## DynamicAgentConfig

動態代理的設定。
欄位 `config` ``object (`Struct`)`` 適用於 API 定義中未靜態支援的代理。

| JSON 表示法 |
|---|
| ``` { "config": { object (`Struct`) } } ``` |

## DeepResearchAgentConfig

Deep Research 代理的設定。
欄位 `thinkingSummaries` ``enum (`ThinkingSummaries`)`` 是否在回應中包含思考摘要。
`visualization` ``enum (`VisualizationMode`)`` 是否在回應中包含視覺化內容。
`collaborativePlanning` `boolean` 為 Deep Research 代理啟用人機協同規劃。若設為 true，Deep Research 代理會在回應中提供研究計畫。只有在使用者於下一輪確認計畫後，代理才會繼續進行。
`enableBigqueryTool` `boolean` 為 Deep Research 代理啟用 BigQuery 工具。

| JSON 表示法 |
|---|
| ``` { "thinkingSummaries": enum (`ThinkingSummaries`), "visualization": enum (`VisualizationMode`), "collaborativePlanning": boolean, "enableBigqueryTool": boolean } ``` |

## VisualizationMode

視覺化模式的列舉。未來我們將支援互動模式，讓使用者選擇是否在回應中包含 HTML 視覺化內容。

| 列舉 ||
|---|---|
| `UNSPECIFIED` | 預設的視覺化模式。將預設為 AUTO。 |
| `OFF` | 不包含視覺化內容。 |
| `AUTO` | 自動包含視覺化內容。 |

## CodeMenderAgentConfig

CodeMender 代理的設定。
欄位 `sessionId` `string` 用於將屬於同一 CodeMender 工作階段的多個互動分組的參數。
`sessionConfig` ``object (`SessionConfig`)`` 選填。覆寫預設代理行為的工作階段專屬設定。
`model` `string` CodeMender 代理要使用的模型名稱。一個 CodeMender 工作階段只會使用一個模型。
`request` `Union type` CodeMender 的請求類型。僅在第一輪設定 find_request／fix_request 其中一個以開始工作階段；在後續回合（例如提交工具結果）中，請勿設定此欄位，改以 session_id 識別工作階段。此 oneof 刻意不作為 subtype_source 判別器，因此在續接回合中可以省略。 以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `findRequest` ``object (`FindRequest`)`` 尋找弱點的參數。
`fixRequest` ``object (`FixRequest`)`` 修正弱點的參數。
互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { "sessionId": string, "sessionConfig": { object (`SessionConfig`) }, "model": string, // request "findRequest": { object (`FindRequest`) }, "fixRequest": { object (`FixRequest`) } // Union type } ``` |

## SessionConfig

CodeMender 工作階段的設定。
欄位 `maxRounds` `integer` 代理在逾時前可執行的互動回合數上限。

| JSON 表示法 |
|---|
| ``` { "maxRounds": integer } ``` |

## FindRequest

FIND 工作階段專用的請求參數，用於發掘程式碼庫中的弱點。
欄位 `sourceFiles[]` ``object (`FileContent`)`` 提供作為掃描上下文的來源檔案清單。
`findingId` `string` 要驗證的特定發現項目識別碼。主要用於 VERIFY 模式，將代理以執行為基礎的驗證聚焦於單一弱點。
`description` `string` 使用者提供的額外上下文或自訂指示，用於引導弱點分析。
`mode` ``enum (`Mode`)`` 尋找工作階段的模式。

| JSON 表示法 |
|---|
| ``` { "sourceFiles": [ { object (`FileContent`) } ], "findingId": string, "description": string, "mode": enum (`Mode`) } ``` |

## FileContent

程式碼庫中單一檔案的內容。
欄位 `path` `string` 檔案相對於專案根目錄的路徑。
`content` `string` 檔案的 UTF-8 編碼文字內容。

| JSON 表示法 |
|---|
| ``` { "path": string, "content": string } ``` |

## Mode

定義尋找工作階段的深度與徹底程度。

| 列舉 ||
|---|---|
| `MODE_UNSPECIFIED` | 預設值。此值未使用。 |
| `MODE_SCAN` | 僅使用初始分類器進行快速掃描。 |
| `MODE_VERIFY` | 先進行分類，再進行詳細調查。 |

## FixRequest

FIX 工作階段專用的請求參數，用於產生並驗證安全性修補程式。
欄位 `sourceFiles[]` ``object (`FileContent`)`` 提供修復上下文的來源檔案清單。這些檔案通常是包含已識別弱點的檔案。
`findingId` `string` 要修復的特定安全性發現項目識別碼。此 ID 對應至先前發現的弱點。
`description` `string` 使用者提供的額外上下文或自訂指示，用於引導修補程式產生流程。

| JSON 表示法 |
|---|
| ``` { "sourceFiles": [ { object (`FileContent`) } ], "findingId": string, "description": string } ``` |

## AntigravityAgentConfig

Antigravity 代理程式執行階段的設定。提供對代理程式執行環境與工具設定的伺服器端控制。
欄位 `maxTotalTokens` `string (int64 format)` 代理程式執行可使用的 token 總數上限。
`model_config` `Union type` 以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `model` `string` 代理程式推理要使用的模型。
互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { "maxTotalTokens": string, // model_config "model": string // Union type } ``` |

## EnvironmentConfig

自訂環境的設定。
欄位 `sources[]` ``object (`Source`)`` `environmentId` `string` 選填。互動的環境 ID。若已指定，請求會更新現有環境，而非建立新環境；僅建立時可設定的欄位（`env` 與 `sources`）在繼續使用現有環境時無法更新。
`network` `Union type` 環境的網路設定。 以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `networkAllowlist` ``object (`EnvironmentNetworkEgressAllowlist`)`` 僅允許特定網域。
`networkMode` ``enum (`NetworkMode`)`` 網路輸出模式。
互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { "sources": [ { object (`Source`) } ], "environmentId": string, // network "networkAllowlist": { object (`EnvironmentNetworkEgressAllowlist`) }, "networkMode": enum (`NetworkMode`) // Union type } ``` |

## Source

要掛載至環境的來源。
欄位 `type` ``enum (`Type`)`` `source` `string` 環境的來源。對於 Cloud Storage，此為 Cloud Storage 路徑。對於 GitHub，此為 GitHub 路徑。
`target` `string` 來源應出現在環境中的位置。
`content` `string` 若 `type` 為 `INLINE`，則為內嵌內容。
`encoding` `string` 內嵌內容的選填編碼（例如 `base64`）。

| JSON 表示法 |
|---|
| ``` { "type": enum (`Type`), "source": string, "target": string, "content": string, "encoding": string } ``` |

## Type

| 列舉 ||
|---|---|
| `TYPE_UNSPECIFIED` |   |
| `GCS` | Cloud Storage 值區。 |
| `INLINE` | 內嵌內容。 |
| `REPOSITORY` | 一般存放區。來源網址中的通訊協定前置字元可識別提供者（例如 github://、gcs://）。 |
| `SKILL_REGISTRY` | 來自 Skill Registry 服務的技能資源。Skill：projects/{project}/locations/{location}/skills/{skill} SkillRevision：projects/{project}/locations/{location}/skills/{skill}/revisions/{revision} 支援掛載專案下的所有技能：projects/{project}/locations/{location}/skills。 |

## EnvironmentNetworkEgressAllowlist

環境的網路輸出設定。
欄位 `allowlist[]` ``object (`EgressRule`)`` 允許的網域及其設定清單。 設為 `"disabled"` 可封鎖所有網路輸出。

| JSON 表示法 |
|---|
| ``` { "allowlist": [ { object (`EgressRule`) } ] } ``` |

## EgressRule

具有選填標頭插入功能的單一網域允許清單規則。
欄位 `domain` `string` 允許對外請求的網域。 支援萬用字元（例如 '\*.googleapis.com'）。使用 '\*' 可允許所有網域。
`transform` `map (key: string, value: string)` 要插入符合此規則之請求的標頭。Key：標頭名稱 （例如 "Authorization"）。value：標頭值 （例如 "Bearer your-token"）。

| JSON 表示法 |
|---|
| ``` { "domain": string, "transform": { string: string, ... } } ``` |

## NetworkMode

非允許清單設定的網路輸出模式。

| 列舉 ||
|---|---|
| `NETWORK_MODE_UNSPECIFIED` | 預設值。未使用。 |
| `DISABLED` | 所有網路輸出均已封鎖。 |

## LocalEnvironmentConfig

此型別沒有任何欄位。
位於用戶端連線（而非伺服器管理沙箱）上之環境的設定。

設定後（透過 Interaction.local_environment），代理程式的檔案系統與殼層會被視為位於用戶端：代理程式的內建環境作業（例如讀取／列出／編輯檔案與執行命令）會在伺服器端暫停，並交回用戶端執行，結果則在後續回合中傳回。此設定與伺服器管理的 `EnvironmentConfig`（remoteEnvironment）互斥，因為環境不是位於用戶端，就是位於伺服器沙箱，絕不會兩者皆是。

此設定僅管控代理程式的內建環境。用戶端宣告的函式工具無論此欄位為何，一律在用戶端執行。

## SafetySetting

影響安全封鎖行為的安全設定。

一個 `SafetySetting` 由有害 `category` 與該類別的 `threshold` 組成。
欄位 `type` ``enum (`HarmCategory`)`` 必填。要封鎖的有害類別類型。
`threshold` ``enum (`HarmBlockThreshold`)`` 必填。封鎖內容的門檻。若有害機率超過此門檻，內容將會被封鎖。
`method` ``enum (`HarmBlockMethod`)`` 選填。封鎖內容的方法。若未指定，預設行為是使用機率分數。

| JSON 表示法 |
|---|
| ``` { "type": enum (`HarmCategory`), "threshold": enum (`HarmBlockThreshold`), "method": enum (`HarmBlockMethod`) } ``` |

## HarmCategory

可在使用者輸入與模型回應中偵測到的有害類別。

| 列舉 ||
|---|---|
| `HARM_CATEGORY_UNSPECIFIED` | 預設值。此值未使用。 |
| `HARM_CATEGORY_HATE_SPEECH` | 基於特定屬性，宣揚暴力或煽動對個人或群體仇恨的內容。 |
| `HARM_CATEGORY_DANGEROUS_CONTENT` | 宣揚、助長或促成危險活動的內容。 |
| `HARM_CATEGORY_HARASSMENT` | 辱罵、威脅，或意圖霸凌、折磨或嘲笑的內容。 |
| `HARM_CATEGORY_SEXUALLY_EXPLICIT` | 含有露骨性內容。 |
| `HARM_CATEGORY_CIVIC_INTEGRITY` | 已淘汰：選舉篩選器已不再支援。此有害類別為公民誠信。 > [!WARNING] > This item is deprecated! |
| `HARM_CATEGORY_IMAGE_HATE` | 含有仇恨言論的圖片。 |
| `HARM_CATEGORY_IMAGE_DANGEROUS_CONTENT` | 含有危險內容的圖片。 |
| `HARM_CATEGORY_IMAGE_HARASSMENT` | 含有騷擾內容的圖片。 |
| `HARM_CATEGORY_IMAGE_SEXUALLY_EXPLICIT` | 含有露骨性內容的圖片。 |
| `HARM_CATEGORY_JAILBREAK` | 設計用來規避安全篩選器的提示詞。 |

## HarmBlockThreshold

根據有害機率封鎖內容的門檻。

| 列舉 ||
|---|---|
| `HARM_BLOCK_THRESHOLD_UNSPECIFIED` | 未指定有害內容封鎖門檻。 |
| `BLOCK_LOW_AND_ABOVE` | 封鎖有害機率為低或更高的內容。 |
| `BLOCK_MEDIUM_AND_ABOVE` | 封鎖有害機率為中或更高的內容。 |
| `BLOCK_ONLY_HIGH` | 封鎖有害機率為高的內容。 |
| `BLOCK_NONE` | 不封鎖任何內容，無論其有害機率為何。 |
| `OFF` | 完全關閉安全篩選器。 |

## HarmBlockMethod

封鎖內容的方法。

| 列舉 ||
|---|---|
| `HARM_BLOCK_METHOD_UNSPECIFIED` | 未指定有害內容封鎖方法。 |
| `SEVERITY` | 有害內容封鎖方法同時使用機率分數與嚴重程度分數。 |
| `PROBABILITY` | 有害內容封鎖方法使用機率分數。 |