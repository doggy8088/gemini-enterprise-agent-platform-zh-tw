---
title: "匯出模型成品"
original_title: "Exporting model artifacts"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/exporting-model-artifacts"
lastmod: "2026-11-20T00:25:38+00:00"
---

Gemini Enterprise Agent Platform 提供
[預先建置容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/pre-built-containers.md.txt)，可針對使用下列機器學習 (ML) 架構訓練的模型提供推論與解釋服務：

- TensorFlow
- PyTorch
- XGBoost
- scikit-learn

如要使用其中一種預先建置容器，您必須將模型儲存為一個或多個符合該預先建置容器需求的*模型成品*。無論您的模型成品是否在 Agent Platform 上建立，這些需求都適用。

如果您使用[自訂容器來提供推論服務](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/use-custom-container.md.txt)，則不需要符合本頁的需求，但您仍然可以將其做為指引參考。

## 匯出至預先建置容器的架構專屬需求

視您計畫用於推論的 [ML 架構](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/pre-built-containers)而定，您必須以不同的格式匯出模型成品。以下各節說明每個 ML 架構可接受的模型格式。

### TensorFlow

如果您[使用 TensorFlow 訓練模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/pre-built-containers#tensorflow)，請將模型匯出為 [TensorFlow SavedModel 目錄](https://www.tensorflow.org/guide/saved_model)。

從 TensorFlow 訓練程式碼匯出 SavedModel 有幾種方式。以下清單說明適用於各種 TensorFlow API 的幾種方式：

- 如果您使用 Keras 進行訓練，請[使用 `tf.keras.Model.save` 匯出 SavedModel](https://www.tensorflow.org/guide/keras/save_and_serialize#whole-model_saving_loading)。

- 如果您使用 Estimator 進行訓練，請[使用 `tf.estimator.Estimator.export_saved_model` 匯出 SavedModel](https://www.tensorflow.org/guide/estimator#savedmodels_from_estimators)。

- 否則，請[使用 `tf.saved_model.save`](https://www.tensorflow.org/guide/saved_model#saving_a_custom_model)，或[使用 `tf.compat.v1.saved_model.SavedModelBuilder`](https://www.tensorflow.org/api_docs/python/tf/compat/v1/saved_model/builder)。

  如果您不是使用 Keras 或 Estimator，請務必在匯出 SavedModel 時[使用 `serve` 標記與 `serving_default` 簽名](https://www.tensorflow.org/tfx/serving/serving_basic#train_and_export_tensorflow_model)，以確保 Agent Platform 能使用您的模型成品提供推論服務。Keras 與 Estimator 會自動處理這一點。進一步瞭解[匯出期間指定簽名](https://www.tensorflow.org/guide/saved_model#specifying_signatures_during_export)。

如要使用這些成品提供推論服務，請建立一個 `Model`，並使用與您訓練時所用 TensorFlow 版本相符的[預先建置推論容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/pre-built-containers#tensorflow)。

#### TensorFlow 適用的 Vertex Explainable AI

如果您想從使用 TensorFlow 預先建置容器提供推論服務的 `Model` [取得解釋](https://docs.cloud.google.com/vertex-ai/docs/explainable-ai/overview.md.txt)，請參閱[匯出 TensorFlow 模型以供 Vertex Explainable AI 使用的額外需求](https://docs.cloud.google.com/vertex-ai/docs/explainable-ai/tensorflow#exporting)。

#### 為 TensorFlow 啟用伺服器端請求批次處理

如果您想為使用 TensorFlow 預先建置容器提供推論服務的 `Model` 啟用請求批次處理，請將 config/batching_parameters_config 包含在與 `saved_model.pb` 檔案相同的 Cloud Storage 目錄中。如要設定批次處理設定檔，請參閱 [TensorFlow 官方文件](https://www.tensorflow.org/tfx/serving/serving_config#batching_configuration)。

### PyTorch

您必須將模型成品封裝為模型封存檔（`.mar`）檔案。此封存檔必須包含處理常式指令碼（[預設](https://pytorch.org/serve/#default-handlers)或[自訂](https://pytorch.org/serve/custom_service.html)），用以定義模型處理推論請求的方式。對於更進階的工作流程，您應該考慮使用自訂容器，而不是依賴預先建置的 PyTorch 服務映像檔。

預先建置的 PyTorch 映像檔預期封存檔名稱為 `model.mar`，因此請務必在建立封存檔時將模型名稱設為「model」。

如需瞭解如何最佳化以 TorchServe 提供服務的 PyTorch 模型的記憶體使用量、延遲或輸送量，請參閱 [PyTorch 效能指南](https://github.com/pytorch/serve/blob/master/docs/performance_guide.md)。

### XGBoost

如果您使用 [XGBoost 預先建置容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/pre-built-containers.md.txt#xgboost)訓練模型，可以透過下列方式匯出訓練好的模型：

- 使用 [`xgboost.Booster` 的 `save_model` 方法](https://xgboost.readthedocs.io/en/latest/python/python_api.html#xgboost.Booster.save_model)匯出名為 `model.bst` 的檔案。
- 使用 [`joblib` 程式庫](https://joblib.readthedocs.io/en/latest/index.html)匯出名為 `model.joblib` 的檔案。

您的模型成品檔名必須與其中一個選項完全相符。

以下範例說明如何訓練並匯出模型：

> [!NOTE]
> **注意：**這些範例假設您在 Agent Platform 上訓練模型，並使用 [Agent Platform 設定的 `AIP_MODEL_DIR` 環境變數](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/code-requirements#environment-variables)。

### xgboost.Booster

```python
import os

from google.cloud import storage
from sklearn import datasets
import xgboost as xgb

digits = datasets.load_digits()
dtrain = xgb.DMatrix(digits.data, label=digits.target)
bst = xgb.train({}, dtrain, 20)

artifact_filename = 'model.bst'

# Save model artifact to local filesystem (doesn't persist)
local_path = artifact_filename
bst.save_model(local_path)

# Upload model artifact to Cloud Storage
model_directory = os.environ['AIP_MODEL_DIR']
storage_path = os.path.join(model_directory, artifact_filename)
blob = storage.blob.Blob.from_string(storage_path, client=storage.Client())
blob.upload_from_filename(local_path)
```

### joblib

```python
import os

from google.cloud import storage
from sklearn import datasets
import joblib
import xgboost as xgb

digits = datasets.load_digits()
dtrain = xgb.DMatrix(digits.data, label=digits.target)
bst = xgb.train({}, dtrain, 20)

artifact_filename = 'model.joblib'

# Save model artifact to local filesystem (doesn't persist)
local_path = artifact_filename
joblib.dump(bst, local_path)

# Upload model artifact to Cloud Storage
model_directory = os.environ['AIP_MODEL_DIR']
storage_path = os.path.join(model_directory, artifact_filename)
blob = storage.blob.Blob.from_string(storage_path, client=storage.Client())
blob.upload_from_filename(local_path)
```

如要使用此成品提供推論服務，請建立一個 `Model`，並使用與您訓練時所用 XGBoost 版本相符的[預先建置推論容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/pre-built-containers#xgboost)。

### scikit-learn

如果您[使用 `scikit-learn` 預先建置模型訓練模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/pre-built-containers#scikit-learn)，可以使用 [`joblib` 程式庫](https://joblib.readthedocs.io/en/latest/index.html)匯出名為 `model.joblib` 的檔案。

您的模型成品檔名必須與其中一個選項完全相符。您可以匯出標準的 scikit-learn 估計器或 [scikit-learn 管線](https://scikit-learn.org/stable/modules/compose.html)。

以下範例說明如何訓練並匯出模型：

> [!NOTE]
> **注意：**這些範例假設您在 Agent Platform 上訓練模型，並使用 [Agent Platform 設定的 `AIP_MODEL_DIR` 環境變數](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/code-requirements#environment-variables)。

### joblib

```python
import os

from google.cloud import storage
from sklearn import datasets
from sklearn.ensemble import RandomForestClassifier
import joblib

digits = datasets.load_digits()
classifier = RandomForestClassifier()
classifier.fit(digits.data, digits.target)

artifact_filename = 'model.joblib'

# Save model artifact to local filesystem (doesn't persist)
local_path = artifact_filename
joblib.dump(classifier, local_path)

# Upload model artifact to Cloud Storage
model_directory = os.environ['AIP_MODEL_DIR']
storage_path = os.path.join(model_directory, artifact_filename)
blob = storage.blob.Blob.from_string(storage_path, client=storage.Client())
blob.upload_from_filename(local_path)
```

如要使用此成品提供推論服務，請建立一個 `Model`，並使用與您訓練時所用 scikit-learn 版本相符的[預先建置推論容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/pre-built-containers#scikit-learn)。

## 後續步驟

- 閱讀[訓練程式碼的額外需求](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/code-requirements)，瞭解在 Agent Platform 上執行無伺服器訓練時必須考量的事項。

- 瞭解如何[建立自訂 `TrainingPipeline` 資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-training-pipeline)，以執行自訂訓練程式碼，並從產生的模型成品建立 `Model`。

- 瞭解如何從 Cloud Storage 中的模型成品[匯入 `Model`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-registry/import-model.md.txt)。這適用於使用 [`CustomJob` 資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-custom-job)或 [`HyperparameterTuningJob` 資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/using-hyperparameter-tuning)建立的模型成品，以及在 Agent Platform 之外訓練的模型成品。
