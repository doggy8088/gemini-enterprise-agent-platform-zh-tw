---
title: "嵌入"
original_title: "Embeddings"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings"
lastmod: "2026-11-20T00:25:30+00:00"
---

嵌入（embedding）是文字、圖片或影片的數值表示方式，能捕捉輸入之間的關係。機器學習模型（尤其是生成式
AI 模型）擅長透過辨識大型資料集中的模式來建立嵌入。應用程式可以使用嵌入來處理和產生
語言，辨識您內容特有的複雜含義與語意關係。您每次完成
Google 搜尋或看到音樂串流推薦時，都在與嵌入互動。

嵌入的運作方式是將文字、圖片和影片轉換為浮點數陣列，稱為向量。這些向量旨在捕捉
文字、圖片和影片的含義。嵌入陣列的長度稱為
向量的維度。例如，一段文字可能由包含數百個維度的向量來表示。接著，透過計算
兩段文字的向量表示之間的數值距離，
應用程式即可判斷物件之間的相似程度。

Gemini Enterprise Agent Platform 支援文字與多模態嵌入模型。

## 文字嵌入的用途

文字嵌入的一些常見用途包括：

- **語意搜尋**：依語意相似度排名搜尋文字。
- **分類**：傳回文字屬性與給定文字相似的項目的類別。
- **叢集**：將文字屬性與給定文字相似的項目分群。
- **離群值偵測**：傳回文字屬性與給定文字最不相關的項目。
- **對話式介面**：將句子群組分群，導向相似的回應，例如在對話層級的嵌入空間中。

### 範例用途：開發書籍推薦聊天機器人

如果您想開發書籍推薦聊天機器人，首先要做的就是
使用深度神經網路（DNN）將每本書轉換為嵌入
向量，其中一個嵌入向量代表一本書。您可以將書名或文字內容
作為輸入餵給 DNN。或者，您也可以將兩者一起使用，
再加上任何其他描述書籍的中繼資料，例如
類型。

本範例中的嵌入可能由數千個書名、
摘要與類型組成，其中可能包含 Emily Brontë 的
*Wuthering Heights* 與 Jane Austen 的 *Persuasion* 等書籍的表示，
彼此相似（數值表示之間的距離小）。而 F. Scott
Fitzgerald 的 *The Great Gatsby* 一書的數值表示則會較遠，因為其時代背景、類型與摘要
較不相似。

輸入是影響嵌入空間方向的主要因素。例如，
如果我們只有書名輸入，那麼兩本書名相似、
但摘要截然不同的書，可能會彼此接近。然而，如果我們同時納入
書名與摘要，那麼這兩本書在嵌入空間中的相似度就會降低（距離較遠）。

運用生成式 AI，這個書籍推薦聊天機器人可以根據您的
查詢，摘要、推薦並向您展示您可能喜歡（或不喜歡）的書籍。

## 多模態嵌入的用途

多模態嵌入的一些常見用途包括：

- 圖片與文字用途：

  - **圖片分類**：將圖片作為輸入，預測一個或多個類別（標籤）。
  - **圖片搜尋**：搜尋相關或相似的圖片。
  - **推薦**：根據圖片產生產品或廣告推薦。
- 圖片、文字與影片用途：

  - **推薦**：根據影片產生產品或廣告推薦（相似度搜尋）。
  - **影片內容搜尋**
  - **使用語意搜尋**：將文字作為輸入，傳回一組符合查詢的排名影格。
  - **使用相似度搜尋**：
    - 將影片作為輸入，傳回一組符合查詢的影片。
    - 將圖片作為輸入，傳回一組符合查詢的影片。
  - **影片分類**：將影片作為輸入，預測一個或多個類別。

### 範例用途：線上零售體驗

線上零售商越來越多地運用多模態嵌入來提升
顧客體驗。您每次在購物時看到個人化產品推薦，
並從文字搜尋獲得視覺結果時，都是在與嵌入互動。

如果您想為線上零售用途建立多模態嵌入，
先處理每個產品圖片，產生獨一無二的圖片嵌入，
也就是其視覺風格、配色、關鍵細節等的數學表示。同時，將產品說明、顧客
評論與其他相關文字資料轉換為文字嵌入，捕捉其
語意與脈絡。透過將這些圖片與文字嵌入合併為
統一的搜尋與推薦引擎，商店可以根據顧客的瀏覽記錄
與偏好，提供視覺上相似項目的個人化推薦。此外，它還能讓顧客使用
自然語言說明搜尋產品，引擎會擷取並顯示
與其搜尋查詢最相符的視覺相似項目。例如，如果
顧客搜尋「Black summer dress」，搜尋引擎可以顯示黑色的洋裝，
同時也是夏季洋裝剪裁、材質較輕薄，
而且可能是無袖的。這種視覺與
文字理解的強大結合，創造了流暢的購物體驗，提升
顧客參與度與滿意度，最終還能帶動銷售。

## 後續步驟

- 如要進一步瞭解嵌入，請參閱 [Meet AI's multitool: Vector embeddings](https://cloud.google.com/blog/topics/developers-practitioners/meet-ais-multitool-vector-embeddings)。
- 如要參加嵌入的基礎 ML 速成課程，請參閱 [Embeddings](https://developers.google.com/machine-learning/crash-course/embeddings/video-lecture)。
- 如要進一步瞭解如何將向量嵌入儲存在資料庫中，請參閱 [Overview of Vector Search](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/overview.md.txt)。
- 如要瞭解負責任 AI 的最佳做法與 Gemini Enterprise Agent Platform 的安全篩選器，請參閱 [Responsible AI](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/responsible-ai.md.txt)。
- 如要瞭解如何取得嵌入，請參閱下列文件：
  - [取得文字嵌入](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/get-text-embeddings.md.txt)
  - [取得多模態嵌入](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/get-multimodal-embeddings.md.txt)
