---
title: "使用 Llama 模型"
original_title: "Use Llama"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/llama/use-llama"
lastmod: "2026-11-20T00:25:38+00:00"
---

您可以使用 curl 指令，透過下列模型名稱將請求傳送至 Gemini Enterprise Agent Platform 端點：

- 若是 Llama 4 Maverick 17B-128E，請使用 `llama-4-maverick-17b-128e-instruct-maas`
- 若是 Llama 4 Scout 17B-16E，請使用 `llama-4-scout-17b-16e-instruct-maas`

若要瞭解如何對 Llama 模型進行串流與非串流呼叫，請參閱[呼叫開放模型的 MaaS API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/call-open-model-apis.md.txt)。

> [!NOTE]
> 若要查看使用 Automatic side-by-side（AutoSxS）評估來評估 Llama 3.1 模型的範例，請在下列其中一個環境中執行「Evaluate Llama 3.1 models using Agent Platform AutoSxS」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)Open in Colab](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/community/model_garden/model_garden_openai_api_llama3_1.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)Open in Colab Enterprise](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fcommunity%2Fmodel_garden%2Fmodel_garden_openai_api_llama3_1.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)Open
> in Agent Platform Workbench](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/vertex-ai-samples/main/notebooks/community/model_garden/model_garden_openai_api_llama3_1.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)View on GitHub](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/community/model_garden/model_garden_openai_api_llama3_1.ipynb)

### 事前準備

若要搭配 Gemini Enterprise Agent Platform 使用 Llama 模型，您必須執行下列步驟。必須啟用 Agent Platform API（`aiplatform.googleapis.com`）與 Cloud Commerce Consumer Procurement API（`cloudcommerceconsumerprocurement.googleapis.com`），才能在 Gemini Enterprise Agent Platform 上使用 Llama 模型。如果您已有啟用這些 API 的現有專案，可以使用該專案，不必另外建立新專案。

> [!NOTE]
> **注意：** 若要使用 Llama 4 Model-as-a-Service 端點，您必須在模型資訊卡上接受最終使用者授權協議（EULA）。

