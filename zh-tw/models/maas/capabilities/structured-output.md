---
title: "結構化輸出"
original_title: "Structured output"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/capabilities/structured-output"
lastmod: "2026-11-20T00:25:38+00:00"
---

結構化輸出可讓模型產生永遠遵循特定結構定義的輸出。舉例來說，可以為模型提供回應結構定義，確保回應產生有效的 JSON。Gemini Enterprise Agent Platform 模型即服務（MaaS）上提供的所有開放模型都支援結構化輸出。

如需結構化輸出功能的更多概念資訊，請參閱[結構化輸出簡介](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/control-generated-output.md.txt)。

## 使用結構化輸出

下列使用案例設定了一個回應結構定義，確保模型輸出是具有下列屬性的 JSON 物件：name、date 和 participants。這段 Python 程式碼使用 OpenAI SDK 和 Pydantic 物件來產生 JSON 結構定義。

```python
from pydantic import BaseModel
from openai import OpenAI

client = OpenAI()

class CalendarEvent(BaseModel):
    name: str
    date: str
    participants: list[str]

completion = client.beta.chat.completions.parse(
    model="MODEL_NAME",
    messages=[
        {"role": "system", "content": "Extract the event information."},
        {"role": "user", "content": "Alice and Bob are going to a science fair on Friday."},
    ],
    response_format=CalendarEvent,
)

print(completion.choices[0].message.parsed)
```

> [!NOTE]
> **注意：** 回應中含有一個 `CalendarEvent` 物件，其中填入了已定義的欄位。模型輸出 JSON，SDK 則將其解析為 Pydantic 物件。

模型輸出會遵循下列 JSON 結構定義：

```json
{ "name": STRING, "date": STRING, "participants": [STRING] }
```

提供提示詞「Alice and Bob are going to a science fair on Friday」時，模型可能會產生下列回應：

```json
{
  "name": "science fair",
  "date": "Friday",
  "participants": [
    "Alice",
    "Bob"
  ]
}
```

## 詳細範例

下列程式碼是遞迴結構定義的範例。`UI` 類別包含一個 `children` 清單，其元素也可以是 `UI` 類別。

```python
from pydantic import BaseModel
from openai import OpenAI
from enum import Enum
from typing import List

client = OpenAI()

class UIType(str, Enum):
  div = "div"
  button = "button"
  header = "header"
  section = "section"
  field = "field"
  form = "form"

class Attribute(BaseModel):
  name: str
  value: str

class UI(BaseModel):
  type: UIType
  label: str
  children: List["UI"]
  attributes: List[Attribute]

UI.model_rebuild() # This is required to enable recursive types

class Response(BaseModel):
  ui: UI

completion = client.beta.chat.completions.parse(
  model="MODEL_NAME",
  messages=[
    {"role": "system", "content": "You are a UI generator AI. Convert the user input into a UI."},
    {"role": "user", "content": "Make a User Profile Form"}
  ],
  response_format=Response,
)

print(completion.choices[0].message.parsed)
```

模型輸出會遵循前一段程式碼中指定的 Pydantic 物件結構定義。在這個範例中，模型可能會產生下列 UI 表單：

    Form
      Input
        Name
        Email
        Age

回應可能如下所示：

```python
ui = UI(
    type=UIType.div,
    label='Form',
    children=[
        UI(
            type=UIType.div,
            label='Input',
            children=[],
            attributes=[
                Attribute(name='label', value='Name')
            ]
        ),
        UI(
            type=UIType.div,
            label='Input',
            children=[],
            attributes=[
                Attribute(name='label', value='Email')
            ]
        ),
        UI(
            type=UIType.div,
            label='Input',
            children=[],
            attributes=[
                Attribute(name='label', value='Age')
            ]
        )
    ],
    attributes=[
        Attribute(name='name', value='John Doe'),
        Attribute(name='email', value='john.doe@example.com'),
        Attribute(name='age', value='30')
    ]
)
```

## 取得 JSON 物件回應

