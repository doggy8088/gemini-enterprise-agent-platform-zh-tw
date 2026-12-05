---
title: "gpt-oss 120B"
original_title: "gpt-oss 120B"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/openai/gpt-oss-120b"
lastmod: "2026-12-04T20:25:38+00:00"
---

OpenAI gpt-oss 120B 是在 Apache
2.0 授權下發布的 120B 開放權重語言模型。它非常適合推理與函式呼叫用途。此
模型已針對在消費級硬體上部署進行最佳化。

這個 120B 模型在核心推理
基準上達到與 OpenAI o4-mini 近乎相同的水準，同時可在單一 80GB GPU 上執行。

## 受管理 API (MaaS) 規格


[定價](https://cloud.google.com/model-garden/partner-models/pricing)

| 模型 ID | `gpt-oss-120b-maas` ||
| 模態 | 文字 輸入與輸出 圖片 不支援 音訊 不支援 影片 不支援 ||
| 功能 | - [函式呼叫](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/function-calling.md.txt) 支援 - [結構化輸出](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/control-generated-output.md.txt) 支援 - [思考](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/capabilities/thinking.md.txt) 不支援 ||
| 使用選項 | - [Provisioned Throughput](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput.md.txt) 不支援 - [批次推論](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/batch-inference.md.txt) 支援 - [Pay-as-you-go](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deploy/consumption-options.md.txt) Standard PayGo 支援 - [Deferred tier](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deferred-tier.md.txt) 不支援 - [固定配額](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/quotas.md.txt) 不支援 ||
| 支援的區域 | **[模型可用性](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations.md.txt)** | - 全球：`global` |
| 支援的區域 |
|---|---|---|
| **[ML 處理](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/data-residency.md.txt)** | - 多區域：`us` |

## 部署為自行部署的模型

如要自行部署此模型，請前往 Model Garden
主控台中的 [gpt-oss 120B 模型卡](https://console.cloud.google.com/agent-platform/publishers/openai/model-garden/gpt-oss)，然後點選 **Deploy model**。如需更多關於部署與
使用合作夥伴模型的資訊，請參閱[部署合作夥伴模型並提出預測
請求](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-garden/use-models#deploy_a_partner_model_and_make_prediction_requests)。
