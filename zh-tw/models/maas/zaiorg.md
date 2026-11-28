---
title: "GLM 模型"
original_title: "Zaiorg"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/zaiorg"
lastmod: "2026-11-20T00:24:58+00:00"
---

Gemini Enterprise Agent Platform 上的 GLM 模型提供全代管、無伺服器的模型 API。如要在 Agent Platform 上使用 GLM 模型，請直接將請求傳送至 Agent Platform API 端點。由於 GLM 模型使用代管 API，因此無須佈建或管理基礎架構。

您可以串流回應，以降低使用者感受到的延遲。串流回應會使用*伺服器傳送事件* (SSE) 逐步串流回應。

### GLM 5.2


GLM 5.2 是 GLM 推出的模型，專為長時間運行的代理型與程式設計工作打造，具備 1M-token 上下文視窗。
[前往 GLM 5.2 模型資訊卡](https://console.cloud.google.com/agent-platform/publishers/zai-org/model-garden/glm-5.2-maas)

## 使用 GLM 模型


對於代管模型，您可以使用 curl 指令，透過下列模型名稱將請求傳送至 Gemini Enterprise Agent Platform 端點：

- 如需 GLM 5.2，請使用 `glm-5.2-maas`


如要瞭解如何對 GLM 模型進行串流與非串流呼叫，請參閱
[呼叫開放模型 API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/call-open-model-apis.md.txt)。

如要使用自行部署的 Gemini Enterprise Agent Platform 模型：

1. 前往 [Model Garden 控制台](https://console.cloud.google.com/agent-platform/model-garden)。
2. 找到相關的 Gemini Enterprise Agent Platform 模型。
3. 按一下「**Enable**」，並填寫提供的表單，以取得必要的商業使用授權。


如需部署及使用合作夥伴模型的詳細資訊，請參閱
[部署合作夥伴模型並提出預測請求](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-garden/use-models.md.txt#deploy_a_partner_model_and_make_prediction_requests)。

## GLM 模型可用區域


GLM 模型可在下列區域使用：

| Model | Regions |
|---|---|
| GLM 5.2 | - `global` |

## 後續步驟


瞭解如何[呼叫開放模型 API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/call-open-model-apis.md.txt)。
