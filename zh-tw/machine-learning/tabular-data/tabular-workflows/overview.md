---
title: "表格工作流程總覽"
original_title: "Overview"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/tabular-workflows/overview"
lastmod: "2026-11-20T00:24:58+00:00"
---

表格工作流程是一組整合式、全代管且可擴充的管道，適用於以表格資料進行端到端機器學習。它運用 Google 的模型開發技術，並提供自訂選項以符合您的需求。

## 優點


- 全代管：您不必擔心更新、依附元件與衝突。
- 易於擴充：工作負載或資料集成長時，您不必重新設計基礎架構。
- 針對效能最佳化：系統會自動為工作流程的需求設定合適的硬體。
- 深度整合：與 Gemini Enterprise Agent Platform MLOps 套件中的產品相容，例如 Gemini Enterprise Agent Platform Pipelines 和 Vertex AI Experiments，讓您能在短時間內執行許多實驗。

<br />

## 技術總覽

每個工作流程都是 Gemini Enterprise Agent Platform Pipelines 的代管執行個體。


[Gemini Enterprise Agent Platform Pipelines](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/introduction.md.txt) 是執行 Kubeflow 管道的無伺服器服務。您可以使用管道來自動執行及監控機器學習與資料準備工作。管道中的每個步驟都會執行管道工作流程的一部分。例如，管道可以包含拆分資料、轉換資料類型及訓練模型的步驟。由於步驟是管道元件的執行個體，因此步驟具有輸入、輸出與容器映像檔。步驟輸入可以從管道的輸入設定，也可以取決於同一管道內其他步驟的輸出。這些依附關係將管道的工作流程定義為有向無環圖。

[![表格工作流程的有向無環圖](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/tabular-data/images/tabular-workflows.png)](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/tabular-data/images/tabular-workflows.png)

## 開始使用

