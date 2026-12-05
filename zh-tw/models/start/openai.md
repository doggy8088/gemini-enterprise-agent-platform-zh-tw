---
title: "OpenAI"
original_title: "OpenAI"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start/openai"
lastmod: "2026-12-04T21:26:14+00:00"
---

可以使用 OpenAI 程式庫（Python、TypeScript 和 JavaScript）以及 REST API 存取 Gemini 模型。在 Gemini Enterprise Agent Platform 中，使用 OpenAI 程式庫僅支援 Google Cloud Auth。如果您尚未使用 OpenAI 程式庫，請直接呼叫 [Gemini API](https://ai.google.dev/gemini-api/docs/quickstart)。如果您正在使用 OpenAI 程式庫，並想遷移到 Agent Platform SDK，請參閱 [Migrate from OpenAI SDK to Google Gen AI SDK](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/migrate/openai/migrate-code.md.txt)。

### Python

```python
import openai
from google.auth import default
import google.auth.transport.requests

# TODO(developer): Update and un-comment below lines
# project_id = "PROJECT_ID"
# location = "global"

# Programmatically get an access token
credentials, _ = default(scopes=["https://www.googleapis.com/auth/cloud-platform"])
credentials.refresh(google.auth.transport.requests.Request())

# OpenAI Client
client = openai.OpenAI(
  base_url=f"https://aiplatform.googleapis.com/v1/projects/{project_id}/locations/{location}/endpoints/openapi",
  api_key=credentials.token
)

response = client.chat.completions.create(
  model="google/gemini-3.5-flash",
  messages=[
      {"role": "system", "content": "You are a helpful assistant."},
      {"role": "user", "content": "Explain to me how AI works"}
  ]
)

print(response.choices[0].message)
```

請注意以下與標準 OpenAI 用戶端設定不同之處：

- **`api_key=credentials.token`**：使用從 Google Cloud Application Default Credentials 取得的 OAuth 存取 token。

- **`base_url`**：指示 OpenAI 程式庫將請求傳送到 Gemini Enterprise Agent Platform 的 OpenAI 相容端點，而不是預設 URL。

- **`model="google/gemini-3.5-flash"`**：選取託管於 Gemini Enterprise Agent Platform 上的相容 Gemini 模型。

## Thinking

Gemini 3 模型會在回傳回應之前產生內部推理程序，進而提升複雜多步驟任務的效能。在 Gemini API 中，[`thinking_level` 參數](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/thinking.md.txt#gemini-3-and-later-models) 可跨離散層級（`MINIMAL`、`LOW`、`MEDIUM` 和 `HIGH`）控制推理深度。

在 OpenAI 相容的 Chat Completions API 中，您可以使用 `reasoning_effort` 參數（`"minimal"`、`"low"`、`"medium"` 或 `"high"`）控制推理深度，它會對應到 Gemini 3 模型相對應的 `thinking_level` 設定。

省略 `reasoning_effort` 時，將使用模型的預設思考設定。

若要從 OpenAI 相容 API 直接控制思考設定參數，請使用 [`extra_body.google.thinking_config`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/migrate/openai/overview.md.txt#gemini-specific-parameters)。

### Python

```python
import openai
from google.auth import default
import google.auth.transport.requests

# TODO(developer): Update and un-comment below lines
# project_id = "PROJECT_ID"
# location = "global"

# Programmatically get an access token
credentials, _ = default(scopes=["https://www.googleapis.com/auth/cloud-platform"])
credentials.refresh(google.auth.transport.requests.Request())

# OpenAI Client
client = openai.OpenAI(
  base_url=f"https://aiplatform.googleapis.com/v1/projects/{project_id}/locations/{location}/endpoints/openapi",
  api_key=credentials.token
)

response = client.chat.completions.create(
  model="google/gemini-3.5-flash",
  reasoning_effort="low",
  messages=[
      {"role": "system", "content": "You are a helpful assistant."},
      {
          "role": "user",
          "content": "Explain to me how AI works"
      }
  ]
)
print(response.choices[0].message)
```

## Streaming

Gemini API 支援 [串流回應](https://ai.google.dev/gemini-api/docs/text-generation?lang=python#generate-a-text-stream)。

### Python

```python
import openai
from google.auth import default
import google.auth.transport.requests

# TODO(developer): Update and un-comment below lines
# project_id = "PROJECT_ID"
# location = "global"

credentials, _ = default(scopes=["https://www.googleapis.com/auth/cloud-platform"])
credentials.refresh(google.auth.transport.requests.Request())

client = openai.OpenAI(
  base_url=f"https://aiplatform.googleapis.com/v1/projects/{project_id}/locations/{location}/endpoints/openapi",
  api_key=credentials.token
)
response = client.chat.completions.create(
  model="google/gemini-3.5-flash",
  messages=[
    {"role": "system", "content": "You are a helpful assistant."},
    {"role": "user", "content": "Hello!"}
  ],
  stream=True
)

for chunk in response:
  print(chunk.choices[0].delta)
```

## Function calling

Function calling 讓您更容易從生成式模型取得結構化資料輸出，而且 [Gemini API 支援這項功能](https://ai.google.dev/gemini-api/docs/function-calling/tutorial)。

### Python

```python
import openai
from google.auth import default
import google.auth.transport.requests

# TODO(developer): Update and un-comment below lines
# project_id = "PROJECT_ID"
# location = "global"

credentials, _ = default(scopes=["https://www.googleapis.com/auth/cloud-platform"])
credentials.refresh(google.auth.transport.requests.Request())

client = openai.OpenAI(
  base_url=f"https://aiplatform.googleapis.com/v1/projects/{project_id}/locations/{location}/endpoints/openapi",
  api_key=credentials.token
)

tools = [
  {
    "type": "function",
    "function": {
      "name": "get_weather",
      "description": "Get the weather in a given location",
      "parameters": {
        "type": "object",
        "properties": {
          "location": {
            "type": "string",
            "description": "The city and state, e.g. Chicago, IL",
          },
          "unit": {"type": "string", "enum": ["celsius", "fahrenheit"]},
        },
        "required": ["location"],
      },
    }
  }
]

messages = [{"role": "user", "content": "What's the weather like in Chicago today?"}]
response = client.chat.completions.create(
  model="google/gemini-3.5-flash",
  messages=messages,
  tools=tools,
  tool_choice="auto"
)

print(response)
```

## Image understanding

Gemini 模型原生支援多模態，並支援 [許多常見的視覺任務](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/image-understanding.md.txt)。

### Python

```python
from google.auth import default
import google.auth.transport.requests

import base64
from openai import OpenAI

# TODO(developer): Update and un-comment below lines
# project_id = "PROJECT_ID"
# location = "global"

# Programmatically get an access token
credentials, _ = default(scopes=["https://www.googleapis.com/auth/cloud-platform"])
credentials.refresh(google.auth.transport.requests.Request())

# OpenAI Client
client = openai.OpenAI(
  base_url=f"https://aiplatform.googleapis.com/v1/projects/{project_id}/locations/{location}/endpoints/openapi",
  api_key=credentials.token,
)

# Function to encode the image
def encode_image(image_path):
  with open(image_path, "rb") as image_file:
    return base64.b64encode(image_file.read()).decode('utf-8')

# Getting the base64 string
# base64_image = encode_image("Path/to/image.jpeg")

response = client.chat.completions.create(
  model="google/gemini-3.5-flash",
  messages=[
    {
      "role": "user",
      "content": [
        {
          "type": "text",
          "text": "What is in this image?",
        },
        {
          "type": "image_url",
          "image_url": {
            "url":  f"data:image/jpeg;base64,{base64_image}"
          },
        },
      ],
    }
  ],
)

print(response.choices[0])
```

## Audio understanding

以下範例說明如何分析音訊輸入：

### Python

```python
from google.auth import default
import google.auth.transport.requests

import base64
from openai import OpenAI

# TODO(developer): Update and un-comment below lines
# project_id = "PROJECT_ID"
# location = "global"

# Programmatically get an access token
credentials, _ = default(scopes=["https://www.googleapis.com/auth/cloud-platform"])
credentials.refresh(google.auth.transport.requests.Request())

# OpenAI Client
client = openai.OpenAI(
  base_url=f"https://aiplatform.googleapis.com/v1/projects/{project_id}/locations/{location}/endpoints/openapi",
  api_key=credentials.token,
)

with open("/path/to/your/audio/file.wav", "rb") as audio_file:
  base64_audio = base64.b64encode(audio_file.read()).decode('utf-8')

response = client.chat.completions.create(
  model="google/gemini-3.5-flash",
  messages=[
    {
      "role": "user",
      "content": [
        {
          "type": "text",
          "text": "Transcribe this audio",
        },
        {
              "type": "input_audio",
              "input_audio": {
                "data": base64_audio,
                "format": "wav"
          }
        }
      ],
    }
  ],
)

print(response.choices[0].message.content)
```

## Structured output

Gemini 模型可以依 [您定義的任何結構](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/control-generated-output.md.txt#googlegenaisdk_ctrlgen_with_resp_schema-python_genai_sdk) 輸出 JSON 物件。

### Python

```python
from google.auth import default
import google.auth.transport.requests

from pydantic import BaseModel
from openai import OpenAI

# TODO(developer): Update and un-comment below lines
# project_id = "PROJECT_ID"
# location = "global"

# Programmatically get an access token
credentials, _ = default(scopes=["https://www.googleapis.com/auth/cloud-platform"])
credentials.refresh(google.auth.transport.requests.Request())

# OpenAI Client
client = openai.OpenAI(
  base_url=f"https://aiplatform.googleapis.com/v1/projects/{project_id}/locations/{location}/endpoints/openapi",
  api_key=credentials.token,
)

class CalendarEvent(BaseModel):
  name: str
  date: str
  participants: list[str]

completion = client.beta.chat.completions.parse(
  model="google/gemini-3.5-flash",
  messages=[
      {"role": "system", "content": "Extract the event information."},
      {"role": "user", "content": "John and Susan are going to an AI conference on Friday."},
  ],
  response_format=CalendarEvent,
)

print(completion.choices[0].message.parsed)
```

## 目前的限制

使用 OpenAI 相容 API 時，請注意以下限制：

- 存取 token 預設有效期限為 1 小時。到期後，必須重新整理。如需更多資訊，請參閱 [Refresh your credentials](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/migrate/openai/auth-and-credentials.md.txt#refresh-credentials)。

## 後續步驟

- 使用 [Google Gen AI Libraries](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start/libraries.md.txt) 直接呼叫 Gemini 模型。

- 查看更多使用 OpenAI 相容語法的 [Chat Completions API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/migrate/openai/examples.md.txt) 範例。

- 在 [Using OpenAI libraries with Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/migrate/openai/overview.md.txt) 中查看支援的 Gemini 模型與參數。
