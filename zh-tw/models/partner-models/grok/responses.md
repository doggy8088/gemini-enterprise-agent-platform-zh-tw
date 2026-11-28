---
title: "Responses API"
original_title: "Responses"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/grok/responses"
lastmod: "2026-11-20T00:24:58+00:00"
---

Gemini Enterprise Agent Platform 上的 XAI Grok 模型支援使用 [Responses API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints.responses.md.txt) 產生回應。

本頁說明如何使用 Responses API 呼叫 Grok 模型。

## 事前準備

若要搭配 Gemini Enterprise Agent Platform 使用 Grok 模型，您必須執行下列步驟。必須啟用 Gemini Enterprise Agent Platform API（`aiplatform.googleapis.com`）。

## 對 Responses API 進行無狀態呼叫

`store` 的預設值為 `false`，因此除非您將 `store` 設為 `true`，否則請求皆為無狀態。下列範例會明確將 `store` 設為 `false`（在 Python 中為 `False`）。

### 對 Responses API 進行非串流呼叫

下列範例說明如何對 Responses API 進行非串流呼叫：

### Python


嘗試這個範例之前，請先按照[使用用戶端程式庫的 Agent Platform 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries)中的 Python 設定說明操作。


若要向 Agent Platform 進行驗證，請設定應用程式預設憑證（Application Default Credentials）。如需詳細資訊，請參閱

[為本機開發環境設定驗證](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt)。

執行這個範例之前，請務必設定 `OPENAI_BASE_URL` 環境變數或設定 oauth 憑證。如需詳細資訊，請參閱[驗證與憑證](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/migrate/openai/auth-and-credentials.md.txt)。

```python
import google.auth
import google.auth.transport.requests
from openai import OpenAI
credentials, _ = google.auth.default(
    scopes=["https://www.googleapis.com/auth/cloud-platform"]
)
credentials.refresh(google.auth.transport.requests.Request())
client = OpenAI(
    base_url="https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/endpoints/openapi",
    api_key=credentials.token,
)
response = client.responses.create(
    model="MODEL",
    input="INPUT",
    max_output_tokens=MAX_OUTPUT_TOKENS,
    stream=False,
    store=False,
)
print(response)
```

- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：您的 Google Cloud 專案 ID。
- <var class="edit" scope="MODEL" translate="no">MODEL</var>：您要使用的模型名稱，例如 `xai/grok-4.7`。
- <var class="edit" scope="INPUT" translate="no">INPUT</var>：提供給模型的提示詞或輸入。
- <var class="edit" scope="MAX_OUTPUT_TOKENS" translate="no">MAX_OUTPUT_TOKENS</var>：回應中可產生的 token 數量上限。一個 token 約為四個字元。100 個 token 約相當於 60 到 80 個單字。

  若要較短的回應請指定較低的值，若可能需要較長的回應請指定較高的值。

### REST


設定好環境之後，您可以使用 REST 測試文字提示詞。下列範例將請求傳送至發布者模型端點。


使用任何請求資料之前，請先進行下列替換：

- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：您的 Google Cloud 專案 ID。
- <var class="edit" scope="MODEL" translate="no">MODEL</var>：您要使用的模型名稱，例如 `xai/grok-4.7`。
- <var class="edit" scope="INPUT" translate="no">INPUT</var>：提供給模型的提示詞或輸入。
- <var class="edit" scope="MAX_OUTPUT_TOKENS" translate="no">MAX_OUTPUT_TOKENS</var>：回應中可產生的 token 數量上限。一個 token 約為四個字元。100 個 token 約相當於 60 到 80 個單字。

  若要較短的回應請指定較低的值，若可能需要較長的回應請指定較高的值。


HTTP 方法與 URL：

```
POST https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/endpoints/openapi/responses
```


請求 JSON 主體：

```
{
  "model": "MODEL",
  "input": "INPUT",
  "max_output_tokens": MAX_OUTPUT_TOKENS,
  "stream": false,
  "store": false
}
```

若要傳送請求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **注意：** 下列指令使用應用程式預設憑證（Application Default Credentials）。如果您尚未設定，請執行 [`gcloud auth application-default login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/application-default/login.md.txt)。如需詳細資訊，請參閱[為本機開發環境設定 ADC](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt)。


將請求主體儲存在名為 `request.json` 的檔案中，然後執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/endpoints/openapi/responses"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令使用應用程式預設憑證（Application Default Credentials）。如果您尚未設定，請執行 [`gcloud auth application-default login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/application-default/login.md.txt)。如需詳細資訊，請參閱[為本機開發環境設定 ADC](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt)。


將請求主體儲存在名為 `request.json` 的檔案中，然後執行下列指令：

```
$cred = gcloud auth application-default print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/endpoints/openapi/responses" | Select-Object -Expand Content
```

