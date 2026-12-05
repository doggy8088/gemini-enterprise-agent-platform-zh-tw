---
title: "Gemini 3 Flash"
original_title: "Gemini 3 Flash"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-flash"
lastmod: "2026-12-04T20:25:38+00:00"
---

> [!WARNING]
> **Preview**
>
>
> This product or feature is a Generative AI Preview offering, subject to the
> "Pre-GA Offerings Terms" of the
> [Google Cloud Service Specific Terms](https://cloud.google.com/terms/service-terms). For this Generative AI Preview
> offering, Customers may elect to use it for production or commercial
> purposes, or disclose Generated Output to third-parties, and may process
> personal data as outlined in the
> [Cloud Data Processing Addendum](https://cloud.google.com/terms/data-processing-addendum), subject to the obligations and
> restrictions described in the agreement under which you access Google
> Cloud.

<br />

Gemini 3 Flash 結合了 Gemini 3 Pro 的推理能力
與 Gemini Flash 系列在延遲、效率與成本方面的水準。它不僅
能以更佳的推理能力處理日常工作，更是專為應付
最複雜的代理式工作流程而設計。

Gemini 3 模型系列的新功能資訊請參閱 [開始使用 Gemini 3](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start/get-started-with-gemini-3.md.txt)。


[在 Agent Studio 中試用](https://console.cloud.google.com/agent-platform/studio/multimodal?model=gemini-3-flash-preview)
[在 Model Garden 中查看](https://console.cloud.google.com/agent-platform/publishers/google/model-garden/gemini-3-flash-preview)
[部署範例應用程式](https://console.cloud.google.com/agent-platform/studio/multimodal?suggestedPrompt=How+does+AI+work&deploy=true&model=gemini-3-flash-preview)

[定價](https://cloud.google.com/model-garden/pricing)
注意：「部署範例應用程式」需要已啟用計費功能與 Agent Platform API 的 Google Cloud 專案。

| 模型 ID | `gemini-3-flash-preview` ||
| 模態 | 文字 輸入與輸出 圖片 僅輸入 音訊 僅輸入 影片 僅輸入 ||
| Token 限制 | 上下文視窗 | 1,048,576 |
| Token 限制 | 輸出 token 上限 | 65,536 |
| 功能 | - [思考](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/thinking.md.txt) 支援 - [系統指令](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/system-instruction-introduction.md.txt) 支援 - [結構化輸出](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/control-generated-output.md.txt) 支援 - [上下文快取](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/context-cache/context-cache-overview.md.txt) 隱含上下文快取（記憶體內）、明確上下文快取 支援 - [RAG Engine](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-overview.md.txt) 支援 - [微調](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning.md.txt) 不支援 - [代理式影片理解](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/video-understanding.md.txt#agentic-video-processing) 不支援 ||
| 工具 | - [接地](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/overview.md.txt) Google Search、Web Grounding for Enterprise 支援 - [程式碼執行](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/code-execution.md.txt) 支援 - [函式呼叫](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/function-calling.md.txt) 支援 - [URL 上下文](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/url-context.md.txt) 支援 - [電腦使用](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/computer-use.md.txt) 支援 ||
| API | - [GenerateContent API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/inference.md.txt) 支援 - [Interactions API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/interactions.md.txt) 不支援 - [Gemini Live API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api.md.txt) 不支援 - [Count Tokens API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/get-token-count.md.txt) 支援 - [Chat Completions API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/migrate/openai/overview.md.txt) 支援 ||
| 使用選項 | - [Provisioned Throughput](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput.md.txt) 支援 - [批次推論](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/batch-inference.md.txt) 支援 - [Pay-as-you-go](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deploy/consumption-options.md.txt) Standard PayGo、Flex PayGo、Priority PayGo 支援 - [Deferred 層級](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deferred-tier.md.txt) 不支援 - [固定配額](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/quotas.md.txt) 不支援 ||
| 輸入大小限制 | 壓縮後 500 MiB ||
| 技術規格 | **圖片** | - 每個提示詞的圖片數量上限：3,000（圖片與 PDF 合併計算） - 內嵌部分大小上限：256 MB - 來自 Cloud Storage 的每個檔案大小上限：2 GiB 減 500 KiB - 來自公開 HTTP 或 HTTPS URL 的每個檔案大小上限：15 MiB - 在主控台直接上傳本機檔案時，每個檔案的大小上限：7 MiB 內嵌（最多 50 MiB 暫存至 Cloud Storage） - 在主控台透過 Google Drive 匯入時，每個檔案的大小上限：7 MB（總計 10 MB） - 預設解析度 token：1,120 - 支援的 MIME 類型：`image/png`、`image/jpeg`、`image/webp`、`image/heic`、`image/heif` |
| 技術規格 |
| 技術規格 |
| 技術規格 |
| 技術規格 |
|---|---|---|
| **文字** | - 每個提示詞的檔案數量上限：3,000 個 PDF（與圖片共用；若包含純文字，檔案總數最多 6,500 個） - 每個檔案的頁數上限：3,000 - 內嵌部分大小上限：256 MB - 來自 Cloud Storage 的每個檔案大小上限：2 GiB 減 500 KiB - 來自公開 HTTP 或 HTTPS URL 的每個檔案大小上限：15 MiB - 在主控台直接上傳本機檔案時，每個檔案的大小上限：7 MiB 內嵌（最多 50 MiB 暫存至 Cloud Storage） - 在主控台透過 Google Drive 匯入時，每個檔案的大小上限：7 MB（總計 10 MB） - 預設解析度 token：560 - 掃描版 PDF 的 OCR：預設不使用 - 支援的 MIME 類型：`application/pdf`、`text/plain` |
| **影片** | - 影片長度上限（含音訊）：約 45 分鐘 - 影片長度上限（不含音訊）：約 1 小時 - 每個提示詞的影片數量上限：10 - 內嵌部分大小上限：256 MB - 來自 Cloud Storage 的每個檔案大小上限：2 GiB 減 500 KiB - 來自公開 HTTP 或 HTTPS URL 的每個檔案大小上限：15 MiB - 每影格的預設解析度 token：70 - 支援的 MIME 類型：`video/x-flv`、`video/quicktime`、`video/mpeg`、`video/mpegs`、`video/mpg`、`video/mp4`、`video/webm`、`video/wmv`、`video/3gpp` |
| **音訊** | - 每個提示詞的音訊長度上限：約 8.4 小時，或最多 100 萬個 token - 每個提示詞的音訊檔案數量上限：1,000 - 內嵌部分大小上限：256 MB - 來自 Cloud Storage 的每個檔案大小上限：2 GiB 減 500 KiB - 來自公開 HTTP 或 HTTPS URL 的每個檔案大小上限：15 MiB - 語音理解用途：音訊摘要、轉錄與翻譯 - 支援的 MIME 類型：`audio/x-aac`、`audio/flac`、`audio/mp3`、`audio/m4a`、`audio/mpeg`、`audio/mpga`、`audio/mp4`、`audio/ogg`、`audio/pcm`、`audio/wav`、`audio/webm` |
| **參數預設值** | - Temperature：0.0-2.0（預設 1.0） - topP：0.0-1.0（預設 0.95） - topK：64（固定） - candidateCount：1--8（預設 1） |
