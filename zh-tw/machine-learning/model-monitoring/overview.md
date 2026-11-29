---
title: "Model Monitoring 總覽"
original_title: "Overview"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-monitoring/overview"
lastmod: "2026-11-20T00:25:38+00:00"
---

本頁提供 Model Monitoring 的總覽。

## 監控總覽

Model Monitoring 可讓您依需求或定期排程執行監控工作，以追蹤表格模型的品質。如果您已設定快訊，當指標超過指定閾值時，Model Monitoring 會通知您。

例如，假設您有一個預測顧客終身價值的模型。隨著顧客習慣改變，預測顧客消費的因素也會改變。因此，您先前用來訓練模型的特徵與特徵值，可能不再適用於目前的推論。資料的這種偏差稱為漂移。

當偏差超過指定閾值時，Model Monitoring 可以追蹤並發出快訊。接著，您可以重新評估或重新訓練模型，以確保模型如預期運作。

例如，Model Monitoring 可以提供如下圖所示的視覺化呈現，該圖疊加了來自兩個資料集的兩張圖表。透過這種視覺化呈現，您可以快速比較並看出兩組資料之間的偏差。

![基準資料集與目標資料集的數值分佈範例。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/model-monitoring/images/drift-sample.png)

## Model Monitoring 版本

Model Monitoring 提供兩種方案：v2 與 v1。

