---
title: "設定 Gemini 功能"
original_title: "Configure Gemini Capabilities"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/configure-gemini-capabilities"
lastmod: "2026-11-20T00:25:09+00:00"
---

本文件說明在使用 Gemini Live API 時，如何設定 Gemini 模型的各項功能。您可以設定工具使用方式，例如函式呼叫與接地，以及即時音訊功能，例如情感對話與主動音訊。


> [!NOTE]
> 如需瞭解詳情，
> 請在您選擇的環境中執行下列筆記本：
>
> - 「Introduction to the Live API (WebSocket)」：
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)Open in Colab](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/gemini/multimodal-live-api/intro_multimodal_live_api.ipynb)
>
>
>   \|
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)Open in Colab Enterprise](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Fmultimodal-live-api%2Fintro_multimodal_live_api.ipynb)
>
>
>   \|
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)Open
>   in Agent Platform Workbench](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/generative-ai/main/gemini/multimodal-live-api/intro_multimodal_live_api.ipynb)
>
>
>   \|
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)View on GitHub](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/multimodal-live-api/intro_multimodal_live_api.ipynb)
> - 「Introduction to the Live API (Google Gen AI SDK)」：
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)Open in Colab](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/gemini/multimodal-live-api/intro_multimodal_live_api_genai_sdk.ipynb)
>
>
>   \|
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)Open in Colab Enterprise](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Fmultimodal-live-api%2Fintro_multimodal_live_api_genai_sdk.ipynb)
>
>
>   \|
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)Open
>   in Agent Platform Workbench](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/generative-ai/main/gemini/multimodal-live-api/intro_multimodal_live_api_genai_sdk.ipynb)
>
>
>   \|
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)View on GitHub](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/multimodal-live-api/intro_multimodal_live_api_genai_sdk.ipynb)

## 設定工具使用方式

有數種工具與各個版本的 Gemini Live API 支援模型相容，包括：

