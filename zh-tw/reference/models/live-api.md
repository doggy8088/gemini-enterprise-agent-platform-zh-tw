---
title: "即時 API"
original_title: "Live API"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/live-api"
lastmod: "2026-11-24T17:51:08+00:00"
---

> [!NOTE]
> 如要試用可讓您透過 Gemini Live API 使用語音和攝影機與 Gemini 對話的教學課程，請參閱 [`websocket-demo-app`
> 教學課程](https://github.com/GoogleCloudPlatform/generative-ai/tree/main/gemini/multimodal-live-api/websocket-demo-app)。

Gemini Live API 可讓您與 Gemini 進行低延遲的雙向語音和影片互動。使用 Gemini Live API，您可以為終端使用者提供自然、擬人語音對話的體驗，並能使用語音指令中斷模型的回應。Gemini Live API 可處理文字、音訊和影片輸入，並可提供文字和音訊輸出。

如需 Gemini Live API 的詳細資訊，請參閱 [Gemini Live API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api.md.txt)。

## 功能

Gemini Live API 包含下列主要功能：

- **多模態**：模型可以看見、聽見和說話。
- **低延遲即時互動**：模型可以提供快速回應。
- **工作階段記憶體**：模型會保留單一工作階段內所有互動的記憶，並回想先前聽到或看到的資訊。
- **支援函式呼叫、程式碼執行和 Search as a Tool**：您可以將模型與外部服務和資料來源整合。

Gemini Live API 是專為伺服器對伺服器通訊而設計。

對於網頁和行動應用程式，我們建議使用我們合作夥伴 [Daily](https://www.daily.co/products/gemini/multimodal-live-api/) 提供的整合。

## 支援的模型

#### 按一下以展開支援的模型

- [Gemini 3.8 Live](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-live.md.txt)
- [Gemini 3.5 Transcribe](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-transcribe.md.txt)
- [Gemini 3.5 Live Translate](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-live-translate.md.txt) 預覽
- [Gemini 2.5 Flash with Gemini Live API native audio](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-live-api.md.txt)

## 整合指南

本節說明整合如何與 Gemini Live API 搭配運作。

### 工作階段

WebSocket 連線會在用戶端與 Gemini 伺服器之間建立工作階段。

用戶端發起新連線後，工作階段可以交換訊息
與伺服器，以：

- 將文字、音訊或視訊傳送至 Gemini 伺服器。
- 從 Gemini 伺服器接收音訊、文字或函式呼叫請求。

工作階段設定會於連線後的第一則訊息中傳送。工作階段設定包含模型、生成參數、系統指令與工具。

請參閱下列範例設定：

```json

{
  "model": string,
  "generationConfig": {
    "candidateCount": integer,
    "maxOutputTokens": integer,
    "temperature": number,
    "topP": number,
    "topK": integer,
    "presencePenalty": number,
    "frequencyPenalty": number,
    "responseModalities": [string],
    "speechConfig": object
  },

  "systemInstruction": string,
  "tools": [object]
}
```

如需更多資訊，請參閱 [BidiGenerateContentSetup](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/live-api.md.txt#bidigeneratecontentsetup)。

### 傳送訊息

訊息是透過 WebSocket 連線交換的 JSON 格式物件。

若要傳送訊息，用戶端必須在已開啟的 WebSocket 連線上傳送 JSON 物件。該 JSON 物件必須*恰好包含*下列物件集合中的其中一個欄位：

```json

{
  "setup": BidiGenerateContentSetup,
  "clientContent": BidiGenerateContentClientContent,
  "realtimeInput": BidiGenerateContentRealtimeInput,
  "toolResponse": BidiGenerateContentToolResponse,
  "contextUpdate": BidiGenerateContentContextUpdate
}
```

#### 支援的用戶端訊息

請參閱下表所列的支援用戶端訊息：

| 訊息 | 說明 |
|---|---|
| `BidiGenerateContentSetup` | 要在第一則訊息中傳送的工作階段設定 |
| `BidiGenerateContentClientContent` | 由用戶端傳送之目前對話的增量內容更新 |
| `BidiGenerateContentRealtimeInput` | 即時音訊或視訊輸入 |
| `BidiGenerateContentToolResponse` | 對伺服器所傳來 `ToolCallMessage` 的回應 |
| `BidiGenerateContentContextUpdate` | 目前工作階段的系統指令或工具的更新 (Gemini 3.8 Live) |

### 接收訊息

如要從 Gemini 接收訊息，請監聽 WebSocket
的 'message' 事件，然後依照支援的伺服器訊息定義
剖析結果。

請參閱以下內容：

```python
ws.addEventListener("message", async (evt) => {
  if (evt.data instanceof Blob) {
    // Process the received data (audio, video, etc.)
  } else {
    // Process JSON response
  }
});
```

伺服器訊息會有下列物件集合中的 *恰好一個* 欄位：

```json

{
  "setupComplete": BidiGenerateContentSetupComplete,
  "serverContent": BidiGenerateContentServerContent,
  "toolCall": BidiGenerateContentToolCall,
  "toolCallCancellation": BidiGenerateContentToolCallCancellation
  "usageMetadata": UsageMetadata
  "goAway": GoAway
  "sessionResumptionUpdate": SessionResumptionUpdate
  "inputTranscription": BidiGenerateContentTranscription
  "outputTranscription": BidiGenerateContentTranscription
}
```

#### 支援的伺服器訊息

請參閱下表中的支援伺服器訊息：

| 訊息 | 說明 |
|---|---|
| `BidiGenerateContentSetupComplete` | 來自用戶端的 `BidiGenerateContentSetup` 訊息，在設定完成時傳送 |
| `BidiGenerateContentServerContent` | 模型為回應用戶端訊息而產生的內容 |
| `BidiGenerateContentToolCall` | 要求用戶端執行函式呼叫，並以相符的 ID 傳回回應 |
| `BidiGenerateContentToolCallCancellation` | 因使用者中斷模型輸出而取消函式呼叫時傳送 |
| `UsageMetadata` | 迄今工作階段已使用 token 數量的報告 |
| `GoAway` | 目前連線即將終止的訊號 |
| `SessionResumptionUpdate` | 工作階段檢查點，可從中繼續 |
| `BidiGenerateContentTranscription` | 使用者或模型語音的轉錄內容 |

### 增量內容更新

使用增量更新來傳送文字輸入、建立工作階段情境，或
還原工作階段情境。對於較短的情境，您可以傳送逐輪
互動來呈現事件的確切順序。對於較長的情境，
建議提供單一訊息摘要，以釋出
上下文視窗供後續互動使用。

請參閱以下範例情境訊息：

```json
{
  "clientContent": {
    "turns": [
      {
          "parts":[
          {
            "text": ""
          }
        ],
        "role":"user"
      },
      {
          "parts":[
          {
            "text": ""
          }
        ],
        "role":"model"
      }
    ],
    "turnComplete": true
  }
}
```

請注意，雖然內容部分可以是 `functionResponse` 類型，
但不應使用 `BidiGenerateContentClientContent` 來提供
模型發出之函式呼叫的回應。應改用
`BidiGenerateContentToolResponse`。`BidiGenerateContentClientContent` 僅應
用於建立先前的情境，或提供文字輸入至對話。

### 串流音訊和視訊

> [!NOTE]
> 如要查看如何以串流音訊和影片格式使用 Gemini Live API 的範例，
> 請在下列其中一個環境中執行「Getting Started with the Gemini Live API using the Google Gen AI SDK」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)在 Colab 中開啟](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/gemini/multimodal-live-api/intro_multimodal_live_api_genai_sdk.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)在 Colab Enterprise 中開啟](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Fmultimodal-live-api%2Fintro_multimodal_live_api_genai_sdk.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)在
> Agent Platform Workbench 中開啟](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/generative-ai/main/gemini/multimodal-live-api/intro_multimodal_live_api_genai_sdk.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)在 GitHub 上檢視](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/multimodal-live-api/intro_multimodal_live_api_genai_sdk.ipynb)

