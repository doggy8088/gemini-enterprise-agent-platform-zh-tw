---
title: "Claude Fable 5.1"
original_title: "Claude Fable 5.1"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/fable-5-1"
lastmod: "2026-11-24T22:24:05+00:00"
---

Anthropic 的 Claude Fable 5.1 on Google Cloud 專為自主知識工作與程式設計最佳化，
能處理長時間執行、複雜且非同步的工作。


> [!NOTE]
> **Advanced AI Safety Notice：** Anthropic 的 Claude Fable 5 on Google Cloud 屬於 [Advanced AI Safety Addendum](https://cloud.google.com/terms/advanced-ai-safety-addendum) 的適用範圍。所有提示詞與回應都會儲存最多 30 天，僅用於監控相關服務條款的潛在濫用情形。詳情請參閱 [Responsible AI](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/responsible-ai.md.txt) 與 [Abuse Monitoring](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/abuse-monitoring.md.txt#advanced_ai_safety)。

<br />

**下架日期：** 不早於 2027 年 3 月 1 日。


[在 Agent Studio 中試用](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-fable-5-1)


[在 Model Garden 中查看模型卡](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-fable-5-1)

| 模型 ID | `claude-fable-5-1` ||
| 發布階段 | GA ||
| 支援的輸入與輸出 | - 輸入：文字、圖片、PDF - 輸出：文字 ||
| Token 上限 | - 輸入 token 上限：1,000,000 - 輸出 token 上限：128,000 ||
| 功能 | - 支援 - [Computer use](https://docs.anthropic.com/en/docs/build-with-claude/computer-use) - [Web search](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/web-search.md.txt) - [批次預測](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/batch.md.txt) - [提示詞快取](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/prompt-caching.md.txt) - [函式呼叫](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/use-claude.md.txt#tool_use_function_calling) - [計算 tokens](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/count-tokens.md.txt) - 不支援 ||
| 使用類型 | - 支援 - [共用模型系列配額](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/quotas.md.txt) - [Provisioned Throughput](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput.md.txt) - 不支援 ||
| 技術規格 |
| 技術規格 |
| 技術規格 |
|---|---|---|
| 圖片 | - **限制與規格：** 請參閱 Anthropic 文件中的 [Vision](https://docs.anthropic.com/en/docs/build-with-claude/vision) |
| 文件 | - **限制與規格：** 請參閱 Anthropic 文件中的 [PDF support](https://docs.anthropic.com/en/docs/build-with-claude/pdf-support) |
| 模型供應狀況（包含固定配額與 Provisioned Throughput） | - 美國 - `us (US multi-region)` - 歐洲 - `eu (Europe multi-region)` - 全球 - `global endpoint` |
| ML 處理 | - 美國 - `Multi-region` - 歐洲 - `Multi-region` - 亞太地區 - `asia-southeast1` |

## 在您的專案中啟用 Anthropic 的 Claude Fable 5.1 on Google Cloud

請按照下列步驟，在您的專案中啟用 Anthropic 的 Claude Fable 5.1 on Google Cloud：

- 在 Model Garden 中同意 [Advanced AI Safety Addendum](https://cloud.google.com/terms/advanced-ai-safety-addendum)（每個專案僅需一次）。詳情請參閱 [Abuse Monitoring](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/abuse-monitoring.md.txt#advanced-ai-safety)。
- 線上條款客戶：點按 [Model Garden
  模型卡](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-fable-5) 上的「enable」，以便：
  - 在 Model Garden 中回答相關的公司與使用案例問題。
  - 在 Cloud Marketplace 中接受 Anthropic 與 Marketplace 服務條款。
- Private Offer 客戶：
  - [在 Cloud Marketplace 中接受 Private Offer](https://docs.cloud.google.com/marketplace/docs/offers/accepting-private-offer.md.txt)（每個 Billing Account 僅需一次）。
  - 使用 `enableModel` API 啟用模型位置
- 依 Anthropic [Service Specific Terms](https://www.anthropic.com/legal/service-specific-terms) 第 F 節的要求，為每個模型位置啟用與 Anthropic 的提示詞-回應共用。詳情請參閱 [Request-Response Logging and Sharing](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/request-response-logging.md.txt#share-requests-responses-with-maas-partners)。
