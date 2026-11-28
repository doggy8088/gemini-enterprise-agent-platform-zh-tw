---
title: "非同步函式呼叫"
original_title: "Asynchronous Function Calling"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/asynchronous-function-calling"
lastmod: "2026-11-20T00:25:16+00:00"
---

在建構即時語音代理程式時，某些函式呼叫可能會阻擋模型的執行，導致音訊串流陷入沉默，讓使用者在寂靜中等待。Gemini Live API 的所有函式呼叫預設都是非阻擋式的，讓您可以
[執行函式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/function-calling.md.txt)
並與主要對話流程平行進行。這個過程稱為*非同步
函式呼叫*。您的後端可以在背景處理繁重的工作，例如查詢即時航班價格或查詢複雜的外部 API，同時模型仍能持續聆聽、說話，並
與使用者自然對話。Gemini Live API 讓函式呼叫在背景處理，不會打斷使用者與模型的互動，從而實現更流暢、即時的互動體驗。

非同步函式呼叫讓您能完成預約、設定提醒或擷取資料等工作，不必暫停對話。
例如，使用者可以提出訂機票的請求，並在預訂於背景處理的同時，立即詢問天氣資訊。


> [!NOTE]
> 如需瞭解詳情，
> 請在下列其中一個環境中執行「Asynchronous Function Calling」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)Open in Colab](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/gemini/multimodal-live-api/intro_async_function_calling.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)Open in Colab Enterprise](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Fmultimodal-live-api%2Fintro_async_function_calling.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)Open
> in Agent Platform Workbench](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/generative-ai/main/gemini/multimodal-live-api/intro_async_function_calling.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)View on GitHub](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/multimodal-live-api/intro_async_function_calling.ipynb)

## 非同步函式呼叫範例

這個範例示範使用者預訂航班，並在 `book_ticket` 函式於背景非同步執行時詢問紐約現在的時間：

```text
User: Please book the 2:00 PM flight to New York for me.

Model: function_call: {name: "book_ticket"}
//(The "book_ticket" function call is sent to the client.)
//(Right after the "book_ticket" function call is received, the client sends a text message to the model: "repeat this sentence 'I'm booking your ticket now, please wait.'")
//(The client runs the function call asynchronously in the background.)
Model: I'm booking your ticket now, please wait.

User: What is the current time in New York?

Model: The current time in New York is 12:00pm.

//(Once the book_ticket function finishes, the client sends the result.)
Function_response: {name: "book_ticket", response: {booking_status: "booked"}}

Model: Your flight has been booked. Expect a confirmation text on your phone within 5 minutes.
```

## 實作非同步函式呼叫

本節提供一系列使用 Python 版 Agent Platform SDK 的範例，建構一個運用
Gemini Live API 非同步函式呼叫功能的高回應性並行架構。這些範例
分為下列工作：

