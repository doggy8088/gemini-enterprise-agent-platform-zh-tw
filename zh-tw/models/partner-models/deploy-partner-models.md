---
title: "部署合作夥伴模型"
original_title: "Deploy Partner Models"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/deploy-partner-models"
lastmod: "2026-11-20T00:25:09+00:00"
---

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

Model Garden 讓您可以自行部署特定的合作夥伴模型（預覽版）。自行部署的模型並非無伺服器模式。您必須先將它們部署到 Gemini Enterprise Agent Platform，才能使用。這些模型會安全地部署在您的 Google Cloud 專案與 VPC 網路之內。如需自行部署模型的詳細資訊，請參閱
[自行部署模型文件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-garden/self-deployed-models.md.txt)。

## 購買可自行部署的合作夥伴模型

如要在 Gemini Enterprise Agent Platform 上部署可自行部署的合作夥伴模型，您必須先透過 Google Cloud Marketplace 購買。如要購買可自行部署的合作夥伴模型，請按照下列步驟操作：

1. 前往 Model Garden。

   [前往 Model Garden](https://console.cloud.google.com/agent-platform/model-garden)
2. 在 **Model collections** 中，按一下 **Self-deployable partner models**，篩選模型清單。

3. 按一下您要購買的合作夥伴模型的模型資訊卡。

4. 按一下 **Contact sales**。

5. 填寫表單並提交您的請求。

完成這些步驟後，系統會將您與 Google Cloud 業務代表接洽，以完成購買。

## 部署模型

購買可自行部署的合作夥伴模型後，您可以使用**一鍵部署**將它部署到 Gemini Enterprise Agent Platform Endpoint。這個流程會預先設定必要的設定，讓部署更簡單。

您可以使用 Google Cloud 主控台或 Agent Platform SDK for Python 執行一鍵部署。

### Console

如要在 Google Cloud 主控台中部署合作夥伴模型，請按照下列步驟操作：

1. 前往 Model Garden。

   [前往 Model Garden](https://console.cloud.google.com/agent-platform/model-garden)
2. 找到並按一下您要使用的合作夥伴模型的模型資訊卡。

3. 按一下 **Deploy model**。

4. 依提示設定您的部署設定。

5. 按一下 **Deploy**。

### Python

以下範例示範如何使用 Agent Platform SDK for Python 部署合作夥伴模型。請將預留位置的值換成您的實際資訊。

```python
import agentplatform
from agentplatform import types

client = agentplatform.Client(project="PROJECT_ID", location="LOCATION")

response = client.model_garden.deploy_publisher_model(
  # Replace with the actual partner model ID from Model Garden
  model="PARTNER_MODEL_ID",
  config=types.DeployPublisherModelConfig(
    accept_eula=True,
    machine_type="MACHINE_TYPE",  # e.g., "a3-ultragpu-8g"
    accelerator_type="ACCELERATOR_TYPE",  # e.g., "NVIDIA_H200_141GB"
    accelerator_count=ACCELERATOR_COUNT,  # e.g., 8
    endpoint_display_name="ENDPOINT_DISPLAY_NAME",
    model_display_name="MODEL_DISPLAY_NAME",
  ),
)
print(f"Model deployed to endpoint: {response.endpoint}")
```

請使用該模型已驗證的部署選項中的機器類型與加速器。如要列出這些選項，請呼叫
`client.model_garden.list_publisher_model_deploy_options(model="PARTNER_MODEL_ID")`。
合作夥伴模型使用其發布者提供的服務容器，因此您無法覆寫容器映像。

## 後續步驟

- [選擇開放模型服務選項](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/choose-serving-option.md.txt)
- [使用 Model as a Service (MaaS) 的開放模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/use-maas.md.txt)
- [使用預先建構的容器部署開放模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/use-prebuilt-containers.md.txt)
- [使用自訂 vLLM 容器部署開放模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/deploy-custom-vllm.md.txt)
