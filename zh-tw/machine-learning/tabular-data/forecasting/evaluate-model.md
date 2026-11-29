---
title: "評估模型"
original_title: "Evaluate a model"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting/evaluate-model"
lastmod: "2026-11-20T00:24:58+00:00"
---

本頁說明如何使用模型評估指標來評估您的 AutoML 預測模型。這些指標會以量化的方式衡量您的模型在[測試集](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/data-splits.md.txt)上的表現。您如何解讀與運用這些指標，取決於您的業務需求以及模型要解決的問題。舉例來說，您對偽陽性的容忍度可能低於偽陰性，反之亦然。這類問題會影響您著重的指標。

## 事前準備

評估模型之前，您必須先[訓練模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting/train-model.md.txt)，並等待訓練完成。

請使用主控台或 API 檢查訓練工作的狀態。

### Google Cloud 主控台

1. 在 Google Cloud 主控台的 Agent Platform 專區中，前往「訓練」頁面。

   [前往「訓練」頁面](https://console.cloud.google.com/agent-platform/training)
2. 如果訓練工作的狀態是「Training」，請繼續等待訓練工作完成。如果訓練工作的狀態是「Finished」，您就可以開始評估模型。

### API

請選取與您的語言或環境對應的分頁：

### REST


在使用任何請求資料之前，請先進行下列替換：

- <var translate="no">LOCATION</var>：模型儲存的區域。
- <var translate="no">PROJECT</var>：您的[專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)。。
- <var translate="no">TRAINING_PIPELINE_ID</var>：訓練管線的 ID。


HTTP 方法與網址：

```
GET https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT/locations/LOCATION/trainingPipelines/TRAINING_PIPELINE_ID
```

如要傳送請求，請選擇下列其中一個選項：

#### curl

> [!NOTE]
> **注意：**下列指令假設您已使用使用者帳戶執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 登入 `gcloud` CLI，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)（會自動為您登入 `gcloud` CLI）。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來檢查目前使用中的帳戶。


請執行下列指令：

```
curl -X GET \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT/locations/LOCATION/trainingPipelines/TRAINING_PIPELINE_ID"
```

#### PowerShell

> [!NOTE]
> **注意：**下列指令假設您已使用使用者帳戶執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 登入 `gcloud` CLI 。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來檢查目前使用中的帳戶。


請執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method GET `
    -Headers $headers `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT/locations/LOCATION/trainingPipelines/TRAINING_PIPELINE_ID" | Select-Object -Expand Content
```

您應該會收到類似下列的 JSON 回應：

#### Response

```
  If the model is still being trained:

  {
    "name": "projects/PROJECT_NUMBER/locations/LOCATION/trainingPipelines/TRAINING_PIPELINE_ID",
    ...
    "modelToUpload": {
      "displayName": "MODEL_DISPLAY_NAME"
    },
    "state": "PIPELINE_STATE_RUNNING",
    ...
  }

  If the model training is complete:

  {
    "name": "projects/PROJECT_NUMBER/locations/LOCATION/trainingPipelines/TRAINING_PIPELINE_ID",
    ...
    "modelToUpload": {
      "name": "projects/PROJECT_NUMBER/locations/LOCATION/models/MODEL_ID",
      "displayName": "MODEL_DISPLAY_NAME",
      "versionID": "1"
    },
    "state": "PIPELINE_STATE_SUCCEEDED",
    ...
  }
```

## 取得評估指標

您可以取得模型的彙總[評估指標](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting/evaluate-model.md.txt#metrics)組合。以下內容說明如何使用 Google Cloud 主控台或 API 取得這些指標。

### Google Cloud 主控台

1. 在 Google Cloud 主控台的 Agent Platform 專區中，前往「模型」頁面。

   [前往「模型」頁面](https://console.cloud.google.com/agent-platform/models)
2. 在「區域」下拉式選單中，選取模型所在的區域。

3. 從模型清單中選取您的模型。

4. 選取模型的版本編號。

5. 在「評估」分頁中，您可以查看模型的彙總評估指標。

### API

如要查看彙總模型評估指標，請使用 [`projects.locations.models.evaluations.get`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models.evaluations.md.txt) 方法。

請選取與您的語言或環境對應的分頁：

### REST


在使用任何請求資料之前，請先進行下列替換：

- <var translate="no">LOCATION</var>：模型儲存的區域。
- <var translate="no">PROJECT</var>：您的[專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)。。
- <var translate="no">MODEL_ID</var>： 的 ID。<var translate="no">MODEL_ID</var> 會在模型訓練成功完成後顯示於訓練管線中。請參閱[事前準備](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting/evaluate-model#before-you-begin)一節，以取得 <var translate="no">MODEL_ID</var>。


HTTP 方法與網址：

```
GET https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT/locations/LOCATION/models/MODEL_ID/evaluations
```

如要傳送請求，請選擇下列其中一個選項：

#### curl

> [!NOTE]
> **注意：**下列指令假設您已使用使用者帳戶執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 登入 `gcloud` CLI，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)（會自動為您登入 `gcloud` CLI）。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來檢查目前使用中的帳戶。


請執行下列指令：

```
curl -X GET \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT/locations/LOCATION/models/MODEL_ID/evaluations"
```

#### PowerShell

> [!NOTE]
> **注意：**下列指令假設您已使用使用者帳戶執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 登入 `gcloud` CLI 。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來檢查目前使用中的帳戶。


請執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method GET `
    -Headers $headers `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT/locations/LOCATION/models/MODEL_ID/evaluations" | Select-Object -Expand Content
```

