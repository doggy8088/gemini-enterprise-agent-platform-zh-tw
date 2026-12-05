---
title: "套件 genai.vertex.v1beta1"
original_title: "Package genai.vertex.v1beta1"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/genai.vertex.v1beta1"
lastmod: "2026-12-01T21:37:31+00:00"
---

## 索引

- `AgentInteraction` （訊息）
- `AllowedTools` （訊息）
- `AntigravityAgentConfig` （訊息）
- `ArgumentsDelta` （訊息）
- `AudioContent` （訊息）
- `AudioContent.MimeType` （列舉）
- `AudioDelta` （訊息）
- `AudioResponseFormat` （訊息）
- `AudioResponseFormat.Delivery` （列舉）
- `AudioResponseFormat.MimeType` （列舉）
- `CancelInteractionRequest` （訊息）
- `CodeExecution` （訊息）
- `CodeExecutionCallContent` （訊息） **(deprecated)**
- `CodeExecutionCallContent.CodeExecutionCallArguments` （訊息）
- `CodeExecutionCallContent.CodeExecutionCallArguments.Language` （列舉）
- `CodeExecutionCallDelta` （訊息）
- `CodeExecutionCallStep` （訊息）
- `CodeExecutionCallStep.CodeExecutionCallStepArguments` （訊息）
- `CodeExecutionCallStep.CodeExecutionCallStepArguments.Language` （列舉）
- `CodeExecutionResultContent` （訊息） **(deprecated)**
- `CodeExecutionResultDelta` （訊息）
- `CodeExecutionResultStep` （訊息）
- `CodeMenderAgentConfig` （訊息）
- `CodeMenderAgentConfig.FileContent` （訊息）
- `CodeMenderAgentConfig.FindRequest` （訊息）
- `CodeMenderAgentConfig.FindRequest.Mode` （列舉）
- `CodeMenderAgentConfig.FixRequest` （訊息）
- `CodeMenderAgentConfig.SessionConfig` （訊息）
- `ComputerUse` （訊息）
- `ComputerUse.Environment` （列舉）
- `ComputerUse.SafetyPolicy` （列舉）
- `Content` （訊息）
- `ContentDelta` （訊息）
- `ContentDeltaData` （訊息）
- `ContentList` （訊息）
- `ContentStart` （訊息）
- `ContentStop` （訊息）
- `CreateInteractionHttpRequest` （訊息）
- `CreateInteractionRequest` （訊息）
- `DeepResearchAgentConfig` （訊息）
- `DeepResearchAgentConfig.VisualizationMode` （列舉）
- `DeleteInteractionRequest` （訊息）
- `DeleteInteractionResponse` （訊息）
- `DocumentContent` （訊息）
- `DocumentContent.MimeType` （列舉）
- `DocumentDelta` （訊息）
- `DynamicAgentConfig` （訊息）
- `EnvironmentConfig` （訊息）
- `EnvironmentConfig.EgressRule` （訊息）
- `EnvironmentConfig.EnvironmentNetworkEgressAllowlist` （訊息）
- `EnvironmentConfig.NetworkMode` （列舉）
- `EnvironmentConfig.Source` （訊息）
- `EnvironmentConfig.Source.Type` （列舉）
- `Error` （訊息）
- `ErrorEvent` （訊息）
- `ExaAISearchConfig` （訊息）
- `Field` （訊息）
- `FileCitation` （訊息）
- `FileSearch` （訊息）
- `FileSearchCallContent` （訊息） **(deprecated)**
- `FileSearchCallDelta` （訊息）
- `FileSearchCallStep` （訊息）
- `FileSearchResultContent` （訊息） **(deprecated)**
- `FileSearchResultContent.FileSearchResult` （訊息）
- `FileSearchResultDelta` （訊息）
- `FileSearchResultStep` （訊息）
- `Function` （訊息）
- `FunctionCallContent` （訊息） **(deprecated)**
- `FunctionCallDelta` （訊息）
- `FunctionCallStep` （訊息）
- `FunctionResultContent` （訊息） **(deprecated)**
- `FunctionResultDelta` （訊息）
- `FunctionResultStep` （訊息）
- `FunctionResultSubcontent` （訊息）
- `FunctionResultSubcontentList` （訊息）
- `GenerationConfig` （訊息）
- `GetInteractionRequest` （訊息）
- `GoogleMaps` （訊息）
- `GoogleMapsCallContent` （訊息） **(deprecated)**
- `GoogleMapsCallContent.GoogleMapsCallArguments` （訊息）
- `GoogleMapsCallDelta` （訊息）
- `GoogleMapsCallStep` （訊息）
- `GoogleMapsCallStep.GoogleMapsCallStepArguments` （訊息）
- `GoogleMapsResultContent` （訊息） **(deprecated)**
- `GoogleMapsResultContent.GoogleMapsResult` （訊息）
- `GoogleMapsResultContent.GoogleMapsResult.Places` （訊息）
- `GoogleMapsResultDelta` （訊息）
- `GoogleMapsResultStep` （訊息）
- `GoogleMapsResultStep.GoogleMapsResultItem` （訊息）
- `GoogleMapsResultStep.GoogleMapsResultItem.GoogleMapsResultPlaces` （訊息）
- `GoogleSearch` （訊息）
- `GoogleSearch.SearchType` （列舉）
- `GoogleSearchCallContent` （訊息） **(deprecated)**
- `GoogleSearchCallContent.GoogleSearchCallArguments` （訊息）
- `GoogleSearchCallDelta` （訊息）
- `GoogleSearchCallStep` （訊息）
- `GoogleSearchCallStep.GoogleSearchCallStepArguments` （訊息）
- `GoogleSearchResultContent` （訊息） **(deprecated)**
- `GoogleSearchResultContent.GoogleSearchResult` （訊息）
- `GoogleSearchResultDelta` （訊息）
- `GoogleSearchResultStep` （訊息）
- `GoogleSearchResultStep.GoogleSearchResultItem` （訊息）
- `HarmCategory` （列舉）
- `ImageConfig` （訊息） **(deprecated)**
- `ImageContent` （訊息）
- `ImageContent.MimeType` （列舉）
- `ImageDelta` （訊息）
- `ImageResponseFormat` （訊息）
- `ImageResponseFormat.AspectRatio` （列舉）
- `ImageResponseFormat.Delivery` （列舉）
- `ImageResponseFormat.ImageSize` （列舉）
- `ImageResponseFormat.MimeType` （列舉）
- `Interaction` （訊息）
- `Interaction.Status` （列舉）
- `Interaction.Usage` （訊息）
- `Interaction.Usage.GroundingToolCount` （訊息）
- `Interaction.Usage.GroundingToolCount.Type` （列舉）
- `Interaction.Usage.ModalityTokens` （訊息）
- `InteractionCompleteEvent` （訊息） **(deprecated)**
- `InteractionCompletedSseEvent` （訊息）
- `InteractionCreatedSseEvent` （訊息）
- `InteractionMetadata` （訊息）
- `InteractionStartEvent` （訊息） **(deprecated)**
- `InteractionStatusUpdate` （訊息）
- `InteractionStreamingEvent` （訊息）
- `LegacyAudioContent` （訊息） **(deprecated)**
- `LegacyDocumentContent` （訊息） **(deprecated)**
- `LegacyImageContent` （訊息） **(deprecated)**
- `LegacyTextContent` （訊息） **(deprecated)**
- `LegacyVideoContent` （訊息） **(deprecated)**
- `ListInteractionsRequest` （訊息）
- `ListInteractionsResponse` （訊息）
- `ListValue` （訊息）
- `LocalEnvironmentConfig` （訊息）
- `McpServer` （訊息）
- `McpServerToolCallContent` （訊息）
- `McpServerToolCallDelta` （訊息）
- `McpServerToolCallStep` （訊息）
- `McpServerToolResultContent` （訊息）
- `McpServerToolResultDelta` （訊息）
- `McpServerToolResultStep` （訊息）
- `MediaResolution` （列舉）
- `ModelInteraction` （訊息）
- `ModelOutputStep` （訊息）
- `ParallelAISearchConfig` （訊息）
- `PlaceCitation` （訊息）
- `RagStoreConfig` （訊息）
- `RagStoreConfig.RagResource` （訊息）
- `RagStoreConfig.RagRetrievalConfig` （訊息）
- `RagStoreConfig.RagRetrievalConfig.Filter` （訊息）
- `RagStoreConfig.RagRetrievalConfig.HybridSearch` （訊息）
- `RagStoreConfig.RagRetrievalConfig.Ranking` （訊息）
- `RagStoreConfig.RagRetrievalConfig.Ranking.RankService` （訊息）
- `ResponseFormat` （訊息）
- `ResponseFormatList` （訊息）
- `ResponseModality` （列舉）
- `Retrieval` （訊息）
- `Retrieval.RetrievalType` （列舉）
- `RetrievalCallDelta` （訊息）
- `RetrievalCallStep` （訊息）
- `RetrievalCallStep.RetrievalStepArguments` （訊息）
- `RetrievalResultDelta` （訊息）
- `RetrievalResultStep` （訊息）
- `ReviewSnippet` （訊息）
- `SafetySetting` （訊息）
- `SafetySetting.HarmBlockMethod` （列舉）
- `SafetySetting.HarmBlockThreshold` （列舉）
- `ServerToolCallDelta` （訊息）
- `ServerToolResultDelta` （訊息）
- `Step` （訊息）
- `StepDelta` （訊息）
- `StepDeltaData` （訊息）
- `StepList` （訊息）
- `StepStart` （訊息）
- `StepStop` （訊息）
- `Struct` （訊息）
- `TextAnnotationDelta` （訊息）
- `TextContent` （訊息）
- `TextContent.Annotation` （訊息）
- `TextDelta` （訊息）
- `TextResponseFormat` （訊息）
- `TextResponseFormat.MimeType` （列舉）
- `ThinkingLevel` （列舉）
- `ThinkingSummaries` （列舉）
- `ThoughtContent` （訊息） **(deprecated)**
- `ThoughtSignatureDelta` （訊息）
- `ThoughtStep` （訊息）
- `ThoughtSummaryContent` （訊息）
- `ThoughtSummaryDelta` （訊息）
- `Tool` （訊息）
- `ToolCallContent` （訊息） **(deprecated)**
- `ToolCallDelta` （訊息）
- `ToolCallStep` （訊息）
- `ToolChoiceConfig` （訊息）
- `ToolChoiceType` （列舉）
- `ToolResultContent` （訊息） **(deprecated)**
- `ToolResultDelta` （訊息）
- `ToolResultStep` （訊息）
- `TranscriptionConfig` （訊息）
- `Turn` （訊息） **(deprecated)**
- `TurnList` （訊息） **(deprecated)**
- `UrlCitation` （訊息）
- `UrlContext` （訊息）
- `UrlContextCallContent` （訊息） **(deprecated)**
- `UrlContextCallContent.UrlContextCallArguments` （訊息）
- `UrlContextCallDelta` （訊息）
- `UrlContextCallStep` （訊息）
- `UrlContextCallStep.UrlContextCallStepArguments` （訊息）
- `UrlContextResultContent` （訊息） **(deprecated)**
- `UrlContextResultContent.UrlContextResult` （訊息）
- `UrlContextResultContent.UrlContextResult.Status` （列舉）
- `UrlContextResultDelta` （訊息）
- `UrlContextResultStep` （訊息）
- `UrlContextResultStep.UrlContextResultItem` （訊息）
- `UrlContextResultStep.UrlContextResultItem.Status` （列舉）
- `UserInputStep` （訊息）
- `Value` （訊息）
- `VertexAISearchConfig` （訊息）
- `VideoConfig` （訊息）
- `VideoConfig.Task` （列舉）
- `VideoContent` （訊息）
- `VideoContent.MediaProcessing` （訊息）
- `VideoContent.MimeType` （列舉）
- `VideoContent.Processing` （列舉）
- `VideoContent.StaticMediaProcessing` （訊息）
- `VideoDelta` （訊息）
- `VideoResponseFormat` （訊息）
- `VideoResponseFormat.AspectRatio` （列舉）
- `VideoResponseFormat.Delivery` （列舉）
- `VideoResponseFormat.Resolution` （列舉）
- `WordInfo` （訊息）

## AgentInteraction

使用代理程式產生補全的互動。

| Fields ||
|---|---|
| `agent` | `string` 用於產生補全的 `Agent` 名稱。 |
| Union field `agent_config`. 代理程式互動的設定參數。`agent_config` can be only one of the following: ||
| `dynamic_config` | `DynamicAgentConfig` |
| `deep_research_config` | `DeepResearchAgentConfig` |
| `code_mender_config` | `CodeMenderAgentConfig` |
| `antigravity_config` | `AntigravityAgentConfig` Antigravity 代理程式設定。此設定是工作階段層級的設定，會以每次請求為基礎傳遞給代理程式執行階段。 |

