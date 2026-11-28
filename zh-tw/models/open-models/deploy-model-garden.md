---
title: "從 Model Garden 部署開放模型"
original_title: "Deploy Model Garden"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/deploy-model-garden"
lastmod: "2026-11-20T00:24:58+00:00"
---

Model Garden 讓您自行部署開放模型。自行部署的模型不是無伺服器服務，使用前必須先部署到 Gemini Enterprise Agent Platform。這些模型會在您的 Google Cloud 專案和 VPC 網路內安全地部署。詳情請參閱[自行部署模型文件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-garden/self-deployed-models.md.txt)。

如要部署合作夥伴模型，請參閱[從 Model Garden 部署合作夥伴模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/deploy-partner-models.md.txt)。

## 可自行部署的開放模型

Model Garden 中的開放模型可能同時以代管 API (MaaS) 和可自行部署模型的形式提供。當某個模型同時提供這兩種形式時，代管 API 的模型資訊卡名稱中會含有 **API Service**，可自行部署的模型則不會。

### 列出模型

如要取得可自行部署的開放模型清單，請按照下列步驟操作：

1. 前往 Model Garden。

   [前往 Model Garden](https://console.cloud.google.com/agent-platform/model-garden)
2. 在 **Features** 篩選器中，選取 **Open models** 和 **One-click deployment**。

## 部署模型

找出要部署的開放模型後，您可以使用*一鍵部署*，將模型部署到 Gemini Enterprise Agent Platform Endpoint。您可以透過 Google Cloud 控制台或 Agent Platform SDK for Python 執行一鍵部署。

### 控制台

如要在 Google Cloud 控制台中部署模型，請按照下列步驟操作：

1. 前往 Model Garden。

   [前往 Model Garden](https://console.cloud.google.com/agent-platform/model-garden)
2. 找出並點選要使用的模型的模型資訊卡。

3. 按一下 **Deploy model**。

4. 依照提供的指示設定部署。

5. 按一下 **Deploy**。

### Python

下列範例說明如何使用 Agent Platform SDK for Python 部署模型。

```python
import agentplatform
from agentplatform import types

client = agentplatform.Client(project="PROJECT_ID", location="us-central1")

response = client.model_garden.deploy_publisher_model(
  model="meta/llama3-3@llama-3.3-70b-instruct",
  config=types.DeployPublisherModelConfig(
    accept_eula=True,
    machine_type="g4-standard-96",
    accelerator_type="NVIDIA_RTX_PRO_6000",
    accelerator_count=2,
    serving_container_image_uri="us-docker.pkg.dev/vertex-ai/vertex-vision-model-garden-dockers/pytorch-vllm-serve:20251205_0916_RC01",
    endpoint_display_name="llama-3-3-70b-instruct-mg-one-click-deploy",
    model_display_name="llama-3-3-70b-instruct",
  ),
)
print(f"Model deployed to endpoint: {response.endpoint}")
```

機器類型、加速器和容器映像檔必須來自同一個經驗證的部署選項。如要列出模型的選項，請呼叫 `client.model_garden.list_publisher_model_deploy_options(model="MODEL_ID")`。

模型預設由專屬端點供應。如要改由共用區域 DNS 供應，請設定 `dedicated_endpoint_disabled=True`。

### 使用自訂權重部署模型

> [!WARNING]
>
> **Preview**
>
>
> This feature is
>
> subject to the "Pre-GA Offerings Terms" in the General Service Terms section of the
> [Service Specific
> Terms](https://docs.cloud.google.com/terms/service-terms#1).
>
> Pre-GA features are available "as is" and might have limited support.
>
> For more information, see the
> [launch stage descriptions](https://cloud.google.com/products/#product-launch-stages).

Model Garden 讓您使用 Cloud Storage 值區中的自訂權重，部署[支援的模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-garden/deploy-models-with-custom-weights.md.txt#supported_models)。詳情請參閱[使用自訂權重部署模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-garden/deploy-models-with-custom-weights.md.txt)。您可以使用 Google Cloud 控制台、Google Cloud CLI、Agent Platform API 或 Agent Platform SDK for Python 部署自訂權重。

> [!NOTE]
> 如要查看使用自訂權重從 Model Garden 部署開放模型的範例，
> 請在您選擇的環境中執行下列筆記本：
>
> - " - Deployment Tutorial":
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)Open in Colab](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/community/model_garden/model_garden_deployment_tutorial.ipynb)
>
>
>   \|
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)Open in Colab Enterprise](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fcommunity%2Fmodel_garden%2Fmodel_garden_deployment_tutorial.ipynb)
>
>
>   \|
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)Open
>   in Agent Platform Workbench](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/vertex-ai-samples/main/notebooks/community/model_garden/model_garden_deployment_tutorial.ipynb)
>
>
>   \|
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)View on GitHub](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/community/model_garden/model_garden_deployment_tutorial.ipynb)
> - " - 2 (Deployment)":
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)Open in Colab](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/community/model_garden/model_garden_gemma2_deployment_on_vertex.ipynb)
>
>
>   \|
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)Open in Colab Enterprise](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fcommunity%2Fmodel_garden%2Fmodel_garden_gemma2_deployment_on_vertex.ipynb)
>
>
>   \|
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)Open
>   in Agent Platform Workbench](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/vertex-ai-samples/main/notebooks/community/model_garden/model_garden_gemma2_deployment_on_vertex.ipynb)
>
>
>   \|
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)View on GitHub](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/community/model_garden/model_garden_gemma2_deployment_on_vertex.ipynb)
> - "Serve Open Models on using Custom Weights":
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)Open in Colab](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/open-models/get_started_with_model_garden_sdk_custom_import.ipynb)
>
>
>   \|
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)Open in Colab Enterprise](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fopen-models%2Fget_started_with_model_garden_sdk_custom_import.ipynb)
>
>
>   \|
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)Open
>   in Agent Platform Workbench](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/generative-ai/main/open-models/get_started_with_model_garden_sdk_custom_import.ipynb)
>
>
>   \|
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)View on GitHub](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/open-models/get_started_with_model_garden_sdk_custom_import.ipynb)

## 後續步驟

- [選擇開放模型供應選項](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/choose-serving-option.md.txt)
- [使用 Model as a Service (MaaS) 的開放模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/use-maas.md.txt)
- [使用預先建置的容器部署開放模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/use-prebuilt-containers.md.txt)
- [使用自訂 vLLM 容器部署開放模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/deploy-custom-vllm.md.txt)