在大多數情況下，請使用
[Google Cloud Pipeline Components SDK](https://pypi.org/project/google-cloud-pipeline-components/) 來定義及執行管道。以下範例程式碼說明了這個流程。請注意，程式碼的實際實作方式可能有所不同。

```bash
  // Define the pipeline and the parameters
  template_path, parameter_values = tabular_utils.get_automl_tabular_pipeline_and_parameters(
     ...
      optimization_objective=optimization_objective,
      data_source_bigquery_table_path=data_source_bigquery_table_path,
      target_column=target_column
     ...)
```

```bash
  // Run the pipeline
  job = pipeline_jobs.PipelineJob(..., template_path=template_path, parameter_values=parameter_values)
  job.run(...)
```

如需範例 Colab 與筆記本，請聯絡您的銷售代表，或填寫[請求表單](https://forms.gle/PGFzdf5gtZHfWTtw9)。

## 版本管理與維護

表格工作流程具備有效的版本管理系統，可在不中斷應用程式變更的情況下持續更新與改進。

每個工作流程都會隨著
[Google Cloud Pipeline Components SDK](https://pypi.org/project/google-cloud-pipeline-components/) 一起發布與更新。對任何工作流程的更新與修改，都會以該工作流程的新版本發布。每個工作流程的舊版本一律可透過較舊版本的 SDK 取得。如果 SDK 版本已固定，工作流程版本也會跟著固定。

## 可用的工作流程

Agent Platform 提供下列表格工作流程：

| **名稱** | **類型** | **可用性** |
|---|---|---|
| [特徵轉換引擎](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/tabular-workflows/overview.md.txt#feature-transform-engine) | 特徵工程 | 公開預覽版 |
| [端到端 AutoML](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/tabular-workflows/overview.md.txt#cr-e2e-automl) | 分類與迴歸 | 正式發布 |
| [預測](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/tabular-workflows/overview.md.txt#f-forecasting) | 預測 | 公開預覽版 |

如需更多資訊與範例筆記本，請聯絡您的銷售代表，或填寫[請求表單](https://forms.gle/PGFzdf5gtZHfWTtw9)。

## 特徵轉換引擎

> [!WARNING]
>
> **Preview**
>
>
> This feature is
>
> subject to the "Pre-GA Offerings Terms" in the General Service Terms section of the
> [Service Specific
> Terms](https://docs.cloud.google.com/terms/service-terms#1).
>
> Pre-GA features are available "as is" and might have limited support.
>
> For more information, see the
> [launch stage descriptions](https://cloud.google.com/products/#product-launch-stages).


特徵轉換引擎會執行特徵選取與特徵轉換。如果啟用了特徵選取，特徵轉換引擎會建立一組經過排序的重要特徵。如果啟用了特徵轉換，特徵轉換引擎會處理特徵，確保模型訓練與模型服務的輸入一致。特徵轉換引擎可以單獨使用，也可以搭配任何
[表格訓練工作流程](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/tabular-workflows/overview.md.txt)一起使用。它同時支援 TensorFlow 與非 TensorFlow 架構。

<br />

詳情請參閱[資料類型與轉換](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/datasets/data-types-tabular.md.txt)。

## 分類與迴歸表格工作流程

### 端到端 AutoML 表格工作流程


端到端 AutoML 表格工作流程是適用於分類與迴歸任務的完整 AutoML 管道。它類似於
[AutoML API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/classification-regression/overview.md.txt)，
但可讓您選擇要控制的部分與要自動化的部分。您不必控制*整個*管道，而是可以控制管道中的*每個步驟*。這些管道控制項包括：

- 資料拆分
- 特徵工程
- 架構搜尋
- 模型訓練
- 模型集成
- 模型蒸餾

<br />

#### 優點


- 支援**大型資料集**，大小可達數 TB、最多 1000 個資料欄。
- 可讓您**提高穩定性並縮短訓練時間**，方法是限制架構類型的搜尋範圍或略過架構搜尋。
- 可讓您**提高訓練速度**，方法是手動選取用於訓練與架構搜尋的硬體。
- 可讓您**縮小模型大小並改善延遲**，方法是使用蒸餾或變更集成大小。
- 每個 AutoML 元件都可以在功能強大的管道圖形介面中檢視，讓您查看轉換後的資料表、評估過的模型架構，以及更多詳細資訊。
- 每個 AutoML 元件都具備更高的彈性與透明度，例如可以自訂參數、硬體、查看處理狀態、記錄等。

<br />

#### 輸入與輸出

- 以 Cloud Storage 中的 BigQuery 資料表或 CSV 檔案作為輸入。
- 以 Agent Platform 模型作為輸出。
- 中繼輸出包括資料集統計資料與資料集拆分。

詳情請參閱[端到端 AutoML 表格工作流程](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/tabular-workflows/e2e-automl.md.txt)。

## 預測表格工作流程

### 預測表格工作流程

> [!WARNING]
>
> **Preview**
>
>
> This feature is
>
> subject to the "Pre-GA Offerings Terms" in the General Service Terms section of the
> [Service Specific
> Terms](https://docs.cloud.google.com/terms/service-terms#1).
>
> Pre-GA features are available "as is" and might have limited support.
>
> For more information, see the
> [launch stage descriptions](https://cloud.google.com/products/#product-launch-stages).


預測表格工作流程是適用於預測任務的完整管道。它類似於
[AutoML API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting/overview.md.txt)，
但可讓您選擇要控制的部分與要自動化的部分。您不必控制*整個*管道，而是可以控制管道中的*每個步驟*。這些管道控制項包括：

- 資料拆分
- 特徵工程
- 架構搜尋
- 模型訓練
- 模型集成

<br />

#### 優點


- 支援**大型資料集**，大小可達 1TB、最多 200 個資料欄。
- 可讓您**提高穩定性並縮短訓練時間**，方法是限制架構類型的搜尋範圍或略過架構搜尋。
- 可讓您**提高訓練速度**，方法是手動選取用於訓練與架構搜尋的硬體。
- 可讓您**縮小模型大小並改善延遲**，方法是變更集成大小。
- 每個元件都可以在功能強大的管道圖形介面中檢視，讓您查看轉換後的資料表、評估過的模型架構，以及更多詳細資訊。
- 每個元件都具備更高的彈性與透明度，例如可以自訂參數、硬體、查看處理狀態、記錄等。

<br />

#### 輸入與輸出

- 以 Cloud Storage 中的 BigQuery 資料表或 CSV 檔案作為輸入。
- 以 Agent Platform 模型作為輸出。
- 中繼輸出包括資料集統計資料與資料集拆分。

詳情請參閱[預測表格工作流程](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/tabular-workflows/forecasting.md.txt)。

## 後續步驟

- 瞭解[端到端 AutoML 表格工作流程](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/tabular-workflows/e2e-automl.md.txt)。
- 瞭解[預測表格工作流程](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/tabular-workflows/forecasting.md.txt)。
- 瞭解[表格工作流程的定價](https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing#tabular-data)。
