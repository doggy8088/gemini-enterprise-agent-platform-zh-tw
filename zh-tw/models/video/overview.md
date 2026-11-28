---
title: "總覽"
original_title: "Overview"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/overview"
lastmod: "2026-11-20T00:25:38+00:00"
---

> [!NOTE]
> 若要在 Agent Platform 中查看影片生成的範例，
> 請在下列其中一個環境中執行「Gemini Omni 1.2 Flash Video Generation」筆記本
> ：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)在 Colab 中開啟](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/vision/getting-started/gemini_omni_1_2_flash_video_gen.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)在 Colab Enterprise 中開啟](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fvision%2Fgetting-started%2Fgemini_omni_1_2_flash_video_gen.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)Open
> in Agent Platform Workbench](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/generative-ai/main/vision/getting-started/gemini_omni_1_2_flash_video_gen.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)在 GitHub 上查看](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/vision/getting-started/gemini_omni_1_2_flash_video_gen.ipynb)

您可以使用 Gemini Enterprise Agent Platform 生成影片，方法是透過 [Agent Platform Media
Studio](https://console.cloud.google.com/agent-platform/studio/media/video) 中的 Gemini Omni 或 Veo on Gemini Enterprise Agent Platform 模型，或使用它們各自的 API。

## 模型版本

您可以使用的影片生成模型有多個。如需進一步
資訊，請參閱 [Google 模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/google-models.md.txt)。

## 主要功能

Gemini Omni 與 Veo 擅長處理各式各樣的
視覺與電影風格，並具備以下功能：

- [文字轉影片](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/generate-videos-from-text.md.txt)

- [第一個影格圖片轉影片](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/generate-videos-from-an-image.md.txt)

- [第一個與最後一個影格轉影片](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/generate-videos-from-first-and-last-frames.md.txt)

- [從參考資料生成影片](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/generate-videos-from-references.md.txt)

- [延伸影片](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/extend-videos.md.txt)

- [編輯影片](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/edit-videos.md.txt)

- [放大影片](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/upscale-videos.md.txt)

使用 `gemini-omni-1.2-flash` 時，您可以生成或編輯長度 3 到
15 秒、解析度為 360p、720p、1080p 或 4K 的影片、指定
`generation_config.seed` 以取得可重現的影片輸出，並附加自訂
中繼資料 [labels](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/add-labels-to-api-calls.md.txt) (`labels`)，以便
整理請求並追蹤帳單費用。

如需進一步瞭解如何撰寫有效的影片生成文字提示詞，
請參閱[影片生成提示詞指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/video-gen-prompt-guide.md.txt) 與 [Veo 最佳
做法](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/best-practice)。

## 位置

如需進一步瞭解 Google 模型可用的位置，請參閱
[部署與端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations.md.txt)。

## 負責任 AI

Gemini Omni 與 Veo 的設計以 Google 的
[AI 原則](https://ai.google/principles/) 為依歸。不過，瞭解如何安全且負責任地測試與部署 Google 的模型非常重要。如需進一步資訊，請參閱 [Veo 的負責任 AI](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/responsible-ai-and-usage-guidelines)。