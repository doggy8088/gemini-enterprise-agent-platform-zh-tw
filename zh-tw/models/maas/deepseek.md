---
title: "DeepSeek"
original_title: "DeepSeek"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/deepseek"
lastmod: "2026-12-04T00:47:42+00:00"
---

DeepSeek 模型可在 Gemini Enterprise Agent Platform 上做為代管 API 與
自行部署的模型使用。您可以串流回應，藉此降低終端使用者感受到的延遲。串流回應會使用*伺服器傳送
事件*（SSE）逐步串流回應內容。

## 代管的 DeepSeek 模型

> [!NOTE]
> **注意：** DeepSeek 模型並非 Google 產品，其在 Gemini Enterprise Agent Platform 上的供應情形，須遵循 [Service Specific
> Terms](https://cloud.google.com/terms/service-terms) 中 AI/ML Services 章節「Separate Offerings」的條款，以及相關模型卡片中的個別條款。

DeepSeek 模型以 API 形式提供全代管、無伺服器的模型。如要在
Agent Platform 上使用 DeepSeek 模型，請直接將請求傳送至 Agent Platform API 端點。使用代管 API 形式的 DeepSeek 模型時，不需要佈建或管理基礎架構。

Gemini Enterprise Agent Platform 提供下列來自 DeepSeek 的
模型。如要存取 DeepSeek 模型，請前往其
Model Garden 模型卡片。

### DeepSeek-V4.1-Flash-1017


DeepSeek-V4.1-Flash-1017 是 DeepSeek-V4.1-Flash 的更新版本，具備更佳的推理、程式設計、代理式與視覺效能，輸出也更簡短。它接受文字與圖片輸入，上下文視窗最高可達 1M tokens。
[前往 DeepSeek-V4.1-Flash-1017 模型卡片](https://console.cloud.google.com/agent-platform/publishers/deepseek-ai/model-garden/deepseek-v4.1-flash-1017-maas)

### DeepSeek-V4.1-Flash


DeepSeek-V4.1-Flash 是 DeepSeek 推出的多模態 Mixture-of-Experts（MoE）模型，
專為代理式與程式設計工作打造。它接受文字與圖片
輸入，上下文視窗最高可達 1M tokens。
[前往 DeepSeek-V4.1-Flash 模型卡片](https://console.cloud.google.com/agent-platform/publishers/deepseek-ai/model-garden/deepseek-v4.1-flash-maas)

## 使用 DeepSeek 模型


對於代管模型，您可以使用 curl 指令，透過下列模型名稱將請求傳送至
Gemini Enterprise Agent Platform 端點：

- DeepSeek-V4.1-Flash-1017 請使用 `deepseek-v4.1-flash-1017-maas`
- DeepSeek-V4.1-Flash 請使用 `deepseek-v4.1-flash-maas`


如要瞭解如何對 DeepSeek 模型進行串流與非串流呼叫，請參閱
[呼叫開放模型 API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/call-open-model-apis.md.txt)。

如要使用自行部署的 Gemini Enterprise Agent Platform 模型：

1. 前往 [Model Garden 控制台](https://console.cloud.google.com/agent-platform/model-garden)。
2. 找到相關的 Gemini Enterprise Agent Platform 模型。
3. 按一下 **Enable**，並填寫提供的表單，以取得必要的商業使用授權。


如要進一步瞭解如何部署及使用合作夥伴模型，請參閱
[部署合作夥伴模型並提出預測請求](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-garden/use-models.md.txt#deploy_a_partner_model_and_make_prediction_requests)。

## DeepSeek 模型的區域供應情形


DeepSeek 模型可在下列區域使用：

| 模型 | 區域 |
|---|---|
| DeepSeek-V4.1-Flash-1017 | - `global` |
| DeepSeek-V4.1-Flash | - `global` |

## 後續步驟


瞭解如何[呼叫開放模型 API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/call-open-model-apis.md.txt)。
