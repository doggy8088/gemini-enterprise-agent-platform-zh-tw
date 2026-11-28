---
title: "部署與推論教學課程"
original_title: "Deploy and Inference Tutorial"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-garden/deploy-and-inference-tutorial"
lastmod: "2026-11-27T14:56:25+00:00"
---

在本教學課程中，您將使用 Model Garden，將 [Gemma 3 1B](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/use-gemma.md.txt) 開放模型部署到具備 GPU 的 Gemini Enterprise Agent Platform 端點。模型必須先[部署到端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/deployment.md.txt)，才能用於提供線上預測。部署模型會將實體資源與模型建立關聯，使模型能以低延遲提供線上預測。

部署 Gemma 3 1B 模型之後，您將使用 [`PredictionServiceClient`](https://docs.cloud.google.com/python/docs/reference/aiplatform/1.18.2/google.cloud.aiplatform_v1beta1.services.prediction_service.PredictionServiceClient) 對訓練好的模型進行推論，以取得[線上預測](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/get-online-predictions)。線上預測是向部署在端點上的模型發出的同步請求。

## 目標

本教學課程將引導您完成下列工作：

- 使用 Model Garden 將 Gemma 3 1B 開放模型部署到具備 GPU 的端點
- 使用 `PredictionServiceClient` 取得線上預測

## 費用


在本文中，您將使用下列 Google Cloud 的計費元件：


- [一部配備一個 NVIDIA_L4 加速器的 `g2-standard-12` 機器類型](https://cloud.google.com/gemini-enterprise-agent-platform/generative-ai/pricing#custom-trained_models)
- [Gemini Enterprise Agent Platform 預測與解釋](https://cloud.google.com/gemini-enterprise-agent-platform/generative-ai/pricing#prediction-prices)


若要根據您的預估用量產生費用估算，請使用[定價計算工具](https://docs.cloud.google.com/products/calculator)。新的 Google Cloud 使用者可能符合[免費試用](https://docs.cloud.google.com/free)的資格。

<br />

完成本文所述的工作後，您可以刪除所建立的資源，以避免持續計費。如需更多資訊，請參閱[清理](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-garden/deploy-and-inference-tutorial.md.txt#clean-up)。

## 事前準備

本教學課程需要您：

- 設定 Google Cloud 專案並啟用 Agent Platform API
- 在您的本機上：
  - 安裝 Google Cloud CLI、進行初始化並完成驗證
  - 安裝您所用語言的 SDK

### 設定 Google Cloud 專案

設定您的 Google Cloud 專案並啟用 Agent Platform API。

<br />

### 設定 Google Cloud CLI

在您的本機上設定 Google Cloud CLI。

1. [安裝並初始化](https://docs.cloud.google.com/sdk/docs/install) Google Cloud CLI。

2. 如果您先前已安裝 gcloud CLI，請執行下列指令，確保您的 `gcloud` 元件已更新至最新版本。

   ```bash
   gcloud components update
   ```
3. 若要向 gcloud CLI 進行驗證，請執行下列指令，產生本機應用程式預設憑證 (ADC) 檔案。該指令啟動的網頁流程會用於提供您的使用者憑證。

   ```bash
   gcloud auth application-default login
   ```

   如需更多資訊，請參閱 [gcloud CLI 驗證設定與 ADC 設定](https://docs.cloud.google.com/docs/authentication/provide-credentials-adc.md.txt#gcloud-credentials)。

> [!NOTE]
> **注意：** 為了避免向 Google Cloud CLI 提供專案 ID 與區域，您可以使用 [`gcloud config set`](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt) 指令設定預設專案與區域。

### 為您的程式語言設定 SDK

若要設定本教學課程所用的環境，請安裝您所用語言的 Gemini Enterprise Agent Platform SDK 以及 Protocol Buffers 程式庫。程式碼範例使用 Protocol Buffers 程式庫中的函式，將輸入字典轉換為 API 預期的 JSON 格式。

在您的本機上，點按下列其中一個分頁，安裝您所用語言的 SDK。

### Python

在您的本機上，點按下列其中一個分頁，安裝您所用語言的 SDK。

- 執行下列指令，安裝並更新適用於 Python 的 Agent Platform SDK。

  ```bash
  pip3 install --upgrade "google-cloud-aiplatform>=1.64"
  ```
- 執行下列指令，安裝適用於 Python 的 Protocol Buffers 程式庫。

  ```bash
  pip3 install --upgrade "protobuf>=5.28"
  ```

### Node.js

執行下列指令，安裝或更新適用於 Node.js 的 `aiplatform` SDK。

```bash
npm install @google-cloud/aiplatform
```

### Java

若要將 `google-cloud-aiplatform` 新增為相依性，請為您的環境加入適當的程式碼。

### 搭配 BOM 的 Maven

將下列 HTML 加入您的 [`pom.xml`](https://github.com/GoogleCloudPlatform/java-docs-samples/blob/main/aiplatform/pom.xml)：

```xml
<dependencyManagement>
<dependencies>
  <dependency>
    <artifactId>libraries-bom</artifactId>
    <groupId>com.google.cloud</groupId>
    <scope>import</scope>
    <type>pom</type>
    <version>26.34.0</version>
  </dependency>
</dependencies>
</dependencyManagement>
<dependencies>
<dependency>
  <groupId>com.google.cloud</groupId>
  <artifactId>google-cloud-aiplatform</artifactId>
</dependency>
<dependency>
  <groupId>com.google.protobuf</groupId>
  <artifactId>protobuf-java-util</artifactId>
</dependency>
<dependency>
  <groupId>com.google.code.gson</groupId>
  <artifactId>gson</artifactId>
</dependency>
</dependencies>
```

### 不搭配 BOM 的 Maven

將下列內容加入您的 [`pom.xml`](https://github.com/GoogleCloudPlatform/java-docs-samples/blob/main/aiplatform/pom.xml)：

```xml
<dependency>
  <groupId>com.google.cloud</groupId>
  <artifactId>google-cloud-aiplatform</artifactId>
  <version>1.1.0</version>
</dependency>
<dependency>
  <groupId>com.google.protobuf</groupId>
  <artifactId>protobuf-java-util</artifactId>
  <version>5.28</version>
</dependency>
<dependency>
  <groupId>com.google.code.gson</groupId>
  <artifactId>gson</artifactId>
  <version>2.11.0</version>
</dependency>
```

### 不搭配 BOM 的 Gradle

將下列內容加入您的 `build.gradle`：

```groovy
implementation 'com.google.cloud:google-cloud-aiplatform:1.1.0'
```

### Go

執行下列指令，安裝這些 Go 套件。

- [`aiplatform` Go 用戶端程式庫](https://pkg.go.dev/cloud.google.com/go/aiplatform)
- [Protocol Buffers 的 Go 支援](https://pkg.go.dev/google.golang.org/protobuf#section-readme)
- [Google API Extensions for Go (gax-go)](https://github.com/googleapis/gax-go)

```bash
go get cloud.google.com/go/aiplatform
go get google.golang.org/protobuf
go get github.com/googleapis/gax-go/v2
```

## 使用 Model Garden 部署 Gemma

您可以使用 Google Cloud 主控台中的模型資訊卡，或以程式化方式部署 Gemma 3 1B。

如需設定 Google Gen AI SDK 或 Google Cloud CLI 的更多資訊，請參閱 [Google Gen AI SDK](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/sdks/overview.md.txt) 總覽，或[安裝 Google Cloud CLI](https://docs.cloud.google.com/sdk/docs/install)。

### Python

若要瞭解如何安裝或更新適用於 Python 的 Vertex AI SDK，請參閱[安裝適用於 Python 的 Vertex AI SDK](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk)。

如需更多資訊，請參閱 [Python API 參考文件](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest.md.txt)。

1. 列出您可以部署的模型，並記錄要部署的模型 ID。您可以選擇只列出 Model Garden 中受支援的 Hugging Face 模型，甚至依模型名稱篩選。輸出不會包含任何經過微調的模型。

   ```python

   import vertexai
   from vertexai import model_garden

   # TODO(developer): Update and un-comment below lines
   # PROJECT_ID = "your-project-id"
   vertexai.init(project=PROJECT_ID, location="us-central1")

   # List deployable models, optionally list Hugging Face models only or filter by model name.
   deployable_models = model_garden.list_deployable_models(list_hf_models=False, model_filter="gemma")
   print(deployable_models)
   # Example response:
   # ['google/gemma2@gemma-2-27b','google/gemma2@gemma-2-27b-it', ...]
   ```
2. 使用上一個步驟取得的模型 ID，查看模型的部署規格。您可以查看 Model Garden 已為特定模型驗證過的機器類型、加速器類型與容器映像檔 URI。

   ```python

   import vertexai
   from vertexai import model_garden

   # TODO(developer): Update and un-comment below lines
   # PROJECT_ID = "your-project-id"
   # model = "google/gemma3@gemma-3-1b-it"
   vertexai.init(project=PROJECT_ID, location="us-central1")

   # For Hugging Face modelsm the format is the Hugging Face model name, as in
   # "meta-llama/Llama-3.3-70B-Instruct".
   # Go to https://console.cloud.google.com/vertex-ai/model-garden to find all deployable
   # model names.

   model = model_garden.OpenModel(model)
   deploy_options = model.list_deploy_options()
   print(deploy_options)
   # Example response:
   # [
   #   dedicated_resources {
   #     machine_spec {
   #       machine_type: "g2-standard-12"
   #       accelerator_type: NVIDIA_L4
   #       accelerator_count: 1
   #     }
   #   }
   #   container_spec {
   #     ...
   #   }
   #   ...
   # ]
   ```
3. 將模型部署到端點。除非您指定額外的引數與值，否則 Model Garden 會使用預設的部署設定。

   ```python

   import vertexai
   from vertexai import model_garden

   # TODO(developer): Update and un-comment below lines
   # PROJECT_ID = "your-project-id"
   vertexai.init(project=PROJECT_ID, location="us-central1")

   open_model = model_garden.OpenModel("google/gemma3@gemma-3-12b-it")
   endpoint = open_model.deploy(
       machine_type="g2-standard-48",
       accelerator_type="NVIDIA_L4",
       accelerator_count=4,
       accept_eula=True,
   )

   # Optional. Run predictions on the deployed endoint.
   # endpoint.predict(instances=[{"prompt": "What is Generative AI?"}])
   ```

### gcloud

開始之前，請指定配額專案以執行下列指令。您執行的指令將計入該專案的配額。如需更多資訊，請參閱[設定配額專案](https://docs.cloud.google.com/docs/quotas/set-quota-project.md.txt)。

1. 執行 `gcloud ai model-garden models list` 指令，列出您可以部署的模型。此指令會列出所有模型 ID，以及哪些模型可以自行部署。

   ```bash
   gcloud ai model-garden models list --model-filter=gemma
   ```

   在輸出中找出要部署的模型 ID。下列範例顯示節略後的輸出。

       MODEL_ID                                      CAN_DEPLOY  CAN_PREDICT
       google/gemma2@gemma-2-27b                     Yes         No
       google/gemma2@gemma-2-27b-it                  Yes         No
       google/gemma2@gemma-2-2b                      Yes         No
       google/gemma2@gemma-2-2b-it                   Yes         No
       google/gemma2@gemma-2-9b                      Yes         No
       google/gemma2@gemma-2-9b-it                   Yes         No
       google/gemma3@gemma-3-12b-it                  Yes         No
       google/gemma3@gemma-3-12b-pt                  Yes         No
       google/gemma3@gemma-3-1b-it                   Yes         No
       google/gemma3@gemma-3-1b-pt                   Yes         No
       google/gemma3@gemma-3-27b-it                  Yes         No
       google/gemma3@gemma-3-27b-pt                  Yes         No
       google/gemma3@gemma-3-4b-it                   Yes         No
       google/gemma3@gemma-3-4b-pt                   Yes         No
       google/gemma3n@gemma-3n-e2b                   Yes         No
       google/gemma3n@gemma-3n-e2b-it                Yes         No
       google/gemma3n@gemma-3n-e4b                   Yes         No
       google/gemma3n@gemma-3n-e4b-it                Yes         No
       google/gemma@gemma-1.1-2b-it                  Yes         No
       google/gemma@gemma-1.1-2b-it-gg-hf            Yes         No
       google/gemma@gemma-1.1-7b-it                  Yes         No
       google/gemma@gemma-1.1-7b-it-gg-hf            Yes         No
       google/gemma@gemma-2b                         Yes         No
       google/gemma@gemma-2b-gg-hf                   Yes         No
       google/gemma@gemma-2b-it                      Yes         No
       google/gemma@gemma-2b-it-gg-hf                Yes         No
       google/gemma@gemma-7b                         Yes         No
       google/gemma@gemma-7b-gg-hf                   Yes         No
       google/gemma@gemma-7b-it                      Yes         No
       google/gemma@gemma-7b-it-gg-hf                Yes         No

   輸出不會包含任何經過微調的模型或 Hugging Face 模型。若要查看哪些 Hugging Face 模型受支援，請加入 `--can-deploy-hugging-face-models` 旗標。
2. 若要查看模型的部署規格，請執行 `gcloud ai model-garden models list-deployment-config` 指令。您可以查看 Model Garden 為特定模型支援的機器類型、加速器類型與容器映像檔 URI。

   ```bash
   gcloud ai model-garden models list-deployment-config \
       --model=MODEL_ID
   ```

   將 <var translate="no">MODEL_ID</var> 替換為上一個清單指令取得的模型 ID，例如 `google/gemma@gemma-2b` 或 `stabilityai/stable-diffusion-xl-base-1.0`。
3. 執行 `gcloud ai model-garden models deploy` 指令，將模型部署到端點。Model Garden 會為您的端點產生顯示名稱，並使用預設的部署設定，除非您指定額外的引數與值。

   若要以非同步方式執行指令，請加入 `--asynchronous` 旗標。

   ```bash
   gcloud ai model-garden models deploy \
       --model=MODEL_ID \
       [--machine-type=MACHINE_TYPE] \
       [--accelerator-type=ACCELERATOR_TYPE] \
       [--endpoint-display-name=ENDPOINT_NAME] \
       [--hugging-face-access-token=HF_ACCESS_TOKEN] \
       [--reservation-affinity reservation-affinity-type=any-reservation] \
       [--reservation-affinity reservation-affinity-type=specific-reservation, key="compute.googleapis.com/reservation-name", values=RESERVATION_RESOURCE_NAME] \
       [--asynchronous]
   ```

   請替換下列預留位置：
   - <var translate="no">MODEL_ID</var>：上一個清單指令取得的模型 ID。對於 Hugging Face 模型，請使用 Hugging Face 模型 URL 格式，例如 `stabilityai/stable-diffusion-xl-base-1.0`。
   - <var translate="no">MACHINE_TYPE</var>：定義要為模型部署的資源組合，例如 `g2-standard-4`。
   - <var translate="no">ACCELERATOR_TYPE</var>：指定要加入部署的加速器，以協助提升處理密集工作負載時的效能，例如 `NVIDIA_L4`。
   - <var translate="no">ENDPOINT_NAME</var>：已部署的 Gemini Enterprise Agent Platform 端點名稱。
   - <var translate="no">HF_ACCESS_TOKEN</var>：對於 Hugging Face 模型，如果該模型有存取限制，請提供[存取 token](https://huggingface.co/docs/hub/en/security-tokens)。
   - <var translate="no">RESERVATION_RESOURCE_NAME</var>：若要使用特定的 [Compute Engine 預留](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/use-reservations.md.txt)，請指定您的預留名稱。如果您指定了特定的預留，就不能指定 `any-reservation`。

   輸出包含 Model Garden 所使用的部署設定、端點 ID，以及部署作業 ID，您可以用它來查看部署狀態。

       Using the default deployment configuration:
        Machine type: g2-standard-12
        Accelerator type: NVIDIA_L4
        Accelerator count: 1

       The project has enough quota. The current usage of quota for accelerator type NVIDIA_L4 in region us-central1 is 0 out of 28.

       Deploying the model to the endpoint. To check the deployment status, you can try one of the following methods:
       1) Look for endpoint `ENDPOINT_DISPLAY_NAME` at the [Agent Platform] -> [Online prediction] tab in Cloud Console
       2) Use `gcloud ai operations describe OPERATION_ID --region=LOCATION` to find the status of the deployment long-running operation

4. 若要查看部署的詳細資料，請執行 `gcloud ai endpoints list --list-model-garden-endpoints-only` 指令：

   ```bash
   gcloud ai endpoints list --list-model-garden-endpoints-only \
       --region=LOCATION_ID
   ```

   將 <var translate="no">LOCATION_ID</var> 替換為您部署模型的區域。

   輸出包含所有從 Model Garden 建立的端點，並包含端點 ID、端點名稱，以及該端點是否與已部署的模型建立關聯等資訊。若要找出您的部署，請尋找上一個指令傳回的端點名稱。


### REST

先列出所有可部署的模型，再取得要部署的模型 ID。接著您便能以預設設定與端點部署該模型。或者，您也可以選擇自訂部署，例如設定特定的機器類型或使用專用端點。


### 列出您可以部署的模型


在使用任何請求資料之前，請進行下列替換：

- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：您的 Google Cloud 專案 ID。
- <var class="edit" scope="PARAMS" translate="no">QUERY_PARAMETERS</var>：若要列出 Model Garden 模型，請加入下列查詢參數 `listAllVersions=True&filter=can_deploy(true)`。若要列出 Hugging Face 模型，請將篩選條件設為 `alt=json&is_hf_wildcard(true)+AND+labels.VERIFIED_DEPLOYMENT_CONFIG%3DVERIFIED_DEPLOYMENT_SUCCEED&listAllVersions=True`。


HTTP 方法與 URL：

```
GET https://us-central1-aiplatform.googleapis.com/v1/publishers/*/models?QUERY_PARAMETERS
```

若要傳送請求，請選擇下列其中一個選項：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以使用者帳戶登入 `gcloud` CLI，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)（會自動為您登入 `gcloud` CLI）。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 查看目前使用中的帳戶。


執行下列指令：

```
curl -X GET \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "x-goog-user-project: PROJECT_ID" \
     "https://us-central1-aiplatform.googleapis.com/v1/publishers/*/models?QUERY_PARAMETERS"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 查看目前使用中的帳戶。


執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred"; "x-goog-user-project" = "PROJECT_ID" }

Invoke-WebRequest `
    -Method GET `
    -Headers $headers `
    -Uri "https://us-central1-aiplatform.googleapis.com/v1/publishers/*/models?QUERY_PARAMETERS" | Select-Object -Expand Content
```

您會收到類似下列的 JSON 回應。

```
{
  "publisherModels": [
    {
      "name": "publishers/google/models/gemma3",
      "versionId": "gemma-3-1b-it",
      "openSourceCategory": "GOOGLE_OWNED_OSS_WITH_GOOGLE_CHECKPOINT",
      "supportedActions": {
        "openNotebook": {
          "references": {
            "us-central1": {
              "uri": "https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/community/model_garden/model_garden_gradio_streaming_chat_completions.ipynb"
            }
          },
          "resourceTitle": "Notebook",
          "resourceUseCase": "Chat Completion Playground",
          "resourceDescription": "Chat with deployed Gemma 2 endpoints via Gradio UI."
        },
        "deploy": {
          "modelDisplayName": "gemma-3-1b-it",
          "containerSpec": {
            "imageUri": "us-docker.pkg.dev/vertex-ai/vertex-vision-model-garden-dockers/pytorch-vllm-serve:20250312_0916_RC01",
            "args": [
              "python",
              "-m",
              "vllm.entrypoints.api_server",
              "--host=0.0.0.0",
              "--port=8080",
              "--model=gs://vertex-model-garden-restricted-us/gemma3/gemma-3-1b-it",
              "--tensor-parallel-size=1",
              "--swap-space=16",
              "--gpu-memory-utilization=0.95",
              "--disable-log-stats"
            ],
            "env": [
              {
                "name": "MODEL_ID",
                "value": "google/gemma-3-1b-it"
              },
              {
                "name": "DEPLOY_SOURCE",
                "value": "UI_NATIVE_MODEL"
              }
            ],
            "ports": [
              {
                "containerPort": 8080
              }
            ],
            "predictRoute": "/generate",
            "healthRoute": "/ping"
          },
          "dedicatedResources": {
            "machineSpec": {
              "machineType": "g2-standard-12",
              "acceleratorType": "NVIDIA_L4",
              "acceleratorCount": 1
            }
          },
          "publicArtifactUri": "gs://vertex-model-garden-restricted-us/gemma3/gemma3.tar.gz",
          "deployTaskName": "vLLM 128K context",
          "deployMetadata": {
            "sampleRequest": "{\n    \"instances\": [\n        {\n          \"@requestFormat\": \"chatCompletions\",\n          \"messages\": [\n              {\n                  \"role\": \"user\",\n                  \"content\": \"What is machine learning?\"\n              }\n          ],\n          \"max_tokens\": 100\n        }\n    ]\n}\n"
          }
        },
        ...
```

### 部署模型

從 Model Garden 或 Hugging Face 部署模型。您也可以指定額外的 JSON 欄位來自訂部署。

#### 以預設設定部署模型。


在使用任何請求資料之前，請進行下列替換：

- <var class="edit" scope="LOCATION" translate="no">LOCATION</var>：部署模型的區域。
- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：您的 Google Cloud 專案 ID。
- <var class="edit" scope="MODEL_ID" translate="no">MODEL_ID</var>：要部署的模型 ID，您可以從列出所有可部署模型時取得。此 ID 使用下列格式：publishers/<var translate="no">PUBLISHER_NAME</var>/models/ <var translate="no">MODEL_NAME</var>@<var translate="no">MODEL_VERSION</var>。


HTTP 方法與 URL：

```
POST https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION:deploy
```


請求 JSON 主體：

```
{
  "publisher_model_name": "MODEL_ID",
  "model_config": {
    "accept_eula": "true"
  }
}
```

若要傳送請求，請選擇下列其中一個選項：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以使用者帳戶登入 `gcloud` CLI，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)（會自動為您登入 `gcloud` CLI）。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 查看目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中。在終端機中執行下列指令，在目前目錄中建立或覆寫此檔案：

```
cat > request.json << 'EOF'
{
  "publisher_model_name": "MODEL_ID",
  "model_config": {
    "accept_eula": "true"
  }
}
EOF
```


接著執行下列指令，傳送您的 REST 請求：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION:deploy"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 查看目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中。在終端機中執行下列指令，在目前目錄中建立或覆寫此檔案：

```
@'
{
  "publisher_model_name": "MODEL_ID",
  "model_config": {
    "accept_eula": "true"
  }
}
'@  | Out-File -FilePath request.json -Encoding utf8
```


接著執行下列指令，傳送您的 REST 請求：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION:deploy" | Select-Object -Expand Content
```

您會收到類似下列的 JSON 回應。

```
{
  "name": "projects/PROJECT_ID/locations/LOCATION/operations/OPERATION_ID",
  "metadata": {
    "@type": "type.googleapis.com/google.cloud.aiplatform.v1.DeployOperationMetadata",
    "genericMetadata": {
      "createTime": "2025-03-13T21:44:44.538780Z",
      "updateTime": "2025-03-13T21:44:44.538780Z"
    },
    "publisherModel": "publishers/google/models/gemma3@gemma-3-1b-it",
    "destination": "projects/PROJECT_ID/locations/LOCATION",
    "projectNumber": "PROJECT_ID"
  }
}
```

#### 部署 Hugging Face 模型


在使用任何請求資料之前，請進行下列替換：

- <var class="edit" scope="LOCATION" translate="no">LOCATION</var>：部署模型的區域。
- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：您的 Google Cloud 專案 ID。
- <var class="edit" scope="MODEL_ID" translate="no">MODEL_ID</var>：要部署的 Hugging Face 模型 ID，您可以從列出所有可部署模型時取得。此 ID 使用下列格式：<var translate="no">PUBLISHER_NAME</var>/<var translate="no">MODEL_NAME</var>。
- <var class="edit" scope="ACCESS_TOKEN" translate="no">ACCESS_TOKEN</var>：如果該模型有存取限制，請提供[存取 token](https://huggingface.co/docs/hub/en/security-tokens)。


HTTP 方法與 URL：

```
POST https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION:deploy
```


請求 JSON 主體：

```
{
  "hugging_face_model_id": "MODEL_ID",
  "hugging_face_access_token": "ACCESS_TOKEN",
  "model_config": {
    "accept_eula": "true"
  }
}
```

若要傳送請求，請選擇下列其中一個選項：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以使用者帳戶登入 `gcloud` CLI，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)（會自動為您登入 `gcloud` CLI）。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 查看目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中。在終端機中執行下列指令，在目前目錄中建立或覆寫此檔案：

```
cat > request.json << 'EOF'
{
  "hugging_face_model_id": "MODEL_ID",
  "hugging_face_access_token": "ACCESS_TOKEN",
  "model_config": {
    "accept_eula": "true"
  }
}
EOF
```


接著執行下列指令，傳送您的 REST 請求：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION:deploy"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 查看目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中。在終端機中執行下列指令，在目前目錄中建立或覆寫此檔案：

```
@'
{
  "hugging_face_model_id": "MODEL_ID",
  "hugging_face_access_token": "ACCESS_TOKEN",
  "model_config": {
    "accept_eula": "true"
  }
}
'@  | Out-File -FilePath request.json -Encoding utf8
```


接著執行下列指令，傳送您的 REST 請求：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION:deploy" | Select-Object -Expand Content
```

您會收到類似下列的 JSON 回應。

```
{
  "name": "projects/PROJECT_ID/locations/us-central1LOCATION/operations/OPERATION_ID",
  "metadata": {
    "@type": "type.googleapis.com/google.cloud.aiplatform.v1.DeployOperationMetadata",
    "genericMetadata": {
      "createTime": "2025-03-13T21:44:44.538780Z",
      "updateTime": "2025-03-13T21:44:44.538780Z"
    },
    "publisherModel": "publishers/PUBLISHER_NAME/model/MODEL_NAME",
    "destination": "projects/PROJECT_ID/locations/LOCATION",
    "projectNumber": "PROJECT_ID"
  }
}
```

#### 以自訂設定部署模型


在使用任何請求資料之前，請進行下列替換：

- <var class="edit" scope="LOCATION" translate="no">LOCATION</var>：部署模型的區域。
- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：您的 Google Cloud 專案 ID。
- <var class="edit" scope="MODEL_ID" translate="no">MODEL_ID</var>：要部署的模型 ID，您可以從列出所有可部署模型時取得。此 ID 使用下列格式：publishers/<var translate="no">PUBLISHER_NAME</var>/models/ <var translate="no">MODEL_NAME</var>@<var translate="no">MODEL_VERSION</var>，例如 `google/gemma@gemma-2b` 或 `stabilityai/stable-diffusion-xl-base-1.0`。
- <var class="edit" scope="MACHINE_TYPE" translate="no">MACHINE_TYPE</var>：定義要為模型部署的資源組合，例如 `g2-standard-4`。
- <var class="edit" scope="ACCELERATOR_TYPE" translate="no">ACCELERATOR_TYPE</var>：指定要加入部署的加速器，以協助提升處理密集工作負載時的效能，例如 `NVIDIA_L4`
- <var class="edit" scope="ACCELERATOR_COUNT" translate="no">ACCELERATOR_COUNT</var>：要在部署中使用的加速器數量。
- `reservation_affinity_type`：若要為部署使用現有的 Compute Engine 預留，請指定任一預留或特定預留。如果您指定了此值，就不要指定 `spot`。
- `spot`：是否為部署使用 Spot VM。
- <var class="edit" scope="IMAGE_URI" translate="no">IMAGE_URI</var>：要使用的容器映像檔位置，例如 `us-docker.pkg.dev/vertex-ai/vertex-vision-model-garden-dockers/pytorch-vllm-serve:20241016_0916_RC00_maas`
- <var class="edit" scope="CONTAINER_ARGS" translate="no">CONTAINER_ARGS</var>：部署期間要傳遞給容器的引數。
- <var class="edit" scope="CONTAINER_PORT" translate="no">CONTAINER_PORT</var>：容器的通訊埠編號。
- `fast_tryout_enabled`：測試模型時，您可以選擇使用更快速的部署。此選項僅適用於特定機器類型的高用量模型。如果啟用，您就無法指定模型或部署設定。


HTTP 方法與 URL：

```
POST https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION:deploy
```


請求 JSON 主體：

```
{
  "publisher_model_name": "MODEL_ID",
  "deploy_config": {
    "dedicated_resources": {
      "machine_spec": {
        "machine_type": "MACHINE_TYPE",
        "accelerator_type": "ACCELERATOR_TYPE",
        "accelerator_count": ACCELERATOR_COUNT,
        "reservation_affinity": {
          "reservation_affinity_type": "ANY_RESERVATION"
        }
      },
      "spot": "false"
    }
  },
  "model_config": {
    "accept_eula": "true",
    "container_spec": {
      "image_uri": "IMAGE_URI",
      "args": [CONTAINER_ARGS ],
      "ports": [
        {
          "container_port": CONTAINER_PORT
        }
      ]
    }
  },
  "deploy_config": {
    "fast_tryout_enabled": false
  },
}
```

若要傳送請求，請選擇下列其中一個選項：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以使用者帳戶登入 `gcloud` CLI，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)（會自動為您登入 `gcloud` CLI）。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 查看目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中。在終端機中執行下列指令，在目前目錄中建立或覆寫此檔案：

```
cat > request.json << 'EOF'
{
  "publisher_model_name": "MODEL_ID",
  "deploy_config": {
    "dedicated_resources": {
      "machine_spec": {
        "machine_type": "MACHINE_TYPE",
        "accelerator_type": "ACCELERATOR_TYPE",
        "accelerator_count": ACCELERATOR_COUNT,
        "reservation_affinity": {
          "reservation_affinity_type": "ANY_RESERVATION"
        }
      },
      "spot": "false"
    }
  },
  "model_config": {
    "accept_eula": "true",
    "container_spec": {
      "image_uri": "IMAGE_URI",
      "args": [CONTAINER_ARGS ],
      "ports": [
        {
          "container_port": CONTAINER_PORT
        }
      ]
    }
  },
  "deploy_config": {
    "fast_tryout_enabled": false
  },
}
EOF
```


接著執行下列指令，傳送您的 REST 請求：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION:deploy"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 查看目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中。在終端機中執行下列指令，在目前目錄中建立或覆寫此檔案：

```
@'
{
  "publisher_model_name": "MODEL_ID",
  "deploy_config": {
    "dedicated_resources": {
      "machine_spec": {
        "machine_type": "MACHINE_TYPE",
        "accelerator_type": "ACCELERATOR_TYPE",
        "accelerator_count": ACCELERATOR_COUNT,
        "reservation_affinity": {
          "reservation_affinity_type": "ANY_RESERVATION"
        }
      },
      "spot": "false"
    }
  },
  "model_config": {
    "accept_eula": "true",
    "container_spec": {
      "image_uri": "IMAGE_URI",
      "args": [CONTAINER_ARGS ],
      "ports": [
        {
          "container_port": CONTAINER_PORT
        }
      ]
    }
  },
  "deploy_config": {
    "fast_tryout_enabled": false
  },
}
'@  | Out-File -FilePath request.json -Encoding utf8
```


接著執行下列指令，傳送您的 REST 請求：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION:deploy" | Select-Object -Expand Content
```

您會收到類似下列的 JSON 回應。

```
{
  "name": "projects/PROJECT_ID/locations/LOCATION/operations/OPERATION_ID",
  "metadata": {
    "@type": "type.googleapis.com/google.cloud.aiplatform.v1.DeployOperationMetadata",
    "genericMetadata": {
      "createTime": "2025-03-13T21:44:44.538780Z",
      "updateTime": "2025-03-13T21:44:44.538780Z"
    },
    "publisherModel": "publishers/google/models/gemma3@gemma-3-1b-it",
    "destination": "projects/PROJECT_ID/locations/LOCATION",
    "projectNumber": "PROJECT_ID"
  }
}
```


### 主控台

1. 在 Google Cloud 主控台中，前往 **Model Garden** 頁面。

   [前往 Model Garden](https://console.cloud.google.com/agent-platform/model-garden)
2. 找出您要部署的受支援模型，並點按其模型資訊卡。

3. 點按 **Deploy**，開啟 **Deploy model** 窗格。

4. 在 **Deploy model** 窗格中，指定部署的詳細資料。

   1. 使用或修改產生的模型與端點名稱。
   2. 選取要建立模型端點的位置。
   3. 選取要用於部署每個節點的機器類型。
   4. 若要使用 Compute Engine 預留，請在 **Deployment settings** 區段下選取 **Advanced**。

      在 **Reservation type** 欄位中，選取預留類型。該預留必須與您指定的機器規格相符。
      - **Automatically use created reservation**：Gemini Enterprise Agent Platform 會自動選取屬性相符的允許預留。如果自動選取的預留沒有容量，Gemini Enterprise Agent Platform 會使用一般的 Google Cloud 資源集區。
      - **Select specific reservations**：Gemini Enterprise Agent Platform 會使用特定的預留。如果您選取的預留沒有容量，系統會擲出錯誤。
      - **Don't use**（預設）：Gemini Enterprise Agent Platform 會使用一般的 Google Cloud 資源集區。此值的效果與不指定預留相同。
5. 點按 **Deploy**。


### Terraform


若要瞭解如何套用或移除 Terraform 設定，請參閱 [Terraform 基本指令](https://docs.cloud.google.com/docs/terraform/basic-commands.md.txt)。


如需更多資訊，請參閱 [Terraform 供應商參考文件](https://registry.terraform.io/providers/hashicorp/google/latest/docs)。

### 部署模型

下列範例使用預設設定，將 `gemma-3-1b-it` 模型部署到 `us-central1` 中新的 Agent Platform 端點。

```terraform
terraform {
  required_providers {
    google = {
      source = "hashicorp/google"
      version = "6.45.0"
    }
  }
}

provider "google" {
  region  = "us-central1"
}

resource "google_vertex_ai_endpoint_with_model_garden_deployment" "gemma_deployment" {
  publisher_model_name = "publishers/google/models/gemma3@gemma-3-1b-it"
  location = "us-central1"
  model_config {
    accept_eula = True
  }
}
```

若要以自訂設定部署模型，詳情請參閱 [Agent Platform Endpoint with Model Garden Deployment](https://registry.terraform.io/providers/hashicorp/google/latest/docs/resources/vertex_ai_endpoint_with_model_garden_deployment)。

### 套用設定

```bash
terraform init
terraform plan
terraform apply
```

套用設定之後，Terraform 會佈建新的 Agent Platform 端點，並部署指定的開放模型。

### 清理

若要刪除端點與模型部署，請執行下列指令：

```bash
terraform destroy
```

<br />

## 使用 PredictionServiceClient 對 Gemma 3 1B 進行推論

部署 Gemma 3 1B 之後，您將使用 `PredictionServiceClient`，針對提示詞「Why is the sky blue?」取得線上[預測](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions.md.txt)。

### 程式碼參數

`PredictionServiceClient` 程式碼範例需要您更新下列項目。

- `PROJECT_ID`：若要[找出您的專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifying_projects)，請按照下列步驟操作。

  1. 前往 Google Cloud 主控台中的**歡迎**頁面。

     [前往歡迎頁面](https://console.cloud.google.com/welcome)

     <br />

  2. 從頁面頂端的專案挑選器中，選取您的專案。

     專案名稱、專案編號與專案 ID 會出現在**歡迎**標題之後。
- `ENDPOINT_REGION`：這是您[部署端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-garden/deploy-and-inference-tutorial.md.txt#deploy-gemma)的區域。

- `ENDPOINT_ID`：若要找出您的端點 ID，請在主控台中查看，或執行 `gcloud ai endpoints list` 指令。您需要從 [**Deploy model**](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-garden/deploy-and-inference-tutorial.md.txt#deploy-gemma) 窗格取得端點名稱與區域。

  ### 主控台

  您可以點按 **Online prediction \> Endpoints** 並選取您的區域，查看端點詳細資料。請記下 `ID` 欄中出現的編號。

  [前往 Endpoints](https://console.cloud.google.com/agent-platform/online-prediction/endpoints)

  ### gcloud

  您可以執行 [`gcloud ai endpoints list`](https://docs.cloud.google.com/sdk/gcloud/reference/ai/endpoints/list) 指令，查看端點詳細資料。

  ```bash
  gcloud ai endpoints list \
    --region=ENDPOINT_REGION \
    --filter=display_name=ENDPOINT_NAME
  ```

  輸出看起來像這樣。

      Using endpoint [https://us-central1-aiplatform.googleapis.com/]
      ENDPOINT_ID: 1234567891234567891
      DISPLAY_NAME: gemma2-2b-it-mg-one-click-deploy

### 範例程式碼

在您所用語言的範例程式碼中，更新 `PROJECT_ID`、`ENDPOINT_REGION` 與 `ENDPOINT_ID`。接著執行您的程式碼。

### Python

若要瞭解如何安裝或更新適用於 Python 的 Vertex AI SDK，請參閱[安裝適用於 Python 的 Vertex AI SDK](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk)。

如需更多資訊，請參閱 [Python API 參考文件](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest.md.txt)。

    """
    Sample to run inference on a Gemma2 model deployed to a Vertex AI endpoint with GPU accellerators.
    """

    from google.cloud import aiplatform
    from google.protobuf import json_format
    from google.protobuf.struct_pb2 import Value

    # TODO(developer): Update & uncomment lines below
    # PROJECT_ID = "your-project-id"
    # ENDPOINT_REGION = "your-vertex-endpoint-region"
    # ENDPOINT_ID = "your-vertex-endpoint-id"

    # Default configuration
    config = {"max_tokens": 1024, "temperature": 0.9, "top_p": 1.0, "top_k": 1}

    # Prompt used in the prediction
    prompt = "Why is the sky blue?"

    # Encapsulate the prompt in a correct format for GPUs
    # Example format: [{'inputs': 'Why is the sky blue?', 'parameters': {'temperature': 0.9}}]
    input = {"inputs": prompt, "parameters": config}

    # Convert input message to a list of GAPIC instances for model input
    instances = [json_format.ParseDict(input, Value())]

    # Create a client
    api_endpoint = f"{ENDPOINT_REGION}-aiplatform.googleapis.com"
    client = aiplatform.gapic.PredictionServiceClient(
        client_options={"api_endpoint": api_endpoint}
    )

    # Call the Gemma2 endpoint
    gemma2_end_point = (
        f"projects/{PROJECT_ID}/locations/{ENDPOINT_REGION}/endpoints/{ENDPOINT_ID}"
    )
    response = client.predict(
        endpoint=gemma2_end_point,
        instances=instances,
    )
    text_responses = response.predictions
    print(text_responses[0])

### Node.js


在試用此範例之前，請先按照[使用用戶端程式庫的 Agent Platform 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries)中的 Node.js 設定說明操作。


若要向 Agent Platform 進行驗證，請設定應用程式預設憑證。如需更多資訊，請參閱

[為本機開發環境設定驗證](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt)。

```javascript
async function gemma2PredictGpu(predictionServiceClient) {
  // Imports the Google Cloud Prediction Service Client library
  const {
    // TODO(developer): Uncomment PredictionServiceClient before running the sample.
    // PredictionServiceClient,
    helpers,
  } = require('@google-cloud/aiplatform');
  /**
   * TODO(developer): Update these variables before running the sample.
   */
  const projectId = 'your-project-id';
  const endpointRegion = 'your-vertex-endpoint-region';
  const endpointId = 'your-vertex-endpoint-id';

  // Default configuration
  const config = {maxOutputTokens: 1024, temperature: 0.9, topP: 1.0, topK: 1};
  // Prompt used in the prediction
  const prompt = 'Why is the sky blue?';

  // Encapsulate the prompt in a correct format for GPUs
  // Example format: [{inputs: 'Why is the sky blue?', parameters: {temperature: 0.9}}]
  const input = {
    inputs: prompt,
    parameters: config,
  };

  // Convert input message to a list of GAPIC instances for model input
  const instances = [helpers.toValue(input)];

  // TODO(developer): Uncomment apiEndpoint and predictionServiceClient before running the sample.
  // const apiEndpoint = `${endpointRegion}-aiplatform.googleapis.com`;

  // Create a client
  // predictionServiceClient = new PredictionServiceClient({apiEndpoint});

  // Call the Gemma2 endpoint
  const gemma2Endpoint = `projects/${projectId}/locations/${endpointRegion}/endpoints/${endpointId}`;

  const [response] = await predictionServiceClient.predict({
    endpoint: gemma2Endpoint,
    instances,
  });

  const predictions = response.predictions;
  const text = predictions[0].stringValue;

  console.log('Predictions:', text);
  return text;
}

module.exports = gemma2PredictGpu;

// TODO(developer): Uncomment below lines before running the sample.
// gemma2PredictGpu(...process.argv.slice(2)).catch(err => {
//   console.error(err.message);
//   process.exitCode = 1;
// });
```

### Java


在試用此範例之前，請先按照[使用用戶端程式庫的 Agent Platform 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries)中的 Java 設定說明操作。


若要向 Agent Platform 進行驗證，請設定應用程式預設憑證。如需更多資訊，請參閱

[為本機開發環境設定驗證](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt)。

```java

import com.google.cloud.aiplatform.v1.EndpointName;
import com.google.cloud.aiplatform.v1.PredictResponse;
import com.google.cloud.aiplatform.v1.PredictionServiceClient;
import com.google.cloud.aiplatform.v1.PredictionServiceSettings;
import com.google.gson.Gson;
import com.google.protobuf.InvalidProtocolBufferException;
import com.google.protobuf.Value;
import com.google.protobuf.util.JsonFormat;
import java.io.IOException;
import java.util.ArrayList;
import java.util.HashMap;
import java.util.List;
import java.util.Map;

public class Gemma2PredictGpu {

  private final PredictionServiceClient predictionServiceClient;

  // Constructor to inject the PredictionServiceClient
  public Gemma2PredictGpu(PredictionServiceClient predictionServiceClient) {
    this.predictionServiceClient = predictionServiceClient;
  }

  public static void main(String[] args) throws IOException {
    // TODO(developer): Replace these variables before running the sample.
    String projectId = "YOUR_PROJECT_ID";
    String endpointRegion = "us-east4";
    String endpointId = "YOUR_ENDPOINT_ID";

    PredictionServiceSettings predictionServiceSettings =
        PredictionServiceSettings.newBuilder()
            .setEndpoint(String.format("%s-aiplatform.googleapis.com:443", endpointRegion))
            .build();
    PredictionServiceClient predictionServiceClient =
        PredictionServiceClient.create(predictionServiceSettings);
    Gemma2PredictGpu creator = new Gemma2PredictGpu(predictionServiceClient);

    creator.gemma2PredictGpu(projectId, endpointRegion, endpointId);
  }

  // Demonstrates how to run inference on a Gemma2 model
  // deployed to a Vertex AI endpoint with GPU accelerators.
  public String gemma2PredictGpu(String projectId, String region,
               String endpointId) throws IOException {
    Map<String, Object> paramsMap = new HashMap<>();
    paramsMap.put("temperature", 0.9);
    paramsMap.put("maxOutputTokens", 1024);
    paramsMap.put("topP", 1.0);
    paramsMap.put("topK", 1);
    Value parameters = mapToValue(paramsMap);

    // Prompt used in the prediction
    String instance = "{ \"inputs\": \"Why is the sky blue?\"}";
    Value.Builder instanceValue = Value.newBuilder();
    JsonFormat.parser().merge(instance, instanceValue);
    // Encapsulate the prompt in a correct format for GPUs
    // Example format: [{'inputs': 'Why is the sky blue?', 'parameters': {'temperature': 0.8}}]
    List<Value> instances = new ArrayList<>();
    instances.add(instanceValue.build());

    EndpointName endpointName = EndpointName.of(projectId, region, endpointId);

    PredictResponse predictResponse = this.predictionServiceClient
        .predict(endpointName, instances, parameters);
    String textResponse = predictResponse.getPredictions(0).getStringValue();
    System.out.println(textResponse);
    return textResponse;
  }

  private static Value mapToValue(Map<String, Object> map) throws InvalidProtocolBufferException {
    Gson gson = new Gson();
    String json = gson.toJson(map);
    Value.Builder builder = Value.newBuilder();
    JsonFormat.parser().merge(json, builder);
    return builder.build();
  }
}
```

### Go


在試用此範例之前，請先按照[使用用戶端程式庫的 Agent Platform 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries)中的 Go 設定說明操作。


若要向 Agent Platform 進行驗證，請設定應用程式預設憑證。如需更多資訊，請參閱

[為本機開發環境設定驗證](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt)。

```go
import (
	"context"
	"fmt"
	"io"

	"cloud.google.com/go/aiplatform/apiv1/aiplatformpb"

	"google.golang.org/protobuf/types/known/structpb"
)

// predictGPU demonstrates how to run interference on a Gemma2 model deployed to a Vertex AI endpoint with GPU accelerators.
func predictGPU(w io.Writer, client PredictionsClient, projectID, location, endpointID string) error {
	ctx := context.Background()

	// Note: client can be initialized in the following way:
	// apiEndpoint := fmt.Sprintf("%s-aiplatform.googleapis.com:443", location)
	// client, err := aiplatform.NewPredictionClient(ctx, option.WithEndpoint(apiEndpoint))
	// if err != nil {
	// 	return fmt.Errorf("unable to create prediction client: %v", err)
	// }
	// defer client.Close()

	gemma2Endpoint := fmt.Sprintf("projects/%s/locations/%s/endpoints/%s", projectID, location, endpointID)
	prompt := "Why is the sky blue?"
	parameters := map[string]interface{}{
		"temperature":     0.9,
		"maxOutputTokens": 1024,
		"topP":            1.0,
		"topK":            1,
	}

	// Encapsulate the prompt in a correct format for TPUs.
	// Pay attention that prompt should be set in "inputs" field.
	// Example format: [{'inputs': 'Why is the sky blue?', 'parameters': {'temperature': 0.9}}]
	promptValue, err := structpb.NewValue(map[string]interface{}{
		"inputs":     prompt,
		"parameters": parameters,
	})
	if err != nil {
		fmt.Fprintf(w, "unable to convert prompt to Value: %v", err)
		return err
	}

	req := &aiplatformpb.PredictRequest{
		Endpoint:  gemma2Endpoint,
		Instances: []*structpb.Value{promptValue},
	}

	resp, err := client.Predict(ctx, req)
	if err != nil {
		return err
	}

	prediction := resp.GetPredictions()
	value := prediction[0].GetStringValue()
	fmt.Fprintf(w, "%v", value)

	return nil
}
```

<br />


## 清理


若要避免因本教學課程所使用的資源而向您的 Google Cloud 帳戶收費，請刪除包含這些資源的專案，或保留專案並刪除個別資源。

### 刪除專案

> [!CAUTION]
> **警告**：刪除專案會產生下列影響：
>
> - **專案中的所有內容都會被刪除。** 如果您在本文件的工作中使用了既有專案，刪除該專案時，也會一併刪除您在該專案中所做的任何其他工作。
> - **自訂專案 ID 將會遺失。** 您在建立此專案時，可能建立了日後想使用的自訂專案 ID。若要保留使用專案 ID 的 URL（例如 `appspot.com` URL），請刪除專案內選定的資源，而非刪除整個專案。
>
>
> 如果您打算探索多種架構、教學課程或快速入門，重複使用專案有助於避免超出專案配額上限。

1. 在 Google Cloud 主控台中，前往**管理資源**頁面。

   [前往管理資源](https://console.cloud.google.com/iam-admin/projects)
2. 在專案清單中，選取您要刪除的專案，然後點按 **Delete**。
3. 在對話框中輸入專案 ID，然後點按 **Shut down**，即可刪除專案。

<br />

### 刪除個別資源

如果您要保留專案，請刪除本教學課程所使用的資源：

- 取消部署模型並刪除端點
- 從 Model Registry 中刪除模型

#### 取消部署模型並刪除端點

使用下列其中一種方法，取消部署模型並刪除端點。

> [!NOTE]
> **注意：** 所有模型都從端點取消部署之後，您才能刪除該端點。

### 主控台

1. 在 Google Cloud 主控台中，點按 **Online prediction**，然後點按 **Endpoints**。

   [前往 Endpoints 頁面](https://console.cloud.google.com/agent-platform/endpoints)
2. 在 **Region** 下拉式清單中，選擇您部署端點的區域。

3. 點按端點名稱，開啟詳細資料頁面。例如：`gemma2-2b-it-mg-one-click-deploy`。

4. 在 `Gemma 2 (Version 1)` 模型所在的列上，點按 **Actions**，然後點按 **Undeploy model from endpoint**。

5. 在 **Undeploy model from endpoint** 對話框中，點按 **Undeploy**。

6. 點按 **Back** 按鈕，返回 **Endpoints** 頁面。

   [前往 Endpoints 頁面](https://console.cloud.google.com/agent-platform/online-prediction/endpoints)
7. 在 `gemma2-2b-it-mg-one-click-deploy` 列的末端，點按 **Actions**，然後選取 **Delete endpoint**。

8. 在確認提示中，點按 **Confirm**。

### gcloud

若要使用 Google Cloud CLI 取消部署模型並刪除端點，請按照下列步驟操作。

在這些指令中，請替換：

- <var translate="no">PROJECT_ID</var>：您的專案名稱
- <var translate="no">LOCATION_ID</var>：您部署模型與端點的區域
- <var translate="no">ENDPOINT_ID</var>：端點 ID
- <var translate="no">DEPLOYED_MODEL_NAME</var>：模型的顯示名稱
- <var translate="no">DEPLOYED_MODEL_ID</var>：模型 ID

1. 執行 [`gcloud ai endpoints list`](https://docs.cloud.google.com/sdk/gcloud/reference/ai/endpoints/list.md.txt) 指令，取得端點 ID。此指令會列出您專案中所有端點的端點 ID。請記下本教學課程所用端點的 ID。

   ```bash
   gcloud ai endpoints list \
       --project=PROJECT_ID \
       --region=LOCATION_ID
   ```

   輸出看起來像這樣。在輸出中，該 ID 稱為 `ENDPOINT_ID`。

       Using endpoint [https://us-central1-aiplatform.googleapis.com/]
       ENDPOINT_ID: 1234567891234567891
       DISPLAY_NAME: gemma2-2b-it-mg-one-click-deploy

2. 執行 [`gcloud ai models describe`](https://docs.cloud.google.com/sdk/gcloud/reference/ai/models/describe.md.txt) 指令，取得模型 ID。請記下您在本教學課程中部署的模型 ID。

   ```bash
   gcloud ai models describe DEPLOYED_MODEL_NAME \
       --project=PROJECT_ID \
       --region=LOCATION_ID
   ```

   節略後的輸出看起來像這樣。在輸出中，該 ID 稱為 `deployedModelId`。

       Using endpoint [https://us-central1-aiplatform.googleapis.com/]
       artifactUri: [URI removed]
       baseModelSource:
         modelGardenSource:
           publicModelName: publishers/google/models/gemma2
       ...
       deployedModels:
       - deployedModelId: '1234567891234567891'
         endpoint: projects/12345678912/locations/us-central1/endpoints/12345678912345
       displayName: gemma2-2b-it-12345678912345
       etag: [ETag removed]
       modelSourceInfo:
         sourceType: MODEL_GARDEN
       name: projects/123456789123/locations/us-central1/models/gemma2-2b-it-12345678912345
       ...

3. 將模型從端點取消部署。您需要前述指令取得的端點 ID 與模型 ID。

   ```bash
   gcloud ai endpoints undeploy-model ENDPOINT_ID \
       --project=PROJECT_ID \
       --region=LOCATION_ID \
       --deployed-model-id=DEPLOYED_MODEL_ID
   ```

   此指令不會產生任何輸出。
4. 執行 [`gcloud ai endpoints delete`](https://docs.cloud.google.com/sdk/gcloud/reference/ai/endpoints/delete.md.txt) 指令，刪除端點。

   ```bash
   gcloud ai endpoints delete ENDPOINT_ID \
       --project=PROJECT_ID \
       --region=LOCATION_ID
   ```

   出現提示時，輸入 `y` 確認。此指令不會產生任何輸出。

#### 刪除模型

### 主控台

1. 從 Google Cloud 主控台的 Agent Platform 區段前往 **Model Registry** 頁面。

   [前往 Model Registry 頁面](https://console.cloud.google.com/agent-platform/models)
2. 在 **Region** 下拉式清單中，選擇您部署模型的區域。

3. 在 `gemma2-2b-it-1234567891234` 列的末端，點按 **Actions**。

4. 選取 **Delete model**。

   刪除模型時，所有相關聯的模型版本與評估都會從您的 Google Cloud 專案中刪除。
5. 在確認提示中，點按 **Delete**。

### gcloud

若要使用 Google Cloud CLI 刪除模型，請將模型的顯示名稱與區域提供給 [`gcloud ai models delete`](https://docs.cloud.google.com/sdk/gcloud/reference/ai/models/delete.md.txt) 指令。

```bash
gcloud ai models delete DEPLOYED_MODEL_NAME \
    --project=PROJECT_ID \
    --region=LOCATION_ID
```

將 <var translate="no">DEPLOYED_MODEL_NAME</var> 替換為模型的顯示名稱。將 <var translate="no">PROJECT_ID</var> 替換為您的專案名稱。將 <var translate="no">LOCATION_ID</var> 替換為您部署模型的區域。

## 後續步驟

- 進一步瞭解 [Gemma 開放模型](https://gemma.ai/)。
- 閱讀 [Gemma 使用條款](https://gemma.ai/resources/terms/)。
- 進一步瞭解[開放模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/use-open-models.md.txt)。
- 瞭解如何[部署經過微調的模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deploy/overview.md.txt#deploy-a-tuned-model)。
- 進一步瞭解您慣用語言的 `PredictionServiceClient`：[Python](https://docs.cloud.google.com/python/docs/reference/aiplatform/1.18.2/google.cloud.aiplatform_v1beta1.services.prediction_service.PredictionServiceClient)、[Node.js](https://docs.cloud.google.com/nodejs/docs/reference/aiplatform/3.13.0/aiplatform/v1.predictionserviceclient)、[Java](https://docs.cloud.google.com/java/docs/reference/google-cloud-aiplatform/latest/com.google.cloud.aiplatform.v1.PredictionServiceClient.md.txt)，或 [Go](https://docs.cloud.google.com/go/docs/reference/cloud.google.com/go/aiplatform/1.0.0/apiv1.md.txt#cloud_google_com_go_aiplatform_apiv1_PredictionClient_Predict)。