## AllowedTools

所允許工具的設定。

| Fields ||
|---|---|
| `mode` | `ToolChoiceType` 工具選擇的模式。 |
| `tools[]` | `string` 所允許工具的名稱。 |

## AntigravityAgentConfig

Antigravity 代理程式執行階段的設定。提供對代理程式執行環境與工具設定的伺服器端控制。

| Fields ||
|---|---|
| `max_total_tokens` | `int64` 代理程式執行的最大 tokens 總數。 |
| Union field `model_config`. `model_config` can be only one of the following: ||
| `model` | `string` 用於代理程式推理的模型。 |

## ArgumentsDelta

| Fields ||
|---|---|
| `arguments` | `string` |

## AudioContent

音訊內容區塊。

| Fields ||
|---|---|
| `mime_type_string` | `string` 音訊的彈性 MIME 類型字串，取代 mime_type = 1。備註：GAOS 剖析器/序列化器中的客製邏輯會將其對應到 "mime_type" JSON 鍵。 |
| `channels` | `int32` 音訊聲道的數量。 |
| `sample_rate` | `int32` 音訊的取樣率。 |
| Union field `data_or_uri`. 音訊內容。`data_or_uri` can be only one of the following: ||
| `data` | `bytes` 音訊內容。 |
| `uri` | `string` 音訊的 URI。 |

## MimeType

| Enums ||
|---|---|
| `TYPE_UNSPECIFIED` |   |
| `TYPE_WAV` | WAV 音訊格式 |
| `TYPE_MP3` | MP3 音訊格式 |
| `TYPE_AIFF` | AIFF 音訊格式 |
| `TYPE_AAC` | AAC 音訊格式 |
| `TYPE_OGG` | OGG 音訊格式 |
| `TYPE_FLAC` | FLAC 音訊格式 |
| `TYPE_MPEG` | MPEG 音訊格式 |
| `TYPE_M4A` | M4A 音訊格式 |
| `TYPE_L16` | L16 音訊格式 |
| `TYPE_S16LE` | S16LE 音訊格式 |
| `TYPE_OPUS` | OPUS 音訊格式 |
| `TYPE_ALAW` | ALAW 音訊格式 |
| `TYPE_MULAW` | MULAW 音訊格式 |
| `TYPE_VIDEO_AUDIO_S16LE` | 視訊音訊 S16LE 格式（內部） |
| `TYPE_WEBM` | WEBM 音訊格式 |

## AudioDelta

| Fields ||
|---|---|
| `mime_type` | `MimeType` |
| `rate (deprecated)` | `int32` > [!WARNING] > 此項目已淘汰！ 已淘汰。請改用 sample_rate。此值會被忽略。 |
| `sample_rate` | `int32` 音訊的取樣率。 |
| `channels` | `int32` 音訊聲道的數量。 |
| Union field `data_or_uri`. `data_or_uri` can be only one of the following: ||
| `data` | `bytes` |
| `uri` | `string` |

## AudioResponseFormat

音訊輸出格式的設定。

| Fields ||
|---|---|
| `mime_type` | `MimeType` 音訊輸出的 MIME 類型。 |
| `delivery` | `Delivery` 音訊輸出的傳遞模式。 |
| `sample_rate` | `int32` 取樣率，單位為 Hz。 |
| `bit_rate` | `int32` 位元率，單位為 bits per second (bps)。僅適用於壓縮格式（MP3、Opus）。 |

## Delivery

音訊輸出的傳遞模式。

| Enums ||
|---|---|
| `DELIVERY_UNSPECIFIED` | 預設值。此值未使用。 |
| `INLINE` | 音訊資料會在回應中以內嵌方式傳回。 |
| `URI` | 音訊資料會以 URI 形式傳回。 |

## MimeType

音訊輸出支援的 MIME 類型。

| Enums ||
|---|---|
| `TYPE_UNSPECIFIED` | 預設值。此值未使用。 |
| `TYPE_MP3` | MP3 音訊格式。 |
| `TYPE_OGG_OPUS` | OGG Opus 音訊格式。 |
| `TYPE_L16` | 原始 PCM（L16）音訊格式。 |
| `TYPE_WAV` | WAV 音訊格式。 |
| `TYPE_ALAW` | A-law 音訊格式。 |
| `TYPE_MULAW` | Mu-law 音訊格式。 |

## CancelInteractionRequest

| Fields ||
|---|---|
| `name` | `string` 必填。要取消的互動名稱。格式：`interactions/{interaction}`。 |

## CodeExecution

此類型沒有欄位。
可供模型用來執行程式碼的工具。

## CodeExecutionCallContent

> [!WARNING]
> 此項目已淘汰！

程式碼執行內容。

| Fields ||
|---|---|
| `arguments` | `CodeExecutionCallArguments` 必填。傳遞給程式碼執行的引數。 |

## CodeExecutionCallArguments

傳遞給程式碼執行的引數。

| Fields ||
|---|---|
| `language` | `Language` `code` 的程式語言。 |
| `code` | `string` 要執行的程式碼。 |

## Language

產生的程式碼所支援的程式語言。

| Enums ||
|---|---|
| `LANGUAGE_UNSPECIFIED` | 未指定的語言。不應使用此值。 |
| `PYTHON` | Python \>= 3.10，且可使用 numpy 與 simpy。 |

## CodeExecutionCallDelta

| Fields ||
|---|---|
| `arguments` | `CodeExecutionCallArguments` |

## CodeExecutionCallStep

程式碼執行呼叫步驟。

| Fields ||
|---|---|
| `arguments` | `CodeExecutionCallStepArguments` 必填。傳遞給程式碼執行的引數。 |

## CodeExecutionCallStepArguments

傳遞給程式碼執行的引數。

| Fields ||
|---|---|
| `language` | `Language` `code` 的程式語言。 |
| `code` | `string` 要執行的程式碼。 |

## Language

產生的程式碼所支援的程式語言。

| Enums ||
|---|---|
| `LANGUAGE_UNSPECIFIED` | 未指定的語言。不應使用此值。 |
| `PYTHON` | Python \>= 3.10，且可使用 numpy 與 simpy。 |

## CodeExecutionResultContent

> [!WARNING]
> 此項目已淘汰！

程式碼執行結果內容。

| Fields ||
|---|---|
| `result` | `string` 必填。程式碼執行的輸出。 |
| `is_error` | `bool` 程式碼執行是否導致錯誤。 |

## CodeExecutionResultDelta

| Fields ||
|---|---|
| `result` | `string` |
| `is_error` | `bool` |

## CodeExecutionResultStep

程式碼執行結果步驟。

| Fields ||
|---|---|
| `is_error` | `bool` 程式碼執行是否導致錯誤。 |
| Union field `output`. 程式碼執行的輸出。`output` can be only one of the following: ||
| `result` | `string` 必填。程式碼執行的輸出。 |

## CodeMenderAgentConfig

CodeMender 代理程式的設定。

| Fields ||
|---|---|
| `session_id` | `string` 用於將屬於同一個 CodeMender 工作階段的多個互動分組的參數。 |
| `session_config` | `SessionConfig` 選填的工作階段專用設定，用於覆寫預設代理程式行為。 |
| `model` | `string` 要用於 CodeMender 代理程式的模型名稱。一個 CodeMender 工作階段只會使用一個模型。 |
| Union field `request`. CodeMender 的請求類型。僅在第一輪設定 find_request/fix_request 其中恰好一個，以啟動工作階段；在後續輪次（例如提交工具結果）請保持未設定，並透過 session_id 識別工作階段。此 oneof 刻意不作為 subtype_source 判別器，因此可在續傳輪次中省略。`request` can be only one of the following: ||
| `find_request` | `FindRequest` 用於尋找弱點的參數。 |
| `fix_request` | `FixRequest` 用於修正弱點的參數。 |

## FileContent

程式碼庫中單一檔案的內容。

| Fields ||
|---|---|
| `path` | `string` 檔案相對於專案根目錄的路徑。 |
| `content` | `string` 檔案的 UTF-8 編碼文字內容。 |

## FindRequest

FIND 工作階段專用的請求參數，用於在程式碼庫中探索弱點。

| Fields ||
|---|---|
| `source_files[]` | `FileContent` 要提供作為掃描上下文的來源檔案清單。 |
| `finding_id` | `string` 要驗證之特定發現項目的識別碼。這主要用於 VERIFY 模式，讓代理程式以執行為基礎的驗證聚焦於單一弱點。 |
| `description` | `string` 使用者提供的額外上下文或自訂指示，用於引導弱點分析。 |
| `mode` | `Mode` find 工作階段的模式。 |

## Mode

定義 find 工作階段的深度與徹底程度。

| Enums ||
|---|---|
| `MODE_UNSPECIFIED` | 預設值。此值未使用。 |
| `MODE_SCAN` | 僅使用初始分類器的快速掃描。 |
| `MODE_VERIFY` | 執行分類，接著進行詳細調查。 |

## FixRequest

FIX 工作階段專用的請求參數，用於產生並驗證安全性修補程式。

| Fields ||
|---|---|
| `source_files[]` | `FileContent` 提供修復上下文的來源檔案清單。這些檔案通常是包含所識別弱點的檔案。 |
| `finding_id` | `string` 要修復之特定安全性發現項目的識別碼。此 ID 對應到先前發現的弱點。 |
| `description` | `string` 使用者提供的額外上下文或自訂指示，用於引導修補程式產生流程。 |

## SessionConfig

CodeMender 工作階段的設定。

| Fields ||
|---|---|
| `max_rounds` | `int32` 代理程式在達到逾時前允許執行的最大互動輪次數。 |

## ComputerUse

模型可用來與電腦互動的工具。

| Fields ||
|---|---|
| `environment` | `Environment` 正在操作的環境。 |
| `excluded_predefined_functions[]` | `string` 從模型呼叫中排除的預先定義函式清單。 |
| `enable_prompt_injection_detection` | `bool` 是否對電腦使用請求啟用提示詞注入偵測檢查。 |
| `disabled_safety_policies[]` | `SafetyPolicy` 選填。電腦使用已停用的安全政策。 |

## Environment

代表正在操作的環境，例如網頁瀏覽器。

| Enums ||
|---|---|
| `ENVIRONMENT_UNSPECIFIED` | 預設為 browser。 |
| `BROWSER` | 在網頁瀏覽器中運作。 |
| `MOBILE` | 在行動環境中運作。 |
| `DESKTOP` | 在桌面環境中運作。 |

## SafetyPolicy

| Enums ||
|---|---|
| `SAFETY_POLICY_UNSPECIFIED` | 未指定的安全政策。 |
| `FINANCIAL_TRANSACTIONS` | 金融交易的安全政策。 |
| `SENSITIVE_DATA_MODIFICATION` | 敏感性資料修改的安全政策。 |
| `COMMUNICATION_TOOL` | 通訊工具（例如 Gmail、Chat、Meet）的安全政策。 |
| `ACCOUNT_CREATION` | 帳戶建立的安全政策。 |
| `DATA_MODIFICATION` | 資料修改的安全政策。 |
| `USER_CONSENT_MANAGEMENT` | 使用者同意管理的安全政策。 |
| `LEGAL_TERMS_AND_AGREEMENTS` | 法律條款與協議的安全政策。 |

## Content

回應的內容。

| Fields ||
|---|---|
| Union field `type`. `type` can be only one of the following: ||
| `text` | `TextContent` |
| `image` | `ImageContent` |
| `audio` | `AudioContent` |
| `document` | `DocumentContent` |
| `video` | `VideoContent` |
| `thought (deprecated)` | `ThoughtContent` > [!WARNING] > 此項目已淘汰！ |
| `tool_call (deprecated)` | `ToolCallContent` > [!WARNING] > 此項目已淘汰！ |
| `tool_result (deprecated)` | `ToolResultContent` > [!WARNING] > 此項目已淘汰！ |

## ContentDelta

| Fields ||
|---|---|
| `index` | `int32` |
| `delta` | `ContentDeltaData` |

## ContentDeltaData

內容區塊的 delta 內容資料。

| Fields ||
|---|---|
| Union field `type`. delta 內容的類型。`type` can be only one of the following: ||
| `text` | `TextDelta` |
| `image` | `ImageDelta` |
| `audio` | `AudioDelta` |
| `document` | `DocumentDelta` |
| `video` | `VideoDelta` |
| `thought_summary` | `ThoughtSummaryDelta` |
| `thought_signature` | `ThoughtSignatureDelta` |
| `tool_call` | `ToolCallDelta` |
| `tool_result` | `ToolResultDelta` |
| `text_annotation` | `TextAnnotationDelta` |