下列範例顯示完整的 curl 請求：

```bash
curl -s -X POST \
  -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
  -H "Content-Type: application/json" \
  "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/endpoints/openapi/responses" \
  -d '{
    "model": "xai/grok-4.7",
    "input": "Explain black holes in one short sentence.",
    "max_output_tokens": 100,
    "stream": false,
    "store": false
  }'
```

根據 Responses API 的定義，非串流回應會包含不重複的 ID、模型中繼資料、使用統計資料，以及包含所產生文字的輸出陣列。

```
{
  "background": false,
  "completed_at": 1778892918,
  "created_at": 1778892916,
  "error": null,
  "frequency_penalty": 0,
  "id": "c8AHavnIMP6UifEPgIfcgAg",
  "incomplete_details": null,
  "instructions": null,
  "max_output_tokens": null,
  "max_tool_calls": null,
  "metadata": {
    "system_fingerprint": "fp_39c5j0a3e9"
  },
  "model": "MODEL",
  "object": "response",
  "output": [
    {
      "content": [
        {
          "annotations": [],
          "logprobs": [],
          "text": "OUTPUT_TEXT",
          "type": "output_text"
        }
      ],
      "id": "msg_c8AHavnIMP6UifEPgIfcgAg",
      "role": "assistant",
      "status": "completed",
      "type": "message"
    }
  ],
  "parallel_tool_calls": true,
  "presence_penalty": 0,
  "previous_response_id": null,
  "prompt_cache_key": null,
  "reasoning": {
    "effort": "medium",
    "summary": "detailed"
  },
  "safety_identifier": null,
  "service_tier": "default",
  "status": "completed",
  "store": false,
  "temperature": 0.7,
  "text": {
    "format": {
      "type": "text"
    }
  },
  "tool_choice": "auto",
  "tools": [],
  "top_logprobs": 0,
  "top_p": 0.95,
  "truncation": "disabled",
  "usage": {
    "extra_properties": {
      "google": {
        "traffic_type": "ON_DEMAND"
      }
    },
    "input_tokens": 335,
    "input_tokens_details": {
      "cached_tokens": 320
    },
    "num_server_side_tools_used": 0,
    "num_sources_used": 0,
    "output_tokens": 305,
    "output_tokens_details": {
      "reasoning_tokens": 284
    },
    "total_tokens": 640
  },
  "user": null
}
```

<br />

### 對 Responses API 進行串流呼叫

下列範例說明如何對 Responses API 進行串流呼叫：


### Python


嘗試這個範例之前，請先按照[使用用戶端程式庫的 Agent Platform 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries)中的 Python 設定說明操作。


若要向 Agent Platform 進行驗證，請設定應用程式預設憑證（Application Default Credentials）。如需詳細資訊，請參閱

[為本機開發環境設定驗證](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt)。

執行這個範例之前，請務必設定 `OPENAI_BASE_URL` 環境變數或設定 oauth 憑證。如需詳細資訊，請參閱[驗證與憑證](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/migrate/openai/auth-and-credentials.md.txt)。

```python
import google.auth
import google.auth.transport.requests
from openai import OpenAI
credentials, _ = google.auth.default(
    scopes=["https://www.googleapis.com/auth/cloud-platform"]
)
credentials.refresh(google.auth.transport.requests.Request())
client = OpenAI(
    base_url="https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/endpoints/openapi",
    api_key=credentials.token,
)
stream = client.responses.create(
    model="MODEL",
    input="INPUT",
    max_output_tokens=MAX_OUTPUT_TOKENS,
    stream=True,
    store=False,
)
for event in stream:
    if event.type == "response.output_text.delta":
        print(event.delta, end="")
```

- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：您的 Google Cloud 專案 ID。
- <var class="edit" scope="MODEL" translate="no">MODEL</var>：您要使用的模型名稱，例如 `xai/grok-4.7`。
- <var class="edit" scope="INPUT" translate="no">INPUT</var>：提供給模型的提示詞或輸入。
- <var class="edit" scope="MAX_OUTPUT_TOKENS" translate="no">MAX_OUTPUT_TOKENS</var>：回應中可產生的 token 數量上限。一個 token 約為四個字元。100 個 token 約相當於 60 到 80 個單字。

  若要較短的回應請指定較低的值，若可能需要較長的回應請指定較高的值。

### REST


設定好環境之後，您可以使用 REST 測試文字提示詞。下列範例將請求傳送至發布者模型端點。


使用任何請求資料之前，請先進行下列替換：

- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：您的 Google Cloud 專案 ID。
- <var class="edit" scope="MODEL" translate="no">MODEL</var>：您要使用的模型名稱，例如 `xai/grok-4.7`。
- <var class="edit" scope="INPUT" translate="no">INPUT</var>：提供給模型的提示詞或輸入。
- <var class="edit" scope="MAX_OUTPUT_TOKENS" translate="no">MAX_OUTPUT_TOKENS</var>：回應中可產生的 token 數量上限。一個 token 約為四個字元。100 個 token 約相當於 60 到 80 個單字。

  若要較短的回應請指定較低的值，若可能需要較長的回應請指定較高的值。


HTTP 方法與 URL：

```
POST https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/endpoints/openapi/responses
```


請求 JSON 主體：

```
{
  "model": "MODEL",
  "input": "INPUT",
  "max_output_tokens": MAX_OUTPUT_TOKENS,
  "stream": true,
  "store": false
}
```

若要傳送請求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **注意：** 下列指令使用應用程式預設憑證（Application Default Credentials）。如果您尚未設定，請執行 [`gcloud auth application-default login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/application-default/login.md.txt)。如需詳細資訊，請參閱[為本機開發環境設定 ADC](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt)。


將請求主體儲存在名為 `request.json` 的檔案中，然後執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/endpoints/openapi/responses"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令使用應用程式預設憑證（Application Default Credentials）。如果您尚未設定，請執行 [`gcloud auth application-default login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/application-default/login.md.txt)。如需詳細資訊，請參閱[為本機開發環境設定 ADC](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt)。


將請求主體儲存在名為 `request.json` 的檔案中，然後執行下列指令：

```
$cred = gcloud auth application-default print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/endpoints/openapi/responses" | Select-Object -Expand Content
```

<br />

## 對 Responses API 進行有狀態呼叫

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

