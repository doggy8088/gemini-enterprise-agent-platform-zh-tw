---
title: "自動記錄資料"
original_title: "Autolog Data"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/autolog-data"
lastmod: "2026-11-20T00:25:30+00:00"
---

自動記錄是 Vertex AI SDK 的一項功能，可自動將模型訓練執行作業的參數與指標記錄到
Vertex AI Experiments。這能省下不少時間與心力，因為您不必再手動記錄這些資料。自動記錄僅支援參數
與指標的記錄。

## 自動記錄資料

將資料自動記錄到 Vertex AI Experiments 有兩種方式。

1. 讓 Vertex AI SDK 自動為您建立 [ExperimentRun](https://cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.ExperimentRun?_gl=1*m6thp1*_ga*NDY0ODI5NjQ5LjE2ODIxMjU5Nzc.*_ga_4LYFWVHBEB*MTY4MjM2MDE5NC40LjEuMTY4MjM2MDcxNy4wLjAuMA..#google_cloud_aiplatform_ExperimentRun) 資源。  
2. 指定您希望寫入自動記錄參數與指標的 ExperimentRun 資源。  

### 自動建立


Agent Platform SDK for Python 會為您處理 ExperimentRun 資源的建立。
自動建立的 ExperimentRun 資源，其執行名稱會採用下列格式：
`{ml-framework-name}-{timestamp}-{uid}`，
例如："tensorflow-2023-01-04-16-09-20-86a88"。  

下列範例使用 `aiplatform` [套件函式](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform#functions) 中的 [`init`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.md.txt#google_cloud_aiplatform_init) 方法。

### Python

    from typing import Optional, Union

    from google.cloud import aiplatform


    def autologging_with_auto_run_creation_sample(
        experiment_name: str,
        project: str,
        location: str,
        experiment_tensorboard: Optional[Union[str, aiplatform.Tensorboard]] = None,
    ):
        aiplatform.init(
            experiment=experiment_name,
            project=project,
            location=location,
            experiment_tensorboard=experiment_tensorboard,
        )

        aiplatform.autolog()

        # Your model training code goes here

        aiplatform.autolog(disable=True)

- `experiment_name`：為您的實驗提供名稱。您可以在 Google Cloud console 的區段導覽中選取 **Experiments**，找到您的實驗清單。
- `experiment_tensorboard`：（選用）為您的 Vertex AI TensorBoard 執行個體提供名稱。
- `project`：。您可以在 Google Cloud console 的 [welcome](https://console.cloud.google.com/welcome) 頁面中找到這些 Project ID。
- `location`：請參閱[可用位置清單](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt)

### 使用者指定


提供您自己的 ExperimentRun 名稱，讓多次模型訓練執行作業的指標與參數記錄到同一個 ExperimentRun。模型產生的任何指標都會記錄到目前的執行，也就是透過呼叫 `aiplatform.start_run("your-run-name")` 所設定的執行，直到
呼叫 `aiplatform.end_run()` 為止。  

下列範例使用 `aiplatform` [套件函式](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.md.txt#functions) 中的 [`init`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.md.txt#google_cloud_aiplatform_init) 方法。

### Python

    from typing import Optional, Union

    from google.cloud import aiplatform


    def autologging_with_manual_run_creation_sample(
        experiment_name: str,
        run_name: str,
        project: str,
        location: str,
        experiment_tensorboard: Optional[Union[str, aiplatform.Tensorboard]] = None,
    ):
        aiplatform.init(
            experiment=experiment_name,
            project=project,
            location=location,
            experiment_tensorboard=experiment_tensorboard,
        )

        aiplatform.autolog()

        aiplatform.start_run(run=run_name)

        # Your model training code goes here

        aiplatform.end_run()

        aiplatform.autolog(disable=True)

- `experiment_name`：提供您實驗的名稱。
- `run_name`：為您的實驗執行提供名稱。您可以在 Google Cloud console 的區段導覽中選取 **Experiments**，找到您的實驗清單。
- `project`：。您可以在 Google Cloud console 的 [welcome](https://console.cloud.google.com/welcome) 頁面中找到這些 Project ID。
- `location`：請參閱[可用位置清單](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt)
- `experiment_tensorboard`：（選用）為您的 Vertex AI TensorBoard 執行個體提供名稱。

Vertex AI SDK 的自動記錄功能在實作上使用 MLFlow 的自動記錄機制。
啟用自動記錄後，下列框架的評估指標與參數都會記錄
到您的 ExperimentRun。

- Fastai
- Gluon
- Keras
- LightGBM
- Pytorch Lightning
- Scikit-learn
- Spark
- Statsmodels
- XGBoost

## 查看自動記錄的參數與指標

使用 Agent Platform SDK for Python
[比較執行](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/compare-analyze-runs.md.txt#compare-runs)並取得
執行資料。
[Google Cloud console](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/compare-analyze-runs.md.txt#console-compare-analyze-runs)
提供了一種簡便的方式來比較這些執行。

## 相關筆記本範例

- [自動記錄資料](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/user-journey/uj-autologging.md.txt)

## 部落格文章

- [How you can automate ML experiment tracking with Vertex AI Experiments
  autologging](https://cloud.google.com/blog/products/ai-machine-learning/effortless-tracking-of-your-vertex-ai-model-training)