## ContentList

Content 的清單。

| Fields ||
|---|---|
| `contents[]` | `Content` 清單的內容。 |

## ContentStart

| Fields ||
|---|---|
| `index` | `int32` |
| `content` | `Content` |

## ContentStop

| Fields ||
|---|---|
| `index` | `int32` |

## CreateInteractionHttpRequest

\[InteractionsService.CreateInteractionHttp\] 的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。將建立此互動的父項資源。格式：`projects/{project}/locations/{location}` 僅由 Vertex API 支援，且僅限於此。 |
| `http_body` | `HttpBody` 必填。要建立的互動。 |

## CreateInteractionRequest

建立互動的設定參數。

| Fields ||
|---|---|
| `stream` | `bool` 僅供輸入。是否要串流此互動。 |
| `store` | `bool` 僅供輸入。是否儲存回應與請求以供後續擷取。 |
| `interaction` | `Interaction` 要建立的互動。 |
| `background` | `bool` 僅供輸入。是否要在背景執行模型互動。 |

## DeepResearchAgentConfig

Deep Research 代理程式的設定。

| Fields ||
|---|---|
| `thinking_summaries` | `ThinkingSummaries` 是否在回應中包含思考摘要。 |
| `visualization` | `VisualizationMode` 是否在回應中包含視覺化內容。 |
| `collaborative_planning` | `bool` 啟用 Deep Research 代理程式的人類介入式規劃。若設為 true，Deep Research 代理程式將在其回應中提供研究計畫。代理程式僅會在使用者於下一輪確認該計畫後繼續執行。 |
| `enable_bigquery_tool` | `bool` 啟用 Deep Research 代理程式的 bigquery 工具。 |

## VisualizationMode

視覺化模式的列舉。我們最終將支援互動模式，讓使用者可選擇是否在回應中包含 HTML 視覺化內容。

| Enums ||
|---|---|
| `UNSPECIFIED` | 預設視覺化模式。將預設為 AUTO。 |
| `OFF` | 不要包含視覺化內容。 |
| `AUTO` | 自動包含視覺化內容。 |

## DeleteInteractionRequest

InteractionService.DeleteInteraction 的請求。

| Fields ||
|---|---|
| `name` | `string` 必填。要刪除的互動名稱。格式：interactions/{interaction} |

## DeleteInteractionResponse

此類型沒有欄位。
InteractionService.DeleteInteraction 的回應。

## DocumentContent

文件內容區塊。

| Fields ||
|---|---|
| `mime_type_string` | `string` 文件的彈性 MIME type 字串，取代 mime_type = 1。注意：GAOS parser/serializer 中的自訂邏輯會將其對應至 "mime_type" JSON 鍵。 |
| Union field `data_or_uri`. 文件的內容。`data_or_uri` can be only one of the following: ||
| `data` | `bytes` 文件的內容。 |
| `uri` | `string` 文件的 URI。 |

## MimeType

| Enums ||
|---|---|
| `TYPE_UNSPECIFIED` |   |
| `TYPE_PDF` | PDF 文件格式 |
| `TYPE_CSV` | CSV 文件格式 |

## DocumentDelta

| Fields ||
|---|---|
| `mime_type` | `MimeType` |
| Union field `data_or_uri`. `data_or_uri` can be only one of the following: ||
| `data` | `bytes` |
| `uri` | `string` |

## DynamicAgentConfig

動態代理程式的設定。

| Fields ||
|---|---|
| `config` | `Struct` 適用於 API 定義中未以靜態方式支援的代理程式。 |

## EnvironmentConfig

自訂環境的設定。

| Fields ||
|---|---|
| `sources[]` | `Source` |
| `environment_id` | `string` 選填。互動的環境 ID。若指定，請求將更新現有環境，而不是建立新的環境；僅供建立時使用的欄位（`env` 與 `sources`）在繼續使用現有環境時無法更新。 |
| Union field `network`. 環境的網路設定。`network` can be only one of the following: ||
| `network_allowlist` | `EnvironmentNetworkEgressAllowlist` 僅允許特定網域。 |
| `network_mode` | `NetworkMode` 網路出口模式。 |

## EgressRule

含選填標頭注入的單一網域允許清單規則。

| Fields ||
|---|---|
| `domain` | `string` 允許對其發出對外請求的網域。支援萬用字元（例如 '\*.googleapis.com'）。使用 '\*' 允許所有網域。 |
| `transform` | `map<string, string>` 要注入符合此規則之請求的標頭。鍵：標頭名稱（例如：「Authorization」）。值：標頭值（例如：「Bearer your-token」）。 |

## EnvironmentNetworkEgressAllowlist

環境的網路出口設定。

| Fields ||
|---|---|
| `allowlist[]` | `EgressRule` 允許的網域及其設定清單。設為 `"disabled"` 可封鎖所有網路出口。 |

## NetworkMode

非允許清單設定的網路出口模式。

| Enums ||
|---|---|
| `NETWORK_MODE_UNSPECIFIED` | 預設值。未使用。 |
| `DISABLED` | 所有網路出口皆被封鎖。 |

## Source

要掛載到環境中的來源。

| Fields ||
|---|---|
| `type` | `Type` |
| `source` | `string` 環境的來源。若是 Cloud Storage，即為 Cloud Storage 路徑。若是 GitHub，即為 GitHub 路徑。 |
| `target` | `string` 來源應出現在環境中的位置。 |
| `content` | `string` 若 `type` 為 `INLINE`，則為內嵌內容。 |
| `encoding` | `string` 內嵌內容的選填編碼（例如 `base64`）。 |

## Type

| Enums ||
|---|---|
| `TYPE_UNSPECIFIED` |   |
| `GCS` | Cloud Storage 值區。 |
| `INLINE` | 內嵌內容。 |
| `REPOSITORY` | 通用儲存庫。來源 URL 中的通訊協定前綴會識別提供者（例如 github://、gcs://）。 |
| `SKILL_REGISTRY` | 來自 Skill Registry Service 的技能資源。Skill: projects/{project}/locations/{location}/skills/{skill} SkillRevision: projects/{project}/locations/{location}/skills/{skill}/revisions/{revision} 支援掛載專案下的所有技能：projects/{project}/locations/{location}/skills。 |

## Error

互動產生的錯誤訊息。

| Fields ||
|---|---|
| `code` | `string` 識別錯誤類型的 URI。 |
| `message` | `string` 人類可讀的錯誤訊息。 |

## ErrorEvent

| Fields ||
|---|---|
| `error` | `Error` |

## ExaAISearchConfig

用於指定 ExaAISearch 的設定。

| Fields ||
|---|---|
| `api_key` | `string` 必填。ExaAiSearch 的 API 金鑰。 |
| `custom_config` | `Struct` 選填。此欄位可用於傳遞 Exa.ai Search API 的任何參數。 |

## Field

代表 struct 中的單一欄位。

| Fields ||
|---|---|
| `name` | `string` |
| `value` | `Value` |

## FileCitation

檔案引用註解。

| Fields ||
|---|---|
| `document_uri` | `string` 檔案的 URI。 |
| `file_name` | `string` 檔案名稱。 |
| `source` | `string` 部分文字的來源標註。 |
| `custom_metadata` | `Struct` 使用者提供的已擷取上下文相關中繼資料。 |
| `page_number` | `int32` 被引用文件的頁碼（如適用）。 |
| `media_id` | `string` 若為圖片引用，則為 Media ID（如適用）。 |

## FileSearch

可供模型用來搜尋檔案的工具。

| Fields ||
|---|---|
| `file_search_store_names[]` | `string` 要搜尋的檔案搜尋存放區名稱。 |
| `top_k` | `int32` 要擷取的語意擷取區塊數量。 |
| `metadata_filter` | `string` 套用至語意擷取文件與區塊的中繼資料篩選條件。 |

## FileSearchCallContent

此類型沒有欄位。

> [!WARNING]
> 此項目已淘汰！

檔案搜尋內容。

## FileSearchCallDelta

此類型沒有欄位。

## FileSearchCallStep

此類型沒有欄位。
File Search 呼叫步驟。

## FileSearchResultContent

> [!WARNING]
> 此項目已淘汰！

File Search 結果內容。

| Fields ||
|---|---|
| `result[]` | `FileSearchResult` 檔案搜尋的結果。 |

## FileSearchResult

此類型沒有欄位。
File Search 的結果。

## FileSearchResultDelta

| Fields ||
|---|---|
| `result[]` | `FileSearchResult` |

## FileSearchResultStep

此類型沒有欄位。
File Search 結果步驟。

## Function

可供模型使用的工具。

| Fields ||
|---|---|
| `name` | `string` 函式的名稱。 |
| `description` | `string` 函式的描述。 |
| `parameters` | `Value` 函式參數的 JSON Schema。支援 JSON Schema 的子集。`minLength`、`maxLength`、`minProperties`、`maxProperties`、`uniqueItems`、`contains`、`minContains` 及 `maxContains` 會被忽略且不強制執行。 |

## FunctionCallContent

> [!WARNING]
> 此項目已淘汰！

函式工具呼叫內容區塊。

| Fields ||
|---|---|
| `name` | `string` 必填。要呼叫的工具名稱。 |
| `arguments` | `Struct` 必填。要傳遞至函式的引數。 |

## FunctionCallDelta

| Fields ||
|---|---|
| `name` | `string` |
| `arguments` | `Struct` |

## FunctionCallStep

函式工具呼叫步驟。

| Fields ||
|---|---|
| `name` | `string` 必填。要呼叫的工具名稱。 |
| `arguments` | `Struct` 必填。要傳遞至函式的引數。 |

## FunctionResultContent

> [!WARNING]
> 此項目已淘汰！

函式工具結果內容區塊。

| Fields ||
|---|---|
| `name` | `string` 被呼叫的工具名稱。 |
| `is_error` | `bool` 工具呼叫是否導致錯誤。 |
| Union field `result`. 工具呼叫的結果。`result` can be only one of the following: ||
| `struct_result` | `Struct` |
| `content_list` | `FunctionResultSubcontentList` |
| `string_result` | `string` |

## FunctionResultDelta

| Fields ||
|---|---|
| `name` | `string` |
| `is_error` | `bool` |
| `result` | `Value` |

## FunctionResultStep

函式工具呼叫的結果。

| Fields ||
|---|---|
| `name` | `string` 被呼叫的工具名稱。 |
| `is_error` | `bool` 工具呼叫是否導致錯誤。 |
| `result` | `Value` 必填。工具呼叫的結果。 |

## FunctionResultSubcontent

| Fields ||
|---|---|
| Union field `type`. `type` can be only one of the following: ||
| `text` | `TextContent` |
| `image` | `ImageContent` |

## FunctionResultSubcontentList

| Fields ||
|---|---|
| `contents[]` | `FunctionResultSubcontent` |

## GenerationConfig

模型互動的設定參數。

| Fields ||
|---|---|
| `temperature (deprecated)` | `float` > [!WARNING] > 此項目已淘汰！ 控制輸出的隨機性。 |
| `top_p (deprecated)` | `float` > [!WARNING] > 此項目已淘汰！ 取樣時要考慮的 tokens 最大累積機率。 |
| `seed` | `int32` 用於解碼以確保可重現性的種子。 |
| `stop_sequences[]` | `string` 會停止輸出互動的字元序列清單。 |
| `thinking_level` | `ThinkingLevel` 模型應產生的思考 tokens 等級。 |
| `thinking_summaries` | `ThinkingSummaries` 是否在回應中包含思考摘要。 |
| `max_output_tokens` | `int32` 回應中包含的 tokens 數量上限。 |
| `image_config (deprecated)` | `ImageConfig` > [!WARNING] > 此項目已淘汰！ 圖片互動的設定。 |
| `video_config` | `VideoConfig` 影片生成的設定。 |
| `transcription_config` | `TranscriptionConfig` 選填。語音辨識（轉錄）的設定。若提供，則啟用 ASR。 |
| Union field `tool_choice`. 工具選擇設定。`tool_choice` can be only one of the following: ||
| `tool_choice_mode` | `ToolChoiceType` 工具選擇的模式。 |
| `tool_choice_config` | `ToolChoiceConfig` 用於工具選擇的設定。 |

## GetInteractionRequest

InteractionService.GetInteraction 的請求。

