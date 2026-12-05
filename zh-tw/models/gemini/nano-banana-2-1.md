---
title: "Gemini Nano Banana 2.1"
original_title: "Gemini Nano Banana 2.1"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/nano-banana-2-1"
lastmod: "2026-12-04T20:25:38+00:00"
---

Gemini Nano Banana 2.1 專為多模態圖片生成與編輯最佳化，在價格與效能之間取得平衡。

> [!NOTE]
> **注意：** Nano Banana 2.1 不支援 `seed`、`topK`、`logprobs`、`temperature` 與 `topP` 參數。設定其中任何參數都會傳回 API 錯誤。


[在 Agent Studio 中試用](https://console.cloud.google.com/agent-platform/studio/multimodal?model=gemini-nano-banana-2.1)
[在 Model Garden 中查看](https://console.cloud.google.com/agent-platform/publishers/google/model-garden/gemini-nano-banana-2.1)
[部署範例應用程式](https://console.cloud.google.com/agent-platform/studio/multimodal?suggestedPrompt=How+does+AI+work&deploy=true&model=gemini-nano-banana-2.1)

[定價](https://cloud.google.com/model-garden/pricing)
注意：「部署範例應用程式」需要已啟用計費功能與 Agent Platform API 的 Google Cloud 專案。

| 模型 ID | `gemini-nano-banana-2.1` ||
| 模態 | 文字 輸入與輸出 圖片 輸入與輸出 音訊 不支援 影片 僅輸入 ||
| Token 限制 | 上下文視窗 | 131,072 |
| Token 限制 | 輸出 token 上限 | 32,768 |
| 功能 | - [思考](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/thinking.md.txt) 支援 - [系統指令](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/system-instruction-introduction.md.txt) 支援 - [結構化輸出](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/control-generated-output.md.txt) 不支援 - [上下文快取](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/context-cache/context-cache-overview.md.txt) 支援隱含上下文快取（記憶體內） - [RAG Engine](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-overview.md.txt) 不支援 - [微調](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning.md.txt) 不支援 - [圖片生成](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/image-generation.md.txt) 支援圖片生成、從影片輸入生成圖片 - [編輯圖片](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/gemini-edit-images.md.txt) 支援編輯圖片、多輪圖片編輯 - [交錯的圖片與文字](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/image-generation.md.txt#interleaved-images) 支援 - [Content Credentials (C2PA)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/content-credentials.md.txt) 支援 - [虛擬試穿](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/generate-virtual-try-on-images.md.txt) 支援 - [人物生成](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/PersonGeneration.md.txt) 支援 ||
| 工具 | - [接地](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/overview.md.txt) 支援 Google Search、圖片搜尋、Web Grounding for Enterprise - [程式碼執行](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/code-execution.md.txt) 不支援 - [函式呼叫](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/function-calling.md.txt) 不支援 - [URL 上下文](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/url-context.md.txt) 不支援 ||
| 使用選項 | - [Provisioned Throughput](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput.md.txt) 支援 - [批次推論](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/batch-inference.md.txt) 支援 - [Pay-as-you-go](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deploy/consumption-options.md.txt) 支援 Standard PayGo、Priority PayGo - [Deferred tier](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deferred-tier.md.txt) 不支援 - [固定配額](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/quotas.md.txt) 不支援 ||
| 輸入大小限制 | 壓縮後 500 MiB ||
| 技術規格 | **圖片** | - 每個提示詞的圖片數量上限：14 - 內嵌部分大小上限：256 MB - 來自 Cloud Storage 的每個檔案大小上限：2 GiB 減 500 KiB - 來自公開 HTTP 或 HTTPS URL 的每個檔案大小上限：15 MiB - 在主控台直接上傳本機檔案時，每個檔案的大小上限：7 MiB 內嵌（最多 50 MiB 暫存至 Cloud Storage） - 在主控台透過 Google Drive 匯入時，每個檔案的大小上限：7 MB（總計 10 MB） - 每個提示詞的輸出圖片數量上限：受 32,768 個輸出 token 限制 - 支援的長寬比：1:1、3:2、2:3、3:4、1:4、4:1、4:3、4:5、5:4、1:8、8:1、9:16、16:9、21:9 - 支援的解析度：1K、2K、4K - 支援的 MIME 類型：`image/png`、`image/jpeg`、`image/webp`、`image/heic`、`image/heif` |
| 技術規格 |
| 技術規格 |
| 技術規格 |
|---|---|---|
| **文字** | - 每個提示詞的檔案數量上限：以 128k token 上下文視窗支援的範圍為準 - 每個檔案的頁數上限：以 128k token 上下文視窗支援的範圍為準 - 內嵌部分大小上限：256 MB - 來自 Cloud Storage 的每個檔案大小上限：2 GiB 減 500 KiB - 來自公開 HTTP 或 HTTPS URL 的每個檔案大小上限：15 MiB - 在主控台直接上傳本機檔案時，每個檔案的大小上限：7 MiB 內嵌（最多 50 MiB 暫存至 Cloud Storage） - 在主控台透過 Google Drive 匯入時，每個檔案的大小上限：7 MB（總計 10 MB） - 支援的 MIME 類型：`application/pdf`、`text/plain` |
| **影片** | - 每個提示詞的輸入影片檔案數量上限：10 - 每個提示詞的 YouTube URL 數量上限：1 - 影片長度上限（不含音訊）：以 128k token 上下文視窗支援的範圍為準（約 25 分鐘）。 - 內嵌部分大小上限：256 MB - 來自 Cloud Storage 的每個檔案大小上限：2 GiB 減 500 KiB - 來自公開 HTTP 或 HTTPS URL 的每個檔案大小上限：15 MiB - 支援的 MIME 類型：`video/x-flv`、`video/quicktime`、`video/mpeg`、`video/mpegs`、`video/mpg`、`video/mp4`、`video/webm`、`video/wmv`、`video/3gpp` |
| **參數預設值** | - candidateCount：1 - Temperature、topP、topK、seed、logprobs：不支援 |
| **[Provisioned Throughput](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/supported-models.md.txt)** | - 全球：`global` |
| **[Standard PayGo](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/standard-paygo.md.txt)** | - 全球：`global` |
| **[Priority PayGo](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/priority-paygo.md.txt)** | - 全球：`global` |
| **批次推論** | - 資料落地 - CMEK - VPC-SC - AXT |
| **上下文快取** | - 資料落地 - CMEK - VPC-SC - AXT |
| 詳情請參閱 [Security controls](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/security-controls.md.txt)。 ||

### 圖片生成規格

Nano Banana 2.1 每張輸入圖片消耗 1,120 個 token。

輸出圖片的 token 消耗量依生成的圖片解析度而異：

| 輸出解析度 | 約略百萬像素 | 輸出圖片 token |
|---|---|---|
| 1K | 1 | 1,120 |
| 2K | 4 | 1,680 |
| 4K | 16 | 3,780 |

> [!NOTE]
> **注意：** 其他模態（例如文字與影片）的輸入與輸出 token 另行收費。最新資訊請參閱[定價頁面](https://cloud.google.com/model-garden/pricing)。

如需進一步瞭解如何使用
Nano Banana 2.1 生成圖片，請參閱[使用 Gemini 生成及編輯圖片](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/image-generation)。
