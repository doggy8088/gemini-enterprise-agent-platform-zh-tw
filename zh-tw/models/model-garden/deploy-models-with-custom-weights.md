---
title: "使用自訂權重部署模型"
original_title: "Deploy Models with Custom Weights"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-garden/deploy-models-with-custom-weights"
lastmod: "2026-11-20T00:25:30+00:00"
---

> [!WARNING]
> **Preview**
>
> Deploy models with custom weights is a
> Preview offering, subject to the "Pre-GA Offerings Terms" of the [Google Cloud Service
> Specific Terms](https://cloud.google.com/terms/service-terms). Pre-GA products and features may have limited support, and
> changes to Pre-GA products and features may not be compatible with other
> Pre-GA versions. For more information, see the [launch stage
> descriptions](https://cloud.google.com/products#product-launch-stages). Further, by using the Gemini API on
> Gemini Enterprise Agent Platform, you agree to the Generative AI Preview [terms and conditions](https://cloud.google.com/trustedtester/aitos)(Preview Terms).

> [!NOTE]
> 如要查看使用自訂權重部署模型的範例，請在下列其中一個環境中執行「Import, deploy, and serve custom open models on Agent Platform using Agent Platform Model Garden SDK.」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)Open in Colab](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/open-models/get_started_with_model_garden_sdk_custom_import.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)Open in Colab Enterprise](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fopen-models%2Fget_started_with_model_garden_sdk_custom_import.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)Open
> in Agent Platform Workbench](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/generative-ai/main/open-models/get_started_with_model_garden_sdk_custom_import.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)View on GitHub](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/open-models/get_started_with_model_garden_sdk_custom_import.ipynb)

使用自訂權重部署模型是一項 Preview 產品。您可以根據一組預先定義的基礎模型微調模型，並將自訂模型部署到 Gemini Enterprise Agent Platform Model Garden。您可以透過自訂權重匯入功能部署自訂模型，方法是將模型構件上傳到專案中的 Cloud Storage 值區，這是在 Agent Platform 中一鍵完成的操作體驗。

自訂權重支援 VPC Service Controls。

### 支援的模型

*Deploy models with custom weights* 公開預覽版支援下列基礎模型：

| **Model name** | **Version** |
|---|---|
| Llama | - Llama-2: 7B, 13B - Llama-3.1: 8B, 70B - Llama-3.2: 1B, 3B - Llama-4: Scout-17B, Maverick-17B - CodeLlama-13B |
| Gemma | - Gemma-2: 9B, 27B - Gemma-3: 1B, 4B, 3-12B, 27B - Gemma-4: 26B-A4B-it, 31B-it, E2B-it, E4B-it - Medgemma: 4B, 27B-text |
| Qwen | - Qwen2: 1.5B - Qwen2.5: 0.5B, 1.5B, 7B, 32B - Qwen3: 0.6B, 1.7B, 4B, 8B, 32B, Qwen3-Coder-480B-A35B-Instruct, Qwen3-Next-80B-A3B-Instruct, Qwen3-Next-80B-A3B-Thinking, Qwen3-VL-8B-Instruct - Qwen3.5: 9B - Qwen3.6: 27B, 35B A3B |
| Deepseek | - Deepseek-R1 - Deepseek-V3 - DeepSeek-V3.1 |
| Mistral and Mixtral | - Mistral-7B-v0.1 - Mixtral-8x7B-v0.1 - Mistral-Nemo-Base-2407 |
| Phi-4 | - Phi-4-reasoning |
| OpenAI OSS | - gpt-oss: 20B, 120B |

### 限制