若要提出有狀態請求，您必須設定 [Organization Policy Service](https://docs.cloud.google.com/organization-policy/overview.md.txt) 以允許這類請求。具體而言，請更新限制條件 `constraints/vertexai.allowedPartnerModelFeatures`，將 `publishers/xai/models/MODEL_NAME:stateful_responses_api` 加入允許的值中（例如 `publishers/xai/models/grok-4.7:stateful_responses_api`）。如需詳細資訊，請參閱[控管模型存取權](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/control-model-access.md.txt)。

Responses API 透過有狀態請求支援多輪對話。`store` 的預設值為 `false`，因此若要提出有狀態請求，您必須明確將 `store` 設為 `true`。在有狀態對話中，您可以在 `previous_response_id` 欄位中提供前一個回應的 `id` 來參照該回應。

> [!NOTE]
> **注意：** 有狀態回應會在 Google 代管的儲存空間中保留 **30 天**。您可以在傳送請求後的 **30 天**內，使用回應 ID 擷取或接續對話。當某個回應被新請求參照時（透過 `previous_response_id`），對話上下文會延續至新回應中，確保對話進行期間歷史記錄持續可用。

### 建立回應

下列範例顯示使用 Responses API 進行的兩輪對話：

**第 1 輪：初始請求**

在第一輪中，請將 `store` 設為 `true` 來提出請求。如果省略 `store` 參數，其預設值為 `false`，回應將不會被儲存。

### Python


嘗試這個範例之前，請先按照[使用用戶端程式庫的 Agent Platform 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries)中的 Python 設定說明操作。


若要向 Agent Platform 進行驗證，請設定應用程式預設憑證（Application Default Credentials）。如需詳細資訊，請參閱

[為本機開發環境設定驗證](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt)。

執行這個範例之前，請務必設定 `OPENAI_BASE_URL` 環境變數或設定 oauth 憑證。如需詳細資訊，請參閱[驗證與憑證](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/migrate/openai/auth-and-credentials.md.txt)。

```python
import google.auth
import google.auth.transport.requests
from openai import OpenAI
credentials, _ = google.auth.default(
    scopes=["https://www.googleapis.com/auth/cloud-platform"]
)
credentials.refresh(google.auth.transport.requests.Request())
client = OpenAI(
    base_url="https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/endpoints/openapi",
    api_key=credentials.token,
)
response = client.responses.create(
    model="MODEL",
    input="randomly pick 3 colors, just return the words of the colors",
    store=True,
)
print(response)
```

- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：您的 Google Cloud 專案 ID。
- <var class="edit" scope="MODEL" translate="no">MODEL</var>：您要使用的模型名稱，例如 `xai/grok-4.7`。

第 1 輪的回應範例：

```json
{
  "background": false,
  "completed_at": 1793834418,
  "created_at": 1793834418,
  "error": null,
  "frequency_penalty": 0,
  "id": "5f76a045-71d9-45af-8b07-1f2feae0675a",
  "incomplete_details": null,
  "instructions": null,
  "max_output_tokens": null,
  "max_tool_calls": null,
  "metadata": {
    "system_fingerprint": "fp_grok47_0"
  },
  "model": "xai/grok-4.7",
  "object": "response",
  "output": [
    {
      "content": [
        {
          "annotations": [],
          "logprobs": [],
          "text": "cerulean amber violet",
          "type": "output_text"
        }
      ],
      "id": "msg_5f76a045-71d9-45af-8b07-1f2feae0675a",
      "role": "assistant",
      "status": "completed",
      "type": "message"
    }
  ],
  "parallel_tool_calls": true,
  "presence_penalty": 0,
  "previous_response_id": null,
  "prompt_cache_key": null,
  "reasoning": {
    "effort": "high",
    "summary": "detailed"
  },
  "safety_identifier": null,
  "service_tier": "default",
  "status": "completed",
  "store": true,
  "temperature": 0.7,
  "text": {
    "format": {
      "type": "text"
    }
  },
  "tool_choice": "auto",
  "tools": [],
  "top_logprobs": 0,
  "top_p": 0.95,
  "truncation": "disabled",
  "usage": {
    "context_details": {
      "input_tokens": 220,
      "output_tokens": 144
    },
    "extra_properties": {
      "google": {
        "traffic_type": "ON_DEMAND"
      }
    },
    "input_tokens": 220,
    "input_tokens_details": {
      "cached_tokens": 0
    },
    "num_server_side_tools_used": 0,
    "num_sources_used": 0,
    "output_tokens": 144,
    "output_tokens_details": {
      "reasoning_tokens": 139
    },
    "total_tokens": 364
  },
  "user": null
}
```

### REST


設定好環境之後，您可以使用 REST 測試文字提示詞。下列範例將請求傳送至發布者模型端點。


使用任何請求資料之前，請先進行下列替換：

- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：您的 Google Cloud 專案 ID。
- <var class="edit" scope="MODEL" translate="no">MODEL</var>：您要使用的模型名稱，例如 `xai/grok-4.7`。


HTTP 方法與 URL：

```
POST https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/endpoints/openapi/responses
```


請求 JSON 主體：

```
{
  "model": "MODEL",
  "input": "randomly pick 3 colors, just return the words of the colors",
  "store": true
}
```

若要傳送請求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **注意：** 下列指令使用應用程式預設憑證（Application Default Credentials）。如果您尚未設定，請執行 [`gcloud auth application-default login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/application-default/login.md.txt)。如需詳細資訊，請參閱[為本機開發環境設定 ADC](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt)。


將請求主體儲存在名為 `request.json` 的檔案中，然後執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/endpoints/openapi/responses"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令使用應用程式預設憑證（Application Default Credentials）。如果您尚未設定，請執行 [`gcloud auth application-default login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/application-default/login.md.txt)。如需詳細資訊，請參閱[為本機開發環境設定 ADC](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt)。


將請求主體儲存在名為 `request.json` 的檔案中，然後執行下列指令：

```
$cred = gcloud auth application-default print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/endpoints/openapi/responses" | Select-Object -Expand Content
```

下列範例顯示完整的 curl 請求：

```bash
curl -X POST \
  -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
  -H "Content-Type: application/json" \
  "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/endpoints/openapi/responses" \
  -d '{
    "model": "xai/grok-4.7",
    "input": "randomly pick 3 colors, just return the words of the colors",
    "store": true
  }'
```

第 1 輪的回應範例：

```
{
  "background": false,
  "completed_at": 1793834418,
  "created_at": 1793834418,
  "error": null,
  "frequency_penalty": 0,
  "id": "5f76a045-71d9-45af-8b07-1f2feae0675a",
  "incomplete_details": null,
  "instructions": null,
  "max_output_tokens": null,
  "max_tool_calls": null,
  "metadata": {
    "system_fingerprint": "fp_grok47_0"
  },
  "model": "xai/grok-4.7",
  "object": "response",
  "output": [
    {
      "content": [
        {
          "annotations": [],
          "logprobs": [],
          "text": "cerulean amber violet",
          "type": "output_text"
        }
      ],
      "id": "msg_5f76a045-71d9-45af-8b07-1f2feae0675a",
      "role": "assistant",
      "status": "completed",
      "type": "message"
    }
  ],
  "parallel_tool_calls": true,
  "presence_penalty": 0,
  "previous_response_id": null,
  "prompt_cache_key": null,
  "reasoning": {
    "effort": "high",
    "summary": "detailed"
  },
  "safety_identifier": null,
  "service_tier": "default",
  "status": "completed",
  "store": true,
  "temperature": 0.7,
  "text": {
    "format": {
      "type": "text"
    }
  },
  "tool_choice": "auto",
  "tools": [],
  "top_logprobs": 0,
  "top_p": 0.95,
  "truncation": "disabled",
  "usage": {
    "context_details": {
      "input_tokens": 220,
      "output_tokens": 144
    },
    "extra_properties": {
      "google": {
        "traffic_type": "ON_DEMAND"
      }
    },
    "input_tokens": 220,
    "input_tokens_details": {
      "cached_tokens": 0
    },
    "num_server_side_tools_used": 0,
    "num_sources_used": 0,
    "output_tokens": 144,
    "output_tokens_details": {
      "reasoning_tokens": 139
    },
    "total_tokens": 364
  },
  "user": null
}
```

<br />

**第 2 輪：後續請求**

在第二輪中，請在 `previous_response_id` 參數中參照前一個回應的 ID。如果您也想儲存這個回應（例如為了接續對話或稍後擷取），請將 `store` 設為 `true`。

### Python


嘗試這個範例之前，請先按照[使用用戶端程式庫的 Agent Platform 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries)中的 Python 設定說明操作。


若要向 Agent Platform 進行驗證，請設定應用程式預設憑證（Application Default Credentials）。如需詳細資訊，請參閱

[為本機開發環境設定驗證](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt)。

執行這個範例之前，請務必設定 `OPENAI_BASE_URL` 環境變數或設定 oauth 憑證。如需詳細資訊，請參閱[驗證與憑證](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/migrate/openai/auth-and-credentials.md.txt)。

```python
import google.auth
import google.auth.transport.requests
from openai import OpenAI
credentials, _ = google.auth.default(
    scopes=["https://www.googleapis.com/auth/cloud-platform"]
)
credentials.refresh(google.auth.transport.requests.Request())
client = OpenAI(
    base_url="https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/endpoints/openapi",
    api_key=credentials.token,
)
response = client.responses.create(
    model="MODEL",
    input="What is the second color?",
    previous_response_id="PREVIOUS_RESPONSE_ID",
    store=True,
)
print(response)
```

- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：您的 Google Cloud 專案 ID。
- <var class="edit" scope="MODEL" translate="no">MODEL</var>：您要使用的模型名稱，例如 `xai/grok-4.7`。
- <var class="edit" scope="PREVIOUS_RESPONSE_ID" translate="no">PREVIOUS_RESPONSE_ID</var>：用於接續對話的前一個回應的 ID。

第 2 輪的回應範例：

```json
{
  "background": false,
  "completed_at": 1793835029,
  "created_at": 1793835029,
  "error": null,
  "frequency_penalty": 0,
  "id": "ee8b6aa6-777e-4aa2-8db4-46bbfe84491b",
  "incomplete_details": null,
  "instructions": null,
  "max_output_tokens": null,
  "max_tool_calls": null,
  "metadata": {
    "system_fingerprint": "fp_grok47_0"
  },
  "model": "xai/grok-4.7",
  "object": "response",
  "output": [
    {
      "content": [
        {
          "annotations": [],
          "logprobs": [],
          "text": "amber",
          "type": "output_text"
        }
      ],
      "id": "msg_ee8b6aa6-777e-4aa2-8db4-46bbfe84491b",
      "role": "assistant",
      "status": "completed",
      "type": "message"
    }
  ],
  "parallel_tool_calls": true,
  "presence_penalty": 0,
  "previous_response_id": "5f76a045-71d9-45af-8b07-1f2feae0675a",
  "prompt_cache_key": null,
  "reasoning": {
    "effort": "high",
    "summary": "detailed"
  },
  "safety_identifier": null,
  "service_tier": "default",
  "status": "completed",
  "store": true,
  "temperature": 0.7,
  "text": {
    "format": {
      "type": "text"
    }
  },
  "tool_choice": "auto",
  "tools": [],
  "top_logprobs": 0,
  "top_p": 0.95,
  "truncation": "disabled",
  "usage": {
    "context_details": {
      "input_tokens": 239,
      "output_tokens": 41
    },
    "extra_properties": {
      "google": {
        "traffic_type": "ON_DEMAND"
      }
    },
    "input_tokens": 239,
    "input_tokens_details": {
      "cached_tokens": 0
    },
    "num_server_side_tools_used": 0,
    "num_sources_used": 0,
    "output_tokens": 41,
    "output_tokens_details": {
      "reasoning_tokens": 40
    },
    "total_tokens": 280
  },
  "user": null
}
```

### REST


設定好環境之後，您可以使用 REST 測試文字提示詞。下列範例將請求傳送至發布者模型端點。


使用任何請求資料之前，請先進行下列替換：

- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：您的 Google Cloud 專案 ID。
- <var class="edit" scope="MODEL" translate="no">MODEL</var>：您要使用的模型名稱，例如 `xai/grok-4.7`。
- <var class="edit" scope="PREVIOUS_RESPONSE_ID" translate="no">PREVIOUS_RESPONSE_ID</var>：前一個回應的 ID。


HTTP 方法與 URL：

```
POST https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/endpoints/openapi/responses
```


請求 JSON 主體：

```
{
  "model": "MODEL",
  "input": "What is the second color?",
  "previous_response_id": "PREVIOUS_RESPONSE_ID",
  "store": true
}
```

若要傳送請求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **注意：** 下列指令使用應用程式預設憑證（Application Default Credentials）。如果您尚未設定，請執行 [`gcloud auth application-default login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/application-default/login.md.txt)。如需詳細資訊，請參閱[為本機開發環境設定 ADC](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt)。


將請求主體儲存在名為 `request.json` 的檔案中，然後執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/endpoints/openapi/responses"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令使用應用程式預設憑證（Application Default Credentials）。如果您尚未設定，請執行 [`gcloud auth application-default login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/application-default/login.md.txt)。如需詳細資訊，請參閱[為本機開發環境設定 ADC](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt)。


將請求主體儲存在名為 `request.json` 的檔案中，然後執行下列指令：

```
$cred = gcloud auth application-default print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/endpoints/openapi/responses" | Select-Object -Expand Content
```

下列範例顯示完整的 curl 請求：

```bash
curl -X POST \
  -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
  -H "Content-Type: application/json" \
  "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/endpoints/openapi/responses" \
  -d '{
    "model": "xai/grok-4.7",
    "input": "What is the second color?",
    "previous_response_id": "5f76a045-71d9-45af-8b07-1f2feae0675a",
    "store": true
  }'
```

第 2 輪的回應範例：

```
{
  "background": false,
  "completed_at": 1793835029,
  "created_at": 1793835029,
  "error": null,
  "frequency_penalty": 0,
  "id": "ee8b6aa6-777e-4aa2-8db4-46bbfe84491b",
  "incomplete_details": null,
  "instructions": null,
  "max_output_tokens": null,
  "max_tool_calls": null,
  "metadata": {
    "system_fingerprint": "fp_grok47_0"
  },
  "model": "xai/grok-4.7",
  "object": "response",
  "output": [
    {
      "content": [
        {
          "annotations": [],
          "logprobs": [],
          "text": "amber",
          "type": "output_text"
        }
      ],
      "id": "msg_ee8b6aa6-777e-4aa2-8db4-46bbfe84491b",
      "role": "assistant",
      "status": "completed",
      "type": "message"
    }
  ],
  "parallel_tool_calls": true,
  "presence_penalty": 0,
  "previous_response_id": "5f76a045-71d9-45af-8b07-1f2feae0675a",
  "prompt_cache_key": null,
  "reasoning": {
    "effort": "high",
    "summary": "detailed"
  },
  "safety_identifier": null,
  "service_tier": "default",
  "status": "completed",
  "store": true,
  "temperature": 0.7,
  "text": {
    "format": {
      "type": "text"
    }
  },
  "tool_choice": "auto",
  "tools": [],
  "top_logprobs": 0,
  "top_p": 0.95,
  "truncation": "disabled",
  "usage": {
    "context_details": {
      "input_tokens": 239,
      "output_tokens": 41
    },
    "extra_properties": {
      "google": {
        "traffic_type": "ON_DEMAND"
      }
    },
    "input_tokens": 239,
    "input_tokens_details": {
      "cached_tokens": 0
    },
    "num_server_side_tools_used": 0,
    "num_sources_used": 0,
    "output_tokens": 41,
    "output_tokens_details": {
      "reasoning_tokens": 40
    },
    "total_tokens": 280
  },
  "user": null
}
```

<br />

### 取得回應

您可以透過 ID 擷取先前產生的回應。

### Python


嘗試這個範例之前，請先按照[使用用戶端程式庫的 Agent Platform 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries)中的 Python 設定說明操作。


若要向 Agent Platform 進行驗證，請設定應用程式預設憑證（Application Default Credentials）。如需詳細資訊，請參閱

[為本機開發環境設定驗證](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt)。

執行這個範例之前，請務必設定 `OPENAI_BASE_URL` 環境變數或設定 oauth 憑證。如需詳細資訊，請參閱[驗證與憑證](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/migrate/openai/auth-and-credentials.md.txt)。

```python
import json
import google.auth
import google.auth.transport.requests
from openai import OpenAI
credentials, _ = google.auth.default(
    scopes=["https://www.googleapis.com/auth/cloud-platform"]
)
credentials.refresh(google.auth.transport.requests.Request())
client = OpenAI(
    base_url="https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/endpoints/openapi",
    api_key=credentials.token,
)
response_id = "RESPONSE_ID"
retrieved_response = client.responses.retrieve(response_id)
print(json.dumps(retrieved_response.model_dump(), indent=2))
```

- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：您的 Google Cloud 專案 ID。
- <var class="edit" scope="RESPONSE_ID" translate="no">RESPONSE_ID</var>：要擷取的回應的 ID。

回應範例：

```json
{
  "background": false,
  "completed_at": 1793834418,
  "created_at": 1793834418,
  "error": null,
  "frequency_penalty": 0,
  "id": "5f76a045-71d9-45af-8b07-1f2feae0675a",
  "incomplete_details": null,
  "instructions": null,
  "max_output_tokens": null,
  "max_tool_calls": null,
  "metadata": {
    "system_fingerprint": "fp_grok47_0"
  },
  "model": "xai/grok-4.7",
  "object": "response",
  "output": [
    {
      "content": [
        {
          "annotations": [],
          "logprobs": [],
          "text": "cerulean amber violet",
          "type": "output_text"
        }
      ],
      "id": "msg_5f76a045-71d9-45af-8b07-1f2feae0675a",
      "role": "assistant",
      "status": "completed",
      "type": "message"
    }
  ],
  "parallel_tool_calls": true,
  "presence_penalty": 0,
  "previous_response_id": null,
  "prompt_cache_key": null,
  "reasoning": {
    "effort": "high",
    "summary": "detailed"
  },
  "safety_identifier": null,
  "service_tier": "default",
  "status": "completed",
  "store": true,
  "temperature": 0.7,
  "text": {
    "format": {
      "type": "text"
    }
  },
  "tool_choice": "auto",
  "tools": [],
  "top_logprobs": 0,
  "top_p": 0.95,
  "truncation": "disabled",
  "usage": {
    "context_details": {
      "input_tokens": 220,
      "output_tokens": 144
    },
    "extra_properties": {
      "google": {
        "traffic_type": "ON_DEMAND"
      }
    },
    "input_tokens": 220,
    "input_tokens_details": {
      "cached_tokens": 0
    },
    "num_server_side_tools_used": 0,
    "num_sources_used": 0,
    "output_tokens": 144,
    "output_tokens_details": {
      "reasoning_tokens": 139
    },
    "total_tokens": 364
  },
  "user": null
}
```

### REST


設定好環境之後，您可以使用 REST 測試文字提示詞。下列範例將請求傳送至發布者模型端點。


使用任何請求資料之前，請先進行下列替換：

- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：您的 Google Cloud 專案 ID。
- <var class="edit" scope="RESPONSE_ID" translate="no">RESPONSE_ID</var>：要擷取的回應的 ID。


HTTP 方法與 URL：

```
GET https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/endpoints/openapi/responses/RESPONSE_ID
```

若要傳送請求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **注意：** 下列指令使用應用程式預設憑證（Application Default Credentials）。如果您尚未設定，請執行 [`gcloud auth application-default login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/application-default/login.md.txt)。如需詳細資訊，請參閱[為本機開發環境設定 ADC](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt)。


執行下列指令：

```
curl -X GET \
     -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
     "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/endpoints/openapi/responses/RESPONSE_ID"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令使用應用程式預設憑證（Application Default Credentials）。如果您尚未設定，請執行 [`gcloud auth application-default login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/application-default/login.md.txt)。如需詳細資訊，請參閱[為本機開發環境設定 ADC](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt)。


執行下列指令：

```
$cred = gcloud auth application-default print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method GET `
    -Headers $headers `
    -Uri "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/endpoints/openapi/responses/RESPONSE_ID" | Select-Object -Expand Content
```

下列範例顯示完整的 curl 請求：

```bash
curl -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
  -H "Content-Type: application/json" \
  "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/endpoints/openapi/responses/5f76a045-71d9-45af-8b07-1f2feae0675a"
```

回應範例：

```
{
  "background": false,
  "completed_at": 1793834418,
  "created_at": 1793834418,
  "error": null,
  "frequency_penalty": 0,
  "id": "5f76a045-71d9-45af-8b07-1f2feae0675a",
  "incomplete_details": null,
  "instructions": null,
  "max_output_tokens": null,
  "max_tool_calls": null,
  "metadata": {
    "system_fingerprint": "fp_grok47_0"
  },
  "model": "xai/grok-4.7",
  "object": "response",
  "output": [
    {
      "content": [
        {
          "annotations": [],
          "logprobs": [],
          "text": "cerulean amber violet",
          "type": "output_text"
        }
      ],
      "id": "msg_5f76a045-71d9-45af-8b07-1f2feae0675a",
      "role": "assistant",
      "status": "completed",
      "type": "message"
    }
  ],
  "parallel_tool_calls": true,
  "presence_penalty": 0,
  "previous_response_id": null,
  "prompt_cache_key": null,
  "reasoning": {
    "effort": "high",
    "summary": "detailed"
  },
  "safety_identifier": null,
  "service_tier": "default",
  "status": "completed",
  "store": true,
  "temperature": 0.7,
  "text": {
    "format": {
      "type": "text"
    }
  },
  "tool_choice": "auto",
  "tools": [],
  "top_logprobs": 0,
  "top_p": 0.95,
  "truncation": "disabled",
  "usage": {
    "context_details": {
      "input_tokens": 220,
      "output_tokens": 144
    },
    "extra_properties": {
      "google": {
        "traffic_type": "ON_DEMAND"
      }
    },
    "input_tokens": 220,
    "input_tokens_details": {
      "cached_tokens": 0
    },
    "num_server_side_tools_used": 0,
    "num_sources_used": 0,
    "output_tokens": 144,
    "output_tokens_details": {
      "reasoning_tokens": 139
    },
    "total_tokens": 364
  },
  "user": null
}
```

<br />

### 刪除回應

您可以透過 ID 刪除先前產生的回應。

刪除回應之後，您將無法擷取該回應，也無法在新請求中將其 ID 用作 `previous_response_id`。刪除回應並不會將其內容從同一對話的後續回應中移除：每個透過 `previous_response_id` 參照它的回應，都會保留該內容作為上下文，直到您也刪除該回應為止。若要移除整段對話，請刪除其中每個已儲存的回應。

### Python


嘗試這個範例之前，請先按照[使用用戶端程式庫的 Agent Platform 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries)中的 Python 設定說明操作。


若要向 Agent Platform 進行驗證，請設定應用程式預設憑證（Application Default Credentials）。如需詳細資訊，請參閱

[為本機開發環境設定驗證](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt)。

執行這個範例之前，請務必設定 `OPENAI_BASE_URL` 環境變數或設定 oauth 憑證。如需詳細資訊，請參閱[驗證與憑證](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/migrate/openai/auth-and-credentials.md.txt)。

```python
import google.auth
import google.auth.transport.requests
from openai import OpenAI
credentials, _ = google.auth.default(
    scopes=["https://www.googleapis.com/auth/cloud-platform"]
)
credentials.refresh(google.auth.transport.requests.Request())
client = OpenAI(
    base_url="https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/endpoints/openapi",
    api_key=credentials.token,
)
response_id = "RESPONSE_ID"
delete_response = client.responses.delete(response_id)
print(delete_response)
```

- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：您的 Google Cloud 專案 ID。
- <var class="edit" scope="RESPONSE_ID" translate="no">RESPONSE_ID</var>：要刪除的回應的 ID。

回應範例：

```json
{
  "deleted": true,
  "id": "5f76a045-71d9-45af-8b07-1f2feae0675a",
  "object": "response"
}
```

### REST


設定好環境之後，您可以使用 REST 測試文字提示詞。下列範例將請求傳送至發布者模型端點。


使用任何請求資料之前，請先進行下列替換：

- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：您的 Google Cloud 專案 ID。
- <var class="edit" scope="RESPONSE_ID" translate="no">RESPONSE_ID</var>：要刪除的回應的 ID。


HTTP 方法與 URL：

```
DELETE https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/endpoints/openapi/responses/RESPONSE_ID
```

若要傳送請求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **注意：** 下列指令使用應用程式預設憑證（Application Default Credentials）。如果您尚未設定，請執行 [`gcloud auth application-default login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/application-default/login.md.txt)。如需詳細資訊，請參閱[為本機開發環境設定 ADC](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt)。


執行下列指令：

```
curl -X DELETE \
     -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
     "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/endpoints/openapi/responses/RESPONSE_ID"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令使用應用程式預設憑證（Application Default Credentials）。如果您尚未設定，請執行 [`gcloud auth application-default login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/application-default/login.md.txt)。如需詳細資訊，請參閱[為本機開發環境設定 ADC](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt)。


執行下列指令：

```
$cred = gcloud auth application-default print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method DELETE `
    -Headers $headers `
    -Uri "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/endpoints/openapi/responses/RESPONSE_ID" | Select-Object -Expand Content
```

下列範例顯示完整的 curl 請求：

```bash
curl -X DELETE \
  -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
  -H "Content-Type: application/json" \
  "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/endpoints/openapi/responses/5f76a045-71d9-45af-8b07-1f2feae0675a"
```

回應範例：

```
{
  "deleted": true,
  "id": "5f76a045-71d9-45af-8b07-1f2feae0675a",
  "object": "response"
}
```

<br />

## 後續步驟

- 進一步瞭解 [Grok 模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/grok.md.txt)。
- 瞭解如何使用[搭配 Responses API 的函式呼叫](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/grok/capabilities/function-calling.md.txt#responses-api)。
- 瞭解如何使用[搭配 Responses API 的結構化輸出](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/grok/capabilities/structured-output.md.txt#responses-api)。