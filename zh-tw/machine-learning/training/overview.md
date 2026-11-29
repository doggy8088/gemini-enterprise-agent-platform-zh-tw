---
title: "訓練總覽"
original_title: "Overview"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/overview"
lastmod: "2026-11-20T00:25:38+00:00"
---

[影片](https://www.youtube.com/watch?v=VRQXIiNLdAk)

<br />

Gemini Enterprise Agent Platform 提供代管訓練服務，協助您將大規模模型訓練投入實際運作。您可以使用 Gemini Enterprise Agent Platform，在 Google Cloud 基礎架構上執行以任何機器學習 (ML) 框架為基礎的訓練應用程式。對於下列熱門 ML 框架，Gemini Enterprise Agent Platform 還提供整合支援，可簡化模型訓練與服務的準備流程：

- [PyTorch](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/pytorch.md.txt)
- [TensorFlow](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/tensorflow.md.txt)
- [scikit-learn](https://scikit-learn.org/stable/)
- [XGBoost](https://xgboost.readthedocs.io/en/stable/)

本頁說明在 Gemini Enterprise Agent Platform 上進行無伺服器訓練的優點、相關工作流程，以及各種可用的訓練選項。

### Gemini Enterprise Agent Platform 讓大規模訓練投入實際運作

要讓模型訓練投入實際運作，有幾項挑戰。這些挑戰包括訓練模型所需的時間與成本、管理運算基礎架構所需的專業深度，以及提供企業級安全性的需求。Gemini Enterprise Agent Platform 解決了這些挑戰，同時還提供許多其他優點。

#### 全代管運算基礎架構

<br />

|---|---|
| ![模型訓練的代管基礎架構](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/training/images/icons/managed.svg) | 在 Gemini Enterprise Agent Platform 上進行模型訓練是一項全代管服務，無需管理實體基礎架構。您可以訓練 ML 模型，無需佈建或管理伺服器。您只需為消耗的運算資源付費。Gemini Enterprise Agent Platform 也會處理工作記錄、佇列與監控。 |

<br />

#### 高效能

<br />

|---|---|
| ![在 GPU 與 TPU 上進行高效能模型訓練](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/training/images/icons/performance.svg) | Gemini Enterprise Agent Platform 訓練工作針對 ML 模型訓練進行了最佳化，與直接在 Google Kubernetes Engine (GKE) 叢集上執行訓練應用程式相比，可提供更快的效能。您也可以使用 Cloud Profiler 找出訓練工作中的效能瓶頸並進行除錯。 |

<br />

#### 分散式訓練

<br />

|---|---|
| ![跨多個節點的分散式模型訓練](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/training/images/icons/distributed.svg) | [Reduction Server](https://cloud.google.com/blog/topics/developers-practitioners/optimize-training-performance-reduction-server-vertex-ai) 是 Gemini Enterprise Agent Platform 中的全歸約 (all-reduce) 演算法，可提高 NVIDIA 圖形處理單元 (GPU) 上多節點分散式訓練的輸送量並降低延遲。這項最佳化有助於縮短完成大型訓練工作所需的時間與成本。 |

<br />

#### 超參數最佳化

<br />

|---|---|
| ![模型訓練的超參數調整](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/training/images/icons/hptuning.svg) | [超參數調整工作](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/hyperparameter-tuning-overview.md.txt)會使用不同的超參數值，對您的訓練應用程式執行多次試驗。您指定要測試的值範圍，Gemini Enterprise Agent Platform 會在該範圍內為您的模型找出最佳值。 |

<br />

#### 企業安全性

<br />

|---|---|
| ![模型訓練的企業安全性功能](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/training/images/icons/security.svg) | Gemini Enterprise Agent Platform 提供下列企業安全性功能：- [VPC 對等互連](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/vpc-peering.md.txt)，以限制網路存取。- [VPC Service Controls](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/vpc-service-controls.md.txt)，以降低資料外洩的風險。- [客戶管理的加密金鑰](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/cmek.md.txt)，協助您滿足與資料保護相關的特定法規遵循或法規要求。- [Identity and Access Management](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/access-control.md.txt)，可精細控管服務帳戶存取權。- 以單一租戶專案邊界進行資料隔離。<br /> |

#### ML 作業 (MLOps) 整合

<br />

|---|---|
| ![工作流程的 MLOps 工具與功能](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/training/images/icons/mlops.svg) | Gemini Enterprise Agent Platform 提供一套[整合式 MLOps 工具](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/introduction-mlops.md.txt)與功能，可用於下列用途：- 協調端到端 ML 工作流程。- 執行特徵工程。- 執行實驗。- 管理及反覆改進模型。- 追蹤 ML 中繼資料。- 監控及評估模型品質。<br /> |

## 無伺服器訓練的工作流程

下圖顯示 Gemini Enterprise Agent Platform 上無伺服器訓練工作流程的高階總覽。接下來的各節會詳細說明每個步驟。

![自訂訓練的工作流程](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/training/images/custom-training-workflow.png)

### 載入並準備訓練資料

為獲得最佳效能與支援，請使用下列其中一項 Google Cloud 服務做為資料來源：

- [Cloud Storage](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/cloud-storage-file-system.md.txt)
- [BigQuery](https://docs.cloud.google.com/bigquery/docs/introduction.md.txt)
- 高效能檔案系統，例如使用 [Google Cloud NetApp Volumes](https://docs.cloud.google.com/netapp/volumes/docs/discover/overview.md.txt) 或 [Filestore](https://docs.cloud.google.com/filestore/docs/overview.md.txt) 等服務的 [Google Cloud 上的 NFS 共用](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/train-nfs-share)。

如需比較這些服務，請參閱
[資料準備總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/data-preparation-overview.md.txt)。

您也可以在建立訓練管線以訓練模型時，指定
[Gemini Enterprise Agent Platform 代管資料集](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/using-managed-datasets.md.txt)
做為資料來源。使用相同的資料集訓練自訂模型與 AutoML 模型，可讓您比較這兩個模型的效能。

### 準備訓練應用程式

若要在 Gemini Enterprise Agent Platform 上準備訓練應用程式，請執行下列操作：

- 實作 Gemini Enterprise Agent Platform 的訓練程式碼最佳做法。
- 決定要使用的容器映像檔類型。
- 根據選取的容器映像檔類型，將訓練應用程式封裝為支援的格式。

#### 實作訓練程式碼最佳做法

您的訓練應用程式應實作
[Gemini Enterprise Agent Platform 的訓練程式碼最佳做法](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/code-requirements.md.txt#requirements_for_all_custom_training_code)。
這些最佳做法與您的訓練應用程式能否執行下列操作有關：

- 存取 Google Cloud 服務。
- 載入輸入資料。
- 為實驗追蹤啟用自動記錄。
- 匯出模型構件。
- 使用 Gemini Enterprise Agent Platform 的環境變數。
- 確保能應對 VM 重新啟動。

#### 選取容器類型

Gemini Enterprise Agent Platform 會在
[Docker 容器映像檔](https://www.docker.com/resources/what-container/)中執行您的訓練應用程式。Docker 容器映像檔是自成一體的軟體套件，內含程式碼與所有相依元件，幾乎可在任何運算環境中執行。您可以指定要使用的
[預先建置容器映像檔](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/pre-built-containers.md.txt)的 URI，或建立並上傳已預先安裝訓練應用程式與相依元件的
[自訂容器映像檔](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/containers-overview.md.txt)。

下表顯示預先建置與自訂容器映像檔之間的差異：

| 規格 | 預先建置容器映像檔 | 自訂容器映像檔 |
|---|---|---|
| **ML 框架** | 每個容器映像檔專屬於某個 ML 框架。 | 可使用任何 ML 框架，或不使用框架。 |
| **ML 框架版本** | 每個容器映像檔專屬於某個 ML 框架版本。 | 可使用任何 ML 框架版本，包括次要版本與 nightly 版本。 |
| **應用程式相依元件** | ML 框架的常用相依元件已預先安裝。您可以在訓練應用程式中指定要安裝的其他相依元件。 | 預先安裝訓練應用程式所需的相依元件。 |
| **應用程式交付格式** | - Python 原始碼發行版。- 單一 Python 檔案。 | 預先將訓練應用程式安裝在自訂容器映像檔中。 |
| **設定工作量** | 低 | 高 |
| **建議用於** | 以 ML 框架與框架版本為基礎的 Python 訓練應用程式，且已有可用的預先建置容器映像檔。 | - 需要更多自訂與控制。- 非 Python 訓練應用程式。- 私有或自訂相依元件。- 使用沒有預先建置容器映像檔可用的 ML 框架或框架版本的訓練應用程式。 |

#### 封裝訓練應用程式

決定要使用的容器映像檔類型後，請根據容器映像檔類型，將訓練應用程式封裝為下列其中一種格式：

- **單一 Python 檔案（用於預先建置容器）**

  將訓練應用程式撰寫為單一 Python 檔案，並使用
  [Agent Platform Python SDK](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/python-sdk/use-python-sdk.md.txt) 建立
  `CustomJob` 或 `CustomTrainingJob` 類別。Python 檔案會封裝為 Python 原始碼發行版，並安裝至預先建置容器映像檔。將訓練應用程式以單一 Python 檔案交付，適合用於原型設計。對於正式版訓練應用程式，您的訓練應用程式可能包含多個檔案。
- **Python 原始碼發行版（用於預先建置容器）**

  將您的訓練應用程式[封裝](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-python-pre-built-container.md.txt)為一或多個 Python 原始碼發行版，並上傳至 Cloud Storage 值區。建立訓練工作時，Gemini Enterprise Agent Platform 會將原始碼發行版安裝至預先建置容器映像檔。
- **自訂容器映像檔**

  [建立您自己的 Docker 容器映像檔](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-custom-container.md.txt)，其中已預先安裝訓練應用程式與相依元件，並上傳至 Artifact Registry。如果您的訓練應用程式是以 Python 撰寫，您可以
  [使用一個 Google Cloud CLI 指令執行這些步驟](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-custom-job.md.txt#create_custom_job-gcloud)。

### 設定訓練工作

Gemini Enterprise Agent Platform 訓練工作會執行下列任務：

- 佈建一或多部虛擬機器 (VM)，單一節點訓練為一部，多節點訓練為多部。
- 在佈建的 VM 上執行容器化的訓練應用程式。
- 在訓練工作完成後刪除 VM。

Gemini Enterprise Agent Platform 提供
[三種訓練工作類型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/custom-training-methods.md.txt)，可用於執行訓練應用程式：

- **[自訂工作](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-custom-job.md.txt)**

  自訂工作
  ([`CustomJob`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.CustomJob.md.txt))
  會執行您的訓練應用程式。如果您使用預先建置容器映像檔，模型構件會輸出至指定的 Cloud Storage 值區。對於自訂容器映像檔，您的訓練應用程式也可以將模型構件輸出至其他位置。
- **[超參數調整工作](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/hyperparameter-tuning-overview.md.txt)**

  超參數調整工作
  ([`HyperparameterTuningJob`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.HyperparameterTuningJob.md.txt))
  會使用不同的超參數值，對您的訓練應用程式執行多次試驗，直到產生具有最佳效能超參數值的模型構件。您指定要測試的超參數值範圍與要最佳化的指標。
- **[訓練管線](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-training-pipeline.md.txt)**

  訓練管線
  ([`CustomTrainingJob`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.CustomTrainingJob.md.txt))
  會執行自訂工作或超參數調整工作，並可選擇將模型構件匯出至 Gemini Enterprise Agent Platform 以建立模型資源。您可以指定 Gemini Enterprise Agent Platform 代管資料集做為資料來源。

建立訓練工作時，請指定要用於執行訓練應用程式的運算資源，並設定容器設定。

#### 運算設定

[指定運算資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/configure-compute.md.txt)，以用於訓練工作。Gemini Enterprise Agent Platform 支援單一節點訓練（訓練工作在一部 VM 上執行），以及
[分散式訓練](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/distributed-training.md.txt)（訓練工作在多部 VM 上執行）。

您可以為訓練工作指定的運算資源如下：

- **VM 機器類型**

  不同的機器類型提供不同的 CPU、記憶體大小與頻寬。
- **圖形處理單元 (GPU)**

  您可以為 A2 或 N1 類型 VM 新增一或多個 GPU。如果您的訓練應用程式設計為使用 GPU，新增 GPU 可大幅提升效能。
- **Tensor Processing Unit (TPU)**

  TPU 專為加速機器學習工作負載而設計。使用 TPU VM 進行訓練時，您只能指定一個工作站集區。該工作站集區只能有一個複本。
- **開機磁碟**

  您可以為開機磁碟使用 SSD（預設）或 HDD。如果您的訓練應用程式會讀取及寫入磁碟，使用 SSD 可提升效能。您也可以根據訓練應用程式寫入磁碟的暫存資料量，指定開機磁碟的大小。開機磁碟的大小可介於 100 GiB（預設）與 64,000 GiB 之間。工作站集區中的所有 VM 都必須使用相同類型與大小的開機磁碟。

#### 容器設定

您需要進行的
[容器設定](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/configure-container-settings.md.txt)取決於您使用的是預先建置還是自訂容器映像檔。

- **預先建置容器設定：**

  - 指定要使用的預先建置容器映像檔的 URI。
  - 如果您的訓練應用程式封裝為 Python 原始碼發行版，請指定套件所在的 Cloud Storage URI。
  - 指定訓練應用程式的進入點模組。
  - 選用：指定要傳遞至訓練應用程式進入點模組的指令列引數清單。
- **自訂容器設定：**

  - 指定自訂容器映像檔的 URI，可以是 Artifact Registry 或 Docker Hub 的 URI。
  - **選用**：覆寫容器映像檔中的 `ENTRYPOINT` 或 `CMD` 指令。

### 建立訓練工作

準備好資料與訓練應用程式後，請建立下列其中一種訓練工作來執行訓練應用程式：

- [建立自訂工作](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-custom-job.md.txt)。
- [建立超參數調整工作](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/using-hyperparameter-tuning.md.txt)。
- [建立訓練管線](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-training-pipeline.md.txt)。

若要建立訓練工作，您可以使用 Google Cloud 控制台、Google Cloud CLI、Agent Platform Python SDK 或 Agent Platform API。

### （選用）將模型構件匯入 Gemini Enterprise Agent Platform

您的訓練應用程式可能會將一或多個模型構件輸出至指定位置，通常是 Cloud Storage 值區。您必須先
[將模型構件匯入 Gemini Enterprise Agent Platform Model Registry](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/exporting-model-artifacts.md.txt)，才能在 Gemini Enterprise Agent Platform 中從模型構件取得推論。

與訓練用的容器映像檔一樣，Gemini Enterprise Agent Platform 讓您選擇使用[預先建置](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/pre-built-containers.md.txt)或[自訂](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/custom-container-requirements.md.txt)容器映像檔進行推論。如果您的 ML 框架與框架版本有可用的預先建置推論容器映像檔，建議使用預先建置容器映像檔。

## 後續步驟

- 從您的模型[取得推論](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions.md.txt)。
- [評估您的模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/evaluation/introduction.md.txt)。
- 嘗試 [Hello 無伺服器訓練](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/image-classification-custom.md.txt)教學課程，逐步了解如何在 Gemini Enterprise Agent Platform 上訓練 TensorFlow Keras 影像分類模型。
