---
title: "OpenAI 模型"
original_title: "OpenAI"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/openai"
lastmod: "2026-11-20T00:25:09+00:00"
---

> [!NOTE]
> **注意：** OpenAI 模型並非 Google 產品，其在 Gemini Enterprise Agent Platform 中的供應情形，受 [Service Specific
> Terms](https://cloud.google.com/terms/service-terms) 中 AI/ML 服務章節「Separate Offerings」條款，以及相關模型卡中的個別條款約束。

OpenAI 模型可在 Gemini Enterprise Agent Platform 上做為受管理的 API 與自行部署的
模型使用。您可以串流回應，以降低
終端使用者感受到的延遲。串流回應會使用 *server-sent events* (SSE)
逐步串流回應。

### gpt-oss 120B


OpenAI gpt-oss 120B 是在 Apache 2.0 授權下發布的 120B 開放權重語言模型。
它非常適合推理與
函式呼叫用途。此模型已針對在
消費級硬體上部署進行最佳化。


這個 120B 模型在核心推理
基準上達到與 OpenAI o4-mini 近乎相同的水準，同時可在單一 80GB GPU 上執行。

<br />

[前往 gpt-oss 120B 模型卡](https://console.cloud.google.com/agent-platform/publishers/openai/model-garden/gpt-oss-120b-maas)

## 使用 OpenAI 模型


對於受管理的模型，您可以使用 curl 指令，透過以下模型名稱將請求傳送至
Gemini Enterprise Agent Platform 端點：

- 對於 gpt-oss 120B，請使用 `gpt-oss-120b-maas`


如要瞭解如何對 OpenAI 模型進行串流與非串流呼叫，請參閱
[呼叫開放模型 API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/call-open-model-apis.md.txt)。

如要使用自行部署的 Gemini Enterprise Agent Platform 模型：

1. 前往 [Model Garden 主控台](https://console.cloud.google.com/agent-platform/model-garden)。
2. 找到相關的 Gemini Enterprise Agent Platform 模型。
3. 點選 **Enable**，並填寫提供的表單，以取得必要的商業使用授權。


如需更多關於部署與使用合作夥伴模型的資訊，請參閱
[部署合作夥伴模型並提出預測請求](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-garden/use-models.md.txt#deploy_a_partner_model_and_make_prediction_requests)。

## OpenAI 模型的區域供應情形


OpenAI 模型可在以下區域使用：

| 模型 | 區域 |
|---|---|
| gpt-oss 120B | - `global` |

## 後續步驟


瞭解如何[呼叫開放模型 API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/call-open-model-apis.md.txt)。