1. 前往下列其中一個 Model Garden 模型資訊卡，然後按一下 **Enable**：
   - [前往 Llama 4 Maverick 17B-128E 模型資訊卡](https://console.cloud.google.com/agent-platform/publishers/meta/model-garden/llama-4-maverick-17b-128e-instruct-maas)
   - [前往 Llama 4 Scout 17B-16E 模型資訊卡](https://console.cloud.google.com/agent-platform/publishers/meta/model-garden/llama-4-maverick-17b-128e-instruct-maas)

### 必要角色


若要取得啟用與使用 Llama 模型所需的權限，請要求管理員在您的專案中授予您下列 IAM 角色：

- [Agent Platform User](https://docs.cloud.google.com/iam/docs/roles-permissions/aiplatform.md.txt#aiplatform.user)（`roles/aiplatform.user`）
- [Consumer Procurement Entitlement Manager](https://docs.cloud.google.com/iam/docs/roles-permissions/consumerprocurement.md.txt#consumerprocurement.entitlementManager)（`roles/consumerprocurement.entitlementManager`）


如需授予角色的詳細資訊，請參閱[管理專案、資料夾與機構的存取權](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access.md.txt)。


您或許也能透過[自訂角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles)或其他[預先定義的角色](https://docs.cloud.google.com/iam/docs/roles-overview#predefined)取得必要權限。

如需授予權限與設定合作夥伴模型機構政策的詳細資訊，請參閱[授予使用者合作夥伴模型的存取權](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/use-partner-models.md.txt#grant-permissions)。

### 對 Llama 模型進行串流呼叫

下列範例對 Llama 模型進行串流呼叫。

### REST


設定好環境之後，您可以使用 REST 測試文字提示詞。下列範例將請求傳送至發布者模型端點。


使用任何請求資料之前，請先進行下列替換：

- <var class="edit" scope="LOCATION" translate="no">LOCATION</var>：支援 Llama 模型的區域，例如 `us-east5`。
- <var class="edit" scope="MODEL" translate="no">MODEL</var>：您要使用的模型名稱，例如 `llama-4-maverick-17b-128e-instruct-maas`。
- <var class="edit" scope="ROLE" translate="no">ROLE</var>：與訊息相關聯的角色。您可以指定 `user` 或 `assistant`。第一則訊息必須使用 `user` 角色。模型以交替的 `user` 與 `assistant` 輪次運作。如果最後一則訊息使用 `assistant` 角色，回應內容會直接從該訊息的內容接續。您可以用這種方式限制模型回應的一部分。
- <var class="edit" scope="CONTENT" translate="no">CONTENT</var>：`user` 或 `assistant` 訊息的內容，例如文字。
- <var class="edit" scope="MAX_OUTPUT_TOKENS" translate="no">MAX_OUTPUT_TOKENS</var>：回應中可產生的 token 數量上限。一個 token 約為四個字元。100 個 token 約相當於 60 到 80 個單字。

  若要較短的回應請指定較低的值，若可能需要較長的回應請指定較高的值。
- <var class="edit" scope="STREAM" translate="no">STREAM</var>：布林值，指定是否串流回應。串流回應可降低終端使用延遲的感受。設為 `true` 可串流回應，設為 `false` 則一次回傳完整回應。


HTTP 方法與 URL：

```
POST https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/endpoints/openapi/chat/completions
```


請求 JSON 主體：

```
{
  "model": "meta/MODEL",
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

若要傳送請求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以您的使用者帳戶登入 `gcloud` CLI，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)（會自動為您登入 `gcloud` CLI）。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，然後執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/endpoints/openapi/chat/completions"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，然後執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/endpoints/openapi/chat/completions" | Select-Object -Expand Content
```

您應該會收到類似下列內容的 JSON 回應。

#### Response

```
data: {
  "choices": [
    {
      "delta": {
        "content": "CONTENT",
        "role": "assistant"
      },
      "index": 0
    }
  ],
  "model": "meta/MODEL_NAME",
  "object": "chat.completion.chunk"
}

data: {
  "choices": [
    {
      "delta": {
        "content": "CONTENT",
        "role": "assistant"
      },
      "finish_reason": "stop",
      "index": 0
    }
  ],
  "model": "meta/MODEL_NAME",
  "object": "chat.completion.chunk",
  "usage": {
    "completion_tokens": 131,
    "prompt_tokens": 14,
    "total_tokens": 145
  }
}
```

<br />

### 對 Llama 模型進行單次（unary）呼叫

下列範例對 Llama 模型進行單次呼叫。

### REST


設定好環境之後，您可以使用 REST 測試文字提示詞。下列範例將請求傳送至發布者模型端點。


使用任何請求資料之前，請先進行下列替換：

- <var class="edit" scope="LOCATION" translate="no">LOCATION</var>：支援 Llama 模型的區域，例如 `us-east5`。
- <var class="edit" scope="MODEL" translate="no">MODEL</var>：您要使用的模型名稱，例如 `llama-4-maverick-17b-128e-instruct-maas`。
- <var class="edit" scope="ROLE" translate="no">ROLE</var>：與訊息相關聯的角色。您可以指定 `user` 或 `assistant`。第一則訊息必須使用 `user` 角色。模型以交替的 `user` 與 `assistant` 輪次運作。如果最後一則訊息使用 `assistant` 角色，回應內容會直接從該訊息的內容接續。您可以用這種方式限制模型回應的一部分。
- <var class="edit" scope="CONTENT" translate="no">CONTENT</var>：`user` 或 `assistant` 訊息的內容，例如文字。
- <var class="edit" scope="MAX_OUTPUT_TOKENS" translate="no">MAX_OUTPUT_TOKENS</var>：回應中可產生的 token 數量上限。一個 token 約為四個字元。100 個 token 約相當於 60 到 80 個單字。

  若要較短的回應請指定較低的值，若可能需要較長的回應請指定較高的值。
- <var class="edit" scope="STREAM" translate="no">STREAM</var>：布林值，指定是否串流回應。串流回應可降低終端使用延遲的感受。設為 `true` 可串流回應，設為 `false` 則一次回傳完整回應。


HTTP 方法與 URL：

```
POST https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/endpoints/openapi/chat/completions
```


請求 JSON 主體：

```
{
  "model": "meta/MODEL",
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

若要傳送請求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以您的使用者帳戶登入 `gcloud` CLI，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)（會自動為您登入 `gcloud` CLI）。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，然後執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/endpoints/openapi/chat/completions"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，然後執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/endpoints/openapi/chat/completions" | Select-Object -Expand Content
```

您應該會收到類似下列內容的 JSON 回應。

#### Response

```
{
  "choices": [
    {
      "finish_reason": "stop",
      "index": 0,
      "message": {
        "content": "CONTENT",
        "role": "assistant"
      }
    }
  ],
  "model": "meta/llama-4-maverick-17b-128e-instruct-maas",
  "object": "chat.completion",
  "usage": {
    "completion_tokens": 367,
    "prompt_tokens": 14,
    "total_tokens": 381
  }
}
```

<br />

### 使用 Agent Studio

對於 Llama 模型，您可以使用 Agent Studio 在 Google Cloud 主控台中快速建立原型並測試生成式 AI 模型。舉例來說，您可以使用 Agent Studio 將 Llama 模型的回應與其他支援的模型（例如 Google 的 Gemini）進行比較。

## Llama 模型的區域可用性與配額

對於 Llama 模型，模型可用的每個區域都適用一項配額。配額以每分鐘查詢次數（QPM）表示。

| 模型 | 區域 | 配額 | 上下文長度 |
|---|---|---|---|
| Llama 4 Maverick 17B-128E |
| `us-east5` |   | 524,288 |
| Llama 4 Scout 17B-16E |
| `us-east5` |   | 1,310,720 |

如果您想提高 Agent Platform 的任何配額，可以使用 Google Cloud 主控台申請提高配額。如需配額的詳細資訊，請參閱 [Cloud Quotas 總覽](https://docs.cloud.google.com/docs/quotas/overview.md.txt)。
