---
title: "使用 TPU"
original_title: "Use TPU"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/use-tpu"
lastmod: "2026-11-20T00:25:38+00:00"
---

Google Cloud 提供可存取專為機器學習設計的加速器，稱為 [Tensor Processing Unit (TPU)](https://docs.cloud.google.com/tpu/docs/intro-to-tpu.md.txt)。TPU 經過最佳化，可加速機器學習模型的訓練與推論，適用於各種應用，包括自然語言處理、電腦視覺與語音辨識。

本頁說明如何將模型部署至 Gemini Enterprise Agent Platform 中的[單一主機](https://docs.cloud.google.com/tpu/docs/tpus-in-gke#single-host)
Cloud TPU v5e、v6e 或 TPU7x，以進行線上推論。

> [!NOTE]
> **注意：**多主機部署現已推出公開預覽版。詳情請參閱[使用 Saxml 在 Gemini Enterprise Agent Platform 上透過多主機 Cloud TPU 提供 Llama 3 開放模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/serve-llama3-with-saxml-tpu.md.txt)。

僅支援 [Cloud TPU version v5e, v6e,](https://docs.cloud.google.com/tpu/docs/tpu-inference.md.txt)
與 [TPU7x](https://docs.cloud.google.com/tpu/docs/tpu7x.md.txt)（`tpu7x-standard-4t` 機器類型）。
不支援其他 Cloud TPU 世代。

如要瞭解 Cloud TPU v5e、v6e 與 TPU7x 適用於哪些位置，請參閱
[位置](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt#region_considerations)。

## 匯入模型

如要在 Cloud TPU 上部署，您必須[將模型匯入 Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-registry/import-model.md.txt)
並將其設定為使用下列其中一種容器：

- [預先建置的最佳化 TensorFlow 執行階段容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/optimized-tensorflow-runtime.md.txt)，可使用 `nightly` 版本或 `2.15` 以上版本
- [預先建置的 PyTorch TPU 容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/pre-built-containers.md.txt#pytorch) `2.1` 以上版本
- 您自己的支援 TPU 的自訂容器

### 預先建置的最佳化 TensorFlow 執行階段容器

如要在 Cloud TPU 上匯入並執行
[TensorFlow `SavedModel`](https://www.tensorflow.org/guide/saved_model)，模型必須經過 TPU 最佳化。如果您的 TensorFlow
`SavedModel` 尚未經過 TPU 最佳化，您可以自動最佳化模型。請先匯入模型，Gemini Enterprise Agent Platform
便會使用自動分割演算法，最佳化您未經最佳化的模型。這種最佳化方式並非適用於所有模型。如果最佳化失敗，您
必須手動最佳化模型。

下列範例程式碼說明如何搭配自動分割使用自動模型最佳化：

```python
  model = aiplatform.Model.upload(
      display_name='TPU optimized model with automatic partitioning',
      artifact_uri="gs://model-artifact-uri",
      serving_container_image_uri="us-docker.pkg.dev/vertex-ai-restricted/prediction/tf_opt-tpu.2-15:latest",
      serving_container_args=[
      ]
  )
```

> [!NOTE]
> **注意：** **安全性最佳做法** ：當您指定的 `artifact_uri` 不是 Cloud Storage (`gs://`) 位置時，您必須將 `staging_bucket` 參數設為 Cloud Storage 位置，以協助確保完整資產隔離。

如需進一步瞭解如何匯入模型，請參閱[將模型匯入 Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-registry/import-model.md.txt)。

### 預先建置的 PyTorch 容器

在 Cloud TPU 上匯入並執行 PyTorch 模型的指示，與匯入並執行 PyTorch 模型的指示相同。

例如，[TorchServe for Cloud TPU v5e Inference](https://docs.cloud.google.com/tpu/docs/v5e-inference#torchserve)
接著，將模型構件上傳至您的 Cloud Storage 資料夾，並如以下所示上傳模型：

```python
model = aiplatform.Model.upload(
    display_name='DenseNet TPU model from SDK PyTorch 2.1',
    artifact_uri="gs://model-artifact-uri",
    serving_container_image_uri="us-docker.pkg.dev/vertex-ai/prediction/pytorch-tpu.2-1:latest",
    serving_container_args=[],
    serving_container_predict_route="/predictions/model",
    serving_container_health_route="/ping",
    serving_container_ports=[8080]
)
```

> [!NOTE]
> **注意：** **安全性最佳做法** ：當您指定的 `artifact_uri` 不是 Cloud Storage (`gs://`) 位置時，您必須將 `staging_bucket` 參數設為 Cloud Storage 位置，以協助確保完整資產隔離。

詳情請參閱[匯出 PyTorch 的模型構件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/exporting-model-artifacts.md.txt#pytorch)
以及教學筆記本[使用預先建置的容器提供 PyTorch 模型](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/prediction/pytorch_image_classification_with_prebuilt_serving_containers.ipynb)。

### 自訂容器

對於自訂容器，您的模型不一定要是 TensorFlow
模型，但必須經過 TPU 最佳化。如需瞭解如何製作經過 TPU
最佳化的模型，請參閱下列常見 ML 架構指南：

- [TensorFlow](https://www.tensorflow.org/guide/tpu)
- [PyTorch](https://github.com/pytorch/xla)
- [JAX/SAX](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/serve-gemma-with-saxml-tpu.md.txt)

如需瞭解如何在 Cloud TPU v5e 上提供使用 JAX、TensorFlow 或
PyTorch 訓練的模型，請參閱 [Cloud TPU v5e 推論](https://docs.cloud.google.com/tpu/docs/v5e-inference#inference-on-lite-pods)。

請確認您的自訂容器符合[自訂容器需求](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/custom-container-requirements.md.txt)。

您必須[提高鎖定的記憶體上限](https://docs.cloud.google.com/kubernetes-engine/docs/how-to/tpus.md.txt#privileged-mode)
，驅動程式才能透過直接記憶體存取 (DMA) 與 TPU 晶片通訊。
例如：

### 指令列

```bash
ulimit -l 68719476736
```

### Python

```python
import resource

resource.setrlimit(
    resource.RLIMIT_MEMLOCK,
    (
        68_719_476_736_000,  # soft limit
        68_719_476_736_000,  # hard limit
    ),
  )
```

接著，請參閱[使用自訂容器進行推論](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/use-custom-container.md.txt)
，瞭解如何使用自訂容器匯入模型。如果您有想要實作前置或後置處理邏輯，請考慮使用
[自訂推論常式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/custom-prediction-routines.md.txt)。

## 建立端點

為 Cloud TPU 建立端點的指示，與建立任何端點的指示相同。

例如，下列指令會建立 [`endpoint`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints.md.txt)
資源：

```python
endpoint = aiplatform.Endpoint.create(display_name='My endpoint')
```

回應中包含新端點的 ID，您會在後續步驟中使用。

如需進一步瞭解如何建立端點，請參閱
[將模型部署至端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/deployment.md.txt#deploy_a_model_to_an_endpoint)。

## 部署模型

將模型部署至 Cloud TPU 的指示，與部署任何模型的指示相同，差別在於您需要指定下列其中一種支援的 Cloud TPU 機器類型：

| 機器類型 | TPU 晶片數量 |
|---|---|
| `tpu7x-standard-4t` | 4 |
| `ct6e-standard-1t` | 1 |
| `ct6e-standard-4t` | 4 |
| `ct6e-standard-8t` | 8 |
| `ct5lp-hightpu-1t` | 1 |
| `ct5lp-hightpu-4t` | 4 |
| `ct5lp-hightpu-8t` | 8 |

TPU 加速器內建於機器類型中。您不需要指定加速器類型或加速器數量。

例如，下列指令會呼叫
[`deployModel`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints/deployModel.md.txt) 來部署模型：

```python
machine_type = 'ct5lp-hightpu-1t'

deployed_model = model.deploy(
    endpoint=endpoint,
    deployed_model_display_name='My deployed model',
    machine_type=machine_type,
    traffic_percentage=100,
    min_replica_count=1
    sync=True,
)
```

> [!NOTE]
> **注意：**目前不支援對使用 TPU 的部署進行[自動擴縮](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/deployment.md.txt#scaling)。系統一律使用 `minReplicaCount`，並會忽略已部署模型的 `maxReplicaCount`。

詳情請參閱[將模型部署至端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/deployment.md.txt#deploy_a_model_to_an_endpoint)。

## 取得線上推論

從 Cloud TPU 取得線上推論的操作說明，與[取得線上推論](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/get-online-predictions.md.txt)的操作說明相同。

例如，下列指令會呼叫
[`predict`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints/predict.md.txt) 傳送線上推論請求：

```python
deployed_model.predict(...)
```

對於自訂容器，請參閱自訂容器的[推論請求與回應需求](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/custom-container-requirements.md.txt#inference)。

## 確保容量

在大多數區域中，`TPU v5e, v6e, and TPU7x cores per region` 的
[自訂模型提供配額](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/quotas.md.txt#serving)
為 0。在部分區域中則有限制。

如要申請提高配額，請參閱
[申請調整配額](https://docs.cloud.google.com/docs/quotas/help/request_increase)。

## 定價

TPU 機器類型按小時計費，就像 Vertex Prediction 中的所有其他機器類型一樣。詳情
請參閱[推論定價](https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing#prediction-prices)。

## 後續步驟

- 瞭解如何[取得線上推論](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/get-online-predictions.md.txt)
