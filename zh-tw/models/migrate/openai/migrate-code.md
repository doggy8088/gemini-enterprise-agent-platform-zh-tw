---
title: "將程式碼從 OpenAI SDK 遷移至 Google Gen AI SDK"
original_title: "Migrate Code"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/migrate/openai/migrate-code"
lastmod: "2026-11-20T00:24:58+00:00"
---

本頁說明如何將為 OpenAI SDK 設計的程式碼遷移至 Google Gen AI SDK，以便在 Gemini Enterprise Agent Platform 上使用 Gemini 模型。

> [!NOTE]
> **注意：** 如果您希望繼續使用 OpenAI 程式庫而不重寫程式碼，請參閱[將 OpenAI 程式庫搭配 Gemini Enterprise Agent Platform 使用](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/migrate/openai/overview.md.txt)。

## 遷移總覽

下列筆記本示範如何實際將程式碼從 `openai` 程式庫遷移至 `google-genai` 程式庫：

> [!NOTE]
> 若要查看從 OpenAI SDK 遷移至 Google GenAI SDK 的範例，請在下列其中一個環境中執行「Migrate OpenAI SDK code to Google GenAI SDK code」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)在 Colab 中開啟](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/migration/migrate_from_openai_to_gemini.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)在 Colab Enterprise 中開啟](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fmigration%2Fmigrate_from_openai_to_gemini.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)在 Agent Platform Workbench 中開啟](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/generative-ai/main/migration/migrate_from_openai_to_gemini.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)在 GitHub 上查看](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/migration/migrate_from_openai_to_gemini.ipynb)

### API 與語法對照

下表比較 OpenAI SDK 與 Google Gen AI SDK 的核心元件、方法與參數。

| Feature | OpenAI SDK (`openai`) | Google Gen AI SDK (`google-genai`) |
|---|---|---|
| **Client Initialization** | `client = OpenAI(api_key=...)` | `client = genai.Client(vertexai=True, ...)` |
| **Generation Method** | `client.chat.completions.create` | `client.models.generate_content` |
| **Streaming Method** | `stream=True` (parameter) | `client.models.generate_content_stream` (method) |
| **User Input** | `messages=[{"role": "user", "content": "..."}]` | `contents="..."` (str) or `contents=[...]` (list) |
| **System Instructions** | `messages=[{"role": "system", "content": "..."}]` | `config=types.GenerateContentConfig(system_instruction=...)` |
| **Response Access** | `response.choices[0].message.content` | `response.text` |
| **Chat History** | Manual list management (`messages.append`) | `client.chats.create()` (Stateful object) |
| **Max Tokens** | `max_tokens` | `max_output_tokens` (inside `config`) |
| **Temperature** | `temperature` | `temperature` (inside `config`) |
| **JSON Mode** | `response_format={"type": "json_object"}` | `response_mime_type="application/json"` (inside `config`) |

### 安裝與設定

解除安裝 OpenAI 程式庫，並安裝 Google Gen AI SDK。

```bash
pip install google-genai
```

### 2. 驗證與初始化

