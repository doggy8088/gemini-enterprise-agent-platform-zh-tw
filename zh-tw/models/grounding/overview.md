---
title: "接地總覽"
original_title: "Overview"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/overview"
lastmod: "2026-11-20T00:25:24+00:00"
---

> [!NOTE]
> 如需查看接地的範例，
> 可在下列任一環境中執行
> 「Intro to grounding」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)在 Colab 中開啟](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/gemini/grounding/intro-grounding-gemini.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)在 Colab Enterprise 中開啟](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Fgrounding%2Fintro-grounding-gemini.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)在 Agent Platform Workbench 中開啟](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/generative-ai/main/gemini/grounding/intro-grounding-gemini.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)在 GitHub 上查看](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/grounding/intro-grounding-gemini.ipynb)

[Video](https://www.youtube.com/watch?v=Ph0g6dnsB4g)

在生成式 AI 中，接地是將模型輸出連結至可驗證資訊來源的能力。若讓模型存取特定的資料來源，接地就能把輸出繫結在這些資料上，減少憑空編造內容的機會。這在重視準確性與可靠性的情境中尤其重要。

接地有以下好處：

- 減少模型幻覺，也就是模型生成不實內容的情形。
- 將模型回應錨定在您的資料來源上。
- 透過接地支援（即來源連結）提供可稽核性。

您可以在 Gemini Enterprise Agent Platform 中，透過下列方式對受支援模型的輸出進行接地：

<br />

| **接地類型** | **說明** |
|---|---|
| [使用 Google 搜尋進行接地](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/grounding-with-google-search.md.txt) | 使用 Google 搜尋引擎的結果，將模型連結至世界知識與廣泛的主題範圍。 |
| [使用 Google 地圖進行接地](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/grounding-with-google-maps.md.txt) | 搭配 Google 地圖資料使用模型，為提示詞提供更準確、更能感知情境的回應，包括地理空間情境。 |
| [使用 Gemini Enterprise Agent Platform 上的 Agent Search 進行接地](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/grounding-with-vertex-ai-search.md.txt) | 使用檢索增強生成（RAG），將模型連結至您的網站資料，或儲存在 Agent Search 中的文件集。 |
| [使用 Gemini Enterprise Agent Platform 上的 RAG Engine 進行接地](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-overview.md.txt) | 透過 Gemini Enterprise Agent Platform 上的 RAG Engine 使用您的資料進行接地，這是一項可設定的代管 RAG 服務。 |
| [使用 Elasticsearch 進行接地](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/grounding-with-elasticsearch.md.txt) | 搭配您現有的 Elasticsearch 索引與 Gemini 使用檢索增強生成。 |
| [使用您的搜尋 API 進行接地](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/grounding-with-your-search-api.md.txt) | 使用任何搜尋 API 進行接地，將 Gemini 連結至您的外部資料來源。 |
| [Web Grounding for Enterprise](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/web-grounding-enterprise.md.txt) | 使用適合高度受監管產業的網頁索引，生成具備合規控管的接地回應。 |
| [使用 Parallel 網頁搜尋進行接地](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/grounding-with-parallel.md.txt) | 將 Gemini 連結至針對 LLM 最佳化的網頁索引，使用網路上最新的資訊。 |

<br />

如需語言支援資訊，請參閱
[提示詞支援的語言](https://docs.cloud.google.com/gemini/docs/codeassist/supported-languages.md.txt#supported_languages_for_prompts)。

## 後續步驟

- 如需進一步瞭解負責任 AI 的最佳做法與 Gemini Enterprise Agent Platform 的安全篩選器，請參閱[負責任 AI](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/responsible-ai.md.txt)。