自訂權重不支援匯入[量化模型](https://ai.google.dev/edge/litert/models/post_training_quantization)。

### 模型檔案

您必須以 Hugging Face 權重格式提供模型檔案。如需 Hugging Face 權重格式的更多資訊，請參閱[使用 Hugging Face 模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/use-hugging-face-models)。

如果未提供必要檔案，模型部署可能會失敗。

下表列出模型檔案的類型，其取決於模型的架構：

| **Model file content** | **File type** |
|---|---|
| Model configuration | - `config.json` |
| Model weights | - `*.safetensors` - `*.bin` |
| Weights index | - `*.index.json` |
| Tokenizer file(s) | - `tokenizer.model` - `tokenizer.json` - `tokenizer_config.json` |

### 位置

您可以在 Model Garden 服務的所有區域部署自訂模型。

### 必要條件

本節示範如何部署您的自訂模型。

#### 事前準備

1. 在 Google Cloud 控制台中，啟用 Cloud Shell。

   [啟用 Cloud Shell](https://console.cloud.google.com/?cloudshell=true)


   在 Google Cloud 控制台底部，會啟動一個 [Cloud Shell](https://docs.cloud.google.com/shell/docs/how-cloud-shell-works.md.txt) 工作階段並顯示指令列提示。Cloud Shell 是一個 shell 環境，已安裝 Google Cloud CLI，並已為您目前的專案設定好值。工作階段可能需要幾秒鐘才能完成初始化。

本教學課程假設您使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt) 與 Google Cloud 互動。如果您想使用 Cloud Shell 以外的 shell，請執行下列額外設定：

1.
   [安裝](https://docs.cloud.google.com/sdk/docs/install) Google Cloud CLI。

2. 如果您使用外部身分提供者（IdP），必須先[使用聯合身分登入 gcloud CLI](https://docs.cloud.google.com/iam/docs/workforce-log-in-gcloud.md.txt)。

3.
   如要[初始化](https://docs.cloud.google.com/sdk/docs/initializing) gcloud CLI，請執行下列指令：

   ```bash
   gcloud init
   ```

### 部署自訂模型

本節示範如何部署您的自訂模型。

如果您使用指令列介面（CLI）、Python 或 JavaScript，請將下列變數換成適合您的程式碼範例的值：

- **<var translate="no">REGION</var>**：您的區域。例如 `us-central1`。
- **<var translate="no">MODEL_GCS</var>**：您的 Google Cloud 模型。例如 `gs://my-bucket/meta-llama/Llama-3.2-1B-Instruct`。
- **<var translate="no">PROJECT_ID</var>**：您的專案 ID。
- **<var translate="no">MODEL_ID</var>**：您的模型 ID。
- **<var translate="no">MACHINE_TYPE</var>**：您的機器類型。例如 `g2-standard-12`。
- **<var translate="no">ACCELERATOR_TYPE</var>**：您的加速器類型。例如 `NVIDIA_L4`。
- **<var translate="no">ACCELERATOR_COUNT</var>**：您的加速器數量。
- **<var translate="no">PROMPT</var>**：您的文字提示詞。

### Console

下列步驟說明如何使用 Google Cloud 控制台，以自訂權重部署您的模型。

1. 在 Google Cloud 控制台中，前往 **Model Garden** 頁面。

   [前往 Model Garden](https://console.cloud.google.com/agent-platform/model-garden)
2. 按一下 **Deploy model with custom weights**。隨即出現 **Deploy a model with custom weights** 窗格。

3. 在 **Model source** 區段中，執行下列操作：

   1. 按一下 **Browse**，選擇存放您模型的值區，然後按一下 **Select**。

   2. 選用：在 **Model name** 欄位中輸入您模型的名稱。

4. 在 **Deployment settings** 區段中，執行下列操作：

   1. 在 **Region** 欄位中選取您的區域，然後按一下 **OK**。

   2. 在 **Machine Spec** 欄位中，選取用於部署您模型的機器規格。

   3. 選用：在 **Endpoint name** 欄位中，預設會顯示您模型的端點。不過，您可以在欄位中輸入不同的端點名稱。

   4. 如果您的專案強制執行 VPC-SC，或您偏好私人存取，請在 **Endpoint access** 欄位中選取 **Private (Private Service Connect)**。否則，請選取 **Public**。

   5. 如果您使用 Private Service Connect，請在 **Project IDs** 欄位中輸入查詢用戶端所在專案的專案 ID，或按一下 **Select project IDs** 以顯示包含專案 ID 的對話框。

      如果您按一下 **Select project IDs**，請執行下列操作：
      1. 找到包含嘗試存取模型之程式碼的專案。
      2. 按一下您專案的核取方塊。
      3. 按一下 **Select**。
5. 按一下 **Deploy**。

### gcloud CLI

此指令示範如何將模型部署到特定區域。

```bash
gcloud ai model-garden models deploy --model=${MODEL_GCS} --region ${REGION}
```

此指令示範如何將模型連同其機器類型、加速器類型與加速器數量部署到特定區域。如果您想選取特定的機器設定，必須同時設定這三個欄位。

```bash
gcloud ai model-garden models deploy --model=${MODEL_GCS} --machine-type=${MACHINE_TYE} --accelerator-type=${ACCELERATOR_TYPE} --accelerator-count=${ACCELERATOR_COUNT} --region ${REGION}
```

### Python

這些範例需要 `google-cloud-agentplatform` 2.7.0 以上版本，以及用於 `client.endpoints` 的 `pandas`：`pip install "google-cloud-agentplatform>=2.7.0" pandas`。

此呼叫會等待模型開始提供服務，並傳回端點與已部署模型的資源名稱。如果您設定了機器類型，也必須設定加速器類型與加速器數量。

```python
import agentplatform
from agentplatform import types

client = agentplatform.Client(
  project="PROJECT_ID",
  location="REGION",
)

response = client.model_garden.deploy_custom_model(
  src="MODEL_GCS",
  config=types.DeployCustomModelConfig(
    machine_type="MACHINE_TYPE",
    accelerator_type="ACCELERATOR_TYPE",
    accelerator_count=ACCELERATOR_COUNT,
    model_display_name="custom-model",
    endpoint_display_name="custom-model-endpoint",
  ),
)

prediction = client.endpoints.predict(
  name=response.endpoint,
  instances=[{"prompt": "PROMPT"}],
)
print(prediction.predictions)
```

或者，您也可以不傳入 config 給 `deploy_custom_model()` 方法。

```python
import agentplatform

client = agentplatform.Client(
  project="PROJECT_ID",
  location="REGION",
)

response = client.model_garden.deploy_custom_model(
  src="MODEL_GCS",
)

prediction = client.endpoints.predict(
  name=response.endpoint,
  instances=[{"prompt": "PROMPT"}],
)
print(prediction.predictions)
```

### curl

```bash

curl -X POST \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  "https://${REGION}-aiplatform.googleapis.com/v1beta1/projects/${PROJECT_ID}/locations/${REGION}:deploy" \
  -d '{
    "custom_model": {
    "gcs_uri": "'"${MODEL_GCS}"'"
  },
  "destination": "projects/'"${PROJECT_ID}"'/locations/'"${REGION}"'",
  "model_config": {
     "model_user_id": "'"${MODEL_ID}"'",
  },
}'
```

或者，您可以使用 API 明確設定機器類型。

```bash

curl -X POST \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  "https://${REGION}-aiplatform.googleapis.com/v1beta1/projects/${PROJECT_ID}/locations/${REGION}:deploy" \
  -d '{
    "custom_model": {
    "gcs_uri": "'"${MODEL_GCS}"'"
  },
  "destination": "projects/'"${PROJECT_ID}"'/locations/'"${REGION}"'",
  "model_config": {
     "model_user_id": "'"${MODEL_ID}"'",
  },
  "deploy_config": {
    "dedicated_resources": {
      "machine_spec": {
        "machine_type": "'"${MACHINE_TYPE}"'",
        "accelerator_type": "'"${ACCELERATOR_TYPE}"'",
        "accelerator_count": '"${ACCELERATOR_COUNT}"'
      },
      "min_replica_count": 1
    }
  }
}'
```

## 使用 API 部署

VPC Service Controls 僅適用於私人專用端點。因此，您必須在下列程式碼範例中設定 `private_service_connect_config`，該範例示範如何使用 API 部署：

### curl

```console
  curl -X POST \
    -H "Authorization: Bearer $(gcloud auth print-access-token)" \
    -H "Content-Type: application/json" \
    "https://us-central1-aiplatform.googleapis.com/v1beta1/projects/YOUR_PROJECT/locations/us-central1:deploy" \
    -d '{
      "custom_model": {
        "model_id": "test-mg-deploy-092301",
        "gcs_uri": "gs://YOUR_GCS_BUCKET"
      },
      "destination": "projects/YOUR_PROJECT/locations/us-central1",
      "endpoint_config": {
        "endpoint_display_name": "psc-ep1",
        "private_service_connect_config": {
          "enablePrivateServiceConnect": true,
          "projectAllowlist": ["YOUR_PROJECT"]
        }
      },
      "deploy_config": {
        "dedicated_resources": {
          "machine_spec": {
            "machine_type": "g2-standard-24",
            "accelerator_type": "NVIDIA_L4",
            "accelerator_count": 2
          },
          "min_replica_count": 1,
          "max_replica_count": 1
        }
      }
    }'
```

## 使用 Google Cloud 控制台取得端點 ID 與模型 ID

部署完成後，請按照下列步驟操作：

1. 在 Google Cloud 控制台中，前往 **Model Garden** 頁面。

   [前往 Model Garden](https://console.cloud.google.com/agent-platform/model-garden)
2. 按一下 **View my endpoints \& models**。

3. 在 **My endpoints** 表格中，從 \*\* **Name** 欄查看您剛部署的端點。隨即顯示 **Details** 頁面。

4. 按一下 **Deployed models** 表格中的模型。

5. 選取 **Version details** 頁面。模型 ID 會顯示在表格的 **Environment variables** 列中。

## 設定 Private Service Connect

您正在新增一個端點以存取 Google API。此端點可在您所選 VPC 網路的所有區域中使用。此外，請考量下列事項：

- 位於透過混合式連線與端點 VPC 網路相連的網路中的用戶端，可以存取該端點。如需更多資訊，請參閱[透過端點存取 Google API](https://docs.cloud.google.com/vpc/docs/configure-private-service-connect-apis)。
- 位於對等互連 VPC 網路中的用戶端無法存取該端點。

### 列出端點以取得服務附件

此程式碼範例示範如何列出端點以取得服務附件。

### curl

```console
$ curl \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  "https://us-central1-aiplatform.googleapis.com/v1beta1/projects/YOUR_PROJECT/locations/us-central1/endpoints/YOUR_ENDPOINT_ID"
```

以下是列出端點的回應。

```console
  {
  "name": "projects/440968033208/locations/us-central1/endpoints/mg-endpoint-2c6ae2be-1491-43fe-b179-cb5a63e2c955",
  "displayName": "psc-ep1",
  "deployedModels": [
    {
      "id": "4026753529031950336",
      "model": "projects/440968033208/locations/us-central1/models/mg-custom-1758645924",
      "displayName": "null-null-null-1758645933",
      "createTime": "2025-09-23T16:45:45.169195Z",
      "dedicatedResources": {
        "machineSpec": {
          "machineType": "g2-standard-24",
          "acceleratorType": "NVIDIA_L4",
          "acceleratorCount": 2
        },
        "minReplicaCount": 1,
        "maxReplicaCount": 1
      },
      "enableContainerLogging": true,
      "privateEndpoints": {
        "serviceAttachment": "projects/qdb392d34e2a11149p-tp/regions/us-central1/serviceAttachments/gkedpm-fbbc4061323c91c14ab4d961a2f8b0"
      },
      "modelVersionId": "1",
      "status": {
        "lastUpdateTime": "2025-09-23T17:26:10.031652Z",
        "availableReplicaCount": 1
      }
    }
  ],
  "trafficSplit": {
    "4026753529031950336": 100
  },
  "etag": "AMEw9yPIWQYdbpHu6g6Mhpu1_10J062_oR9Jw9txrp8dFFbel7odLgSK8CGIogAUkR_r",
  "createTime": "2025-09-23T16:45:45.169195Z",
  "updateTime": "2025-09-23T17:13:36.320873Z",
  "privateServiceConnectConfig": {
    "enablePrivateServiceConnect": true,
    "projectAllowlist": [
      "ucaip-vpc-s-1605069239-dut-24"
    ]
  }
}
```

### 建立 Private Service Connect

如要建立 Private Service Connect (PSC)，請按照下列步驟操作：

1. 在 Google Cloud 控制台中，前往 **Private Service Connect** 頁面。隨即顯示 **Connected endpoints** 頁面。

   [前往 Private Service Connect](https://console.cloud.google.com/net-services/psc/list/consumers)
2. 按一下 **+ Connect endpoint**。隨即出現 **Connect endpoint** 頁面。

3. 在 **Target** 欄位中選取一個選項。您可以選擇可存取大多數 Google API 與服務的 **Google APIs**，或可存取已發布服務的 **Published service**。

4. 在 **Target details** 區段中，從 **Scope** 清單選取一個值，並從 **Bundle type** 清單選取一個值。

5. 在 **Endpoint details** 區段中，執行下列操作：

   1. 在 **Endpoint name** 欄位中輸入名稱。
   2. 從 **Network** 清單選取一個值。選取位於您專案中的 VPC 網路。如果您必須在使用主機專案中共用 VPC 網路的服務專案中建立 PSC 端點，請使用 Google Cloud CLI，或傳送 API 請求。
   3. 從 **IP address** 清單選取一個值。
6. 展開 **Service directory** 區段。

7. 從 **Region** 清單選取一個區域。

8. 從 **Namespace** 清單選取一個命名空間。

9. 按一下 **Add endpoint**。**Endpoints** 表格會更新，加入您新端點的一列。

## 進行查詢

本節說明如何對公開端點與私人端點進行查詢。

### 對公開端點進行查詢

模型部署完成後，自訂權重支援公開專用端點。您可以使用 API 或 SDK 傳送查詢。

傳送查詢之前，您必須先取得端點 URL、端點 ID 與模型 ID，這些資訊可在 Google Cloud 控制台中取得。

請按照下列步驟取得這些資訊：

1. 在 Google Cloud 控制台中，前往 **Model Garden** 頁面。

   [Model Garden](https://console.cloud.google.com/agent-platform/model-garden)
2. 按一下 **View my endpoints \& models**。

3. 從 **Region** 清單選取您的區域。

4. 如要取得端點 ID 與端點 URL，請在 **My endpoints** 區段中按一下您的端點。

   <br />

   您的端點 ID 會顯示在 **Endpoint ID** 欄位中。

   您的公開端點 URL 會顯示在 **Dedicated endpoint** 欄位中。

   <br />

5. 如要取得模型 ID，請在 **Deployed models** 區段中找到您的模型，並按照下列步驟操作：

   1. 在 **Model** 欄位中按一下您已部署模型的名稱。
   2. 按一下 **Version details**。您的模型 ID 會顯示在 **Model ID** 欄位中。

取得端點與已部署模型的資訊後，請參閱下列程式碼範例，瞭解如何傳送推論請求，或參閱[將線上推論請求傳送至專用公開端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/get-online-predictions#inference-request-dedicated)。

### API

下列程式碼範例依您的用途，示範使用 API 的不同方式。

**Chat completion (unary)**

此範例請求會將完整的聊天訊息傳送給模型，並在整個回應生成完畢後，以單一區塊取得回應。這類似於傳送一則文字訊息並取得一則完整的回覆。

```console
  curl -X POST \
    -H "Authorization: Bearer $(gcloud auth print-access-token)" \
    -H "Content-Type: application/json" \
    "https://${ENDPOINT_URL}/v1beta1/projects/${PROJECT_ID}/locations/${LOCATION}/endpoints/${ENDPOINT_ID}/chat/completions" \
    -d '{
    "model": "'"${MODEL_ID}"'",
    "temperature": 0,
    "top_p": 1,
    "max_tokens": 154,
    "ignore_eos": true,
    "messages": [
      {
        "role": "user",
        "content": "How to tell the time by looking at the sky?"
      }
    ]
  }'
```

**Chat completion (streaming)**

此請求是 unary 聊天完成請求的串流版本。透過在請求中加入 `"stream": true`，模型會在生成回應時逐段傳送。這有助於在聊天應用程式中建立即時的打字機式效果。

```console
  curl -X POST \
    -H "Authorization: Bearer $(gcloud auth print-access-token)" \
    -H "Content-Type: application/json" \  "https://${ENDPOINT_URL}/v1beta1/projects/${PROJECT_ID}/locations/${LOCATION}/endpoints/${ENDPOINT_ID}/chat/completions" \
    -d '{
    "model": "'"${MODEL_ID}"'",
    "stream": true,
    "temperature": 0,
    "top_p": 1,
    "max_tokens": 154,
    "ignore_eos": true,
    "messages": [
      {
        "role": "user",
        "content": "How to tell the time by looking at the sky?"
      }
    ]
  }'
```

**Predict**

此請求會傳送直接提示詞，以從模型取得推論。這常用於不一定是對話性質的工作，例如文字摘要或分類。

```console
  curl -X POST \
    -H "Authorization: Bearer $(gcloud auth print-access-token)" \
    -H "Content-Type: application/json" \
  "https://${ENDPOINT_URL}/v1beta1/projects/${PROJECT_ID}/locations/${LOCATION}/endpoints/${ENDPOINT_ID}:predict" \
    -d '{
    "instances": [
      {
        "prompt": "How to tell the time by looking at the sky?",
        "temperature": 0,
        "top_p": 1,
        "max_tokens": 154,
        "ignore_eos": true
      }
    ]
  }'
```

**Raw predict**

此請求是 *Predict* 請求的串流版本。透過使用 `:streamRawPredict` 端點並加入 `"stream": true`，此請求會傳送直接提示詞，並在模型輸出生成時以連續資料串流的形式接收，類似於串流聊天完成請求。

```console
  curl -X POST \
    -N \
    --output - \
    -H "Authorization: Bearer $(gcloud auth print-access-token)" \
    -H "Content-Type: application/json" \
    "https://${ENDPOINT_URL}/v1beta1/projects/${PROJECT_ID}/locations/${LOCATION}/endpoints/${ENDPOINT_ID}:streamRawPredict" \
    -d '{
    "instances": [
      {
        "prompt": "How to tell the time by looking at the sky?",
        "temperature": 0,
        "top_p": 1,
        "max_tokens": 154,
        "ignore_eos": true,
        "stream": true
      }
    ]
  }'
```

### SDK

此程式碼範例使用 SDK 將查詢傳送給模型，並從該模型取得回應。

```python
import agentplatform

client = agentplatform.Client(
  project="PROJECT_ID",
  location="LOCATION",
)

# Requests to a dedicated endpoint are sent to its dedicated DNS automatically.
response = client.endpoints.predict(
  name="projects/PROJECT_ID/locations/LOCATION/endpoints/ENDPOINT_ID",
  instances=[{"prompt": "How to tell the time by looking at the sky?"}],
)
print(response.predictions)
```

### 對私人端點進行查詢

您可以使用已允許專案中的筆記本或 VM 測試您的查詢。

此範例查詢可讓您以您的 IP、專案、端點 ID 與模型 ID（從上方的部署步驟取得）取代變數

### curl

Chat completion

```console
curl -X POST -H "Authorization: Bearer $(gcloud auth print-access-token)" -H "Content-Type: application/json" 'https://YOUR_IP/v1beta1/projects/YOUR_PROJECT_ID/locations/YOUR_LOCATION/endpoints/YOUR_ENDPOINT_ID/chat/completions' -d '{ "model": "YOUR_MODEL_ID", "max_tokens": 300, "messages": [{ "role": "user", "content": "how to tell the time by looking at sky?" }]}'
```

Predict

```console
curl -X POST -H "Authorization: Bearer $(gcloud auth print-access-token)" -H "Content-Type: application/json" 'https://YOUR_IP/v1beta1/projects/YOUR_PROJECT_ID/locations/YOUR_LOCATION/endpoints/YOUR_ENDPOINT_ID:predict' -d '{
  "instances": [
    {
      "prompt": "Summarize Goog stock performance",
      "temperature": 0,
      "top_p": 1,
      "max_tokens": 154,
      "ignore_eos": true
    }
  ]
}'
```

## 進一步瞭解 Gemini Enterprise Agent Platform 中的自行部署模型

- 如需 Gemini Enterprise Agent Platform 線上預測私人專用端點的更多資訊，請參閱[使用以 Private Service Connect 為基礎的專用私人端點進行線上推論](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/private-service-connect)。
- 如需自行部署模型的更多資訊，請參閱[自行部署模型總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-garden/self-deployed-models)。
- 如需 Model Garden 的更多資訊，請參閱 [Model Garden 總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-garden/explore-models)。
- 如需部署模型的更多資訊，請參閱[在 Model Garden 中使用模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-garden/use-models)。
- [使用 Gemma 開放模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/use-gemma.md.txt)
- [使用 Llama 開放模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/use-llama.md.txt)
- [使用 Hugging Face 開放模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/use-hugging-face-models.md.txt)
