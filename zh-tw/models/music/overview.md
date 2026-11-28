---
title: "總覽"
original_title: "Overview"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/music/overview"
lastmod: "2026-11-20T00:25:24+00:00"
---

> [!NOTE]
> 如要查看 Lyria 音樂生成的範例，
> 請在下列其中一個環境中執行「Lyria Music Generation with Python SDK」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)Open in Colab](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/audio/music/getting-started/lyria3_music_generation.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)Open in Colab Enterprise](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Faudio%2Fmusic%2Fgetting-started%2Flyria3_music_generation.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)Open
> in Agent Platform Workbench](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/generative-ai/main/audio/music/getting-started/lyria3_music_generation.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)View on GitHub](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/audio/music/getting-started/lyria3_music_generation.ipynb)

<br />

Lyria 提供多個可讓你生成音訊的模型。
Lyria 3 可讓你生成 30 秒的歌曲片段。
Lyria 3 Pro 可讓你生成 184 秒的音軌，具備
清楚的音樂結構與人聲，提示詞可由你在
Google Cloud 控制台中提供，或透過 Agent Platform API 請求傳送。

[在 Agent Platform 上試用 Lyria（Agent Platform Studio）](https://console.cloud.google.com/agent-platform/studio/media/music)

## Gemini Enterprise Agent Platform 上的 Lyria 模型

你可以使用多個 Lyria 音樂生成模型。
詳情請參閱 [Lyria
模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/google-models#lyria-models)。

## 位置

位置是指你可以在請求中指定的[區域](https://docs.cloud.google.com/about/locations)，用來
控制靜態資料的儲存位置。如需 Gemini Enterprise Agent Platform 服務的可用區域清單，請參閱 [Agent Platform
位置](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations)。

## 負責任 AI

Lyria 會根據提示詞生成音樂。Lyria 套用
多項安全措施，包括內容安全篩選器、重述檢查與
藝術家意圖檢查，以防止輸入與生成有害或
不當的內容。生成的音訊會使用 SynthID 浮水印。違反[負責任 AI 指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/responsible-ai.md.txt)的提示詞
可能會遭到封鎖。
