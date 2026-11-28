---
title: "Claude Fable 5"
original_title: "Claude Fable 5"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/fable-5"
lastmod: "2026-11-24T22:39:33+00:00"
---

Anthropic 的 Claude Fable 5 on Google Cloud 專為自主知識工作與程式設計最佳化，
能處理長時間執行、複雜且非同步的工作。


> [!NOTE]
> **Advanced AI Safety Notice：** Anthropic 的 Claude Fable 5 on Google Cloud 屬於 [Advanced AI Safety Addendum](https://cloud.google.com/terms/advanced-ai-safety-addendum) 的適用範圍。所有提示詞與回應都會儲存最多 30 天，僅用於監控相關服務條款的潛在濫用情形。詳情請參閱 [Responsible AI](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/responsible-ai.md.txt) 與 [Abuse Monitoring](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/abuse-monitoring.md.txt#advanced_ai_safety)。

<br />

**下架日期：** 不早於 2027 年 6 月 8 日。

- **長時間執行的代理程式**：在 Claude Code 或 Claude Managed Agents 等代理程式框架中執行 Anthropic 的 Claude Fable 5 on Google Cloud，它能連續工作數天：跨階段規劃、委派給子代理程式，並檢查自己的工作成果。
- **程式設計**：Anthropic 的 Claude Fable 5 on Google Cloud 是我們為雄心勃勃的程式設計專案打造的最強大模型，包括大型遷移、複雜實作與多日自主工作階段。它能自行撰寫測試來驗證工作成果、以高還原度實作設計，並運用視覺能力將輸出與目標對照檢查。
- **企業工作流程**：Anthropic 的 Claude Fable 5 on Google Cloud 能以最少的監督處理複雜的多階段知識工作，從深入研究與分析到完成的交付成果。團隊可以交辦大型專案並審查完成的工作，而不必監督每個步驟。
- **財務分析**：Anthropic 的 Claude Fable 5 on Google Cloud 為財務工作流程帶來更深入的推理與一流的視覺能力，能以高還原度讀取 PDF 中密集的申報文件、圖表與表格。它支援投資研究、盈餘分析、信用與風險審查，以及合規工作流程。
- **視覺**：Anthropic 的 Claude Fable 5 on Google Cloud 能理解檔案與 PDF 中嵌套的圖表、圖形與表格，提升金融、法務、分析與架構等文件密集型工作的品質。它也會運用視覺能力驗證自己的工作，將輸出與原始設計或目標對照檢查。
- **電腦操作**：Anthropic 的 Claude Fable 5 on Google Cloud 是我們最強大的電腦操作模型，結合改良的視覺與深入推理，處理橫跨多個應用程式、需要規劃與判斷的多步驟工作，包括驗證與測試它所建立的同一個應用程式。


[在 Agent Studio 中試用](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-fable-5)


[在 Model Garden 中查看模型卡](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-fable-5)

| 模型 ID | `claude-fable-5` ||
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

## 在您的專案中啟用 Anthropic 的 Claude Fable 5 on Google Cloud

請按照下列步驟，在您的專案中啟用 Anthropic 的 Claude Fable 5 on Google Cloud：

- 在 Model Garden 中同意 [Advanced AI Safety Addendum](https://cloud.google.com/terms/advanced-ai-safety-addendum)（每個專案僅需一次）。詳情請參閱 [Abuse Monitoring](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/abuse-monitoring.md.txt#advanced-ai-safety)。
- 線上條款客戶：點按 [Model Garden
  模型卡](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-fable-5) 上的「enable」，以便：
  - 在 Model Garden 中回答相關的公司與使用案例問題。
  - 在 Cloud Marketplace 中接受 Anthropic 與 Marketplace 服務條款。
- Private Offer 客戶：
  - [在 Cloud Marketplace 中接受 Private Offer](https://docs.cloud.google.com/marketplace/docs/offers/accepting-private-offer.md.txt)（每個 Billing Account 僅需一次）。
  - 使用 `enableModel` API 啟用模型位置
- 依 Anthropic [Service Specific Terms](https://www.anthropic.com/legal/service-specific-terms) 第 F 節的要求，為每個模型位置啟用與 Anthropic 的提示詞-回應共用。詳情請參閱 [Request-Response Logging and Sharing](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/request-response-logging.md.txt#share-requests-responses-with-maas-partners)。
