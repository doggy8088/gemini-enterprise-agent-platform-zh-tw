---
title: "Mistral"
original_title: "Mistral"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/mistral"
lastmod: "2026-11-20T00:25:30+00:00"
---

> [!NOTE]
> **注意：** Mistral AI 模型並非 Google 產品，其在 Gemini Enterprise Agent Platform 上的供應受[服務專屬條款](https://cloud.google.com/terms/service-terms)中 AI/ML 服務章節「Separate Offerings」條款規範，以及相關模型資訊卡中的個別條款約束。

Gemini Enterprise Agent Platform 上的 Mistral AI 模型以 API 形式提供全代管、無伺服器的模型。如要在 Agent Platform 上使用 Mistral AI 模型，請直接將請求傳送至 Agent Platform API 端點。由於 Mistral AI 模型使用代管 API，無須佈建或管理基礎架構。

您可以串流回應，減少終端使用者感受到的延遲。串流回應會使用伺服器傳送事件（server-sent events，SSE）逐步串流回應內容。

Mistral AI 模型採隨用隨付制。如需隨用隨付定價，請參閱 Gemini Enterprise Agent Platform [定價頁面](https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing#partner-models)上的 Mistral AI 模型定價。

> [!NOTE]
> 如需在 Agent Platform 上開始使用 Mistral AI 模型的範例，請在下列任一環境中執行「Getting Started with Mistral AI Models」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)在 Colab 中開啟](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/generative_ai/mistralai_intro.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)在 Colab Enterprise 中開啟](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fgenerative_ai%2Fmistralai_intro.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)在 Agent Platform Workbench 中開啟](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/vertex-ai-samples/main/notebooks/official/generative_ai/mistralai_intro.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/generative_ai/mistralai_intro.ipynb)

## 可用的 Mistral AI 模型

以下模型由 Mistral AI 提供，可在 Gemini Enterprise Agent Platform 上使用。如要存取 Mistral AI 模型，請前往其 Model Garden 模型資訊卡。
[Mistral Medium 3](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/mistral/mistral-medium-3.md.txt) 為進階推理、程式設計、長上下文文件理解、單節點高輸送量與代理工作流程設計的多功能多模態模型。[Mistral OCR (25.05)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/mistral/mistral-ocr.md.txt) 光學字元辨識 API，具備豐富的文件理解能力，可擷取交錯的圖像、表格、圖表與 LaTeX 格式，適用於多模態 RAG 管線。[Mistral Small 3.1 (25.03)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/mistral/mistral-small-3-1.md.txt) 多功能、低延遲的多模態模型，具備 128,000 token 的上下文視窗，針對高效率聊天、程式設計與指令遵循最佳化。[Codestral 2](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/mistral/codestral-2.md.txt) 專門的程式碼生成模型，為高精確度的中間填補（fill-in-the-middle，FIM）補全、程式碼審查、重構與開發人員工具打造。

## 使用 Mistral AI 模型

您可以使用 curl 指令，將請求傳送至 Gemini Enterprise Agent Platform 端點，並使用下列模型名稱：

- Mistral Medium 3 使用 `mistral-medium-3`
- Mistral OCR (25.05) 使用 `mistral-ocr-2505`
- Mistral Small 3.1 (25.03) 使用 `mistral-small-2503`
- Codestral 2 使用 `codestral-2`

