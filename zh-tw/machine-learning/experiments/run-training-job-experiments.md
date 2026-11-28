---
title: "在實驗中執行訓練工作"
original_title: "Run Training Job Experiments"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/run-training-job-experiments"
lastmod: "2026-11-20T00:25:24+00:00"
---

Gemini Enterprise Agent Platform 提供[代管訓練服務](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/overview.md.txt)，讓您能將大規模模型訓練投入營運。提交自訂訓練工作時，您可以使用 Agent Platform SDK for Python 啟用實驗追蹤，以擷取參數與效能指標。

在下列情況下，此功能無法使用：

- 透過 Google Cloud console 或 Google Cloud CLI 提交訓練工作、
- 在訓練工作中使用 TPU、
- 在訓練工作中使用分散式訓練。

[預先建構的訓練容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/pre-built-containers.md.txt)與[自訂容器皆受支援](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-custom-container.md.txt)。必要條件：已安裝版本高於 1.24.1 的 Agent Platform SDK for Python（google-cloud-aiplatform）。若您使用 TensorFlow 進行訓練，請確保已安裝版本低於 4.0 的 protobuf，以避免衝突。

將資料記錄至 Vertex AI Experiments 有兩個選項：自動記錄與手動記錄。

若您使用下列任一受支援的框架，建議使用自動記錄：Fastai、Gluon、Keras、LightGBM、Pytorch Lightning、Scikit-learn、Spark、Statsmodels、XGBoost。若您的框架不受支援，或您想將自訂指標記錄至實驗執行，您可以手動調整訓練指令碼，以記錄參數、指標與構件。

## 自動記錄資料

