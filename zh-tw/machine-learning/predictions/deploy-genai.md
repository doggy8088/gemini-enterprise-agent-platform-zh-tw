---
title: "部署生成式 AI 模型"
original_title: "Deploy generative AI models"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/deploy-genai"
lastmod: "2026-11-20T00:25:09+00:00"
---

本頁提供將生成式 AI 模型部署至端點以進行線上推論的指引。

## 檢查 Model Garden

如果模型位於 Model Garden，您可以按一下 **Deploy**（部分模型提供此選項）或 **Open Notebook** 來部署模型。

[前往 Model Garden](https://console.cloud.google.com/agent-platform/model-garden)

否則，您可以採取下列其中一種做法：

- 如果您的模型與 Model Garden 中的某個模型相似，您或許可以直接重複使用其中一個 [Model Garden 容器](https://us-docker.pkg.dev/vertex-ai/vertex-vision-model-garden-dockers)。

- 先建立符合 [推論用自訂容器需求](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/custom-container-requirements.md.txt) 的自訂容器，再將模型[匯入](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-registry/import-model.md.txt) [Gemini Enterprise Agent Platform Model Registry](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-registry/introduction.md.txt)。匯入後，模型會成為您可以[部署至端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/deployment.md.txt) 的 [`model`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models.md.txt) 資源。

  您可以使用我們用來建置 Model Garden 容器的 [Dockerfile 與指令碼](https://github.com/GoogleCloudPlatform/vertex-ai-samples/tree/main/community-content/vertex_model_garden) 作為參考或起點，建置您自己的自訂容器。

## 使用 NVIDIA NIM 提供推論

[NVIDIA Inference Microservices (NIM)](https://developer.nvidia.com/blog/nvidia-nim-offers-optimized-inference-microservices-for-deploying-ai-models-at-scale/) 是預先訓練且經過最佳化的 AI 模型，以微服務形式封裝，旨在簡化高效能、可用於正式環境的 AI 在應用程式中的部署。

NVIDIA NIM 可以搭配 [Artifact Registry](https://docs.cloud.google.com/artifact-registry/docs/overview.md.txt) 與 Gemini Enterprise Agent Platform 使用，以部署生成式 AI 模型進行線上推論。

> [!NOTE]
> 若要查看使用 NVIDIA NIM 的範例，請在下列其中一個環境中執行「NVIDIA NIM on Google Cloud」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)在 Colab 中開啟](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/generative_ai/nvidia_nim_vertexai.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)在 Colab Enterprise 中開啟](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fgenerative_ai%2Fnvidia_nim_vertexai.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)在 Agent Platform Workbench 中開啟](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/vertex-ai-samples/main/notebooks/official/generative_ai/nvidia_nim_vertexai.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/generative_ai/nvidia_nim_vertexai.ipynb)

## 自訂容器的設定

本節說明模型 [`containerSpec`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/ModelContainerSpec.md.txt) 中，在匯入生成式 AI 模型時可能需要指定的欄位。

您可以使用 Agent Platform REST API 或 [`gcloud ai models upload` 指令](https://docs.cloud.google.com/sdk/gcloud/reference/ai/models/upload.md.txt) 指定這些欄位。詳情請參閱 [容器相關 API 欄位](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/use-custom-container.md.txt#fields)。

`sharedMemorySizeMb`

:   部分生成式 AI 模型需要更多**共用記憶體**。共用記憶體是一種行程間通訊（IPC）機制，可讓多個行程存取並操作共同的記憶體區塊。預設的共用記憶體大小為 64MB。

    部分模型伺服器（例如 [vLLM](https://github.com/GoogleCloudPlatform/vertex-ai-samples/tree/main/community-content/vertex_model_garden/model_oss/vllm) 或 Nvidia Triton）會使用共用記憶體，在模型推論期間快取內部資料。如果共用記憶體不足，部分模型伺服器將無法為生成式模型提供推論。所需的共用記憶體量（若有）是容器與模型的實作細節，請參閱模型伺服器文件以取得相關指引。

    此外，由於共用記憶體可用於跨 GPU 通訊，因此對於沒有 NVLink 功能的加速器（例如 L4），如果模型容器需要在 GPU 之間通訊，使用更多共用記憶體可以提升效能。

    如需瞭解如何為共用記憶體指定自訂值，請參閱 [容器相關 API 欄位](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/use-custom-container.md.txt#fields)。

`startupProbe`

:   **啟動探測**是一種選用探測，用於偵測容器何時啟動。此探測可用於延遲健康探測與 [存活檢查](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/custom-container-requirements.md.txt#liveness_checks)，直到容器啟動為止，這有助於避免啟動緩慢的容器遭到過早關閉。

    詳情請參閱 [健康檢查](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/custom-container-requirements.md.txt#health)。

`healthProbe`

:   **健康探測**會檢查容器是否已就緒可以接受流量。如果未提供健康探測，Agent Platform 會使用預設健康檢查，對容器的通訊埠發出 HTTP 請求，並尋找模型伺服器回應的 `200 OK`。

    如果模型伺服器在模型完全載入之前就回應 `200 OK`（大型模型尤其可能發生），健康檢查會過早成功，Gemini Enterprise Agent Platform 會在容器尚未就緒前就將流量導向該容器。

    在這些情況下，請指定只有在模型完全載入並就緒可以接受流量後才會成功的自訂健康探測。

    詳情請參閱 [健康檢查](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/custom-container-requirements.md.txt#health)。

## 限制

部署生成式 AI 模型時，請留意下列限制：

- 生成式 AI 模型只能部署至單一機器，不支援多主機部署。
- 對於無法放入最大支援 vRAM 的超大型模型（例如 [Llama 3.1 405B](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/use-llama.md.txt#llama_31)），建議將其量化以便放入。
