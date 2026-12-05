---
title: "Gemini 3.1 Flash-Lite Image"
original_title: "Gemini 3.1 Flash-Lite Image"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-lite-image"
lastmod: "2026-12-04T20:25:38+00:00"
---

Gemini 3.1 Flash-Lite Image（Nano Banana 2 Lite）是我們速度最快的圖片
生成模型，能快速建立與迭代。


[在 Agent Studio 中試用](https://console.cloud.google.com/agent-platform/studio/multimodal?model=gemini-3.1-flash-lite-image)

[部署範例應用程式](https://console.cloud.google.com/agent-platform/studio/multimodal?suggestedPrompt=How+does+AI+work&deploy=true&model=gemini-3.1-flash-lite-image)

[定價](https://cloud.google.com/model-garden/pricing)
注意：「Deploy example app」需要已啟用計費功能與 Agent Platform API 的 Google Cloud 專案。

| 模型 ID | `gemini-3.1-flash-lite-image` ||
| 模態 | 文字 僅輸入 圖片 輸入與輸出 音訊 不支援 影片 僅輸入 ||
| Token 限制 | 輸入 token 上限 | 65,536 |
| Token 限制 | 輸出 token 上限 | 4,096 |
| 功能 | - [思考](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/thinking.md.txt) 支援 - [系統指令](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/system-instruction-introduction.md.txt) 支援 - [結構化輸出](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/control-generated-output.md.txt) 不支援 - [上下文快取](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/context-cache/context-cache-overview.md.txt) 支援隱含上下文快取（記憶體內） - [RAG Engine](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-overview.md.txt) 不支援 - [微調](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning.md.txt) 不支援 - [圖片生成](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/image-generation.md.txt) 支援圖片生成、從影片輸入生成圖片 - [編輯圖片](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/gemini-edit-images.md.txt) 支援編輯圖片、多輪圖片編輯 - [交錯的圖片與文字](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/image-generation.md.txt#interleaved-images) 支援 - [Content Credentials (C2PA)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/content-credentials.md.txt) 支援 - [虛擬試穿](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/generate-virtual-try-on-images.md.txt) 支援 - [人物生成](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/PersonGeneration.md.txt) 支援 ||
| 工具 | - [接地](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/overview.md.txt) 不支援 - [程式碼執行](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/code-execution.md.txt) 不支援 - [函式呼叫](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/function-calling.md.txt) 不支援 - [URL 上下文](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/url-context.md.txt) 不支援 ||
| API | - [GenerateContent API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/inference.md.txt) 支援 - [Interactions API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/interactions.md.txt) 不支援 - [Gemini Live API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api.md.txt) 不支援 - [Count Tokens API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/get-token-count.md.txt) 支援 - [Chat Completions API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/migrate/openai/overview.md.txt) 不支援 ||
| 使用選項 | - [Provisioned Throughput](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput.md.txt) 支援 - [批次推論](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/batch-inference.md.txt) 支援 - [Pay-as-you-go](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deploy/consumption-options.md.txt) 支援 Standard PayGo、Flex PayGo、Priority PayGo - [Deferred tier](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deferred-tier.md.txt) 不支援 - [固定配額](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/quotas.md.txt) 不支援 ||
| 輸入大小限制 | 壓縮後 500 MiB ||
| 技術規格 | **圖片** | - 每個提示詞的圖片數量上限：14 - 內嵌部分大小上限：256 MB - 來自 Cloud Storage 的每個檔案大小上限：2 GiB 減 500 KiB - 來自公開 HTTP 或 HTTPS URL 的每個檔案大小上限：15 MiB - 在主控台直接上傳本機檔案時，每個檔案的大小上限：7 MiB 內嵌（最多 50 MiB 暫存至 Cloud Storage） - 在主控台透過 Google Drive 匯入時，每個檔案的大小上限：7 MB（總計 10 MB） - 每個提示詞的輸出圖片數量上限：以 4,096 個輸出 token 為限 - 支援的長寬比：1:1、1:4、4:1、1:8、8:1、2:3、3:2、3:4、4:3、4:5、5:4、9:16、16:9、21:9 - 支援的解析度：1K - 支援的 MIME 類型：`image/png`、`image/jpeg`、`image/webp`、`image/heic`、`image/heif` |
| 技術規格 |
| 技術規格 |
| 技術規格 |
|---|---|---|
| **影片** | - 每個提示詞的輸入影片檔案數量上限：10 - 每個提示詞的 YouTube URL 數量上限：1 - 影片長度上限（不含音訊）：以 65,536 個 token 的上下文視窗所支援的範圍為準（約 12 分鐘）。 - 內嵌部分大小上限：256 MB - 來自 Cloud Storage 的每個檔案大小上限：2 GiB 減 500 KiB - 來自公開 HTTP 或 HTTPS URL 的每個檔案大小上限：15 MiB - 支援的 MIME 類型：`video/x-flv`、`video/quicktime`、`video/mpeg`、`video/mpegs`、`video/mpg`、`video/mp4`、`video/webm`、`video/wmv`、`video/3gpp` |
| **文字** | - 每個提示詞的檔案數量上限：以 65,536 個 token 的上下文視窗所支援的範圍為準 - 每個檔案的頁數上限：以 65,536 個 token 的上下文視窗所支援的範圍為準 - 內嵌部分大小上限：256 MB - 來自 Cloud Storage 的每個檔案大小上限：2 GiB 減 500 KiB - 來自公開 HTTP 或 HTTPS URL 的每個檔案大小上限：15 MiB - 在主控台直接上傳本機檔案時，每個檔案的大小上限：7 MiB 內嵌（最多 50 MiB 暫存至 Cloud Storage） - 在主控台透過 Google Drive 匯入時，每個檔案的大小上限：7 MB（總計 10 MB） - 支援的 MIME 類型：`application/pdf`、`text/plain` |
| **參數預設值** | - Temperature：0.0-2.0（預設 1.0） - topP：0.0-1.0（預設 0.95） - candidateCount：1 |
| **[Provisioned Throughput](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/supported-models.md.txt)** | - 全球：`global` |
| **[Standard PayGo](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/standard-paygo.md.txt)** | - 全球：`global` |
| **[Priority PayGo](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/priority-paygo.md.txt)** | - 全球：`global` |
| **批次推論** | - 資料落地 - CMEK - VPC-SC - AXT |
| **上下文快取** | - 資料落地 - CMEK - VPC-SC - AXT |
| 詳情請參閱 [Security controls](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/security-controls.md.txt)。 ||


^†^ 上列淘汰日期是指 Gemini Enterprise Agent Platform 停止支援的日期。在這些日期過後，模型可能
仍可透過 Gemini API 存取。Gemini API 不是 Google Cloud 提供的服務，並受其自身服務條款約束。
詳情請參閱
[Gemini API 文件](https://ai.google.dev/)。

### 圖片生成規格

Gemini 3.1 Flash-Lite Image 每張輸入圖片消耗 1,120 個 token。

輸出圖片的 token 消耗量依生成的圖片解析度而定：

| 輸出解析度 | 約略百萬像素 | 輸出圖片 token |
|---|---|---|
| 1K | 1 | 1,120 |

影片以每秒 1 幀取樣，每個影片幀佔 70
個 token。影片檔案中的音訊不會被使用。

> [!NOTE]
> **注意：** 其他模態（例如文字與影片）的輸入與輸出 token 會另外收費。最新資訊請參閱[定價頁面](https://cloud.google.com/model-garden/pricing)。

如需使用 Gemini 3.1 Flash-Lite Image 生成圖片的詳細資訊，請參閱[使用
Gemini 生成與編輯圖片](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/image-generation)。