您應該會收到類似下列的 JSON 回應：

#### Response

```
{
  "modelEvaluations": [
    {
      "name": "projects/PROJECT_NUMBER/locations/LOCATION/models/MODEL_ID/evaluations/EVALUATION_ID",
      "metricsSchemaUri": "gs://google-cloud-aiplatform/schema/modelevaluation/forecasting_metrics_1.0.0.yaml",
      "metrics": {
        "rootMeanSquaredError": 719.0045,
        "meanAbsoluteError": 487.0792,
        "meanAbsolutePercentageError": "Infinity",
        "rSquared": 0.8837288,
        "rootMeanSquaredLogError": "NaN",
        "quantileMetrics": [
          {
            "quantile": 0.2,
            "scaledPinballLoss": 157.34422,
            "observedQuantile": 0.15918367346938775
          },
          {
            "quantile": 0.5,
            "scaledPinballLoss": 243.5396,
            "observedQuantile": 0.45551020408163267
          },
          {
            "quantile": 0.8,
            "scaledPinballLoss": 175.39418,
            "observedQuantile": 0.81183673469387752
          }
        ]
      },
      "createTime": "2021-04-13T01:00:54.091953Z"
    }
  ]
}
```

## 模型評估指標

結構描述檔案會決定 Agent Platform 為每個目標提供哪些評估指標。

您可以從下列 Cloud Storage 位置查看並下載結構描述檔案：

[gs://google-cloud-aiplatform/schema/modelevaluation/](https://console.cloud.google.com/storage/browser/google-cloud-aiplatform/schema/modelevaluation)

<br />

預測模型的評估指標如下：

- **MAE**：平均絕對誤差（MAE）是目標值與預測值之間絕對差異的平均值。這個指標的範圍是零到無限大；值越低，表示模型品質越高。
- **MAPE** ：平均絕對百分比誤差（MAPE）是標籤與預測值之間絕對百分比差異的平均值。這個指標的範圍是零到無限大；值越低，表示模型品質越高。
  如果目標欄位包含任何 0 值，系統就不會顯示 MAPE。在這種情況下，MAPE 未定義。
- **RMSE**：均方根誤差是目標值與預測值之間平方差平均值的平方根。RMSE 比 MAE 更容易受到離群值的影響，因此如果您擔心出現較大的誤差，RMSE 可能是更有用的評估指標。與 MAE 類似，值越小表示模型品質越高（0 代表完美的預測器）。
- **RMSLE**：均方根對數誤差指標與 RMSE 類似，差別在於它使用預測值與實際值加 1 後的自然對數。RMSLE 對低估的懲罰比高估更重。如果您不希望大幅推論值的差異比小幅推論值的差異受到更重的懲罰，這個指標也可能是不錯的選擇。這個指標的範圍是零到無限大；值越低，表示模型品質越高。只有在所有標籤值與預測值皆為非負數時，才會傳回 RMSLE 評估指標。
- **r\^2**：r 平方（r\^2）是標籤與預測值之間皮爾森相關係數的平方。這個指標的範圍是零到一。值越高，表示與迴歸線的擬合程度越接近。
- **Quantile** ：百分位數分位數，表示觀測值低於預測值的機率。舉例來說，在 0.2 分位數時，預期觀測值有 20% 的時間會低於預測值。如果您為最佳化目標指定 `minimize-quantile-loss`，Agent Platform 就會提供這個指標。
- **Observed quantile** ：顯示在指定分位數時，實際值小於預測值的百分比。如果您為最佳化目標指定 `minimize-quantile-loss`，Agent Platform 就會提供這個指標。
- **Scaled pinball loss** ：特定分位數下的縮放 pinball 損失。值越低，表示模型在指定分位數下的品質越高。如果您為最佳化目標指定 `minimize-quantile-loss`，Agent Platform 就會提供這個指標。
- **Model feature attributions** ：Agent Platform 會顯示每個特徵對模型的影響程度。這些值以每個特徵的百分比表示：百分比越高，該特徵對模型訓練的影響就越大。請查看這些資訊，確認所有最重要的特徵對您的資料與業務問題而言都合理。詳情請參閱[預測的特徵歸因](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting-explanations.md.txt)。

## 後續步驟

- [從預測模型取得推論](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting/get-predictions.md.txt).
