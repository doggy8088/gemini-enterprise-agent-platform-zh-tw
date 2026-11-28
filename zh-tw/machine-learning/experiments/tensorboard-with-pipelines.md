---
title: "將 TensorBoard 用於管線"
original_title: "Tensorboard With Pipelines"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/tensorboard-with-pipelines"
lastmod: "2026-11-20T00:25:38+00:00"
---

> [!NOTE]
> 如需查看 TensorBoard 與管線整合的範例，
> 請在下列任一環境中執行「 TensorBoard integration with Pipelines」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)Open in Colab](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/tensorboard/tensorboard_vertex_ai_pipelines_integration.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)Open in Colab Enterprise](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Ftensorboard%2Ftensorboard_vertex_ai_pipelines_integration.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)Open
> in Agent Platform Workbench](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/vertex-ai-samples/main/notebooks/official/tensorboard/tensorboard_vertex_ai_pipelines_integration.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)View on GitHub](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/tensorboard/tensorboard_vertex_ai_pipelines_integration.ipynb)

您的訓練程式碼可以封裝成自訂訓練元件，並在管線工作中執行。
TensorBoard 記錄檔會自動串流至您的
Vertex AI TensorBoard 實驗。
您可以利用這項整合功能近乎即時地監控訓練，
因為 Vertex AI TensorBoard 會在記錄檔寫入 Cloud Storage 時
即時串流 Vertex AI TensorBoard 記錄檔。

初始設定請參閱
[設定 Vertex AI TensorBoard](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/tensorboard-setup.md.txt)。

### 訓練指令碼所需的變更

您必須將訓練指令碼設定為把 TensorBoard 記錄檔寫入
Cloud Storage 值區，Gemini Enterprise Agent Platform Training
Service 會透過預先定義的環境變數 `AIP_TENSORBOARD_LOG_DIR`
自動提供該值區的位置。

通常的做法是將 `os.environ['AIP_TENSORBOARD_LOG_DIR']`
作為記錄目錄，提供給開放原始碼 TensorBoard 記錄寫入 API。
`AIP_TENSORBOARD_LOG_DIR` 的位置通常以 `staging_bucket`
變數設定。

如需在 TensorFlow 2.x 中設定訓練指令碼，請建立 TensorBoard
callback，並將 `log_dir` 變數設為 `os.environ['AIP_TENSORBOARD_LOG_DIR']`。
接著將 TensorBoard callback 加入 TensorFlow `model.fit` 的 callbacks
清單中。

```
  tensorboard_callback = tf.keras.callbacks.TensorBoard(
       log_dir=os.environ['AIP_TENSORBOARD_LOG_DIR'],
       histogram_freq=1
  )
  
  model.fit(
       x=x_train,
       y=y_train,
       epochs=epochs,
       validation_data=(x_test, y_test),
       callbacks=[tensorboard_callback],
  )
  
```