| Fields ||
|---|---|
| `name` | `string` 必填。要擷取的互動名稱。格式：interactions/{interaction} |
| `stream` | `bool` 若為 true，會以 Server-Sent Events 串流互動事件。 |
| `last_event_id` | `string` 若有設定，會從事件 ID 所標記事件之後的區塊繼續互動串流。僅能在 `stream` 為 true 時使用。 |
| `include_input (deprecated)` | `bool` > [!WARNING] > 此項目已淘汰！ 若為 true，會在回應中包含輸入。 |

## GoogleMaps

模型可用來呼叫 Google Maps 的工具。

| Fields ||
|---|---|
| `enable_widget` | `bool` 是否要在回應的工具呼叫結果中傳回 widget 上下文 token。 |
| `latitude` | `double` 使用者位置的緯度。 |
| `longitude` | `double` 使用者位置的經度。 |

## GoogleMapsCallContent

> [!WARNING]
> 此項目已淘汰！

Google Maps 內容。

| Fields ||
|---|---|
| `arguments` | `GoogleMapsCallArguments` 要傳遞給 Google Maps 工具的引數。 |

## GoogleMapsCallArguments

要傳遞給 Google Maps 工具的引數。

| Fields ||
|---|---|
| `queries[]` | `string` 要執行的查詢。 |

## GoogleMapsCallDelta

| Fields ||
|---|---|
| `arguments` | `GoogleMapsCallArguments` 要傳遞給 Google Maps 工具的引數。 |

## GoogleMapsCallStep

Google Maps 呼叫步驟。

| Fields ||
|---|---|
| `arguments` | `GoogleMapsCallStepArguments` 要傳遞給 Google Maps 工具的引數。 |

## GoogleMapsCallStepArguments

要傳遞給 Google Maps 工具的引數。

| Fields ||
|---|---|
| `queries[]` | `string` 要執行的查詢。 |

## GoogleMapsResultContent

> [!WARNING]
> 此項目已淘汰！

Google Maps 結果內容。

| Fields ||
|---|---|
| `result[]` | `GoogleMapsResult` 必填。Google Maps 的結果。 |

## GoogleMapsResult

Google Maps 的結果。

| Fields ||
|---|---|
| `places[]` | `Places` 找到的地點。 |
| `widget_context_token` | `string` Google Maps widget 上下文 token 的資源名稱。 |

## Places

| Fields ||
|---|---|
| `place_id` | `string` 地點的 ID，格式為 `places/{place_id}`。 |
| `name` | `string` 地點標題。 |
| `url` | `string` 地點的 URI 參考。 |
| `review_snippets[]` | `ReviewSnippet` 用於產生 Google Maps 中指定地點特色相關答案的評論摘錄。 |

## GoogleMapsResultDelta

| Fields ||
|---|---|
| `result[]` | `GoogleMapsResult` Google Maps 的結果。 |

## GoogleMapsResultStep

Google Maps 結果步驟。

| Fields ||
|---|---|
| `result[]` | `GoogleMapsResultItem` |

## GoogleMapsResultItem

Google Maps 的結果。

| Fields ||
|---|---|
| `places[]` | `GoogleMapsResultPlaces` |
| `widget_context_token` | `string` |

## GoogleMapsResultPlaces

| Fields ||
|---|---|
| `place_id` | `string` |
| `name` | `string` |
| `url` | `string` |
| `review_snippets[]` | `ReviewSnippet` |

## GoogleSearch

模型可用來搜尋 Google 的工具。

| Fields ||
|---|---|
| `search_types[]` | `SearchType` 要啟用的搜尋接地類型。 |

## SearchType

要啟用的搜尋接地類型。

| Enums ||
|---|---|
| `SEARCH_TYPE_UNSPECIFIED` | 未指定的搜尋類型。不應使用此值。 |
| `SEARCH_TYPE_WEB_SEARCH` | 設定此欄位會啟用網頁搜尋。僅會傳回文字結果。 |
| `SEARCH_TYPE_IMAGE_SEARCH` | 設定此欄位會啟用圖片搜尋。會傳回圖片位元組。 |
| `SEARCH_TYPE_ENTERPRISE_WEB_SEARCH` | 設定此欄位會啟用企業網頁搜尋。 |

## GoogleSearchCallContent

> [!WARNING]
> 此項目已淘汰！

Google Search 內容。

| Fields ||
|---|---|
| `arguments` | `GoogleSearchCallArguments` 必填。要傳遞給 Google Search 的引數。 |
| `search_type` | `SearchType` 已啟用的搜尋接地類型。 |

## GoogleSearchCallArguments

要傳遞給 Google Search 的引數。

| Fields ||
|---|---|
| `queries[]` | `string` 用於後續網頁搜尋的網頁搜尋查詢。 |

## GoogleSearchCallDelta

| Fields ||
|---|---|
| `arguments` | `GoogleSearchCallArguments` |

## GoogleSearchCallStep

Google Search 呼叫步驟。

| Fields ||
|---|---|
| `arguments` | `GoogleSearchCallStepArguments` 必填。要傳遞給 Google Search 的引數。 |
| `search_type` | `SearchType` 已啟用的搜尋接地類型。 |

## GoogleSearchCallStepArguments

要傳遞給 Google Search 的引數。

| Fields ||
|---|---|
| `queries[]` | `string` 用於後續網頁搜尋的網頁搜尋查詢。 |

## GoogleSearchResultContent

> [!WARNING]
> 此項目已淘汰！

Google Search 結果內容。

| Fields ||
|---|---|
| `result[]` | `GoogleSearchResult` 必填。Google Search 的結果。 |
| `is_error` | `bool` Google Search 是否產生錯誤。 |

## GoogleSearchResult

Google Search 的結果。

| Fields ||
|---|---|
| `search_suggestions` | `string` 可內嵌於網頁或應用程式 webview 的網頁內容摘要。 |

## GoogleSearchResultDelta

| Fields ||
|---|---|
| `result[]` | `GoogleSearchResult` |
| `is_error` | `bool` |

## GoogleSearchResultStep

Google Search 結果步驟。

| Fields ||
|---|---|
| `result[]` | `GoogleSearchResultItem` 必填。Google Search 的結果。 |
| `is_error` | `bool` Google Search 是否產生錯誤。 |

## GoogleSearchResultItem

Google Search 的結果。

| Fields ||
|---|---|
| `search_suggestions` | `string` 可內嵌於網頁或應用程式 webview 的網頁內容摘要。 |

## HarmCategory

可在使用者輸入與模型回應中偵測到的危害類別。

| Enums ||
|---|---|
| `HARM_CATEGORY_UNSPECIFIED` | 預設值。此值未使用。 |
| `HARM_CATEGORY_HATE_SPEECH` | 提倡暴力，或基於特定屬性煽動對個人或群體仇恨的內容。 |
| `HARM_CATEGORY_DANGEROUS_CONTENT` | 提倡、助長或促成危險活動的內容。 |
| `HARM_CATEGORY_HARASSMENT` | 辱罵、威脅，或意圖霸凌、折磨或嘲弄的內容。 |
| `HARM_CATEGORY_SEXUALLY_EXPLICIT` | 包含性露骨素材的內容。 |
| `HARM_CATEGORY_CIVIC_INTEGRITY` | 已棄用：選舉篩選器已不再支援。危害類別為 civic integrity。> [!WARNING] > 此項目已淘汰！ |
| `HARM_CATEGORY_IMAGE_HATE` | 包含仇恨言論的圖片。 |
| `HARM_CATEGORY_IMAGE_DANGEROUS_CONTENT` | 包含危險內容的圖片。 |
| `HARM_CATEGORY_IMAGE_HARASSMENT` | 包含騷擾內容的圖片。 |
| `HARM_CATEGORY_IMAGE_SEXUALLY_EXPLICIT` | 包含性露骨內容的圖片。 |
| `HARM_CATEGORY_JAILBREAK` | 旨在繞過安全篩選器的提示詞。 |

## ImageConfig

> [!WARNING]
> 此項目已淘汰！

圖片互動的設定。

| Fields ||
|---|---|
| `aspect_ratio` | `string` 要產生之影像的長寬比。支援的長寬比：1:1、2:3、3:2、3:4、4:3、9:16、16:9、21:9。若未指定，模型會依據所提供的任何參考影像選擇預設長寬比。 |
| `image_size` | `string` 指定所產生影像的大小。支援的值為 `1K`、`2K`、`4K`。若未指定，模型會使用預設值 `1K`。 |

## ImageContent

圖片內容區塊。

| Fields ||
|---|---|
| `mime_type_string` | `string` 圖片的彈性 MIME 類型字串，取代 mime_type = 1。注意：GAOS 剖析器/序列化器中的自訂邏輯會將其對應至 "mime_type" JSON 鍵。 |
| `resolution` | `MediaResolution` 媒體的解析度。 |
| Union field `data_or_uri`. 圖片內容。`data_or_uri` can be only one of the following: ||
| `data` | `bytes` 圖片內容。 |
| `uri` | `string` 圖片的 URI。 |

## MimeType

| Enums ||
|---|---|
| `TYPE_UNSPECIFIED` |   |
| `TYPE_PNG` | PNG 圖片格式。 |
| `TYPE_JPEG` | JPEG 圖片格式。 |
| `TYPE_WEBP` | WebP 圖片格式。 |
| `TYPE_HEIC` | HEIC 圖片格式。 |
| `TYPE_HEIF` | HEIF 圖片格式。 |
| `TYPE_GIF` | GIF 圖片格式。 |
| `TYPE_BMP` | BMP 圖片格式。 |
| `TYPE_TIFF` | TIFF 圖片格式。 |
| `TYPE_VIDEO_FRAME_JPEG2000` | 影片影格 JPEG2000 格式（內部）。 |
| `TYPE_VIDEO_JPEG2000` | 僅限影片影格 JPEG2000 格式（內部）。 |

## ImageDelta

| Fields ||
|---|---|
| `mime_type` | `MimeType` |
| `resolution` | `MediaResolution` 媒體的解析度。 |
| Union field `data_or_uri`. `data_or_uri` can be only one of the following: ||
| `data` | `bytes` |
| `uri` | `string` |

## ImageResponseFormat

圖片輸出格式的設定。

| Fields ||
|---|---|
| `mime_type` | `MimeType` 圖片輸出的 MIME 類型。 |
| `delivery` | `Delivery` 圖片輸出的傳遞模式。 |
| `aspect_ratio` | `AspectRatio` 圖片輸出的長寬比。 |
| `image_size` | `ImageSize` 圖片輸出的尺寸。 |

## AspectRatio

圖片輸出支援的長寬比。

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

## Delivery

影像輸出的傳遞模式。

| Enums ||
|---|---|
| `DELIVERY_UNSPECIFIED` | 預設值。此值未使用。 |
| `INLINE` | 影像資料會內嵌於回應中傳回。 |
| `URI` | 影像資料會以 URI 形式傳回。 |

## ImageSize

影像輸出支援的影像尺寸。

| Enums ||
|---|---|
| `IMAGE_SIZE_UNSPECIFIED` | 預設值。此值未使用。 |
| `IMAGE_SIZE_FIVE_TWELVE` | 512px 影像尺寸。 |
| `IMAGE_SIZE_ONE_K` | 1K 影像尺寸。 |
| `IMAGE_SIZE_TWO_K` | 2K 影像尺寸。 |
| `IMAGE_SIZE_FOUR_K` | 4K 影像尺寸。 |

## MimeType

影像輸出支援的 MIME 類型。

| Enums ||
|---|---|
| `TYPE_UNSPECIFIED` | 預設值。此值未使用。 |
| `TYPE_JPEG` | JPEG 影像格式。 |

## Interaction

InteractionService.CreateInteraction 的回應。

