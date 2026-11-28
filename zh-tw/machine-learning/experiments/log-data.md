---
title: "記錄資料"
original_title: "Log Data"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/log-data"
lastmod: "2026-11-20T00:25:38+00:00"
---

如需記錄資料，請使用 Agent Platform SDK for Python。

支援的指標與參數：

- 
- 
- 
- 

<br />

### Agent Platform SDK for Python

注意：當選用的 `resume` 參數指定為 `TRUE` 時，先前啟動的執行會繼續進行。未指定時，`resume` 預設為 `FALSE`，並會建立新的執行。

下列範例使用 [aiplatform functions](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.md.txt#functions) 中的 [`init`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.md.txt#google_cloud_aiplatform_init) 方法。

### 摘要指標


摘要指標是儲存在時間序列指標旁的單一值純量指標，代表 的最終摘要。

其中一個範例用途是提早停止：耐心設定允許繼續訓練，但候選模型會從較早的步驟還原，而為該步驟的模型計算出的指標會表示為摘要指標，因為最新的時間序列指標並不能代表還原後的模型。用於摘要指標的 [`log_metrics`](https://cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform#google_cloud_aiplatform_log_metrics) API 正是為此目的而設。

### Python

    from typing import Dict

    from google.cloud import aiplatform


    def log_metrics_sample(
        experiment_name: str,
        run_name: str,
        metrics: Dict[str, float],
        project: str,
        location: str,
    ):
        aiplatform.init(experiment=experiment_name, project=project, location=location)

        aiplatform.start_run(run=run_name)

        aiplatform.log_metrics(metrics)

- `experiment_name`：為您的實驗提供名稱。您可以在 Google Cloud console 的區段導覽中選取 **Experiments**，找到您的實驗清單。
- `run_name`：指定執行名稱（請參閱 [`start_run`](https://cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform#google_cloud_aiplatform_start_run)）。
- `metric`：指標鍵值組。例如：`{'learning_rate': 0.1}`
- `project`：。您可以在 Google Cloud console 的 [welcome](https://console.cloud.google.com/welcome) 頁面找到這些資訊。
- `location`：請參閱[可用位置清單](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt)

### 時間序列指標

如需記錄時間序列指標，Vertex AI Experiments 需要一個作為後盾的 Vertex AI TensorBoard 執行個體。

#### 指派作為後盾的 Vertex AI TensorBoard 資源以記錄時間序列指標。

透過 [`log_time_series_metrics`](https://cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform#google_cloud_aiplatform_log_time_series_metrics) 記錄的所有指標都儲存為 。Vertex AI TensorBoard 是作為後盾的時間序列指標儲存空間。

`experiment_tensorboard` 可以在 與 兩個層級設定。在執行層級設定 `experiment_tensorboard` 會覆寫實驗層級的設定。一旦在某次執行中設定了 `experiment_tensorboard`，該執行的 `experiment_tensorboard` 就無法再變更。

- 在實驗層級設定 `experiment_tensorboard`：

  ```bash
    aiplatform.`init`(experiment='my-experiment',
                 experiment_tensorboard='projects/.../tensorboard/my-tb-resource')
  ```
- 在執行層級設定 `experiment_tensorboard`：注意：會覆寫實驗層級的設定。

  ```bash
    aiplatform.`start_run`(run_name='my-other-run',
                      tensorboard='projects/.../.../other-resource')
  aiplatform.log_time_series_metrics(...)
  ```

### Python

    from typing import Dict, Optional

    from google.cloud import aiplatform
    from google.protobuf import timestamp_pb2


    def log_time_series_metrics_sample(
        experiment_name: str,
        run_name: str,
        metrics: Dict[str, float],
        step: Optional[int],
        wall_time: Optional[timestamp_pb2.Timestamp],
        project: str,
        location: str,
    ):
        aiplatform.init(experiment=experiment_name, project=project, location=location)

        aiplatform.start_run(run=run_name, resume=True)

        aiplatform.log_time_series_metrics(metrics=metrics, step=step, wall_time=wall_time)

- `experiment_name`：提供您的實驗名稱。您可以在 Google Cloud console 的區段導覽中選取 **Experiments**，找到您的實驗清單。
- `run_name`：指定執行名稱（請參閱 [`start_run`](https://cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform#google_cloud_aiplatform_start_run)）。
- `metrics`：字典，其中鍵為指標名稱、值為指標值。
- `step`：選用。此資料點在執行中的步驟索引。
- `wall_time`：選用。最終使用者產生此資料點時的實際時間時間戳記。若未提供，`wall_time` 會依據 time.time() 的值產生。
- `project`：。您可以在 Google Cloud console 的 [welcome](https://console.cloud.google.com/welcome) 頁面找到這些資訊。
- `location`：請參閱[可用位置清單](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt)

#### 步驟與實際時間

`log_time_series_metrics` API 可選擇接受 `step` 與 `walltime`。

- `step`：選用。此資料點在執行中的步驟索引。若未提供，會使用比所有已記錄時間序列指標中最新步驟再遞增的值。若所提供的任一指標鍵已存在該步驟，該步驟會被覆寫。
- `wall_time`：選用。所記錄指標自 epoch 起算的秒數。若未提供，預設為 Python 的 `time.time`。


例如：

```bash
aiplatform.log_time_series_metrics({"mse": 2500.00, "rmse": 50.00})
```

##### 記錄至特定步驟

```bash
aiplatform.log_time_series_metrics({"mse": 2500.00, "rmse": 50.00}, step=8)
```

##### 包含 `wall_time`

```bash
aiplatform.log_time_series_metrics({"mse": 2500.00, "rmse": 50.00}, step=10)
```

### 參數

參數是設定一次執行的鍵入值，會規範執行的行為並影響執行的結果。範例包括學習率、dropout 率與訓練步驟數。請使用 [log_params](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.md.txt#google_cloud_aiplatform_log_params) 方法記錄參數。

### Python

    from typing import Dict, Union

    from google.cloud import aiplatform


    def log_params_sample(
        experiment_name: str,
        run_name: str,
        params: Dict[str, Union[float, int, str]],
        project: str,
        location: str,
    ):
        aiplatform.init(experiment=experiment_name, project=project, location=location)

        aiplatform.start_run(run=run_name, resume=True)

        aiplatform.log_params(params)

```bash
aiplatform.log_params({"learning_rate": 0.01, "n_estimators": 10})
```
- `experiment_name`：為您的實驗提供名稱。您可以在 Google Cloud console 的區段導覽中選取 **Experiments**，找到您的實驗清單。
- `run_name`：指定執行名稱（請參閱 [`start_run`](https://cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform#google_cloud_aiplatform_start_run)）。
- `params`：參數鍵值組，例如：`{'accuracy': 0.9}`（請參閱 [`log_params`](https://cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform#google_cloud_aiplatform_log_params)）。[welcome](https://console.cloud.google.com/welcome) 頁面。
- `location`：請參閱[可用位置清單](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt)

### 分類指標


除了摘要指標與時間序列指標外，混淆矩陣與 ROC 曲線也是常用的指標。它們可以使用 [`log_classification_metrics`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.md.txt#google_cloud_aiplatform_log_classification_metrics) API 記錄至 Vertex AI Experiments。

### Python

    from typing import List, Optional

    from google.cloud import aiplatform


    def log_classification_metrics_sample(
        experiment_name: str,
        run_name: str,
        project: str,
        location: str,
        labels: Optional[List[str]] = None,
        matrix: Optional[List[List[int]]] = None,
        fpr: Optional[List[float]] = None,
        tpr: Optional[List[float]] = None,
        threshold: Optional[List[float]] = None,
        display_name: Optional[str] = None,
    ) -> None:
        aiplatform.init(experiment=experiment_name, project=project, location=location)

        aiplatform.start_run(run=run_name, resume=True)

        aiplatform.log_classification_metrics(
            labels=labels,
            matrix=matrix,
            fpr=fpr,
            tpr=tpr,
            threshold=threshold,
            display_name=display_name,
        )

- `experiment_name`：提供您的實驗名稱。您可以在 Google Cloud console 的區段導覽中選取 **Experiments**，找到您的實驗清單。
- `run_name`：指定執行名稱（請參閱 [`start_run`](https://cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform#google_cloud_aiplatform_start_run)）。
- `project`：。您可以在 Google Cloud console 的 [welcome](https://console.cloud.google.com/welcome) 頁面找到這些資訊。
- `location`：請參閱[可用位置清單](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt)。
- `labels`：混淆矩陣的標籤名稱清單。若設定了 'matrix'，就必須設定此項。
- `matrix`：混淆矩陣的值。若設定了 'labels'，就必須設定此項。
- `fpr`：ROC 曲線的偽陽性率清單。若設定了 'tpr' 或 'thresholds'，就必須設定此項。
- `tpr`：ROC 曲線的真陽性率清單。若設定了 'fpr' 或 'thresholds'，就必須設定此項。
- `threshold`：ROC 曲線的閾值清單。若設定了 'fpr' 或 'tpr'，就必須設定此項。
- `display_name`：使用者為分類指標構件定義的名稱。

## 在 Google Cloud console 中查看實驗執行清單

1. 在 Google Cloud console 中，前往 **Experiments** 頁面。  
   [前往 Experiments](https://console.cloud.google.com/agent-platform/experiments)  
   隨即會出現實驗清單。
2. 選取您要查看的實驗。  
   隨即會出現執行清單。

![Agent Platform 實驗清單頁面](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/experiments/images/experiment-runs-list.png)  

如需更多詳細資訊，請參閱[比較與分析執行](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/compare-analyze-runs.md.txt#console-compare-analyze-runs)。

## 後續步驟

- [比較與分析執行](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/compare-analyze-runs.md.txt)

### 筆記本教學課程

- [比較在本機訓練與評估的模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/user-journey/uj-compare-models.md.txt)

### 部落格文章

- [Machine Learning Experiments in Gaming and Why it Matters](https://cloud.google.com/blog/topics/developers-practitioners/machine-learning-experiments-gaming-and-why-it-matters)
