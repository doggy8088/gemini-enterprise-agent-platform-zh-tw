---
title: "設定您的訓練指令碼"
original_title: "Configure Training Script"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/configure-training-script"
lastmod: "2026-11-20T00:25:09+00:00"
---

您的訓練指令碼必須設定為寫入
TensorBoard 記錄。對於現有的 TensorBoard 使用者來說，這不需要變更
您的模型訓練程式碼。

如要在 TensorFlow 2.x 中設定您的訓練指令碼，請建立一個
TensorBoard callback，並將 `log_dir` 變數設為任何
可連線至 Google Cloud 的位置。

接著將 TensorBoard callback 加入 TensorFlow `model.fit`
的 callbacks 清單中。

```python
import tensorflow as tf

def train_tensorflow_model_with_tensorboard(log_dir):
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
        log_dir=log_dir,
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

TensorBoard 記錄會在指定的目錄中建立，並可依照
[上傳 TensorBoard 記錄](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/tensorboard-upload-existing-logs.md.txt#one-time-logging)
的上傳說明，上傳至 Vertex AI TensorBoard 實驗。

如需更多範例，請參閱 [TensorBoard 開源文件](https://www.tensorflow.org/tensorboard/get_started)

## 後續步驟

- 查看自動記錄串流
  - [使用自訂訓練工作進行訓練](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/tensorboard-training.md.txt)
  - [使用 Gemini Enterprise Agent Platform Pipelines 進行訓練](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/tensorboard-with-pipelines.md.txt)