| Fields ||
|---|---|
| `id` | `string` 必填。僅供輸出。互動完成的唯一識別碼。 |
| `status` | `Status` 必填。僅供輸出。互動的狀態。 |
| `created` | `string` 必填。僅供輸出。回應建立時間，格式為 ISO 8601（YYYY-MM-DDThh:mm:ssZ）。 |
| `updated` | `string` 必填。僅供輸出。回應最後更新時間，格式為 ISO 8601（YYYY-MM-DDThh:mm:ssZ）。 |
| `system_instruction` | `string` 互動的系統指令。 |
| `tools[]` | `Tool` 模型可在互動期間呼叫的工具宣告清單。 |
| `usage` | `Usage` 僅供輸出。互動請求的 token 使用量統計資料。 |
| `response_modalities[] (deprecated)` | `ResponseModality` > [!WARNING] > 此項目已淘汰！ 回應所請求的模態（TEXT、IMAGE、AUDIO）。 |
| `response_mime_type (deprecated)` | `string` > [!WARNING] > 此項目已淘汰！ 回應的 MIME 類型。若已設定 response_format，則此項為必填。 |
| `previous_interaction_id` | `string` 前一個互動的 ID（若有）。 |
| `environment_id` | `string` 僅供輸出。互動的環境 ID。僅當請求中設定了環境設定時才會填入。 |
| `steps[]` | `Step` 必填。僅供輸出。構成互動的步驟，當包含在回應中時。 |
| `safety_settings[]` | `SafetySetting` 互動的安全設定。 |
| `labels` | `map<string, string>` 請求中使用者定義中繼資料的標籤。標籤鍵與標籤值的長度不得超過 63 個字元（Unicode 碼點），且只能包含小寫字母、數字字元、底線與連字號。允許使用國際字元。標籤值為選填。標籤鍵必須以字母開頭。 |
| `errors[]` | `Error` 僅供輸出。記錄於互動的診斷故障／平台錯誤。 |
| Union field `input`. 互動的輸入。`input` can be only one of the following: ||
| `content_list (deprecated)` | `ContentList` > [!WARNING] > 此項目已淘汰！ 互動的輸入。 |
| `string_content` | `string` 互動的字串輸入，會以單一文字輸入處理。 |
| `turn_list (deprecated)` | `TurnList` > [!WARNING] > 此項目已淘汰！ 互動的輪次。 |
| `step_list` | `StepList` 僅供輸入。互動的步驟。 |
| `content` | `Content` 互動的內容。 |
| Union field `response_format_config`. 強制要求產生的回應是符合此欄位所指定 JSON schema 的 JSON 物件。`response_format_config` can be only one of the following: ||
| `response_format_list` | `ResponseFormatList` |
| `response_format_singleton` | `ResponseFormat` |
| Union field `request_type`. 互動的請求類型。`request_type` can be only one of the following: ||
| `model_interaction` | `ModelInteraction` 使用模型產生補全的互動。 |
| `agent_interaction` | `AgentInteraction` 使用代理程式產生補全的互動。 |
| Union field `environment`. 互動的環境設定。可為指定遠端環境來源的物件，或為參照現有環境 ID 的字串。`environment` can be only one of the following: ||
| `env_id` | `string` 互動的環境 ID。可為 'remote'，表示預設環境。 |
| `remote_environment` | `EnvironmentConfig` |
| `local_environment` | `LocalEnvironmentConfig` 代理的環境位於用戶端連線上：其內建環境作業（檔案系統作業與執行命令）會交由用戶端執行，而不是在伺服器管理的沙箱中執行。與 `remote_environment` 互斥。（與任何用戶端宣告的函式工具無關，無論此欄位為何，這些工具一律在用戶端執行。） |

## Status

互動的狀態。

| Enums ||
|---|---|
| `UNSPECIFIED` | 預設值。此值未使用。 |
| `IN_PROGRESS` | 互動正在進行中。 |
| `REQUIRES_ACTION` | 互動需要使用者採取動作/輸入。 |
| `COMPLETED` | 互動已完成。 |
| `FAILED` | 互動失敗。 |
| `CANCELLED` | 互動已取消。 |
| `INCOMPLETE` | 互動已完成，但包含不完整的結果（例如達到 max_tokens）。 |
| `BUDGET_EXCEEDED` | 已棄用：Token 與執行預算耗盡時會傳回 INCOMPLETE (11)。> [!WARNING] > 此項目已淘汰！ |
| `QUEUED` | 互動已排入佇列，等待處理（例如等待離峰容量）。 |

## Usage

互動請求的 token 使用量統計。

| Fields ||
|---|---|
| `total_input_tokens` | `int32` 提示詞（上下文）中的 token 數。 |
| `input_tokens_by_modality[]` | `ModalityTokens` 依模態劃分的輸入 token 使用量明細。 |
| `total_cached_tokens` | `int32` 提示詞中快取部分的 token 數（快取內容）。 |
| `cached_tokens_by_modality[]` | `ModalityTokens` 依模態劃分的快取 token 使用量明細。 |
| `total_output_tokens` | `int32` 所有產生之回應的 token 總數。 |
| `output_tokens_by_modality[]` | `ModalityTokens` 依模態劃分的輸出 token 使用量明細。 |
| `total_tool_use_tokens` | `int32` 工具使用提示詞中的 token 數。 |
| `tool_use_tokens_by_modality[]` | `ModalityTokens` 依模態劃分的工具使用 token 使用量明細。 |
| `total_thought_tokens` | `int32` 思考模型的思考內容 token 數。 |
| `total_tokens` | `int32` 互動請求的 token 總數（提示詞 + 回應 + 其他內部 token）。 |
| `grounding_tool_count[]` | `GroundingToolCount` 接地工具計數。 |

## GroundingToolCount

接地工具計數的數量。

| Fields ||
|---|---|
| `type` | `Type` 與該計數相關聯的接地工具類型。 |
| `count` | `int32` 接地工具計數的數量。 |

## Type

接地工具的類型。

| Enums ||
|---|---|
| `TYPE_UNSPECIFIED` | 預設值。此值未使用。 |
| `GOOGLE_SEARCH` | 以 Google Web Search 與 Image Search 進行接地，\& 企業版 Web Grounding。 |
| `GOOGLE_MAPS` | 使用 Google Maps 的接地。 |
| `RETRIEVAL` | 使用客戶資料的接地，例如 VertexAISearch。 |

## ModalityTokens

單一回應模態的 token 數。

| Fields ||
|---|---|
| `modality` | `ResponseModality` 與該 token 數相關聯的模態。 |
| `tokens` | `int32` 該模態的 token 數。 |

## InteractionCompleteEvent

> [!WARNING]
> 此項目已淘汰！

| Fields ||
|---|---|
| `interaction` | `Interaction` 必填。已完成的互動，其輸出為空以減少酬載大小。實際輸出請使用先前的 ContentDelta 事件。 |

## InteractionCompletedSseEvent

表示互動已完成。當互動收到 Complete/Cancel 或自然終止時傳送。此後無法再將輸入傳送給該互動。

| Fields ||
|---|---|
| `interaction` | `Interaction` 必填。在串流結束時發出的部分完成互動資源。 |

## InteractionCreatedSseEvent

伺服器回應，確認已建立新的互動。

| Fields ||
|---|---|
| `interaction` | `Interaction` 必填。建立串流時發出的部分互動資源。 |

## InteractionMetadata

互動的中繼資料，用於列出互動。

| Fields ||
|---|---|
| `id` | `string` 僅供輸出。互動完成的唯一識別碼。 |
| `status` | `Status` 僅供輸出。互動的狀態。 |
| `created` | `string` 僅供輸出。建立回應的時間，格式為 ISO 8601（YYYY-MM-DDThh:mm:ssZ）。 |
| `updated` | `string` 僅供輸出。回應最後更新的時間，格式為 ISO 8601（YYYY-MM-DDThh:mm:ssZ）。 |

## InteractionStartEvent

> [!WARNING]
> 此項目已淘汰！

| Fields ||
|---|---|
| `interaction` | `Interaction` |

## InteractionStatusUpdate

| Fields ||
|---|---|
| `interaction_id` | `string` |
| `status` | `Status` |

## InteractionStreamingEvent

| Fields ||
|---|---|
| `event_id` | `string` 用於從此事件繼續互動串流的 event_id token。 |
| Union field `event_type`. 事件資料。`event_type` can be only one of the following: ||
| `interaction_start_event (deprecated)` | `InteractionStartEvent` > [!WARNING] > 此項目已淘汰！ 互動資料，用於 interaction.start 事件。舊版事件，用於停用 steps 時。 |
| `interaction_complete_event (deprecated)` | `InteractionCompleteEvent` > [!WARNING] > 此項目已淘汰！ 互動資料，用於 interaction.complete 事件。舊版事件，用於停用 steps 時。 |
| `interaction_created_event` | `InteractionCreatedSseEvent` 互動資料，用於 interaction.created 事件。啟用步驟時使用。 |
| `interaction_completed_event` | `InteractionCompletedSseEvent` 互動資料，用於 interaction.completed 事件。啟用步驟時使用。 |
| `interaction_status_update` | `InteractionStatusUpdate` 互動狀態資料，用於 interaction.status_update 事件。 |
| `content_start (deprecated)` | `ContentStart` > [!WARNING] > 此項目已淘汰！ 內容區塊開始資料，用於 content.start 事件。舊版以內容為基礎的串流事件，停用步驟時使用。 |
| `content_delta (deprecated)` | `ContentDelta` > [!WARNING] > 此項目已淘汰！ 內容區塊差異資料，用於 content.delta 事件。舊版以內容為基礎的串流事件，停用步驟時使用。 |
| `content_stop (deprecated)` | `ContentStop` > [!WARNING] > 此項目已淘汰！ 內容區塊停止資料，用於 content.stop 事件。舊版以內容為基礎的串流事件，停用步驟時使用。 |
| `error_event` | `ErrorEvent` 錯誤事件資料，用於 error 事件。 |
| `step_start` | `StepStart` 步驟開始資料，用於 step.start 事件。以步驟為基礎的串流事件，啟用步驟時使用。 |
| `step_delta` | `StepDelta` 步驟差異資料，用於 step.delta 事件。以步驟為基礎的串流事件，啟用步驟時使用。 |
| `step_stop` | `StepStop` 步驟停止資料，用於 step.stop 事件。以步驟為基礎的串流事件，啟用步驟時使用。 |

## LegacyAudioContent

> [!WARNING]
> 此項目已淘汰！

| Fields ||
|---|---|
| `mime_type_string` | `string` |
| `rate` | `int32` |
| `channels` | `int32` |
| `sample_rate` | `int32` |
| Union field `data_or_uri`. `data_or_uri` can be only one of the following: ||
| `data` | `bytes` |
| `uri` | `string` |

## LegacyDocumentContent

> [!WARNING]
> 此項目已淘汰！

| Fields ||
|---|---|
| `mime_type_string` | `string` |
| Union field `data_or_uri`. `data_or_uri` can be only one of the following: ||
| `data` | `bytes` |
| `uri` | `string` |

## LegacyImageContent

> [!WARNING]
> 此項目已淘汰！

| Fields ||
|---|---|
| `mime_type_string` | `string` |
| `resolution` | `MediaResolution` |
| Union field `data_or_uri`. `data_or_uri` can be only one of the following: ||
| `data` | `bytes` |
| `uri` | `string` |

## LegacyTextContent

> [!WARNING]
> 此項目已淘汰！

| Fields ||
|---|---|
| `text` | `string` |
| `annotations[]` | `Annotation` |

## LegacyVideoContent

> [!WARNING]
> 此項目已淘汰！

| Fields ||
|---|---|
| `mime_type_string` | `string` |
| `resolution` | `MediaResolution` |
| `name` | `string` |
| Union field `data_or_uri`. `data_or_uri` can be only one of the following: ||
| `data` | `bytes` |
| `uri` | `string` |
| Union field `processing`. `processing` can be only one of the following: ||
| `processing_type` | `Processing` |
| `processing_config` | `MediaProcessing` |

## ListInteractionsRequest

| Fields ||
|---|---|
| `parent` | `string` 必填。擁有此互動集合的父項。格式：`projects/{project}/locations/{location}` 僅由 Agent Platform Platform 支援。 |
| `page_size` | `int32` 要傳回的 `Interactions` 數量上限（每頁）。服務可能傳回較少的 `Interactions`。若未指定，最多將傳回 10 個 `Interactions`。大小上限為每頁 20 個 `Interactions`。注意：Vertex API 確實支援分頁大小最高達 500。 |
| `page_token` | `string` 從先前的 `ListInteractions` 呼叫收到的頁面 token。將回應中傳回的 `next_page_token` 作為下一個請求的引數提供，以擷取下一頁。分頁時，提供給 `ListInteractions` 的所有其他參數必須與提供該頁面 token 的呼叫相符。注意：Vertex API 不會對 page_size 強制執行此要求。 |

## ListInteractionsResponse

| Fields ||
|---|---|
| `interaction_metadatas[]` | `InteractionMetadata` 來自指定集合的 `InteractionMetadata`。 |
| `next_page_token` | `string` token，可作為 `page_token` 傳送，以擷取下一頁。若省略此欄位，則沒有後續頁面。 |

## ListValue

`ListValue` 是值之重複欄位的包裝器。

| Fields ||
|---|---|
| `values[]` | `Value` 動態型別值的重複欄位。 |

## LocalEnvironmentConfig

此類型沒有欄位。
用於環境的設定；該環境位於用戶端連線上，而不是在伺服器管理的沙箱中。

設定時（透過 Interaction.local_environment），代理的檔案系統與 shell 會視為位於用戶端：代理的內建環境作業（例如讀取/列出/編輯檔案與執行命令）會在伺服器上暫停，並交回用戶端執行，其結果會在下一個輪次傳回。此項與伺服器管理的 `EnvironmentConfig`（remote_environment）互斥，因為環境不是位於用戶端，就是位於伺服器沙箱中，絕不會同時存在於兩者。

