---
title: "Gemini 2.5 Flash"
original_title: "Gemini 2.5 Flash"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash"
lastmod: "2026-12-04T20:25:38+00:00"
---

> [!IMPORTANT]
> **重要：** 本模型將於 2026 年 10 月 20 日淘汰。建議的替代模型請參閱[遷移至最新的 Gemini 模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/migrate)。

Gemini 2.5 Flash 是我們在價格與效能方面表現最佳的模型，
並提供全面的功能。Gemini 2.5 Flash 是我們第一個
具備[思考能力](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/thinking)的 Gemini Flash 模型，讓您能看到模型在生成回應時所經歷的思考過程。

如需 Gemini 2.5 Flash 更詳細的技術資訊（例如
效能基準、訓練資料集資訊、永續方面的努力、
預期用途與限制，以及我們在倫理與
安全方面的做法），請參閱我們 Gemini 2.5 模型的[技術
報告](https://storage.googleapis.com/deepmind-media/gemini/gemini_v2_5_report.pdf)。


[在 Agent Studio 中試用](https://console.cloud.google.com/agent-platform/studio/multimodal?model=gemini-2.5-flash)
[在 Model Garden 中查看](https://console.cloud.google.com/agent-platform/publishers/google/model-garden/gemini-2.5-flash)


[定價](https://cloud.google.com/model-garden/pricing)

| 模型 ID | `gemini-2.5-flash` ||
| 模態 | 文字 輸入與輸出 圖片 僅輸入 音訊 僅輸入 影片 僅輸入 ||
| Token 限制 | 上下文視窗 | 1,048,576 |
| Token 限制 | 輸出 token 上限 | 65,536 |
| 功能 | - [思考](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/thinking.md.txt) 支援 - [系統指令](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/system-instruction-introduction.md.txt) 支援 - [結構化輸出](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/control-generated-output.md.txt) 支援 - [上下文快取](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/context-cache/context-cache-overview.md.txt) 支援隱含上下文快取（記憶體內）、明確上下文快取 - [RAG Engine](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-overview.md.txt) 支援 - [微調](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning.md.txt) 支援監督式微調、持續微調、偏好微調、微調檢查點 - [代理式影片理解](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/video-understanding.md.txt#agentic-video-processing) 不支援 ||
| 工具 | - [接地](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/overview.md.txt) 支援 Google Search、Parallel Web Search、Exa Web Search、Web Grounding for Enterprise - [程式碼執行](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/code-execution.md.txt) 支援 - [函式呼叫](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/function-calling.md.txt) 支援 - [URL 上下文](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/url-context.md.txt) 支援 - [電腦使用](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/computer-use.md.txt) 不支援 ||
| API | - [GenerateContent API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/inference.md.txt) 支援 - [Interactions API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/interactions.md.txt) 不支援 - [Gemini Live API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api.md.txt) 不支援 - [Count Tokens API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/get-token-count.md.txt) 支援 - [Chat Completions API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/migrate/openai/overview.md.txt) 支援 ||
| 使用選項 | - [Provisioned Throughput](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput.md.txt) 支援 - [批次推論](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/batch-inference.md.txt) 支援 - [Pay-as-you-go](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deploy/consumption-options.md.txt) 支援 Standard PayGo（含 Usage Tiers）、Priority PayGo - [Deferred tier](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deferred-tier.md.txt) 不支援 - [固定配額](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/quotas.md.txt) 不支援 ||
| 輸入大小限制 | 壓縮後 500 MiB ||
| 技術規格 | **圖片** | - 每個提示詞的圖片數量上限：3,000（圖片與 PDF 合併計算；在未遷移的區域、微調或 Model Armor 端點上，最多 10 個 HTTP 或 HTTPS URL） - 內嵌部分大小上限：256 MB（未遷移的端點為 30 MiB） - 來自 Cloud Storage 的每個檔案大小上限：2 GiB 減 500 KiB（未遷移的端點為 30 MiB） - 來自公開 HTTP 或 HTTPS URL 的每個檔案大小上限：15 MiB - 在主控台直接上傳本機檔案時，每個檔案的大小上限：7 MiB 內嵌（最多 50 MiB 暫存至 Cloud Storage） - 在主控台透過 Google Drive 匯入時，每個檔案的大小上限：7 MB（總計 10 MB） - 支援的 MIME 類型：`image/png`、`image/jpeg`、`image/webp`、`image/heic`、`image/heif` |
| 技術規格 |
| 技術規格 |
| 技術規格 |
| 技術規格 |
|---|---|---|
| **文字** | - 每個提示詞的檔案數量上限：3,000 個 PDF（與圖片共用；若包含純文字，檔案總數最多 6,500 個） - 每個檔案的頁數上限：3,000（未遷移的端點為 1,000） - 內嵌部分大小上限：256 MB（未遷移的端點上，PDF 為 50 MiB、純文字為 7 MiB） - 來自 Cloud Storage 的每個檔案大小上限：2 GiB 減 500 KiB（未遷移的端點上，PDF 為 50 MiB、純文字為 7 MiB） - 來自公開 HTTP 或 HTTPS URL 的每個檔案大小上限：15 MiB（未遷移的端點上，純文字為 7 MiB） - 在主控台直接上傳本機檔案時，每個檔案的大小上限：7 MiB 內嵌（最多 50 MiB 暫存至 Cloud Storage） - 在主控台透過 Google Drive 匯入時，每個檔案的大小上限：7 MB（總計 10 MB） - 支援的 MIME 類型：`application/pdf`、`text/plain` |
| **影片** | - 影片長度上限（含音訊）：約 45 分鐘 - 影片長度上限（不含音訊）：約 1 小時 - 每個提示詞的影片數量上限：10（未遷移的端點上，最多 1 個 HTTP 或 HTTPS URL） - 內嵌部分大小上限：256 MB - 來自 Cloud Storage 的每個檔案大小上限：2 GiB 減 500 KiB - 來自公開 HTTP 或 HTTPS URL 的每個檔案大小上限：15 MiB - 支援的 MIME 類型：`video/x-flv`、`video/quicktime`、`video/mpeg`、`video/mpegs`、`video/mpg`、`video/mp4`、`video/webm`、`video/wmv`、`video/3gpp` |
| **音訊** | - 每個提示詞的音訊長度上限：約 8.4 小時，或最多 100 萬個 token - 每個提示詞的音訊檔案數量上限：1,000（未遷移的端點上，最多 1 個 HTTP 或 HTTPS URL） - 內嵌部分大小上限：256 MB - 來自 Cloud Storage 的每個檔案大小上限：2 GiB 減 500 KiB - 來自公開 HTTP 或 HTTPS URL 的每個檔案大小上限：15 MiB - 語音理解用途：音訊摘要、轉錄與翻譯 - 支援的 MIME 類型：`audio/x-aac`、`audio/flac`、`audio/mp3`、`audio/m4a`、`audio/mpeg`、`audio/mpga`、`audio/mp4`、`audio/ogg`、`audio/pcm`、`audio/wav`、`audio/webm` |
| **參數預設值** | - Temperature：0.0-2.0（預設 1.0） - topP：0.0-1.0（預設 0.95） - topK：64（固定） - candidateCount：1--8（預設 1） |
| **[ML 處理](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/data-residency.md.txt)** | - 美國：`Multi-region` - 加拿大：`northamerica-northeast1` - 南美洲：`southamerica-east1` - 歐洲：`Multi-region`、`europe-west2`、`europe-west3`、`europe-west9` - 亞太地區：`asia-northeast1`、`asia-northeast3`、`asia-south1`、`asia-southeast1`、`australia-southeast1` |
| **批次推論** | - 資料落地 - CMEK - VPC-SC - AXT |
| **微調** | - 資料落地 - CMEK - VPC-SC - AXT |
| **上下文快取** | - 資料落地 - CMEK - VPC-SC - AXT |
| **RAG Engine** | - 資料落地 - CMEK - VPC-SC - AXT |
| **使用 Google Search 接地與使用 Google Maps 接地** | - 資料落地 - CMEK - VPC-SC - AXT |
| 詳情請參閱 [Security controls](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/security-controls.md.txt)。 ||


^†^ 上列淘汰日期是指 Gemini Enterprise Agent Platform 停止支援的日期。在這些日期過後，模型可能
仍可透過 Gemini API 存取。Gemini API 不是 Google Cloud 提供的服務，並受其自身服務條款約束。
詳情請參閱
[Gemini API 文件](https://ai.google.dev/)。
