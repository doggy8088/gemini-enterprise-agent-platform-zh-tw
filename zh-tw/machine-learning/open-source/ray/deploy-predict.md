---
title: "部署與預測"
original_title: "Deploy and predict"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/open-source/ray/deploy-predict"
lastmod: "2026-11-20T00:25:16+00:00"
---

> [!NOTE]
> 如要查看在 Ray on 上開始使用 PyTorch 的範例，請在下列其中一個環境中執行「Get started with PyTorch on Ray on 」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)Open in Colab](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/ray_on_vertex_ai/get_started_with_pytorch_rov.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)Open in Colab Enterprise](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fray_on_vertex_ai%2Fget_started_with_pytorch_rov.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)Open
> in Agent Platform Workbench](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/vertex-ai-samples/main/notebooks/official/ray_on_vertex_ai/get_started_with_pytorch_rov.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)View on GitHub](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/ray_on_vertex_ai/get_started_with_pytorch_rov.ipynb)

在 Gemini Enterprise Agent Platform 上的 Ray 叢集上訓練模型後，請依照下列流程部署模型，以處理線上推論請求：

> [!NOTE]
> **注意：** 如要從已訓練的模型取得批次推論，請依照下列流程：將模型上傳至 Model Registry，然後依照[從自訂訓練模型取得批次推論](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/get-batch-predictions.md.txt)的操作說明進行。

- 從 [Ray 檢查點](https://docs.ray.io/en/latest/tune/tutorials/tune-trial-checkpoints.html)匯出模型。

- 將模型上傳至 [Model Registry](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-registry/introduction.md.txt)。

- 將模型部署至端點。

- 提出推論請求。

開始之前，請務必閱讀 [Ray on Agent Platform 總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/open-source/ray.md.txt)，並[設定](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/open-source/ray/set-up.md.txt)所有需要的必要工具。

本節中的步驟假設您在互動式 Python 環境中使用 Ray on Agent Platform SDK。

## Gemini Enterprise Agent Platform 線上推論與 Ray 推論的比較

| 功能 | [Gemini Enterprise Agent Platform 線上推論](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/open-source/ray/deploy-predict.md.txt)（建議使用） | Ray 推論 (Ray Serve) |
|---|---|---|
| 擴充性 | 依據流量自動調整規模（即使是 LLM 模型也具有高度擴充性） | 透過分散式後端與自訂資源管理實現高度擴充性 |
| 基礎架構管理 | 由 Google Cloud 完整代管，營運負擔較低 | 需要在您的基礎架構或 Kubernetes 叢集上進行較多手動設定與管理 |
| API／支援的功能 | REST 與 gRPC API、線上與批次推論、可解釋性功能、批次處理、快取、串流 | REST 與 gRPC API、即時與批次推論、模型組合、批次處理、快取、串流 |
| 模型格式 | 支援 TensorFlow、PyTorch、scikit-learn、XGBoost 等各種框架，可使用預先建置的容器或任何自訂容器 | 支援 TensorFlow、PyTorch、scikit-learn 等各種框架。 |
| 易用性 | 設定與管理較為容易，並與其他 Gemini Enterprise Agent Platform 功能整合 | 更具彈性且可自訂，但需要更深入瞭解 Ray |
| 成本 | 成本取決於機器類型、加速器與副本數 | 成本取決於您的基礎架構選擇 |
| 專門功能 | 模型監控、A/B 測試、流量拆分、Gemini Enterprise Agent Platform Model Registry 與 Gemini Enterprise Agent Platform Pipelines 整合 | 進階模型組合、集成模型、自訂推論邏輯、與 Ray 生態系整合 |

## 匯入並初始化 Ray on Agent Platform 用戶端

如果您已連線至 Gemini Enterprise Agent Platform 上的 Ray 叢集，請重新啟動核心並執行下列程式碼。`runtime_env` 變數在連線時是必要的，用於執行線上推論指令。

```python
import ray
import vertexai

# The CLUSTER_RESOURCE_NAME is the one returned from vertex_ray.create_ray_cluster.
address = 'vertex_ray://{}'.format(CLUSTER_RESOURCE_NAME)

# Initialize Agent Platform to retrieve projects for downstream operations.
vertexai.init(staging_bucket=BUCKET_URI)

# Shutdown cluster and reconnect with required dependencies in the runtime_env.
ray.shutdown()
```

其中：

- <var translate="no">CLUSTER_RESOURCE_NAME</var>：Ray on Agent Platform 叢集的完整資源名稱，在您的專案中必須是唯一的。

- <var translate="no">BUCKET_URI</var> 是用來儲存模型構件的 Cloud Storage 值區。

## 訓練模型並將其匯出至 Model Registry

從 Ray 檢查點匯出 Gemini Enterprise Agent Platform 模型，並將模型上傳至 Model Registry。

### TensorFlow

```python
import numpy as np
from ray.air import session, CheckpointConfig, ScalingConfig
from ray.air.config import RunConfig
from ray.train import SyncConfig
from ray.train.tensorflow import TensorflowCheckpoint, TensorflowTrainer
from ray import train
import tensorflow as tf

from vertex_ray.predict import tensorflow

# Required dependencies at runtime
runtime_env = {
  "pip": [
      "ray==2.47.1", # pin the Ray version to prevent it from being overwritten
      "tensorflow",
      "IPython",
      "numpy",
  ],
}

# Initialize  Ray on Agent Platform client for remote cluster connection
ray.init(address=address, runtime_env=runtime_env)

# Define a TensorFlow model.

def create_model():
  model = tf.keras.Sequential([tf.keras.layers.Dense(1, activation="linear", input_shape=(4,))])
  model.compile(optimizer="Adam", loss="mean_squared_error", metrics=["mse"])
  return model

def train_func(config):
  n = 100
  # Create a fake dataset
  # data   : X - dim = (n, 4)
  # target : Y - dim = (n, 1)
  X = np.random.normal(0, 1, size=(n, 4))
  Y = np.random.uniform(0, 1, size=(n, 1))

  strategy = tf.distribute.experimental.MultiWorkerMirroredStrategy()
  with strategy.scope():
      model = create_model()
      print(model)

  for epoch in range(config["num_epochs"]):
      model.fit(X, Y, batch_size=20)
      tf.saved_model.save(model, "temp/my_model")
      checkpoint = TensorflowCheckpoint.from_saved_model("temp/my_model")
      train.report({}, checkpoint=checkpoint)

trainer = TensorflowTrainer(
  train_func,
  train_loop_config={"num_epochs": 5},
  scaling_config=ScalingConfig(num_workers=1),
  run_config=RunConfig(
      storage_path=f'{BUCKET_URI}/ray_results/tensorflow',
      checkpoint_config=CheckpointConfig(
          num_to_keep=1  # Keep all checkpoints.
      ),
      sync_config=SyncConfig(
          sync_artifacts=True,
      ),
  ),
)

# Train the model.
result = trainer.fit()

# Register the trained model to Model Registry.
vertex_model = tensorflow.register_tensorflow(
  result.checkpoint,
)
```

### sklearn

```python
from vertex_ray.predict import sklearn
from ray.train.sklearn import SklearnCheckpoint

vertex_model = sklearn.register_sklearn(
  result.checkpoint,
)
```

### XGBoost

```python
from vertex_ray.predict import xgboost
from ray.train.xgboost import XGBoostTrainer

# Initialize  Ray on Agent Platform client for remote cluster connection
ray.init(address=address, runtime_env=runtime_env)

# Define an XGBoost model.
train_dataset = ray.data.from_pandas(
pd.DataFrame([{"x": x, "y": x + 1} for x in range(32)]))

run_config = RunConfig(
storage_path=f'{BUCKET_URI}/ray_results/xgboost',
checkpoint_config=CheckpointConfig(
    num_to_keep=1  # Keep all checkpoints.
),
sync_config=SyncConfig(sync_artifacts=True),
)

trainer = XGBoostTrainer(
label_column="y",
params={"objective": "reg:squarederror"},
scaling_config=ScalingConfig(num_workers=3),
datasets={"train": train_dataset},
run_config=run_config,
)
# Train the model.
result = trainer.fit()

# Register the trained model to Model Registry.
vertex_model = xgboost.register_xgboost(
result.checkpoint,
)
```

### PyTorch

- 將 Ray 檢查點轉換為模型。

- 建置 `model.mar`。

- 使用 `model.mar` 建立 LocalModel。

- 上傳至 Model Registry。

> [!NOTE]
> 如要查看在 Vertex AI 上開始使用 Ray 的範例，請在下列其中一個環境中執行「Get started with Ray on 」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)Open in Colab](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/ray_on_vertex_ai/get_started_with_pytorch_rov.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)Open in Colab Enterprise](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fray_on_vertex_ai%2Fget_started_with_pytorch_rov.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)Open
> in Agent Platform Workbench](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/vertex-ai-samples/main/notebooks/official/ray_on_vertex_ai/get_started_with_pytorch_rov.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)View on GitHub](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/ray_on_vertex_ai/get_started_with_pytorch_rov.ipynb)

