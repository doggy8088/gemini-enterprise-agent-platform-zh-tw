---
title: "使用 Vizier"
original_title: "Using Vizier"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/vizier/using-vizier"
lastmod: "2026-11-20T00:25:09+00:00"
---

本頁說明如何使用 Python 向 Agent Platform Vizier 提出 API 請求。如需瞭解 Agent Platform Vizier 的運作方式，請參閱 [Agent Platform Vizier 總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/vizier/overview.md.txt)。

> [!NOTE]
> 如需查看在更完整的工作流程中最佳化多個目標的範例，請在下列任一環境中執行「Optimizing multiple objectives」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)Open in Colab](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/vizier/gapic-vizier-multi-objective-optimization.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)Open in Colab Enterprise](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fvizier%2Fgapic-vizier-multi-objective-optimization.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)Open
> in Agent Platform Workbench](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/vertex-ai-samples/main/notebooks/official/vizier/gapic-vizier-multi-objective-optimization.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)View on GitHub](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/vizier/gapic-vizier-multi-objective-optimization.ipynb)

## 開始之前

1.

   如果您使用的是本機殼層，請為您的使用者帳戶建立本機驗證憑證：

   ```bash
   gcloud auth application-default login
   ```

   如果您使用的是 Cloud Shell，則不需要執行此操作。


   如果傳回驗證錯誤，而您使用的是外部身分識別提供者 (IdP)，請確認您已[使用聯合身分登入 gcloud CLI](https://docs.cloud.google.com/iam/docs/workforce-log-in-gcloud.md.txt)。
2. [安裝 Agent Platform SDK for Python。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries)

<br />

## 定義常數

若要定義常數，請執行下列命令，將 `REGION` 和 `PROJECT_ID` 替換為您的區域和專案 ID。您可以自行建立研究名稱，或使用建議的值。

```python
import json
import datetime
from google.cloud import aiplatform

REGION = "REGION"
PROJECT_ID = "PROJECT_ID"

# The following placeholder variables are automatically filled in.
STUDY_DISPLAY_NAME = '{}_study_{}'.format(PROJECT_ID.replace('-', ''), datetime.datetime.now().strftime('%Y%m%d_%H%M%S')) #@param {type: 'string'}
ENDPOINT = REGION + '-aiplatform.googleapis.com'
PARENT = 'projects/{}/locations/{}'.format(PROJECT_ID, REGION)
```

## 建構 API 請求

下列命令列 API 請求是以 Python 撰寫。

### 建立研究

*研究*是一系列實驗，即*試驗*，可協助您最佳化超參數或參數。

在下列範例中，目標是在 `x` 介於 \[-10. 10\] 的範圍內時，將 `y = x^2` 最大化。這個範例只有一個參數，並使用計算函式來協助示範如何使用 Agent Platform Vizier。

```python
param_x = {
    'parameter_id': 'x',
    'double_value_spec': {
        'min_value': -10.0,
        'max_value': 10.0
    }
}

metric_y = {
    'metric_id': 'y',
    'goal': 'MAXIMIZE'
}

study = {
    'display_name': STUDY_DISPLAY_NAME,
    'study_spec': {
      'algorithm': 'RANDOM_SEARCH',
      'parameters': [param_x],
      'metrics': [metric_y],
    }
}
```

若要使用您的研究設定來建立研究，請透過 `VizierServiceClient` 傳送下列請求。使用傳回的 `STUDY_NAME` 來查詢研究。

```python
vizier_client = aiplatform.gapic.VizierServiceClient(client_options=dict(api_endpoint=ENDPOINT))
study = vizier_client.create_study(parent=PARENT, study=study)
STUDY_NAME = study.name
```

### 檢視您的研究

研究建立完成後，您可以在 Google Cloud 控制台中，於 Gemini Enterprise Agent Platform 區段的「**Experiments**」頁面上找到該研究。

[前往 Experiments 頁面](https://console.cloud.google.com/agent-platform/experiments)

### 取得研究

若要取得研究，請傳送下列請求。

```python
vizier_client.get_study({'name': STUDY_NAME})
```

### 列出研究

若要列出特定專案和區域中的研究，請傳送下列請求：

```python
vizier_client.list_studies({'parent': PARENT})
```

### 取得建議的試驗

若要從 Agent Platform Vizier 取得試驗建議，請建立包含 `SUGGEST_COUNT` 和 `CLIENT_ID` 的請求，並傳送該請求給 Agent Platform Vizier。

請使用下列命令建立請求。將 `SUGGEST_COUNT` 變更為您希望每次請求取得的建議數量。

```python
suggest_response = vizier_client.suggest_trials({
    'parent': STUDY_NAME,
    'suggestion_count': SUGGEST_COUNT,
    'client_id': CLIENT_ID
    })
```

`suggest_trials` 會啟動長時間執行的作業來產生試驗。回應會告知您 Agent Platform Vizier 正在處理試驗建議。

若要等待傳回的結果，請使用 `result()` 函式。

```python
suggest_response.result().trials
```

下列格式顯示試驗範例。這項試驗建議為參數 `x` 使用值 `0.1`。

```bash
name: "TRIAL_ID"
state: ACTIVE
parameters {
  parameter_id: "x"
  value {
    number_value: 0.1
  }
}
start_time {
  seconds: 1618011215
}
```

使用前一個回應中的 `TRIAL_ID` 來取得試驗：

```python
vizier_client.get_trial({
        'name': TRIAL_ID
      })
```

### 評估結果

收到試驗建議後，請評估每項試驗，並將每個結果記錄為*量測值*。

例如，如果您要最佳化的函式是 `y = x^2`，請使用試驗建議的 `x` 值來評估該函式。使用建議值 `0.1` 時，函式會評估為 `y = 0.1 * 0.1`，結果為 `0.01`。

### 新增量測值

評估試驗建議以取得量測值後，請將此量測值新增至試驗。

請使用下列命令來儲存量測值並傳送請求。在這個範例中，請將 `RESULT` 替換為量測值。如果您要最佳化的函式是 `y = x^2`，且 `x` 的建議值為 `0.1`，結果就是 `0.01`。

```python
vizier_client.add_trial_measurement({
        'trial_name': TRIAL_ID,
        'measurement': {
            'metrics': [{'metric_id': 'y', 'value':RESULT }]
        }
    })
```

> [!NOTE]
> **注意：**如果評估是多步驟的流程，而且可以產生多個中繼量測值，您可以使用不同的 `stepCount` 和 `metrics` 值多次呼叫這個方法。例如，如果您正在訓練機器學習模型，可以為每個[訓練週期](https://developers.google.com/machine-learning/glossary#epoch)回報一個中繼量測值。

### 完成試驗

為試驗新增所有量測值後，您必須傳送命令來完成試驗。

完成試驗時，您可以選擇只傳送完成試驗的命令，也可以傳送新增最終量測值並完成試驗的命令。

### 不含最終量測值

若要在不新增最終量測值的情況下完成試驗，請傳送下列請求：

```python
vizier_client.complete_trial({
      'name': TRIAL_ID
  })

```

### 含最終量測值

若要完成試驗並納入最終量測值，請使用下列命令，將 `RESULT` 替換為最終量測值。

```python
vizier_client.complete_trial({
      'name': TRIAL_ID
      'final_measurement': {
        'metrics': [{'metric_id': 'y', 'value': RESULT}]
      }
  })

```

### 列出試驗

若要列出特定研究中的試驗，請傳送下列請求：

```python
vizier_client.list_trials({
    'parent': STUDY_NAME
})
```

完成所有待處理的試驗後，您可以呼叫 `suggestTrials` 來取得更多建議，並重複試驗評估流程。

### 列出最佳試驗

下列範例顯示 `list_optimal_trials`，它會傳回多目標研究的 Pareto 最佳試驗，或單目標研究的最佳試驗：

```python
vizier_client.list_optimal_trials({
    'parent': STUDY_NAME
})
```

## 後續步驟

- 查看 [studies](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.studies.md.txt) 的 REST 參考資料。
