---
title: "方法：projects.locations.interactions.createStream"
original_title: "Method: projects.locations.interactions.createStream"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.interactions/createStream"
lastmod: "2026-11-16T17:38:26+00:00"
---

**完整名稱**：projects.locations.interactions.createStream

建立互動並串流回應。

### 端點

post `https://{service-endpoint}/v1beta1/projects/*/locations/*/interactions:createStream`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest.md.txt#rest_endpoints)。

### 請求主體

請求主體包含以下結構的資料：
欄位 `stream` `boolean` 僅供輸入。是否串流互動。
`store` `boolean` 僅供輸入。是否儲存回應與請求以供日後擷取。
`interaction.id` `string` 必填。僅供輸出。互動完成的唯一識別碼。
`interaction.status` ``enum (`Status`)`` 必填。僅供輸出。互動的狀態。
`interaction.created` `string` 必填。僅供輸出。回應建立的時間，採用 ISO 8601 格式（YYYY-MM-DDThh:mm:ssZ）。
`interaction.updated` `string` 必填。僅供輸出。回應最後更新的時間，採用 ISO 8601 格式（YYYY-MM-DDThh:mm:ssZ）。
`interaction.systemInstruction` `string` 互動的系統指示。
`interaction.tools[].function.name` `string` 函式的名稱。
`interaction.tools[].function.description` `string` 函式的說明。
`interaction.stepList.steps[].toolCall.id` `string` 必填。此特定工具呼叫的唯一 ID。
`interaction.stepList.steps[].toolCall.signature` `string (bytes format)` 後端驗證用的簽章雜湊。

Base64 編碼的字串。
`interaction.stepList.steps[].toolCall.functionCall.name` `string` 必填。要呼叫的工具名稱。
`interaction.stepList.steps[].toolCall.functionCall.arguments` ``object (`Struct`)`` 必填。要傳遞給函式的引數。
`interaction.stepList.steps[].toolCall.codeExecutionCall.arguments.language` ``enum (`Language`)`` `code` 的程式語言。
`interaction.stepList.steps[].toolCall.codeExecutionCall.arguments.code` `string` 要執行的程式碼。
`interaction.usage` ``object (`Usage`)`` 僅供輸出。互動請求的 token 用量統計資料。
`interaction.responseModalities[]
(deprecated)` ``enum (`ResponseModality`)`` 回應要求的模態（TEXT、IMAGE、AUDIO）。
`interaction.responseMimeType
(deprecated)` `string` 回應的 MIME 類型。若已設定 responseFormat，則必須提供此欄位。
`interaction.previousInteractionId` `string` 前一次互動的 ID（如有）。
`interaction.modelInteraction.model` `string` 用於產生完成的 `Model` 名稱。
`interaction.modelInteraction.generationConfig.temperature
(deprecated)` `number` 控制輸出的隨機程度。
`interaction.modelInteraction.generationConfig.topP
(deprecated)` `number` 取樣時要考量的 token 最大累積機率。
`interaction.modelInteraction.generationConfig.seed` `integer` 解碼時用於重現結果的種子。
`interaction.modelInteraction.generationConfig.stopSequences[]` `string` 會停止輸出互動的字元序列清單。
`interaction.modelInteraction.generationConfig.thinkingLevel` ``enum (`ThinkingLevel`)`` 模型應產生的思考 token 等級。
`interaction.modelInteraction.generationConfig.thinkingSummaries` ``enum (`ThinkingSummaries`)`` 是否在回應中納入思考摘要。
`interaction.modelInteraction.generationConfig.maxOutputTokens` `integer` 回應中要納入的 token 數量上限。
`interaction.modelInteraction.generationConfig.imageConfig
(deprecated)` ``object (`ImageConfig`)`` 圖片互動的設定。
`interaction.modelInteraction.generationConfig.videoConfig` ``object (`VideoConfig`)`` 影片產生的設定。
`interaction.modelInteraction.generationConfig.transcriptionConfig` ``object (`TranscriptionConfig`)`` 選填。語音辨識（轉錄）的設定。若有此設定，即啟用 ASR。
`interaction.environmentId` `string` 僅供輸出。互動的環境 ID。僅在請求中設定環境設定時才會填入。
`interaction.steps[]` ``object (`Step`)`` 必填。僅供輸出。組成互動的步驟（納入回應時）。
`interaction.safetySettings[]` ``object (`SafetySetting`)`` 互動的安全設定。
`interaction.labels` `map (key: string, value: string)` 請求的使用者定義中繼資料標籤。