將 `response_format` 欄位設為 `{ "type": "json_object" }`，即可限制模型只輸出語法有效的 JSON 物件。這通常稱為 *JSON 模式*。在產生供函式呼叫或其他需要 JSON 輸入的下游工作使用的 JSON 時，JSON 模式非常實用。

啟用 JSON 模式後，模型會受到限制，只能產生可解析為有效 JSON 物件的字串。這個模式雖然能確保輸出是語法正確的 JSON，但不會強制套用任何特定結構定義。如要確保模型輸出的 JSON 遵循特定結構定義，你必須在提示詞中加入指示，如下列範例所示。

下列範例說明如何啟用 JSON 模式，並指示模型傳回具有特定結構的 JSON 物件：

### Python


試用這個範例之前，請先按照[使用用戶端程式庫的 Agent Platform 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries)中的 Python 設定說明操作。


如要向 Agent Platform 進行驗證，請設定應用程式預設憑證。詳情請參閱

[為本機開發環境設定驗證](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt)。

執行這個範例之前，請務必設定 `OPENAI_BASE_URL` 環境變數。詳情請參閱[驗證與憑證](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/migrate/openai/auth-and-credentials.md.txt)。

```python
from openai import OpenAI
client = OpenAI()

response = client.chat.completions.create(
  model="MODEL",
  response_format={ "type": "json_object" },
  messages=[
    {"role": "user", "content": "List 5 rivers in South America. Your response must be a JSON object with a single key \"rivers\", which has a list of strings as its value."},
  ]
)
print(response.choices[0].message.content)
```

將 `MODEL` 替換為你想使用的模型名稱，例如 `meta/llama3-405b-instruct-maas`。

#### 輸出範例

```
{
  "rivers": [
    "Amazon River",
    "Paraná River",
    "Orinoco River",
    "São Francisco River",
    "Magdalena River"
  ]
}
```

### REST


使用任何請求資料之前，請先進行下列替換：

- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：你的 Google Cloud 專案 ID。
- <var class="edit" scope="LOCATION" translate="no">LOCATION</var>：支援開放模型的區域。
- <var class="edit" scope="MODEL" translate="no">MODEL</var>：你想使用的模型名稱，例如 `meta/llama3-405b-instruct-maas`。


HTTP 方法和網址：

```
POST https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/endpoints/openapi/chat/completions
```


JSON 請求主體：

```
{
  "model": "MODEL",
  "response_format": {
    "type": "json_object"
  },
  "messages": [
    {
      "role": "user",
      "content": "List 5 rivers in South America. Your response must be a JSON object with a single key \"rivers\", which has a list of strings as its value."
    }
  ]
}
```

如要傳送請求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **注意：** 下列指令假設你已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以你的使用者帳戶登入 `gcloud` CLI，或使用會自動登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)。你可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，然後執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/endpoints/openapi/chat/completions"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設你已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以你的使用者帳戶登入 `gcloud` CLI。你可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，然後執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/endpoints/openapi/chat/completions" | Select-Object -Expand Content
```

你應該會收到類似下列內容的 JSON 回應。

#### 回應

```
{
  "choices": [
    {
      "finish_reason": "stop",
      "index": 0,
      "logprobs": null,
      "message": {
        "content": "{\n  \"rivers\": [\n    \"Amazon River\",\n    \"Paraná River\",\n    \"Orinoco River\",\n    \"São Francisco River\",\n    \"Magdalena River\"\n  ]\n}",
        "role": "assistant"
      }
    }
  ],
  "created": 1721860000,
  "id": "123456789",
  "model": "meta/llama3-405b-instruct-maas",
  "object": "chat.completion",
  "system_fingerprint": "12345",
  "usage": {
    "completion_tokens": 54,
    "prompt_tokens": 46,
    "total_tokens": 100
  }
}
```

## 後續步驟

- 瞭解[函式呼叫](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/capabilities/function-calling.md.txt)。
- 瞭解[思考](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/capabilities/thinking.md.txt)。
- 瞭解[批次預測](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/capabilities/batch-prediction.md.txt)。
