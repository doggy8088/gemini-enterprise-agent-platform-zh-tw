---
title: "Deep Research"
original_title: "Deep Research"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/google/deep-research"
lastmod: "2026-11-20T00:25:09+00:00"
---

> [!WARNING]
>
> **Preview**
>
>
> This product or feature is
>
> subject to the "Pre-GA Offerings Terms" in the General Service Terms section
> of the [Service Specific
> Terms](https://docs.cloud.google.com/terms/service-terms#1).
>
> Pre-GA products and features are available "as is" and might have limited support.
>
> For more information, see the
> [launch stage descriptions](https://cloud.google.com/products/#product-launch-stages).

Gemini Deep Research Agent 是一項代管 AI 代理程式服務，專為規劃、執行與綜整複雜的多步驟研究工作流程而設計。此代理程式以 Gemini 為核心，能在公開網路與私有企業資料等多元資訊環境中導覽，產生附引用出處的完整報告，協助加速做出資訊充分的決策。

如要瞭解如何開始使用 Deep Research，請參閱
[使用 Gemini Deep Research Agent](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/use-deep-research.md.txt)。

| 代理程式 ID | `deep-research-preview-04-2026` ||
| 支援的 API | - Interactions API ||
| 支援的輸入與輸出 | - 輸入：文字、PDF - 輸出：文字、圖片 ||
| token 限制 | - 輸入 token 上限：1,048,576 - 輸出 token 上限：65,536 ||
| 功能 | - 支援 - [使用 Google 搜尋接地](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/grounding-with-google-search.md.txt) - [企業版 Web 接地](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/web-grounding-enterprise.md.txt) - [使用 Agent Search 接地](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/grounding-with-vertex-ai-search.md.txt) - [在遠端 MCP 伺服器上接地](https://ai.google.dev/gemini-api/docs/interactions/deep-research#mcp-servers) Preview 功能 - [思維摘要](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/thinking.md.txt) - [隱含式脈絡快取](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/context-cache/context-cache-overview.md.txt) - [引用出處](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/grounding-with-google-search.md.txt#inline-citations) - 不支援 - [結構化輸出](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/control-generated-output.md.txt) - [函式呼叫](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/function-calling.md.txt) - [Gemini Live API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api.md.txt) - [思維層級](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/thinking.md.txt) - [明確式脈絡快取](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/context-cache/context-cache-overview.md.txt) - [Content Credentials (C2PA)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/content-credentials.md.txt) ||
| 使用選項 | - 支援 - [已佈建輸送量](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput.md.txt) - [標準 PayGo](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/standard-paygo.md.txt) - 不支援 ||
| 使用選項 |
|---|---|---|
| 詳情請參閱[使用選項](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deploy/consumption-options.md.txt)。 ||
| **文件** | - 每個提示詞的檔案數量上限：3,000 - 每個檔案的頁數上限：3,000 - 來自 Cloud Storage 的每個檔案大小上限：2 GiB 減 500 KiB - 在主控台直接從本機上傳的每個檔案大小上限：7 MiB 內嵌（最多 50 MiB 暫存至 Cloud Storage） - 在主控台從 Google Drive 匯入的每個檔案大小上限：7 MB（總計 10 MB） - 預設解析度 tokens：560 - 掃描 PDF 的 OCR：預設不使用 - 支援的 MIME 類型：`application/pdf`、`text/plain` |
| 詳情請參閱 [Agent 位置](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/agent-locations.md.txt)。 ||