進一步瞭解 [Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/code-requirements.md.txt#environment-variables)
如何在您的自訂訓練環境中設定環境變數。

### 建置並執行管線

下列範例示範如何使用 Kubeflow Pipelines DSL 套件建置並執行管線。
如需更多範例與詳細資訊，請參閱
[Agent Platform Pipelines
文件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/introduction)。

#### 建立訓練元件

將您的訓練程式碼封裝成自訂元件，並確認程式碼
已設定為把 TensorBoard 記錄檔寫入 Cloud Storage 值區。
如需更多範例，請參閱[建置您自己的管線元件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/build-own-components.md.txt)。

```python
from kfp.v2.dsl import component

@component(
    base_image="tensorflow/tensorflow:latest",
    packages_to_install=["tensorflow_datasets"],
)
def train_tensorflow_model_with_tensorboard():
    import datetime, os
    import tensorflow as tf

    (x_train, y_train), (x_test, y_test) = tf.keras.datasets.mnist.load_data()
    x_train, x_test = x_train / 255.0, x_test / 255.0

    def create_model():
        return tf.keras.models.Sequential(
            [
                tf.keras.layers.Flatten(input_shape=(28, 28)),
                tf.keras.layers.Dense(512, activation="relu"),
            ]
        )

    model = create_model()
    model.compile(
        optimizer="adam",
        loss="sparse_categorical_crossentropy",
        metrics=["accuracy"]
    )

    tensorboard_callback = tf.keras.callbacks.TensorBoard(
        log_dir=os.environ['AIP_TENSORBOARD_LOG_DIR'],
        histogram_freq=1
    )

    model.fit(
        x=x_train,
        y=y_train,
        epochs=5,
        validation_data=(x_test, y_test),
        callbacks=[tensorboard_callback],
    )
```

#### 建置並編譯管線

在 `create_custom_training_job_op_from_component` 中指定元件規格，
即可從您建立的元件建立自訂訓練工作。
將 `tensorboard_resource_name` 設為您的 TensorBoard 執行個體，
並將 `staging_bucket` 設為在 API 呼叫期間暫存構件（包括 TensorBoard 記錄檔）的位置。

接著，建置包含此工作的管線，並將管線編譯為
JSON 檔案。

如需更多範例與資訊，請參閱
[自訂工作元件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/customjob-component.md.txt)與
[建置管線](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/build-pipeline.md.txt)。

```python
from kfp.v2 import compiler
from google_cloud_pipeline_components.v1.custom_job.utils import \
    create_custom_training_job_op_from_component
from kfp.v2 import dsl

def create_tensorboard_pipeline_sample(
    project, location, staging_bucket, display_name, service_account, experiment, tensorboard_resource_name
):

    @dsl.pipeline(
        pipeline_root=f"{staging_bucket}/pipeline_root",
        name=display_name,
    )
    def pipeline():
        custom_job_op = create_custom_training_job_op_from_component(
            component_spec=train_tensorflow_model_with_tensorboard,
            tensorboard=tensorboard_resource_name,
            base_output_directory=staging_bucket,
            service_account=service_account,
        )
        custom_job_op(project=project, location=location)

    compiler.Compiler().compile(
        pipeline_func=pipeline, package_path=f"{display_name}.json"
    )
```

#### 提交 Gemini Enterprise Agent Platform 管線

使用 Agent Platform SDK for Python 提交您的管線。如需更多資訊，
請參閱[執行管線](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/run-pipeline.md.txt#vertex-ai-sdk-for-python)。

### Python

    from typing import Any, Dict, Optional

    from google.cloud import aiplatform


    def log_pipeline_job_to_experiment_sample(
        experiment_name: str,
        pipeline_job_display_name: str,
        template_path: str,
        pipeline_root: str,
        project: str,
        location: str,
        parameter_values: Optional[Dict[str, Any]] = None,
    ):
        aiplatform.init(project=project, location=location)

        pipeline_job = aiplatform.PipelineJob(
            display_name=pipeline_job_display_name,
            template_path=template_path,
            pipeline_root=pipeline_root,
            parameter_values=parameter_values,
        )

        pipeline_job.submit(experiment=experiment_name)

- `experiment_name`：為您的實驗提供名稱。
- `pipeline_job_display_name`：管線工作的顯示名稱。
- `template_path`：已編譯管線範本的路徑。
- `pipeline_root`：指定您的管線服務帳戶可存取的 Cloud Storage URI。管線執行的構件會儲存在管線根目錄中。
- `parameter_values`：要傳遞給此次執行的管線參數。例如，建立一個 `dict()`，以參數名稱作為字典鍵、參數值作為字典值。
- `project`：. 要執行管線的 Google Cloud 專案。您可以在 Google Cloud console 的 [welcome](https://console.cloud.google.com/welcome) 頁面找到您的 ID。  
- `location`：執行管線的位置。這應與您使用的 TensorBoard 執行個體位於相同位置。

## 後續步驟

- 查看您的結果：[查看 Gemini Enterprise Agent Platform Pipelines 的 TensorBoard](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/tensorboard-view.md.txt#vertex-ai-pipelines)。
- 瞭解如何使用 [Cloud Profiler](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/tensorboard-profiler.md.txt) 最佳化自訂訓練工作的效能。