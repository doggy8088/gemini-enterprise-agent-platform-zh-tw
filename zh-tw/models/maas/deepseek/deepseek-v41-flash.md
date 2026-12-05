---
title: "DeepSeek-V4.1-Flash"
original_title: "DeepSeek-V4.1-Flash"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/deepseek/deepseek-v41-flash"
lastmod: "2026-12-04T20:25:38+00:00"
---

DeepSeek-V4.1-Flash 是 DeepSeek 推出的多模態 Mixture-of-Experts（MoE）模型，
專為代理式與程式設計工作打造。它接受文字與圖片
輸入，上下文視窗最高可達 1M tokens。它在 prefill 期間，每個 token 會啟用其 552B
主幹參數中的 8B，讓輸入量大的代理式
工作負載維持成本效益。

`deepseek-v4.1-flash-maas` 端點至少會供應至
2026 年 11 月 28 日。供應期間可能依使用量與需求延長。
如要進一步瞭解，請參閱 [Preview
模型的最低供應期間](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deprecations/open-models#minimum-availability)。

## 代管 API（MaaS）規格


[定價](https://cloud.google.com/model-garden/partner-models/pricing)

| Model ID | `deepseek-v4.1-flash-maas` ||
| Modalities | 文字 輸入與輸出 圖片 僅輸入 音訊 不支援 影片 不支援 ||
| Capabilities | - [Function calling](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/function-calling.md.txt) 支援 - [Structured output](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/control-generated-output.md.txt) 支援 - [Thinking](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/capabilities/thinking.md.txt) 支援 ||
| Consumption options | - [Provisioned Throughput](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput.md.txt) 不支援 - [Batch inference](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/batch-inference.md.txt) 不支援 - [Pay-as-you-go](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deploy/consumption-options.md.txt) 標準 PayGo 支援 - [Deferred tier](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deferred-tier.md.txt) 不支援 - [Fixed quota](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/quotas.md.txt) 不支援 ||
| Supported regions | **[Model availability](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations.md.txt)** | - 全球： `global` |
| 支援的區域 |
|---|---|---|
| **[ML processing](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/data-residency.md.txt)** | - 全球： `global` |

## 部署為自行部署的模型

如要自行部署此模型，請前往 Model Garden
控制台中的 [DeepSeek-V4.1-Flash 模型卡片](https://console.cloud.google.com/agent-platform/publishers/deepseek-ai/model-garden/deepseek-v4.1)，然後按一下 **Deploy model**。如要進一步瞭解如何部署及
使用合作夥伴模型，請參閱 [部署合作夥伴模型並提出預測
請求](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-garden/use-models#deploy_a_partner_model_and_make_prediction_requests)。
