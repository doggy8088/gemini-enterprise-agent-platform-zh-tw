---
title: "將模型記錄至實驗執行"
original_title: "Log Models Exp Run"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/log-models-exp-run"
lastmod: "2026-11-20T00:25:16+00:00"
---

為了讓模型能被追蹤、共用與分析，Agent Platform SDK for Python 提供了一個 API，可將機器學習模型序列化為 [`ExperimentModel`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.metadata.schema.google.artifact_schema.ExperimentModel.md.txt) 類別，並將模型記錄至 Vertex AI Experiments。

選出要使用的最佳模型後，您可以將該模型從 Vertex AI Experiments 註冊至 Gemini Enterprise Agent Platform Model Registry。

支援的框架為 scikit-learn、XGBoost 與 TensorFlow。

### 儲存並記錄 ML 模型

### 儲存模型

Vertex AI SDK 提供 [`save_model`](https://cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform#google_cloud_aiplatform_save_model) 方法，可序列化 ML 模型、將模型上傳至 Cloud Storage，並將模型表示為 Vertex ML Metadata 構件。

### Python

    from typing import Optional, Union

    from google.cloud import aiplatform


    def save_model_sample(
        project: str,
        location: str,
        model: Union[
            "sklearn.base.BaseEstimator", "xgb.Booster", "tf.Module"  # noqa: F821
        ],
        artifact_id: Optional[str] = None,
        uri: Optional[str] = None,
        input_example: Optional[
            Union[list, dict, "pd.DataFrame", "np.ndarray"]  # noqa: F821
        ] = None,
        display_name: Optional[str] = None,
        staging_bucket: Optional[str] = None,
    ) -> None:
        aiplatform.init(project=project, location=location)

        aiplatform.save_model(
            model=model,
            artifact_id=artifact_id,
            uri=uri,
            input_example=input_example,
            display_name=display_name,
            staging_bucket=staging_bucket,
        )

- `project`：。您可以在 Google Cloud console 的 [welcome](https://console.cloud.google.com/welcome) 頁面找到這些 ID。
- `location`：請參閱[可用位置清單](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations)
- `model`：（必要）機器學習模型。`(Union["sklearn.base.BaseEstimator", "xgb.Booster", "tf.Module"])`
- `artifact_id`：選用。構件的資源 ID。此 ID 在 metadataStore 中必須全域唯一。長度最多 63 個字元，有效字元為 `[a-z0-9_-]`。第一個字元不能是數字或連字號。
- `uri`：選用。用於儲存模型檔案的 gcs 目錄。若未提供 uri，會使用 `gs://default-bucket/timestamp-uuid-frameworkName-model`。若未設定預設的暫存 bucket，就必須在 `staging_bucket` 參數中傳入。
- `input_example`：選用。每個模型都會接收輸入資料，然後產生預測。每個模型接受一種特定格式的輸入（例如數字、字串、2d 陣列），並以 yaml 檔案的形式儲存在 gcs uri 中。可接受 list、dict、pd.DataFrame 與 np.ndarray。list 中的值必須是純量或 list。dict 中的值必須是純量、list 或 np.ndarray。`(Union[list, dict, pd.DataFrame, np.ndarray])`。
- `display_name`：構件的顯示名稱。
- `staging_bucket`：選用。用於儲存模型的暫存 bucket。若未提供，會使用在 `aiplatform.init` 中設定的暫存 bucket。儲存模型時必須有暫存 bucket 或 uri。

### 記錄模型

Vertex AI SDK 提供 [`log_model`](https://cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform#google_cloud_aiplatform_log_model) 方法，該方法會協調 [`save_model`](https://cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform#google_cloud_aiplatform_save_model)，並額外執行一個步驟，將 Vertex ML Metadata 構件記錄至目前的實驗執行。使用 `log_model` 方法可在 Vertex AI Experiments 中管理與分析多個 ML 模型。

### Python

    from typing import Optional, Union

    from google.cloud import aiplatform


    def log_model_sample(
        experiment_name: str,
        run_name: str,
        project: str,
        location: str,
        model: Union[
            "sklearn.base.BaseEstimator", "xgb.Booster", "tf.Module"  # noqa: F821
        ],
        artifact_id: Optional[str] = None,
        uri: Optional[str] = None,
        input_example: Optional[
            Union[list, dict, "pd.DataFrame", "np.ndarray"]  # noqa: F821
        ] = None,  # noqa: F821
        display_name: Optional[str] = None,
    ) -> None:
        aiplatform.init(experiment=experiment_name, project=project, location=location)

        aiplatform.start_run(run=run_name, resume=True)

        aiplatform.log_model(
            model=model,
            artifact_id=artifact_id,
            uri=uri,
            input_example=input_example,
            display_name=display_name,
        )

- `experiment_name`：提供您的實驗名稱。您可以在 Google Cloud console 的區段導覽中選取「Experiments」，找到您的實驗清單。
- `run_name`：指定執行名稱。
- `project`：。您可以在 Google Cloud console 的 [welcome](https://console.cloud.google.com/welcome) 頁面找到這些 ID。
- `location`：請參閱[可用位置清單](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations)。
- `model`：必要。機器學習模型。`(Union["sklearn.base.BaseEstimator", "xgb.Booster", "tf.Module"])`
- `uri`：選用。用於儲存模型檔案的 gcs 目錄。若未提供 uri，會使用 `gs://default-bucket/timestamp-uuid-frameworkName-model`。若未設定預設的暫存 bucket，會建立新的 bucket。
- `input_example`：選用。每個模型都會接收輸入資料，然後產生預測。每個模型接受一種特定格式的輸入（例如數字、字串、2d 陣列），並以 yaml 檔案的形式儲存在 gcs uri 中。可接受 list、dict、pd.DataFrame 與 np.ndarray。list 中的值必須是純量或 list。dict 中的值必須是純量、list 或 np.ndarray。`(Union[list, dict, pd.DataFrame, np.ndarray])`。
- `display_name`：選用。構件的顯示名稱。

### 追蹤 `ExperimentModel`

### 取得實驗模型

如需使用 [`get_experiment_model`](https://cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform#google_cloud_aiplatform_get_experiment_model) 傳回已儲存的模型，請將已儲存模型的構件 ID 傳入。

### Python

    from google.cloud import aiplatform


    def get_experiment_model_sample(
        project: str,
        location: str,
        artifact_id: str,
    ) -> "ExperimentModel":  # noqa: F821
        aiplatform.init(project=project, location=location)
        experiment_model = aiplatform.get_experiment_model(artifact_id=artifact_id)

        return experiment_model

- `project`：。您可以在 Google Cloud console 的 [welcome](https://console.cloud.google.com/welcome) 頁面找到這些 ID。
- `location`：請參閱[可用位置清單](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations)。
- `artifact_id`：必要：現有模型的資源 ID。

### 取得實驗模型清單


[`get_experiment_models`](https://cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.ExperimentRun#google_cloud_aiplatform_ExperimentRun_get_experiment_models) 方法會取得記錄至特定實驗執行的所有 `ExperimentModel` 清單。

### Python

    from typing import List, Union

    from google.cloud import aiplatform


    def get_experiment_run_models_sample(
        run_name: str,
        experiment: Union[str, aiplatform.Experiment],
        project: str,
        location: str,
    ) -> List["ExperimentModel"]:  # noqa: F821
        experiment_run = aiplatform.ExperimentRun(
            run_name=run_name, experiment=experiment, project=project, location=location
        )

        return experiment_run.get_experiment_models()

- `run_name`：指定執行名稱。
- `experiment`：提供您的實驗名稱。您可以在 Google Cloud console 的區段導覽中選取「Experiments」，找到您的實驗清單。
- `project`：。您可以在 Google Cloud console 的 [welcome](https://console.cloud.google.com/welcome) 頁面找到這些 ID。
- `location`：請參閱[可用位置清單](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations)。

### 取得模型資訊


`get_model_info` 方法會傳回指定 `ExperimentModel` 執行個體的模型中繼資料，例如模型類別、框架類型。

### Python

    from typing import Any, Dict

    from google.cloud import aiplatform


    def get_model_info_sample(
        artifact_id: str,
        project: str,
        location: str,
    ) -> Dict[str, Any]:
        experiment_model = aiplatform.get_experiment_model(
            artifact_id=artifact_id, project=project, location=location
        )

        return experiment_model.get_model_info()

- `artifact_id`：必要：現有 `ExperimentModel` 的資源 ID。
- `project`：。您可以在 Google Cloud console 的 [welcome](https://console.cloud.google.com/welcome) 頁面找到這些 ID。
- `location`：請參閱[可用位置清單](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations)。

### 載入 `ExperimentModel`

### 載入模型

`load_experiment_model` 方法可協助您將 `ExperimentModel` 執行個體還原序列化回原始的 ML 模型。

### Python

    from typing import Union

    from google.cloud import aiplatform


    def load_experiment_model_sample(
        artifact_id: str,
        project: str,
        location: str,
    ) -> Union["sklearn.base.BaseEstimator", "xgb.Booster", "tf.Module"]:  # noqa: F821:
        experiment_model = aiplatform.get_experiment_model(
            artifact_id=artifact_id, project=project, location=location
        )

        return experiment_model.load_model()

- `artifact_id`：（必要）現有 `ExperimentModel` 的資源 ID。範例：`artifact_id="my-sklearn-model"`
- `project`：。您可以在 Google Cloud console 的 [welcome](https://console.cloud.google.com/welcome) 頁面找到這些 ID。
- `location`：請參閱[可用位置清單](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations)。

### 註冊 `ExperimentModel`

### 註冊已儲存的模型


`register_experiment_model` API 能以最少的設定，將被認定為最佳的模型註冊至 Gemini Enterprise Agent Platform Model Registry。此 API 會依據模型的框架與版本，自動選出[預先建構的預測容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/pre-built-containers.md.txt)。

### Python

    from google.cloud import aiplatform


    def register_experiment_model_sample(
        artifact_id: str,
        project: str,
        location: str,
        display_name: str,
    ) -> aiplatform.models.Model:
        experiment_model = aiplatform.get_experiment_model(
            artifact_id=artifact_id, project=project, location=location
        )

        return experiment_model.register_model(display_name=display_name)

- `artifact_id`：（必要）現有 `ExperimentModel` 的資源 ID。
- `project`：。您可以在 Google Cloud console 的 [welcome](https://console.cloud.google.com/welcome) 頁面找到這些 ID。
- `location`：請參閱[可用位置清單](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations)。
- `display_name`：選用。使用者為已註冊模型定義的名稱。

## 在 Google Cloud console 中查看實驗執行清單

1. 在 Google Cloud console 中，前往 **Experiments** 頁面。  
   [前往 Experiments](https://console.cloud.google.com/agent-platform/experiments)  
   隨即會出現實驗清單。
2. 選取您要查看的實驗。  
   隨即會出現執行清單。

![Agent Platform 實驗清單頁面](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/experiments/images/experiment-runs-list.png)

## 後續步驟

- [比較與分析執行](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/compare-analyze-runs.md.txt)

### 相關筆記本範例

- [比較在本機訓練與評估的模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/user-journey/uj-compare-models.md.txt)

### 部落格文章

- [Machine Learning Experiments in Gaming and Why it Matters](https://cloud.google.com/blog/topics/developers-practitioners/machine-learning-experiments-gaming-and-why-it-matters)
