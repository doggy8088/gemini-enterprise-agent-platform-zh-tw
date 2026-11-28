---
title: "Gemini 2.0 Flash"
original_title: "Gemini 2.0 Flash"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-0-flash"
lastmod: "2026-09-16T08:00:33+00:00"
---

Gemini 2.0 Flash 提供專為代理時代設計的新一代功能與更強大的能力，包括更快的速度、內建工具使用、多模態生成，以及 1M token 的上下文視窗。
Gemini 2.0 Flash 在前一代 Flash 模型的基礎上進一步提升，
以相近的速度提供更高的品質。


> [!CAUTION]
> **注意：** 自 2026 年 6 月 1 日起，`gemini-2.0-flash` 與 `gemini-2.0-flash-lite` 已停止提供，不再可用。這包括模型服務與 Provisioned Throughput。請改用 Gemini 3.1 Flash-Lite、Gemma 4 或更新的 Gemini 版本。


[在 Agent Studio 中試用](https://console.cloud.google.com/agent-platform/studio/multimodal?model=gemini-2.0-flash-001)
[在 Model Garden 中查看](https://console.cloud.google.com/agent-platform/publishers/google/model-garden/gemini-2.0-flash-001)
[部署範例應用程式](https://console.cloud.google.com/agent-platform/studio/multimodal?suggestedPrompt=How+does+AI+work&deploy=true&model=gemini-2.0-flash-001)
[查看定價](https://cloud.google.com/gemini-enterprise-agent-platform/generative-ai/pricing)
注意：「部署範例應用程式」需要已啟用計費功能與 Agent Platform API 的 Google Cloud 專案。

| 模型 ID | `gemini-2.0-flash` ||
| 模態 | 文字 輸入與輸出 圖片 僅輸入 音訊 僅輸入 影片 僅輸入 ||
| Token 限制 | 上下文視窗 | 1,048,576 |
| Token 限制 | 輸出 token 上限 | 65,536 |
| 功能 | - [思考](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/thinking) 不支援 - [系統指令](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/system-instruction-introduction) 支援 - [Gemini Live API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api) 不支援 - [結構化輸出](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/control-generated-output) 支援 - [上下文快取](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/context-cache/context-cache-overview) 支援明確上下文快取 - [計算 Tokens](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/get-token-count) 支援 - [RAG Engine](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-overview) 支援 - [Chat completions](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/migrate/openai/overview) 支援 - [微調](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tune-models) 支援監督式微調、微調檢查點 - [URL 上下文](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/url-context) 支援 ||
| 工具 | - [接地](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/overview) 支援 Google Search - [程式碼執行](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/code-execution) 支援 - [函式呼叫](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/function-calling) 支援 - [電腦使用](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/computer-use) Preview 功能 不支援 ||
| 使用選項 | - [Provisioned Throughput](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput) 支援 - [批次推論](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/batch-inference) 支援 - [Pay-as-you-go](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deploy/consumption-options) 不支援 - [固定配額](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/quotas) 不支援 ||
| 輸入大小限制 | 500 MB ||
| 技術規格 | **圖片** | - 每個提示詞的圖片數量上限：3,000 - 內嵌資料或透過主控台直接上傳時，每個檔案的大小上限：7 MB - 來自 Google Cloud Storage 的每個檔案大小上限：30 MB - 每個專案每分鐘的 token 上限 (TPM)： - 高／中／預設媒體解析度： - 美國／亞洲：40 M - 歐盟：10 M - 低媒體解析度： - 美國／亞洲：10 M - 歐盟：2.6 M - 支援的 MIME 類型：`image/png`、`image/jpeg`、`image/webp`、`image/heic`、`image/heif` |
| 技術規格 |
| 技術規格 |
| 技術規格 |
| 技術規格 |
|---|---|---|
| **文字** | - 每個提示詞的檔案數量上限：3,000 - 每個檔案的頁數上限：1,000 - 透過 API 或 Cloud Storage 匯入時，每個檔案的大小上限：50 MB(application/pdf) 或 7 MB(text/plain) - 透過主控台直接上傳時，每個檔案的大小上限：7 MB - 每個專案每分鐘的 token 上限 (TPM)1： - 美國／亞洲：3.4 M - 歐盟：3.4 M - 支援的 MIME 類型：`application/pdf`、`text/plain` |
| **影片** | - 影片長度上限（含音訊）：約 45 分鐘 - 影片長度上限（不含音訊）：約 1 小時 - 每個提示詞的影片數量上限：10 - 每分鐘 token 上限 (TPM)： - 高／中／預設媒體解析度： - 美國／亞洲：38 M - 歐盟：10 M - 低媒體解析度： - 美國／亞洲：10 M - 歐盟：2.5 M - 支援的 MIME 類型：`video/x-flv`、`video/quicktime`、`video/mpeg`、`video/mpegs`、`video/mpg`、`video/mp4`、`video/webm`、`video/wmv`、`video/3gpp` |
| **音訊** | - 每個提示詞的音訊長度上限：約 8.4 小時，或最多 100 萬個 token - 每個提示詞的音訊檔案數量上限：1 - 語音理解用途：音訊摘要、轉錄與翻譯 - 每分鐘 token 上限 (TPM)： - 美國／亞洲：3.5 M - 歐盟：3.5 M - 支援的 MIME 類型：`audio/x-aac`、`audio/flac`、`audio/mp3`、`audio/m4a`、`audio/mpeg`、`audio/mpga`、`audio/mp4`、`audio/ogg`、`audio/pcm`、`audio/wav`、`audio/webm` |
| **參數預設值** | - Temperature：0.0-2.0（預設 1.0） - topP：0.0-1.0（預設 0.95） - topK：64（固定） - candidateCount：1--8（預設 1） |
| **[ML 處理](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/data-residency)** |   |