## 將模型部署至線上端點以進行推論

將模型部署至線上端點。詳情請參閱[將模型部署至端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/deployment.md.txt)。

```python
DEPLOYED_NAME = model.display_name + "-endpoint"
TRAFFIC_SPLIT = {"0": 100}
MACHINE_TYPE = "n1-standard-4"

endpoint = vertex_model.deploy(
    deployed_model_display_name=DEPLOYED_NAME,
    traffic_split=TRAFFIC_SPLIT,
    machine_type=MACHINE_TYPE,
)
```

其中：

- （選用）<var translate="no">DEPLOYED_NAME</var>：已部署模型的顯示名稱。如果您在建立時未提供名稱，系統會使用模型的 `display_name`。

- （選用）<var translate="no">TRAFFIC_SPLIT</var>：從已部署模型的 ID 對應到應轉送至該已部署模型的端點流量百分比。如果已部署模型的 ID 未列在這個對應表中，該模型就不會收到流量。流量百分比值加總必須為 100；如果端點目前不接受任何流量，對應表必須為空。正在部署的模型的鍵為 `"0"`。例如 `{"0": 100}`。

- （選用）<var translate="no">MACHINE_TYPE</var>：[指定運算資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/configure-compute.md.txt#specify)。

## 提出推論請求

將推論請求傳送至端點。詳情請參閱[從自訂訓練模型取得線上推論](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/get-online-predictions.md.txt)。

```python
pred_request = [
    [ 1.7076793 , 0.23412449, 0.95170785, -0.10901471],
    [-0.81881499, 0.43874669, -0.25108584, 1.75536031]
]

endpoint.predict(pred_request)
```

您應該會看到類似下列的輸出：

```python
Prediction(predictions=[0.7891440987586975, 0.5843208432197571],
 deployed_model_id='3829557218101952512',
 model_version_id='1',
 model_resource_name='projects/123456789/locations/us-central1/models/123456789101112',
 explanations=None)
```

## 後續步驟

- [查看 Gemini Enterprise Agent Platform 上 Ray 叢集的日誌](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/open-source/ray/view-logs.md.txt)

- [刪除 Ray 叢集](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/open-source/ray/delete-cluster.md.txt)
