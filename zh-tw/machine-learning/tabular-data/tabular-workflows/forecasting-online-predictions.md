---
title: "使用預測表格工作流程取得線上推論"
original_title: "Forecasting Online Predictions"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/tabular-workflows/forecasting-online-predictions"
lastmod: "2026-11-20T00:25:24+00:00"
---

Gemini Enterprise Agent Platform 提供兩種使用已訓練預測模型來推算未來值的方式：線上推論與批次推論。

線上推論是同步請求。當您因應應用程式輸入而提出請求，或在其他需要及時推論的情況下，請使用線上推論。

批次推論請求是非同步請求。當您不需要立即回應，且想以單一請求處理累積的資料時，請使用批次推論。

本頁說明如何使用線上推論來推算未來值。如要瞭解如何使用批次推論來推算值，請參閱
[取得預測模型的批次推論](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/tabular-workflows/forecasting-batch-predictions.md.txt)。

您必須先將模型部署至端點，才能用於推論。端點是一組實體資源。

您可以請求說明，而非推論。說明的局部特徵重要性值會告訴您每個特徵對推論結果的貢獻程度。概念總覽請參閱
[預測的特徵歸因](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting-explanations.md.txt)。

如要瞭解線上推論的定價，請參閱
[表格工作流程的定價](https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing#prediction-prices)。

## 開始之前

在提出線上推論請求之前，請先
[訓練](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/tabular-workflows/forecasting-train.md.txt)模型。

## 建立或選取端點

使用函式
[`aiplatform.Endpoint.create()`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.Endpoint.md.txt#google_cloud_aiplatform_Endpoint_create)
來建立端點。如果您已有端點，請使用函式
[`aiplatform.Endpoint()`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.Endpoint.md.txt)
來選取端點。

以下程式碼提供了一個範例：

```python
# Import required modules
from google.cloud import aiplatform
from google.cloud.aiplatform import models

PROJECT_ID = "PROJECT_ID"
REGION = "REGION"

# Initialize the Vertex SDK for Python for your project.
aiplatform.init(project=PROJECT_ID, location=REGION)
endpoint = aiplatform.Endpoint.create(display_name='ENDPOINT_NAME')
```

請替換下列項目：

- <var translate="no">PROJECT_ID</var>：您的專案 ID。
- <var translate="no">REGION</var>：您使用 Gemini Enterprise Agent Platform 的區域。
- <var translate="no">ENDPOINT_NAME</var>：端點的顯示名稱。

## 選取已訓練的模型

使用函式
[`aiplatform.Model()`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.Model.md.txt)
來選取已訓練的模型：

```python
# Create reference to the model trained ahead of time.
model_obj = models.Model("TRAINED_MODEL_PATH")
```

請替換下列項目：

- <var translate="no">TRAINED_MODEL_PATH</var>：例如 `projects/PROJECT_ID/locations/REGION/models/[TRAINED_MODEL_ID]`

## 將模型部署至端點

使用函式
[`deploy()`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.Endpoint.md.txt#google_cloud_aiplatform_Endpoint_deploy)
將模型部署至端點。以下程式碼提供了一個範例：

```python
deployed_model = endpoint.deploy(
    model_obj,
    machine_type='MACHINE_TYPE',
    traffic_percentage=100,
    min_replica_count='MIN_REPLICA_COUNT',
    max_replica_count='MAX_REPLICA_COUNT',
    sync=True,
    deployed_model_display_name='DEPLOYED_MODEL_NAME',
)
```

請替換下列項目：

- <var translate="no">MACHINE_TYPE</var>：例如 `n1-standard-8`。[進一步瞭解機器類型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/configure-compute.md.txt)。
- <var translate="no">MIN_REPLICA_COUNT</var>：此部署的節點數量下限。您可以視推論負載的需求增加或減少節點數量，最多不超過節點數量上限，且絕不少於此數量。此值必須大於或等於 1。如果您未設定 `min_replica_count` 變數，預設值為 `1`。
- <var translate="no">MAX_REPLICA_COUNT</var>：此部署的節點數量上限。您可以視推論負載的需求增加或減少節點數量，最多不超過此數量，且絕不少於節點數量下限。如果您未設定 `max_replica_count` 變數，節點數量上限會設為 `min_replica_count` 的值。
- <var translate="no">DEPLOYED_MODEL_NAME</var>：`DeployedModel` 的名稱。您也可以將 `Model` 的顯示名稱用於 `DeployedModel`。

模型部署大約需要十分鐘。

## 取得線上推論

如要取得推論，請使用函式
[`predict()`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.Endpoint.md.txt#google_cloud_aiplatform_Endpoint_predict)
並提供一或多個輸入執行個體。以下程式碼顯示了一個範例：

```python
predictions = endpoint.predict(instances=[{...}, {...}])
```

每個輸入執行個體都是一個 Python 字典，其結構與模型訓練時使用的結構相同。它必須包含一個對應於時間資料欄的*預測時可用*鍵值對，以及一個含有目標推論資料欄歷史值的*預測時不可用*鍵值對。Gemini Enterprise Agent Platform 預期每個輸入執行個體屬於單一時間序列。執行個體中鍵值對的順序並不重要。

輸入執行個體受到下列限制：

- *預測時可用*鍵值對的資料點數量必須全部相同。
- *預測時不可用*鍵值對的資料點數量必須全部相同。
- *預測時可用*鍵值對的資料點數量必須至少與*預測時不可用*鍵值對的資料點數量相同。

如要進一步瞭解預測中使用的資料欄類型，請參閱
[特徵類型與預測時可用性](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting-parameters.md.txt#feature-type)。

以下程式碼示範了一組兩個輸入執行個體。`Category` 資料欄含有屬性資料。`Timestamp` 資料欄含有預測時可用的資料。其中三個點是*上下文*資料，兩個點是*範圍*資料。`Sales` 資料欄含有預測時不可用的資料，三個點全部都是*上下文*資料。如要瞭解預測中如何使用上下文與範圍，請參閱
[預測範圍、上下文視窗與預測視窗](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting-parameters.md.txt#forecast-window)。

    instances=[
      {
        # Attribute
        "Category": "Electronics",
        # Available at forecast: three days of context, two days of horizon
        "Timestamp": ['2023-08-03', '2023-08-04', '2023-08-05', '2023-08-06', '2023-08-07'],
        # Unavailable at forecast: three days of context
        "Sales": [490.50, 325.25, 647.00],
      },
      {
        # Attribute
        "Category": "Food",
        # Available at forecast: three days of context, two days of horizon
        "Timestamp": ['2023-08-03', '2023-08-04', '2023-08-05', '2023-08-06', '2023-08-07'],
        # Unavailable at forecast: three days of context
        "Sales": [190.50, 395.25, 47.00],
      }
    ])

對於每個執行個體，Gemini Enterprise Agent Platform 會針對 `Sales` 回應兩項推論，分別對應兩個*範圍*時間戳記（「2023-08-06」與「2023-08-07」）。

為獲得最佳效能，每個輸入執行個體中的*上下文*資料點數量與*範圍*資料點數量，必須與模型訓練時使用的上下文與範圍長度相符。如果不相符，Gemini Enterprise Agent Platform 會對執行個體進行填補或截斷，以符合模型的規模。

如果輸入執行個體中的*上下文*資料點數量少於或多於模型訓練時使用的*上下文*資料點數量，請確保此數量的點在所有
*預測時可用*鍵值對與所有
*預測時不可用*鍵值對之間保持一致。

例如，假設有一個模型以四天*上下文*資料與兩天*範圍*資料進行訓練。您可以只用三天*上下文*資料提出推論請求。在這種情況下，*預測時不可用*鍵值對含有三個值。*預測時可用*鍵值對必須含有五個值。

## 線上推論的輸出

Gemini Enterprise Agent Platform 會在 `value` 欄位中提供線上推論輸出：

    {
      'value': [...]
    }

推論回應的長度取決於模型訓練時使用的範圍，以及輸入執行個體的範圍。推論回應的長度是這兩個值中較小者。

請參考下列範例：

- 您以 `context` = `15` 與 `horizon` = `50` 訓練模型。您的輸入執行個體的 `context` = `15`、`horizon` = `20`。推論回應的長度為 `20`。
- 您以 `context` = `15` 與 `horizon` = `50` 訓練模型。您的輸入執行個體的 `context` = `15`、`horizon` = `100`。推論回應的長度為 `50`。

### TFT 模型的線上推論輸出

對於以
[時序融合轉換器 (Temporal Fusion Transformer, TFT)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting-parameters.md.txt#training-methods)
訓練的模型，Gemini Enterprise Agent Platform 除了在 `value` 欄位中提供推論外，還會提供 TFT 可解釋性 `tft_feature_importance`：

    {
      "tft_feature_importance": {
        "attribute_weights": [...],
        "attribute_columns": [...],
        "context_columns": [...],
        "context_weights": [...],
        "horizon_weights": [...],
        "horizon_columns": [...]
      },
      "value": [...]
    }

- `attribute_columns`：屬於[時間不變](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting-parameters.md.txt#feature-type)的預測特徵。
- `attribute_weights`：與每個 `attribute_columns` 相關聯的權重。
- `context_columns`：其[上下文視窗](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting-parameters.md.txt#forecast-window)值可作為 TFT 長短期記憶 (LSTM) 編碼器輸入的預測特徵。
- `context_weights`：與每個 `context_columns` 相關聯的特徵重要性權重（針對預測的執行個體）。
- `horizon_columns`：其[預測範圍](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting-parameters.md.txt#forecast-window)值可作為 TFT 長短期記憶 (LSTM) 解碼器輸入的預測特徵。
- `horizon_weights`：與每個 `horizon_columns` 相關聯的特徵重要性權重（針對預測的執行個體）。

### 針對分位數損失最佳化的模型之線上推論輸出

對於針對
[分位數損失](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting-parameters.md.txt#optimization-objectives)
最佳化的模型，Gemini Enterprise Agent Platform 會提供下列線上推論輸出：

    {
      "value": [...],
      "quantile_values": [...],
      "quantile_predictions": [...]
    }

- `value`：如果您的分位數集合包含中位數，`value` 是中位數的推論值。否則，`value` 是集合中最低的分位數的推論值。例如，如果您的分位數集合是 `[0.1, 0.5, 0.9]`，`value` 是分位數 `0.5` 的推論。如果您的分位數集合是 `[0.1, 0.9]`，`value` 是分位數 `0.1` 的推論。
- `quantile_values`：分位數的值，於模型訓練期間設定。
- `quantile_predictions`：與 quantile_values 相關聯的推論值。

例如，假設有一個模型，其目標資料欄是銷售值。分位數定義為 `[0.1, 0.5, 0.9]`。Gemini Enterprise Agent Platform 會傳回下列分位數推論：`[4484, 5615, 6853]`。在此，分位數集合包含中位數，因此 `value` 是分位數 `0.5` 的推論（`5615`）。您可以將分位數推論解讀如下：

- `P(sales value < 4484)` = 10%
- `P(sales value < 5615)` = 50%
- `P(sales value < 6853)` = 90%

### 具備機率推論的模型之線上推論輸出

如果您的模型使用機率推論，`value` 欄位會包含最佳化目標的最小化值。例如，如果您的最佳化目標是 `minimize-rmse`，`value` 欄位會包含平均值。如果是 `minimize-mae`，`value` 欄位會包含中位數值。

如果您的模型使用附帶分位數的機率推論，Gemini Enterprise Agent Platform 除了提供最佳化目標的最小化值外，還會提供分位數值與推論。分位數值於模型訓練期間設定。分位數推論是與分位數值相關聯的推論值。

## 取得線上說明

如要取得說明，請使用函式
[`explain()`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.Endpoint.md.txt#google_cloud_aiplatform_Endpoint_explain)
並提供一或多個輸入執行個體。以下程式碼顯示了一個範例：

```python
explanations = endpoint.explain(instances=[{...}, {...}])
```

輸入執行個體的格式對於線上推論與線上說明是相同的。詳情請參閱[取得線上推論](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/tabular-workflows/forecasting-online-predictions.md.txt#get-inferences)。

如需特徵歸因的概念總覽，請參閱
[預測的特徵歸因](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting-explanations.md.txt)。

## 線上說明的輸出

以下程式碼示範如何輸出說明結果：

```python
# Import required modules
import json
from google.protobuf import json_format

def explanation_to_dict(explanation):
  """Converts the explanation proto to a human-friendly json."""
  return json.loads(json_format.MessageToJson(explanation._pb))

for response in explanations.explanations:
  print(explanation_to_dict(response))
```

說明結果具有下列格式：

    {
      "attributions": [
        {
          "baselineOutputValue": 1.4194682836532593,
          "instanceOutputValue": 2.152980089187622,
          "featureAttributions": {
            ...
            "store_id": [
              0.007947325706481934
            ],
            ...
            "dept_id": [
              5.960464477539062e-08
            ],
            ...
            "item_id": [
              0.1100526452064514
            ],
            "date": [
              0.8525647521018982
            ],
            ...
            "sales": [
              0.0
            ]
          },
          "outputIndex": [
            2
          ],
          "approximationError": 0.01433318599207033,
          "outputName": "value"
        },
        ...
      ]
    }

`attributions` 元素的數量取決於模型訓練時使用的範圍，以及輸入執行個體的範圍。元素數量是這兩個值中較小者。

`attributions` 元素中的 `featureAttributions` 欄位會為輸入資料集中的每個資料欄各含有一個值。Gemini Enterprise Agent Platform 會為所有類型的特徵產生說明：*屬性*、*預測時可用*與*預測時不可用*。如要進一步瞭解 `attributions` 元素的欄位，請參閱
[Attribution](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/ModelExplanation.md.txt#attribution)。

## 刪除端點

使用函式
[`undeploy_all()`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.Endpoint.md.txt#google_cloud_aiplatform_Endpoint_undeploy_all)
與 [`delete()`](https://cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.Endpoint#google_cloud_aiplatform_Endpoint_delete)
來刪除端點。以下程式碼顯示了一個範例：

```python
endpoint.undeploy_all()
endpoint.delete()
```

## 後續步驟

- 瞭解[線上推論的定價](https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing#prediction-prices)。