### 程式碼執行

> [!NOTE]
> 如要查看程式碼執行的範例，
> 請在下列其中一個環境中執行「Intro to Generating and Executing Python Code with Gemini 3」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)在 Colab 中開啟](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/gemini/code-execution/intro_code_execution.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)在 Colab Enterprise 中開啟](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Fcode-execution%2Fintro_code_execution.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)在
> Agent Platform Workbench 中開啟](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/generative-ai/main/gemini/code-execution/intro_code_execution.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)在 GitHub 上檢視](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/code-execution/intro_code_execution.ipynb)

如要進一步瞭解程式碼執行，請參閱
[程式碼執行](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/code-execution.md.txt)。

### 函式呼叫

> [!NOTE]
> 如要查看函式呼叫的範例，
> 請在下列其中一個環境中執行「Intro to Function Calling with the Gemini API」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)在 Colab 中開啟](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/gemini/function-calling/intro_function_calling.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)在 Colab Enterprise 中開啟](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Ffunction-calling%2Fintro_function_calling.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)在
> Agent Platform Workbench 中開啟](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/generative-ai/main/gemini/function-calling/intro_function_calling.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)在 GitHub 上檢視](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/function-calling/intro_function_calling.ipynb)

所有函式都必須在工作階段開始時宣告，方式是將工具定義作為 `BidiGenerateContentSetup` 訊息的一部分傳送。

