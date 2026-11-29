---
title: "MLOps 簡介"
original_title: "Introduction MLOps"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/introduction-mlops"
lastmod: "2026-11-20T00:25:30+00:00"
---

本節說明 Gemini Enterprise Agent Platform 中可協助您在機器學習 (ML) 工作流程中實作*機器學習維運 (MLOps)* 的服務。

模型部署之後，必須跟上環境中不斷變化的資料，才能維持最佳效能並保持相關性。MLOps 是一組做法，可提升 ML 系統的穩定性與可靠性。

Gemini Enterprise Agent Platform MLOps 工具可協助您跨 AI 團隊協作，並透過預測模型監控、警示、診斷與可行的解釋來改善模型。所有工具都是模組化的，因此您可以視需要將其整合到現有系統中。

如需更多有關 MLOps 的資訊，請參閱 [Continuous delivery and automation
pipelines in machine learning](https://docs.cloud.google.com/architecture/mlops-continuous-delivery-and-automation-pipelines-in-machine-learning) 以及 [Practitioners Guide to MLOps](https://services.google.com/fh/files/misc/practitioners_guide_to_mlops_whitepaper.pdf)。

![MLOps 功能示意圖](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/start/images/mlops.png)

- **編排工作流程**：手動執行多步驟的 ML 程序可能既耗時又容易出錯。為了自動化、監控及管理您的管線，Google Cloud 會依據您的架構範圍提供量身打造的編排工具：

  - **[Gemini Enterprise Agent Platform Pipelines](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/introduction.md.txt)**：無伺服器編排工具，非常適合在 Agent Platform 生態系內嚴格運作的自成一體、容器原生 ML 工作流程，使用 Kubeflow Pipelines 或 TFX。它是純模型訓練與部署迴圈中摩擦最小的選擇。

  - **[Managed Service for Apache Airflow](https://docs.cloud.google.com/composer/docs.md.txt)** ：完全代管的 Apache Airflow 環境，非常適合端對端企業 MLOps。如果您的管線需要異質性（例如在 BigQuery 或 Dataflow 中編排資料管線、在 Agent Platform 中訓練，並將預測結果推送至外部 CRM 或資料湖），Managed Airflow 可作為統一的控制平面。它透過超過 1,000 個預先建置的整合程式庫，消除了自訂容器技術債。除了撰寫 Airflow Python DAG 之外，Managed Airflow 還具備 [Orchestration Pipelines](https://docs.cloud.google.com/orchestration-pipelines.md.txt)，這是一種宣告式 YAML 框架，提供現成的執行引擎矩陣，可在 Managed Service for Apache Spark 上執行 PySpark 工作，或在 BigQuery 上執行 SQL 工作。

- **管理與擴充訓練工作**：有效率地管理訓練的運算資源是核心的 MLOps 挑戰，尤其是在從實驗擴充到正式環境時。Vertex AI Training 透過提供彈性、完全代管的服務與運算選項來因應這項挑戰，以配合整個 ML 生命週期。

  - 對於實驗與可變的工作負載，[自訂訓練](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/introduction-mlops.md.txt)採用預設的無伺服器平台，可依需求佈建資源，提供最大的彈性。

  - 對於大規模、可預測的工作負載，保留叢集上的 [Gemini Enterprise Agent Platform 訓練叢集](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/training-clusters/overview.md.txt)提供持續性專用環境，可確保資源可用性、提供穩定的效能，並協助高使用率團隊最佳化成本。

- **追蹤 ML 系統中使用的中繼資料**：在資料科學中，追蹤 ML 工作流程中使用的參數、成品與指標非常重要，尤其是在多次重複執行工作流程時。

  - [Vertex ML Metadata](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/ml-metadata/introduction.md.txt) 可讓您記錄 ML 系統中使用的中繼資料、參數與成品。接著，您可以查詢該中繼資料，協助分析、除錯及稽核 ML 系統或其產出成品的效能。
- **找出最適合使用情境的模型**：嘗試新的訓練演算法時，您需要知道哪個訓練完成的模型表現最佳。

  - [Vertex AI Experiments](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/intro-vertex-ai-experiments.md.txt) 可讓您追蹤並分析不同的模型架構、超參數與訓練環境，以找出最適合使用情境的模型。

  - [Vertex AI TensorBoard](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/tensorboard-introduction.md.txt) 可協助您追蹤、視覺化及比較 ML 實驗，以衡量模型的表現。

- **管理模型版本**：將模型加入中央存放區，有助於追蹤模型版本。

  - [Gemini Enterprise Agent Platform Model Registry](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-registry/introduction.md.txt) 提供模型的總覽，讓您可以更妥善地整理、追蹤及訓練新版本。您可以從 Model Registry 評估模型、將模型部署至端點、建立批次推論，並查看特定模型與模型版本的詳細資訊。
- **管理特徵**：當您在多個團隊之間重複使用 ML 特徵時，需要快速且有效率的方式來共用與提供這些特徵。

  - [Vertex AI Feature Store](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/overview.md.txt) 提供集中式存放區，用於整理、儲存及提供 ML 特徵。使用中央特徵存放區可讓組織大規模重複使用 ML 特徵，並加快開發與部署新 ML 應用程式的速度。
- **監控模型品質**：已部署至正式環境的模型，在與訓練資料相似的推論輸入資料上表現最佳。當輸入資料偏離用於訓練模型的資料時，即使模型本身沒有改變，模型效能也可能下降。

  - [Gemini Enterprise Agent Platform Model Monitoring](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-monitoring/overview.md.txt) 會監控模型的訓練與服務偏差及推論漂移，並在傳入的推論資料偏離訓練基準過多時向您傳送警示。您可以使用警示與特徵分佈來評估是否需要重新訓練模型。
- **擴充 AI 與 Python 應用程式** ：[Ray](https://docs.ray.io/en/latest/ray-overview/index.html) 是一個用於擴充 AI 與 Python 應用程式的開放原始碼框架。Ray 提供基礎架構，可為您的機器學習 (ML) 工作流程執行分散式運算與平行處理。

  - [Ray on Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/open-source/ray.md.txt) 的設計宗旨是讓您可以使用相同的開放原始碼 Ray 程式碼，在 Gemini Enterprise Agent Platform 上撰寫程式與開發應用程式，幾乎不需修改。接著，您可以將 Gemini Enterprise Agent Platform 與其他 Google Cloud 服務的整合（例如 [Vertex AI Inference](https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing#prediction-prices) 與 [BigQuery](https://docs.cloud.google.com/bigquery/docs/introduction.md.txt)）納入機器學習 (ML) 工作流程。

## 後續步驟

- [Gemini Enterprise Agent Platform 介面](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/introduction-interfaces.md.txt)
