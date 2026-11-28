---
title: "Veo 2.0 Generate"
original_title: "Veo 2.0 Generate"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/2-0-generate"
lastmod: "2026-09-16T08:27:53+00:00"
---

> [!CAUTION]
> **注意：** 下表說明已淘汰的圖片生成端點及其替代端點。建議在 2026 年 6 月 30 日之前更新你的模型端點，以免服務中斷。
>
> | 已停止的端點 | 建議的端點遷移 |
> |---|---|
> | `veo-3.0-generate-001` | `veo-3.1-generate-001` |
> | `veo-3.0-fast-generate-001` | `veo-3.1-fast-generate-001` |
> | `veo-2.0-generate-001` | `veo-3.1-generate-001` |
>
<br />

Veo 2 是我們穩定的影片生成模型系列。本頁說明 Veo 2 的功能與特色。


[在 Agent Studio 中試用](https://console.cloud.google.com/agent-platform/studio/media/video)


[定價](https://cloud.google.com/gemini-enterprise-agent-platform/generative-ai/pricing)

| 模型 ID | `veo-2.0-generate-001` ||
| 模態 | 僅文字輸入 圖片 不支援 音訊 不支援 僅影片輸出 ||
| 功能 | - [影片生成](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/generate-videos-from-text) 文字轉影片、圖片轉影片 支援 - [延伸影片](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/extend-videos) 不支援 - [使用參考圖片](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/generate-videos-from-references) 樣式圖片、素材圖片 支援 - [提示詞改寫](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/turn-the-prompt-rewriter-off) 支援 - [聲音生成](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/video-gen-prompt-guide#audio) 不支援 - [將物件插入影片](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/insert-objects-into-videos) Preview 功能 支援 - [從影片移除物件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/remove-objects-from-videos) Preview 功能 支援 - [Content Credentials (C2PA)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/content-credentials) 支援 ||
| 用量選項 | - [Provisioned Throughput](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput) 不支援 - [批次推論](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/batch-inference) 不支援 - [隨用隨付](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deploy/consumption-options) 不支援 - [固定配額](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/quotas) 支援 ||
| 技術規格 | **影片** | - 影片長度：5 到 8 秒 - 每個提示詞的輸出影片數量上限：4 - 圖片轉影片的輸入圖片大小上限：20 MB - 支援的長寬比：9:16、16:9 - 支援的輸出解析度：720p - 支援的輸入解析度：720p - 支援的影格率：24 FPS - 支援的 MIME 類型：`video/mp4` |
| 提示詞語言 | - 英文 ||
| 支援的地區 | **[模型可用性](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations)** | - 美國：`us-central1` - 歐洲：`europe-west3` |
| 配額 | - **每個基礎模型每分鐘的區域線上預測請求數（以基礎模型計）**：每分鐘 10 tokens ||
| 版本 | - `veo-2.0-generate-001` - 發布階段：GA - 發布日期：2025 年 5 月 27 日 - 淘汰日期：2026 年 6 月 30 日 ||
| 安全控制 | **線上預測** | - 資料駐留 - CMEK - VPC-SC - AXT |
| 安全控制 |
|---|---|---|
| 詳情請參閱 [安全控制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/security-controls)。 ||

如需 Veo 定價資訊，請參閱
[Agent Platform 中建置與部署 AI 模型的成本](https://cloud.google.com/gemini-enterprise-agent-platform/generative-ai/pricing)
頁面中的 [Veo](https://cloud.google.com/gemini-enterprise-agent-platform/generative-ai/pricing#veo)
一節。