Model Monitoring v2 處於[預覽階段](https://docs.cloud.google.com/products#product-launch-stages)，是最新方案，可將所有監控工作與模型版本建立關聯。相較之下，Model Monitoring v1 已正式發布，並以 Gemini Enterprise Agent Platform 端點為設定對象。

如果您需要正式發布等級的支援，且想監控部署在 Agent Platform 端點上的模型，請使用 Model Monitoring v1。對於所有其他使用情境，請使用 Model Monitoring v2，它具備 Model Monitoring v1 的所有功能，甚至更多。如需進一步瞭解，請參閱各版本的總覽：

- [Model Monitoring v2 總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-monitoring/overview.md.txt#v2)
- [Model Monitoring v1 總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-monitoring/overview.md.txt#v1)

對於現有的 Model Monitoring v1 使用者，Model Monitoring v1 會維持現狀，您不需要遷移至 Model Monitoring v2。如果您想遷移，可以同時使用兩個版本，直到完全遷移至 Model Monitoring v2 為止，以避免轉換期間出現監控缺口。

## Model Monitoring v2 總覽

> [!WARNING]
>
> **Preview**
>
>
> This product or feature is
>
> subject to the "Pre-GA Offerings Terms" in the General Service Terms section
> of the [Service Specific
> Terms](https://docs.cloud.google.com/terms/service-terms#1).
>
> Pre-GA products and features are available "as is" and might have limited support.
>
> For more information, see the
> [launch stage descriptions](https://cloud.google.com/products/#product-launch-stages).

設定模型監控器並執行監控工作後，Model Monitoring v2 可讓您隨時間追蹤指標。您可以執行隨選監控工作或設定排程執行。透過排程執行，Model Monitoring 會根據您定義的排程自動執行監控工作。

### 監控目標

您要監控的指標與閾值會對應至「監控目標」。針對每個模型版本，您可以指定一或多個監控目標。下表詳細說明每個目標：

| 目標 | 說明 | 特徵資料類型 | 支援的指標 |
|---|---|---|---|
| 輸入特徵資料漂移 | 衡量輸入特徵值分佈與基準資料分佈相比的情況。 | **類別型**：布林值、字串、類別 | - L-Infinity - Jensen Shannon Divergence |
| 輸入特徵資料漂移 | 衡量輸入特徵值分佈與基準資料分佈相比的情況。 | **數值型**：浮點數、整數 | Jensen Shannon Divergence |
| 輸出推論資料漂移 | 衡量模型推論資料分佈與基準資料分佈相比的情況。 | **類別型**：布林值、字串、類別 | - L-Infinity - Jensen Shannon Divergence |
| 輸出推論資料漂移 | 衡量模型推論資料分佈與基準資料分佈相比的情況。 | **數值型**：浮點數、整數 | Jensen Shannon Divergence |
| 特徵歸因 | 衡量特徵對模型推論的貢獻變化與基準相比的情況。例如，您可以追蹤某個高度重要的特徵是否突然變得不那麼重要。 | 所有資料類型 | SHAP value (SHapley Additive exPlanations) |

#### 輸入特徵與輸出推論漂移

模型部署至實際運作環境後，輸入資料可能會偏離用來訓練模型的資料，或者實際運作環境中的特徵資料分佈可能會隨時間大幅變化。Model Monitoring v2 可以監控實際運作資料分佈相較於訓練資料的變化，或追蹤實際運作資料分佈隨時間的演變。

同樣地，對於推論資料，Model Monitoring v2 可以監控預測結果分佈相較於訓練資料或實際運作資料分佈隨時間的變化。

#### 特徵歸因

特徵歸因表示模型中每個特徵對每個給定執行個體的推論貢獻了多少。歸因分數與特徵對模型推論的貢獻成正比。歸因分數通常帶有正負號，表示某個特徵有助於將推論推高或推低。所有特徵的歸因加總必須等於模型的推論分數。

透過監控特徵歸因，Model Monitoring v2 會追蹤某個特徵對模型推論的貢獻隨時間的變化。關鍵特徵的歸因分數發生變化，往往表示該特徵已發生改變，可能影響模型推論的準確度。

如需進一步瞭解特徵歸因與指標，請參閱[以特徵為基礎的說明](https://docs.cloud.google.com/vertex-ai/docs/explainable-ai/overview#feature-attribution-methods)與[抽樣 Shapley 方法](https://docs.cloud.google.com/vertex-ai/docs/explainable-ai/overview.md.txt#sampled-shapley)。

### 如何設定 Model Monitoring v2

您必須先在 Model Registry 中註冊模型。如果您是在 Agent Platform 之外提供模型服務，就不需要上傳模型構件。接著建立模型監控器，將其與模型版本建立關聯，並定義模型結構描述。對於某些模型（例如 AutoML 模型），系統會為您提供結構描述。

在模型監控器中，您可以選擇性地指定預設設定，例如監控目標、訓練資料集、監控輸出位置與通知設定。如需進一步瞭解，請參閱[設定模型監控](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-monitoring/set-up-model-monitoring)。

建立模型監控器後，您可以隨選執行監控工作，或排程定期工作以進行持續監控。執行工作時，Model Monitoring 會使用模型監控器中設定的預設設定，除非您提供不同的監控設定。例如，如果您提供不同的監控目標或不同的比較資料集，Model Monitoring 會改用工作的設定，而非模型監控器的預設設定。如需進一步瞭解，請參閱[執行監控工作](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-monitoring/run-monitoring-job.md.txt)。

### 定價

在[預覽階段](https://docs.cloud.google.com/products#product-launch-stages)期間，您不需要為 Model Monitoring v2 付費。您仍須為其他服務的使用量付費，例如 Cloud Storage、BigQuery、Agent Platform 批次推論、Agent Platform Explainable AI 與 Cloud Logging。

### 筆記本教學課程

下列教學課程示範如何使用 Agent Platform Python SDK 為模型設定 Model Monitoring v2。

#### Model Monitoring v2：自訂模型批次推論工作

> [!NOTE]
> 如需瞭解詳情，請在下列其中一個環境中執行「Model Monitoring for Custom Model Batch Prediction Job」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)Open in Colab](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/model_monitoring_v2/model_monitoring_for_custom_model_batch_prediction_job.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)Open in Colab Enterprise](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fmodel_monitoring_v2%2Fmodel_monitoring_for_custom_model_batch_prediction_job.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)Open in Agent Platform Workbench](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/vertex-ai-samples/main/notebooks/official/model_monitoring_v2/model_monitoring_for_custom_model_batch_prediction_job.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)View on GitHub](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/model_monitoring_v2/model_monitoring_for_custom_model_batch_prediction_job.ipynb)

#### Model Monitoring v2：自訂模型線上推論

> [!NOTE]
> 如需瞭解詳情，請在下列其中一個環境中執行「Model Monitoring for custom model online prediction」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)Open in Colab](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/model_monitoring_v2/model_monitoring_for_custom_model_online_prediction.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)Open in Colab Enterprise](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fmodel_monitoring_v2%2Fmodel_monitoring_for_custom_model_online_prediction.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)Open in Agent Platform Workbench](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/vertex-ai-samples/main/notebooks/official/model_monitoring_v2/model_monitoring_for_custom_model_online_prediction.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)View on GitHub](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/model_monitoring_v2/model_monitoring_for_custom_model_online_prediction.ipynb)

#### Model Monitoring v2：Gemini Enterprise Agent Platform 以外的模型

> [!NOTE]
> 如需瞭解詳情，請在下列其中一個環境中執行「Model Monitoring for Models Outside 」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)Open in Colab](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/model_monitoring_v2/model_monitoring_for_model_outside_vertex.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)Open in Colab Enterprise](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fmodel_monitoring_v2%2Fmodel_monitoring_for_model_outside_vertex.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)Open in Agent Platform Workbench](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/vertex-ai-samples/main/notebooks/official/model_monitoring_v2/model_monitoring_for_model_outside_vertex.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)View on GitHub](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/model_monitoring_v2/model_monitoring_for_model_outside_vertex.ipynb)

## Model Monitoring v1 總覽

