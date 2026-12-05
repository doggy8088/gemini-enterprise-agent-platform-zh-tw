---
title: "快速模式 API 快速入門"
original_title: "Express Mode API Quickstart"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start/express-mode/express-mode-api-quickstart"
lastmod: "2026-12-04T21:28:00+00:00"
---

> [!WARNING]
>
> **Preview**
>
>
> This feature is
>
> subject to the "Pre-GA Offerings Terms" in the General Service Terms section of the
> [Service Specific
> Terms](https://docs.cloud.google.com/terms/service-terms#1).
>
> Pre-GA features are available "as is" and might have limited support.
>
> For more information, see the
> [launch stage descriptions](https://cloud.google.com/products/#product-launch-stages).

> [!NOTE]
> 如要查看快速模式 Agent Platform 的範例，
> 請在下列其中一個環境中執行「Getting started with Gemini using the Gemini Enterprise Agent Platform in Express Mode」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)Open in Colab](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/gemini/getting-started/intro_gemini_express.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)Open in Colab Enterprise](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Fgetting-started%2Fintro_gemini_express.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)Open
> in Agent Platform Workbench](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/generative-ai/main/gemini/getting-started/intro_gemini_express.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)View on GitHub](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/getting-started/intro_gemini_express.ipynb)

Gemini Enterprise Agent Platform 的 [快速模式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start/express-mode/overview.md.txt) 讓您試用 Agent Platform 上提供的核心生成式 AI 功能。本教學課程說明如何使用快速模式的 Agent Platform API 完成下列工作：

- 安裝並初始化快速模式的 Google Gen AI SDK。
- 向 Gemini for Google Cloud API 傳送請求，包括下列項目：

  - 串流請求
  - 非串流請求
  - 函式呼叫請求

## 事前準備

在執行本文件所述的工作之前，請先 [註冊快速模式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start/express-mode/overview.md.txt#eligibility)。

## 安裝並初始化快速模式的 SDK

Google Gen AI SDK 讓您使用 Google 的生成式 AI 模型與功能，建構 AI 驅動的應用程式。使用快速模式的 Agent Platform 時，請安裝並初始化 `google-genai` 套件，以使用您產生的 API 金鑰進行驗證。

### 安裝

如要安裝快速模式的 Google Gen AI SDK，請執行下列指令：

```python
# Developer TODO: If you're using Colab, uncomment the following lines:
# from google.colab import auth
# auth.authenticate_user()

!pip install --upgrade google-genai
```

如果您使用的是 Colaboratory，安裝後若系統提示，請重新啟動執行階段。

### 初始化

設定快速模式的 API 金鑰，並以 `enterprise=True` 初始化用戶端。如需取得 API 金鑰的詳細資訊，請參閱
[Agent Platform 快速模式總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start/express-mode/overview.md.txt)。

```python
from google import genai
from google.genai import types

# Developer TODO: Replace YOUR_API_KEY with your API key.
API_KEY = "YOUR_API_KEY"

client = genai.Client(
    enterprise=True, api_key=API_KEY
)
```

## 向 Gemini for Google Cloud API 傳送請求

您可以向 Gemini for Google Cloud API 傳送串流或非串流請求。串流請求會在處理請求的過程中，分段傳回回應。非串流請求則會在處理完成後傳回完整回應。

### 串流請求

如要傳送串流請求，請呼叫 `client.models.generate_content_stream()`，並在每個片段送達時將其印出：

```python
from google import genai
from google.genai import types

def generate():
  client = genai.Client(enterprise=True, api_key="YOUR_API_KEY")

  config = types.GenerateContentConfig(
      thinking_config=types.ThinkingConfig(
          thinking_level="MEDIUM",
      ),
      seed=5,
      max_output_tokens=1024,
      stop_sequences=["STOP!"],
      safety_settings=[
          types.SafetySetting(
              category="HARM_CATEGORY_HATE_SPEECH",
              threshold="BLOCK_ONLY_HIGH",
          )
      ],
  )
  for chunk in client.models.generate_content_stream(
      model="gemini-3.8-flash",
      contents="Explain bubble sort to me",
      config=config,
  ):
    print(chunk.text, end="")

generate()
```

### 非串流請求

下列程式碼範例定義了一個函式，向 Gemini 3.8 Flash (`gemini-3.8-flash`) 傳送非串流請求。範例說明如何設定思考等級、輸出參數與安全設定：

```python
from google import genai
from google.genai import types

def generate():
  client = genai.Client(enterprise=True, api_key="YOUR_API_KEY")

  config = types.GenerateContentConfig(
      thinking_config=types.ThinkingConfig(
          thinking_level="MEDIUM",
      ),
      seed=5,
      max_output_tokens=1024,
      stop_sequences=["STOP!"],
      safety_settings=[
          types.SafetySetting(
              category="HARM_CATEGORY_HATE_SPEECH",
              threshold="BLOCK_ONLY_HIGH",
          )
      ],
  )
  response = client.models.generate_content(
      model="gemini-3.8-flash",
      contents="Explain bubble sort to me",
      config=config,
  )
  print(response.text)

generate()
```

### 函式呼叫請求

下列程式碼範例宣告了一個函式工具，將初始提示詞傳送給 3.8 Flash，在回應中收到函式呼叫部分，然後將對應的 `FunctionResponse` 傳回模型，以產生最終回應：

```python
from google import genai
from google.genai import types

client = genai.Client(enterprise=True, api_key="YOUR_API_KEY")

get_weather_declaration = types.FunctionDeclaration(
    name="get_current_weather",
    description="Gets the current weather in a given city.",
    parameters={
        "type": "OBJECT",
        "properties": {
            "location": {
                "type": "STRING",
                "description": "The city and state, such as Boston, MA.",
            },
            "unit": {
                "type": "STRING",
                "enum": ["C", "F"],
            },
        },
        "required": ["location"],
    },
)
tools = [types.Tool(function_declarations=[get_weather_declaration])]

prompt = "What is the weather in Boston?"
first_response = client.models.generate_content(
    model="gemini-3.8-flash",
    contents=prompt,
    config=types.GenerateContentConfig(tools=tools),
)

function_call = first_response.function_calls[0]
contents = [
    types.Content(role="user", parts=[types.Part(text=prompt)]),
    first_response.candidates[0].content,
    types.Content(
        role="user",
        parts=[
            types.Part(
                function_response=types.FunctionResponse(
                    id=function_call.id,
                    name=function_call.name,
                    response={"weather": "sunny", "temperature": "72F"},
                )
            )
        ],
    ),
]

response = client.models.generate_content(
    model="gemini-3.8-flash",
    contents=contents,
    config=types.GenerateContentConfig(tools=tools),
)
print(response.text)
```

## 清理

本教學課程不會建立任何 Google Cloud 資源，因此不需要進行清理以避免產生費用。

## 後續步驟

- 試用快速模式 Agent Platform 的 [Agent Studio 教學課程](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start/express-mode/studio-express-mode-quickstart.md.txt)。
- 查看快速模式 Agent Platform 的完整 [API 參考文件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/express-mode/api-reference.md.txt)。
