---
title: "最佳化 TensorFlow 執行階段"
original_title: "Optimized TensorFlow runtime"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/optimized-tensorflow-runtime"
lastmod: "2026-11-20T00:25:30+00:00"
---

> [!NOTE]
> To learn more,
> run the "Deploy a T5x base model on inferences using the optimized TensorFlow runtime" notebook in one of the following
> environments:
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)Open in Colab](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/community/vertex_endpoints/optimized_tensorflow_runtime/t5x_base_optimized_online_prediction.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)Open in Colab Enterprise](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fcommunity%2Fvertex_endpoints%2Foptimized_tensorflow_runtime%2Ft5x_base_optimized_online_prediction.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)Open
> in Agent Platform Workbench](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/vertex-ai-samples/main/notebooks/community/vertex_endpoints/optimized_tensorflow_runtime/t5x_base_optimized_online_prediction.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)View on GitHub](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/community/vertex_endpoints/optimized_tensorflow_runtime/t5x_base_optimized_online_prediction.ipynb)

最佳化 TensorFlow 執行階段會將模型最佳化，以比開放原始碼的[預先建置 TensorFlow Serving 容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/pre-built-containers.md.txt#tensorflow "prebuilt TensorFlow Serving containers")更快、成本更低的方式提供推論。最佳化 TensorFlow 執行階段會運用 Google 的專有技術與開放原始碼技術來達成這一點。

機器學習（ML）模型越大，提供服務的成本可能越高。使用最佳化 TensorFlow 執行階段時，相較於使用開放原始碼的 TensorFlow 執行階段，提供 ML 模型的成本與推論速度都可能更低。若要在使用 Gemini Enterprise Agent Platform 時運用最佳化 TensorFlow 執行階段，您不需要修改程式碼，只需選擇使用該執行階段的提供容器映像檔即可。

最佳化 TensorFlow 執行階段可向下相容於[預先建置 TensorFlow Serving 容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/pre-built-containers.md.txt#tensorflow "prebuilt TensorFlow Serving containers")。如果您使用預先建置的容器執行 TensorFlow 模型，只需少量工作即可切換到最佳化 TensorFlow 執行階段容器。

雖然使用最佳化 TensorFlow 執行階段時模型效能會提升，但不同類型的模型，其效能影響的程度可能有所不同。

## 最佳化 TensorFlow 執行階段總覽

最佳化 TensorFlow 執行階段運用模型最佳化與新的 Google 專有技術，相較於開放原始碼的[預先建置 TensorFlow Serving 容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/pre-built-containers.md.txt#tensorflow "prebuilt TensorFlow Serving containers")，可提升推論速度並降低成本。

最佳化會在 Gemini Enterprise Agent Platform 上傳模型時、執行之前進行。將模型部署到端點後，最佳化記錄會加入推論記錄中。您可以使用這些記錄來排解最佳化期間可能發生的問題。

以下主題說明最佳化 TensorFlow 執行階段中的最佳化改進。

### 模型最佳化

最佳化 TensorFlow 執行階段包含下列三種模型最佳化。

#### 模型 XLA 預先編譯

當 TensorFlow 模型執行時，所有運算都會個別執行。執行個別運算會產生少量額外負擔。最佳化 TensorFlow 執行階段可以運用 [XLA](https://www.tensorflow.org/xla) 將 TensorFlow 圖形的全部或一部分預先編譯為更大的核心，藉此消除部分額外負擔。

模型 XLA 預先編譯為選用功能，預設為停用。如需瞭解如何在部署期間啟用模型 XLA 預先編譯，請參閱[啟用模型 XLA 預先編譯](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/optimized-tensorflow-runtime#enable-xla-precompilation)。

#### 模型壓縮最佳化

最佳化 TensorFlow 執行階段可以在對模型精確度影響很小的情況下，運用模型壓縮最佳化讓部分模型的執行速度更快。啟用模型壓縮最佳化時，最佳化 TensorFlow 執行階段會運用下列技術：

以及權重剪枝來加快模型的執行速度。

模型壓縮最佳化功能預設為停用。如需瞭解如何在部署期間啟用模型壓縮最佳化，請參閱[啟用模型壓縮最佳化](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/optimized-tensorflow-runtime.md.txt#enable-compression-optimization)。

#### 在 GPU 上提升表格模型的效能

TensorFlow 表格模型通常在 CPU 上提供服務，因為它們無法有效運用加速器。最佳化 TensorFlow 執行階段會將模型中運算成本較高的部分改在 GPU 上執行，藉此解決這個問題。模型的其餘部分則在 CPU 上執行，並盡量減少主機與加速器之間的通訊。將模型中成本較高的部分放在 GPU 上執行、其餘部分放在 CPU 上執行，可以讓表格模型的提供速度更快、成本更低。

最佳化 TensorFlow 執行階段可最佳化下列表格模型類型的提供服務。

- [表格 Keras 模型](https://www.tensorflow.org/guide/keras/serialization_and_saving)
- [表格估算器模型與 wide-n-deep 模型（已淘汰）](https://www.tensorflow.org/tutorials/estimator/premade)

#### 針對 Cloud TPU 的自動模型最佳化

支援 Cloud TPU 的預先建置最佳化 TensorFlow 執行階段容器可以自動分割並最佳化您的模型，以便在 TPU 上執行。如需更多資訊，請參閱[部署到 Cloud TPU](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/use-tpu.md.txt#prebuilt-tf)。

### 使用 TensorFlow 執行階段（TFRT）

最佳化 TensorFlow 執行階段可以使用 [TensorFlow 執行階段（TFRT）](https://github.com/tensorflow/runtime)。TFRT 能有效運用多執行緒主機 CPU、支援非同步程式設計模型，並針對底層效率進行最佳化。

除了 2.8 版之外，TFRT CPU 已在所有最佳化 TensorFlow 執行階段執行階段 CPU 容器映像檔中啟用。若要停用 TFRT CPU，請將 `use_tfrt` 旗標設為 `false`。

TFRT GPU 可用於 nightly 最佳化 TensorFlow 執行階段 GPU 容器映像檔，以及 2.13 版及更新版本的穩定版最佳化 TensorFlow 執行階段 GPU 容器映像檔。若要啟用 TFRT GPU，請將 `use_tfrt` 與 `allow_precompilation` 旗標設為 `true`。GPU 容器映像檔上的 TFRT 可將主機 CPU 與 GPU 之間的資料傳輸額外負擔降到最低。啟用 TFRT 後，它會與 XLA 編譯搭配運作。由於已啟用 XLA 預先編譯，您可能會遇到一些副作用，例如第一個請求的延遲增加。如需更多資訊，請參閱[啟用模型 XLA 預先編譯](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/optimized-tensorflow-runtime.md.txt#enable-xla-precompilation)。

### 使用 Google 執行階段

由於最佳化 TensorFlow 執行階段是使用 Google 內部技術堆疊建置的，因此可以運用在 Google 專有執行階段環境中執行的優勢。

## 最佳化 TensorFlow 執行階段容器映像檔

Gemini Enterprise Agent Platform 提供兩種最佳化 TensorFlow 執行階段容器映像檔：穩定版與 nightly 版。

### 穩定版容器映像檔

穩定版最佳化 TensorFlow 執行階段容器會繫結到特定的 TensorFlow 版本，就像開放原始碼的[預先建置 TensorFlow Serving 容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/pre-built-containers.md.txt#tensorflow "prebuilt TensorFlow Serving containers")一樣。繫結到特定版本的最佳化 TensorFlow 執行階段容器，其維護期間與繫結到相同版本的開放原始碼組建相同。最佳化 TensorFlow 執行階段組建與開放原始碼 TensorFlow 組建具有相同的屬性，唯一的差別是推論速度更快。

組建可向下相容。也就是說，您應該能夠使用較新的容器執行以舊版 TensorFlow 訓練的模型。較新的容器效能應優於舊版容器。在極少數例外情況下，以舊版 TensorFlow 訓練的模型可能無法在較新的容器中運作。

### Nightly 容器映像檔

Nightly 最佳化 TensorFlow 執行階段組建包含最新改進與最佳化，但可能不如穩定版組建可靠。它們主要用於實驗用途。Nightly 組建名稱包含 `nightly` 標籤。與穩定版容器映像檔不同，nightly 容器不在 [Gemini Enterprise Agent Platform 服務水準協議（SLA）](https://cloud.google.com/vertex-ai/sla) 的涵蓋範圍內。

### 可用的容器映像檔

以下為可用的 nightly 版與穩定版最佳化 TensorFlow 執行階段 Docker 容器映像檔。


| ML 架構版本 | 支援的加速器（以及適用的 CUDA 版本） | 修補程式與支援結束日期 | 可用性結束日期 | 支援的映像檔 |
|---|---|---|---|---|
| nightly | 僅 CPU | 不適用 | 不適用 | - `us-docker.pkg.dev/vertex-ai-restricted/prediction/tf_opt-cpu.nightly:latest` - `europe-docker.pkg.dev/vertex-ai-restricted/prediction/tf_opt-cpu.nightly:latest` - `asia-docker.pkg.dev/vertex-ai-restricted/prediction/tf_opt-cpu.nightly:latest` |
| nightly | GPU (CUDA 12.x) | 不適用 | 不適用 | - `us-docker.pkg.dev/vertex-ai-restricted/prediction/tf_opt-gpu.nightly:latest` - `europe-docker.pkg.dev/vertex-ai-restricted/prediction/tf_opt-gpu.nightly:latest` - `asia-docker.pkg.dev/vertex-ai-restricted/prediction/tf_opt-gpu.nightly:latest` |
| nightly | Cloud TPU | 不適用 | 不適用 | - `us-docker.pkg.dev/vertex-ai-restricted/prediction/tf_opt-tpu.nightly:latest` - `europe-docker.pkg.dev/vertex-ai-restricted/prediction/tf_opt-tpu.nightly:latest` - `asia-docker.pkg.dev/vertex-ai-restricted/prediction/tf_opt-tpu.nightly:latest` |
| 2.17 | 僅 CPU | Jul 11, 2024 | Jul 11, 2025 | - `us-docker.pkg.dev/vertex-ai-restricted/prediction/tf_opt-cpu.2-17:latest` - `europe-docker.pkg.dev/vertex-ai-restricted/prediction/tf_opt-cpu.2-17:latest` - `asia-docker.pkg.dev/vertex-ai-restricted/prediction/tf_opt-cpu.2-17:latest` |
| 2.17 | GPU (CUDA 12.x) | Jul 11, 2024 | Jul 11, 2025 | - `us-docker.pkg.dev/vertex-ai-restricted/prediction/tf_opt-gpu.2-17:latest` - `europe-docker.pkg.dev/vertex-ai-restricted/prediction/tf_opt-gpu.2-17:latest` - `asia-docker.pkg.dev/vertex-ai-restricted/prediction/tf_opt-gpu.2-17:latest` |
| 2.17 | Cloud TPU | Jul 11, 2024 | Jul 11, 2025 | - `us-docker.pkg.dev/vertex-ai-restricted/prediction/tf_opt-tpu.2-17:latest` - `europe-docker.pkg.dev/vertex-ai-restricted/prediction/tf_opt-tpu.2-17:latest` - `asia-docker.pkg.dev/vertex-ai-restricted/prediction/tf_opt-tpu.2-17:latest` |
| 2.16 | 僅 CPU | Apr 26, 2024 | Apr 26, 2025 |   |
| 2.16 | GPU (CUDA 12.x) | Apr 26, 2024 | Apr 26, 2025 |   |
| 2.16 | Cloud TPU | Apr 26, 2024 | Apr 26, 2025 |   |
| 2.15 | 僅 CPU | Aug 15, 2024 | Aug 15, 2025 |   |
| 2.15 | GPU (CUDA 12.x) | Aug 15, 2024 | Aug 15, 2025 |   |
| 2.15 | Cloud TPU | Aug 15, 2024 | Aug 15, 2025 |   |
| 2.14 | 僅 CPU | Aug 15, 2024 | Aug 15, 2025 |   |
| 2.14 | GPU (CUDA 11.x) | Aug 15, 2024 | Aug 15, 2025 |   |
| 2.13 | 僅 CPU | Aug 15, 2024 | Aug 15, 2025 |   |
| 2.13 | GPU (CUDA 11.x) | Aug 15, 2024 | Aug 15, 2025 |   |
| 2.12 | 僅 CPU | May 15, 2024 | May 15, 2025 |   |
| 2.12 | GPU (CUDA 11.x) | May 15, 2024 | May 15, 2025 |   |
| 2.11 | 僅 CPU | Nov 15, 2023 | Nov 15, 2024 |   |
| 2.11 | GPU (CUDA 11.x) | Nov 15, 2023 | Nov 15, 2024 |   |
| 2.10 | 僅 CPU | Nov 15, 2023 | Nov 15, 2024 |   |
| 2.10 | GPU (CUDA 11.x) | Nov 15, 2023 | Nov 15, 2024 |   |
| 2.9 | 僅 CPU | Nov 15, 2023 | Nov 15, 2024 |   |
| 2.9 | GPU (CUDA 11.x) | Nov 15, 2023 | Nov 15, 2024 |   |
| 2.8 | 僅 CPU | Nov 15, 2023 | Nov 15, 2024 |   |
| 2.8 | GPU (CUDA 11.x) | Nov 15, 2023 | Nov 15, 2024 |   |

<br />

## 搭配私人端點使用最佳化 TensorFlow 執行階段

使用私人端點透過 Gemini Enterprise Agent Platform 提供線上推論，可建立低延遲的安全連線，連接到 Gemini Enterprise Agent Platform 線上推論服務，比使用公開端點更快。最佳化 TensorFlow 執行階段可能用於提供對延遲敏感的模型，因此您可以考慮將其與私人端點搭配使用。如需更多資訊，請參閱[使用私人端點進行線上推論](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/using-private-endpoints)。

## 使用最佳化 TensorFlow 執行階段部署模型

使用最佳化 TensorFlow 執行階段部署模型以供推論的程序，與使用開放原始碼[預先建置 TensorFlow Serving 容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/pre-built-containers.md.txt#tensorflow "prebuilt TensorFlow Serving containers")部署模型的程序幾乎相同。唯一的差別是，您在建立模型時指定使用最佳化 TensorFlow 執行階段的容器映像檔，並且可以啟用本文件前面所述的最佳化旗標。例如，如果您使用 `us-docker.pkg.dev/vertex-ai/prediction/tf2-cpu.2-8:latest` 容器部署模型，可以改用使用 `us-docker.pkg.dev/vertex-ai-restricted/prediction/tf_opt-cpu.2-8:latest` 容器，透過最佳化 TensorFlow 執行階段提供同一個模型。

下列程式碼範例說明如何使用 `us-docker.pkg.dev/vertex-ai-restricted/prediction/tf_opt-cpu.nightly:latest` 最佳化 TensorFlow 執行階段容器建立模型。若要部署這個模型，請使用與部署使用其他[預先建置 TensorFlow Serving 容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/pre-built-containers.md.txt#tensorflow "prebuilt TensorFlow Serving containers")的模型相同的程序。

如需更多關於這個範例中所用 `ModelServiceClient` 的資訊，請參閱[類別 ModelServiceClient](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform_v1.services.model_service.ModelServiceClient.md.txt)。如需更多關於如何使用 Gemini Enterprise Agent Platform 部署模型的資訊，請參閱[使用 Agent Platform API 部署模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/deploy-model-api.md.txt)。如需更多關於 `allow_precompilation` 與 `allow_compression` 設定的資訊，請參閱本文件前面所述的[模型最佳化](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/optimized-tensorflow-runtime.md.txt#model_optimizations)。

```
    from google.cloud.aiplatform import gapic as aip
    PROJECT_ID = PROJECT_ID
    REGION = LOCATION
    API_ENDPOINT = f"{REGION}-aiplatform.googleapis.com"
    PARENT = f"projects/{PROJECT_ID}/locations/{REGION}"

    client_options = {"api_endpoint": API_ENDPOINT}
    model_service_client = aip.ModelServiceClient(client_options=client_options)
    tf_opt_model_dict = {
        "display_name": "DISPLAY_NAME",
        "metadata_schema_uri": "",
        "artifact_uri": "MODEL_URI",
        "container_spec": {
            "image_uri": "us-docker.pkg.dev/vertex-ai-restricted/prediction/tf_opt-cpu.nightly:latest",
            "args": [
                # The optimized TensorFlow runtime includes the following
                # options that can be set here.
                # "--allow_precompilation=true" - enable XLA precompilation
                # "--allow_compression=true" - enable
                #    model compression optimization
            ],
        },
    }
    tf_opt_model = model_service_client.upload_model(
        parent=PARENT,
        model=tf_opt_model_dict).result(timeout=180).model
```

### 模型最佳化旗標

使用最佳化 TensorFlow 執行階段部署模型時，您可以啟用兩項功能，進一步最佳化 TensorFlow 模型的提供服務。

1. [模型 XLA 預先編譯](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/optimized-tensorflow-runtime.md.txt#enable-xla-precompilation)
2. [影響模型壓縮的最佳化](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/optimized-tensorflow-runtime.md.txt#enable-compression-optimization)

您可以同時啟用模型 XLA 預先編譯與模型壓縮最佳化。以下各節說明如何在部署期間使用旗標啟用這些選項。

#### 啟用模型 XLA 預先編譯

若要設定最佳化 TensorFlow 執行階段來預先編譯模型，請將 `allow_precompilation` 旗標設為 `true`。模型 XLA 預先編譯適用於不同種類的模型，在大多數情況下都能提升效能。XLA 預先編譯對於批次大小較大的請求效果最佳。

模型 XLA 預先編譯會在收到第一個具有新批次大小的請求時進行。若要確保執行階段在第一個請求之前完成初始化，您可以加入預熱請求檔案。如需更多資訊，請參閱 TensorFlow 文件中的 [SavedModel warmup](https://www.tensorflow.org/tfx/serving/saved_model_warmup)。

XLA 預先編譯需要數秒到數分鐘才能完成，取決於模型的複雜度。如果您使用模型 XLA 預先編譯，應考量下列事項。

- 如果您使用預熱檔案，請嘗試加入批次大小能代表模型預期收到的批次大小的請求。在預熱檔案中提供大量請求會減慢模型伺服器的啟動速度。

- 如果您預期模型會收到不同批次大小的請求，您可能需要啟用伺服器端批次處理，並為 `allow_batch_sizes` 設定一組固定值。如需更多關於如何啟用伺服器端批次處理的資訊，請參閱 TensorFlow 文件中的[為 TensorFlow 啟用伺服器端請求批次處理](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/exporting-model-artifacts.md.txt#tensorflow-batching)。

- 由於 XLA 預先編譯會增加記憶體額外負擔，某些大型模型可能會在 GPU 上發生*記憶體不足*錯誤。

建議您先在模型上測試 XLA 預先編譯，再於正式環境中啟用這項功能。

#### 啟用模型壓縮最佳化

若要設定最佳化 TensorFlow 執行階段使用模型壓縮最佳化，請將 `allow_compression` 旗標設為 `true`。請測試啟用這個旗標對模型精確度的影響，再決定是否要在正式環境中啟用它。

#### 停用最佳化

若要設定最佳化 TensorFlow 執行階段在不進行最佳化的情況下執行模型，請將 `disable_optimizer` 旗標設為 `true`。

## 最佳化 TensorFlow 執行階段的限制

最佳化 TensorFlow 執行階段有下列限制：

- 最佳化 TensorFlow 執行階段與 Tesla P4 與 Tesla P100 等較舊的 NVIDIA GPU 不相容。
- 最佳化 TensorFlow 執行階段目前僅支援[*取樣 Shapley*](https://docs.cloud.google.com/vertex-ai/docs/explainable-ai/overview#sampled-shapley)可解釋性。

## 定價

使用最佳化 TensorFlow 執行階段部署模型不會產生額外費用。費用與其他推論部署相同，依使用的 VM 與加速器數量計費。如需更多資訊，請參閱 [Gemini Enterprise Agent Platform 定價](https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing)。
