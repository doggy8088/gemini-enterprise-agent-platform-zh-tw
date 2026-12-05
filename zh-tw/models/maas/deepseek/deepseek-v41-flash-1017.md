---
title: "DeepSeek-V4.1-Flash-1017"
original_title: "DeepSeek-V4.1-Flash-1017"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/deepseek/deepseek-v41-flash-1017"
lastmod: "2026-12-04T20:25:38+00:00"
---

DeepSeek-V4.1-Flash-1017 是 DeepSeek 針對 [DeepSeek-V4.1-Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/deepseek/deepseek-v41-flash.md.txt) 推出的小幅更新版本。它採用相同的多模態混合專家 (MoE) 架構，接受文字與影像輸入，上下文視窗最高可達 1M 個 token。相較於 DeepSeek-V4.1-Flash，DeepSeek 表示這個版本在推理、程式碼撰寫、代理式任務與視覺基準測試方面都有更佳的表現，同時輸出更簡短、任務完成速度更快。

`deepseek-v4.1-flash-1017-maas` 端點至少可用至 2026 年 12 月 31 日。視使用情形與需求而定，可用期限可能會延長。如需更多資訊，請參閱[預覽版模型的最低可用期限](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deprecations/open-models#minimum-availability)。

## 代管 API (MaaS) 規格


[在 Model Garden 中查看](https://console.cloud.google.com/agent-platform/publishers/deepseek-ai/model-garden/deepseek-v4.1-flash-1017-maas)


[定價](https://cloud.google.com/model-garden/partner-models/pricing)

| 模型 ID | `deepseek-v4.1-flash-1017-maas` ||
| 模態 | 文字輸入與輸出 僅限影像輸入 不支援音訊 不支援影片 ||
| 功能 | - [函式呼叫](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/function-calling.md.txt) 支援 - [結構化輸出](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/control-generated-output.md.txt) 支援 - [思考](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/capabilities/thinking.md.txt) 支援 ||
| 耗用選項 | - [佈建輸送量](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput.md.txt) 不支援 - [批次推論](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/batch-inference.md.txt) 不支援 - [隨用隨付](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deploy/consumption-options.md.txt) 標準 PayGo 支援 - [遞延層級](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deferred-tier.md.txt) 不支援 - [固定配額](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/quotas.md.txt) 不支援 ||
| 支援的區域 | **[模型可用性](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations.md.txt)** | - 全球： `global` |
| 支援的區域 |
|---|---|---|
| **[機器學習處理](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/data-residency.md.txt)** | - 全球： `global` |

## 以自行部署模型的方式部署

如要自行部署此模型，請前往 Model Garden 控制台中的 [DeepSeek-V4.1-Flash-1017 模型資訊卡](https://console.cloud.google.com/agent-platform/publishers/deepseek-ai/model-garden/deepseek-v4.1;publisherModelVersion=deepseek-v4.1-flash-1017)，然後按一下「**Deploy model**」。如需進一步瞭解如何部署開放模型，請參閱[從 Model Garden 部署開放模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/deploy-model-garden)。

## 後續步驟

- 使用模型之前，請先[授予使用者存取開放模型的權限](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/grant-access-open-models)。
- 瞭解如何[呼叫開放模型的 MaaS API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/call-open-model-apis)。
- 瞭解如何使用[開放模型的函式呼叫功能](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/capabilities/function-calling)。
- 瞭解如何使用[開放模型的結構化輸出功能](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/capabilities/structured-output)。
