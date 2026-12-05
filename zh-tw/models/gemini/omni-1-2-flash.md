---
title: "Gemini Omni 1.2 Flash"
original_title: "Gemini Omni 1.2 Flash"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/omni-1-2-flash"
lastmod: "2026-12-04T20:25:38+00:00"
---

Gemini Omni 1.2 Flash 是一款專為影片、圖片與文字任務設計的多模態模型。Omni 1.2 Flash 針對
影片生成、編輯、延伸與獨立影片升頻最佳化，能在單一模型中
生成或編輯附同步音訊、最長 15 秒、解析度為 360p、720p、
1080p 或 4K 的影片輸出，並同時提供文字回應。


[在 Agent Studio 中試用](https://console.cloud.google.com/agent-platform/studio/multimodal?model=gemini-omni-1.2-flash)
[在 Model Garden 中查看](https://console.cloud.google.com/agent-platform/publishers/google/model-garden/gemini-omni-1.2-flash)
[部署範例應用程式](https://console.cloud.google.com/agent-platform/studio/multimodal?suggestedPrompt=How+does+AI+work&deploy=true&model=gemini-omni-1.2-flash)

[定價](https://cloud.google.com/model-garden/pricing)
注意：「部署範例應用程式」需要一個已啟用計費與 Agent Platform API 的 Google Cloud 專案。

| 模型 ID | `gemini-omni-1.2-flash` ||
| 模態 | 文字 輸入與輸出 圖片 僅輸入 音訊 不支援 影片 輸入與輸出 ||
| Token 限制 | 輸入 token 上限 | 131,072 |
| Token 限制 | 輸出 token 上限 | 260,640 |
| 功能 | - [思考](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/thinking.md.txt) 支援 - [系統指令](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/system-instruction-introduction.md.txt) 不支援 - [結構化輸出](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/control-generated-output.md.txt) 不支援 - [上下文快取](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/context-cache/context-cache-overview.md.txt) 不支援 - [RAG Engine](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-overview.md.txt) 不支援 - [微調](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning.md.txt) 不支援 - [圖片生成](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/image-generation.md.txt) 不支援 - [編輯圖片](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/gemini-edit-images.md.txt) 不支援 - [交錯的圖片與文字](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/image-generation.md.txt#interleaved-images) 不支援 - [從文字生成影片](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/generate-videos-from-text.md.txt) 支援 - [從圖片生成影片](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/generate-videos-from-an-image.md.txt) 支援 - [從參考素材生成影片](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/generate-videos-from-references.md.txt) 支援 - [以首尾影格生成影片](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/generate-videos-from-first-and-last-frames.md.txt) 支援 - [聲音生成](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/video-gen-prompt-guide.md.txt#audio) 語音、音樂、音效 支援 - [影片編輯](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/edit-videos.md.txt) 支援 - [延伸影片](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/extend-videos.md.txt) 支援 - [升頻影片](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/upscale-videos.md.txt) 支援 - [Content Credentials (C2PA)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/content-credentials.md.txt) 支援 - [代理式影片理解](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/video-understanding.md.txt#agentic-video-processing) 不支援 ||
| 工具 | - [接地](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/overview.md.txt) 不支援 - [程式碼執行](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/code-execution.md.txt) 不支援 - [函式呼叫](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/function-calling.md.txt) 不支援 - [URL 上下文](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/url-context.md.txt) 不支援 - [電腦使用](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/computer-use.md.txt) 不支援 ||
| API | - [GenerateContent API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/inference.md.txt) 不支援 - [Interactions API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/interactions.md.txt) 支援 - [Gemini Live API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api.md.txt) 不支援 - [Count Tokens API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/get-token-count.md.txt) 支援 - [Chat Completions API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/migrate/openai/overview.md.txt) 不支援 ||
| 使用選項 | - [Provisioned Throughput](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput.md.txt) 支援 - [批次推論](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/batch-inference.md.txt) 不支援 - [Pay-as-you-go](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deploy/consumption-options.md.txt) Standard PayGo 支援 - [Deferred tier](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deferred-tier.md.txt) 不支援 - [固定配額](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/quotas.md.txt) 支援 ||
| 技術規格 | **圖片** | - 每個提示詞的圖片數量上限：10 - 內嵌資料或透過主控台直接上傳時，每個檔案的大小上限：20 MB - 來自 Google Cloud Storage 的每個檔案大小上限：30 MB - 支援的 MIME 類型：`image/png`、`image/jpeg`、`image/webp`、`image/heic`、`image/heif` |
| 技術規格 |
| 技術規格 |
| 技術規格 |
|---|---|---|
| **文字** | - 透過 API 或 Cloud Storage 匯入時，每個檔案的大小上限：50 MB - 透過主控台直接上傳時，每個檔案的大小上限：7 MB - 支援的 MIME 類型：`text/plain` |
| **影片** | - 影片長度上限（含音訊）：15 秒 - 影片長度上限（不含音訊）：15 秒 - 輸入影片長度上限（影片理解）：10 分鐘 - 輸入影片長度上限（編輯）：15 秒 - 輸入影片長度上限（延伸）：不限長度（最多使用最後 10 秒） - 輸入影片長度上限（升頻）：15 秒 - 輸出影片長度（生成與編輯）：3 至 15 秒（首尾影格為 3 至 10 秒） - 輸出影片長度（延伸）：3 至 10 秒（接續至輸入影片的最後 30 秒） - 每個提示詞的影片數量上限：3 - 支援的長寬比：16:9、9:16 - 支援的解析度：360p、720p、1080p、4k - 支援的 MIME 類型：`video/x-flv`、`video/quicktime`、`video/mpeg`、`video/mpegs`、`video/mpg`、`video/mp4`、`video/webm`、`video/wmv`、`video/3gpp` |
| **參數預設值** | - Temperature：0.0-2.0（預設 1.0） - topP：0.0-1.0（預設 0.95） - candidateCount：1 |
| **[Provisioned Throughput](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/supported-models.md.txt)** | - 全域：`global` |
| **[Standard PayGo](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/standard-paygo.md.txt)** | - 全域：`global` |
| 詳情請參閱[安全控制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/security-controls.md.txt)。 ||


^†^ 所列淘汰日期是指在 Gemini Enterprise Agent Platform 中停止支援的日期。這些日期過後，
模型可能仍可透過 Gemini API 存取。
Gemini API 並非 Google Cloud 產品，適用其自身的服務條款。
詳情請參閱
[Gemini API 文件](https://ai.google.dev/)。
