---
title: "Ray"
original_title: "Ray"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/open-source/ray"
lastmod: "2026-11-20T00:25:09+00:00"
---

[Ray](https://docs.ray.io/en/latest/ray-overview/index.html) 是用於擴充 AI 與 Python 應用程式的開放原始碼框架。Ray 提供基礎架構，可為您的機器學習（ML）工作流程執行分散式運算與平行處理。

![Ray 與 Agent Platform 的比較](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/images/manage-ray.png)

如果您已經在使用 Ray，可以使用相同的開放原始碼 Ray 程式碼，在 Gemini Enterprise Agent Platform 上撰寫程式並開發應用程式，且只需進行極少的變更。接著，您可以在機器學習工作流程中使用 Gemini Enterprise Agent Platform 與其他 Google Cloud 服務的整合功能，例如 [Vertex AI Inference](https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing#prediction-prices) 和 [BigQuery](https://docs.cloud.google.com/bigquery/docs/introduction.md.txt)。

如果您已經在使用 Gemini Enterprise Agent Platform，且需要更簡單的方式來管理運算資源，可以使用 Ray 程式碼來擴充訓練規模。

## 在 Agent Platform 上使用 Ray 的工作流程

使用 Colab Enterprise 和 Agent Platform SDK for Python 連線至 Ray 叢集。

| 步驟 | 說明 |
|---|---|
| 1. [為 Agent Platform 上的 Ray 進行設定](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/open-source/ray/set-up.md.txt) | 設定您的 Google 專案、安裝包含 [Ray 用戶端](https://docs.ray.io/en/latest/cluster/running-applications/job-submission/ray-client.html)功能的 Agent Platform SDK for Python 版本，並設定 VPC 對等互連網路（選用）。 |
| 2. [在 Gemini Enterprise Agent Platform 上建立 Ray 叢集](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/open-source/ray/create-cluster.md.txt) | 在 Gemini Enterprise Agent Platform 上建立 Ray 叢集。需要 Gemini Enterprise Agent Platform [管理員角色](https://docs.cloud.google.com/iam/docs/roles-permissions/aiplatform.md.txt#aiplatform.admin)。 |
| 3. [在 Gemini Enterprise Agent Platform 上開發 Ray 應用程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/open-source/ray/develop-application.md.txt) | 連線至 Gemini Enterprise Agent Platform 上的 Ray 叢集並開發應用程式。需要 Gemini Enterprise Agent Platform [使用者角色](https://docs.cloud.google.com/iam/docs/roles-permissions/aiplatform.md.txt#aiplatform.user)。 |
| 4. [（選用）在 Agent Platform 上搭配 BigQuery 使用 Ray](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/open-source/ray/bigquery-integration.md.txt) | 使用 BigQuery 讀取、寫入及轉換資料。 |
| 5. [（選用）在 Gemini Enterprise Agent Platform 上部署模型並取得推論](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/open-source/ray/deploy-predict.md.txt) | 將模型部署至 Gemini Enterprise Agent Platform 線上端點並取得推論。 |
| 6. [在 Gemini Enterprise Agent Platform 上監控 Ray 叢集](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/open-source/ray/view-logs.md.txt) | 在 Cloud Logging 中監控產生的記錄檔，並在 Cloud Monitoring 中監控指標。 |
| 7. [在 Gemini Enterprise Agent Platform 上刪除 Ray 叢集](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/open-source/ray/delete-cluster.md.txt) | 刪除 Gemini Enterprise Agent Platform 上的 Ray 叢集，以免產生不必要的費用。 |

## 總覽

Ray 叢集為內建功能，可確保關鍵 ML 工作負載或尖峰期間的容量供應。與自訂工作不同，訓練服務會在工作完成後釋放資源，而 Ray 叢集則會持續提供服務，直到刪除為止。

**注意**：請在下列情境中使用長時間執行的 Ray 叢集：

- 如果您多次提交同一個 Ray 工作，在同一個長時間執行的 Ray 叢集上執行工作，可以受益於資料與映像檔快取。
- 如果您執行許多實際處理時間比工作啟動時間短的短期 Ray 工作，擁有長時間執行的叢集可能會帶來好處。

Gemini Enterprise Agent Platform 上的 Ray 叢集可以設定為公開或私人連線。下圖顯示 Ray on Agent Platform 的架構與工作流程。詳情請參閱[公開或私人連線](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/open-source/ray/create-cluster.md.txt#private_and_public_connectivity)。

### 具備公開連線的架構

![Ray on Agent Platform 公開連線](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/images/RoV-public-connectivity.png)

1. 使用下列其中一個選項，在 Gemini Enterprise Agent Platform 上建立 Ray 叢集：

   a. 使用 Google Cloud 控制台在 Gemini Enterprise Agent Platform 上建立 Ray 叢集。

   b. 使用 Agent Platform SDK for Python 在 Gemini Enterprise Agent Platform 上建立 Ray 叢集。
2. 使用下列其中一個選項，連線至 Gemini Enterprise Agent Platform 上的 Ray 叢集，以進行互動式開發：

   a. 在 Google Cloud 控制台中使用 [Colab Enterprise](https://docs.cloud.google.com/colab/docs/introduction.md.txt)，以無縫連線。

   b. 使用任何可存取公開網際網路的 Python 環境。
3. 在 Gemini Enterprise Agent Platform 上的 Ray 叢集上開發應用程式並訓練模型：

   - 在慣用的環境（Colab Enterprise 或任何 Python 筆記本）中使用 Agent Platform SDK for Python。

   - 使用慣用的環境撰寫 Python 指令碼。

   - 使用 Agent Platform SDK for Python、Ray 工作 CLI 或 Ray 工作提交 API，將 Ray 工作提交至 Gemini Enterprise Agent Platform 上的 Ray 叢集。

4. 將訓練好的模型部署至線上 Gemini Enterprise Agent Platform 端點，以進行即時推論。

5. 使用 BigQuery 管理資料。

### 具備 VPC 的架構

下圖顯示在設定 Google Cloud 專案和 VPC 網路（選用）後，Ray on Agent Platform 的架構與工作流程：

![Ray on Agent Platform VPC](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/images/RoV-architecture.png)

1. 設定您的 (a) Google 專案和 (b) VPC 網路。

2. 使用下列其中一個選項，在 Gemini Enterprise Agent Platform 上建立 Ray 叢集：

   a. 使用 Google Cloud 控制台在 Gemini Enterprise Agent Platform 上建立 Ray 叢集。

   b. 使用 Agent Platform SDK for Python 在 Gemini Enterprise Agent Platform 上建立 Ray 叢集。
3. 透過與 Gemini Enterprise Agent Platform 對等互連的 VPC 網路，使用下列其中一個選項連線至 Gemini Enterprise Agent Platform 上的 Ray 叢集：

   - 在 Google Cloud 控制台中使用 [Colab Enterprise](https://docs.cloud.google.com/colab/docs/introduction.md.txt)。

   - 使用 [Gemini Enterprise Agent Platform Workbench](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/introduction.md.txt) 筆記本。

4. 使用下列其中一個選項，在 Gemini Enterprise Agent Platform 上的 Ray 叢集上開發應用程式並訓練模型：

   - 在慣用的環境（Colab Enterprise 或 Agent Platform Workbench 筆記本）中使用 Agent Platform SDK for Python。

   - 使用慣用的環境撰寫 Python 指令碼。將 Ray 工作提交至 Gemini Enterprise Agent Platform 上的 Ray 叢集，提交方式為使用 Agent Platform SDK for Python、Ray 工作 CLI 或 Ray 儀表板。

5. 將訓練好的模型部署至線上 Gemini Enterprise Agent Platform 端點，以取得推論。

6. 使用 BigQuery 管理資料。

## 術語

如需完整術語清單，請參閱[預測式 AI 的 Agent Platform 詞彙表](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/glossary)。

-

  ##### **autoscaling**

  - 自動擴縮是運算資源（例如 Ray 叢集的工作站集區）根據工作負載需求自動調高或調低節點數量的能力，可最佳化資源利用率與成本。詳情請參閱 [在 Vertex AI 上擴縮 Ray 叢集：自動擴縮](https://cloud.google.com/vertex-ai/docs/open-source/ray-on-vertex-ai/scale-clusters#autoscaling)。
-

  ##### **batch inference**

  - 批次推論會將一組推論請求集中處理，並將結果輸出至單一檔案。詳情請參閱 [在 Vertex AI 上取得推論的總覽](https://cloud.google.com/vertex-ai/docs/predictions/overview#batch-inference)。
-

  ##### **BigQuery**

  - BigQuery 是 Google Cloud 提供的全代管、無伺服器且高度可擴充的企業資料倉儲，專為使用 SQL 查詢以極高速度分析海量資料集而設計。BigQuery 可提供強大的商業智慧與分析功能，使用者無須管理任何基礎架構。詳情請參閱 [從資料倉儲到自主資料與 AI 平台](https://cloud.google.com/bigquery/docs)。
-

  ##### **Cloud Logging**

  - Cloud Logging 是 Google Cloud 提供的全代管即時記錄服務，可讓您收集、儲存、分析及監控來自所有 Google Cloud 資源、地端應用程式甚至自訂來源的記錄檔。Cloud Logging 可集中管理記錄檔，讓您更輕鬆地進行疑難排解、稽核，並瞭解應用程式與基礎架構的行為與健康狀態。詳情請參閱 [Cloud Logging 總覽](https://cloud.google.com/logging/docs/overview)。
-

  ##### **Colab Enterprise**

  - Colab Enterprise 是協作式代管 Jupyter 筆記本環境，可將廣受歡迎的 Google Colab 使用體驗帶到 Google Cloud，並提供企業級安全與合規功能。Colab Enterprise 提供以筆記本為中心、零設定的體驗，運算資源由 Vertex AI 管理，並與 BigQuery 等其他 Google Cloud 服務整合。詳情請參閱 [Colab Enterprise 簡介](https://cloud.google.com/colab/docs/introduction)。
-

  ##### **custom container image**

  - 自訂容器映像檔是一種自成一體的可執行套件，內含使用者的應用程式碼、執行階段、程式庫、相依元件與環境設定。在 Google Cloud（特別是 Vertex AI）的情境中，它可讓使用者將機器學習訓練程式碼或服務應用程式，連同其確切相依元件一起封裝，以確保可重現性，並讓使用者能夠使用標準環境未提供的特定軟體版本或獨特設定，在代管服務上執行工作負載。詳情請參閱 [推論的自訂容器需求](https://cloud.google.com/vertex-ai/docs/predictions/custom-container-requirements)。
-

  ##### **endpoint**

  - 可供您部署已訓練模型以提供推論的資源。詳情請參閱 [選擇端點類型](https://cloud.google.com/vertex-ai/docs/predictions/choose-endpoint-type)。
-

  ##### **Identity and Access Management permissions (IAM)**

  - Identity and Access Management (IAM) 權限是特定的細部功能，用於定義哪些主體可以對哪些 Google Cloud 資源執行哪些動作。這些權限會透過角色指派給主體（例如使用者、群組或服務帳戶），以便精確控管 Google Cloud 專案或機構內服務與資料的存取權。詳情請參閱 [使用 IAM 進行存取控管](https://cloud.google.com/support/docs/access-control)。
-

  ##### **inference**

  - 在 Vertex AI 平台的情境中，推論是指讓資料點通過機器學習模型以計算輸出的程序，例如單一數值分數。此程序又稱為「讓機器學習模型投入運作」或「將機器學習模型投入生產環境」。推論是機器學習工作流程中的重要步驟，因為它能讓模型用於對新資料進行推論。在 Vertex AI 中，推論可以透過多種方式執行，包括批次推論與線上推論。批次推論是執行一組推論請求，並將結果輸出至單一檔案；而線上推論則可對個別資料點進行即時推論。
-

  ##### **Network File System (NFS)**

  - 一種用戶端／伺服器系統，可讓使用者透過網路存取檔案，並將其視為位於本機檔案目錄中。詳情請參閱 [掛接 Network File System 共用區](https://cloud.google.com/vertex-ai/docs/training/train-nfs-share)。
-

  ##### **Online inference**

  - 同步取得個別執行個體的推論。詳情請參閱 [線上推論](https://cloud.google.com/vertex-ai/docs/predictions/overview#online-inference)。
-

  ##### **persistent resource**

  - Vertex AI 運算資源的類型，例如 Ray 叢集，會持續配置並保持可用，直到明確刪除為止，這有利於反覆開發，並可減少工作之間的啟動負擔。詳情請參閱 [取得持續性資源資訊](https://cloud.google.com/vertex-ai/docs/training/persistent-resource-get)。
-

  ##### **pipeline**

  - ML 管道是可攜且可擴充的 ML 工作流程，以容器為基礎。詳情請參閱 [Vertex AI Pipelines 簡介](https://cloud.google.com/vertex-ai/docs/pipelines/introduction)。
-

  ##### **Prebuilt container**

  - Vertex AI 提供的容器映像檔，預先安裝了常見的 ML 框架與相依元件，可簡化訓練與推論工作的設定。詳情請參閱 [無伺服器訓練的預建容器](https://cloud.google.com/vertex-ai/docs/training/pre-built-containers)。
-

  ##### **Private Service Connect (PSC)**

  - Private Service Connect 是一項技術，可讓 Compute Engine 客戶將其網路中的私人 IP 對應至另一個 VPC 網路或 Google API。詳情請參閱 [Private Service Connect](https://cloud.google.com/vpc/docs/private-service-connect)。
-

  ##### **Ray cluster on Vertex AI**

  - Vertex AI 上的 Ray 叢集是由運算節點組成的代管叢集，可用於執行分散式機器學習 (ML) 與 Python 應用程式。它提供執行分散式運算與平行處理 ML 工作流程所需的基礎架構。Ray 叢集為 Vertex AI 內建功能，可確保關鍵 ML 工作負載或尖峰期間的容量供應。與自訂工作不同，訓練服務會在工作完成後釋放資源，而 Ray 叢集則會持續提供服務，直到刪除為止。詳情請參閱 [Ray on Vertex AI 總覽](https://cloud.google.com/vertex-ai/docs/open-source/ray-on-vertex-ai/overview)。
-

  ##### **Ray on Vertex AI (RoV)**

  - Ray on Vertex AI 的設計宗旨，是讓您可以使用相同的開放原始碼 Ray 程式碼，在 Vertex AI 上撰寫程式並開發應用程式，且只需進行極少的變更。詳情請參閱 [Ray on Vertex AI 總覽](https://cloud.google.com/vertex-ai/docs/open-source/ray-on-vertex-ai/overview)。
-

  ##### **Ray on Vertex AI SDK for Python**

  - Ray on Vertex AI SDK for Python 是 Vertex AI SDK for Python 的一個版本，內含 Ray 用戶端、Ray BigQuery 連接器、Vertex AI 上的 Ray 叢集管理，以及 Vertex AI 上的推論功能。詳情請參閱 [Vertex AI SDK for Python 簡介](https://cloud.google.com/vertex-ai/docs/python-sdk/use-vertex-ai-python-sdk-ref)。
-

  ##### **Ray on Vertex AI SDK for Python**

  - Ray on Vertex AI SDK for Python 是 Vertex AI SDK for Python 的一個版本，內含 Ray 用戶端、Ray BigQuery 連接器、Vertex AI 上的 Ray 叢集管理，以及 Vertex AI 上的推論功能。詳情請參閱 [Vertex AI SDK for Python 簡介](https://cloud.google.com/vertex-ai/docs/python-sdk/use-vertex-ai-python-sdk-ref)。
-

  ##### **service account**

  - 服務帳戶是 Google Cloud 應用程式或虛擬機器用來對 Google Cloud 服務進行授權 API 呼叫的特殊 Google Cloud 帳戶。與使用者帳戶不同，服務帳戶並非與個別人員綁定，而是做為程式碼的身分，讓程式碼能夠安全地以程式設計方式存取資源，而無須人員憑證。詳情請參閱 [服務帳戶總覽](https://cloud.google.com/iam/docs/service-account-overview)。
-

  ##### **Vertex AI Workbench**

  - Vertex AI Workbench 是統一的 Jupyter 筆記本式開發環境，支援從資料探索與分析，到模型開發、訓練與部署的完整資料科學工作流程。Vertex AI Workbench 提供代管且可擴充的基礎架構，並內建與 BigQuery 和 Cloud Storage 等其他 Google Cloud 服務的整合功能，讓資料科學家無須管理底層基礎架構，即可執行機器學習工作。詳情請參閱 [Vertex AI Workbench 簡介](https://cloud.google.com/vertex-ai/docs/workbench/introduction)。
-

  ##### **worker node**

  - 工作站節點是指叢集內負責執行工作或任務的個別機器或運算執行個體。在 Kubernetes 或 Ray 叢集等系統中，節點是基本的運算單元。詳情請參閱 [什麼是高效能運算 (HPC)？](https://cloud.google.com/discover/what-is-high-performance-computing)。
-

  ##### **worker pool**

  - Ray 叢集的組成部分，負責執行分散式工作。工作站集區可設定特定的機器類型，並支援自動擴縮與手動擴縮。詳情請參閱 [訓練叢集的結構](https://cloud.google.com/vertex-ai/docs/training/distributed-training#cluster-structure)。

## 定價

Ray on Agent Platform 的定價計算方式如下：

- 您使用的運算資源會根據建立 Ray 叢集時選取的機器設定收費。如需 Ray on Agent Platform 的定價，請參閱[定價頁面](https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing#ray-on-vertex-ai)。

- 就 Ray 叢集而言，只有在 RUNNING 和 UPDATING [狀態](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.persistentResources.md.txt#state)期間才會收費。其他狀態不收費。收費金額依當下的實際叢集大小計算。

- 當您使用 Gemini Enterprise Agent Platform 上的 Ray 叢集執行工作時，系統會自動產生記錄檔，並依據 [Cloud Logging 定價](https://docs.cloud.google.com/stackdriver/pricing#logging-costs)收費。

- 如果您將模型部署至端點以進行線上推論，請參閱 Gemini Enterprise Agent Platform 定價頁面的 ["Prediction and explanation"](https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing#prediction-prices) 區段。

- 如果您在 Agent Platform 上搭配 Ray 使用 BigQuery，請參閱 [BigQuery 定價](https://cloud.google.com/bigquery/pricing)。

## 後續步驟

- [為 Agent Platform 上的 Ray 進行設定](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/open-source/ray/set-up.md.txt)
