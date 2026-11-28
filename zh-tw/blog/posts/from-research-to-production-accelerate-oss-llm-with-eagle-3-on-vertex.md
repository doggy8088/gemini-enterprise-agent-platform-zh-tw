---
title: "從研究到生產：在 Vertex 上以 EAGLE-3 加速開源 LLM"
original_title: "From Research to Production: Accelerate OSS LLM with EAGLE-3 on Vertex"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/blog/posts/from-research-to-production-accelerate-oss-llm-with-eagle-3-on-vertex"
lastmod: "2026-11-19T03:33:50+00:00"
---

2025 年 11 月 25 日 **作者：**Ivan Nardini、Charles Chen 與 Ying Wang **編輯：**Elisa Bandy **TL;DR：**推測解碼能提升 LLM 推論效能，但傳統方法需要一個獨立且效率不佳的草稿模型。Vertex AI 運用 EAGLE-3，在內部層中加入一個小型草稿頭（目標模型的 2-5%），簡化了訓練，並達到 \~2x-3x 的解碼加速。**本文概述我們
在 Vertex AI 上以 SGLang 大規模進行資料清理、嵌入、訓練與服務 EAGLE-3 的管線。** ![](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/blog/posts/from-research-to-production-accelerate-oss-llm-with-eagle-3-on-vertex/images/0.png) 閱讀時間：10 分鐘 對於從事 LLM 工作的人來說，一次一個 token 的瓶頸是個熟悉的挑戰。標準的自迴歸生成在本質上是循序的。這造成了典型的記憶體受限程序，限制速度的不是計算，而是每個
單一步驟都需要從記憶體讀取龐大的模型權重所需的時間，導致 GPU 核心利用率不足。

<br />

解決方案是**推測解碼**。這項最佳化技術透過引入草稿機制，加速您的大型 LLM（目標模型）緩慢、循序地一次生成一個
token 的過程。

這個草稿機制會快速地一次提出數個下一個 token。接著，大型
目標模型會在單一批次中平行驗證這些提案。它
會接受與自身預測相符的最長前置字元，並從那個新起點繼續
生成。

但並非所有草稿機制都生而平等。經典的草稿—目標
方法使用一個獨立、較小的 LLM 模型作為草稿器，這意味著您必須
託管並管理更多的服務資源，造成額外的成本。

![描繪使用草稿—目標方法的範例流程圖。提示詞「San Francisco is」導向兩個步驟：1. 草稿模型生成一串循序的 token 鏈（token 為：「a」、「city」、「in」），以及 2. 目標模型驗證並選取預期的草稿 token（token 為：「a」、「city」、「in」，其中「in」token 被模型拒絕），否則它會生成新的 token（token 為：「a」、「city」、「known」）。兩個步驟的結果匯流為最終輸出「San Francisco is a city known」。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/blog/posts/from-research-to-production-accelerate-oss-llm-with-eagle-3-on-vertex/images/1.png)

[點按以放大圖片](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/blog/posts/from-research-to-production-accelerate-oss-llm-with-eagle-3-on-vertex/images/1.png)