您可以使用 JSON 定義函式，具體來說，是使用 [OpenAPI 結構定義格式](https://spec.openapis.org/oas/v3.0.3#schemawr) 的 [選取子集](https://ai.google.dev/api/caching#schema)。單一函式宣告可以包含下列參數：

- **name** (string)：函式在 API 呼叫中的
  唯一識別碼。

- **description** (string)：完整說明
  函式的用途與能力。

- **parameters** (object)：定義函式所需的
  輸入資料。

  - **type** (string)：指定整體資料類型，
    例如 object。

  - **properties** (object): 列出個別參數，
    每個參數包含：

    - **type** (string): 參數的資料類型，例如 string、integer、boolean。
    - **description** (string): 清楚說明參數的用途與預期格式。
  - **required** (array): 一個字串陣列，列出
    函式運作時必須具備的參數名稱。

如需使用 curl 指令的函式宣告程式碼範例，請參閱
[使用 Gemini API 進行函式呼叫](https://ai.google.dev/gemini-api/docs/function-calling#function-calling-curl-samples)。
如需建立函式宣告的範例，並使用
Gemini API SDK，請參閱 [函式呼叫
教學課程](https://ai.google.dev/gemini-api/docs/function-calling/tutorial)。

從單一提示詞，模型可以產生多個函式呼叫，以及
串接其輸出所需的程式碼。此程式碼會在
沙箱環境中執行，產生後續的 `BidiGenerateContentToolCall`
訊息。執行會暫停，直到每個函式呼叫的結果
可供使用，以確保依序處理。

用戶端應以 `BidiGenerateContentToolResponse` 回應。

如要進一步瞭解，請參閱 [函式呼叫
簡介](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/function-calling)。

### 音訊格式

請參閱
[支援的音訊格式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api.md.txt#supported-audio-formats)清單。

### 系統指令

您可以提供系統指令，以更妥善控制模型輸出，
並指定音訊回應的語氣與情緒。

系統指令會在
工作階段開始時的設定訊息中設定，並在互動開始前新增至提示詞。除非您更新系統指令，否則它們會
在工作階段的其餘時間持續生效。

使用 Gemini 3.8 Live 時，您可以在工作階段期間
透過 `BidiGenerateContentContextUpdate` 訊息取代系統指令與工具。詳情
請參閱
[使用 Gemini 3.8 Live 更新系統指令與工具](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/start-manage-session.md.txt#update-context-3-8-live)。
若要在工作階段期間為模型提供進一步輸入，請使用增量
內容更新。

### 中斷

使用者可以隨時中斷模型的輸出。當
語音活動偵測 (VAD) 偵測到中斷時，正在進行的
生成會被取消並捨棄。只有已傳送
給用戶端的資訊會保留在工作階段歷史記錄中。伺服器接著
傳送 `BidiGenerateContentServerContent` 訊息來回報中斷。

此外，Gemini 伺服器會捨棄任何待處理的
函式呼叫，並傳送一則 `BidiGenerateContentServerContent` 訊息，其中包含
已取消呼叫的 ID。

### 語音

若要指定語音，請在 `speechConfig` 物件內設定 `voiceName`，
作為[工作階段設定](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/live-api.md.txt#sessions)的一部分。

請參閱下列 `speechConfig` 物件的 JSON 表示法：

```json
{
  "voiceConfig": {
    "prebuiltVoiceConfig": {
      "voiceName": "VOICE_NAME"
    }
  }
}
```

如要查看支援的語音清單，請參閱
[變更語音和語言設定](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api.md.txt#voice-settings)。

## 限制

規劃專案時，請考慮 Gemini Live API 和 Gemini 2.0 的下列限制。

### 用戶端驗證

Gemini Live API 僅提供伺服器對伺服器驗證，不建議供用戶端直接使用。用戶端輸入應透過中繼應用程式伺服器轉送，以便與 Gemini Live API 進行安全驗證。

### 工作階段持續時間上限

對話工作階段的預設長度上限為 10 分鐘。如需
更多資訊，請參閱[工作階段長度](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api.md.txt#session_length)。

### 影片影格率

當您將影片串流至模型時，系統會以每秒 1 個影格 (FPS) 處理。這使得此 API 不適合需要分析快速變化影片的使用情境，例如高速運動賽事中的即時賽況播報。

### 語音活動偵測 (VAD)

預設情況下，模型會自動對連續的音訊輸入串流執行語音活動偵測 (VAD)。VAD 可透過
[`RealtimeInputConfig.AutomaticActivityDetection`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/live-api.md.txt#google.cloud.aiplatform.v1beta1.RealtimeInputConfig.FIELDS.google.cloud.aiplatform.v1beta1.RealtimeInputConfig.AutomaticActivityDetection.google.cloud.aiplatform.v1beta1.RealtimeInputConfig.automatic_activity_detection)
欄位來設定，該欄位屬於[設定訊息](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/live-api.md.txt#bidigeneratecontentsetup)。

當音訊串流暫停超過一秒（例如，
使用者關閉麥克風）時，系統會傳送 `AudioStreamEnd`
事件，以清除任何已快取的音訊。用戶端可以隨時恢復傳送
音訊資料。

或者，也可以關閉自動 VAD，方法是設定
`RealtimeInputConfig.AutomaticActivityDetection.disabled` 為 `true`，並在設定
訊息中。在此設定中，用戶端負責偵測使用者
語音並傳送
[`ActivityStart`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/live-api.md.txt#google.cloud.aiplatform.v1beta1.BidiGenerateContentRealtimeInput.FIELDS.google.cloud.aiplatform.v1beta1.BidiGenerateContentRealtimeInput.ActivityStart.google.cloud.aiplatform.v1beta1.BidiGenerateContentRealtimeInput.activity_start)
和 [`ActivityEnd`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/live-api.md.txt#google.cloud.aiplatform.v1beta1.BidiGenerateContentRealtimeInput.FIELDS.google.cloud.aiplatform.v1beta1.BidiGenerateContentRealtimeInput.ActivityEnd.google.cloud.aiplatform.v1beta1.BidiGenerateContentRealtimeInput.activity_end)
訊息於適當時機。此設定不會傳送 `AudioStreamEnd`。
串流中斷會改由
`ActivityEnd` 訊息標示。

### 其他限制

不支援手動端點偵測。

音訊輸入與音訊輸出會對模型使用函式呼叫的能力造成負面影響。

### Token 計數

不支援 Token 計數。

### 速率限制

以下速率限制適用：

- 每個專案 5,000 個並行工作階段
- 每分鐘 4M tokens

## 訊息與事件

### BidiGenerateContentClientContent

由用戶端傳送的目前對話增量更新。這裡的所有內容都會無條件附加到對話歷史記錄，並做為提示詞的一部分，供模型產生內容。

這裡的訊息會中斷任何目前的模型生成。

| 欄位 ||
|---|---|
| `turns[]` | `Content` 選用。附加至目前與模型對話的內容。對於單輪查詢，這是單一執行個體。對於多輪查詢，這是重複欄位，包含對話歷史與最新請求。 |
| `turn_complete` | `bool` 選用。若為 true，表示伺服器內容生成應從目前累積的提示詞開始。否則，伺服器會等待其他訊息後再開始生成。 |

### BidiGenerateContentContextUpdate

目前工作階段上下文的更新。

只有已設定的欄位會更新。

更新保證會與其餘輸入*依序*處理。

| Fields ||
|---|---|
| `tools` | `Tools` 選用。更新後的工具清單，供模型用來產生後續回應。如有設定，這份清單會取代先前提供的工具。工具屬於模型前置內容的一部分，因此更新工具會使前綴快取失效。用戶端只有在絕對必要時才應更新這個欄位，因為這可能會影響模型產生的效能。 |
| `system_instruction` | `Content` 選用。模型的更新後系統指令。如有設定，會覆寫 `BidiGenerateContentSetup.system_instruction`。系統指令屬於模型前置內容的一部分，因此更新系統指令會使前綴快取失效。用戶端只有在絕對必要時才應更新這個欄位，因為這可能會影響模型產生的效能。 |

### 工具

工具清單的包裝器。

這個包裝器存在的原因是，單純的 `repeated Tool` 欄位無法區分「不傳送工具更新」與「清除所有工具」：未設定的 repeated 欄位和空的 repeated 欄位在傳輸時看起來完全相同。將清單包裝在訊息中會加入存在位元，因此這兩種情況會變成： - `tools` 欄位未設定：不更新；保留先前提供的工具。 - `tools` 欄位已設定（即使是空清單）：以提供的清單取代目前的工具，該清單可以是空的，以清除所有工具。

| Fields ||
|---|---|
| `tools[]` | `Tool` 選用。模型可用來產生下一個回應的工具清單。 |

### BidiGenerateContentRealtimeInput

即時傳送的使用者輸入。

這與 `ClientContentUpdate` 有幾點不同：

- 可持續傳送而不中斷模型生成。
- 如果需要混合並交錯使用 `ClientContentUpdate` 與 `RealtimeUpdate` 的資料，伺服器會嘗試最佳化以提供最佳回應，但不提供任何保證。
- 回合結束不會明確指定，而是從使用者活動推導而來（例如語音結束）。
- 即使在回合結束之前，資料也會以增量方式處理，以最佳化模型快速開始回應。
- 一律假設為使用者的輸入（不能用來填入對話歷史記錄）。

| Fields ||
|---|---|
| `media_chunks[]` | `Blob` 選填。媒體輸入的內嵌位元組資料。 |
| `audio` | `Blob` 選填。這些會構成即時音訊輸入串流。 |
| `video` | `Blob` 選填。這些會構成即時影片輸入串流。 |
| `activity_start` | `ActivityStart` 選填。標記使用者活動的開始。只有在自動（即伺服器端）活動偵測停用時，才能傳送此項目。 |
| `activity_end` | `ActivityEnd` 選填。標記使用者活動的結束。只有在自動（即伺服器端）活動偵測停用時，才能傳送此項目。 |
| `audio_stream_end` | `bool` 選填。表示音訊串流已結束，例如因為麥克風已關閉。只有在啟用自動活動偵測（此為預設）時，才應傳送此項目。用戶端可透過傳送音訊訊息重新開啟串流。 |
| `text` | `string` 選填。這些會構成即時文字輸入串流。 |

### ActivityEnd

此型別沒有欄位。
標記使用者活動的結束。

### ActivityStart

此型別沒有欄位。
此訊息中的欄位一次只能設定一個。標示使用者活動的開始。

### BidiGenerateContentServerContent

由模型回應用戶端訊息所產生的增量伺服器更新。

內容會盡可能快速地產生，而非即時產生。用戶端可以選擇緩衝內容，並即時播放。

| 欄位 ||
|---|---|
| `turn_complete` | `bool` 僅供輸出。若為 true，表示模型已完成產生。只有在回應其他用戶端訊息時才會開始產生。可與 `content` 一起設定，表示 `content` 是該回合中的最後一個。 |
| `interrupted` | `bool` 僅供輸出。若為 true，表示有用戶端訊息中斷了目前的模型產生。若用戶端正在即時播放內容，這是停止並清空目前佇列的良好訊號。若用戶端正在即時播放內容，這是停止並清空目前播放佇列的良好訊號。 |
| `generation_complete` | `bool` 僅供輸出。若為 true，表示模型已完成產生。當模型在產生期間遭到中斷時，中斷的回合中不會有 'generation_complete' 訊息，而是會經歷 'interrupted \> turn_complete'。當模型採用即時播放時，generation_complete 與 turn_complete 之間會有延遲，這是因為模型等待播放完成所致。 |
| `grounding_metadata` | `GroundingMetadata` 僅供輸出。中繼資料會指定用來接地所產生內容的來源。 |
| `input_transcription` | `Transcription` 選填。輸入轉錄。轉錄獨立於模型回合，這表示它不暗示轉錄與模型回合之間有任何順序。 |
| `output_transcription` | `Transcription` 選填。輸出轉錄。轉錄獨立於模型回合，這表示它不暗示轉錄與模型回合之間有任何順序。 |
| `turn_complete_reason` | `TurnCompleteReason` 僅供輸出。回合完成的原因。 |
| `speech_state` | `SpeechState` 僅供輸出。表示 `realtime_input.audio` 上語音偵測的目前狀態。若狀態未變更，則未設定或為零。 |
| `interim_input_transcription` | `Transcription` 選填。在使用者說話時更新的低延遲暫時轉錄。 |
| `interaction_status` | `InteractionStatus` 僅供輸出。即時工作階段的目前活動狀態。一律會與 `turn_complete` 一起傳送。 |
| `model_turn` | `Content` 僅供輸出。模型在目前與使用者的對話中，做為其中一部分所產生的內容。 |

### InteractionStatus

即時工作階段的各種活動狀態。這個欄位一律會與 `turn_complete` 一起傳送，用來指出伺服器是否已完成所有處理。

| 列舉 ||
|---|---|
| `INTERACTION_STATUS_UNSPECIFIED` | 未指定的互動狀態。 |
| `IN_PROGRESS` | 伺服器仍在積極處理使用者輸入或執行背景推理。可能會有更多模型輸出。 |
| `REQUIRES_ACTION` | 已淘汰：請改用 IDLE。伺服器已完成所有處理與背景推理。 > [!WARNING] > 此項目已淘汰！ |
| `IDLE` | 伺服器已完成所有處理與背景推理。 |

### SpeechState

伺服器端語音偵測的不同狀態。

| 列舉 ||
|---|---|
| `SPEECH_STATE_UNSPECIFIED` | 未指定的語音狀態。如果語音狀態正在變更，則會設定為其他值的其中一個。 |
| `NON_SPEECH` | 未偵測到語音。 |
| `SPEECH` | 偵測到語音。 |

### 轉錄

音訊轉錄訊息。

| 欄位 ||
|---|---|
| `text` | `string` 選用。轉錄文字。 |
| `finished` | `bool` 選用。指出轉錄是否完成。 |

### TurnCompleteReason

回合完成的原因。

| 列舉 ||
|---|---|
| `TURN_COMPLETE_REASON_UNSPECIFIED` | 未指定原因。 |
| `MALFORMED_FUNCTION_CALL` | 模型產生的函式呼叫無效。 |
| `RESPONSE_REJECTED` | 回應遭模型拒絕。 |
| `NEED_MORE_INPUT` | 需要使用者提供更多輸入。 |
| `PROHIBITED_INPUT_CONTENT` | 與輸入安全相關的完成原因。複製自 learning/genai/beyond/recipe_runner/finish_reason.proto:FinishReason。輸入內容遭到禁止。 |
| `IMAGE_PROHIBITED_INPUT_CONTENT` | 輸入圖片包含禁止的內容。 |
| `INPUT_TEXT_CONTAIN_PROMINENT_PERSON_PROHIBITED` | 輸入文字包含知名人物參照。 |
| `INPUT_IMAGE_CELEBRITY` | 輸入圖片包含名人。 |
| `INPUT_IMAGE_PHOTO_REALISTIC_CHILD_PROHIBITED` | 輸入圖片包含照片擬真的兒童。 |
| `INPUT_TEXT_NCII_PROHIBITED` | 輸入文字包含 NCII 內容。 |
| `INPUT_OTHER` | 其他輸入安全問題。 |
| `INPUT_IP_PROHIBITED` | 輸入包含 IP 侵權。 |
| `BLOCKLIST` | 輸入符合封鎖清單。 |
| `UNSAFE_PROMPT_FOR_IMAGE_GENERATION` | 輸入對圖片生成不安全。 |
| `GENERATED_IMAGE_SAFETY` | 與輸出安全相關的完成原因。複製自 learning/genai/beyond/recipe_runner/finish_reason.proto:FinishReason。生成的圖片未通過安全檢查。 |
| `GENERATED_CONTENT_SAFETY` | 生成的內容未通過安全檢查。 |
| `GENERATED_AUDIO_SAFETY` | 生成的音訊未通過安全檢查。 |
| `GENERATED_VIDEO_SAFETY` | 生成的影片未通過安全檢查。 |
| `GENERATED_CONTENT_PROHIBITED` | 生成的內容遭到禁止。 |
| `GENERATED_CONTENT_BLOCKLIST` | 生成的內容符合封鎖清單。 |
| `GENERATED_IMAGE_PROHIBITED` | 生成的圖片遭到禁止。 |
| `GENERATED_IMAGE_CELEBRITY` | 生成的圖片包含名人。 |
| `GENERATED_IMAGE_PROMINENT_PEOPLE_DETECTED_BY_REWRITER` | 生成的圖片包含由改寫器偵測到的知名人物。 |
| `GENERATED_IMAGE_IDENTIFIABLE_PEOPLE` | 生成的圖片包含可辨識的人物。 |
| `GENERATED_IMAGE_MINORS` | 生成的圖片包含未成年人。 |
| `OUTPUT_IMAGE_IP_PROHIBITED` | 生成的圖片包含 IP 侵權。 |
| `GENERATED_OTHER` | 其他生成內容問題。 |
| `MAX_REGENERATION_REACHED` | 已達到重新生成次數上限。 |

### BidiGenerateContentSetup

要在第一個也是唯一第一個用戶端訊息中傳送的訊息。包含將在整個串流工作階段期間適用的設定。

用戶端應等待 `BidiGenerateContentSetupComplete` 訊息後，再傳送任何其他訊息。

| 欄位 ||
|---|---|
| `model` | `string` 必填。發布者模型的完整名稱。發布者模型格式：`projects/{project}/locations/{location}/publishers/\*/models/\*` |
| `generation_config` | `GenerationConfig` 選用。生成設定。不支援以下欄位： - `response_logprobs` - `response_mime_type` - `logprobs` - `response_schema` - `stop_sequence` - `routing_config` - `audio_timestamp` |
| `system_instruction` | `Content` 選用。使用者為模型提供的系統指令。注意：各部分只應使用文字，且每個部分的內容會位於不同段落。 |
| `tools[]` | `Tool` 選用。模型可用於生成下一個回應的 `Tools` 清單。`Tool` 是一段程式碼，可讓系統與外部系統互動，以執行模型知識與範圍以外的動作或一組動作。 |
| `session_resumption` | `SessionResumptionConfig` 選用。設定工作階段恢復機制。若包含此欄位，伺服器會定期將 `SessionResumptionUpdate` 訊息傳送給用戶端。 |
| `context_window_compression` | `ContextWindowCompressionConfig` 選用。設定上下文視窗壓縮機制。若包含此欄位，伺服器會壓縮上下文視窗以符合指定長度。 |
| `realtime_input_config` | `RealtimeInputConfig` 選用。設定即時輸入的處理方式。 |
| `input_audio_transcription` | `AudioTranscriptionConfig` 選用。設定輸入音訊的轉錄，其會與輸入音訊的語言一致。 |
| `output_audio_transcription` | `AudioTranscriptionConfig` 選用。設定輸出音訊的轉錄，其會與為輸出音訊指定的語言代碼一致。 |
| `explicit_vad_signal` | `bool` 選用。指出伺服器是否將內建的 VAD 訊號傳送給使用者。 |
| `proactivity` | `ProactivityConfig` 選用。設定模型的主動性。這可讓模型主動回應輸入，並忽略不相關的輸入。 |
| `avatar_config` | `AvatarConfig` 選用。影片生成的設定。 |
| `safety_settings[]` | `SafetySetting` 選用。用於封鎖不安全內容的安全性設定清單。 |
| `history_config` | `HistoryConfig` 選用。對話歷史的設定。 |
| `labels` | `map<string, string>` 選用。請求中使用者定義的中繼資料標籤。僅用於計費與報表。標籤鍵與值長度不得超過 63 個字元（Unicode 碼點），且只能包含小寫字母、數字字元、底線與破折號。允許使用國際字元。標籤值為選用。標籤鍵必須以字母開頭。 |

### AudioTranscriptionConfig

音訊轉錄設定。

| 欄位 ||
|---|---|
| `language_codes[]` | `string` 選用。提供有關音訊中出現哪些語言的提示的 BCP-47 語言代碼。若省略或留空，預設為自動語言偵測。 |
| `adaptation_phrases[] (deprecated)` | `string` > [!WARNING] > 這個項目已淘汰！選用。已淘汰：請改用 `custom_vocabulary`。用於語音調適的詞語清單，可讓語音辨識模型偏向改善這些特定詞語的辨識。 |
| `custom_vocabulary[]` | `string` 選用。自訂詞彙的詞語清單，可讓語音辨識模型偏向辨識特定詞語。 |
| `mode` | `Mode` 選用。設定轉錄模式。支援的值：`VERBATIM`、`SMART`。若未指定，預設為 `VERBATIM` 轉錄。在 `SMART` 模式下，模型會移除不流暢現象（移除填充詞、重複和不順的開頭）、進行輕度文法清理、自動格式化（段落、項目符號、編號清單），並執行小幅使用者編輯（行內自我修正）。時間戳記和說話者分離與 `SMART` 模式不相容。 |
| Union field `language_config`。已淘汰：請改用頂層 `language_codes`。`language_config` 只能是下列其中一個： ||
| `language_auto (deprecated)` | `LanguageAuto` > [!WARNING] > 這個項目已淘汰！選用。已淘汰：請改用頂層 `language_codes`。模型會自動偵測語言。 |
| `language_hints (deprecated)` | `LanguageHints` > [!WARNING] > 這個項目已淘汰！選用。已淘汰：請改用頂層 `language_codes`。指定音訊中的一或多種語言。 |

### LanguageAuto

此類型沒有欄位。

> [!WARNING]
> 這個項目已淘汰！

已淘汰：請改用頂層 `language_codes`。表示應自動偵測音訊的語言。

### LanguageHints

> [!WARNING]
> 這個項目已淘汰！

已淘汰：請改用頂層 `language_codes`。提供模型提示，指出音訊中可能出現哪些語言。

| 欄位 ||
|---|---|
| `language_codes[] (deprecated)` | `string` > [!WARNING] > 此項目已淘汰！必填。已淘汰：請改用頂層 `language_codes`。BCP-47 語言代碼。至少須指定一個。 |

### 模式

轉錄模式。

| 列舉 ||
|---|---|
| `MODE_UNSPECIFIED` | 未指定轉錄模式。 |
| `VERBATIM` | 逐字轉錄模式。 |
| `SMART` | 智慧轉錄模式。 |

### BidiGenerateContentSetupComplete

傳送此訊息以回應來自用戶端的 `BidiGenerateContentSetup` 訊息。

| 欄位 ||
|---|---|
| `session_id` | `string` 僅供輸出。此工作階段的工作階段 ID。 |

### BidiGenerateContentToolCall

請求用戶端執行 `function_calls`，並傳回具有相符 `id` 的回應。

| 欄位 ||
|---|---|
| `function_calls[]` | `FunctionCall` 僅供輸出。要執行的函式呼叫。 |

### BidiGenerateContentToolCallCancellation

通知用戶端：先前發出且帶有指定 `id`s 的 `ToolCallMessage` 應該未執行，且應取消。若這些工具呼叫有副作用，用戶端可以嘗試復原這些工具呼叫。此訊息僅在用戶端中斷伺服器回合時發生。

| 欄位 ||
|---|---|
| `ids[]` | `string` 僅供輸出。要取消的工具呼叫的 ID。 |

### BidiGenerateContentToolResponse

用戶端對從伺服器收到的 `ToolCall` 所產生的回應。個別 `FunctionResponse` 物件會依 `id` 欄位與對應的 `FunctionCall` 物件配對。

請注意，在一元與伺服器串流的 GenerateContent API 中，函式呼叫是透過交換 `Content` 部分來進行；而在雙向 GenerateContent API 中，函式呼叫則是透過這組專用訊息來進行。

| 欄位 ||
|---|---|
| `function_responses[]` | `FunctionResponse` 選用。函式呼叫的回應。 |

## 後續步驟

- 使用 [Google Gen AI SDK](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/get-started-sdk.md.txt)、[WebSockets](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/get-started-websocket.md.txt) 或 [ADK](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/get-started-adk.md.txt) 開始使用 Gemini Live API。
- 進一步瞭解[函式呼叫](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/function-calling)。
- 如需範例，請參閱[函式呼叫參考資料](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/function-calling)。