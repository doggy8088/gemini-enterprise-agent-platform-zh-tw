---
title: "TensorBoard Profiler"
original_title: "TensorBoard profiler"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/tensorboard-profiler"
lastmod: "2026-11-20T00:25:09+00:00"
---

> [!NOTE]
> 如要查看如何剖析模型訓練效能的範例，請在下列其中一個環境中執行「Profile model training performance using Cloud Profiler in custom training with prebuilt container」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)在 Colab 中開啟](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/tensorboard/tensorboard_profiler_custom_training_with_prebuilt_container.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)在 Colab Enterprise 中開啟](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Ftensorboard%2Ftensorboard_profiler_custom_training_with_prebuilt_container.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)在 Agent Platform Workbench 中開啟](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/vertex-ai-samples/main/notebooks/official/tensorboard/tensorboard_profiler_custom_training_with_prebuilt_container.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/tensorboard/tensorboard_profiler_custom_training_with_prebuilt_container.ipynb)

本頁說明如何啟用 [Cloud Profiler](https://github.com/googleapis/python-aiplatform/tree/main/google/cloud/aiplatform/training_utils/cloud_profiler)，以便為您的無伺服器訓練工作偵錯模型訓練效能。

訓練模型可能需要大量的運算資源。Profiler 可協助您瞭解訓練作業的資源消耗情形，進而監控並最佳化模型訓練效能。掌握這些資訊後，您就能找出並修正效能瓶頸，以更快、更便宜的方式訓練模型。

## 開始之前

- 確認您使用的是 TensorFlow 2.4 或更新版本。
- 安裝含有 `cloud_profiler` 外掛程式的 [Agent Platform SDK](https://github.com/googleapis/python-aiplatform)。請在您的本機 Docker 容器中執行：

      pip install google-cloud-aiplatform[cloud_profiler]

- 您必須擁有 Vertex AI TensorBoard 執行個體。操作說明請參閱[建立 Vertex AI TensorBoard 執行個體](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/tensorboard-setup.md.txt#create-tensorboard-instance)。
- 您必須擁有具備 `roles/storage.admin` 和 `roles/aiplatform.user` 角色的服務帳戶。操作說明請參閱[建立具備必要權限的服務帳戶](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/tensorboard-setup.md.txt#create-service-account)。
- 您必須擁有用於存放 Vertex AI TensorBoard 記錄檔的 Cloud Storage 儲存桶。操作說明請參閱[建立用於存放 Vertex AI TensorBoard 記錄檔的 Cloud Storage 儲存桶](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/tensorboard-setup.md.txt#create_storage_bucket)。

## 啟用 Profiler

如要為訓練工作啟用 Profiler，請將下列內容加入您的訓練指令碼：

1. 在頂層 import 區段中加入 `cloud_profiler` 匯入陳述式：

   ```python
   from google.cloud.aiplatform.training_utils import cloud_profiler
   ```
2. 加入下列陳述式，初始化 `cloud_profiler` 外掛程式：

   ```python
   cloud_profiler.init()
   ```

#### 範例

以下是訓練指令碼範例：

```python
#!/usr/bin/env python

import tensorflow as tf
import argparse
import os
from google.cloud.aiplatform.training_utils import cloud_profiler
import time

"""Train an mnist model and use cloud_profiler for profiling."""

def _create_model():
    model = tf.keras.models.Sequential(
        [
            tf.keras.layers.Flatten(input_shape=(28, 28)),
            tf.keras.layers.Dense(128, activation="relu"),
            tf.keras.layers.Dropout(0.2),
            tf.keras.layers.Dense(10),
        ]
    )
    return model

def main(args):
    strategy = None
    if args.distributed:
        strategy = tf.distribute.MultiWorkerMirroredStrategy()

    mnist = tf.keras.datasets.mnist

    (x_train, y_train), (x_test, y_test) = mnist.load_data()
    x_train, x_test = x_train / 255.0, x_test / 255.0

    if args.distributed:
        strategy = tf.distribute.MultiWorkerMirroredStrategy()
        with strategy.scope():
            model = _create_model()
            model.compile(
                optimizer="adam",
                loss=tf.keras.losses.sparse_categorical_crossentropy,
                metrics=["accuracy"],
            )
    else:
        model = _create_model()
        model.compile(
            optimizer="adam",
            loss=tf.keras.losses.sparse_categorical_crossentropy,
            metrics=["accuracy"],
        )

    # Initialize the profiler.
    cloud_profiler.init()

    # Use AIP_TENSORBOARD_LOG_DIR to update where logs are written to.
    tensorboard_callback = tf.keras.callbacks.TensorBoard(
        log_dir=os.environ["AIP_TENSORBOARD_LOG_DIR"], histogram_freq=1
    )

    model.fit(
        x_train,
        y_train,
        epochs=args.epochs,
        verbose=0,
        callbacks=[tensorboard_callback],
    )
if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--epochs", type=int, default=100, help="Number of epochs to run model."
    )
    parser.add_argument(
        "--distributed", action="store_true", help="Use MultiWorkerMirroredStrategy"
    )
    args = parser.parse_args()
    main(args)
```

## 存取 Profiler 資訊主頁

設定訓練指令碼以啟用 Profiler 後，請[使用 Vertex AI TensorBoard 執行個體執行訓練指令碼](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/tensorboard-training.md.txt#create_custom_training_job)。

請確認訓練指令碼中有下列設定：

- 將 `BASE_OUTPUT_DIR:` 設為您要存放訓練指令碼所產生的 Vertex AI TensorBoard 記錄檔的 Cloud Storage 儲存桶。
- 將 `'serviceAccount':` 設為您建立的服務帳戶，該帳戶具備 `roles/storage.admin` 和 `roles/aiplatform.user` 角色。
- 將 `'tensorboard':` 設為您要搭配此訓練工作使用的 Vertex AI TensorBoard 執行個體的完整名稱。完整名稱的格式如下：

      projects/PROJECT_NUMBER_OR_ID/locations/REGION/tensorboards/TENSORBOARD_INSTANCE_ID

您可以透過下列兩種方式，在 Google Cloud 控制台中存取 Profiler 資訊主頁：

- 從「Custom jobs」頁面。
- 從「Experiments」頁面。

#### 透過「Custom jobs」頁面存取 Profiler 資訊主頁

即使訓練工作處於 **Finished** 狀態，您也可以使用這個方法存取 Profiler 資訊主頁。

1. 在 Google Cloud 控制台中，前往**訓練**頁面上的 **Custom jobs** 分頁。

   [前往 **Custom jobs**](https://console.cloud.google.com/agent-platform/training/custom-jobs)
2. 按一下您剛建立的訓練工作名稱，前往工作詳細資料頁面。

3. 按一下 **Open TensorBoard**。

4. 按一下 **Profile** 分頁。

#### 透過「Experiments」頁面存取 Profiler 資訊主頁

只有在訓練工作處於 **Running** 狀態時，才能使用這個方法存取 Profiler 資訊主頁。

1. 在 Google Cloud 控制台中，前往 Vertex AI Experiments 頁面。

   [前往 Vertex AI Experiments](https://console.cloud.google.com/agent-platform/experiments)
2. 選取您剛建立的訓練工作所在的區域。

3. 按一下訓練工作名稱旁邊的 **Open TensorBoard**。

4. 按一下 **Profile** 分頁。

## 擷取剖析工作階段

如要擷取剖析工作階段，您的訓練工作必須處於 **Running** 狀態。請在 Vertex AI TensorBoard 執行個體的 **Profile** 分頁中執行下列步驟：

1. 按一下 **Capture profile**。
2. 在 **Profile Service URL(s) or TPU name** 欄位中輸入：

       workerpool0-0

3. 針對 **Address type**，選取 **IP address**。

4. 按一下 **Capture**。

## 筆記本

> [!NOTE]
> 如要查看如何剖析模型訓練效能的範例，請在您選擇的環境中執行下列筆記本：
>
> - 「Profile model training performance using Cloud Profiler」：
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)在 Colab 中開啟](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/tensorboard/tensorboard_profiler_custom_training.ipynb)
>
>
>   \|
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)在 Colab Enterprise 中開啟](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Ftensorboard%2Ftensorboard_profiler_custom_training.ipynb)
>
>
>   \|
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)在 Agent Platform Workbench 中開啟](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/vertex-ai-samples/main/notebooks/official/tensorboard/tensorboard_profiler_custom_training.ipynb)
>
>
>   \|
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/tensorboard/tensorboard_profiler_custom_training.ipynb)
> - 「Profile model training performance using Cloud Profiler in custom training with prebuilt container」：
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)在 Colab 中開啟](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/tensorboard/tensorboard_profiler_custom_training_with_prebuilt_container.ipynb)
>
>
>   \|
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)在 Colab Enterprise 中開啟](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Ftensorboard%2Ftensorboard_profiler_custom_training_with_prebuilt_container.ipynb)
>
>
>   \|
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)在 Agent Platform Workbench 中開啟](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/vertex-ai-samples/main/notebooks/official/tensorboard/tensorboard_profiler_custom_training_with_prebuilt_container.ipynb)
>
>
>   \|
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/tensorboard/tensorboard_profiler_custom_training_with_prebuilt_container.ipynb)

## 後續步驟

- 請參閱 [Tensorflow Profiler 文件](https://www.tensorflow.org/guide/profiler)，瞭解剖析器工具及其用法，藉此最佳化模型效能。
