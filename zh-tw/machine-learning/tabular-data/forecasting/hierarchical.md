---
title: "階層式預測"
original_title: "Hierarchical forecasting"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting/hierarchical"
lastmod: "2026-11-20T00:25:24+00:00"
---

> [!NOTE]
> 如要查看如何使用 AutoML 建立階層式預測模型並執行批次預測的範例，請在下列其中一個環境中執行「AutoML training hierarchical forecasting for batch prediction」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)在 Colab 中開啟](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/automl/sdk_automl_forecasting_hierarchical_batch.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)在 Colab Enterprise 中開啟](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fautoml%2Fsdk_automl_forecasting_hierarchical_batch.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)在 Agent Platform Workbench 中開啟](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/vertex-ai-samples/main/notebooks/official/automl/sdk_automl_forecasting_hierarchical_batch.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/automl/sdk_automl_forecasting_hierarchical_batch.ipynb)

本頁說明階層式預測、其目標，並展示可用來降低預測模型偏差的訓練策略。

如需瞭解使用 API 訓練預測模型時設定階層式預測的詳細操作說明，請參閱[訓練預測模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting/train-model.md.txt#api)。

## 什麼是階層式預測

時間序列通常以巢狀階層結構組織。舉例來說，零售商的全部產品庫存可以劃分為多個產品類別，而這些類別又可以再細分為個別產品。在預測未來銷售量時，某個類別中各產品的預測值加總後，必須等於該類別本身的預測值，依此類推，逐層向上加總。

![產品與類別的階層結構。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting/images/hierarchy.svg)

同樣地，單一時間序列的時間維度也可以呈現階層結構。舉例來說，個別產品按日預測的銷售量，加總後必須等於該產品按週預測的銷售量。下圖以矩陣呈現這種群組與時間階層：

![時間序列矩陣。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting/images/matrix.svg)

階層式預測有三個目標：

- **降低整體偏差**，以改善所有時間序列（總銷售量）的指標。
- **降低時間偏差**，以改善預測範圍（季度銷售量）的指標。
- **降低群組層級偏差**，以改善一組時間序列（商品銷售量）的指標。

在 Gemini Enterprise Agent Platform 中，階層式預測會納入時間序列的階層結構，方法是加入額外的彙總推論損失項。

    Hierarchical loss = (1 x loss) +
                        (temporal total weight x temporal total loss) +
                        (group total weight x group total loss) +
                        (group temporal total weight x group temporal total loss)

舉例來說，如果階層式群組是「category」，則「category」層級的推論就是該類別中所有「products」的推論總和。如果模型的目標是平均絕對誤差（MAE），損失會同時包含「product」層級與「category」層級推論的 MAE。這有助於改善不同階層層級預測的一致性，在某些情況下，甚至可以改善最低層級的指標。

## 設定模型訓練的階層式彙總

訓練預測模型時，請在 [Agent Platform SDK](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries.md.txt) 中設定 [`AutoMLForecastingTrainingJob`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.AutoMLForecastingTrainingJob.md.txt)，或[在 Agent Platform API 中設定 `hierarchyConfig`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting/train-model.md.txt#api)，藉此設定階層式彙總。

`AutoMLForecastingTrainingJob` 與 `hierarchyConfig` 的可用參數包括：

- `group_columns`
- `group_total_weight`
- `temporal_total_weight`
- `group_temporal_total_weight`

這些參數可讓您以不同的組合方式設定群組與時間彙總損失，也可以指派權重，提高彙總損失相對於個別損失的優先順序。舉例來說，如果權重為 `2.0`，其權重就是個別損失的兩倍。

### `group_columns`

訓練輸入資料表中的欄位名稱，用於識別階層層級的分組。這些欄位必須是 `time_series_attribute_columns`。如果您未設定群組欄位，所有時間序列都會被視為同一個群組的一部分，並彙總所有時間序列。

### `group_total_weight`

群組彙總損失相對於個別損失的權重。若設為 `0.0` 或未設定，則會停用。

### `temporal_total_weight`

時間彙總損失相對於個別損失的權重。若設為 `0.0` 或未設定，則會停用。

### `group_temporal_total_weight`

總（群組 x 時間）彙總損失相對於個別損失的權重。若設為 `0.0` 或未設定，則會停用。如果您未設定群組欄位，所有時間序列都會被視為同一個群組的一部分，並彙總所有時間序列。

## 降低偏差的策略

先從一種彙總類型（群組或時間）開始，權重設為 `10.0`，再依據結果將該值減半或加倍。

### 降低整體偏差

在細粒度的預測中（例如將庫存分配到各門市時，使用產品 x 門市 x 日期層級的加權絕對百分比誤差（WAPE）作為預測指標），預測值在彙總層級往往低估。為了彌補這種整體偏差，請嘗試下列做法：

- 將 `group_total_weight` 設為 `10.0`。
- 不要設定 `group_columns`。
- 其他權重也不要設定。

這麼做會彙總所有時間序列，並降低整體偏差。

### 降低時間偏差

在長期規劃中，預測可能以產品 x 區域 x 週的層級進行，但相關指標可能是以季度總量來衡量。為了彌補這種時間偏差，請嘗試下列做法：

- 將 `temporal_total_weight` 設為 `10.0`。
- 不要設定 `group_columns`。
- 其他權重也不要設定。

這麼做會彙總某個時間序列預測範圍內的所有日期，並降低時間偏差。

### 降低群組層級偏差

對於補貨流程中多用途的預測，產品 x 門市 x 日期或週層級的細粒度預測，可能需要彙總到產品 x 配銷中心 x 日期層級（用於配銷）或產品類別 x 日期層級（用於物料訂單）。做法如下：

- 將 `group_total_weight` 設為 `10.0`。
- 設定 `group_columns`，例如 \["region"\] 或 \["region", "category"\]。設定多個群組欄位時，會使用這些欄位的組合值來定義群組。為獲得最佳結果，請使用不同組合值不超過 100 個的群組欄位。
- 其他權重不要設定。

這麼做會彙總同一群組中所有時間序列在同一日期的資料，並降低群組層級的偏差。

## 限制

- 僅支援一層時間序列彙總。如果您指定多個分組欄位，例如「product, store」，只有當時間序列同時具有相同的「product」與「store」值時，才屬於同一群組。
- 建議使用的群組不超過 100 個。

## 後續步驟

- [評估您的模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting/evaluate-model.md.txt).