如需使用 Mistral AI SDK 的詳細資訊，請參閱 [Mistral AI Gemini Enterprise Agent Platform 文件](https://docs.mistral.ai/deployment/cloud/vertex/)。

### 事前準備

如要將 Mistral AI 模型與 Gemini Enterprise Agent Platform 搭配使用，必須執行下列步驟。使用 Gemini Enterprise Agent Platform 必須啟用 Agent Platform API（`aiplatform.googleapis.com`）。如果您已有啟用 Agent Platform API 的專案，可以直接使用該專案，不必新建專案。

1. 前往下列任一 Model Garden 模型資訊卡，然後按一下**啟用**：
   - [前往 Mistral Medium 3 模型資訊卡](https://console.cloud.google.com/agent-platform/publishers/mistralai/model-garden/mistral-medium-3)
   - [前往 Mistral OCR (25.05) 模型資訊卡](https://console.cloud.google.com/agent-platform/publishers/mistralai/model-garden/mistral-ocr-2505)
   - [前往 Mistral Small 3.1 (25.03) 模型資訊卡](https://console.cloud.google.com/agent-platform/publishers/mistralai/model-garden/mistral-small-2503)
   - [前往 Codestral 2 模型資訊卡](https://console.cloud.google.com/agent-platform/publishers/mistralai/model-garden/codestral-2)

#### 對 Mistral AI 模型進行串流呼叫

以下範例會對 Mistral AI 模型進行串流呼叫。

### REST


設定好環境後，您可以使用 REST 測試文字提示詞。以下範例會將請求傳送至發布者模型端點。


使用任何請求資料之前，請先進行下列替換：

- <var class="edit" scope="LOCATION" translate="no">LOCATION</var>：支援 Mistral AI 模型的區域。
- <var class="edit" scope="MODEL" translate="no">MODEL</var>：您要使用的[模型名稱](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/mistral.md.txt#model-list)。在請求主體中，請排除 `@` 模型版本編號。
- <var class="edit" scope="ROLE" translate="no">ROLE</var>：與訊息相關聯的角色。您可以指定 `user` 或 `assistant`。第一則訊息必須使用 `user` 角色。模型以 `user` 與 `assistant` 交替的回合運作。如果最後一則訊息使用 `assistant` 角色，則回應內容會直接接續該訊息的內容。您可以用這個方式限制模型回應的一部分。
- <var class="edit" scope="STREAM" translate="no">STREAM</var>：布林值，指定是否串流回應。串流回應可減少終端使用者感受到的延遲。設為 `true` 串流回應，設為 `false` 則一次回傳完整回應。
- <var class="edit" scope="CONTENT" translate="no">CONTENT</var>：`user` 或 `assistant` 訊息的內容，例如文字。
- <var class="edit" scope="MAX_OUTPUT_TOKENS" translate="no">MAX_OUTPUT_TOKENS</var>：回應中可生成的 token 數量上限。一個 token 約為 3.5 個字元。100 個 token 約相當於 60 到 80 個單字。

  若需要較短的回應，請指定較低的值；若可能需要較長的回應，請指定較高的值。


HTTP 方法與 URL：

```
POST https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/mistralai/models/MODEL:streamRawPredict
```


請求 JSON 主體：

```
{
"model": MODEL,
  "messages": [
   {
    "role": "ROLE",
    "content": "CONTENT"
   }],
  "max_tokens": MAX_TOKENS,
  "stream": true
}
```

如要傳送請求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以使用者帳戶登入 `gcloud` CLI，或使用會自動登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，然後執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/mistralai/models/MODEL:streamRawPredict"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，然後執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/mistralai/models/MODEL:streamRawPredict" | Select-Object -Expand Content
```

您應該會收到類似以下的 JSON 回應。

#### 回應

```
data: {
    "id": "0e9c8e69e5924f729b39bc60bac9e0be",
    "object": "chat.completion.chunk",
    "created": 1720807292,
    "model": "MODEL",
    "choices": [
        {
            "index": 0,
            "delta": {
              "content": "OUTPUT"
            },
            "finish_reason": null,
            "logprobs": null
        }
    ]
}

data: {
    "id": "0e9c8e69e5924f729b39bc60bac9e0be",
    "object": "chat.completion.chunk",
    "created": 1720807292,
    "model": "MODEL",
    "choices": [
        {
            "index": 0,
            "delta": {
              "content": "OUTPUT"
            },
            "finish_reason": null,
            "logprobs": null
        }
    ]
}
...
```

<br />

#### 對 Mistral AI 模型進行單次呼叫

以下範例會對 Mistral AI 模型進行單次（unary）呼叫。

### REST


設定好環境後，您可以使用 REST 測試文字提示詞。以下範例會將請求傳送至發布者模型端點。


使用任何請求資料之前，請先進行下列替換：

- <var class="edit" scope="LOCATION" translate="no">LOCATION</var>：支援 Mistral AI 模型的區域。
- <var class="edit" scope="MODEL" translate="no">MODEL</var>：您要使用的[模型名稱](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/mistral.md.txt#model-list)。在請求主體中，請排除 `@` 模型版本編號。
- <var class="edit" scope="ROLE" translate="no">ROLE</var>：與訊息相關聯的角色。您可以指定 `user` 或 `assistant`。第一則訊息必須使用 `user` 角色。模型以 `user` 與 `assistant` 交替的回合運作。如果最後一則訊息使用 `assistant` 角色，則回應內容會直接接續該訊息的內容。您可以用這個方式限制模型回應的一部分。
- <var class="edit" scope="STREAM" translate="no">STREAM</var>：布林值，指定是否串流回應。串流回應可減少終端使用者感受到的延遲。設為 `true` 串流回應，設為 `false` 則一次回傳完整回應。
- <var class="edit" scope="CONTENT" translate="no">CONTENT</var>：`user` 或 `assistant` 訊息的內容，例如文字。
- <var class="edit" scope="MAX_OUTPUT_TOKENS" translate="no">MAX_OUTPUT_TOKENS</var>：回應中可生成的 token 數量上限。一個 token 約為 3.5 個字元。100 個 token 約相當於 60 到 80 個單字。

  若需要較短的回應，請指定較低的值；若可能需要較長的回應，請指定較高的值。


HTTP 方法與 URL：

```
POST https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/mistralai/models/MODEL:rawPredict
```


請求 JSON 主體：

```
{
"model": MODEL,
  "messages": [
   {
    "role": "ROLE",
    "content": "CONTENT"
   }],
  "max_tokens": MAX_TOKENS,
  "stream": false
}
```

如要傳送請求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以使用者帳戶登入 `gcloud` CLI，或使用會自動登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，然後執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/mistralai/models/MODEL:rawPredict"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，然後執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/mistralai/models/MODEL:rawPredict" | Select-Object -Expand Content
```

您應該會收到類似以下的 JSON 回應。

#### 回應

```
{
    "id": "e71d13ffb77344a08e34e0a22ea84458",
    "object": "chat.completion",
    "created": 1720806624,
    "model": "MODEL",
    "choices": [
        {
            "index": 0,
            "message": {
                "role": "assistant",
                "content": "OUTPUT",
                "tool_calls": null
            },
            "finish_reason": "stop",
            "logprobs": null
        }
    ],
    "usage": {
        "prompt_tokens": 17,
        "total_tokens": 295,
        "completion_tokens": 278
    }
}
```

<br />

## Mistral AI 模型的區域供應情形與配額

Mistral AI 模型在每個可用的區域都適用一項配額。配額以每分鐘查詢次數（QPM）與每分鐘 token 數（TPM）指定。TPM 包含輸入與輸出 token。

> [!IMPORTANT]
> **重要事項：** 所有可用的 Mistral AI 模型的機器學習（ML）處理，向美國的區域 API 發出請求時在美國境內進行；向歐洲的區域 API 發出請求時則在歐盟境內進行。

| 模型 | 區域 | 配額 | 上下文長度 |
|---|---|---|---|
| Mistral Medium 3 |
| `us-central1` | - QPM：90 - TPM：315,000 | 128,000 |
| `europe-west4` | - QPM：90 - TPM：315,000 | 128,000 |
| Mistral OCR (25.05) |
| `us-central1` | - QPM：30 - 每個請求的頁數：30（1 頁 = 100 萬個輸入 token 與 100 萬個輸出 token） | 30 頁 |
| `europe-west4` | - QPM：30 - 每個請求的頁數：30（1 頁 = 100 萬個輸入 token 與 100 萬個輸出 token） | 30 頁 |
| Mistral Small 3.1 (25.03) |
| `us-central1` | - QPM：60 - TPM：200,000 | 128,000 |
| `europe-west4` | - QPM：60 - TPM：200,000 | 128,000 |
| Codestral 2 |
| `us-central1` | - QPM：1,100 - 輸入 TPM：1,100,000 - 輸出 TPM：110,000 | 128,000 tokens |
| `europe-west4` | - QPM：1,100 - 輸入 TPM：1,100,000 - 輸出 TPM：110,000 | 128,000 tokens |

如果您想提高 Agent Platform 的任何配額，可以使用 Google Cloud 控制台申請提高配額。如需配額的詳細資訊，請參閱 [Cloud Quotas 總覽](https://docs.cloud.google.com/docs/quotas/overview.md.txt)。
