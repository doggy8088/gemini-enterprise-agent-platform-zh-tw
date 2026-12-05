---
title: "Gemini 3.1 Pro"
original_title: "Gemini 3.1 Pro"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-pro"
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

Gemini 3.1 Pro 是我們最先進的推理 Gemini 模型，
能解決複雜問題。Gemini 3.1 Pro 能理解來自不同資訊來源的龐大
資料集與棘手問題，包括
文字、音訊、圖片、影片、PDF，甚至憑藉其 100 萬
token 的上下文視窗理解整個程式碼存放區。

如需使用最新 Gemini 模型的詳細資訊，請參閱
[開始使用 Gemini 3](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start/get-started-with-gemini-3.md.txt)。

## 品質改進

Gemini 3.1 Pro 包含多項品質改進：

- **SWE 與代理能力提升**：改善軟體工程行為與易用性，並在財務、試算表應用程式等領域提升代理能力。
- **token 效率與思考提升**：在各種用途上以更有效率的方式思考。
- **擴充思考層級**：將 `MEDIUM` 引入為 `thinking_level` 參數，提供更多選項，讓您在成本、效能與速度之間取得最佳平衡。

## 自訂工具端點

對於同時使用 bash 與自訂工具進行開發的使用者，Gemini 3.1 Pro
還支援一個額外的端點：`gemini-3.1-pro-preview-customtools`。
這個端點更擅長優先處理自訂工具（例如 `view_file` 或
`search_code`）。由於 `gemini-3.1-pro-preview-customtools` 是針對
使用自訂工具與 bash 的代理式工作流程最佳化，在某些不使用這類工具的用途上，
您可能會看到品質波動。

`gemini-3.1-pro-preview-customtools` 的定價與
Gemini 3.1 Pro 相同。Provisioned Throughput (PT) 不
支援 `gemini-3.1-pro-preview-customtools`，且該端點上的多模態請求
會強制套用舊版輸入限制（每張圖片最多 30 MiB、最多 10 個 HTTP 或 HTTPS 圖片 URL、
每個 PDF 最多 50 MiB 與 1,000 頁、
每個純文字檔案 7 MiB，且每個請求最多 1 個 HTTP 或 HTTPS 音訊或影片 URL）。


