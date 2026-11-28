---
title: "Google"
original_title: "Google"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/google"
lastmod: "2026-11-20T00:25:38+00:00"
---

Gemini Enterprise Agent Platform 上的 Google 模型以 API 形式提供全代管、無伺服器的
模型。如要在 Agent Platform 上使用 Google 模型，請直接將
請求傳送至 Agent Platform API 端點。由於
Google 模型使用代管 API，因此不需要佈建或
管理基礎架構。

您可以串流回應，藉此降低終端使用者感受到的延遲。串流
回應會使用*伺服器傳送事件*（SSE）逐步串流
回應內容。

### Gemma 4 26B A4B IT


Gemma 4 26B A4B IT 是 Google 推出的多模態模型，可處理文字與圖片輸入，並產生文字輸出。
[前往 Gemma 4 26B A4B IT 模型卡片](https://console.cloud.google.com/agent-platform/publishers/google/model-garden/gemma-4-26b-a4b-it-maas)

## 使用 Google 模型


對於代管模型，您可以使用 curl 指令，透過下列模型名稱將請求傳送至
Gemini Enterprise Agent Platform 端點：

- Gemma 4 26B A4B IT 請使用 `gemma-4-26b-a4b-it-maas`


如要瞭解如何對 Google 模型進行串流與非串流呼叫，請參閱
[呼叫開放模型 API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/call-open-model-apis.md.txt)。

如要使用自行部署的 Gemini Enterprise Agent Platform 模型：

1. 前往 [Model Garden 控制台](https://console.cloud.google.com/agent-platform/model-garden)。
2. 找到相關的 Gemini Enterprise Agent Platform 模型。
3. 按一下 **Enable**，並填寫提供的表單，以取得必要的商業使用授權。


如要進一步瞭解如何部署及使用合作夥伴模型，請參閱
[部署合作夥伴模型並提出預測請求](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-garden/use-models.md.txt#deploy_a_partner_model_and_make_prediction_requests)。

## Google 模型的區域供應情形


Google 模型可在下列區域使用：

| 模型 | 區域 |
|---|---|
| Gemma 4 26B A4B IT | - `global` |

## 後續步驟


瞭解如何[呼叫開放模型 API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/call-open-model-apis.md.txt)。
