---
title: "簡介"
original_title: "Introduction"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/introduction"
lastmod: "2026-11-20T00:25:09+00:00"
---

> [!NOTE]
> 如要進一步瞭解，
> 請在下列其中一個環境中執行「Agent Platform Pipelines: Lightweight Python function-based components, and component I/O」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)在 Colab 中開啟](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/pipelines/lightweight_functions_component_io_kfp.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)在 Colab Enterprise 中開啟](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fpipelines%2Flightweight_functions_component_io_kfp.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)在
> Agent Platform Workbench 中開啟](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/vertex-ai-samples/main/notebooks/official/pipelines/lightweight_functions_component_io_kfp.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/pipelines/lightweight_functions_component_io_kfp.ipynb)

Agent Platform Pipelines 可讓您透過 ML 管線編排 ML 工作流程，以無伺服器的方式自動化、監控及管理機器學習 (ML) 系統。您可以批次執行使用 Kubeflow Pipelines 或 TensorFlow Extended (TFX) 架構定義的 ML 管線。如要瞭解如何選擇定義 ML 管線的架構，請參閱
[用來定義管線的介面](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/interfaces.md.txt#define)。

本頁概述下列內容：

- [為 ML 工作負載選擇合適的協調器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/introduction.md.txt#choose-orchestrator)

- [什麼是 ML 管線？](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/introduction.md.txt#ml-pipeline)

- [ML 管線的結構](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/introduction.md.txt#structure)

- [管線工作與元件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/introduction.md.txt#tasksandcomponents)

- [ML 管線的生命週期](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/introduction.md.txt#life-cycle)

- [使用 Gemini Enterprise Agent Platform ML Metadata 追蹤 ML 構件的譜系](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/introduction.md.txt#track-lineage)

- [將管線執行加入實驗](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/introduction.md.txt#experiments)

> [!NOTE]
> **注意事項：**如果您已有使用 Kubeflow Pipelines SDK 建立 ML 管線的經驗，想瞭解 Agent Platform Pipelines 與 Kubeflow Pipelines 的差異，請參閱[從 Kubeflow Pipelines 遷移至 Agent Platform Pipelines](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/migrate-kfp)。

## 為 ML 工作負載選擇合適的協調器

- **選擇 Agent Platform Pipelines**：如果您是機器學習工程師，使用 Kubeflow Pipelines 或 TFX 建構專門的容器原生 ML 工作流程，且管線完全在 Agent Platform 與 Google Cloud 生態系內執行。

- **選擇 Managed Service for Apache Airflow**：如果您要建構端對端 MLOps 流程，需要整合資料工程與機器學習。Managed Airflow 提供
  [Orchestration Pipelines](https://docs.cloud.google.com/orchestration-pipelines.md.txt)，這是一種宣告式 YAML 架構，可讓資料科學家編排特徵工程（例如 Dataform 或 dbt 管線）與分散式 ML 處理（例如在 Managed Service for Apache Spark 上執行 PySpark），不必撰寫複雜的 Python DAG。

## 什麼是 ML 管線？

ML 管線是 MLOps 工作流程的可攜式且可擴充描述，由一系列稱為管線工作的步驟組成。每個工作都會執行工作流程中的特定步驟，以訓練及部署 ML 模型。

透過 ML 管線，您可以套用 MLOps 策略，自動化及監控 ML 實務中的可重複流程。例如，您可以重複使用管線定義，持續使用最新的正式環境資料重新訓練模型。如要進一步瞭解 Gemini Enterprise 中的 MLOps，請參閱 [Gemini Enterprise API 上的 MLOps](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/introduction-mlops.md.txt)。

## ML 管線的結構

ML 管線是容器化管線工作的有向無環圖 (DAG)，工作之間透過輸入輸出相依性相互連結。您可以為每個工作以 Python 撰寫，或使用預先建構的容器映像檔。

您可以使用 Kubeflow Pipelines SDK 或 TFX SDK 將管線定義為 DAG，將其編譯為用於中繼表示的 YAML，然後執行管線。根據預設，管線工作會平行執行。您可以連結工作，讓它們依序執行。
如要進一步瞭解管線工作，請參閱[管線工作](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/introduction.md.txt#pipeline-task)。
如要進一步瞭解定義、編譯及執行管線的工作流程，請參閱 [ML 管線的生命週期](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/introduction.md.txt#life-cycle)。

#### 點選此處查看範例，瞭解 ML 管線中工作之間的輸入輸出相依性。

假設有一個 ML 管線包含下列步驟：

- **準備資料**：準備或預先處理訓練資料。

  - 輸入（來自同一 ML 管線內的工作）：無。

  - 輸出：已準備或預先處理的訓練資料。

- **訓練模型**：使用準備好的訓練資料訓練模型。

  - 輸入：來自管線工作 **準備資料** 的已準備或預先處理的訓練資料。

  - 輸出：已訓練的模型。

- **評估模型**：評估已訓練的模型。

  輸入：來自管線工作 **訓練模型** 的已訓練模型。
- **部署**：部署已訓練的模型以進行預測。

  輸入：來自管線工作 **訓練模型** 的已訓練模型。

編譯 ML 管線時，您使用的管線 SDK（Kubeflow Pipelines 或 TFX）會分析這些工作之間的資料相依性，並建立下列工作流程 DAG：

- **準備資料** 不需要同一 ML 管線內其他工作的輸入。因此，它可以是 ML 管線的第一個步驟，或與其他工作同時執行。

- **訓練模型** 需要 **準備資料** 的輸入。因此，它會在 **準備資料** 之後執行。

- **評估**與**部署**都依賴已訓練的模型。因此，它們可以同時執行，但要在 **訓練模型** 之後執行。

執行 ML 管線時，Agent Platform Pipelines 會按照 DAG 中所述的順序執行這些工作。

## 管線工作與元件

[管線工作](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/introduction.md.txt#pipeline-task)是使用特定輸入將
[管線元件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/introduction.md.txt#pipeline-component)具現化而成的結果。定義 ML 管線時，您可以將一個管線工作的輸出傳送至 ML 工作流程中下一個管線工作的輸入，藉此連結多個工作以形成 DAG。您也可以將 ML 管線的輸入做為管線工作的輸入。

### 管線元件

管線元件是一組自成一體的程式碼，可執行 ML 工作流程的特定步驟，例如資料預先處理、模型訓練或模型部署。元件通常包含下列項目：

- **輸入**：元件可能有一個或多個輸入參數與構件。

- **輸出**：每個元件都有一個或多個輸出參數或構件。

- **邏輯**：這是元件的可執行程式碼。對於容器化元件，邏輯也包含元件執行環境（即容器映像檔）的定義。

元件是定義 ML 管線中工作的基礎。如要定義管線工作，您可以使用預先定義的 [Google Cloud Pipeline Components](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/components-introduction.md.txt)，也可以建立自己的自訂元件。

#### 預先定義的元件

如果您想在管線中使用 Gemini Enterprise API 的功能（例如 AutoML），請使用預先定義的 Google Cloud Pipeline Components。如要瞭解如何使用 Google Cloud Pipeline Components 定義管線，請參閱[建構管線](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/build-pipeline.md.txt)。

#### 自訂元件

您可以在 ML 管線中撰寫自己的自訂元件。如要進一步瞭解如何撰寫自訂元件，請參閱[建構自己的管線元件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/build-own-components)。

如要瞭解如何撰寫自訂 Kubeflow Pipelines 元件，請參閱 GitHub 上的 [「Pipelines with lightweight components based on Python functions」](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/pipelines/lightweight_functions_component_io_kfp.ipynb)教學筆記本。如要瞭解如何撰寫自訂 TFX 元件，請參閱 [TensorFlow Extended 正式環境教學課程](https://www.tensorflow.org/tfx/tutorials#tensorflow-in-production-tutorials)中的 [TFX Python 函式元件教學課程](https://www.tensorflow.org/tfx/tutorials/tfx/python_function_component)。

### 管線工作

管線工作是管線元件的具現化結果，會執行 ML 工作流程中的特定步驟。您可以使用 Python 或預先建構的容器映像檔撰寫 ML 管線工作。

在工作中，您可以運用 Gemini Enterprise Agent Platform 搭配 Kubernetes 提供的隨選運算功能，以可擴充的方式執行程式碼，也可以將工作負載委派給其他執行引擎，例如 BigQuery、Dataflow 或 Managed Service for Apache Spark。

## ML 管線的生命週期

從定義到執行與監控，ML 管線的生命週期包含下列高階階段：

1. **定義**：定義 ML 管線及其工作的流程也稱為建構管線。在這個階段，您需要執行下列步驟：

   1. **選擇 ML 架構**：Agent Platform Pipelines 支援使用 TFX 或 Kubeflow Pipelines 架構定義的 ML 管線。如要瞭解如何選擇建構管線的架構，請參閱
      [用來定義管線的介面](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/interfaces.md.txt#define)。

   2. **定義管線工作並設定管線**：如要進一步瞭解，請參閱
      [建構管線](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/build-pipeline.md.txt)。

2. **編譯**：在這個階段，您需要執行下列步驟：

   1. 將 ML 管線定義產生為編譯好的 YAML 檔案，做為中繼表示，您可以用它來執行 ML 管線。

   2. 選用：您可以將編譯好的 YAML 檔案上傳為

      至存放區，並重複使用它來建立 ML 管線執行。

3. **執行**：使用編譯好的 YAML 檔案或管線範本，建立 ML 管線的執行個體。管線定義的執行個體稱為[管線執行](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/introduction.md.txt#pipeline-run-definition)。

   您可以建立一次性的管線執行，也可以使用
   [排程器 API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/schedule-pipeline-run.md.txt)
   根據相同的 ML 管線定義建立週期性管線執行。您也可以複製現有的管線執行。如要瞭解如何選擇執行 ML 管線的介面，請參閱[用來執行管線的介面](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/interfaces#run)。如要進一步瞭解如何建立管線執行，請參閱[執行管線](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/run-pipeline.md.txt)。
4. **監控、視覺化及分析執行**：建立管線執行後，您可以執行下列操作來監控管線執行的效能、狀態與成本：

   - 設定管線失敗的電子郵件通知。如要進一步瞭解，請參閱[設定電子郵件通知](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/email-notifications.md.txt)。

   - 使用 Cloud Logging 建立記錄項目以監控事件。如要進一步瞭解，請參閱[查看管線工作記錄](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/logging.md.txt)。

   - 視覺化、分析及比較管線執行。如要進一步瞭解，請參閱
     [視覺化及分析管線結果](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/visualize-pipeline.md.txt)。

   - 使用 Cloud Billing 匯出至 BigQuery 來分析管線執行成本。如要進一步瞭解，請參閱[瞭解管線執行成本](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/understand-pipeline-cost-labels.md.txt)。

5. **選用：停止或刪除管線執行**：您可以無限期地保留管線執行。您可以選擇執行下列操作：

   - 停止管線執行。

   - 暫停或繼續管線執行排程。

   - 刪除現有的管線範本、管線執行或管線執行排程。

## 什麼是管線執行？

管線執行是 ML 管線定義的執行個體。每個管線執行都以專屬的執行名稱識別。使用 Agent Platform Pipelines 時，您可以透過下列方式建立 ML 管線執行：

- 使用管線的編譯 YAML 定義

- 使用範本庫中的管線範本

如要進一步瞭解如何建立管線執行，請參閱[執行管線](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/run-pipeline)。如要進一步瞭解如何使用管線範本建立管線執行，請參閱[建立、上傳及使用管線範本](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/create-pipeline-template)。

如要瞭解如何使用 Agent Platform ML Metadata 擷取及儲存管線執行中繼資料，請參閱[使用 Agent Platform ML Metadata 追蹤 ML 構件的譜系](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/introduction#track-lineage)。

如要瞭解如何使用管線執行，透過 Gemini Enterprise Agent Platform Experiments 對 ML 工作流程進行實驗，請參閱[將管線執行加入實驗](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/introduction#experiments)。

## 追蹤 ML 構件的譜系

管線執行包含數個構件與參數，包括管線中繼資料。如要瞭解 ML 系統效能或準確度的變化，您需要分析 ML 管線執行中 ML 構件的中繼資料與譜系。ML 構件的譜系包含促成其建立的所有因素，以及衍生構件的中繼資料與參照。

譜系圖可協助您分析上游根本原因與下游影響。每個管線執行都會產生一份譜系圖，顯示輸入至執行、在執行中具體化，以及從執行輸出的參數與構件。構成這份譜系圖的中繼資料會儲存在 Agent Platform ML Metadata 中。這些中繼資料也可以同步至 Knowledge Catalog。

- **使用 Agent Platform ML Metadata 追蹤管線構件譜系**

  使用 Agent Platform Pipelines 執行管線時，管線使用及產生的所有參數與構件中繼資料都會儲存在 Agent Platform ML Metadata 中。Agent Platform ML Metadata 是 TensorFlow 中 ML Metadata 程式庫的受管實作，支援註冊及寫入自訂中繼資料結構定義。在 Agent Platform Pipelines 中建立管線執行時，管線執行的中繼資料會儲存在您執行管線的專案與區域的預設中繼資料存放區中。
- **使用 Knowledge Catalog 追蹤管線構件譜系**

  [Knowledge Catalog](https://docs.cloud.google.com/dataplex/docs/introduction) 是全球性跨專案資料結構，與 Google Cloud 內的多個系統整合，例如 Agent Platform、BigQuery 與 Managed Service for Apache Airflow。


  在 Knowledge Catalog 中，您可以搜尋管線構件並查看其譜系圖。請注意，為避免構件衝突，Knowledge Catalog 中編目的任何資源都會以[完整名稱 (FQN)](https://docs.cloud.google.com/dataplex/docs/fully-qualified-names) 識別。

  [瞭解 Knowledge Catalog 的使用費用。](https://cloud.google.com/dataplex/pricing)

如要進一步瞭解如何使用 Agent Platform ML Metadata 與 Knowledge Catalog 追蹤 ML 構件的譜系，請參閱[追蹤管線構件的譜系](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/lineage)。

如要進一步瞭解如何視覺化、分析及比較管線執行，請參閱[視覺化及分析管線結果](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/visualize-pipeline.md.txt)。
如需 Google Cloud Pipeline Components 中定義的第一方構件類型清單，請參閱
[ML Metadata 構件類型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/artifact-types.md.txt)。

## 將管線執行加入實驗

Agent Platform Experiments 可讓您追蹤及分析各種模型架構、超參數與訓練環境，找出最適合 ML 使用情境的模型。建立 ML 管線執行後，您可以將其與實驗或實驗執行建立關聯。如此一來，您就能使用不同的變數組合進行實驗，例如超參數、訓練步驟數或疊代次數。

如要進一步瞭解如何使用 Agent Platform Experiments 對 ML 工作流程進行實驗，請參閱 [Agent Platform Experiments 簡介](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/intro-vertex-ai-experiments)。

## 後續步驟

- 瞭解[可用來定義及執行管線的介面（使用 Agent Platform Pipelines）](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/interfaces.md.txt)。

- 首先[瞭解如何使用 Kubeflow Pipelines SDK 定義管線](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/build-pipeline.md.txt)。

- [瞭解如何執行管線](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/run-pipeline.md.txt)。

- 瞭解[在 Gemini Enterprise Agent Platform 上實作自訂訓練 ML 模型的最佳做法](https://cloud.google.com/architecture/ml-on-gcp-best-practices#machine-learning-workflow-orchestration)。