- [函式呼叫](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/configure-gemini-capabilities.md.txt#function-calling)
- [Model Context Protocol (MCP) 工具](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/configure-gemini-capabilities.md.txt#mcp-tools)
- [以 Google 搜尋接地](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/configure-gemini-capabilities.md.txt#grounding-google-search)

若要在回傳的回應中啟用特定工具，請在初始化模型時，將工具名稱加入 `tools` 清單。下列各節提供在程式碼中使用各個內建工具的範例。

**重要事項：** Gemini API 不支援在同一個設定請求中，將搜尋工具
（例如 `googleSearch`）與非搜尋工具（例如函式呼叫或
Gemini Enterprise Agent Platform RAG Engine 的 `retrieval` 工具）組合使用。只有當多個工具全都是搜尋工具時，才支援使用多個工具。

### 函式呼叫

當您希望模型與您管理的外部系統或 API 互動時，請使用[函式呼叫](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/function-calling.md.txt)。適用於檢查資料庫、傳送電子郵件或與自訂 API 互動等工作。
Gemini Live API 支援非同步函式呼叫。詳情請參閱
[Gemini Live API 的非同步函式呼叫](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/asynchronous-function-calling)。

模型會生成函式呼叫，您的應用程式執行程式碼後，再將結果傳送回模型。

所有函式都必須在工作階段開始時宣告，方法是將工具定義作為 `LiveConnectConfig` 訊息的一部分傳送。

若要啟用函式呼叫，請在設定訊息的 `tools` 清單中加入 `function_declarations`：

### Python

```python
import asyncio

from google import genai
from google.genai.types import (
    Content,
    LiveConnectConfig,
    Part,
)

# Initialize the client.
client = genai.Client(
    enterprise=True,
    project="GOOGLE_CLOUD_PROJECT",  # Replace with your project ID
    location="LOCATION",  # Replace with your location
)

MODEL_ID = "gemini-3.8-live"


def get_current_weather(location: str) -> str:
    """Example method. Returns the current weather.

    Args:
        location: The city and state, e.g. San Francisco, CA
    """
    weather_map: dict[str, str] = {
        "Boston, MA": "snowing",
        "San Francisco, CA": "foggy",
        "Seattle, WA": "raining",
        "Austin, TX": "hot",
        "Chicago, IL": "windy",
    }
    return weather_map.get(location, "unknown")


async def main():
    config = LiveConnectConfig(
        response_modalities=["AUDIO"],
        tools=[get_current_weather],
    )

    async with client.aio.live.connect(
        model=MODEL_ID,
        config=config,
    ) as session:
        text_input = "Get the current weather in Boston."
        print(f"Input: {text_input}")

        await session.send_realtime_input(text=text_input)
        )

        async for message in session.receive():
            if message.tool_call:
                function_responses = []
                for function_call in message.tool_call.function_calls:
                    print(f"FunctionCall > {function_call}")
                    # Execute the tool and send the response back to the model.
                    result = get_current_weather(**function_call.args)
                    function_responses.append(
                        {
                            "name": function_call.name,
                            "response": {"result": result},
                            "id": function_call.id,
                        }
                    )
                if function_responses:
                    await session.send_tool_response(function_responses=function_responses)


if __name__ == "__main__":
    asyncio.run(main())
  
```

如需在系統指令中使用函式呼叫的範例，請參閱
[最佳做法範例](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/best-practices.md.txt#best-practices-example)。

### Model Context Protocol (MCP) 工具

Google Gen AI SDK 不會在 Gemini Live API 工作階段中自動執行 Model Context Protocol
（MCP）工具呼叫。若要在 Gemini Live API 工作階段中使用 MCP 工具，您可以採用下列其中一種方式：

- **直接管理 MCP 工具呼叫**：如果您直接使用 Google Gen AI SDK，您的應用程式必須管理 MCP 用戶端工作階段，在模型提出請求時執行工具呼叫，並使用 `send_tool_response` 回傳結果。
- **使用 [Agent Development Kit (ADK)](https://adk.dev/)**：使用 ADK 中的 `McpToolset` 類別，它為 Gemini Live API 提供內建的 MCP 整合。ADK 會自動從您的 MCP 伺服器探索工具、將其結構定義轉換為函式宣告、在雙向串流期間執行 MCP 工具呼叫，並將工具回應傳送回模型。

#### 搭配 ADK 使用 MCP 工具

您可以依照下列步驟，使用 ADK 將 MCP 工具連接到 Gemini Live API：

1. 安裝帶有 `mcp` 額外套件的 `google-adk` 套件：

   ```bash
   pip install "google-adk[mcp]"
   ```
2. 建立一個名為 `live_mcp_example.py` 的指令碼，使用 `StreamableHTTPConnectionParams` 將 `McpToolset` 連接到
   您的 MCP 服務，並使用 `runner.run_live()` 串流事件。

   請替換下列內容：
   - `PROJECT_ID`：您的 Google Cloud 專案 ID。
   - `MCP_SERVER_URL`：您的 Streamable HTTP MCP 伺服器 URL（例如 `http://127.0.0.1:8765/mcp`）。

   ```python
   import asyncio
   import contextlib
   import os

   from google.adk.agents import Agent, LiveRequestQueue, RunConfig
   from google.adk.agents.run_config import StreamingMode
   from google.adk.runners import InMemoryRunner
   from google.adk.tools.mcp_tool import McpToolset, StreamableHTTPConnectionParams
   from google.genai import types

   os.environ.setdefault("GOOGLE_GENAI_USE_ENTERPRISE", "TRUE")
   os.environ.setdefault("GOOGLE_CLOUD_PROJECT", "PROJECT_ID")
   os.environ.setdefault("GOOGLE_CLOUD_LOCATION", "us-central1")

   async def main() -> None:
     # 1. Connect to the Streamable HTTP MCP service
     mcp_toolset = McpToolset(
         connection_params=StreamableHTTPConnectionParams(
             url="MCP_SERVER_URL",
         )
     )

     # 2. Create the ADK Agent with a Gemini Live model and the MCP toolset
     agent = Agent(
         name="mcp_live_agent",
         model="gemini-3.8-live",
         instruction="You are a helpful assistant. Use the provided MCP tools when needed.",
         tools=[mcp_toolset],
     )

     runner = InMemoryRunner(agent=agent, app_name="mcp_live_demo")
     session = await runner.session_service.create_session(
         app_name="mcp_live_demo",
         user_id="user_1",
     )

     # 3. Configure bidirectional streaming and send a prompt
     live_request_queue = LiveRequestQueue()
     run_config = RunConfig(
         streaming_mode=StreamingMode.BIDI,
         response_modalities=[types.Modality.AUDIO],
         output_audio_transcription=types.AudioTranscriptionConfig(),
     )

     live_request_queue.send_content(
         types.Content(
             role="user",
             parts=[types.Part.from_text(text="What is the weather in Paris?")],
         )
     )

     # 4. Stream Live events (ADK automatically executes MCP tools)
     awaiting_post_tool_response = False
     saw_function_response = False
     has_model_output = False

     try:
       async with contextlib.aclosing(
           runner.run_live(
               user_id="user_1",
               session_id=session.id,
               live_request_queue=live_request_queue,
               run_config=run_config,
           )
       ) as live_events:
         async for event in live_events:
           for call in event.get_function_calls():
             print(f"[MCP Tool Call] {call.name}({call.args})")
             awaiting_post_tool_response = True
             saw_function_response = False
             has_model_output = False

           for resp in event.get_function_responses():
             print(f"[MCP Tool Response] {resp.name} -> {resp.response}")
             saw_function_response = True

           if event.output_transcription and event.output_transcription.text:
             if not awaiting_post_tool_response or saw_function_response:
               has_model_output = True
               awaiting_post_tool_response = False
             if event.output_transcription.finished:
               print(f"[Transcript] {event.output_transcription.text}")

           # Wait for the final response turn after tool execution completes
           if event.turn_complete:
             if awaiting_post_tool_response or not has_model_output:
               continue
             live_request_queue.close()
             break
     finally:
       await mcp_toolset.close()
       await runner.close()

   if __name__ == "__main__":
     asyncio.run(main())
   ```

### 以 Google 搜尋接地

當您希望模型將回應錨定在可驗證的資訊來源上，以提供更準確、更符合事實的回應時，請使用[以 Google 搜尋接地](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/grounding-with-google-search.md.txt)。適用於搜尋網路等工作。

與函式呼叫不同，伺服器端的整合會自動處理資訊的擷取。

若要啟用以 Google 搜尋接地，請在設定訊息的
`tools` 清單中加入 `google_search`：

### Python

```python
import asyncio

from google import genai
from google.genai.types import (
    Content,
    LiveConnectConfig,
    Part,
)

# Initialize the client.
client = genai.Client(
    enterprise=True,
    project="GOOGLE_CLOUD_PROJECT",  # Replace with your project ID
    location="LOCATION",  # Replace with your location
)

MODEL_ID = "gemini-3.8-live"


async def main():
    config = LiveConnectConfig(
        response_modalities=["AUDIO"],
        tools=[{"google_search": {}}],
    )

    async with client.aio.live.connect(
        model=MODEL_ID,
        config=config,
    ) as session:
        text_input = "What is the current weather in Toronto, Canada?"
        print(f"Input: {text_input}")

        await session.send_realtime_input(text=text_input)

        async for message in session.receive():
            # Consume the messages from the model.
            # In native audio, the model response is in audio format.
            pass


if __name__ == "__main__":
    asyncio.run(main())
  
```

## 設定情感對話

情感對話設定僅為
`gemini-live-2.5-flash-native-audio` 所需。本節不
適用於 `gemini-3.8-live`。

> [!IMPORTANT]
> **重要事項：** 情感對話可能會產生非預期的結果。

啟用 **Affective Dialog** 後，模型會嘗試
根據使用者的語氣與情感表達來理解並回應。

若要啟用情感對話，請在設定訊息中將 `enable_affective_dialog` 設定為
`true`：

### Python

```python
config = LiveConnectConfig(
    response_modalities=["AUDIO"],
    enable_affective_dialog=True,
)
  
```

## 設定主動音訊

主動音訊設定僅為
`gemini-live-2.5-flash-native-audio` 所需。主動音訊已
包含在 `gemini-3.8-live` 中。

主動音訊讓您能控制模型回應的時機。例如，您可以要求 Gemini 只在被提示時，或在討論到特定主題時才回應。如需觀看主動音訊的影片示範，請參閱
[Gemini LiveAPI Native Audio Preview](https://youtu.be/ZsB33Tr-P3c)。

若要啟用主動音訊，請在設定訊息中設定 `proactivity` 欄位，並將 `proactive_audio` 設定為 `true`：

### Python

```python
config = LiveConnectConfig(
    response_modalities=["AUDIO"],
    proactivity=ProactivityConfig(proactive_audio=True),
)
  
```

**對話範例**

以下是一段與 Gemini 討論烹飪的對話可能呈現的樣子：

```text
Prompt: "You are an AI assistant in Italian cooking; only chime in when the topic is about Italian cooking."

Speaker A: "I really love cooking!" (No response from Gemini.)

Speaker B: "Oh yes, me too! My favorite is French cuisine." (No response from
Gemini.)

Speaker A: "I really like Italian food; do you know how to make a pizza?"

(Italian cooking topic triggers response from Gemini.)
Gemini Live API: "I'd be happy to help! Here's a recipe for a pizza."
```

### 常見使用情境

使用主動音訊時，Gemini 的表現如下：

- **以最低延遲回應**：Gemini 會在使用者說完話後回應，減少打斷的情況，並在發生打斷時協助 Gemini 不遺失上下文。
- **避免打斷**：主動音訊協助 Gemini 避免受到背景噪音或外部閒聊的打斷，並在對話期間引入外部閒聊時，避免 Gemini 做出回應。
- **處理打斷**：如果使用者需要在 Gemini 回應期間打斷，主動音訊讓 Gemini 更容易適當地附和回應（也就是妥善處理適當的打斷），而不是在使用者使用「*umm*」或「*uhh*」等填充詞時被打斷。
- **共同聆聽音訊**：Gemini 可以共同聆聽一段不是說話者聲音的音訊檔案，並在對話稍後回答與該音訊檔案相關的問題。

### 計費

當 Gemini 正在聆聽對話時，會收取輸入音訊 token 的費用。

輸出音訊 token 方面，只有在 Gemini 回應時才會收費。如果
Gemini 沒有回應或保持沉默，您的輸出音訊 token 就不會產生費用。

詳情請參閱 [Agent Platform 定價](https://cloud.google.com/gemini-enterprise-agent-platform/generative-ai/pricing)。

## 後續步驟

如需使用 Gemini Live API 的詳細資訊，請參閱：

- [Gemini Live API 概覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api.md.txt)
- [Gemini Live API 參考指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/live-api.md.txt)
- [啟動及管理即時工作階段](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/start-manage-session.md.txt)
