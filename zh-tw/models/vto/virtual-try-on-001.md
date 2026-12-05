---
title: "Virtual Try-On 001"
original_title: "Virtual Try-On 001"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/vto/virtual-try-on-001"
lastmod: "2026-12-04T20:25:38+00:00"
---

Virtual Try-On 模型（`virtual-try-on-001`）可讓您根據您提供的人物圖片與產品照片，產生虛擬試穿圖片。


[在 Agent Studio 中試用](https://console.cloud.google.com/agent-platform/studio/media/generate;tab=image)


[定價](https://cloud.google.com/model-garden/pricing)

| 模型 ID | `virtual-try-on-001` ||
| 模態 | 文字 不支援 圖片 輸入與輸出 音訊 不支援 影片 不支援 ||
| 功能 | - [Thinking](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/thinking.md.txt) 不支援 - [System instructions](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/system-instruction-introduction.md.txt) 不支援 - [Structured output](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/control-generated-output.md.txt) 不支援 - [Context caching](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/context-cache/context-cache-overview.md.txt) 不支援 - [RAG Engine](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-overview.md.txt) 不支援 - [Tuning](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning.md.txt) 不支援 - [Virtual try-on](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/generate-virtual-try-on-images.md.txt) 支援 - [Content Credentials (C2PA)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/content-credentials.md.txt) 支援 - [Person generation](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/PersonGeneration.md.txt) 支援 ||
| API | - [GenerateContent API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/inference.md.txt) 支援 - [Interactions API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/interactions.md.txt) 不支援 - [Gemini Live API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api.md.txt) 不支援 - [Count Tokens API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/get-token-count.md.txt) 不支援 - [Chat Completions API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/migrate/openai/overview.md.txt) 不支援 ||
| 使用選項 | - [Provisioned Throughput](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput.md.txt) 支援 - [Batch inference](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/batch-inference.md.txt) 不支援 - [Pay-as-you-go](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deploy/consumption-options.md.txt) Standard PayGo 支援 - [Deferred tier](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deferred-tier.md.txt) 不支援 - [Fixed quota](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/quotas.md.txt) 不支援 ||
| 技術規格 | **圖片** | - 每個提示詞的圖片數量上限：2 - 透過控制台以內嵌資料或直接上傳的每個檔案大小上限：7 MB - 每個提示詞的輸出圖片數量上限：4 - 支援的長寬比：與輸入圖片相同 - 支援的解析度：與輸入圖片相同 - 支援的 MIME 類型：`image/png`、`image/jpeg` |
| 技術規格 |
|---|---|---|
| **參數預設值** | - candidateCount：1-4 |
| **[Standard PayGo](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/standard-paygo.md.txt)** | - 美國：`us-central1`、`us-east1`、`us-east4`、`us-east5`、`us-south1`、`us-west1`、`us-west4` - 加拿大：`northamerica-northeast1` - 歐洲：`europe-west1`、`europe-west4`、`europe-west8`、`europe-west9`、`europe-southwest1`、`europe-north1` - 亞太地區：`asia-northeast1`、`asia-southeast1` - 中東：`me-central1` |
| **[Provisioned Throughput](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/supported-models.md.txt)** | - 美國：`us-central1`、`us-east1`、`us-east4`、`us-east5`、`us-south1`、`us-west1`、`us-west4` - 加拿大：`northamerica-northeast1` - 歐洲：`europe-west1`、`europe-west4`、`europe-west8`、`europe-west9`、`europe-southwest1`、`europe-north1` - 亞太地區：`asia-northeast1`、`asia-southeast1` - 中東：`me-central1` |


^†^ 所列的淘汰日期是指在 Gemini Enterprise Agent Platform 中停止支援的日期。在這些日期過後，模型可能仍可透過 Gemini API 存取。Gemini API 不是 Google Cloud 產品，並受其自身服務條款約束。詳情請參閱
[Gemini API 文件](https://ai.google.dev/)。