這僅規範代理的內建環境。用戶端宣告的函式工具一律在用戶端執行，不論此欄位為何。

## McpServer

MCPServer 是可由模型呼叫以執行動作的伺服器。

| Fields ||
|---|---|
| `name` | `string` MCPServer 的名稱。 |
| `headers` | `map<string, string>` 選填：如有需要，用於驗證標頭、逾時等的欄位。 |
| `allowed_tools[]` | `AllowedTools` 允許的工具。 |
| Union field `transport`. `transport` can be only one of the following: ||
| `url` | `string` MCPServer 端點的完整 URL。範例："https://api.example.com/mcp" |

## McpServerToolCallContent

MCPServer 工具呼叫內容。

| Fields ||
|---|---|
| `name` | `string` 必填。被呼叫之工具的名稱。 |
| `server_name` | `string` 必填。所使用之 MCP 伺服器的名稱。 |
| `arguments` | `Struct` 必填。函式引數的 JSON 物件。 |

## McpServerToolCallDelta

| Fields ||
|---|---|
| `name` | `string` |
| `server_name` | `string` |
| `arguments` | `Struct` |

## McpServerToolCallStep

MCPServer 工具呼叫步驟。

| Fields ||
|---|---|
| `name` | `string` 必填。被呼叫之工具的名稱。 |
| `server_name` | `string` 必填。所使用之 MCP 伺服器的名稱。 |
| `arguments` | `Struct` 必填。函式引數的 JSON 物件。 |

## McpServerToolResultContent

MCPServer 工具結果內容。

| Fields ||
|---|---|
| `name` | `string` 為此特定工具呼叫所呼叫之工具的名稱。 |
| `server_name` | `string` 所使用之 MCP 伺服器的名稱。 |
| Union field `result`. MCP 伺服器呼叫的輸出。可以是簡單文字或豐富內容。`result` can be only one of the following: ||
| `struct_result` | `Struct` |
| `content_list` | `FunctionResultSubcontentList` |
| `string_result` | `string` |

## McpServerToolResultDelta

| Fields ||
|---|---|
| `name` | `string` |
| `server_name` | `string` |
| `result` | `Value` |

## McpServerToolResultStep

MCPServer 工具結果步驟。

| Fields ||
|---|---|
| `name` | `string` 為此特定工具呼叫所呼叫之工具的名稱。 |
| `server_name` | `string` 所使用之 MCP 伺服器的名稱。 |
| `result` | `Value` 必填。MCP 伺服器呼叫的輸出。可以是簡單文字或豐富內容。 |

## MediaResolution

輸入媒體（影像/影片）的解析度。

| Enums ||
|---|---|
| `MEDIA_RESOLUTION_UNSPECIFIED` | 預設值。此值未使用。 |
| `LOW` | 低解析度。 |
| `MEDIUM` | 中解析度。 |
| `HIGH` | 高解析度。 |
| `ULTRA_HIGH` | 超高解析度。 |

## ModelInteraction

使用模型產生補全的互動。

| Fields ||
|---|---|
| `model` | `string` 用於產生完成結果的 `Model` 名稱。 |
| `generation_config` | `GenerationConfig` 僅供輸入。模型互動的設定參數。 |

## ModelOutputStep

由模型產生的輸出。

| Fields ||
|---|---|
| `content[]` | `Content` |
| `error (deprecated)` | `Status` > [!WARNING] > 此項目已淘汰！ 作業失敗或取消時的錯誤結果。 |

## ParallelAISearchConfig

用於指定 ParallelAISearch 的設定。

| Fields ||
|---|---|
| `api_key` | `string` 選填。ParallelAiSearch 的 API 金鑰。 |
| `custom_config` | `Struct` 選填。ParallelAiSearch 的自訂設定。 |

## PlaceCitation

地點引用註解。

| Fields ||
|---|---|
| `place_id` | `string` 地點的 ID，格式為 `places/{place_id}`。 |
| `name` | `string` 地點標題。 |
| `url` | `string` 地點的 URI 參考。 |
| `review_snippets[]` | `ReviewSnippet` 用於產生 Google Maps 中指定地點特色相關答案的評論摘錄。 |

## RagStoreConfig

用於指定 RAG Store 的設定。

| Fields ||
|---|---|
| `rag_resources[]` | `RagResource` 選填。rag 來源的表示法。 |
| `similarity_top_k (deprecated)` | `int32` > [!WARNING] > 此項目已淘汰！ 選填。從所選語料庫傳回的 top k 結果數量。 |
| `vector_distance_threshold (deprecated)` | `double` > [!WARNING] > 此項目已淘汰！ 選填。僅傳回向量距離小於閾值的結果。 |
| `rag_retrieval_config` | `RagRetrievalConfig` 選填。Rag 查詢的擷取設定。 |

## RagResource

Rag 資源的定義。

| Fields ||
|---|---|
| `rag_corpus` | `string` 選填。RagCorpora 資源名稱。 |
| `rag_file_ids[]` | `string` 選填。rag_file_id。檔案應位於 rag_corpus 欄位中所設定的同一個 rag_corpus 中。 |

## RagRetrievalConfig

指定上下文擷取設定。

| Fields ||
|---|---|
| `top_k` | `int32` 選填。要擷取的上下文數量。 |
| `hybrid_search` | `HybridSearch` 選填。混合搜尋的設定。 |
| `filter` | `Filter` 選填。篩選器的設定。 |
| `ranking` | `Ranking` 選填。排名與重新排名的設定。 |

## Filter

篩選器的設定。

| Fields ||
|---|---|
| `metadata_filter` | `string` 選填。用於中繼資料篩選的字串。 |
| Union field `vector_db_threshold`. 根據向量距離或向量相似度，篩選從向量資料庫擷取到的上下文。`vector_db_threshold` can be only one of the following: ||
| `vector_distance_threshold` | `double` 選填。僅傳回向量距離小於閾值的上下文。 |
| `vector_similarity_threshold` | `double` 選填。僅傳回向量相似度大於閾值的上下文。 |

## HybridSearch

混合搜尋的設定。

| Fields ||
|---|---|
| `alpha` | `float` 選填。Alpha 值控制密集與稀疏向量搜尋結果之間的權重。 |

## Ranking

排名與重新排名的設定。

| Fields ||
|---|---|
| Union field `ranking_config`. 排名設定選項。`ranking_config` can be only one of the following: ||
| `rank_service` | `RankService` Rank Service 的設定。 |

## RankService

Rank Service 的設定。

| Fields ||
|---|---|
| `model_name` | `string` 選填。Rank Service 的模型名稱。 |

## ResponseFormat

| Fields ||
|---|---|
| Union field `type`. `type` can be only one of the following: ||
| `audio` | `AudioResponseFormat` |
| `text` | `TextResponseFormat` |
| `image` | `ImageResponseFormat` |
| `video` | `VideoResponseFormat` |
| `struct_value` | `Struct` Multi-discriminator 值已在 GAOS 中啟用。 |

## ResponseFormatList

| Fields ||
|---|---|
| `response_formats[]` | `ResponseFormat` |

## ResponseModality

回應的模態。

| Enums ||
|---|---|
| `RESPONSE_MODALITY_UNSPECIFIED` | 預設值。此值未使用。 |
| `TEXT` | 表示模型應傳回文字。 |
| `IMAGE` | 表示模型應傳回圖片。 |
| `AUDIO` | 表示模型應傳回音訊。 |
| `VIDEO` | 表示模型應傳回影片。 |
| `DOCUMENT` | 表示模型應傳回文件。 |

## Retrieval

模型可用來擷取檔案的工具。

| Fields ||
|---|---|
| `retrieval_types[]` | `RetrievalType` 要啟用的檔案擷取類型。 |
| `vertex_ai_search_config` | `VertexAISearchConfig` 用於指定 VertexAISearch 的設定。 |
| `exa_ai_search_config` | `ExaAISearchConfig` 用於指定 ExaAISearch 的設定。 |
| `parallel_ai_search_config` | `ParallelAISearchConfig` 用於指定 ParallelAISearch 的設定。 |
| `rag_store_config` | `RagStoreConfig` 用於指定 RagStore 的設定。 |

## RetrievalType

要啟用的檔案擷取類型。

| Enums ||
|---|---|
| `RETRIEVAL_TYPE_UNSPECIFIED` |   |
| `RETRIEVAL_TYPE_VERTEX_AI_SEARCH` |   |
| `RETRIEVAL_TYPE_RAG_STORE` |   |
| `RETRIEVAL_TYPE_EXA_AI_SEARCH` |   |
| `RETRIEVAL_TYPE_PARALLEL_AI_SEARCH` |   |

## RetrievalCallDelta

供 Parallel AI、Exa AI、Agent Platform Search 等 Vertex Retrieval 工具使用。RetrievalType 決定使用哪個工具。

| Fields ||
|---|---|
| `arguments` | `RetrievalStepArguments` 必填。要傳遞給 Retrieval 工具的引數。 |
| `retrieval_type` | `RetrievalType` 擷取工具的類型。 |

## RetrievalCallStep

擷取呼叫步驟。供 Parallel AI、Exa AI、Agent Platform Search 等 Vertex Retrieval 工具使用。RetrievalType 決定使用哪個工具。

| Fields ||
|---|---|
| `arguments` | `RetrievalStepArguments` 必填。要傳遞給擷取工具的引數。 |
| `retrieval_type` | `RetrievalType` 擷取工具的類型。 |

## RetrievalStepArguments

要傳遞給擷取工具的引數。

| Fields ||
|---|---|
| `queries[]` | `string` 擷取資訊的查詢。 |

## RetrievalResultDelta

供 Parallel AI、Exa AI、Agent Platform Search 等 Vertex Retrieval 工具使用。ToolResultDelta.type

| Fields ||
|---|---|
| `is_error` | `bool` 擷取是否產生錯誤。 |

## RetrievalResultStep

Vertex Retrieval 結果步驟。供 Parallel AI、Exa AI、Agent Platform Search 等 Vertex Retrieval 工具使用。

| Fields ||
|---|---|
| `is_error` | `bool` 擷取是否產生錯誤。 |

## ReviewSnippet

封裝一段使用者評論片段，該片段回答有關 Google Maps 中特定地點特色的問題。

| Fields ||
|---|---|
| `title` | `string` 評論的標題。 |
| `url` | `string` 對應到 Google Maps 上使用者評論的連結。 |
| `review_id` | `string` 評論片段的 ID。 |

## SafetySetting

會影響安全封鎖行為的安全設定。

`SafetySetting` 由危害 `category` 與該類別的 `threshold` 組成。

| Fields ||
|---|---|
| `type` | `HarmCategory` 必填。要封鎖的危害類別類型。 |
| `threshold` | `HarmBlockThreshold` 必填。封鎖內容的閾值。若危害機率超過此閾值，內容就會被封鎖。 |
| `method` | `HarmBlockMethod` 選填。封鎖內容的方法。若未指定，預設行為是使用機率分數。 |

## HarmBlockMethod

封鎖內容的方法。

| Enums ||
|---|---|
| `HARM_BLOCK_METHOD_UNSPECIFIED` | 未指定危害封鎖方法。 |
| `SEVERITY` | 危害封鎖方法同時使用機率與嚴重程度分數。 |
| `PROBABILITY` | 危害封鎖方法使用機率分數。 |

## HarmBlockThreshold

根據危害機率封鎖內容的閾值。

| Enums ||
|---|---|
| `HARM_BLOCK_THRESHOLD_UNSPECIFIED` | 未指定危害封鎖閾值。 |
| `BLOCK_LOW_AND_ABOVE` | 封鎖危害機率為低（含）以上的內容。 |
| `BLOCK_MEDIUM_AND_ABOVE` | 封鎖危害機率為中（含）以上的內容。 |
| `BLOCK_ONLY_HIGH` | 封鎖危害機率為高的內容。 |
| `BLOCK_NONE` | 不要封鎖任何內容，無論其危害機率為何。 |
| `OFF` | 完全關閉安全篩選器。 |

## ServerToolCallDelta

| Fields ||
|---|---|
| `signature` | `bytes` 用於後端驗證的簽章雜湊。 |
| Union field `type`. `type` can be only one of the following: ||
| `code_execution_call` | `CodeExecutionCallDelta` |
| `url_context_call` | `UrlContextCallDelta` |
| `google_search_call` | `GoogleSearchCallDelta` |
| `mcp_server_tool_call` | `McpServerToolCallDelta` |
| `file_search_call` | `FileSearchCallDelta` |
| `google_maps_call` | `GoogleMapsCallDelta` |
| `retrieval_call` | `RetrievalCallDelta` |

