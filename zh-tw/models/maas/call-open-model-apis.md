---
title: "呼叫開放模型 API"
original_title: "Call open model APIs"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/call-open-model-apis"
lastmod: "2026-11-20T00:25:30+00:00"
---

Gemini Enterprise Agent Platform 上的許多開放模型，都透過 Gemini Enterprise Agent Platform [Chat Completions API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints.chat/completions.md.txt)，以全代管、無伺服器模型的形式提供 API。這些模型不需要佈建或管理基礎架構。

你可以串流回應，以降低終端使用者感受到的延遲。串流回應會使用*伺服器傳送事件*（SSE）逐步串流回應內容。

本頁說明如何對支援 OpenAI chat completions API 的開放模型進行串流與非串流呼叫。如需 Llama 專屬的注意事項，請參閱[請求 Llama 預測](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/llama/use-llama.md.txt)。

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

## 對開放模型進行串流呼叫

下列範例會對開放模型進行串流呼叫：

### Python


試用這個範例之前，請先按照[使用用戶端程式庫的 Agent Platform 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries)中的 Python 設定說明操作。


如要向 Agent Platform 進行驗證，請設定應用程式預設憑證。詳情請參閱

[為本機開發環境設定驗證](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt)。

執行這個範例之前，請務必設定 `OPENAI_BASE_URL` 環境變數。詳情請參閱[驗證與憑證](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/migrate/openai/auth-and-credentials.md.txt)。

```python
from openai import OpenAI
client = OpenAI()

stream = client.chat.completions.create(
    model="MODEL",
    messages=[{"role": "ROLE", "content": "CONTENT"}],
    max_tokens=MAX_OUTPUT_TOKENS,
    stream=True,
)
for chunk in stream:
    print(chunk.choices[0].delta.content or "", end="")
```

- <var class="edit" scope="MODEL" translate="no">MODEL</var>：你想使用的模型名稱，例如 `openai/gpt-oss-120b-maas`。
- <var class="edit" scope="ROLE" translate="no">ROLE</var>：與訊息相關聯的角色。你可以指定 `user` 或 `assistant`。第一則訊息必須使用 `user` 角色。模型會以 `user` 和 `assistant` 輪流對話的方式運作。如果最後一則訊息使用 `assistant` 角色，回應內容會直接接續該訊息的內容。你可以利用這一點來限制模型回應的一部分。
- <var class="edit" scope="CONTENT" translate="no">CONTENT</var>：`user` 或 `assistant` 訊息的內容，例如文字。
- <var class="edit" scope="MAX_OUTPUT_TOKENS" translate="no">MAX_OUTPUT_TOKENS</var>：回應中可產生的 token 數量上限。一個 token 約為四個字元。100 tokens 大約相當於 60 到 80 個單字。

  若要較短的回應請指定較小的值，若可能需要較長的回應請指定較大的值。

### REST


設定好環境之後，你可以使用 REST 測試文字提示詞。下列範例會將請求傳送至發布者模型端點。


使用任何請求資料之前，請先進行下列替換：

- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：你的 Google Cloud 專案 ID。
- <var class="edit" scope="MODEL" translate="no">MODEL</var>：你想使用的模型名稱，例如 `openai/gpt-oss-120b-maas`。
- <var class="edit" scope="ROLE" translate="no">ROLE</var>：與訊息相關聯的角色。你可以指定 `user` 或 `assistant`。第一則訊息必須使用 `user` 角色。模型會以 `user` 和 `assistant` 輪流對話的方式運作。如果最後一則訊息使用 `assistant` 角色，回應內容會直接接續該訊息的內容。你可以利用這一點來限制模型回應的一部分。
- <var class="edit" scope="CONTENT" translate="no">CONTENT</var>：`user` 或 `assistant` 訊息的內容，例如文字。
- <var class="edit" scope="MAX_OUTPUT_TOKENS" translate="no">MAX_OUTPUT_TOKENS</var>：回應中可產生的 token 數量上限。一個 token 約為四個字元。100 tokens 大約相當於 60 到 80 個單字。

  若要較短的回應請指定較小的值，若可能需要較長的回應請指定較大的值。
- <var class="edit" scope="STREAM" translate="no">STREAM</var>：指定是否串流回應的布林值。串流回應可降低終端使用者感受到的延遲。設為 `true` 可串流回應，設為 `false` 則一次傳回完整回應。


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
      "role": "ROLE",
      "content": "CONTENT"
    }
  ],
  "max_tokens": MAX_OUTPUT_TOKENS,
  "stream": true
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

你應該會收到類似下列內容的 JSON 回應。

#### 回應

```
data: {
  "choices": [
    {
      "delta": {
        "content": "CONTENT",
        "role": "assistant"
      },
      "index": 0,
      "logprobs": null
    }
  ],
  "created": 1234567890,
  "id": "2025-06-11|10:00:00.292195-07|9.7.144.202|-123456789",
  "model": "MODEL",
  "object": "chat.completion.chunk",
  "system_fingerprint": ""
}

data: {
  "choices": [
    {
      "delta": {
        "content": "CONTENT",
        "role": "assistant"
      },
      "finish_reason": "stop",
      "index": 0,
      "logprobs": null
    }
  ],
  "created": 1234567890,
  "id": "2025-06-11|10:00:00.292195-07|9.7.144.202|-123456789",
  "model": "MODEL",
  "object": "chat.completion.chunk",
  "system_fingerprint": "",
  "usage": {
    "completion_tokens": 131,
    "prompt_tokens": 14,
    "total_tokens": 145
  }
}

data: [DONE]
```

