---
title: "Gemini 3.7 Flash"
original_title: "Gemini 3.7 Flash"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-7-flash"
lastmod: "2026-12-04T20:25:38+00:00"
---

> [!IMPORTANT]
> **重要：** Gemini 3.7 Flash 將於 2027 年 1 月 28 日淘汰。請升級至 [Gemini 4 Hydrogen](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-hydrogen.md.txt) 以避免服務中斷。

Gemini 3.7 Flash 是我們為開發人員打造的智慧型日常主力模型，
在軟體工程方面邁出了一大步，使用起來明顯更順手。此模型為您的日常
工作流程帶來更適合複雜工作的智慧、更好的指令遵循與工具呼叫能力。

3.7 Flash 是 Gemini 3 家族中的主要代理工作主力，
在深度推理的 Gemini Pro 模型與高吞吐量的 Gemini Flash-Lite 模型之間取得平衡，
同時提供高 token 效率與多步驟多模態處理能力。

> [!NOTE]
> **注意：** 3.7 Flash 不提供 `thinking_level="MINIMAL"`。明確將 `thinking_level` 設為 `MINIMAL` 將傳回 API 驗證錯誤。3.7 Flash 支援的值為 `LOW`、`MEDIUM`（預設）與 `HIGH`。


[在 Agent Studio 中試用](https://console.cloud.google.com/agent-platform/studio/chat?model=gemini-3.7-flash)

[部署範例應用程式](https://console.cloud.google.com/agent-platform/studio/chat?suggestedPrompt=How+does+AI+work&deploy=true&model=gemini-3.7-flash)
[開發人員指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/guides/gemini-3-7-flash.md.txt)
[定價](https://cloud.google.com/model-garden/pricing)
注意：「部署範例應用程式」需要已啟用計費功能與 Agent Platform API 的 Google Cloud 專案。

| 模型 ID | `gemini-3.7-flash` ||
| 模態 | 文字 輸入與輸出 圖片 僅輸入 音訊 僅輸入 影片 僅輸入 ||
| Token 限制 | 上下文視窗 | 1,048,576 |
| Token 限制 | 輸出 token 上限 | 65,536 |
| 功能 | - [思考](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/thinking.md.txt) 支援 - [系統指令](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/system-instruction-introduction.md.txt) 支援 - [結構化輸出](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/control-generated-output.md.txt) 支援 - [上下文快取](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/context-cache/context-cache-overview.md.txt) 支援隱含上下文快取（記憶體內）、明確上下文快取 - [RAG Engine](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-overview.md.txt) 支援 - [微調](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning.md.txt) 不支援 - [代理式影片理解](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/video-understanding.md.txt#agentic-video-processing) 支援 ||
| 工具 | - [接地](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/overview.md.txt) 支援 Google Search、Google Maps、Parallel Web Search、Exa Web Search、Web Grounding for Enterprise - [程式碼執行](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/code-execution.md.txt) 支援 - [函式呼叫](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/function-calling.md.txt) 支援 - [URL 上下文](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/url-context.md.txt) 支援 - [電腦使用](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/computer-use.md.txt) 支援 ||
| API | - [GenerateContent API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/inference.md.txt) 支援 - [Interactions API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/interactions.md.txt) 支援 - [Gemini Live API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api.md.txt) 不支援 - [Count Tokens API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/get-token-count.md.txt) 支援 - [Chat Completions API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/migrate/openai/overview.md.txt) 支援 ||
| 使用選項 | - [Provisioned Throughput](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput.md.txt) 支援 - [批次推論](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/batch-inference.md.txt) 支援 - [Pay-as-you-go](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deploy/consumption-options.md.txt) 支援 Standard PayGo（含 Usage Tiers）、Flex PayGo、Priority PayGo - [Deferred 層級](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deferred-tier.md.txt) 支援 - [固定配額](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/quotas.md.txt) 不支援 ||
| 輸入大小限制 | - GenerateContent API：壓縮後 500 MiB - Interactions API：壓縮後 256 MiB（同步或串流）；未壓縮 9.75 MiB（延後處理，當 background 與 store 皆為 true 時） ||
| Interactions API URI 限制 | 在 [Interactions API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/interactions.md.txt) 上，每個請求在所有模態中最多可包含 100 個不同的 Cloud Storage（`gs://`）URI，包括使用 `previous_interaction_id` 從先前回合延續而來的 URI。`generateContent` 支援的 `gs://` URI 數量以各模態的模型項目限制為準（包含純文字檔案時，多模態檔案合併最多 6,500 個）。 ||
| 技術規格 | **圖片** | - 每個提示詞的圖片數量上限：3,000（圖片與 PDF 合併計算） - 內嵌部分大小上限（GenerateContent API）：256 MB - 來自 Cloud Storage 的每個檔案大小上限：2 GiB 減 500 KiB - 來自公開 HTTP 或 HTTPS URL 的每個檔案大小上限：15 MiB - 在主控台直接上傳本機檔案時，每個檔案的大小上限：7 MiB 內嵌（最多 50 MiB 暫存至 Cloud Storage） - 在主控台透過 Google Drive 匯入時，每個檔案的大小上限：7 MB（總計 10 MB） - 預設解析度 token：1,120 - 支援的 MIME 類型：`image/png`、`image/jpeg`、`image/webp`、`image/heic`、`image/heif` |
| 技術規格 |
| 技術規格 |
| 技術規格 |
| 技術規格 |
|---|---|---|
| **文字** | - 每個提示詞的檔案數量上限：3,000 個 PDF（與圖片共用；若包含純文字，檔案總數最多 6,500 個） - 每個檔案的頁數上限：3,000 - 內嵌部分大小上限（GenerateContent API）：256 MB - 來自 Cloud Storage 的每個檔案大小上限：2 GiB 減 500 KiB - 來自公開 HTTP 或 HTTPS URL 的每個檔案大小上限：15 MiB - 在主控台直接上傳本機檔案時，每個檔案的大小上限：7 MiB 內嵌（最多 50 MiB 暫存至 Cloud Storage） - 在主控台透過 Google Drive 匯入時，每個檔案的大小上限：7 MB（總計 10 MB） - 預設解析度 token：560 - 掃描 PDF 的 OCR：預設不使用 - 支援的 MIME 類型：`application/pdf`、`text/plain` |
| **影片** | - 影片長度上限（含音訊）：約 45 分鐘 - 影片長度上限（不含音訊）：約 1 小時 - 每個提示詞的影片數量上限：10 - 內嵌部分大小上限（GenerateContent API）：256 MB - 來自 Cloud Storage 的每個檔案大小上限：2 GiB 減 500 KiB - 來自公開 HTTP 或 HTTPS URL 的每個檔案大小上限：15 MiB - 每影格的預設解析度 token：70 - 支援的 MIME 類型：`video/x-flv`、`video/quicktime`、`video/mpeg`、`video/mpegs`、`video/mpg`、`video/mp4`、`video/webm`、`video/wmv`、`video/3gpp` |
| **音訊** | - 每個提示詞的音訊長度上限：約 8.4 小時，或最多 100 萬個 token - 每個提示詞的音訊檔案數量上限：1,000 - 內嵌部分大小上限（GenerateContent API）：256 MB - 來自 Cloud Storage 的每個檔案大小上限：2 GiB 減 500 KiB - 來自公開 HTTP 或 HTTPS URL 的每個檔案大小上限：15 MiB - 語音理解用途：音訊摘要、轉錄與翻譯 - 支援的 MIME 類型：`audio/x-aac`、`audio/flac`、`audio/mp3`、`audio/m4a`、`audio/mpeg`、`audio/mpga`、`audio/mp4`、`audio/ogg`、`audio/pcm`、`audio/wav`、`audio/webm` |
| **參數預設值** | - Temperature：1.0 - topP：0.95 - topK：64 - Frequency penalty：0 - Presence penalty：0 |
| **[ML 處理](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/data-residency.md.txt)** | - 多區域：`us`、`eu` |
| **[Provisioned Throughput](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/supported-models.md.txt)** | - 全球：`global` - 多區域：`us`、`eu` |
| **[Standard PayGo](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/standard-paygo.md.txt)** | - 全球：`global` - 多區域：`us`、`eu` |
| **批次推論** | - 資料落地 - CMEK - VPC-SC - AXT |
| **上下文快取** | - 資料落地 - CMEK - VPC-SC - AXT |
| 詳情請參閱 [Security controls](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/security-controls.md.txt)。 ||


^†^ 上列淘汰日期是指 Gemini Enterprise Agent Platform 停止支援的日期。在這些日期過後，模型可能
仍可透過 Gemini API 存取。Gemini API 不是 Google Cloud 提供的服務，並受其自身服務條款約束。
詳情請參閱
[Gemini API 文件](https://ai.google.dev/)。
