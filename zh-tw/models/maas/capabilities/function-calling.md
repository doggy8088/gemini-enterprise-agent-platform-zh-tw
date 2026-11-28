---
title: "函式呼叫"
original_title: "Function calling"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/capabilities/function-calling"
lastmod: "2026-11-20T00:25:16+00:00"
---

函式呼叫可讓你定義自訂函式，並讓 LLM 能夠呼叫這些函式，以擷取即時資訊，或與 SQL 資料庫、客戶服務工具等外部系統互動。

如需函式呼叫的更多概念資訊，請參閱[函式呼叫簡介](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/function-calling.md.txt)。

## 事前準備

如要在 Gemini Enterprise Agent Platform 上使用開放模型，必須先完成下列步驟。必須啟用 Agent Platform API（`aiplatform.googleapis.com`）與 Cloud Commerce Consumer Procurement API（`cloudcommerceconsumerprocurement.googleapis.com`），才能在 Gemini Enterprise Agent Platform 上使用開放模型。如果你已有啟用這些 API 的專案，可以直接使用該專案，不必另外建立新專案。

1. 前往你想使用的模型的 Model Garden 模型資訊卡，然後按一下「啟用」，在你的專案中啟用該模型。

   [前往 Model Garden](https://console.cloud.google.com/agent-platform/model-garden)

### 必要角色


如要取得啟用及使用開放模型所需的權限，請管理員在你的專案中授予你下列 IAM 角色：

- [Agent Platform User](https://docs.cloud.google.com/iam/docs/roles-permissions/aiplatform.md.txt#aiplatform.user)（`roles/aiplatform.user`）
- [Consumer Procurement Entitlement Manager](https://docs.cloud.google.com/iam/docs/roles-permissions/consumerprocurement.md.txt#consumerprocurement.entitlementManager)（`roles/consumerprocurement.entitlementManager`）


如要進一步瞭解如何授予角色，請參閱[管理專案、資料夾和機構的存取權](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access.md.txt)。


你也可能可以透過[自訂角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles)或其他[預先定義的角色](https://docs.cloud.google.com/iam/docs/roles-overview#predefined)取得必要權限。

如要進一步瞭解如何授予權限及設定開放模型的機構政策，請參閱[授予使用者開放模型的存取權](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/grant-access-open-models.md.txt)。

## 使用函式呼叫

下列範例說明如何使用函式呼叫。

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
  messages=[
    {"role": "user", "content": "CONTENT"}
  ],
  tools=[
    {
      "type": "function",
      "function": {
        "name": "FUNCTION_NAME",
        "description": "FUNCTION_DESCRIPTION",
        "parameters": PARAMETERS_OBJECT,
      }
    }
  ],
  tool_choice="auto",
)
```

- <var class="edit" scope="MODEL" translate="no">MODEL</var>：你想使用的模型名稱，例如 `zai-org/glm-5.2-maas`。
- <var class="edit" scope="CONTENT" translate="no">CONTENT</var>：要傳送至模型的使用者提示詞。
- <var class="edit" scope="FUNCTION_NAME" translate="no">FUNCTION_NAME</var>：要呼叫的函式名稱。
- <var class="edit" scope="FUNCTION_DESCRIPTION" translate="no">FUNCTION_DESCRIPTION</var>：函式的說明。
- <var class="edit" scope="PARAMETERS_OBJECT" translate="no">PARAMETERS_OBJECT</var>：定義函式參數的字典，例如：  
  `{"type": "object", "properties": {"location": {"type": "string", "description": "The city and state"}}, "required": ["location"]}`

### REST


設定好環境之後，你可以使用 REST 測試文字提示詞。下列範例會將請求傳送至發布者模型端點。


使用任何請求資料之前，請先進行下列替換：

- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：你的 Google Cloud 專案 ID。
- <var class="edit" scope="MODEL" translate="no">MODEL</var>：你想使用的模型名稱，例如 `zai-org/glm-5.2-maas`。
- <var class="edit" scope="CONTENT" translate="no">CONTENT</var>：要傳送至模型的使用者提示詞。
- <var class="edit" scope="FUNCTION_NAME" translate="no">FUNCTION_NAME</var>：要呼叫的函式名稱。
- <var class="edit" scope="FUNCTION_DESCRIPTION" translate="no">FUNCTION_DESCRIPTION</var>：函式的說明。
- <var class="edit" scope="PARAMETERS_OBJECT" translate="no">PARAMETERS_OBJECT</var>：定義函式參數的 JSON 結構定義物件，例如：  
  `{"type": "object", "properties": {"location": {"type": "string", "description": "The city and state"}}, "required": ["location"]}`


HTTP 方法和網址：

```
POST https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/endpoints/openapi/chat/completions
```


JSON 請求主體：

```
{
  "model": "MODEL",
  "messages": [
    {
      "role": "user",
      "content": "CONTENT"
    }
  ],
  "tools": [
    {
      "type": "function",
      "function": {
        "name": "FUNCTION_NAME",
        "description": "FUNCTION_DESCRIPTION",
        "parameters": PARAMETERS_OBJECT
      }
    }
  ],
  "tool_choice": "auto"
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
     "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/endpoints/openapi/chat/completions"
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
    -Uri "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/endpoints/openapi/chat/completions" | Select-Object -Expand Content
```

你應該會收到成功的狀態碼（2xx）和空白回應。

<br />

### 範例

以下是使用 `get_current_weather` 函式取得氣象資訊後，你可能預期看到的完整輸出。

### Python

```python
from openai import OpenAI
client = OpenAI()

response = client.chat.completions.create(
  model="zai-org/glm-5.2-maas",
  messages=[
    {
      "role": "user",
      "content": "Which city has a higher temperature, Boston or new Delhi and by how much in F?"
    },
    {
      "role": "assistant",
      "content": "I'll check the current temperatures for Boston and New Delhi in Fahrenheit and compare them. I'll call the weather function for both cities.",
      "tool_calls": [{"function":{"arguments":"{\"location\":\"Boston, MA\",\"unit\":\"fahrenheit\"}","name":"get_current_weather"},"id":"get_current_weather","type":"function"},{"function":{"arguments":"{\"location\":\"New Delhi, India\",\"unit\":\"fahrenheit\"}","name":"get_current_weather"},"id":"get_current_weather","type":"function"}]
    },
    {
      "role": "tool",
      "content": "The temperature in Boston is 75 degrees Fahrenheit.",
      "tool_call_id": "get_current_weather"
    },
    {
      "role": "tool",
      "content": "The temperature in New Delhi is 50 degrees Fahrenheit.",
      "tool_call_id": "get_current_weather"
    }
  ],
  tools=[
    {
      "type": "function",
      "function": {
        "name": "get_current_weather",
        "description": "Get the current weather in a given location",
        "parameters": {
          "type": "object",
          "properties": {
            "location": {
              "type": "string",
              "description": "The city and state, e.g. San Francisco, CA"
            },
            "unit": {
              "type": "string",
              "enum": ["celsius", "fahrenheit"]
            }
          },
          "required": ["location"]
        }
      }
    }
  ],
  tool_choice="auto"
)
```

### curl

```bash
curl -X POST \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json" \
https://aiplatform.googleapis.com/v1/projects/sample-project/locations/global/endpoints/openapi/chat/completions -d \
'{
  "model": "zai-org/glm-5.2-maas",
  "messages": [
    {
      "role": "user",
      "content": "Which city has a higher temperature, Boston or new Delhi and by how much in F?"
    },
    {
      "role": "assistant",
      "content": "I'll check the current temperatures for Boston and New Delhi in Fahrenheit and compare them. I'll call the weather function for both cities.",
      "tool_calls": [{"function":{"arguments":"{\"location\":\"Boston, MA\",\"unit\":\"fahrenheit\"}","name":"get_current_weather"},"id":"get_current_weather","type":"function"},{"function":{"arguments":"{\"location\":\"New Delhi, India\",\"unit\":\"fahrenheit\"}","name":"get_current_weather"},"id":"get_current_weather","type":"function"}]
    },
    {
      "role": "tool",
      "content": "The temperature in Boston is 75 degrees Fahrenheit.",
      "tool_call_id": "get_current_weather"
    },
    {
      "role": "tool",
      "content": "The temperature in New Delhi is 50 degrees Fahrenheit.",
      "tool_call_id": "get_current_weather"
    }
  ],
  "tools": [
    {
      "type": "function",
      "function": {
        "name": "get_current_weather",
        "description": "Get the current weather in a given location",
        "parameters": {
          "type": "object",
          "properties": {
            "location": {
              "type": "string",
              "description": "The city and state, e.g. San Francisco, CA"
            },
            "unit": {
              "type": "string",
              "enum": ["celsius", "fahrenheit"]
            }
          },
          "required": ["location"]
        }
      }
    }
  ],
  "tool_choice": "auto"
}'
```
收到透過呼叫外部 `get_current_weather` 函式所擷取的資訊後，模型可以整合這兩個 `tool` 回應中的資訊，回答使用者的問題。以下是該模型輸出可能呈現的範例：

```json
{
 "choices": [
  {
   "finish_reason": "stop",
   "index": 0,
   "logprobs": null,
   "message": {
    "content": "Based on the current weather data:\n\n- **Boston, MA**: 75°F
    \n- **New Delhi, India**: 50°F  \n\n**Comparison**:
    \nBoston is **25°F warmer** than New Delhi.  \n\n**Answer**:
    \nBoston has a higher temperature than New Delhi by 25 degrees Fahrenheit.",
    "role": "assistant"
   }
  }
 ],
 "created": 1750450289,
 "id": "2025-06-20|13:11:29.240295-07|6.230.75.101|-987540014",
 "model": "zai-org/glm-5.2-maas",
 "object": "chat.completion",
 "system_fingerprint": "",
 "usage": {
  "completion_tokens": 66,
  "prompt_tokens": 217,
  "total_tokens": 283
 }
}
```

## 模型專屬指南

下列各節提供函式呼叫的模型專屬指南。

### DeepSeek

如果你使用系統提示詞，DeepSeek 模型在函式呼叫上的表現較不理想。為獲得最佳效能，使用 DeepSeek 模型進行函式呼叫時請省略系統提示詞。

### Llama

`meta/llama3-405b-instruct-maas` 不支援 `tool_choice = 'required'`。

### OpenAI

使用 `openai/gpt-oss-120b-maas` 時，請將工具定義放在系統提示詞中，以獲得最佳效能。例如：

```json
{"messages": [
    {"role": "system", "content": "You are a helpful assistant with access to the following functions. Use them if required:\n..."},
    {"role": "user", "content": "What's the weather like in Boston?"},
    ...
]}
```

這個模型不支援 `tool_choice = 'required'`，也不支援具名工具呼叫。

## 後續步驟

- 瞭解[結構化輸出](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/capabilities/structured-output.md.txt)。
- 瞭解[思考](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/capabilities/thinking.md.txt)。
- 瞭解[批次預測](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/capabilities/batch-prediction.md.txt)。
