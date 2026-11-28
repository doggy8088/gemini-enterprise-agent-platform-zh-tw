---
title: "Llama"
original_title: "Llama"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/llama"
lastmod: "2026-11-20T00:25:30+00:00"
---

[Video](https://www.youtube.com/watch?v=ccSxk-AcYss)

<br />

Llama 模型可在 Gemini Enterprise Agent Platform 上以託管 API 與自行部署模型的形式使用。您可以串流回應，以降低終端使用者感受到的延遲。串流回應會使用 *server-sent events*（SSE）逐步串流回應內容。

## 託管的 Llama 模型

Llama 模型以 API 形式提供全託管、無伺服器的模型。若要在 Agent Platform 上使用 Llama 模型，請直接將請求傳送至 Agent Platform API 端點。將 Llama 模型作為託管 API 使用時，無須佈建或管理基礎架構。

以下模型由 Llama 提供，可在 Gemini Enterprise Agent Platform 中使用。若要存取 Llama 模型，請前往其 Model Garden 模型資訊卡。
[Llama 4 Maverick 17B-128E](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/llama/llama4-maverick.md.txt) 規模最大、能力最強的多模態 Llama 4 模型（MoE 17B 啟用參數／400B 總參數），針對程式撰寫、深度推理、進階對話與高精度圖像理解進行最佳化。 [Llama 4 Scout 17B-16E](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/llama/llama4-scout.md.txt) 高效率 MoE 模型（17B 啟用參數／109B 總參數），在長上下文檢索、文件摘要與大型程式碼庫推理方面提供頂尖成果。

## 使用 Llama 模型

對於託管模型，您可以使用 curl 指令，透過下列模型名稱將請求傳送至 Gemini Enterprise Agent Platform 端點。若要瞭解如何對 Llama 模型進行串流與非串流呼叫，請參閱[呼叫開放模型 API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/call-open-model-apis)。

若要使用自行部署的 Gemini Enterprise Agent Platform 模型：

1. 前往 [Model Garden 主控台](https://console.cloud.google.com/agent-platform/model-garden)。
2. 找到相關的 Gemini Enterprise Agent Platform 模型。
3. 按一下 **Enable** 並填寫提供的表單，以取得必要的商業使用授權。

如需部署與使用合作夥伴模型的詳細資訊，請參閱[部署合作夥伴模型並提出預測請求](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-garden/use-models#deploy_a_partner_model_and_make_prediction_requests)。

## 後續步驟

[瞭解如何使用 Llama 模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/llama/use-llama.md.txt)。
