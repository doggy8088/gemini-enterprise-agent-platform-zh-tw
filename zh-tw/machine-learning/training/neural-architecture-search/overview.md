---
title: "總覽"
original_title: "Overview"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/overview"
lastmod: "2026-11-20T00:25:16+00:00"
---

使用 Agent Platform Neural Architecture Search，您可以搜尋在準確度、延遲、記憶體、這些指標的組合或自訂指標方面最理想的神經架構。

## 判斷 Agent Platform Neural Architecture Search 是否最適合我

> [!IMPORTANT]
> **Important:** 請仔細閱讀本節，以判斷 Agent Platform Neural Architecture Search 是否適合您：

- Agent Platform Neural Architecture Search 是一種高階最佳化工具，用於找出在準確度方面最理想的神經架構，並可加上延遲、記憶體或自訂指標等限制條件。可能的神經架構選擇搜尋空間可高達 10\^20。它所依據的技術在過去幾年已成功產生數個最先進的電腦視覺模型，包括 [Nasnet](https://ai.googleblog.com/2017/11/automl-for-large-scale-image.html)、[MNasnet](https://ai.googleblog.com/2018/08/mnasnet-towards-automating-design-of.html)、[EfficientNet](https://ai.googleblog.com/2019/05/efficientnet-improving-accuracy-and.html)、[NAS-FPN](https://arxiv.org/abs/1904.07392) 與 [SpineNet](https://arxiv.org/abs/1912.05027)。
- Agent Platform Neural Architecture Search 並不是一種只要帶入資料就能期待得到好結果、不必實驗的解決方案。它是一種實驗工具。
- Agent Platform Neural Architecture Search 不適用於超參數微調，例如調整學習率或最佳化工具設定。它僅用於架構搜尋。您不應將超參數微調與 Agent Platform Neural Architecture Search 併用。
- 不建議在訓練資料有限，或資料集高度不平衡（某些類別非常罕見）的情況下使用 Agent Platform Neural Architecture Search。如果您因為缺乏資料而已經在基準訓練中使用大量擴增，那麼不建議使用 Agent Platform Neural Architecture Search。
- 您應先嘗試其他傳統與常見的機器學習方法與技術，例如超參數微調。只有在使用這類傳統方法後仍看不到進一步提升時，才應使用 Agent Platform Neural Architecture Search。
- 您應擁有負責模型微調的內部團隊，且該團隊對要修改與嘗試的架構參數有基本概念。這些架構參數可能包括核心大小、通道數量或連接方式等諸多可能性。如果您心中已有想探索的搜尋空間，那麼 Agent Platform Neural Architecture Search 極具價值，可在探索大型搜尋空間（最多 10\^20 種架構選擇）時至少節省約六個月的工程時間。
- Agent Platform Neural Architecture Search 適用於能夠在一次實驗中花費數千美元的企業客戶。
- Agent Platform Neural Architecture Search 不限於僅適用於視覺的用途。目前僅提供以視覺為基礎的預先建置搜尋空間與預先建置訓練器，但客戶也可以自備非視覺的搜尋空間與訓練器。
- Agent Platform Neural Architecture Search 不使用 [supernet](https://openaccess.thecvf.com/content_CVPR_2020/papers/Bender_Can_Weight_Sharing_Outperform_Random_Architecture_Search_An_Investigation_With_CVPR_2020_paper.pdf)（oneshot-NAS 或權重共享型 NAS）方法，也就是只要帶入自己的資料就能當作解決方案來使用。客製化 supernet 並不容易（需要數月時間）。與 supernet 不同，Agent Platform Neural Architecture Search 具有高度客製化能力，可定義自訂搜尋空間與獎勵。客製化大約可在一到兩天內完成。
- Agent Platform Neural Architecture Search 在全球 8 個區域提供支援。請查看[您所在區域的可用性。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt#feature-availability)

在使用 Agent Platform Neural Architecture Search 之前，您也應閱讀以下關於預期成本、結果提升與 GPU 配額需求的章節。

### 預期成本、結果提升與 GPU 配額需求

![NAS 搜尋。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/machine-learning/training/neural-architecture-search/images/nas_search.png)

此圖顯示典型的 Agent Platform Neural Architecture Search 神經架構搜尋曲線。`Y-axis` 顯示試驗獎勵，`X-axis` 顯示已啟動的試驗數量。隨著試驗數量增加，控制器開始找到更好的模型。因此，獎勵開始上升，稍後獎勵的變異數與獎勵的成長開始下降，並呈現收斂。在收斂點，試驗數量會因搜尋空間大小而異，但大約為 2000 個試驗。每個試驗的設計都是完整訓練的縮小版本，稱為 *proxy-task*，在兩張 Nvidia V100 GPU 上執行約一到兩小時。客戶可以在任何時間點手動停止搜尋，並可能在收斂點出現之前就找到獎勵高於基準的模型。最好等到收斂點出現再選擇較好的結果。搜尋完成後，下一個階段是挑選前 10 個試驗（模型）並對其執行完整訓練。

#### （選用）試用預先建置的 MNasNet 搜尋空間與訓練器

在此模式下，觀察搜尋曲線或數個試驗（約 25 個），並使用預先建置的 MNasNet 搜尋空間與訓練器進行試用。

![MnasNet 試用執行。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/machine-learning/training/neural-architecture-search/images/mnasnet_toy_run.png)

圖中，最佳的第一階段獎勵從試驗 1 的 \~0.30 開始攀升，到試驗 17 時達到 \~0.37。由於取樣隨機性，您的實際執行結果可能略有不同，但您應該會看到最佳獎勵有小幅提升。**請注意，這仍然是一次試用執行，不代表任何概念驗證或公開基準驗證。**

此次執行的成本詳述如下：

- 第一階段：
  - 試驗數量：25
  - 每個試驗的 GPU 數量：2
  - GPU 類型：TESLA_T4
  - 每個試驗的 CPU 數量：1
  - CPU 類型：n1-highmem-16
  - 平均單一試驗訓練時間：3 小時
  - 平行試驗數量：6
  - 使用的 GPU 配額：(num-gpus-per-trial \* num-parallel-trials) = 12 個 GPU。請使用 **us-central1 區域**進行試用，並將訓練資料代管在相同區域。**無須額外配額。**
  - 執行時間：(total-trials \* training-time-per-trial)/(num-parallel-trials) = 12 小時
  - GPU 時數：(total-trials \* training-time-per-trial \* num-gpus-per-trial) = 150 個 T4 GPU 時數
  - CPU 時數：(total-trials \* training-time-per-trial \* num-cpus-per-trial) = 75 個 n1-highmem-16 時數
  - 成本：約 $185。您可以提早停止工作以降低成本。請參閱[定價頁面](https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing#nas)計算確切價格。

由於這是一次試用執行，因此無須針對第一階段的模型執行完整的第二階段訓練。如要進一步瞭解如何執行第二階段，請參閱[教學課程 3](https://github.com/google/vertex-ai-nas/blob/main/third_party/tutorial/vertex_tutorial3.md)。

此次執行使用 [MnasNet 筆記本](https://github.com/google/vertex-ai-nas/blob/main/notebooks/vertex_nas_classification_tfvision.ipynb)。

#### （選用）預先建置的 MNasNet 搜尋空間與訓練器的概念驗證（POC）執行

如果您有興趣幾乎重現已發表的 [MNasnet](https://ai.googleblog.com/2018/08/mnasnet-towards-automating-design-of.html) 結果，可以使用此模式。根據論文，MnasNet 在 Pixel 手機上達到 75.2% 的 top-1 準確度與 78 毫秒延遲，比 MobileNetV2 快 1.8 倍、準確度高 0.5%，比 NASNet 快 2.3 倍、準確度高 1.2%。不過，此範例使用 GPU 而非 TPU 進行訓練，並使用雲端 CPU（n1-highmem-8）評估延遲。在此範例中，MNasNet 在雲端 CPU（n1-highmem-8）上的預期第二階段 top-1 準確度為 75.2%，延遲為 50 毫秒。

此次執行的成本詳述如下：

- 第一階段搜尋：

  - 試驗數量：2000
  - 每個試驗的 GPU 數量：2
  - GPU 類型：TESLA_T4
  - 平均單一試驗訓練時間：3 小時
  - 平行試驗數量：10
  - 使用的 GPU 配額：(num-gpus-per-trial \* num-parallel-trials) = 20 個 T4 GPU。*由於此數字高於預設配額，請從您的專案 UI 建立配額請求。如需更多資訊，請參閱 [setting_up_path](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/environment-setup.md.txt#device-quota)。*
  - 執行時間：(total-trials \* training-time-per-trial)/(num-parallel-trials)/24 = 25 天。注意：工作會在 14 天後終止。之後，您可以輕鬆地用一個指令[繼續搜尋工作](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/nas-client.md.txt#nas-cli-search-resume)，再執行 14 天。如果您的 GPU 配額較高，執行時間會按比例縮短。
  - GPU 時數：(total-trials \* training-time-per-trial \* num-gpus-per-trial) = 12000 個 T4 GPU 時數。
  - 成本：\~$15,000
- 以前 10 個模型進行第二階段完整訓練：

  - 試驗數量：10
  - 每個試驗的 GPU 數量：4
  - GPU 類型：TESLA_T4
  - 平均單一試驗訓練時間：\~9 天
  - 平行試驗數量：10
  - 使用的 GPU 配額：(num-gpus-per-trial \* num-parallel-trials) = 40 個 T4 GPU。*由於此數字高於預設配額，請從您的專案 UI 建立配額請求。如需更多資訊，請參閱 [setting_up_path](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/environment-setup.md.txt#device-quota)。*您也可以改用 20 個 T4 GPU，將工作分兩次執行，每次執行五個模型，而非一次平行執行全部 10 個模型。
  - 執行時間：(total-trials \* training-time-per-trial)/(num-parallel-trials)/24 = \~9 天
  - GPU 時數：(total-trials \* training-time-per-trial \* num-gpus-per-trial) = 8960 個 T4 GPU 時數。
  - 成本：\~$8,000

總成本：約 $23,000。請參閱[定價頁面](https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing#nas)計算確切價格。注意：此範例並非一般的常規訓練工作。完整訓練會在四張 TESLA_T4 GPU 上執行約九天。

此次執行使用 [MnasNet 筆記本](https://github.com/google/vertex-ai-nas/blob/main/notebooks/vertex_nas_classification_tfvision.ipynb)。

#### 使用您的搜尋空間與訓練器

我們為一般自訂使用者提供約略成本。您的需求可能因訓練工作以及使用的 GPU 與 CPU 而異。端對端執行至少需要 20 個 GPU 配額，[如文件所述](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/environment-setup.md.txt#device-quota)。注意：效能提升完全取決於您的工作。我們只能提供 MNasnet 等範例作為效能提升的參考範例。

此次假設性自訂執行的成本詳述如下：

- 第一階段搜尋：

  - 試驗數量：2,000
  - 每個試驗的 GPU 數量：2
  - GPU 類型：TESLA_T4
  - 平均單一試驗訓練時間：1.5 小時
  - 平行試驗數量：10
  - 使用的 GPU 配額：(num-gpus-per-trial \* num-parallel-trials) = 20 個 T4 GPU。**由於此數字高於預設配額，您需要從您的專案 UI 建立配額請求。如需更多資訊，請參閱 [為專案請求額外的裝置配額](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/environment-setup.md.txt#device-quota)。**
  - 執行時間：(total-trials \* training-time-per-trial)/(num-parallel-trials)/24 = 12.5 天
  - GPU 時數：(total-trials \* training-time-per-trial \* num-gpus-per-trial) = 6000 個 T4 GPU 時數。
  - 成本：約 $7,400
- 以前 10 個模型進行第二階段完整訓練：

  - 試驗數量：10
  - 每個試驗的 GPU 數量：2
  - GPU 類型：TESLA_T4
  - 平均單一試驗訓練時間：約 4 天
  - 平行試驗數量：10
  - 使用的 GPU 配額：(num-gpus-per-trial \* num-parallel-trials) = 20 個 T4 GPU。\*\*由於此數字高於預設配額，您需要從您的專案 UI 建立配額請求。如需更多資訊，請參閱 [為專案請求額外的裝置配額](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/environment-setup.md.txt#device-quota)。請參閱同一份文件，瞭解自訂配額需求。
  - 執行時間：(total-trials \* training-time-per-trial)/(num-parallel-trials)/24 = 約 4 天
  - GPU 時數：(total-trials \* training-time-per-trial \* num-gpus-per-trial) = 1920 個 T4 GPU 時數。
  - 成本：約 $2,400
- 如需更多關於代理任務設計成本的資訊，請參閱 [代理任務設計](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/proxy-task-design.md.txt#model_selection) 成本與訓練 12 個模型類似（圖中的第二階段使用 10 個模型）：

  - 使用的 GPU 配額：與圖中的第二階段執行相同。
  - 成本：(12/10) \* stage-2-cost-for-10-models = \~$2,880

總成本：約 $12,680。請參閱[定價頁面](https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing#nas)計算確切價格。

這些第一階段搜尋成本是搜尋到收斂點為止、且獲得最大效能提升的成本。不過，請勿等到搜尋收斂。如果搜尋獎勵曲線已開始成長，您可以預期以較低的搜尋成本獲得較小的效能提升，方法是使用目前為止的最佳模型執行第二階段完整訓練。例如，對於[前面顯示的搜尋圖](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/overview.md.txt#expected_cost)，請勿等到達到 2000 個試驗才收斂。您可能已在 700 或 1200 個試驗時找到更好的模型，並可針對這些模型執行第二階段完整訓練。您可以隨時提早停止搜尋以降低成本。您也可以在搜尋進行期間平行執行第二階段完整訓練，但請確認您有足夠的 GPU 配額來支援額外的平行工作。

### 效能與成本摘要

下表彙整了不同使用案例的一些數據點，以及相關的效能與成本。

> [!NOTE]
> **Note:** 此處顯示的部分數據點是針對非常大的模型，其完整訓練接近 10 天且使用多張 GPU。成本與效能會因您的資料與模型大小而異。請參閱[使用您的搜尋空間與訓練器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/overview.md.txt#custom_run)來判斷平均成本。

![摘要。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/machine-learning/training/neural-architecture-search/images/performance_summary.png)

## 使用案例與功能

Agent Platform Neural Architecture Search 神經架構搜尋功能既靈活又易於使用。新手使用者可以使用預先建置的搜尋空間、預先建置的訓練器與筆記本，無須進一步設定即可開始針對自己的資料集探索 Agent Platform Neural Architecture Search。同時，專業使用者也可以使用 Agent Platform Neural Architecture Search 神經架構搜尋，搭配自訂訓練器、自訂搜尋空間與自訂推論裝置，甚至將架構搜尋擴展到非視覺的使用案例。

Agent Platform Neural Architecture Search 神經架構搜尋提供可在 GPU 上執行的預先建置訓練器與搜尋空間，適用於以下使用案例：

- 以公開資料集為基礎、已發表結果的 Tensorflow 訓練器，搭配筆記本
  - 以端對端 ([SpineNet](https://arxiv.org/abs/1912.05027)) 搜尋空間進行影像物件偵測
  - 以預先建置骨幹 ([MnasNet](https://arxiv.org/abs/1807.11626)) 搜尋空間進行分類
  - 以預先建置端對端搜尋空間進行 LiDAR 3D 點雲物件偵測
  - 針對目標裝置進行延遲與記憶體限制搜尋
- 僅作為教學範例使用的 PyTorch 訓練器
  - PyTorch 3D 醫學影像分割搜尋空間範例
  - 以 PyTorch 為基礎的 MNasNet 分類
  - 針對目標裝置進行延遲與記憶體限制搜尋
- 其他以 Tensorflow 為基礎、附程式碼的預先建置最先進搜尋空間
  - 模型縮放
  - 資料擴增

Agent Platform Neural Architecture Search 神經架構搜尋提供的完整功能集，也能輕鬆用於客製化架構與使用案例：

- 一種 Agent Platform Neural Architecture Search 神經架構搜尋語言，可定義涵蓋可能神經架構的自訂搜尋空間，並將此搜尋空間與自訂訓練器程式碼整合。
- 附程式碼、可直接使用的預先建置最先進搜尋空間。
- 附程式碼、可直接使用且在 GPU 上執行的預先建置訓練器。
- 架構搜尋的代管服務，包括：
  - Agent Platform Neural Architecture Search 神經架構搜尋控制器，可對搜尋空間取樣以找出最佳架構。
  - 附程式碼的預先建置 docker／程式庫，可計算自訂硬體上的延遲／FLOPs／記憶體。
- 教授 NAS 用法的教學課程。
- 一組設計代理任務的工具。
- 高效率 PyTorch 訓練的指引與範例，搭配 Agent Platform Neural Architecture Search 神經架構搜尋。
- 支援自訂指標回報與分析的程式庫。
- Google Cloud 控制台 UI，可監控與管理工作。
- 易於使用的筆記本，可快速開始搜尋。
- 支援 GPU／CPU 資源使用量管理的程式庫，粒度可細到每個專案或每個工作。
- 以 Python 為基礎的 Nas-client，可建置 docker、啟動 NAS 工作，以及繼續先前的搜尋工作。
- 以 Google Cloud 控制台 UI 為基礎的客戶支援。

## 背景

[Agent Platform Neural Architecture Search 神經架構搜尋](https://en.wikipedia.org/wiki/Neural_architecture_search)是一種自動化設計[神經網路](https://en.wikipedia.org/wiki/Artificial_neural_network)的技術。它在過去幾年已成功產生數個最先進的電腦視覺模型，包括：

- [Nasnet](https://ai.googleblog.com/2017/11/automl-for-large-scale-image.html)、
- [MNasnet](https://ai.googleblog.com/2018/08/mnasnet-towards-automating-design-of.html)、
- [EfficientNet](https://ai.googleblog.com/2019/05/efficientnet-improving-accuracy-and.html)、
- [NAS-FPN](https://arxiv.org/abs/1904.07392)、
- [SpineNet](https://arxiv.org/abs/1912.05027)

這些產出的模型在電腦視覺的 3 大關鍵問題類別中都處於領先地位：影像分類、物件偵測與分割。

使用 Agent Platform Neural Architecture Search 神經架構搜尋，工程師可以在同一次試驗中針對*準確度*、*延遲*與*記憶體*最佳化模型，縮短部署模型所需的時間。Agent Platform Neural Architecture Search 神經架構搜尋會探索多種不同類型的模型：*控制器*會提出 ML 模型，然後訓練並評估模型，再反覆執行 1 千多次，以找出最佳解決方案，*同時符合目標裝置上的延遲與／或記憶體限制*。下圖顯示架構搜尋架構的主要元件：

![Agent Platform Neural Architecture Search 神經架構搜尋架構的元件。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/machine-learning/training/neural-architecture-search/images/nas_components.png)

- *模型*：具有運算與連接的神經架構。
- *搜尋空間*：可設計與最佳化的可能模型（運算與連接）空間。
- *訓練器 docker*：使用者可自訂的訓練器程式碼，用於訓練與評估模型，並計算模型的準確度。
- *推論裝置*：用於計算模型延遲與記憶體使用量的硬體裝置，例如 CPU／GPU。
- *獎勵*：模型指標（例如準確度、延遲與記憶體）的組合，用於將模型評比為較好或較差。
- *Agent Platform Neural Architecture Search 神經架構搜尋控制器*：協調演算法，(a) 從搜尋空間取樣模型、(b) 接收模型獎勵，以及 (c) 提供下一組要評估的模型建議，以找出最理想的模型。

## 使用者設定工作

Agent Platform Neural Architecture Search 神經架構搜尋提供與預先建置搜尋空間整合的預先建置訓練器，搭配提供的筆記本即可使用，無須進一步設定。

不過，大多數使用者需要使用自訂訓練器、自訂搜尋空間、自訂指標（例如記憶體、延遲與訓練時間）與自訂獎勵（例如準確度與延遲的組合）。為此，您需要：

- 使用提供的 Agent Platform Neural Architecture Search 神經架構搜尋語言定義自訂搜尋空間。
- 將搜尋空間定義整合到訓練器程式碼中。
- 將自訂指標回報新增到訓練器程式碼中。
- 將自訂獎勵新增到訓練器程式碼中。
- 建置訓練容器，並使用它啟動 Agent Platform Neural Architecture Search 神經架構搜尋工作。

下圖說明了這一點：

![使用者環境中的 Agent Platform Neural Architecture Search 神經架構搜尋設定。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/machine-learning/training/neural-architecture-search/images/nas_user_setup.png)

## 運作中的 Agent Platform Neural Architecture Search 神經架構搜尋服務

設定好要使用的訓練容器後，Agent Platform Neural Architecture Search 神經架構搜尋服務會在多個 GPU 裝置上平行啟動多個訓練容器。您可以控制用於訓練的平行試驗數量，以及要啟動的試驗總數。每個訓練容器會從搜尋空間取得建議的架構。訓練容器會建置建議的模型、執行訓練／評估，然後將獎勵回報給 Agent Platform Neural Architecture Search 神經架構搜尋服務。隨著此程序進行，Agent Platform Neural Architecture Search 神經架構搜尋服務會利用獎勵回饋，找出越來越好的模型架構。搜尋完成後，您可以存取回報的指標以進行進一步分析。

![運作中的 Agent Platform Neural Architecture Search 神經架構搜尋服務。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/machine-learning/training/neural-architecture-search/images/nas_service_in_operation.png)

## Agent Platform Neural Architecture Search 神經架構搜尋的使用者旅程總覽

執行 Agent Platform Neural Architecture Search 神經架構搜尋實驗的高階步驟如下：

- 設定與定義：

  - 識別已標註的資料集並指定工作類型（例如偵測或分割）。
  - 客製化訓練器程式碼：
    - 使用預先建置的搜尋空間，或使用 Agent Platform Neural Architecture Search 神經架構搜尋語言定義自訂搜尋空間。
    - 將搜尋空間定義整合到訓練器程式碼中。
    - 將自訂指標回報新增到訓練器程式碼中。
    - 將自訂獎勵新增到訓練器程式碼中。
  - 建置訓練器容器。
  - 為部分訓練（代理任務）設定搜尋試驗參數。搜尋訓練最好能快速完成（例如 30 至 60 分鐘），以部分訓練模型：
    - 取樣模型收集獎勵所需的最少 epoch 數（最少 epoch 數*不*需要確保模型收斂）。
    - 超參數（例如學習率）。
- 在本機執行搜尋，確認已整合搜尋空間的容器可以正常執行。

- 使用五個*測試試驗*啟動 Google Cloud 搜尋（第一階段）工作，並確認搜尋試驗符合執行時間與準確度目標。

- 使用 1 千多個試驗啟動 Google Cloud 搜尋（第一階段）工作。

  - 在搜尋過程中，也請定期訓練（第二階段）前 N 個模型：

    - 超參數微調的超參數與演算法。第二階段通常使用與第一階段類似的設定，但某些參數的設定較高，例如訓練步驟／epoch 數與通道數量。
    - 停止條件（epoch 數）。
- 分析回報的指標及／或視覺化架構以獲得洞察。

架構搜尋實驗之後，還可以接著進行縮放搜尋實驗，再接著進行擴增搜尋實驗。

## 文件閱讀順序

1. （必要）[設定您的環境](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/environment-setup.md.txt)
2. （必要）[教學課程](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/nas-tutorials.md.txt)
3. （僅 PyTorch 客戶需要）[使用雲端資料進行 PyTorch 高效率訓練](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/pytorch-efficient-training.md.txt)
4. （必要）[最佳實務與建議工作流程](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/suggested-workflow.md.txt)
5. （必要）[代理任務設計](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/proxy-task-design.md.txt)
6. （僅使用預先建置訓練器時需要）[如何使用預先建置的搜尋空間與預先建置的訓練器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/pre-built-trainer.md.txt)

## 參考資料

- [使用機器學習探索神經網路架構](https://ai.googleblog.com/2017/05/using-machine-learning-to-explore.html)
- [MnasNet：邁向行動機器學習模型設計自動化](https://ai.googleblog.com/2018/08/mnasnet-towards-automating-design-of.html)
- [EfficientNet：透過 AutoML 與模型縮放提升準確度與效率](https://ai.googleblog.com/2019/05/efficientnet-improving-accuracy-and.html)
- [NAS-FPN：學習用於物件偵測的可擴展特徵金字塔架構](https://arxiv.org/abs/1904.07392)
- [SpineNet：學習用於辨識與定位的尺度排列骨幹](https://arxiv.org/abs/1912.05027)
- [RandAugment](https://arxiv.org/abs/1909.13719)