<br />

## 對開放模型進行非串流呼叫

下列範例會對開放模型進行非串流呼叫：

### Python


試用這個範例之前，請先按照[使用用戶端程式庫的 Agent Platform 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries)中的 Python 設定說明操作。


如要向 Agent Platform 進行驗證，請設定應用程式預設憑證。詳情請參閱

[為本機開發環境設定驗證](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt)。

執行這個範例之前，請務必設定 `OPENAI_BASE_URL` 環境變數。詳情請參閱[驗證與憑證](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/migrate/openai/auth-and-credentials.md.txt)。

```python
from openai import OpenAI
client = OpenAI()

completion = client.chat.completions.create(
    model="MODEL",
    messages=[{"role": "ROLE", "content": "CONTENT"}],
    max_tokens=MAX_OUTPUT_TOKENS,
    stream=False,
)
print(completion.choices[0].message)
```

- <var class="edit" scope="MODEL" translate="no">MODEL</var>：你想使用的模型名稱，例如 `openai/gpt-oss-120b-maas`。
- <var class="edit" scope="ROLE" translate="no">ROLE</var>：與訊息相關聯的角色。你可以指定 `user` 或 `assistant`。第一則訊息必須使用 `user` 角色。模型會以 `user` 和 `assistant` 輪流對話的方式運作。如果最後一則訊息使用 `assistant` 角色，回應內容會直接接續該訊息的內容。你可以利用這一點來限制模型回應的一部分。
- <var class="edit" scope="CONTENT" translate="no">CONTENT</var>：`user` 或 `assistant` 訊息的內容，例如文字。
- <var class="edit" scope="MAX_OUTPUT_TOKENS" translate="no">MAX_OUTPUT_TOKENS</var>：回應中可產生的 token 數量上限。一個 token 約為四個字元。100 tokens 大約相當於 60 到 80 個單字。

  若要較短的回應請指定較小的值，若可能需要較長的回應請指定較大的值。

### REST


設定好環境之後，你可以使用 REST 測試文字提示詞。下列範例會將請求傳送至發布者模型端點。


使用任何請求資料之前，請先進行下列替換：

- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：你的 Google Cloud 專案 ID。
- <var class="edit" scope="MODEL" translate="no">MODEL</var>：你想使用的模型名稱，例如 `openai/gpt-oss-120b-maas`。
- <var class="edit" scope="ROLE" translate="no">ROLE</var>：與訊息相關聯的角色。你可以指定 `user` 或 `assistant`。第一則訊息必須使用 `user` 角色。模型會以 `user` 和 `assistant` 輪流對話的方式運作。如果最後一則訊息使用 `assistant` 角色，回應內容會直接接續該訊息的內容。你可以利用這一點來限制模型回應的一部分。
- <var class="edit" scope="CONTENT" translate="no">CONTENT</var>：`user` 或 `assistant` 訊息的內容，例如文字。
- <var class="edit" scope="MAX_OUTPUT_TOKENS" translate="no">MAX_OUTPUT_TOKENS</var>：回應中可產生的 token 數量上限。一個 token 約為四個字元。100 tokens 大約相當於 60 到 80 個單字。

  若要較短的回應請指定較小的值，若可能需要較長的回應請指定較大的值。
- <var class="edit" scope="STREAM" translate="no">STREAM</var>：指定是否串流回應的布林值。串流回應可降低終端使用者感受到的延遲。設為 `true` 可串流回應，設為 `false` 則一次傳回完整回應。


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
      "role": "ROLE",
      "content": "CONTENT"
    }
  ],
  "max_tokens": MAX_OUTPUT_TOKENS,
  "stream": false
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
        "content": "CONTENT",
        "role": "assistant"
      }
    }
  ],
  "created": 1234567890,
  "id": "2025-06-11|10:00:00.292195-07|9.7.144.202|-123456789",
  "model": "MODEL",
  "object": "chat.completion",
  "system_fingerprint": "",
  "usage": {
    "completion_tokens": 367,
    "prompt_tokens": 14,
    "total_tokens": 381
  }
}
```

<br />

## 區域端點與全球端點

使用區域端點時，請求會由你指定的區域提供服務。如果有資料落地（data residency）需求，或某個模型不支援全球端點，請使用區域端點。

使用全球端點時，Google 可以從你所用模型支援的任何區域處理並提供你的請求。在某些情況下，這可能會導致較高的延遲。全球端點有助於提升整體可用性並減少錯誤。

使用全球端點與區域端點的價格並無差異。不過，全球端點的配額與支援的模型功能可能與區域端點不同。詳情請參閱相關的第三方模型頁面。

### 指定全球端點

如要使用全球端點，請將區域設為 `global`。

舉例來說，curl 指令的請求網址使用下列格式：
`https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/endpoints/openapi`

Agent Platform SDK 預設使用區域端點。如要使用全球端點，請將區域設為 `GLOBAL`。

### 限制全球 API 端點的使用

如要協助強制使用區域端點，可以使用機構政策限制 `constraints/gcp.restrictEndpointUsage` 來封鎖對全球 API 端點的請求。詳情請參閱[限制端點使用](https://docs.cloud.google.com/docs/security/compliance/restrict-endpoint-usage.md.txt)。

## 後續步驟

- 瞭解如何使用[函式呼叫](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/capabilities/function-calling.md.txt)。
- 瞭解[結構化輸出](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/capabilities/structured-output.md.txt)。
- 瞭解[批次預測](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/capabilities/batch-prediction.md.txt)。
