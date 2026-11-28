---
title: "Grok"
original_title: "Grok"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/grok"
lastmod: "2026-11-20T00:25:24+00:00"
---

> [!NOTE]
> **注意：** xAI 模型並非 Google 產品，其在 Gemini Enterprise Agent Platform 上的供應受[服務專屬條款](https://cloud.google.com/terms/service-terms)中 AI/ML 服務章節「Separate Offerings」條款規範，以及相關模型資訊卡中的個別條款約束。

xAI Grok 模型可在 Gemini Enterprise Agent Platform 上作為受管理 API 使用。您可以串流回應，以降低終端使用者感受到的延遲。串流回應會使用*伺服器傳送事件*（server-sent events，SSE）以漸進方式串流回應。

## 受管理的 xAI 模型

以下模型由 xAI 提供，可在 Gemini Enterprise Agent Platform 中使用。如要存取 xAI 模型，請前往其 Model Garden 模型資訊卡。
[Grok 4.7](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/grok/grok-4-7.md.txt) xAI 的高能力模型，專為程式開發與知識工作打造。它能在困難任務上投入更長時間，並檢查自己的成果。 [Grok 4.6](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/grok/grok-4-6.md.txt) xAI 的高能力模型，專為程式開發、代理型任務與知識工作打造。 [Grok 4.3](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/grok/grok-4-3.md.txt) xAI 的高效能模型。 [Grok 4.20 (Reasoning)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/grok/grok-4-20.md.txt#reasoning) xAI 的高效能模型，幻覺率低。擅長文件理解任務與長時間跨度的代理型工具呼叫。 [Grok 4.20 (Non-reasoning)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/grok/grok-4-20.md.txt#non-reasoning) xAI 的高效能非思考模型，幻覺率低。擅長客戶支援與分類等對延遲敏感的使用案例。

## 使用 xAI 模型

如要了解如何對 xAI 模型進行串流與非串流呼叫，請參閱[呼叫開放模型 API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/call-open-model-apis)。

對於受管理模型，您可以使用 curl 指令，透過下列模型名稱將請求傳送至 Gemini Enterprise Agent Platform 端點：

- Grok 4.7 請使用 `grok-4.7`
- Grok 4.6 請使用 `grok-4.6`
- Grok 4.3 請使用 `grok-4.3`
- Grok 4.20 (Reasoning) 請使用 `grok-4.20-reasoning`
- Grok 4.20 (Non-reasoning) 請使用 `grok-4.20-non-reasoning`

## Grok 配額

Grok 模型採用單一全域配額，以基礎模型為單位套用，而非以端點為單位：對全域端點與美國多區域端點的請求，共用同一個基礎上限。配額以每分鐘查詢次數（QPM）與每分鐘 token 數（TPM）表示，其中 TPM 同時包含輸入與輸出 token。

為了維持整體服務效能與合理使用，最高配額可能因帳戶而異，在某些情況下存取也可能受到限制。您可以在 Google Cloud 主控台的 [**Quotas & System Limits**](https://console.cloud.google.com/quotas) 頁面查看專案的配額。您還必須具備下列可用配額：

- `global_generate_content_requests_per_minute_per_project_per_base_model`
  定義您的 QPM 配額。

- 至於 TPM，有兩個配額值適用於特定模型：
  `global_generate_content_input_tokens_per_minute_per_base_model` 定義輸入 TPM 配額，
  `global_generate_content_output_tokens_per_minute_per_base_model` 定義輸出 TPM 配額。

如要查看哪些模型會分別計算輸入與輸出 token，請參閱各模型的專屬頁面。

## 後續步驟

- 了解如何[呼叫開放模型 API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/call-open-model-apis)。
- 了解如何[呼叫 Responses API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/grok/responses.md.txt)。