## ServerToolResultDelta

| Fields ||
|---|---|
| `signature` | `bytes` 用於後端驗證的簽章雜湊。 |
| Union field `type`. `type` can be only one of the following: ||
| `code_execution_result` | `CodeExecutionResultDelta` |
| `url_context_result` | `UrlContextResultDelta` |
| `google_search_result` | `GoogleSearchResultDelta` |
| `mcp_server_tool_result` | `McpServerToolResultDelta` |
| `file_search_result` | `FileSearchResultDelta` |
| `google_maps_result` | `GoogleMapsResultDelta` |
| `retrieval_result` | `RetrievalResultDelta` |

## Step

互動中的一個步驟。

| Fields ||
|---|---|
| Union field `type`. `type` can be only one of the following: ||
| `thought` | `ThoughtStep` |
| `tool_call` | `ToolCallStep` |
| `tool_result` | `ToolResultStep` |
| `user_input` | `UserInputStep` 請勿使用 -- 這些僅供 3P JSON 使用 |
| `model_output` | `ModelOutputStep` |
| `text (deprecated)` | `LegacyTextContent` > [!WARNING] > 此項目已淘汰！ |
| `image (deprecated)` | `LegacyImageContent` > [!WARNING] > 此項目已淘汰！ |
| `audio (deprecated)` | `LegacyAudioContent` > [!WARNING] > 此項目已淘汰！ |
| `document (deprecated)` | `LegacyDocumentContent` > [!WARNING] > 此項目已淘汰！ |
| `video (deprecated)` | `LegacyVideoContent` > [!WARNING] > 此項目已淘汰！ |

## StepDelta

| Fields ||
|---|---|
| `index` | `int32` |
| `delta` | `StepDeltaData` |

## StepDeltaData

| Fields ||
|---|---|
| Union field `type`. `type` can be only one of the following: ||
| `text` | `TextDelta` |
| `image` | `ImageDelta` |
| `audio` | `AudioDelta` |
| `document` | `DocumentDelta` |
| `video` | `VideoDelta` |
| `thought_summary` | `ThoughtSummaryDelta` |
| `thought_signature` | `ThoughtSignatureDelta` |
| `text_annotation_delta` | `TextAnnotationDelta` |
| `arguments_delta` | `ArgumentsDelta` |
| `server_tool_call` | `ServerToolCallDelta` |
| `server_tool_result` | `ServerToolResultDelta` |
| `function_result` | `FunctionResultDelta` |

## StepList

步驟的清單。

| Fields ||
|---|---|
| `steps[]` | `Step` 清單中的步驟。 |

## StepStart

| Fields ||
|---|---|
| `index` | `int32` |
| `step` | `Step` |

## StepStop

| Fields ||
|---|---|
| `index` | `int32` |
| `usage` | `Usage` 從工作階段開始累計的模型使用統計資料。 |
| `step_usage` | `Usage` 此特定步驟的模型使用統計資料。 |

## Struct

`Struct` 代表結構化資料值，由對應至動態型別值的欄位所組成。

| Fields ||
|---|---|
| `fields[]` | `Field` 動態型別欄位。使用清單而非映射，因為 LLMs 對排序很敏感，且我們希望讓使用者擁有完整控制權。 |

## TextAnnotationDelta

| Fields ||
|---|---|
| `annotations[]` | `Annotation` 模型生成內容的引用資訊。 |

## TextContent

文字內容區塊。

| Fields ||
|---|---|
| `text` | `string` 必填。文字內容。 |
| `annotations[]` | `Annotation` 模型生成內容的引用資訊。 |

## Annotation

模型生成內容的引用資訊。

| Fields ||
|---|---|
| `start_index` | `int32` 歸因於此來源的回應區段開始位置。索引指出該區段的開始位置，以位元組為單位。 |
| `end_index` | `int32` 歸因區段的結束位置（不含）。 |
| Union field `type`. 標註的類型。`type` can be only one of the following: ||
| `url_citation` | `UrlCitation` 注意：基於歷史原因，我們使用這些而非 Citation 訊息。URL 引用標註。 |
| `file_citation` | `FileCitation` 檔案引用註解。 |
| `place_citation` | `PlaceCitation` 地點引用註解。 |
| `word_info` | `WordInfo` 包含時間與說話者資訊的詞彙層級 ASR 標註。 |

## TextDelta

| Fields ||
|---|---|
| `text` | `string` |

## TextResponseFormat

文字輸出格式的設定。

| Fields ||
|---|---|
| `mime_type` | `MimeType` 文字輸出的 MIME 類型。 |
| `schema` | `Struct` 輸出應符合的 JSON schema。僅適用於 mime_type 為 application/json 時。支援 JSON Schema 的子集。`minLength`、`maxLength`、`minProperties`、`maxProperties`、`uniqueItems`、`contains`、`minContains` 與 `maxContains` 會被忽略且不會強制執行；請在您的應用程式中驗證這些項目。`minItems` 與 `maxItems` 會強制執行。過於複雜而無法強制執行的 schema（例如巢狀陣列上過大的 `maxItems`）會傳回 400 INVALID_ARGUMENT 錯誤。 |

## MimeType

文字輸出支援的 MIME 類型。

| Enums ||
|---|---|
| `TYPE_UNSPECIFIED` | 預設值。此值未使用。 |
| `TYPE_APPLICATION_JSON` | JSON 輸出格式。 |
| `TYPE_TEXT_PLAIN` | 純文字輸出格式。 |

## ThinkingLevel

模型應產生的思考 tokens 等級。

| Enums ||
|---|---|
| `THINKING_LEVEL_UNSPECIFIED` | 預設值。此值未使用。 |
| `THINKING_LEVEL_MINIMAL` | 幾乎不進行思考。 |
| `THINKING_LEVEL_LOW` | 低思考等級。 |
| `THINKING_LEVEL_MEDIUM` | 中思考等級。 |
| `THINKING_LEVEL_HIGH` | 高思考等級。 |
| `THINKING_LEVEL_XHIGH` | 超高思考等級，高於 `high`。 |

## ThinkingSummaries

是否在回應中包含思考摘要。

| Enums ||
|---|---|
| `THINKING_SUMMARIES_UNSPECIFIED` | 預設值。此值未使用。 |
| `THINKING_SUMMARIES_AUTO` | 自動思考摘要。 |
| `THINKING_SUMMARIES_NONE` | 沒有思考摘要。 |

## ThoughtContent

> [!WARNING]
> 此項目已淘汰！

思考內容區塊。

| Fields ||
|---|---|
| `signature` | `bytes` 用來比對後端來源、以納入產生內容的簽章。 |

## ThoughtSignatureDelta

| Fields ||
|---|---|
| `signature` | `bytes` 用來比對後端來源、以納入產生內容的簽章。 |

## ThoughtStep

思考步驟。

| Fields ||
|---|---|
| `signature` | `bytes` 用於後端驗證的簽章雜湊。 |
| `summary[]` | `Content` 思考的摘要。 |

## ThoughtSummaryContent

| Fields ||
|---|---|
| Union field `type`. `type` can be only one of the following: ||
| `text` | `TextContent` |
| `image` | `ImageContent` |

## ThoughtSummaryDelta

| Fields ||
|---|---|
| `content` | `Content` 要加入思考的新摘要項目。 |

## Tool

可供模型使用的工具。

| Fields ||
|---|---|
| Union field `type`. 要使用的工具。`type` can be only one of the following: ||
| `function` | `Function` 可供模型使用的函式。 |
| `code_execution` | `CodeExecution` 可供模型用來執行程式碼的工具。 |
| `url_context` | `UrlContext` 可供模型用來擷取 URL 上下文的工具。 |
| `computer_use` | `ComputerUse` 支援模型直接與電腦互動的工具。 |
| `mcp_server` | `McpServer` MCPServer 是可由模型呼叫以執行動作的伺服器。 |
| `google_search` | `GoogleSearch` 模型可用來搜尋 Google 的工具。 |
| `file_search` | `FileSearch` 可供模型用來搜尋檔案的工具。 |
| `google_maps` | `GoogleMaps` 可供模型用來搜尋 Google Maps 的工具。 |
| `retrieval` | `Retrieval` 模型可用來擷取檔案的工具。 |

## ToolCallContent

> [!WARNING]
> 此項目已淘汰！

工具呼叫內容。

| Fields ||
|---|---|
| `id` | `string` 必填。此特定工具呼叫的唯一 ID。 |
| `signature` | `bytes` 用於後端驗證的簽章雜湊。 |
| Union field `type`. `type` can be only one of the following: ||
| `function_call` | `FunctionCallContent` |
| `code_execution_call` | `CodeExecutionCallContent` |
| `url_context_call` | `UrlContextCallContent` |
| `mcp_server_tool_call` | `McpServerToolCallContent` |
| `google_search_call` | `GoogleSearchCallContent` |
| `file_search_call` | `FileSearchCallContent` |
| `google_maps_call` | `GoogleMapsCallContent` |

## ToolCallDelta

| Fields ||
|---|---|
| `id` | `string` 必填。此特定工具呼叫的唯一 ID。 |
| `signature` | `bytes` 用於後端驗證的簽章雜湊。 |
| Union field `type`. `type` can be only one of the following: ||
| `function_call` | `FunctionCallDelta` |
| `code_execution_call` | `CodeExecutionCallDelta` |
| `url_context_call` | `UrlContextCallDelta` |
| `google_search_call` | `GoogleSearchCallDelta` |
| `mcp_server_tool_call` | `McpServerToolCallDelta` |
| `file_search_call` | `FileSearchCallDelta` |
| `google_maps_call` | `GoogleMapsCallDelta` |

## ToolCallStep

工具呼叫步驟。

| Fields ||
|---|---|
| `id` | `string` 必填。此特定工具呼叫的唯一 ID。 |
| `signature` | `bytes` 用於後端驗證的簽章雜湊。 |
| Union field `type`. `type` can be only one of the following: ||
| `function_call` | `FunctionCallStep` |
| `code_execution_call` | `CodeExecutionCallStep` |
| `url_context_call` | `UrlContextCallStep` |
| `mcp_server_tool_call` | `McpServerToolCallStep` |
| `google_search_call` | `GoogleSearchCallStep` |
| `file_search_call` | `FileSearchCallStep` |
| `google_maps_call` | `GoogleMapsCallStep` |
| `retrieval_call` | `RetrievalCallStep` |

## ToolChoiceConfig

包含允許工具的工具選擇設定。

| Fields ||
|---|---|
| `allowed_tools` | `AllowedTools` 允許的工具。 |

## ToolChoiceType

工具選擇的類型。

| Enums ||
|---|---|
| `TOOL_CHOICE_TYPE_UNSPECIFIED` | 預設值。此值未使用。 |
| `AUTO` | 自動工具選擇。 |
| `ANY` | 任意工具選擇。 |
| `NONE` | 無工具選擇。 |
| `VALIDATED` | 已驗證的工具選擇。 |

## ToolResultContent

> [!WARNING]
> 此項目已淘汰！

工具結果內容。

| Fields ||
|---|---|
| `call_id` | `string` 必填。須與函式呼叫區塊中的 ID 相符的 ID。 |
| `signature` | `bytes` 用於後端驗證的簽章雜湊。 |
| Union field `type`. `type` can be only one of the following: ||
| `function_result` | `FunctionResultContent` |
| `code_execution_result` | `CodeExecutionResultContent` |
| `url_context_result` | `UrlContextResultContent` |
| `google_search_result` | `GoogleSearchResultContent` |
| `mcp_server_tool_result` | `McpServerToolResultContent` |
| `file_search_result` | `FileSearchResultContent` |
| `google_maps_result` | `GoogleMapsResultContent` |

## ToolResultDelta

| Fields ||
|---|---|
| `call_id` | `string` 必填。須與函式呼叫區塊中的 ID 相符的 ID。 |
| `signature` | `bytes` 用於後端驗證的簽章雜湊。 |
| Union field `type`. `type` can be only one of the following: ||
| `function_result` | `FunctionResultDelta` |
| `code_execution_result` | `CodeExecutionResultDelta` |
| `url_context_result` | `UrlContextResultDelta` |
| `google_search_result` | `GoogleSearchResultDelta` |
| `mcp_server_tool_result` | `McpServerToolResultDelta` |
| `file_search_result` | `FileSearchResultDelta` |
| `google_maps_result` | `GoogleMapsResultDelta` |

## ToolResultStep

工具結果步驟。