為協助您維持模型的效能，Model Monitoring v1 會監控模型推論輸入資料的特徵「偏斜」與「漂移」：

- 「訓練—服務偏斜」是指實際運作環境中的特徵資料分佈偏離用來訓練模型的特徵資料分佈。如果有原始訓練資料，您可以啟用偏斜偵測來監控模型的訓練—服務偏斜。

- 「推論漂移」是指實際運作環境中的特徵資料分佈隨時間發生顯著變化。如果沒有原始訓練資料，您可以啟用漂移偵測來監控輸入資料隨時間的變化。

您可以同時啟用偏斜與漂移偵測。

Model Monitoring v1 支援「類別型」與「數值型」特徵的特徵偏斜與漂移偵測：

- 「類別型」特徵是指可能值數量有限的資料，通常依定性屬性分組。例如產品類型、國家或顧客類型等類別。

- 「數值型」特徵是指可以是任何數值的資料。例如體重與身高。

一旦模型特徵的偏斜或漂移超過您設定的快訊閾值，Model Monitoring v1 就會向您傳送電子郵件快訊。您也可以查看每個特徵隨時間的分佈，以評估是否需要重新訓練模型。

### 計算漂移

為了偵測 v1 的漂移，Model Monitoring 會使用 [TensorFlow Data Validation (TFDV)](https://github.com/tensorflow/data-validation/blob/master/g3doc/anomalies.md) 來計算分佈與「距離分數」。

1. 計算「基準」統計分佈：

   - 對於偏斜偵測，基準是訓練資料中特徵值的統計分佈。

   - 對於漂移偵測，基準是過去在實際運作環境中出現的特徵值的統計分佈。

   類別型與數值型特徵的分佈計算方式如下：
   - 對於類別型特徵，計算出的分佈是該特徵每個可能值的執行個體數量或百分比。

   - 對於數值型特徵，Model Monitoring 會將可能的特徵值範圍劃分為等距區間，並計算每個區間內的特徵值數量或百分比。

   基準是在您[建立 Model Monitoring 工作](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-monitoring/using-model-monitoring)時計算的，只有在您更新工作的訓練資料集時才會重新計算。
2. 計算最近在實際運作環境中出現的特徵值的統計分佈。

3. 透過計算「距離分數」，將最近在實際運作環境中出現的特徵值分佈與基準分佈進行比較：

   - 對於類別型特徵，距離分數是使用 [L-infinity 距離](https://en.wikipedia.org/wiki/Chebyshev_distance)計算。

   - 對於數值型特徵，距離分數是使用 [Jensen-Shannon 散度](https://en.wikipedia.org/wiki/Jensen%E2%80%93Shannon_divergence)計算。

4. 當兩個統計分佈之間的距離分數超過您指定的閾值時，Model Monitoring 會將此異常識別為偏斜或漂移。

下列範例顯示類別型特徵的基準分佈與最新分佈之間的偏斜或漂移：

### 基準分佈

![基準資料集的特徵分佈範例。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/model-monitoring/images/categorical_baseline_stats.png)

### 最新分佈

![最新資料集的特徵分佈範例。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/model-monitoring/images/categorical_current_stats.png)

下列範例顯示數值型特徵的基準分佈與最新分佈之間的偏斜或漂移：

### 基準分佈

![基準資料集的特徵分佈範例。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/model-monitoring/images/example_histogram.png)

### 最新分佈

![最新資料集的特徵分佈範例。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/model-monitoring/images/current_dataset_histogram.png)

### 使用 Model Monitoring 時的考量事項

- 為了節省成本，您可以設定「推論請求取樣率」，以監控模型實際運作輸入的子集。

- 您可以設定頻率，決定多久監控一次已部署模型最近記錄的輸入是否有偏斜或漂移。監控頻率決定了每次監控執行所分析的記錄資料時間範圍，也就是監控視窗大小。

- 您可以為每個要監控的特徵指定快訊閾值。當輸入特徵分佈與其對應基準之間的統計距離超過指定閾值時，系統會記錄快訊。根據預設，系統會監控每個類別型與數值型特徵，閾值為 0.3。

- 線上推論端點可以代管多個模型。當您在端點上啟用偏斜或漂移偵測時，下列設定參數會在該端點代管的所有模型之間共用：

  - 偵測類型
  - 監控頻率
  - 受監控的輸入請求比例

  至於其他[設定參數](https://docs.cloud.google.com/sdk/gcloud/reference/ai/model-monitoring-jobs/create.md.txt)，您可以為每個模型設定不同的值。

## 接下來

- [開始使用 Model Monitoring v2](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-monitoring/set-up-model-monitoring.md.txt)
- [提供結構描述給 Model Monitoring v1](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-monitoring/schemas.md.txt)