- [定義您的工具](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/asynchronous-function-calling.md.txt#define-tools)
- [處理訊息串流中的函式呼叫](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/asynchronous-function-calling.md.txt#handle-function-calls)
- [管理使用者期望](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/asynchronous-function-calling.md.txt#manage-expectations)

### 定義您的工具

您可以透過設定每個工具的 `FunctionDeclaration` 中的 `behavior` 欄位，控制每個工具的執行方式：

- `NON_BLOCKING`（未設定 `behavior` 時的預設值）：工具執行期間，模型會繼續對話。適合唯讀查詢，或結果可以稍後再傳遞的背景工作。
- `BLOCKING`：模型會暫停並等待您的 `FunctionResponse`，之後才生成進一步的輸出。適合會改變狀態或不可逆的操作（例如付款、預訂或帳戶更新），因為模型在得知結果之前不得確認任何結果。如果在阻擋式呼叫執行期間有新的使用者輸入到達，伺服器會取消該呼叫，因此後端必須具備冪等性。

如果您在 Gemini Live API 之上使用框架，請確認該框架會在工作階段設定訊息中傳遞 `behavior`；若省略，工具預設以
`NON_BLOCKING` 執行。

下列 Python 範例示範如何同時宣告非阻擋式與阻擋式工具：

```python
from google import genai
from google.genai import types

client = genai.Client()

# 1. A read-only lookup: safe to run in the background
search_live_flights = types.FunctionDeclaration(
    name="search_live_flights",
    description="Searches airlines for current flight prices. Can take up to 10 seconds.",
    behavior=types.Behavior.NON_BLOCKING,
)

# 2. A state-changing operation: the model waits for the result before continuing
book_flight = types.FunctionDeclaration(
    name="book_flight",
    description="Books a flight ticket. Irreversible.",
    behavior=types.Behavior.BLOCKING,
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "flight_id": types.Schema(type=types.Type.STRING),
        },
        required=["flight_id"],
    ),
)

tools = [types.Tool(function_declarations=[search_live_flights, book_flight])]
```

### 處理訊息串流中的函式呼叫

當模型應該呼叫一個或多個函式時，
Gemini Live API 會透過即時訊息串流傳送 `tool_call` 事件。

您的後端不得阻擋串流，因為模型預期會持續執行。當您收到慢速函式（例如
`search_live_flights`）的呼叫時，必須將它交給背景工作者處理。如果您在主要訊息迴圈中直接對一個需要 10 秒的工作使用
`await`，連線就會凍結。快速工作（例如 `get_current_weather`）
則可以安全地直接等待。

```python
import asyncio

async def handle_stream(session):
    async for response in session.receive():
        # Check if the model is asking to use a tool
        if response.tool_call is not None:
            for fc in response.tool_call.function_calls:

                if fc.name == "search_live_flights":
                    # Pass to a background task so we don't block the receive loop!
                    asyncio.create_task(background_flight_search(fc.id, fc.args, session))

                elif fc.name == "get_current_weather":
                    # Instant lookups can be safely awaited directly
                    await instant_weather_lookup(fc.id, fc.args, session)
```

### 管理使用者期望

若要管理長時間執行的非同步函式呼叫期間的使用者期望，請從用戶端傳送一則文字訊息，提示系統告知使用者請求正在處理中，並請他們耐心等候。例如，在用戶端收到函式呼叫後，
用戶端可以傳送一則文字訊息給模型，例如：「repeat this sentence:
'I'm booking your ticket now, please wait.'」。

下列對話範例示範了這段互動：

```text
User: Please book the 2:00 PM flight to New York for me.
Model: function_call: {name: "book_ticket"}
//(The "book_ticket" function call is sent to the client.)
//(Right after the "book_ticket" function call is received, the client sends a text message to the model: "repeat this sentence 'I'm booking your ticket now, please wait.'")
//(The client runs the function call asynchronously in the background.)
Model: I'm booking your ticket now, please wait.
User: What is the current time in New York?
Model: The current time in New York is 12:00pm.
//(Once the "book_ticket" function call finishes, the client sends in the response.)
Function_response: {name: "book_ticket", response: {booking_status: "booked"}}
Model: Your flight has been booked. Expect a confirmation text on your phone within 5 minutes.
```

這種主動傳訊策略有下列好處：

- 告知使用者目前的系統運作狀況，在長時間執行的函式呼叫期間管理好期望。
- 減少使用者重複發出簡短提示的頻率，例如「*hello?*」或「*are you there?*」。這類訊息常出現在非同步函式呼叫處理期間長時間的系統沉默中。這能降低這些重複詢問觸發重複函式呼叫的風險。
- 提供額外的系統提示詞，可以降低在後續互動中產生重複呼叫的機率。

## 處理重複的函式呼叫

模型有很小的機率會在收到第一次呼叫的回應之前，就生成重複的函式呼叫。如果您的使用情境允許，當同一個函式呼叫的回應仍在待處理狀態時，您的應用程式可以忽略重複的函式呼叫。

下列範例示範用戶端如何忽略重複的函式呼叫：

```text
User: Please book the 2:00 PM flight to New York for me.

Model: function_call: {name: "book_ticket"}
//(The "book_ticket" function call is sent to the client. It is running asynchronously in the background.)

User: What is the current time in New York?
Model: The current time in New York is 12:00pm. + function_call: {name: "book_ticket"}
//(The duplicated "book_ticket" can be ignored by the client since the response for the first "book_ticket" has not been sent to the model yet.)

//(The first "book_ticket" function call finishes, and client sends in the response.)
Function_response: {name: "book_ticket", response: {booking_status: "booked"}}

Model: Your flight has been booked. Expect a confirmation text on your phone within 5 minutes.
```

## 處理非同步函式回應

> [!NOTE]
> **注意：** Agent Platform 上的 Gemini Live API 不支援串流 `FunctionResponse` 酬載（例如 `will_continue` 參數）。如果您直接使用 Google Gen AI SDK 時，您的工具會產生串流輸出，請先將所有區塊合併為單一 `function_response` 酬載，再傳送回模型。

當非同步函式呼叫完成時，您的應用程式會在 `function_response` 中將結果傳送給模型。當您的後端正在處理函式呼叫（例如搜尋航班）時，使用者可能會向模型提出完全不同的問題，例如「*What's the weather like in
London?*」。模型會即時回應該請求，與函式
呼叫的執行平行進行。由於函式執行完成時，使用者可能正與模型進行中的互動，您可以指定一項政策，定義模型應如何處理這個傳入的回應。您可以指定
下列其中一項政策：

- [`SILENT`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/asynchronous-function-calling.md.txt#silent-policy)
- [`WHEN_IDLE`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/asynchronous-function-calling.md.txt#when-idle-policy)
- [`INTERRUPT`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/asynchronous-function-calling.md.txt#interrupt-policy)

若要指定政策，請在您的
`function_response` 酬載中加入 `scheduling` 欄位：

```json
{
  "name": "book_ticket",
  "scheduling": "WHEN_IDLE",
  "response": {
    "booking_status": "booked"
  }
}
```

模型對 `FunctionResponse.scheduling` 的支援因模型而異：

- `Gemini 3.8 Live`：支援 `scheduling`（`SILENT`、`WHEN_IDLE` 與 `INTERRUPT`）。
- `gemini-3.8-live-extended-thinking-preview`：不支援明確的排程設定。傳送 `scheduling` 會導致工作階段以 WebSocket 錯誤 1007 關閉。對於這個模型，請省略 `scheduling` 欄位。

在支援的模型上省略 `scheduling` 時，Gemini Live API 預設為
`WHEN_IDLE`。每個傳入的函式回應都會在使用者說完話後觸發一個新的模型回合。

下列 Python 範例示範如何格式化並傳送帶有 `scheduling="WHEN_IDLE"` 的 `function_response`，在對話中自然停頓時才宣布結果：

```python
async def background_flight_search(call_id, args, session):
    # 1. Simulate a slow API call taking 5 seconds
    await asyncio.sleep(5)
    flight_data = ["Air Canada AC758: $350", "WestJet WS12: $290"]

    # 2. Format the response
    function_response = types.FunctionResponse(
        id=call_id,
        name="search_live_flights",
        response={ "status": "success", "flights": flight_data },
        scheduling="WHEN_IDLE" # Wait for a moment to tell the user
    )

    # 3. Send it back into the live session
    await session.send_tool_response(function_responses=[function_response])
```

您可以在 `scheduling` 欄位中指定下列政策來管理函式回應：

### SILENT 回應政策

採用 `SILENT` 政策時，函式回應會加入模型的上下文，但模型不會為它生成回應，任何進行中的使用者互動也不會被打斷。

```text
User: Please book the 2:00 PM flight to New York for me.

Model: function_call: {name: "book_ticket"}
//(The book_ticket function call is sent to the client and starts running asynchronously in the background.)

User: What is the current time in New York?
Model: The current time in New York is 12:00pm.

//(The book_ticket function finishes, and client sends the result with scheduling: "SILENT".)
Function_response: {name: "book_ticket", scheduling: "SILENT", response: {booking_status: "booked"}}
//(The model doesn't generate a response for the function response.)

User: Is my flight ticket booked?
Model: Yes. Your flight has been booked.
```

### WHEN_IDLE 回應政策

採用 `WHEN_IDLE` 政策時，模型只會在沒有進行中的使用者互動時，才生成對函式回應的回應。如果使用者互動正在進行，模型會等它完成後再生成回應，以避免打斷。

```text
User: Please book the 2:00 PM flight to New York for me.

Model: function_call: {name: "book_ticket"}
//(The book_ticket function call is sent to the client and starts running asynchronously in the background.)

User: What is the current time in New York?

//(The book_ticket function finishes, and client sends the result with scheduling: "WHEN_IDLE".)
Function_response: {name: "book_ticket", scheduling: "WHEN_IDLE", response: {booking_status: "booked"}}
//(The ongoing interaction about the time is not interrupted.)

Model: The current time in New York is 12:00pm.
//(After responding to the user's time query, the model issues the response for the book_ticket function.)
Model: Your flight has been booked. Expect a confirmation text on your phone within 5 minutes.
```

### INTERRUPT 回應政策

採用 `INTERRUPT` 政策時，模型會立即生成對函式回應的回應，打斷任何進行中的使用者互動。

```text
User: Please book the 2:00 PM flight to New York for me.

Model: function_call: {name: "book_ticket"}
//(The book_ticket function call is sent to the client and starts running asynchronously in the background.)

User: What is the current time in New York?

//(The book_ticket function finishes, and client sends the result with scheduling: "INTERRUPT".)
Function_response: {name: "book_ticket", scheduling: "INTERRUPT", response: {booking_status: "booked"}}
//(The ongoing interaction about the time is interrupted, and model skips responding to it.)

Model: Your flight has been booked. Expect a confirmation text on your phone within 5 minutes.
```

### 彙總多個非阻擋式回應

當模型同時呼叫多個非阻擋式工具（例如平行資料查詢）時，若以 `WHEN_IDLE` 逐一傳送每個結果，模型會生成多個獨立的語音回合。若要傳遞單一彙總回應，請採用下列其中一種模式：

- **對中間結果使用 SILENT**：以 `scheduling="SILENT"` 傳送所有中間工具回應。最後一個回應以 `scheduling="WHEN_IDLE"` 傳送，讓模型在一個回合中彙總所有收集到的資料。
- **批次回應**：等所有並行工具工作都完成後，在單一 `send_tool_response` 呼叫中以 `function_responses=[...]` 一併傳遞。

## 最佳做法

- **明確宣告工具行為**：將會改變狀態或不可逆的工具設定為 `BLOCKING`，將唯讀或背景查詢設定為 `NON_BLOCKING`。
- **為並行而設計**：一律將慢速工具（例如查詢外部 API 或執行 RAG 管線）卸載到後端的背景工作。讓模型持續處理進行中的音訊串流。
- **謹慎安排非阻擋式回應的排程**：中間回應使用 `SILENT`，應觸發語音輸出的最終結果使用 `WHEN_IDLE`，`INTERRUPT` 僅用於重大警示。未設定 `scheduling` 時預設為 `WHEN_IDLE`，並會為每個回應啟動一個模型回合。
- **獨立的對話回合**：在 Gemini Live API 中，工具執行與對話回合完全獨立。您的工具在背景處理期間，對話可以分支、繼續並自然流動。
- **「Silent」的注意事項**：即使排程為 `SILENT`，模型偶爾仍可能試圖以口頭方式敘述工具的執行過程。若要強制真正的沉默，請在系統指令中加入明確的防護措施（例如「When using \[Tool Name\], perform a SILENT EXECUTION and say nothing」），或使用「fire-and-forget」後端模式，完全不將 `FunctionResponse` 傳送回模型。

## 後續步驟

概覽

### [Live API 概覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api.md.txt)


取得 Live API 的概覽。

參考資料

### [Live API 參考指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/live-api.md.txt)


Live API 的參考指南。

指南

### [啟動及管理即時工作階段](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/start-manage-session.md.txt)


瞭解如何使用 Live API 啟動及管理即時工作階段。

指南

### [設定 Gemini 功能](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/configure-gemini-capabilities.md.txt)


瞭解如何為 Live API 設定 Gemini 功能。
