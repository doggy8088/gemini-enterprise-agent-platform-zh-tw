---
title: "Meta"
original_title: "Meta"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/meta"
lastmod: "2026-11-20T00:24:58+00:00"
---

> [!NOTE]
> **注意：** Meta 模型並非 Google 產品，其在 Gemini Enterprise Agent Platform 上的供應受[服務專屬條款](https://cloud.google.com/terms/service-terms)中 AI/ML 服務章節「Separate Offerings」條款規範，以及相關模型資訊卡中的個別條款約束。

Meta 的 Muse 模型可在 Agent Platform 上以代管 API 形式使用。您可以串流回應，減少終端使用者感受到的延遲。串流回應會使用*伺服器傳送事件*（server-sent events，SSE）逐步串流回應內容。

## 代管的 Meta 模型

以下模型由 Meta 提供，可在 Agent Platform 上使用。如要尋找並啟用 Meta 模型，請前往 [Model Garden](https://console.cloud.google.com/agent-platform/model-garden) 中的模型資訊卡。

### Meta 的 Muse Wonder

[Meta 的 Muse Wonder](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/meta/muse-wonder-1-0.md.txt)是為複雜軟體工程與長時間執行的代理工作打造的高能力推理模型。在多步驟程式編寫、自主代理與電腦使用工作流程中，它能規劃任務、委派給子代理、平行呼叫工具，並從錯誤中復原。

### Meta 的 Muse Ember

[Meta 的 Muse Ember](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/meta/muse-ember-1-0.md.txt)是為大量代理任務打造的高效率推理模型，涵蓋工具呼叫、程式編寫子任務、路由、擷取與長文件處理。可將它與 Muse Wonder 或 Muse Spark 1.3 搭配，用於多步驟規劃與推理。

### Meta 的 Muse Spark 1.3

[Meta 的 Muse Spark 1.3](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/meta/muse-spark-1-3.md.txt)是為代理工作流程與競賽程式設計訓練的推理模型。它支援內建工具呼叫與 Model Context Protocol（MCP），並提供 1M token 的上下文視窗，適用於多步驟任務。

## 使用 Meta 模型

Meta 的 Muse 模型透過無狀態、與 OpenAI 相容的 [Responses API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.publishers.v1.responses.md.txt)，在 `global` 端點上提供服務。不支援聊天補全與有狀態的回應儲存（`store: true`）。請將 `POST` 請求傳送至 `https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/publishers/meta/v1/responses`，並在 `model` 欄位中傳入不帶前綴的模型 ID（`muse-wonder-1.0`、`muse-ember-1.0` 或 `muse-spark-1.3`）。

傳送請求時，請留意以下參數細節：

- **輸入：** 支援文字與圖片輸入。不支援音訊、影片與 PDF 輸入。
- **推理強度：** 將 `reasoning.effort` 設為 `minimal`、`low`、`medium`、`high` 或 `xhigh`（`Muse Ember` 另支援 `max`）。不支援 `none`。
- **工具呼叫：** `tool_choice` 僅支援 `auto`（不支援 `none`、`required` 與具名函式選項）。

以下範例會將提示詞請求傳送至全域端點上的 Muse Wonder。請將 `PROJECT_ID` 換成您的 Google Cloud 專案 ID。

### REST（curl）

```sh
curl -X POST \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/publishers/meta/v1/responses" \
  -d '{
    "model": "muse-wonder-1.0",
    "reasoning": {"effort": "high"},
    "input": "Write a Python binary search function with type annotations.",
    "max_output_tokens": 4096,
    "stream": false
  }'
```

### Python（OpenAI SDK）

安裝 `openai` 與 `google-auth` 程式庫（`pip install --upgrade openai google-auth`）、設定[應用程式預設憑證](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment)（`gcloud auth application-default login`），然後傳送請求：

```py
import google.auth
import google.auth.transport.requests
from openai import OpenAI

PROJECT_ID = "PROJECT_ID"
LOCATION = "global"

credentials, _ = google.auth.default(
    scopes=["https://www.googleapis.com/auth/cloud-platform"]
)
credentials.refresh(google.auth.transport.requests.Request())

client = OpenAI(
    base_url=f"https://aiplatform.googleapis.com/v1/projects/{PROJECT_ID}/locations/{LOCATION}/publishers/meta/v1",
    api_key=credentials.token,
)

response = client.responses.create(
    model="muse-wonder-1.0",
    reasoning={"effort": "high"},
    input="Write a Python binary search function with type annotations.",
    max_output_tokens=4096,
)
print(response.output_text)
```