| Fields ||
|---|---|
| `call_id` | `string` 必填。須與函式呼叫區塊中的 ID 相符的 ID。 |
| `signature` | `bytes` 用於後端驗證的簽章雜湊。 |
| Union field `type`. `type` can be only one of the following: ||
| `function_result` | `FunctionResultStep` |
| `code_execution_result` | `CodeExecutionResultStep` |
| `url_context_result` | `UrlContextResultStep` |
| `google_search_result` | `GoogleSearchResultStep` |
| `mcp_server_tool_result` | `McpServerToolResultStep` |
| `file_search_result` | `FileSearchResultStep` |
| `google_maps_result` | `GoogleMapsResultStep` |
| `retrieval_result` | `RetrievalResultStep` |

## TranscriptionConfig

語音辨識（轉錄）的設定。

| Fields ||
|---|---|
| `language_codes[]` | `string` 選填。提供音訊中出現語言提示的 BCP-47 語言代碼。若省略或為空，預設為自動語言偵測。 |
| `custom_vocabulary[]` | `string` 選填。自訂詞彙片語清單，用於讓語音辨識模型偏向辨識特定詞彙。 |
| `timestamp_granularities[] (deprecated)` | `string` > [!WARNING] > 此項目已淘汰！ 選填。轉錄輸出中包含之時間戳記的精細程度。支援的值："word"。若為空，則不產生時間戳記。 |
| `diarization_mode (deprecated)` | `string` > [!WARNING] > 此項目已淘汰！ 選填。設定語者分離。支援的值："speaker"。 |
| `adaptation_phrases[] (deprecated)` | `string` > [!WARNING] > 此項目已淘汰！ 選填。用於讓 ASR 模型偏向的片語清單。 |

## Turn

> [!WARNING]
> 此項目已淘汰！

| Fields ||
|---|---|
| `role` | `string` 此回合的發起者。輸入時必須是 user，模型輸出時必須是 model。 |
| Union field `content`. `content` can be only one of the following: ||
| `content_list` | `ContentList` 回合的內容。由 Content 物件組成的陣列。 |
| `content_string` | `string` 回合的內容。單一字串。 |

## TurnList

此類型沒有欄位。

> [!WARNING]
> 此項目已淘汰！

Turns 的清單。

## UrlCitation

URL 引用註解。

| Fields ||
|---|---|
| `url` | `string` URL。 |
| `title` | `string` URL 的標題。 |

## UrlContext

此類型沒有欄位。
可供模型用來擷取 URL 上下文的工具。

## UrlContextCallContent

> [!WARNING]
> 此項目已淘汰！

URL 上下文內容。

| Fields ||
|---|---|
| `arguments` | `UrlContextCallArguments` 必填。要傳遞給 URL 上下文的引數。 |

## UrlContextCallArguments

要傳遞給 URL 上下文的引數。

| Fields ||
|---|---|
| `urls[]` | `string` 要擷取的 URL。 |

## UrlContextCallDelta

| Fields ||
|---|---|
| `arguments` | `UrlContextCallArguments` |

## UrlContextCallStep

URL 上下文呼叫步驟。

| Fields ||
|---|---|
| `arguments` | `UrlContextCallStepArguments` 必填。要傳遞給 URL 上下文的引數。 |

## UrlContextCallStepArguments

要傳遞給 URL 上下文的引數。

| Fields ||
|---|---|
| `urls[]` | `string` 要擷取的 URL。 |

## UrlContextResultContent

> [!WARNING]
> 此項目已淘汰！

URL 上下文結果內容。

| Fields ||
|---|---|
| `result[]` | `UrlContextResult` 必填。URL 上下文的結果。 |
| `is_error` | `bool` URL 上下文是否導致錯誤。 |

## UrlContextResult

URL 上下文的結果。

| Fields ||
|---|---|
| `url` | `string` 已擷取的 URL。 |
| `status` | `Status` URL 擷取狀態。 |

## Status

URL 擷取狀態。

| Enums ||
|---|---|
| `STATUS_UNSPECIFIED` | 未指定狀態。不應使用此值。 |
| `SUCCESS` | URL 擷取成功。 |
| `ERROR` | URL 擷取因錯誤而失敗。 |
| `PAYWALL` | URL 擷取失敗，因為內容位於付費牆後。 |
| `UNSAFE` | URL 擷取失敗，因為內容不安全。 |

## UrlContextResultDelta

| Fields ||
|---|---|
| `result[]` | `UrlContextResult` |
| `is_error` | `bool` |

## UrlContextResultStep

URL 上下文結果步驟。

| Fields ||
|---|---|
| `result[]` | `UrlContextResultItem` 必填。URL 上下文的結果。 |
| `is_error` | `bool` URL 上下文是否導致錯誤。 |

## UrlContextResultItem

URL 上下文的結果。

| Fields ||
|---|---|
| `url` | `string` 已擷取的 URL。 |
| `status` | `Status` URL 擷取狀態。 |

## Status

URL 擷取狀態。

| Enums ||
|---|---|
| `STATUS_UNSPECIFIED` |   |
| `SUCCESS` |   |
| `ERROR` |   |
| `PAYWALL` |   |
| `UNSAFE` |   |

## UserInputStep

由使用者提供的輸入。

| Fields ||
|---|---|
| Union field `content`. `content` can be only one of the following: ||
| `content_list` | `ContentList` 步驟的內容。由 Content 物件組成的陣列。 |
| `content_string` | `string` 步驟的內容。單一字串。 |

## Value

`Value` 代表一個動態型別的值，可為 null、數字、字串、布林值、遞迴結構值，或值的清單。值的產生者預期會設定其中一個變體。缺少任何變體表示發生錯誤。

| Fields ||
|---|---|
| Union field `kind`. 值的種類。`kind` can be only one of the following: ||
| `null_value` | `NullValue` 代表 null 值。 |
| `number_value` | `double` 代表 double 值。 |
| `string_value` | `string` 代表字串值。 |
| `bool_value` | `bool` 代表布林值。 |
| `struct_value` | `Struct` 代表結構化值。 |
| `list_value` | `ListValue` 代表重複的 `Value`。 |
| `content_value` | `Content` 代表豐富內容（文字、圖片等）。 |

## VertexAISearchConfig

用於指定 VertexAISearch 的設定。

| Fields ||
|---|---|
| `engine` | `string` 選填。用於指定 Agent Platform Search 引擎。 |
| `datastores[]` | `string` 選填。用於指定 Agent Platform Search 資料存放區。 |

## VideoConfig

影片產生的設定選項。

| Fields ||
|---|---|
| `task` | `Task` 選填的影片產生任務模式。若未指定，模型會根據提供的文字提示詞與輸入媒體自動判斷適當的模式。 |

## Task

支援的影片產生任務。

| Enums ||
|---|---|
| `TASK_UNSPECIFIED` | 未指定的任務。任務會由輸入提示詞與媒體推斷。 |
| `TEXT_TO_VIDEO` | 僅根據文字提示詞產生影片。 |
| `IMAGE_TO_VIDEO` | 從一或兩張來源圖片產生影片。第一張圖片定義起始影格，選填的第二張圖片定義結束影格。 |
| `REFERENCE_TO_VIDEO` | 使用參考媒體（例如圖片、音訊或影片）產生影片。 |
| `EDIT` | 修改現有的輸入影片。 |
| `EXTEND` | 延伸現有的輸入影片。 |

## VideoContent

影片內容區塊。

| Fields ||
|---|---|
| `mime_type_string` | `string` 彈性的影片 MIME 類型字串，取代 mime_type = 1。注意：GAOS 解析器／序列化器中的自訂邏輯會將其對應至「mime_type」JSON 鍵。 |
| `resolution` | `MediaResolution` 媒體的解析度。 |
| `name` | `string` 此內容區塊的使用者自訂名稱。可由模型在最終回應中參照。 |
| Union field `data_or_uri`. 影片內容。`data_or_uri` can be only one of the following: ||
| `data` | `bytes` 影片內容。 |
| `uri` | `string` 影片的 URI。 |
| Union field `processing`. 模型如何處理此影片以進行理解。`processing` can be only one of the following: ||
| `processing_type` | `Processing` |
| `processing_config` | `MediaProcessing` |

## MediaProcessing

| Fields ||
|---|---|
| Union field `type`. `type` can be only one of the following: ||
| `static` | `StaticMediaProcessing` |

## MimeType

| Enums ||
|---|---|
| `TYPE_UNSPECIFIED` |   |
| `TYPE_MP4` | MP4 影片格式 |
| `TYPE_MPEG` | MPEG 影片格式 |
| `TYPE_MPG` | MPG 影片格式 |
| `TYPE_MOV` | MOV 影片格式 |
| `TYPE_AVI` | AVI 影片格式 |
| `TYPE_X_FLV` | FLV 影片格式 |
| `TYPE_WEBM` | WebM 影片格式 |
| `TYPE_WMV` | WMV 影片格式 |
| `TYPE_3GPP` | 3GPP 影片格式 |
| `TYPE_YT_BEYOND` | YouTube 影片格式（內部） |
| `TYPE_JPEG2000` | JPEG 2000 影片格式 |

## Processing

模型如何處理輸入媒體以進行理解。

| Enums ||
|---|---|
| `PROCESSING_UNSPECIFIED` | 預設。使用模型特定的處理方式（3.5 Pro+ --\> AGENTIC，較舊模型 --\> STATIC） |
| `STATIC` | 固定影格率影格擷取。所有影格都會置於上下文中。 |
| `AGENTIC` | 模型驅動的動態導覽。 |

## StaticMediaProcessing

| Fields ||
|---|---|
| `start_offset` | `Duration` 選填。區段開始時間。以秒的小數數字後接 's' 後置字元表示，例如「10.5s」。必須為非負值。 |
| `end_offset` | `Duration` 選填。區段結束時間。以秒的小數數字後接 's' 後置字元表示，例如「30s」。必須為非負值，且若已設定 `start_offset`，必須大於 `start_offset`。 |
| `fps` | `double` 選填。影片影格率取樣密度。 |

## VideoDelta

| Fields ||
|---|---|
| `mime_type` | `MimeType` |
| `resolution` | `MediaResolution` 媒體的解析度。 |
| Union field `data_or_uri`. `data_or_uri` can be only one of the following: ||
| `data` | `bytes` |
| `uri` | `string` |

## VideoResponseFormat

影片輸出格式的設定。

| Fields ||
|---|---|
| `delivery` | `Delivery` 影片輸出的傳遞模式。 |
| `gcs_uri` | `string` 用來儲存影片輸出的 Cloud Storage URI。若傳遞模式為 URI，則 Vertex 為必填。 |
| `aspect_ratio` | `AspectRatio` 影片輸出的長寬比。 |
| `duration` | `Duration` 影片輸出的持續時間。 |
| `resolution` | `Resolution` 影片輸出解析度。預設為 720p。 |

## AspectRatio

影片輸出支援的長寬比。

| Enums ||
|---|---|
| `ASPECT_RATIO_UNSPECIFIED` | 預設值。此值未使用。 |
| `ASPECT_RATIO_SIXTEEN_BY_NINE` | 16:9 長寬比。 |
| `ASPECT_RATIO_NINE_BY_SIXTEEN` | 9:16 長寬比。 |

## Delivery

影片輸出的傳遞模式。

| Enums ||
|---|---|
| `DELIVERY_UNSPECIFIED` | 預設值。此值未使用。 |
| `INLINE` | 影片資料會在回應中內嵌傳回。 |
| `URI` | 影片資料會以 URI 形式傳回。 |

## Resolution

影片輸出支援的解析度。

| Enums ||
|---|---|
| `RESOLUTION_UNSPECIFIED` | 預設值。此值未使用。 |
| `RESOLUTION_THREE_SIXTY_P` | 360p 解析度。 |
| `RESOLUTION_SEVEN_TWENTY_P` | 720p 解析度。 |
| `RESOLUTION_TEN_EIGHTY_P` | 1080p 解析度。 |
| `RESOLUTION_FOUR_K` | 4K 解析度。 |

## WordInfo

字詞層級 ASR 標註，用於轉錄輸出。包含字詞文字、選填的時間資訊，以及選填的講者歸屬。

| Fields ||
|---|---|
| `text` | `string` 轉錄後的字詞。 |
| `start_offset` | `Duration` 字詞相對於音訊開頭的起始時間位移。當 timestamp_granularities 包含「word」時會提供。 |
| `end_offset` | `Duration` 字詞相對於音訊開頭的結束時間位移。當 timestamp_granularities 包含「word」時會提供。 |
| `speaker` | `string` 選填。此字詞的講者標籤（例如「spk_1」、「spk_2」）。當 TranscriptionConfig 中設定了 diarization_mode 時會提供。 |