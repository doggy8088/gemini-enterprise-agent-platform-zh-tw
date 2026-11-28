---
title: "運用模型共同託管縮小效率落差"
original_title: "Closing the Efficiency Gap with Model Co-Hosting"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/blog/posts/closing-the-efficiency-gap-with-model-co-hosting"
lastmod: "2026-11-20T00:25:38+00:00"
---

2026 年 3 月 19 日 **作者：**Ivan Nardini、Kathy Yu 與 Jiuqiang Tang **編輯：**Elisa Bandy **TL;DR：**在大型語言模型（LLM）不斷演進的版圖中，「一台機器一個模型」的部署模式正逐漸成為企業 LLM 服務成本效率的一大瓶頸。**模型共同託管**透過讓多個模型執行個體共用同一台虛擬機器與 GPU 資源，解決了這個效率落差問題。這篇技術部落格文章詳細介紹 Vertex AI 工程團隊如何將模型共同託管打造成可投入生產環境的雲端服務。![](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/blog/posts/closing-the-efficiency-gap-with-model-co-hosting/images/fig2.svg) 閱讀時間：11 分鐘

在[大型語言模型
（LLM）](https://cloud.google.com/ai/llms?e=48754805)不斷演進的版圖中，「一台機器
一個模型」的部署模式正逐漸成為企業 **LLM
服務**成本效率的一大瓶頸。LLM 往往需要龐大的
硬體保留量，例如完整的 [8x H100 GPU
節點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/configure-compute)，以因應尖峰負載。
然而，在標準運作期間，這些昂貴的資源往往
利用率不足，導致總持有成本（TCO）居高不下。

![代表一台機器一個模型模式的圖表。八個矩形被包覆在一個代表機器的較大方框中。最後六個矩形以灰色呈現並帶有虛線外框，代表利用率不足的資源。前兩個矩形帶有實線外框。第二個矩形同樣以灰色呈現，第一個矩形則有藍色背景並標示為「Model A」。這兩個矩形代表 Model A 正在使用的資源。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/blog/posts/closing-the-efficiency-gap-with-model-co-hosting/images/fig1.svg)

[點按以放大圖片](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/blog/posts/closing-the-efficiency-gap-with-model-co-hosting/images/fig1.svg)

**模型共同託管**透過讓多個模型
執行個體共用同一台虛擬機器與 GPU 資源，解決了這個效率落差問題。這包括
完全不同的模型，例如 [Llama
3.3](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/partner-models/llama) 與 [Gemma 3](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/open-models/use-gemma)。透過運用次 GPU
記憶體切分與智慧型資源分割，[Vertex AI Model
Garden](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/model-garden/explore-models) 將
靜態的硬體保留轉變為彈性、高密度的運算池。

![代表模型共同託管模式的圖表。三個藍色矩形被包覆在一個代表高密度運算池的較大方框中。這些方框標示為「Llama 3.3」、「Gemma 3」與「Mistral 7B」。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/blog/posts/closing-the-efficiency-gap-with-model-co-hosting/images/fig2.svg)

[點按以放大圖片](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/blog/posts/closing-the-efficiency-gap-with-model-co-hosting/images/fig2.svg)

這篇技術部落格文章詳細介紹 Vertex AI 工程團隊如何將模型
共同託管打造成可投入生產環境的雲端服務。我們將分享我們在
容器層級實作策略上的方法、如何找出最佳服務
設定，以及我們大規模多模型基準研究的主要發現，
協助您將 LLM 服務的成本效率發揮到極致。

## 了解模型共同託管：概念與架構

模型共同託管是一種高密度服務策略，讓多個大型
語言模型（LLM）執行個體或不同的模型架構，能在單一虛擬機器（VM）中共用
相同的實體硬體資源。不同於
將整台 VM 或 GPU 專供單一模型使用的傳統部署模式，
共同託管運用細粒度的資源分割，將硬體投資報酬率發揮到極致，並
提升記憶體與運算資源的利用率。

我們的實作著重於容器層級的解決方案，讓多個模型能以各自獨立的設定同時
提供服務。這套架構透過數個整合的技術機制運作，首先是
在單一容器內部署多個獨立的模型伺服器執行個體
。每個執行個體都是模型伺服器的一份完整、獨立的副本
，讓整台虛擬機器能同時處理請求。為了管理這些流量，我們在容器內實作了一個執行個體路由
層，能有效率地將傳入的請求分發
給作用中的執行個體。

這個設計提供細粒度的平行處理能力，讓每個共同託管的模型
都能運用專屬的服務設定，具備獨特的
*Tensor Parallelism（TP）*、*Pipeline Parallelism（PP）*設定，以及特定的
模型執行個體數量。與之相輔相成的是資源切分：為每個模型指派特定的 GPU
記憶體分割區——例如每個模型 0.4 的 GPU 記憶體分割區——確保多樣化的工作負載能在同一個加速器上共存
，而不會彼此搶奪關鍵的記憶體資源。這種架構
方法將靜態的硬體保留（例如完整的 8x H100
GPU 節點）轉變為彈性的運算池，能服務多樣化的
組合——從大型推理模型到小型、低延遲的聊天模型皆然。

![描繪執行個體路由實作的流程圖。傳入的請求被導向一個容器，由「Instance Routing」元件處理請求。這個元件接著將請求路由至三個「VLLM Server (Model)」元件之一：Model A、Model B 或 Model C。在 VLLM 伺服器下方，圖表顯示 GPU 記憶體如何分割。共有三個 GPU 記憶體部分：「Partition A (40%)」、「Partition B (30%)」與「Partition C (30%)」。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/blog/posts/closing-the-efficiency-gap-with-model-co-hosting/images/fig3.svg)

[點按以放大圖片](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/blog/posts/closing-the-efficiency-gap-with-model-co-hosting/images/fig3.svg)

## 原型開發與基準研究

在開發可投入生產環境的協調器之前，我們進行了一項
全面的基準研究，以驗證模型共同託管在理論上的效率。這個階段旨在徹底測試
[vLLM](https://github.com/vllm-project/vllm) 原生的平行處理能力，並精確
量化模型共用同一晶片時的「干擾」程度。

### 平行處理研究：找出「交叉點」

我們的初步分析著重於 vLLM 原生的 [Tensor Parallelism
（TP）](https://docs.nvidia.com/nemo-framework/user-guide/latest/nemotoolkit/features/parallelisms.html#tensor-parallelism)，
以及 Vertex 將模型執行個體實作為多個 vLLM 伺服器
執行個體的做法，以判斷這些策略如何與不同的使用者負載互動。
我們發現，最佳設定高度取決於並行數量；
在較低的並行量下，較高的 Tensor Parallelism（例如 TP=8）能將層分散到所有
可用的加速器上，為個別請求提供最低的延遲。然而，隨著並行流量增加，瓶頸
便會轉移。為了在高負載條件下將輸送量發揮到極致，最佳
設定會從 TP=8 轉換為 TP=4、TP=2，最終轉為 TP=1，同時
增加獨立模型執行個體的數量。這個
轉換定義了一個「交叉點」：在低 TP 設定中，GPU 間
通訊延遲降低所帶來的好處，勝過高 TP
執行的原始速度。以下是一張使用 Gemma 2 9B IT 模型的交叉點圖表。

![標題為「Gemma 2 9B IT Request Throughput, Light to Heavy Traffic」的折線圖。y 軸標示為「Request throughput (requests/sec)」，範圍從 0.000 到 100.000，間隔為 25.000。x 軸標示為「Concurrency」，範圍從 1 到 1024。圖表顯示五條資料數列，各代表不同的平行化設定：一條為「TP=1, DP=8」；一條為「TP=1, DP=1, 8 server instances」；一條為「TP=4, DP 1, 2 server instances」；一條為「TP=2, DP=1, 4 server instances」；一條為「TP=8, DP=1」。所有資料數列都呈現相似的對數成長趨勢，程度各有不同。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/blog/posts/closing-the-efficiency-gap-with-model-co-hosting/images/fig7.svg)

[點按以放大圖片](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/blog/posts/closing-the-efficiency-gap-with-model-co-hosting/images/fig7.svg)

### 最佳擴展：單一模型、多個複本

為了為可擴展性建立嚴謹的基準，我們對在單一節點上服務
同一模型的多個執行個體進行了基準測試。在流量飽和的
條件下（每個 GPU 2048 個並行請求），在 8xH100 節點上啟動八個獨立的
vLLM 伺服器執行個體，相較於
單一 GPU 基準，輸送量提升了約 **7.8 倍**，
而延遲幾乎沒有退化。

### 基礎架構比較：容器與 Pod 共同排程

我們進一步將容器層級的協調與原生的
基礎架構層級解決方案進行評估比較，特別是 [*Pod
共同排程*](https://docs.cloud.google.com/vertex-ai/docs/predictions/configure-compute)。雖然兩種
解決方案在多複本服務上都提供了相當的效能，我們
最終為我們的最小可行產品
（MVP）選擇了容器層級的方法。這個決定源於容器層級
解決方案為*異質共同託管*提供的卓越彈性，讓開發人員能
並排服務不同的模型架構，並使用細粒度、由軟體定義的
記憶體分割區，不受底層 Kubernetes 排程
限制的束縛。除此之外，容器層級的協調
迭代速度快得多，也更容易自訂與創新。

### 干擾測試：共同託管不同的模型

原型開發的最後一個里程碑是「干擾測試」，我們在同一台 VM 上共同託管了
Gemma-3n-E2B-it 與 Llama-3.1-8B-Instruct。為每個
模型指派 0.4 的 GPU 記憶體分割區後，服務效能幾乎
與單一模型的基準相同。例如，Gemma-3n 在共同託管環境中達到 30.21 reqs，
而在獨立環境中為 30.96 reqs。這些結果
證實，共同託管的模型之間幾乎沒有運算干擾，
即使在高流量下也是如此，前提是記憶體資源有
適當分割，以避免 [KV
快取](https://huggingface.co/blog/not-lain/kv-caching) 匱乏。

## MVP 容器實作

從經過驗證的基準邁向可投入生產環境的系統，
需要打造一個穩健的容器化協調器。這個
開發階段的核心，是建構一個高層級的軟體層，能
管理多個模型生命週期的複雜性，同時確保
確定性的資源隔離。

### 模型共同託管伺服器設計

我們實作的核心是 `model_cohost_server`，這是一個自訂進入
點，設計為容器內的主協調器。不同於
標準的單一處理程序模型，這個伺服器實作了子處理程序
管理，讓多個獨立的
模型伺服器執行個體——例如 vLLM——能以隔離的子處理程序形式同時執行。為了管理
傳入的流量，協調器採用高層級的請求路由，
透過 `--served-model-name` 等引數，以模型獨一無二的識別碼來識別請求，並將它們導向對應的內部伺服器
執行個體。除了路由之外，伺服器還提供全面的**生命週期
協調**，管理所有共同託管執行個體的初始化、健康狀態監控與終止
。這個集中式管理為外部流量提供單一、
統一的端點，同時維持每個子處理程序各自獨立的運作
界限。

![流程圖，說明傳入請求通過模型共同託管伺服器的過程。過程從「Incoming request」開始，被導向「Model Co-hosting Server」。請求從那裡前往「Lifecycle Orchestration」元件，接著到「Model Co-hosting Router」。路由器執行「Model identifier check」，然後將請求導向三個獨立的模型伺服器執行個體之一：「Independent Model Server Instance (Llama 3.3)」、「Independent Model Server Instance (Gemma 3.0)」或「Independent Model Server Instance (Mistral 7.0)」。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/blog/posts/closing-the-efficiency-gap-with-model-co-hosting/images/fig4.svg)

[點按以放大圖片](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/blog/posts/closing-the-efficiency-gap-with-model-co-hosting/images/fig4.svg)

### GPU 資源分割：確定性切分

為了消除單一模型的工作負載在共同託管環境中觸發記憶體不足
（OOM）錯誤的風險，我們實作了嚴格的資源
切分機制。這是透過 `gpu-memory-partition`
引數來運作的，它讓開發人員能定義明確的記憶體比例（例如 0.4、
0.4），為每個個別模型執行個體保留節點總 GPU 記憶體的固定百分比
。

為了引導這項配置，我們採用了*「預先配置與暫時性」記憶體
模型*，用來區分靜態與動態的資源需求。
「預先配置」記憶體由模型權重與 KV
快取所使用的記憶體組成。模型權重所使用的記憶體量取決於模型的
參數數量與精確度。例如，一個採 BF16 的 8B 參數模型
大約需要 16GB 的靜態儲存空間。KV 快取所使用的記憶體量取決於模型維度、精確度、上下文長度與序列
數量。**「暫時性」記憶體**由中間運算與
推論工作記憶體組成。`gpu-memory-partition` 引數涵蓋
「預先配置」記憶體。我們建議為「暫時性」記憶體預留緩衝空間，
方法是將 `gpu-memory-partition` 的總和設為小於 1.0。

![說明 GPU 記憶體分割區的圖表，分為三個區段。第一個區段標示為「Partition A (0.40)」，包含兩種記憶體的子區段：「Pre-allocated Memory (Model parameters, KV cache)」與「Transient Memory (Working memory)」。第二個區段標示為「Partition B (0.4)」，包含與第一個分割區相似的兩個子區段。最後一個區段標示為「System/Overhead (0.2)」。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/blog/posts/closing-the-efficiency-gap-with-model-co-hosting/images/fig5.svg)

[點按以放大圖片](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/blog/posts/closing-the-efficiency-gap-with-model-co-hosting/images/fig5.svg)

## 產品化

Vertex AI 模型共同託管的產品化階段，致力於
為單一模型多複本與多模型服務設定建立順暢、可投入生產環境的環境。這個轉換
有效地將實證的基準研究發現，轉化為簡化的部署
工作流程與深度整合的基礎架構支援結構。

### 簡化的部署工作流程

為了降低高密度服務的進入門檻，我們使用自訂容器引數標準化了
共同託管設定，這些引數能與現有的 [Vertex AI API](https://docs.cloud.google.com/vertex-ai/docs/reference/rest) 原生整合。對於
完整形態的虛擬機器，例如 8x H100 節點，我們開發了一個
[基準工具](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/community/model_garden/model_garden_model_cohost.ipynb)，
為您的特定使用案例量身打造最佳配方。這些基準
工具能協助您找出自動平衡
Tensor Parallelism（TP）、[Pipeline Parallelism
（PP）](https://docs.nvidia.com/nemo-framework/user-guide/latest/nemotoolkit/features/parallelisms.html#pipeline-parallelism)
與模型執行個體數量的設定，依據是模型的特定參數數量與
精確度。與之相輔相成的是穩健的 Deployment API
支援，讓開發人員能直接在標準的
[deployModel](https://docs.cloud.google.com/vertex-ai/docs/general/deployment) 請求中指定這些細粒度參數——包括
確切的 GPU 記憶體分割區——並部署模型。

## 動態多模型服務

我們技術旅程中的一項重大進展，是從
靜態設定轉向動態服務架構。這項能力
對以流量模式快速變化為特徵的生產環境至關重要，因為在不完整重新啟動容器的情況下載入或卸載模型
，對於維持基礎架構的敏捷性與高
可用性不可或缺。

### Dynamic Update API（`update_models`）

為了解決不可變部署固有的限制，我們在
Model Garden vLLM 模型共同託管容器中實作了一個
專門的模型更新 API。
這個 API 支援*熱重新載入*，讓
伺服器能根據儲存在 [Cloud Storage
值區](https://docs.cloud.google.com/storage/docs) 中的集中式設定檔，即時調整其託管模型的組合
。

更新程序透過對 `update_models`
端點發出 POST 請求來啟動，其中包含指向 Cloud Storage YAML 檔案的 `model_config_path`
。收到這個請求後，伺服器會執行一個為將停機時間降到最低而最佳化的多階段協調
序列：

- **平順卸載**：系統會識別新設定中不存在的模型，並先終止它們的子處理程序，立即回收 GPU 記憶體與運算資源。
- **智慧型載入與重複使用**：接著伺服器會初始化新的模型執行個體。關鍵在於，如果某個模型的平行處理設定——例如 Tensor Parallelism（TP）或 Pipeline Parallelism（PP）——及其配置的記憶體分割區保持不變，協調器會重複使用現有的執行中執行個體。這項最佳化能繞過成本高昂的重新初始化階段，確保作用中的服務在設定轉換期間不中斷。

![描繪動態多模型服務的流程圖。最上方的節點標示為「Post /update_models API Request (with 'model_config_path')」，流入標示為「Read Cloud Storage YAML Config」的節點。「Read Cloud Storage YAML Config」節點流入「Server Orchestration」節點，該節點再流入左右兩個節點。左側節點標示為「Graceful unloading (removed models)」，右側節點標示為「Intelligent loading (new/changed models, reuse unchanged instances)」。兩個節點都流入標示為「Updated models active」的節點。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/blog/posts/closing-the-efficiency-gap-with-model-co-hosting/images/fig6.svg)

[點按以放大圖片](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/blog/posts/closing-the-efficiency-gap-with-model-co-hosting/images/fig6.svg)

### 延遲與效能分析

對這些更新策略的實證分析顯示，動態熱
重新載入大幅減輕了大規模 LLM 服務常見的「冷啟動」懲罰
。

## 結論

Vertex AI 模型共同託管代表著根本性的典範轉移，
從僵化、重硬體的單體部署，轉向流暢且
有效率的服務架構。透過從「一台 VM 一個模型」
標準演進為高密度運算池模型，機構能大幅
降低其總持有成本（TCO），同時維持——而且往往
提升——效能基準。

我們的工程旅程與大規模多模型基準研究，
為這套架構建立了一套明確的生產準則：

1. 沒有放諸四海皆準的設定。我們主張為特定使用案例（模型、硬體、流量）找出最佳的服務配方，並為此打造工具。
2. 以複本擴展輸送量。
3. 透過打破硬體界限、以更細的粒度切分記憶體，提升資源利用率。

如要成功實作共同託管架構，我們建議下列
技術工作流程：

1. **明確分割**：運用 `--gpu-memory-partitions` 引數，為個別模型配置記憶體資源。
2. **迭代式基準測試**：利用提供的 Benchmark Utility，找出您工作負載特定的「並行交叉」點——即執行個體數量、TP 與 PP 的「甜蜜點」設定。

在 Google Cloud Model Garden 上實作共同託管，為建構高密度 AI 應用程式提供了一個可擴展的
藍圖。我們鼓勵開發人員探索這些功能，並使用提供的
[教學
筆記本](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/community/model_garden/model_garden_model_cohost.ipynb)
重現我們的基準，以最佳化符合其特定企業需求的服務設定。

## 感謝閱讀

歡迎您提供對 Vertex AI 的意見回饋與問題。

- Ivan Nardini：[LinkedIn](https://www.linkedin.com/in/ivan-nardini/) 與 [X](https://twitter.com/IlNardo92)
- Kathy Yu：[LinkedIn](https://www.linkedin.com/in/feiyang-kathy-yu-9818b7169)
- Jiuqiang Tang：[LinkedIn](https://www.linkedin.com/in/jiuqiang-tang-51bb1665)

## 致謝

我們要向 Google Cloud Vertex AI
團隊表達誠摯的感謝。特別感謝 Bo Wu 與 Ting Yu 的領導與
指導，以及 Deborah He、Shawn Ma、Desmond Liu、Yang Pan、Surya K G
Tangatur 與 Luis Rizo 在整個專案期間的寶貴貢獻。
