---
title: "Gemini Omni 1.1 Flash"
original_title: "Gemini Omni 1.1 Flash"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/omni-1-1-flash"
lastmod: "2026-12-04T20:25:38+00:00"
---

> [!WARNING]
> **已淘汰：** Gemini Omni 1.1 Flash（`gemini-omni-1.1-flash-preview`）已淘汰。請遷移至 [Gemini Omni 1.2 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/omni-1-2-flash.md.txt)（`gemini-omni-1.2-flash`）。

<br />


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

Gemini Omni 1.1 Flash（Preview）是專為影片、圖片與文字任務設計的多模態模型，針對影片生成最佳化，能在單一模型中同時提供影片輸出與文字回應。


[在 Agent Studio 中試用](https://console.cloud.google.com/agent-platform/studio/multimodal?model=gemini-omni-1.1-flash-preview)
[在 Model Garden 中查看](https://console.cloud.google.com/agent-platform/publishers/google/model-garden/gemini-omni-1.1-flash-preview)
[部署範例應用程式](https://console.cloud.google.com/agent-platform/studio/multimodal?suggestedPrompt=How+does+AI+work&deploy=true&model=gemini-omni-1.1-flash-preview)

[定價](https://cloud.google.com/model-garden/pricing)
注意：「部署範例應用程式」需要已啟用計費功能與 Agent Platform API 的 Google Cloud 專案。

| 模型 ID | `gemini-omni-1.1-flash-preview` ||
| 模態 | 文字 輸入與輸出 圖片 僅輸入 音訊 不支援 影片 輸入與輸出 ||
| Token 限制 | 輸入 token 上限 | 131,072 |
| Token 限制 | 輸出 token 上限 | 57,920 |
| 功能 | - [思考](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/thinking.md.txt) 支援 - [系統指令](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/system-instruction-introduction.md.txt) 不支援 - [結構化輸出](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/control-generated-output.md.txt) 不支援 - [上下文快取](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/context-cache/context-cache-overview.md.txt) 不支援 - [RAG Engine](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-overview.md.txt) 不支援 - [微調](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning.md.txt) 不支援 - [圖片生成](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/image-generation.md.txt) 不支援 - [編輯圖片](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/gemini-edit-images.md.txt) 不支援 - [交錯的圖片與文字](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/image-generation.md.txt#interleaved-images) 不支援 - [從文字生成影片](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/generate-videos-from-text.md.txt) 支援 - [從圖片生成影片](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/generate-videos-from-an-image.md.txt) 支援 - [從參考資料生成影片](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/generate-videos-from-references.md.txt) 支援 - [由首尾影格生成影片](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/generate-videos-from-first-and-last-frames.md.txt) 支援 - [聲音生成](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/video-gen-prompt-guide.md.txt#audio) 支援語音、音樂、音效 - [影片編輯](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/edit-videos.md.txt) 支援 - [延伸影片](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/extend-videos.md.txt) 支援 - [提升影片解析度](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/upscale-videos.md.txt) 不支援 - [Content Credentials (C2PA)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/content-credentials.md.txt) 支援 - [代理式影片理解](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/video-understanding.md.txt#agentic-video-processing) 不支援 ||
| 工具 | - [接地](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/overview.md.txt) 不支援 - [程式碼執行](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/code-execution.md.txt) 不支援 - [函式呼叫](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/function-calling.md.txt) 不支援 - [URL 上下文](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/url-context.md.txt) 不支援 - [電腦使用](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/computer-use.md.txt) 不支援 ||
| API | - [GenerateContent API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/inference.md.txt) 不支援 - [Interactions API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/interactions.md.txt) 支援 - [Gemini Live API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api.md.txt) 不支援 - [Count Tokens API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/get-token-count.md.txt) 支援 - [Chat Completions API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/migrate/openai/overview.md.txt) 不支援 ||
| 使用選項 | - [Provisioned Throughput](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput.md.txt) 支援 - [批次推論](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/batch-inference.md.txt) 不支援 - [Pay-as-you-go](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deploy/consumption-options.md.txt) 不支援 - [Deferred 層級](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deferred-tier.md.txt) 不支援 - [固定配額](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/quotas.md.txt) 支援 ||
| 技術規格 | **圖片** | - 每個提示詞的圖片數量上限：10 - 內嵌資料或透過主控台直接上傳時，每個檔案的大小上限：20 MB - 來自 Google Cloud Storage 的每個檔案大小上限：30 MB - 支援的 MIME 類型：`image/png`、`image/jpeg`、`image/webp`、`image/heic`、`image/heif` |
| 技術規格 |
| 技術規格 |
| 技術規格 |
|---|---|---|
| **文字** | - 透過 API 或 Cloud Storage 匯入時，每個檔案的大小上限：50 MB - 透過主控台直接上傳時，每個檔案的大小上限：7 MB - 支援的 MIME 類型：`text/plain` |
| **影片** | - 影片長度上限（含音訊）：10 秒 - 影片長度上限（不含音訊）：10 秒 - 每個提示詞的影片數量上限：3 - 支援的長寬比：16:9、9:16 - 支援的解析度：360p、720p、1080p、4k - 支援的 MIME 類型：`video/x-flv`、`video/quicktime`、`video/mpeg`、`video/mpegs`、`video/mpg`、`video/mp4`、`video/webm`、`video/wmv`、`video/3gpp` |
| **參數預設值** | - Temperature：0.0-2.0（預設 1.0） - topP：0.0-1.0（預設 0.95） - candidateCount：1 |
| **[Standard PayGo](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/standard-paygo.md.txt)** | - 全球：`global` |
