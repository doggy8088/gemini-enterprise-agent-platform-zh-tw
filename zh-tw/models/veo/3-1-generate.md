---
title: "Veo 3.1 Generate"
original_title: "Veo 3.1 Generate"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/3-1-generate"
lastmod: "2026-12-04T20:25:38+00:00"
---

Veo 3.1 是我們最新的影片生成模型系列。本頁說明 Veo 3.1 的功能與特色。

## 3.1 Generate


[在 Agent Studio 中試用](https://console.cloud.google.com/agent-platform/studio/media/video)


[定價](https://cloud.google.com/model-garden/pricing)

| 模型 ID | `veo-3.1-generate-001` ||
| 模態 | 僅文字輸入 僅圖片輸入 音訊 不支援 僅影片輸出 ||
| 功能 | - [影片生成](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/generate-videos-from-text.md.txt) 文字轉影片、圖片轉影片、依首尾影格生成 支援 - [延伸影片](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/extend-videos.md.txt) 支援 - [使用參考圖片](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/generate-videos-from-references.md.txt) 素材圖片 支援 - [聲音生成](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/video-gen-prompt-guide.md.txt#audio) 支援 - [Content Credentials (C2PA)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/content-credentials.md.txt) 支援 ||
| 用量選項 | - [Provisioned Throughput](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput.md.txt) 支援 - [批次推論](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/batch-inference.md.txt) 不支援 - [隨用隨付](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deploy/consumption-options.md.txt) 不支援 - [Deferred tier](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deferred-tier.md.txt) 不支援 - [固定配額](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/quotas.md.txt) 支援 ||
| 技術規格 | **影片** | - 影片長度：4、6 或 8 秒；參考圖片轉影片僅支援 8 秒。 - 每個提示詞的輸出影片數量上限：4 - 圖片轉影片的輸入圖片大小上限：20 MB - 支援的長寬比：9:16、16:9 - 支援的輸入解析度：720p、1080p - 支援的輸出解析度：720p、1080p、4K - 支援的影格率：24 FPS - 支援的 MIME 類型：`video/mp4` |
| 提示詞語言 | - 英文 ||
| 支援的地區 | **[模型可用性](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations.md.txt)** | - 美國：`us-central1` |
| 配額 | - **每個基礎模型每分鐘的區域線上預測請求數（以基礎模型計）**：每分鐘 50 tokens ||
| 版本 | - `veo-3.1-generate-001` - 發布階段：GA - 發布日期：2025 年 11 月 17 日 - 淘汰日期^[†](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/3-1-generate.md.txt#retirement-date)^：2027 年 5 月 4 日或之後 ||
| 安全控制 | **線上預測** | - 資料駐留 - CMEK - VPC-SC - AXT |
| 安全控制 |
|---|---|---|
| 詳情請參閱 [安全控制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/security-controls.md.txt)。 ||


^†^ 所列淘汰日期是指在 Gemini Enterprise Agent Platform 中停止支援的日期。在這些日期過後，模型仍可透過 Gemini API 存取。Gemini API 不是 Google Cloud 產品，適用其自身的服務條款。詳情請參閱
[Gemini API 文件](https://ai.google.dev/)。

## 3.1 Fast Generate


[在 Agent Studio 中試用](https://console.cloud.google.com/agent-platform/studio/media/video)


[定價](https://cloud.google.com/model-garden/pricing)

| 模型 ID | `veo-3.1-fast-generate-001` ||
| 模態 | 僅文字輸入 僅圖片輸入 音訊 不支援 僅影片輸出 ||
| 功能 | - [影片生成](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/generate-videos-from-text.md.txt) 文字轉影片、圖片轉影片、依首尾影格生成 支援 - [延伸影片](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/extend-videos.md.txt) 支援 - [使用參考圖片](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/generate-videos-from-references.md.txt) 素材圖片 支援 - [聲音生成](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/video-gen-prompt-guide.md.txt#audio) 支援 - [Content Credentials (C2PA)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/content-credentials.md.txt) 支援 ||
| 用量選項 | - [Provisioned Throughput](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput.md.txt) 支援 - [批次推論](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/batch-inference.md.txt) 不支援 - [隨用隨付](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deploy/consumption-options.md.txt) 不支援 - [Deferred tier](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deferred-tier.md.txt) 不支援 - [固定配額](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/quotas.md.txt) 支援 ||
| 技術規格 | **影片** | - 影片長度：4、6 或 8 秒。 - 每個提示詞的輸出影片數量上限：4 - 圖片轉影片的輸入圖片大小上限：20 MB - 支援的長寬比：9:16、16:9 - 支援的輸入解析度：720p、1080p - 支援的輸出解析度：720p、1080p - 支援的影格率：24 FPS - 支援的 MIME 類型：`video/mp4` |
| 提示詞語言 | - 英文 ||
| 支援的地區 | **[模型可用性](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations.md.txt)** | - 美國：`us-central1` |
| 配額 | - **每個基礎模型每分鐘的區域線上預測請求數（以基礎模型計）**：每分鐘 50 tokens ||
| 版本 | - `veo-3.1-fast-generate-001` - 發布階段：GA - 發布日期：2025 年 11 月 17 日 - 淘汰日期^[†](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/3-1-generate.md.txt#retirement-date)^：2027 年 5 月 4 日或之後 ||
| 安全控制 | **線上預測** | - 資料駐留 - CMEK - VPC-SC - AXT |
| 安全控制 |
|---|---|---|
| 詳情請參閱 [安全控制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/security-controls.md.txt)。 ||


^†^ 所列淘汰日期是指在 Gemini Enterprise Agent Platform 中停止支援的日期。在這些日期過後，模型仍可透過 Gemini API 存取。Gemini API 不是 Google Cloud 產品，適用其自身的服務條款。詳情請參閱
[Gemini API 文件](https://ai.google.dev/)。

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

## 3.1 Lite Generate


[在 Agent Studio 中試用](https://console.cloud.google.com/agent-platform/studio/media/video)


[定價](https://cloud.google.com/model-garden/pricing)

| 模型 ID | `veo-3.1-lite-generate-001` ||
| 模態 | 僅文字輸入 圖片 不支援 音訊 不支援 僅影片輸出 ||
| 功能 | - [影片生成](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/generate-videos-from-text.md.txt) 文字轉影片、圖片轉影片、依首尾影格生成 支援 - [延伸影片](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/extend-videos.md.txt) 支援 - [使用參考圖片](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/generate-videos-from-references.md.txt) 不支援 - [聲音生成](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/video-gen-prompt-guide.md.txt#audio) 支援 - [Content Credentials (C2PA)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/content-credentials.md.txt) 支援 ||
| 用量選項 | - [Provisioned Throughput](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput.md.txt) 支援 - [批次推論](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/batch-inference.md.txt) 不支援 - [隨用隨付](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deploy/consumption-options.md.txt) 不支援 - [Deferred tier](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deferred-tier.md.txt) 不支援 - [固定配額](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/quotas.md.txt) 支援 ||
| 技術規格 | **影片** | - 影片長度：4、6 或 8 秒。 - 每個提示詞的輸出影片數量上限：4 - 圖片轉影片的輸入圖片大小上限：20 MB - 支援的長寬比：9:16、16:9 - 支援的輸入解析度：720p、1080p - 支援的輸出解析度：720p、1080p - 支援的影格率：24 FPS - 支援的 MIME 類型：`video/mp4` |
| 提示詞語言 | - 英文 Preview 功能 ||
| 支援的地區 | **[模型可用性](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations.md.txt)** | - 美國：`us-central1` |
| 配額 | - **每個基礎模型每分鐘的區域線上預測請求數（以基礎模型計）**：每分鐘 50 tokens ||
| 版本 | - `veo-3.1-lite-generate-001` - 發布階段：Preview - 發布日期：2026 年 4 月 2 日 ||
|---|---|---|


^†^ 所列淘汰日期是指在 Gemini Enterprise Agent Platform 中停止支援的日期。在這些日期過後，模型仍可透過 Gemini API 存取。Gemini API 不是 Google Cloud 產品，適用其自身的服務條款。詳情請參閱
[Gemini API 文件](https://ai.google.dev/)。

如需 Veo 定價資訊，請參閱
[Agent Platform 中建置與部署 AI 模型的成本](https://cloud.google.com/gemini-enterprise-agent-platform/generative-ai/pricing)
頁面中的 [Veo](https://cloud.google.com/gemini-enterprise-agent-platform/generative-ai/pricing#veo)
一節。