如需啟用自動記錄，只需設定 `enable_autolog=True`，請參閱 [`from_local_script`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.CustomJob.md.txt#google_cloud_aiplatform_CustomJob_from_local_script)。您可以選擇是否建立實驗執行。若未指定實驗名稱，系統會為您建立一個。

Agent Platform SDK for Python 會為您處理 [ExperimentRun](https://cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.ExperimentRun#google_cloud_aiplatform_ExperimentRun) 資源的建立。

### Python

    def create_custom_job_with_experiment_autologging_sample(
        project: str,
        location: str,
        staging_bucket: str,
        display_name: str,
        script_path: str,
        container_uri: str,
        service_account: str,
        experiment: str,
        experiment_run: Optional[str] = None,
    ) -> None:
        aiplatform.init(project=project, location=location, staging_bucket=staging_bucket, experiment=experiment)

        job = aiplatform.CustomJob.from_local_script(
            display_name=display_name,
            script_path=script_path,
            container_uri=container_uri,
            enable_autolog=True,
        )

        job.run(
            service_account=service_account,
            experiment=experiment,
            experiment_run=experiment_run,
        )

- `project`：。您可以在 Google Cloud console 的 [welcome](https://console.cloud.google.com/welcome) 頁面找到這些專案 ID。
- `location`：請參閱[可用位置清單。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt)
- `staging_bucket`：您為 bucket 取的名稱，例如 `my_bucket`。
- `display_name`：使用者為 [CustomJob](https://cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.CustomJob) 定義的名稱。
- `script_path`：相對於本機檔案系統上工作目錄的路徑，指向作為訓練程式碼進入點的指令碼。
- `container_uri`：訓練容器映像檔的 URI，可以是 Gemini Enterprise Agent Platform 的[預先建構訓練容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/pre-built-containers.md.txt)或[自訂容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/containers-overview.md.txt)
- `service_account`：請參閱[建立具備必要權限的服務帳戶](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/tensorboard-training.md.txt#create_a_service_account_with_required_permissions)。
- `experiment`：為您的實驗提供名稱。該實驗必須有 [TensorBoard 執行個體](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/tensorboard-setup.md.txt#create-tensorboard-instance)。您可以在 Google Cloud console 的區段導覽中選取 **Experiments**，找到您的實驗清單。
- `experiment_run`：（選用）指定執行名稱。若未指定，會自動建立一次執行。

## 手動記錄資料

使用手動記錄資料選項來整合您的訓練指令碼。

以下是變更訓練指令碼的方法：

    import os
    import pickle
    import pandas as pd
    from sklearn.linear_model import LinearRegression
    # To use manual logging APIs, import aiplatform
    from google.cloud import aiplatform

    # Create Dataset
    data = {'A': [1.1,2.2,4.1,5.2],
            'B': [200, 212.12, 22, 123],
            'Y': [1,0,1,0]}
    df = pd.DataFrame(data)
    X = df[['A', 'B']]
    Y = df['Y']

    # Train model
    model = LinearRegression().fit(X, Y)

    # Save the model to gcs
    model_dir = os.getenv('AIP_MODEL_DIR')
    model_gcs = model_dir.replace('gs://', '/gcs/')
    model_name = 'model.joblib'
    os.mkdir(model_gcs)
    f = open(os.path.join(model_gcs, model_name), 'wb')
    pickle.dump(model, f)

    f = open(os.path.join(model_gcs, model_name), 'wb')
        pickle.dump(model, f)

    # Call aiplatform's logging APIs to save data to Vertex AI Experiments.
    params = model.get_params()
    aiplatform.log_params(params)
    metrics = {"training_accuracy": model.score(X,Y)}
    aiplatform.log_metrics(metrics)

您可以選擇是否建立實驗執行。若未指定實驗名稱，系統會為您建立一個。

如需瞭解詳情，請參閱[手動將資料記錄至實驗執行](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/log-data.md.txt)。

### Python

    def create_custom_job_with_experiment_sample(
        project: str,
        location: str,
        staging_bucket: str,
        display_name: str,
        script_path: str,
        container_uri: str,
        service_account: str,
        experiment: str,
        experiment_run: Optional[str] = None,
    ) -> None:
        aiplatform.init(
            project=project,
            location=location,
            staging_bucket=staging_bucket,
            experiment=experiment
        )

        job = aiplatform.CustomJob.from_local_script(
            display_name=display_name,
            script_path=script_path,
            container_uri=container_uri,
        )

        job.run(
            service_account=service_account,
            experiment=experiment,
            experiment_run=experiment_run,
        )

- `project`：。您可以在 Google Cloud console 的 [welcome](https://console.cloud.google.com/welcome) 頁面找到這些專案 ID。
- `location`：請參閱[可用位置清單](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt)
- `staging_bucket`：您為 bucket 取的名稱，例如 `my_bucket`。
- `display_name`：使用者為 [CustomJob](https://cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.CustomJob) 定義的名稱。
- `script_path`：相對於本機檔案系統上工作目錄的路徑，指向作為訓練程式碼進入點的指令碼。
- `container_uri`：訓練容器映像檔的 URI，可以是 Gemini Enterprise Agent Platform 的[預先建構訓練容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/pre-built-containers.md.txt)，或[自訂容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/containers-overview.md.txt)。若您使用自訂容器，請務必已安裝 [`google-cloud-aiplatform>=1.24.0`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/install-sdk.md.txt#install-python-sdk)。
- `service_account`：請參閱[建立具備必要權限的服務帳戶](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/tensorboard-training.md.txt#create_a_service_account_with_required_permissions)。
- `experiment`：為您的實驗提供名稱。您可以在 Google Cloud console 的區段導覽中選取 **Experiments**，找到您的實驗清單。
- `experiment_run`：指定執行名稱。若未指定，會自動建立一次執行。

## 查看自動記錄的參數與指標

使用 Agent Platform SDK for Python [比較執行](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/compare-analyze-runs.md.txt#compare-runs)並取得執行資料。[Google Cloud console](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/compare-analyze-runs.md.txt#console-compare-analyze-runs) 提供簡便的方式來比較這些執行。

## 後續步驟

- [將資料記錄至實驗執行](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/log-data.md.txt)

## 相關筆記本範例

- [自訂訓練自動記錄](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/user-journey/uj-custom-training-autologging.md.txt)
