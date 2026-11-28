---
title: "長上下文"
original_title: "Long context"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/long-context"
lastmod: "2026-11-20T00:25:16+00:00"
---

> [!NOTE]
> 如需查看長上下文的範例，
> 請在下列任一環境中執行「Intro to long context」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)在 Colab 中開啟](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/gemini/long-context/intro_long_context.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)在 Colab Enterprise 中開啟](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Flong-context%2Fintro_long_context.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)在
> Agent Platform Workbench 中開啟](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/generative-ai/main/gemini/long-context/intro_long_context.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)在 GitHub 上查看](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/long-context/intro_long_context.ipynb)

Gemini 標準配備 100 萬 token 的上下文視窗。過去，大型語言模型（LLM）能一次傳遞給模型的文字（或 token）數量受到顯著限制。Gemini 的長上下文視窗具備
[近乎完美的檢索能力（\>99%）](https://storage.googleapis.com/deepmind-media/gemini/gemini_v1_5_report.pdf)，
開啟了許多新的使用案例與開發人員典範。

您已經用於[內容
生成](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints/generateContent)
或[多模態
輸入](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/image-understanding)
等案例的程式碼，搭配長上下文即可開箱即用。

在本指南中，您將簡要探索上下文視窗的基礎知識、開發人員應如何看待長上下文、長上下文的各種實際使用案例，以及最佳化長上下文使用方式的方法。

## 什麼是上下文視窗？

使用 Gemini 模型的基本方式，是將資訊（上下文）傳遞給模型，模型隨後生成回應。上下文視窗可以類比為短期記憶。一個人的短期記憶能儲存的資訊量有限，生成式模型也是如此。

如需進一步瞭解模型底層的運作方式，請參閱我們的[生成式模型
指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models)。

## 長上下文入門

過去幾年建立的大多數生成式模型，一次只能處理 8,000 個 token。較新的模型將此推得更遠，可接受 32,000 個 token 或 128,000 個 token。Gemini 是第一個能接受 100 萬個 token 的模型。

實際上，100 萬個 token 大約相當於：

- 50,000 行程式碼（以每行標準 80 個字元計算）
- 您過去 5 年傳送的所有簡訊
- 8 本平均長度的英文小說
- 超過 200 集平均長度 podcast 節目的逐字稿

儘管模型能接收越來越多的上下文，許多關於使用大型語言模型的傳統經驗都假設模型存在這項固有限制，但截至 2024 年，這已不再成立。

過去處理小上下文視窗限制的常見策略包括：

- 當新文字進入時，任意捨棄上下文視窗中的舊訊息／文字
- 將先前的內容摘要，並在上下文視窗接近滿載時以摘要取代
- 使用結合語意搜尋的 RAG，將資料移出上下文視窗、放入向量資料庫
- 使用確定性或生成式篩選器，從提示詞中移除特定文字／字元以節省 token

雖然其中許多策略在某些情況下仍然適用，但現在的預設起點就是直接將所有 token 放入上下文視窗。由於 Gemini 模型是專為長上下文視窗打造的，其上下文學習能力也強得多。

這個範例凸顯了您可以如何開始思考長上下文與 Gemini 上下文學習能力所帶來的可能性。

## 長上下文使用案例

雖然大多數生成式模型的標準使用案例仍是文字輸入，但 Gemini 模型家族開啟了多模態使用案例的新典範。這些模型可以原生理解文字、影片、音訊與圖片。為了方便起見，它們還搭配了[可接收多模態檔案類型的 Gemini Enterprise API for Gemini](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/design-multimodal-prompts.md.txt)。

### 長篇文字

文字已被證明是支撐 LLM 發展動能的智慧層。如前所述，LLM 的許多實際限制，是因為上下文視窗不夠大，無法完成某些任務。這導致了檢索增強生成（RAG）等技術的快速採用，這些技術會動態地為模型提供相關的上下文資訊。如今，隨著上下文視窗越來越大，新的技術不斷出現，開啟了新的使用案例。

文字型長上下文的新興與標準使用案例包括：

- 摘要大量文字語料
  - 過去使用較小上下文模型的摘要選項，需要滑動視窗或其他技術，在將新 token 傳遞給模型時保留先前區段的狀態
- 問答
  - 過去由於上下文有限且模型的事實回憶能力低，這只能透過 RAG 達成
- 代理程式工作流程
  - 文字是代理程式記錄自己已完成事項與待辦事項的基礎；對世界與代理程式目標的資訊不足，會限制代理程式的可靠性

[多樣本上下文學習（Many-shot in-context learning）](https://arxiv.org/pdf/2404.11018)是長上下文模型開啟的最獨特功能之一。研究顯示，將常見的「單樣本」或「多樣本」範例典範（模型會看到一個或少數幾個任務範例）擴展到數百、數千，甚至數十萬個範例，可以帶來全新的模型能力。這種多樣本方法也已被證明，其表現與針對特定任務微調的模型相近。對於 Gemini 模型表現尚不足以用於正式環境的使用案例，您可以嘗試多樣本方法。如同您稍後在長上下文最佳化章節中可能探索到的，上下文快取讓這類高輸入 token 工作負載在經濟上更可行，在某些情況下延遲甚至更低。

### 長篇影片

影片內容的實用性，長期以來受限於媒體本身不易取用。要略覽內容很困難，逐字稿往往無法捕捉影片的細微差別，而且大多數工具不會同時處理圖片、文字與音訊。有了 Gemini，長上下文的文字能力延伸為能對多模態輸入進行推理與回答問題，並保持穩定的表現。

影片長上下文的新興與標準使用案例包括：

- 影片問答
- 影片記憶，如 [Google 的 Project Astra](https://deepmind.google/technologies/gemini/project-astra/) 所示
- 影片字幕
- 影片推薦系統，透過新的多模態理解豐富現有的中繼資料
- 影片自訂，透過檢視資料語料與相關的影片中繼資料，移除影片中與觀眾無關的部分
- 影片內容審核
- 即時影片處理

處理影片時，重要的是考量[影片如何處理為 token](https://ai.google.dev/gemini-api/docs/tokens#multimodal-tokens)，這會影響計費與用量限制。您可以在[提示詞指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/video-understanding.md.txt)中進一步瞭解如何以影片檔案進行提示。

### 長篇音訊

Gemini 模型是第一批能原生理解音訊的多模態大型語言模型。過去，典型的開發人員工作流程會串連多個特定領域模型（例如語音轉文字模型與文字轉文字模型）來處理音訊。這導致執行多次來回請求所需的額外延遲，且由於多模型設定的架構彼此不連貫，表現通常較差。

音訊上下文的新興與標準使用案例包括：

- 即時轉錄與翻譯
- Podcast／影片問答
- 會議轉錄與摘要
- 語音助理

您可以在[提示詞
指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/design-multimodal-prompts)中進一步瞭解如何以音訊檔案進行提示。

## 長上下文最佳化

使用長上下文與 Gemini 模型時，主要的最佳化方式是使用[上下文快取](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/context-cache/context-cache-overview.md.txt)。除了過去無法在單一請求中處理大量 token 之外，另一項主要限制是成本。如果您有一個「與您的資料聊天」的應用程式，使用者上傳了 10 個 PDF、一部影片和一些工作文件，過去您必須使用更複雜的檢索增強生成（RAG）工具／框架來處理這些請求，並為移入上下文視窗的 token 支付可觀的費用。現在，您可以快取使用者上傳的檔案，並按小時支付儲存費用。每次請求的輸入／輸出成本低於標準輸入／輸出成本，因此如果使用者與其資料聊得夠多，這將為您（開發人員）節省大量成本。

## 長上下文限制

在本指南的各個章節中，我們談到了 Gemini 模型如何在各種大海撈針檢索評估中達成高效能。這些測試考量的是最基本的設定，也就是您只有一根要找的「針」。在您可能有多根「針」或多項要尋找的特定資訊的情況下，模型的表現準確度並不相同。表現可能因上下文而有很大的差異。這一點很重要，因為在擷取正確資訊與成本之間存在固有的取捨。您可以在單一查詢上達到 \~99% 的表現，但每次傳送該查詢時都必須支付輸入 token 成本。因此，如果要擷取 100 項資訊，而您需要 99% 的表現，您可能需要傳送 100 個請求。這是一個很好的範例，說明上下文快取如何在保持高效能的同時，顯著降低使用 Gemini 模型的相關成本。

## 後續步驟

指南

### [列出並計算 token](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/list-token.md.txt)


使用 Google Gen AI SDK 列出提示詞的 token 及其 token ID，並取得提示詞的 token 總數。