[在 Agent Studio 中試用](https://console.cloud.google.com/agent-platform/studio/multimodal?model=gemini-3.1-pro-preview)
[在 Model Garden 中查看](https://console.cloud.google.com/agent-platform/publishers/google/model-garden/gemini-3.1-pro-preview)
[部署範例應用程式](https://console.cloud.google.com/agent-platform/studio/multimodal?suggestedPrompt=How+does+AI+work&deploy=true&model=gemini-3.1-pro-preview)

[定價](https://cloud.google.com/model-garden/pricing)
注意：「Deploy example app」需要已啟用計費功能與 Agent Platform API 的 Google Cloud 專案。

| 模型 ID | `gemini-3.1-pro-preview` ||
| 模態 | 文字 輸入與輸出 圖片 僅輸入 音訊 僅輸入 影片 僅輸入 ||
| Token 限制 | 上下文視窗 | 1,048,576 |
| Token 限制 | 輸出 token 上限 | 65,536 |
| 功能 | - [思考](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/thinking.md.txt) 支援 - [系統指令](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/system-instruction-introduction.md.txt) 支援 - [結構化輸出](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/control-generated-output.md.txt) 支援 - [上下文快取](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/context-cache/context-cache-overview.md.txt) 支援隱含上下文快取（記憶體內）、明確上下文快取 - [RAG Engine](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-overview.md.txt) 支援 - [微調](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning.md.txt) 不支援 - [代理式影片理解](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/video-understanding.md.txt#agentic-video-processing) 不支援 ||
| 工具 | - [接地](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/overview.md.txt) 支援 Google Search、Parallel Web Search、Exa Web Search、Web Grounding for Enterprise - [程式碼執行](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/code-execution.md.txt) 支援 - [函式呼叫](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/function-calling.md.txt) 支援 - [URL 上下文](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/url-context.md.txt) 支援 - [電腦使用](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/computer-use.md.txt) 不支援 ||
| API | - [GenerateContent API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/inference.md.txt) 支援 - [Interactions API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/interactions.md.txt) 支援 - [Gemini Live API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api.md.txt) 不支援 - [Count Tokens API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/get-token-count.md.txt) 支援 - [Chat Completions API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/migrate/openai/overview.md.txt) 支援 ||
| 使用選項 | - [Provisioned Throughput](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput.md.txt) 支援 - [批次推論](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/batch-inference.md.txt) 支援 - [Pay-as-you-go](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deploy/consumption-options.md.txt) 支援 Standard PayGo、Flex PayGo、Priority PayGo - [Deferred tier](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deferred-tier.md.txt) 支援 - [固定配額](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/quotas.md.txt) 不支援 ||
| 輸入大小限制 | - GenerateContent API：壓縮後 500 MiB - Interactions API：壓縮後 256 MiB（同步或串流）；未壓縮 9.75 MiB（延遲模式，即 background 與 store 皆為 true 時） ||
| Interactions API URI 限制 | 在 [Interactions API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/interactions.md.txt) 上，每個請求在所有模態合計最多可使用 100 個不同的 Cloud Storage（`gs://`）URI，包括使用 `previous_interaction_id` 從先前回合延續的 URI。`generateContent` 支援的 `gs://` URI 數量以各模態的模型項目上限為準（若包含純文字檔案，多模態檔案合計最多 6,500 個）。 ||
| 技術規格 | **圖片** | - 每個提示詞的圖片數量上限：3,000（圖片與 PDF 合併計算） - 內嵌部分大小上限（GenerateContent API）：256 MB - 來自 Cloud Storage 的每個檔案大小上限：2 GiB 減 500 KiB - 來自公開 HTTP 或 HTTPS URL 的每個檔案大小上限：15 MiB - 在主控台直接上傳本機檔案時，每個檔案的大小上限：7 MiB 內嵌（最多 50 MiB 暫存至 Cloud Storage） - 在主控台透過 Google Drive 匯入時，每個檔案的大小上限：7 MB（總計 10 MB） - 預設解析度 token：1,120 - 支援的 MIME 類型：`image/png`、`image/jpeg`、`image/webp`、`image/heic`、`image/heif` |
| 技術規格 |
| 技術規格 |
| 技術規格 |
| 技術規格 |
|---|---|---|
| **文字** | - 每個提示詞的檔案數量上限：3,000 個 PDF（與圖片共用；若包含純文字，檔案總數最多 6,500 個） - 每個檔案的頁數上限：3,000 - 內嵌部分大小上限（GenerateContent API）：256 MB - 來自 Cloud Storage 的每個檔案大小上限：2 GiB 減 500 KiB - 來自公開 HTTP 或 HTTPS URL 的每個檔案大小上限：15 MiB - 在主控台直接上傳本機檔案時，每個檔案的大小上限：7 MiB 內嵌（最多 50 MiB 暫存至 Cloud Storage） - 在主控台透過 Google Drive 匯入時，每個檔案的大小上限：7 MB（總計 10 MB） - 預設解析度 token：560 - 掃描 PDF 的 OCR：預設不使用 - 支援的 MIME 類型：`application/pdf`、`text/plain` |
| **影片** | - 影片長度上限（含音訊）：約 45 分鐘 - 影片長度上限（不含音訊）：約 1 小時 - 每個提示詞的影片數量上限：10 - 內嵌部分大小上限（GenerateContent API）：256 MB - 來自 Cloud Storage 的每個檔案大小上限：2 GiB 減 500 KiB - 來自公開 HTTP 或 HTTPS URL 的每個檔案大小上限：15 MiB - 每幀預設解析度 token：70 - 支援的 MIME 類型：`video/x-flv`、`video/quicktime`、`video/mpeg`、`video/mpegs`、`video/mpg`、`video/mp4`、`video/webm`、`video/wmv`、`video/3gpp` |
| **音訊** | - 每個提示詞的音訊長度上限：約 8.4 小時，或最多 100 萬個 token - 每個提示詞的音訊檔案數量上限：1,000 - 內嵌部分大小上限（GenerateContent API）：256 MB - 來自 Cloud Storage 的每個檔案大小上限：2 GiB 減 500 KiB - 來自公開 HTTP 或 HTTPS URL 的每個檔案大小上限：15 MiB - 語音理解用途：音訊摘要、轉錄與翻譯 - 支援的 MIME 類型：`audio/x-aac`、`audio/flac`、`audio/mp3`、`audio/m4a`、`audio/mpeg`、`audio/mpga`、`audio/mp4`、`audio/ogg`、`audio/pcm`、`audio/wav`、`audio/webm` |
| **參數預設值** | - Temperature：0.0-2.0（預設 1.0） - topP：0.0-1.0（預設 0.95） - topK：64（固定） - candidateCount：1--8（預設 1） |

^\*^ 此端點不支援 Provisioned Throughput (PT)，且會套用舊版多模態檔案大小、頁數與 HTTP 或 HTTPS URL 限制（請參閱[自訂工具端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-pro.md.txt#custom-tools-endpoint)）。

<br />
