---
title: "Claude Fable 5.2"
original_title: "Claude Fable 5.2"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/fable-5-2"
lastmod: "2026-11-24T22:41:57+00:00"
---

Anthropic 的 Claude Fable 5.2 on Google Cloud 專為技術與科學工作設計，
包括程式設計與財務。它能長時間處理模糊不清的問題、
驗證自己的工作，並協調子代理程式。


> [!NOTE]
> **Advanced AI Safety Notice：** Anthropic 的 Claude Fable 5.2 on Google Cloud 屬於 [Advanced AI Safety Addendum](https://cloud.google.com/terms/advanced-ai-safety-addendum) 的適用範圍。所有提示詞與回應都會儲存最多 30 天，僅用於監控相關服務條款的潛在濫用情形。詳情請參閱 [Responsible AI](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/responsible-ai.md.txt) 與 [Abuse Monitoring](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/abuse-monitoring.md.txt#advanced-ai-safety)。

<br />

**下架日期：** 不早於 2027 年 11 月 9 日。


[在 Agent Studio 中試用](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-fable-5-2)


[在 Model Garden 中查看模型卡](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-fable-5-2)

| 模型 ID | `claude-fable-5-2` ||
| 發布階段 | GA ||
| 支援的輸入與輸出 | - 輸入：文字、圖片、PDF - 輸出：文字 ||
| Token 上限 | - 輸入 token 上限：1,000,000 - 輸出 token 上限：128,000 ||
| 功能 | - 支援 - [快速模式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/fast-mode.md.txt) - [Computer use](https://docs.anthropic.com/en/docs/build-with-claude/computer-use) - [Web search](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/web-search.md.txt) - [批次預測](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/batch.md.txt) - [提示詞快取](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/prompt-caching.md.txt) - [函式呼叫](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/use-claude.md.txt#tool_use_function_calling) - [計算 tokens](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/count-tokens.md.txt) - [Memory tool](https://docs.anthropic.com/en/docs/agents-and-tools/tool-use/memory-tool) - 不支援 ||
| 使用類型 | - 支援 - [共用模型系列配額](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/quotas.md.txt) - [Provisioned Throughput](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput.md.txt) - 不支援 ||
| 技術規格 |
| 技術規格 |
| 技術規格 |
|---|---|---|
| 圖片 | - **限制與規格：** 請參閱 Anthropic 文件中的 [Vision](https://docs.anthropic.com/en/docs/build-with-claude/vision) |
| 文件 | - **限制與規格：** 請參閱 Anthropic 文件中的 [PDF support](https://docs.anthropic.com/en/docs/build-with-claude/pdf-support) |
| 模型供應狀況（包含固定配額與 Provisioned Throughput） | - 美國 - `us (US multi-region)` - 歐洲 - `eu (Europe multi-region)` - 全球 - `global (global endpoint)` |
| ML 處理 | - 美國 - `Multi-region` - 歐洲 - `Multi-region` |

## 快速模式

Anthropic 的 Claude Fable 5.2 on Google Cloud 支援
[快速模式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/fast-mode.md.txt)，可加速
對延遲敏感的互動式工作負載的輸出 token 產生速度。在對
`claude-fable-5-2` 的線上預測請求中設定
`"speed": "fast"`：

- **定價**：快速模式的定價為**所有 token 類型標準速度費率的 2 倍**（輸入、輸出、5 分鐘與 1 小時快取寫入，以及快取命中 tokens）。[Web search](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/web-search.md.txt) 工具呼叫以標準費率計費。請參閱 [Agent Platform 定價頁面](https://cloud.google.com/model-garden/partner-models/pricing#anthropics-claude-models)。
- **配額**：在全球與多區域端點上，快速模式請求會從專屬的 `anthropic-claude-fable-fast` [共用系列配額](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/quotas.md.txt#shared-lineage-quotas) 儲存桶取用，與標準的 `anthropic-claude-fable` 配額分開。
- **不支援 Provisioned Throughput**：快速模式不支援 [Provisioned Throughput](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput.md.txt)。快速模式請求一律使用[隨用隨付](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/standard-paygo.md.txt)，且附帶 `X-Vertex-AI-LLM-Request-Type: dedicated` 標頭送出的快速模式請求會遭到節流，並回傳 `HTTP 429`（`RESOURCE_EXHAUSTED`）錯誤。

程式碼範例、監控與限制詳情，請參閱
[搭配 Anthropic Claude 模型使用快速模式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/fast-mode.md.txt)。

## 在您的專案中啟用 Anthropic 的 Claude Fable 5.2 on Google Cloud

請按照下列步驟，在您的專案中啟用 Anthropic 的 Claude Fable 5.2 on Google Cloud：

- 在 Model Garden 中同意 [Advanced AI Safety Addendum](https://cloud.google.com/terms/advanced-ai-safety-addendum)（每個專案僅需一次）。詳情請參閱 [Abuse Monitoring](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/abuse-monitoring.md.txt#advanced-ai-safety)。
- 線上條款客戶：點按 [Model Garden 模型卡](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-fable-5-2) 上的 **Enable**，以便：
  - 在 Model Garden 中回答相關的公司與使用案例問題。
  - 在 Cloud Marketplace 中接受 Anthropic 與 Marketplace 服務條款。
- Private Offer 客戶：
  - [在 Cloud Marketplace 中接受 Private Offer](https://docs.cloud.google.com/marketplace/docs/offers/accepting-private-offer.md.txt)（每個 Billing Account 僅需一次）。
  - 使用 `enableModel` API 啟用模型位置。
- 依 Anthropic [Service Specific Terms](https://www.anthropic.com/legal/service-specific-terms) 第 F 節的要求，為每個模型位置啟用與 Anthropic 的提示詞-回應共用。詳情請參閱 [Request-Response Logging and Sharing](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/request-response-logging.md.txt#share-requests-responses-with-maas-partners)。