標籤鍵與值的長度不得超過 63 個字元（Unicode 碼位），且只能包含小寫字母、數字字元、底線與連字號。允許使用國際字元。標籤值為選填。標籤鍵必須以字母開頭。
`interaction.errors[]` ``object (`Error`)`` 僅供輸出。記錄在互動上的診斷錯誤／平台錯誤。
`background` `boolean` 僅供輸入。是否在背景執行模型互動。
`kind` `Union type` 值的種類。以下為互斥欄位清單。在回應中最多只會設定其中一個欄位：`interaction.tools[].function.parameters.nullValue` `null` 代表 null 值。
`interaction.tools[].function.parameters.numberValue` `number` 代表 double 值。
`interaction.tools[].function.parameters.stringValue` `string` 代表字串值。
`interaction.tools[].function.parameters.boolValue` `boolean` 代表布林值。
`interaction.tools[].function.parameters.structValue` ``object (`Struct`)`` 代表結構化值。
`interaction.tools[].function.parameters.listValue` ``object (`ListValue`)`` 代表重複的 `value`。
`interaction.tools[].function.parameters.contentValue` ``object (`Content`)`` 代表複合內容（文字、圖片等）。
互斥欄位結束。 `type` `Union type` 要使用的工具。以下為互斥欄位清單。在回應中最多只會設定其中一個欄位：`interaction.tools[].function` ``object (`Function`)`` 模型可使用的函式。
`interaction.tools[].codeExecution` ``object (`CodeExecution`)`` 模型可用來執行程式碼的工具。
`interaction.tools[].urlContext` ``object (`UrlContext`)`` 模型可用來擷取網址上下文的工具。
`interaction.tools[].computerUse` ``object (`ComputerUse`)`` 支援模型直接與電腦互動的工具。
`interaction.tools[].mcpServer` ``object (`McpServer`)`` MCPServer 是模型可呼叫以執行動作的伺服器。
`interaction.tools[].googleSearch` ``object (`GoogleSearch`)`` 模型可用來搜尋 Google 的工具。
`interaction.tools[].fileSearch` ``object (`FileSearch`)`` 模型可用來搜尋檔案的工具。
`interaction.tools[].googleMaps` ``object (`GoogleMaps`)`` 模型可用來搜尋 Google 地圖的工具。
`interaction.tools[].retrieval` ``object (`Retrieval`)`` 模型可用來擷取檔案的工具。
互斥欄位結束。 `input` `Union type` 互動的輸入。以下為互斥欄位清單。在回應中最多只會設定其中一個欄位：`interaction.contentList
(deprecated)` ``object (`ContentList`)`` 互動的輸入。
`interaction.stringContent` `string` 互動的字串輸入，將以單一文字輸入處理。
`interaction.turnList
(deprecated)` ``object (`TurnList`)`` 互動的回合。
`interaction.stepList` ``object (`StepList`)`` 僅供輸入。互動的步驟。
`interaction.content` ``object (`Content`)`` 互動的內容。
互斥欄位結束。 `type` `Union type` 以下為互斥欄位清單。在回應中最多只會設定其中一個欄位：`interaction.stepList.steps[].thought` ``object (`ThoughtStep`)`` `interaction.stepList.steps[].toolCall` ``object (`ToolCallStep`)`` `interaction.stepList.steps[].toolResult` ``object (`ToolResultStep`)`` `interaction.stepList.steps[].userInput` ``object (`UserInputStep`)`` 請勿使用 -- 僅供第三方 JSON 使用
`interaction.stepList.steps[].modelOutput` ``object (`ModelOutputStep`)`` `interaction.stepList.steps[].text
(deprecated)` ``object (`LegacyTextContent`)`` `interaction.stepList.steps[].image
(deprecated)` ``object (`LegacyImageContent`)`` `interaction.stepList.steps[].audio
(deprecated)` ``object (`LegacyAudioContent`)`` `interaction.stepList.steps[].document
(deprecated)` ``object (`LegacyDocumentContent`)`` `interaction.stepList.steps[].video
(deprecated)` ``object (`LegacyVideoContent`)`` 互斥欄位結束。 `type` `Union type` 以下為互斥欄位清單。在回應中最多只會設定其中一個欄位：`interaction.stepList.steps[].toolCall.functionCall` ``object (`FunctionCallStep`)`` `interaction.stepList.steps[].toolCall.codeExecutionCall` ``object (`CodeExecutionCallStep`)`` `interaction.stepList.steps[].toolCall.urlContextCall` ``object (`UrlContextCallStep`)`` `interaction.stepList.steps[].toolCall.mcpServerToolCall` ``object (`McpServerToolCallStep`)`` `interaction.stepList.steps[].toolCall.googleSearchCall` ``object (`GoogleSearchCallStep`)`` `interaction.stepList.steps[].toolCall.fileSearchCall` ``object (`FileSearchCallStep`)`` `interaction.stepList.steps[].toolCall.googleMapsCall` ``object (`GoogleMapsCallStep`)`` `interaction.stepList.steps[].toolCall.retrievalCall` ``object (`RetrievalCallStep`)`` 互斥欄位結束。 `response_format_config` `Union type` 強制產生的回應為符合此欄位指定 JSON 結構描述的 JSON 物件。以下為互斥欄位清單。在回應中最多只會設定其中一個欄位：`interaction.responseFormatList` ``object (`ResponseFormatList`)`` `interaction.responseFormatSingleton` ``object (`ResponseFormat`)`` 互斥欄位結束。 `tool_choice` `Union type` 工具選擇設定。以下為互斥欄位清單。在回應中最多只會設定其中一個欄位：`interaction.modelInteraction.generationConfig.toolChoiceMode` ``enum (`ToolChoiceType`)`` 工具選擇的模式。
`interaction.modelInteraction.generationConfig.toolChoiceConfig` ``object (`ToolChoiceConfig`)`` 工具選擇的設定。
互斥欄位結束。 `request_type` `Union type` 互動的請求類型。以下為互斥欄位清單。在回應中最多只會設定其中一個欄位：`interaction.modelInteraction` ``object (`ModelInteraction`)`` 使用模型產生完成的互動。
`interaction.agentInteraction` ``object (`AgentInteraction`)`` 使用代理產生完成的互動。
互斥欄位結束。 `environment` `Union type` 互動的環境設定。可以是指定遠端環境來源的物件，或是參照現有環境 ID 的字串。以下為互斥欄位清單。在回應中最多只會設定其中一個欄位：`interaction.envId` `string` 互動的環境 ID。可為 'remote' 以使用預設環境。
`interaction.remoteEnvironment` ``object (`EnvironmentConfig`)`` `interaction.localEnvironment` ``object (`LocalEnvironmentConfig`)`` 代理程式的環境位於用戶端連線上：其內建環境作業（檔案系統作業與執行命令）會交由用戶端執行，而非在伺服器管理的沙箱中執行。與 `remoteEnvironment` 互斥。（與用戶端宣告的函式工具無關，這些工具無論此欄位為何，一律在用戶端執行。）
互斥欄位結束。

### 回應主體

若成功，回應主體包含 `InteractionStreamingEvent` 執行個體的串流。

### IAM 權限

在 `parent` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.interactions.create`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。