OpenAI 使用 API 金鑰，而 Agent Platform 則使用 [Identity and Access Management (IAM) 憑證（應用程式預設憑證）](https://docs.cloud.google.com/docs/authentication/application-default-credentials.md.txt)。您必須明確定義專案 ID 與位置。

| OpenAI SDK | Google Gen AI SDK |
|---|---|
| ```` ```python from openai import OpenAI import os # Relies on OPENAI_API_KEY environment variable client = OpenAI() ``` ```` | ```` ```python from google import genai # Use vertexai=True to use Agent Platform client = genai.Client( vertexai=True, project='your-project-id', location='us-central1' ) ``` ```` |

**提示：** 您也可以設定環境變數，在不傳入引數的情況下初始化用戶端，類似於 OpenAI 用戶端從環境中讀取 API 金鑰的方式。

設定 `GOOGLE_GENAI_USE_ENTERPRISE`、`GOOGLE_CLOUD_PROJECT` 與 `GOOGLE_CLOUD_LOCATION`，如下所示：

```bash
export GOOGLE_GENAI_USE_ENTERPRISE=true
export GOOGLE_CLOUD_PROJECT='your-project-id'
export GOOGLE_CLOUD_LOCATION='global'
```

設定完成後，您便可以在不傳入參數的情況下初始化用戶端：

```python
from google import genai

client = genai.Client()
```

### 程式碼範例

下列程式碼範例展示 OpenAI SDK 與 Google Gen AI SDK 在常見工作上的差異。

#### 單輪文字生成

下列程式碼範例展示如何生成文字。請注意，在 Google Gen AI SDK 中，系統指令是以設定參數的方式處理，而非輸入清單中的訊息角色。

| OpenAI SDK | Google Gen AI SDK |
|---|---|
| ```` ```python response = client.chat.completions.create( model="gpt-4", messages=[ {"role": "system", "content": "You are a helpful assistant."}, {"role": "user", "content": "Explain quantum physics."} ] ) print(response.choices[0].message.content) ``` ```` | ```` ```python from google.genai import types response = client.models.generate_content( model="gemini-2.5-flash", contents="Explain quantum physics.", config=types.GenerateContentConfig( system_instruction="You are a helpful assistant." ) ) print(response.text) ``` ```` |

#### 帶參數的文字生成

下列程式碼範例展示定義設定參數的差異。在 Google Gen AI SDK 中，`temperature`、`max_output_tokens`（原為 `max_tokens`）與 JSON 格式等參數會被歸入 `GenerateContentConfig` 物件。

| OpenAI SDK | Google Gen AI SDK |
|---|---|
| ```` ```python response = client.chat.completions.create( model="gpt-4", messages=[ {"role": "user", "content": "List 3 types of apples in JSON."} ], temperature=0.7, max_tokens=1000, response_format={"type": "json_object"} ) print(response.choices[0].message.content) ``` ```` | ```` ```python from google.genai import types config = types.GenerateContentConfig( temperature=0.7, max_output_tokens=1000, response_mime_type="application/json" ) response = client.models.generate_content( model="gemini-2.5-flash", contents="List 3 types of apples in JSON.", config=config ) print(response.text) ``` ```` |

#### 聊天（多輪）

下列程式碼範例展示管理聊天記錄的差異。Google Gen AI SDK 透過提供具狀態的 `chat` 物件簡化了這項工作，而 OpenAI 則需要手動將訊息附加到清單中。

| OpenAI SDK | Google Gen AI SDK |
|---|---|
| ```` ```python # You must manually manage the list state messages = [{"role": "user", "content": "Hi"}] response = client.chat.completions.create( model="gpt-4", messages=messages ) # Append the response to history manually messages.append(response.choices[0].message) messages.append({"role": "user", "content": "Next question"}) response2 = client.chat.completions.create( model="gpt-4", messages=messages ) print(response2.choices[0].message.content) ``` ```` | ```` ```python # The SDK manages history for you chat = client.chats.create( model="gemini-2.5-flash", config=types.GenerateContentConfig( system_instruction="You are a helpful assistant." ) ) response1 = chat.send_message("Hi") print(response1.text) # History is retained automatically in the chat object response2 = chat.send_message("Next question") print(response2.text) ``` ```` |

#### 串流

下列程式碼範例展示串流回應的差異。Google Gen AI SDK 使用專門的方法（`generate_content_stream`），而非布林旗標。

| OpenAI SDK | Google Gen AI SDK |
|---|---|
| ```` ```python stream = client.chat.completions.create( model="gpt-4", messages=[{"role": "user", "content": "Write a story."}], stream=True ) for chunk in stream: if chunk.choices[0].delta.content: print(chunk.choices[0].delta.content, end="") ``` ```` | ```` ```python stream = client.models.generate_content_stream( model="gemini-2.5-flash", contents="Write a story." ) for chunk in stream: print(chunk.text, end="") ``` ```` |

## 後續步驟

- 瞭解如何[將 OpenAI 程式庫搭配 Gemini Enterprise Agent Platform 使用](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/migrate/openai/overview.md.txt)。
- 查看 [OpenAI 相容性](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start/openai.md.txt)的程式碼範例。
- 開始使用 [Google Gen AI SDK 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start.md.txt)。
