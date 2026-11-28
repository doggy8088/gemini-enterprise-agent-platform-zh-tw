---
title: "計算 token 數量"
original_title: "Count Tokens"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/count-tokens"
lastmod: "2026-11-24T22:42:24+00:00"
---

`count-tokens` 端點可讓您在將訊息傳送至 Claude 之前，先判斷訊息中的 token 數量，協助您針對提示詞與用量做出明智的決策。

使用 `count-tokens` 端點不需支付任何費用。

## 支援的 Claude 模型

下列模型支援計算 token 數量：

- [Anthropic's Claude Sonnet 5.5 on Google Cloud](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-sonnet-5-5)
- [Anthropic's Claude Fable 5.2 on Google Cloud](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-fable-5-2)
- [Anthropic's Claude Fable 5.1 on Google Cloud](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-fable-5-1)
- [Anthropic's Claude Sonnet 5 on Google Cloud](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-sonnet-5)
- [Anthropic's Claude Opus 5.5 on Google Cloud](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-opus-5-5)
- [Anthropic's Claude Opus 5 on Google Cloud](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-opus-5)
- [Anthropic's Claude Fable 5 on Google Cloud](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-fable-5)
- [Anthropic's Claude Opus 4.8 on Google Cloud](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-opus-4-8)
- [Anthropic's Claude Opus 4.7 on Google Cloud](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-opus-4-7)
- [Anthropic's Claude Opus 4.6 on Google Cloud](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-opus-4-6)
- [Anthropic's Claude Sonnet 4.6 on Google Cloud](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-sonnet-4-6)
- [Anthropic's Claude Opus 4.5 on Google Cloud](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-opus-4-5)
- [Anthropic's Claude Sonnet 4.5 on Google Cloud](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-sonnet-4-5)
- [Anthropic's Claude Haiku 5.5 on Google Cloud](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-haiku-5-5)
- [Anthropic's Claude Haiku 4.5 on Google Cloud](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-haiku-4-5)
- [Claude 3.5 Haiku on Google Cloud](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-3-5-haiku)

<br />

## 支援的區域

下列區域支援計算 token 數量：

- `global`
- `us`
- `eu`
- `asia-southeast1`

## 計算基本訊息的 token 數量

若要計算 token 數量，請將 `rawPredict` 請求傳送至 `count-tokens` 端點。請求主體必須包含您要計算 token 數量的模型的模型 ID。

> [!NOTE]
> **注意：** 若您的組織以允許清單強制執行 `constraints/vertexai.allowedModels` 組織政策限制，您必須將 `publishers/anthropic/models/count-tokens:predict` 加入允許值（`allowedValues`）中。除了加入此值之外，也要加入您要計算 token 數量的 Claude 模型（例如 `publishers/anthropic/models/claude-sonnet-5:predict`）。詳情請參閱[控管 Model Garden 模型的存取權](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/control-model-access.md.txt)。

### REST


使用任何請求資料之前，請先進行下列替換：

- <var class="edit" scope="LOCATION" translate="no">LOCATION</var>：支援 Anthropic Claude 模型的[區域](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/count-tokens.md.txt#regions)。若要使用全球端點，請參閱[指定全球端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/use-partner-models#global)。
- <var class="edit" scope="MODEL" translate="no">MODEL</var>：要計算 token 數量的[模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/count-tokens.md.txt#model-list)。
- <var translate="no">ROLE</var>：與訊息相關聯的角色。您可以指定 `user` 或 `assistant`。第一則訊息必須使用 `user` 角色。Claude 模型以交替的 `user` 與 `assistant` 輪次運作。若最後一則訊息使用 `assistant` 角色，則回應內容會直接從該訊息的內容接續。您可以利用這一點來限制模型回應的一部分。
- <var translate="no">CONTENT</var>：`user` 或 `assistant` 訊息的內容，例如文字。


HTTP 方法與 URL：

```
POST https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/anthropic/models/count-tokens:rawPredict
```


請求 JSON 主體：

```
{
  "model": "MODEL",
  "messages": [
    {
      "role": "user",
      "content":"how many tokens are in this request?"
    }
  ],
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
     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/anthropic/models/count-tokens:rawPredict"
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
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/anthropic/models/count-tokens:rawPredict" | Select-Object -Expand Content
```

您應該會收到類似下列的 JSON 回應。

#### 回應

```
{ "input_tokens": 14 }
```

<br />

如需瞭解如何計算包含工具、圖片與 PDF 的訊息的 token 數量，請參閱 [Anthropic 的文件](https://docs.anthropic.com/en/docs/build-with-claude/token-counting)。

## 配額

根據預設，`count-tokens` 端點的配額為每分鐘 2000 個請求。