這正是 [EAGLE-3](https://arxiv.org/abs/2503.01840)（Extrapolative
Attention Guided LEarning）派上用場之處。EAGLE-3 是一種更先進的方法。
它不使用一整個獨立的模型，而是將一個極度輕量的「草稿
頭」——僅為目標模型大小的 2-5%——直接附加到其內部層。這個
頭同時在特徵與 token 層級運作，吸收來自
目標模型隱藏狀態的特徵，藉此推估並預測一棵未來 token 的樹。

結果如何？推測解碼的所有好處一應俱全，同時消除\[了\]
訓練與執行第二個模型的額外負擔。

EAGLE-3 的方法遠比訓練與維護一個獨立、數十億參數的草稿模型這種複雜且耗費資源的
任務更有效率。您只需要訓練一個輕量的「草稿頭」——僅為 **目標
模型大小的 2% 到 5%**——並將它作為一部分加入您現有的模型中。這個更簡單、
有效率的訓練程序，為 Llama 70B 等模型帶來了**顯著的 2x-3x 解碼效能
提升**（取決於工作負載類型，例如
多輪對話、程式碼、長上下文等）。

![描繪使用 EAGLE-3 方法的範例流程圖。提示詞「San Francisco is」導向一個包含多層、帶有 EAGLE-3 的目標模型。嵌入層流入解碼器與隱藏層，隱藏層再流入 EAGLE-3 頭。EAGLE-3 頭層分裂為兩條 token 鏈（「a」、「city」、「in」與「a」、「city」、「known」），並導回嵌入層。經過驗證的 token「a」、「city」與「known」流入最終輸出結果：「San Francisco is a city known」。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/blog/posts/from-research-to-production-accelerate-oss-llm-with-eagle-3-on-vertex/images/2.png)

[點按以放大圖片](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/blog/posts/from-research-to-production-accelerate-oss-llm-with-eagle-3-on-vertex/images/2.png)

但即使是這種簡化的 EAGLE-3 方法，要從論文走向大規模、
可投入生產環境的雲端服務，仍是一段真正的工程旅程。本文分享
我們的技術管線、關鍵挑戰，以及我們一路上學到的寶貴
經驗。

## 挑戰 #1：準備資料

EAGLE-3 頭需要訓練。顯而易見的第一步是取得一個
通用的公開資料集。但這類資料集大多存在挑戰，
包括：

- **嚴格的使用條款：**這些資料集是使用不允許將其用於開發會與原始供應商競爭的模型的模型所生成的。
- **PII 汙染：**其中一些資料集含有大量 PII，包括姓名、地點，甚至財務識別資訊。
- **不保證品質：**有些資料集只對一般的「展示」使用案例效果出色，但對真實客戶的專門工作負載並非最佳選擇。

直接使用這些資料並不可行。

### 經驗 1：建構合成資料生成管線

一個解決方案是建構合成資料生成管線。我們會依據
客戶的使用案例，選取不僅品質良好、而且與客戶在各種
不同工作負載下的生產流量**最為契合**的正確資料集。接著，您可以只從這些
資料集中擷取使用者提示詞，並套用嚴格的 DLP（資料遺失防護）與 PII 篩選。這些
清理過的提示詞會套用聊天範本、進行 token 化，然後就可以餵入
您的目標模型（例如 Llama 3.3 70B），收集它的回應。

這個方法提供了由目標模型生成的資料，不僅合規且
乾淨，也與模型的實際輸出分布高度契合。這
非常適合用來訓練草稿頭。

![描繪合成資料生成管線的線性流程圖。使用者提示詞從原始資料中擷取出來，經過清理與篩選。清理過的提示詞使用聊天範本與 tokenizer 進行 token 化。token 化後的提示詞接著與目標模型一起用來生成回應，目標模型傳回生成的回應 token。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/blog/posts/from-research-to-production-accelerate-oss-llm-with-eagle-3-on-vertex/images/3.png)

[點按以放大圖片](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/blog/posts/from-research-to-production-accelerate-oss-llm-with-eagle-3-on-vertex/images/3.png)

## 挑戰 #2：設計訓練管線

另一個關鍵決策是，如何將訓練資料餵給 EAGLE-3 頭。您有
兩條截然不同的路徑：**線上訓練**，即嵌入是「即時生成的
」；以及**離線訓練**，即「嵌入在
訓練前生成」。

在我們的案例中，我們選擇了**離線訓練**方法，因為它所需的
硬體遠少於線上訓練。這個程序涉及在訓練 EAGLE-3 頭之前，預先計算所有的
特徵與嵌入。我們將它們儲存到
Cloud Storage，它們便成為我們輕量 EAGLE-3 頭的訓練資料。一旦您
有了資料，訓練本身很快。**考量到
EAGLE-3 頭的小巧尺寸，使用我們原始資料集的初步訓練，在單一主機上大約需要
一天。**然而，隨著我們擴大資料集，訓練時間
也隨之增加，現在已長達數天。

![描繪訓練管線的線性流程圖。token 化後的提示詞與生成的回應 token 與目標模型一起用來生成特徵與嵌入，目標模型傳回 token 與特徵。這些 token 與特徵用於以 Draft model 訓練 EAGLE 頭，傳回訓練完成的 EAGLE 頭。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/blog/posts/from-research-to-production-accelerate-oss-llm-with-eagle-3-on-vertex/images/4.png)

[點按以放大圖片](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/blog/posts/from-research-to-production-accelerate-oss-llm-with-eagle-3-on-vertex/images/4.png)

這個過程教會了我們兩個不容忽視的經驗，您必須牢記在心。

### 經驗 2：聊天範本不是可有可無

在為指令微調模型進行訓練時，我們發現，當聊天範本不正確時，EAGLE-3
的效能可能會有很大的差異。您**必須**
在生成特徵與嵌入**之前**，套用目標模型專屬的聊天範本（例如 Llama 3 的）。如果您只是串連原始文字，
嵌入就會不正確，您的頭將學會預測錯誤的
分布。

### 經驗 3：留意遮罩

在訓練期間，模型同時被餵入提示詞與回應的呈現形式。
但 EAGLE-3 頭應該只學習預測**回應**
的呈現形式。您必須在損失函數中手動遮罩提示詞部分。如果您
**沒有**這樣做，頭會浪費容量去學習預測它已經被給予的提示詞，效能將大受影響。

![描繪損失遮罩範例的圖表。「San Francisco is a city known」這句話被分為兩個部分：已經知道的 token（「San」、「Francisco」、「is」），在損失遮罩中以零表示；以及需要預測的 token（「a」、「city」、「known」），在損失遮罩中以一表示。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/blog/posts/from-research-to-production-accelerate-oss-llm-with-eagle-3-on-vertex/images/5.png)

[點按以放大圖片](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/blog/posts/from-research-to-production-accelerate-oss-llm-with-eagle-3-on-vertex/images/5.png)

## 挑戰 #3：服務與擴展

有了訓練完成的 EAGLE-3 頭，我們接著進入服務**階段**。這個階段
帶來了重大的擴展挑戰。以下是我們的主要收穫。

### 經驗 4：您的服務框架是關鍵

透過與 SGLang 團隊密切合作，我們成功地
以最佳效能將 EAGLE-3 投入生產環境。技術上的原因是，SGLang
實作了一個關鍵的樹狀注意力核心。這個特殊核心至關重要
，因為 EAGLE-3 會生成一棵可能性的「草稿樹」（不只是一條簡單的
鏈），而 SGLang 的核心正是專為在單一步驟中平行驗證所有這些
分支路徑而設計的。少了它，您就會白白損失
效能。

### 經驗 5：別讓您的 CPU 成為 GPU 的瓶頸

即使以 EAGLE-3 加速了您的 LLM，您仍可能撞上另一道效能
高牆：**CPU**。當您的 GPU 正在執行 LLM 推論時，未最佳化的
軟體會在 CPU 額外負擔上浪費大量時間——例如核心啟動
與中繼資料記帳。在一般的同步排程器中，GPU 執行一個步驟
（例如 *Draft*），接著在 CPU 進行記帳並啟動
下一個 *Verify* 步驟時閒置。這些同步氣泡累積起來，浪費了大量寶貴的
GPU 時間。

![一般同步排程器的範例。每個步驟依序呈現，並附有每個步驟花費的時間：Draft (10ms)、Verify (15ms)、Extend (10ms)、Sync CPU (5ms)、Draft (10ms) 與 Verify (15ms)。Sync CPU 步驟以不同的顏色反白顯示，表示花在 CPU 額外負擔上未經最佳化的時間。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/blog/posts/from-research-to-production-accelerate-oss-llm-with-eagle-3-on-vertex/images/6.png)

[點按以放大圖片](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/blog/posts/from-research-to-production-accelerate-oss-llm-with-eagle-3-on-vertex/images/6.png)

我們使用 SGLang 的 **Zero-Overhead Overlap Scheduler** 解決了這個問題。這個
排程器專為推測解碼的多步驟 *Draft -\>
Verify -\> Draft Extend* 工作流程調校。其關鍵在於重疊運算。當
GPU 正忙於執行目前的 *Verify* 步驟時，CPU 已經平行地在
為下一個 *Draft* 與 *Draft Extend* 步驟啟動核心。
這能確保 GPU 的下一個工作永遠準備就緒，消除閒置氣泡，
方法是使用 `FutureMap`——一個智慧型資料結構，讓 CPU 能在 GPU 仍在工作時，準備下一個
批次。

![Zero-Overhead Overlap Scheduler 的範例。大部分步驟與時間與前一張圖片相同，但取代 Sync CPU 步驟的是一個較小的步驟，表示寫入與讀取步驟同時發生，各需 0.1ms 完成。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/blog/posts/from-research-to-production-accelerate-oss-llm-with-eagle-3-on-vertex/images/7.png)

[點按以放大圖片](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/blog/posts/from-research-to-production-accelerate-oss-llm-with-eagle-3-on-vertex/images/7.png)

透過消除這項 CPU 額外負擔，重疊排程器在各方面都為我們帶來了額外的
**10% - 20% 加速**。這證明了，一個出色的模型只是
成功的一半；您還需要一個跟得上速度的執行階段。

## 基準結果

走完這段旅程，值得嗎？絕對值得。

我們以 SGLang 搭配 Llama 4 Scout 17B Instruct，將訓練完成的 EAGLE-3 頭與非推測基準進行了基準比較。我們的基準顯示，視工作負載類型而定，解碼延遲有 **2x-3x
的加速，輸送量也有顯著提升**。

如需完整詳細資訊，並使用我們全面的筆記本親自進行基準測試，請見下方連結。

### 指標 1：每個輸出 Token 的中位時間（TPOT）

![描繪每個輸出 token 的時間（TPOT）與並行量關係的折線圖，並註明越低越好。Y 軸代表以毫秒為單位的中位 TPOT，X 軸代表最大並行量。圖表描繪了兩條線，分別代表基準結果與 EAGLE 的結果，基準結果始終高於 EAGLE 結果。兩條線都從圖表的左下角附近開始，並隨著最大並行量增加而呈上升趨勢，基準結果在圖表邊緣附近有更陡峭的上升尖峰。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/blog/posts/from-research-to-production-accelerate-oss-llm-with-eagle-3-on-vertex/images/8.png)

[點按以放大圖片](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/blog/posts/from-research-to-production-accelerate-oss-llm-with-eagle-3-on-vertex/images/8.png)

這張圖表顯示了 EAGLE-3 更出色的延遲效能。**每個
輸出 Token 的時間（TPOT）圖表**顯示，經 EAGLE-3 加速的模型（綠線）
在所有測試的並行層級下，始終達到比基準（藍線）更低（更快）的延遲。

### 指標 2：輸出輸送量

![描繪 token 輸送量與並行量關係的折線圖，並註明越高越好。Y 軸代表每秒 token 數的輸送量，X 軸代表最大並行量。圖表描繪了兩條線，分別代表基準結果與 EAGLE 的結果。EAGLE 結果始終高於基準結果。兩條線都從左下角開始，並隨著最大並行量增加而呈上升趨勢，EAGLE 結果的上升趨勢比基準結果更平順且更顯著。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/blog/posts/from-research-to-production-accelerate-oss-llm-with-eagle-3-on-vertex/images/9.png)

[點按以放大圖片](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/blog/posts/from-research-to-production-accelerate-oss-llm-with-eagle-3-on-vertex/images/9.png)

這張圖表進一步凸顯了 EAGLE-3 的輸送量優勢。**Token
輸送量與並行量圖表**清楚地表明，
經 EAGLE-3 加速的模型（綠線）始終且大幅
勝過基準模型（藍線）。

雖然對更大的模型也有類似的觀察結果，但值得注意的是，
與其他效能指標相比，可能會觀察到第一個 Token 時間（TTFT）有所增加。此外，這些效能會依任務
而有所不同，如下列範例所示：

![比較基準模型與使用 Vertex AI 訓練的 EAGLE-3 加速模型在各類別輸出速度的長條圖。在所有類別（程式碼、聊天、長上下文、數學與多語言）中，EAGLE-3 模型的輸出速度都遠高於基準模型。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/blog/posts/from-research-to-production-accelerate-oss-llm-with-eagle-3-on-vertex/images/10.png)

[點按以放大圖片](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/blog/posts/from-research-to-production-accelerate-oss-llm-with-eagle-3-on-vertex/images/10.png)

## 結論：現在輪到您了

EAGLE-3 不只是一個研究概念；它是一個可投入生產環境的模式，能
在解碼延遲上帶來實質的 2x 加速。但要讓它擴展
規模，需要真正的工程投入。如要為您的使用者可靠地部署這項技術，您必須：

1. **建構**一個合規的合成資料管線。
2. **正確處理**聊天範本與損失遮罩，並在大規模資料集上訓練模型。

在 Vertex AI 上，我們已經為您簡化了整個程序，提供
最佳化的容器與基礎架構，設計來擴展您以 LLM 為基礎的
應用程式。如要開始使用，請查看下列資源：

- [文件](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/model-garden/self-deployed-models)
- [基準筆記本](https://github.com/GoogleCloudPlatform/generative-ai/tree/main/open-models)

## 感謝閱讀

歡迎您提供對 Vertex AI 的意見回饋與問題。

- Ivan Nardini：[LinkedIn](https://www.linkedin.com/in/ivan-nardini/) 與 [X](https://twitter.com/IlNardo92)
- Charles Chen：[LinkedIn](https://www.linkedin.com/in/pengyu-charles-chen/)
- Ying Wang：[LinkedIn](https://www.linkedin.com/in/ynwang007/)
- Harrison Lim：[LinkedIn](https://www.linkedin.com/in/hongyun-harrison-lim/)

## 致謝

我們要向
[SGLang](https://github.com/sgl-project/sglang) 團隊表達誠摯的感謝——特別是 Ying Sheng、
Lianmin Zheng、Yineng Zhang、Xinyuan Tong、Liangsheng Yin，以及
[SGLang/SpecForge](https://github.com/sgl-project/SpecForge) 團隊——特別是
Shenggui Li、Yikai Zhu——感謝他們在整個專案期間的寶貴支援。
他們慷慨的協助與深厚的技術見解，對這個
專案的成功至關重要。
