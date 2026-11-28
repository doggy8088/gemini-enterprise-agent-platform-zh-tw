---
title: "在 Model Garden 中使用模型"
original_title: "Use models"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-garden/use-models"
lastmod: "2026-11-20T00:25:30+00:00"
---

在 Google Cloud 主控台中使用 Model Garden，探索、測試、調校及部署模型。您也可以使用 Google Cloud CLI 部署 Model Garden 模型。

## 傳送測試提示詞

1. 在 Google Cloud 主控台中，前往 **Model Garden** 頁面。

   [前往 Model Garden](https://console.cloud.google.com/agent-platform/model-garden)
2. 找到您要測試的受支援模型，按一下 **View details**。

3. 按一下 **Open prompt design**。

   系統會將您帶往 **Prompt design** 頁面。
4. 在 **Prompt** 中，輸入您要測試的提示詞。

5. 選用：設定模型參數。

6. 按一下 **Submit**。

## 調校模型

1. 在 Google Cloud 主控台中，前往 **Model Garden** 頁面。

   [前往 Model Garden](https://console.cloud.google.com/agent-platform/model-garden)
2. 在 **Search models** 中輸入 **Gemma 3**，然後按一下
   放大鏡圖示進行搜尋。

3. 在 **Gemma 3** 模型資訊卡上按一下 **View details**。

4. 按一下 **Open fine-tuning pipeline**。

   系統會將您帶往 Agent Platform Pipelines 頁面。
5. 如要開始調校，請按一下 **Create run**。

### 在筆記本中調校

大多數開放原始碼基礎模型與可微調模型的模型資訊卡，都支援在筆記本中調校。

1. 在 Google Cloud 主控台中，前往 **Model Garden** 頁面。

   [前往 Model Garden](https://console.cloud.google.com/agent-platform/model-garden)
2. 找到您要調校的受支援模型，前往其模型資訊卡。

3. 按一下 **Open notebook**。

## 部署開放模型

您可以使用模型在 Google Cloud 主控台中的模型資訊卡部署模型，也可以透過程式部署。

如需設定 Google Gen AI SDK 或 Google Cloud CLI 的詳細資訊，
請參閱 [Google Gen AI SDK](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/sdks/overview.md.txt) 總覽或
[安裝 Google Cloud CLI](https://docs.cloud.google.com/sdk/docs/install)。

### Console

1. 在 Google Cloud 主控台中，前往 **Model Garden** 頁面。

   [前往 Model Garden](https://console.cloud.google.com/agent-platform/model-garden)
2. 找到您要部署的受支援模型，按一下其模型資訊卡。

3. 按一下 **Deploy**，開啟 **Deploy model** 窗格。

4. 在 **Deploy model** 窗格中，指定部署的詳細資訊。

   1. 使用或修改系統生成的模型與端點名稱。
   2. 選取建立模型端點的位置。
   3. 選取部署中每個節點要使用的機器類型。
   4. 如要使用 Compute Engine 預留資源，請在 **Deployment
      settings** 部分下方選取 **Advanced**。

   在 **Reservation type** 欄位中，選取預留類型。預留資源必須符合您指定的機器規格。
   - **Automatically use created reservation**：Gemini Enterprise Agent Platform 會自動選取屬性相符的允許預留資源。如果自動選取的預留資源沒有容量，Gemini Enterprise Agent Platform 會使用一般 Google Cloud 資源池。
   - **Select specific reservations**：Gemini Enterprise Agent Platform 會使用特定預留資源。如果您選取的預留資源沒有容量，系統會擲回錯誤。
   - **Don't use**（預設）：Gemini Enterprise Agent Platform 會使用一般 Google Cloud 資源池。此值的效果與不指定預留資源相同。
5. 按一下 **Deploy**。


### Python

如要了解如何安裝或更新 Vertex AI SDK for Python，請參閱[安裝 Vertex AI SDK for Python](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk)。

如需詳細資訊，請參閱
[Python API 參考文件](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest.md.txt)。

1. 列出您可以部署的模型，並記錄要部署的模型 ID。您可以選擇只列出
   Model Garden 中受支援的 Hugging Face 模型，甚至依模型名稱篩選。輸出內容
   不包含任何已調校的模型。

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
2. 使用上一個步驟的模型 ID，查看模型的部署規格。您可以查看
   Model Garden 已為特定模型驗證過的機器類型、加速器類型與
   容器映像檔 URI。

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
3. 將模型部署至端點。除非您指定額外的引數與值，否則 Model Garden 會使用預設
   部署設定。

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

### REST

先列出所有可部署的模型，再取得要部署之模型的 ID。接著，您可以使用其預設設定與端點部署模型，或者自訂部署方式，例如設定特定的機器類型或使用專用端點。


### 1. 列出您可以部署的模型


使用任何請求資料之前，
請先進行下列替換：

- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：您的 Google Cloud 專案 ID。
- <var class="edit" scope="PARAMS" translate="no">QUERY_PARAMETERS</var>：如要列出 Model Garden 模型，請加入下列查詢參數 `listAllVersions=True&filter=can_deploy(true)`。如要列出 Hugging Face 模型，請將篩選器設為 `alt=json&is_hf_wildcard(true)+AND+labels.VERIFIED_DEPLOYMENT_CONFIG%3DVERIFIED_DEPLOYMENT_SUCCEED&listAllVersions=True`。


HTTP 方法與 URL：

```
GET https://us-central1-aiplatform.googleapis.com/v1/publishers/*/models?QUERY_PARAMETERS
```

如要傳送請求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **Note:** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以使用者帳戶登入 `gcloud` CLI，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)（會自動將您登入 `gcloud` CLI）。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


執行下列指令：

```
curl -X GET \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "x-goog-user-project: PROJECT_ID" \
     "https://us-central1-aiplatform.googleapis.com/v1/publishers/*/models?QUERY_PARAMETERS"
```

#### PowerShell

> [!NOTE]
> **Note:** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred"; "x-goog-user-project" = "PROJECT_ID" }

Invoke-WebRequest `
    -Method GET `
    -Headers $headers `
    -Uri "https://us-central1-aiplatform.googleapis.com/v1/publishers/*/models?QUERY_PARAMETERS" | Select-Object -Expand Content
```

您會收到類似下列內容的 JSON 回應。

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

### 2. 部署模型

從 Model Garden 部署模型，或部署來自 Hugging Face 的模型。您也可以指定額外的 JSON 欄位，自訂部署方式。

#### 使用預設設定部署模型。


使用任何請求資料之前，
請先進行下列替換：

- <var class="edit" scope="LOCATION" translate="no">LOCATION</var>：部署模型所在的區域。
- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：您的 Google Cloud 專案 ID。
- <var class="edit" scope="MODEL_ID" translate="no">MODEL_ID</var>：要部署之模型的 ID，可從列出所有可部署模型時取得。ID 使用下列格式：publishers/<var translate="no">PUBLISHER_NAME</var>/models/ <var translate="no">MODEL_NAME</var>@<var translate="no">MODEL_VERSION</var>。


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

如要傳送請求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **Note:** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以使用者帳戶登入 `gcloud` CLI，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)（會自動將您登入 `gcloud` CLI）。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中。
在終端機中執行下列指令，在目前目錄中建立或覆寫
此檔案：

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
> **Note:** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中。
在終端機中執行下列指令，在目前目錄中建立或覆寫
此檔案：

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

您會收到類似下列內容的 JSON 回應。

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


使用任何請求資料之前，
請先進行下列替換：

- <var class="edit" scope="LOCATION" translate="no">LOCATION</var>：部署模型所在的區域。
- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：您的 Google Cloud 專案 ID。
- <var class="edit" scope="MODEL_ID" translate="no">MODEL_ID</var>：要部署的 Hugging Face 模型 ID，可從列出所有可部署模型時取得。ID 使用下列格式：<var translate="no">PUBLISHER_NAME</var>/<var translate="no">MODEL_NAME</var>。
- <var class="edit" scope="ACCESS_TOKEN" translate="no">ACCESS_TOKEN</var>：如果模型有存取限制，請提供[存取 token](https://huggingface.co/docs/hub/en/security-tokens)。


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

如要傳送請求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **Note:** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以使用者帳戶登入 `gcloud` CLI，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)（會自動將您登入 `gcloud` CLI）。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中。
在終端機中執行下列指令，在目前目錄中建立或覆寫
此檔案：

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
> **Note:** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中。
在終端機中執行下列指令，在目前目錄中建立或覆寫
此檔案：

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

您會收到類似下列內容的 JSON 回應。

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

#### 部署自訂設定的模型


使用任何請求資料之前，
請先進行下列替換：

- <var class="edit" scope="LOCATION" translate="no">LOCATION</var>：部署模型所在的區域。
- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：您的 Google Cloud 專案 ID。
- <var class="edit" scope="MODEL_ID" translate="no">MODEL_ID</var>：要部署之模型的 ID，可從列出所有可部署模型時取得。ID 使用下列格式：publishers/<var translate="no">PUBLISHER_NAME</var>/models/ <var translate="no">MODEL_NAME</var>@<var translate="no">MODEL_VERSION</var>，例如 `google/gemma@gemma-2b` 或 `stabilityai/stable-diffusion-xl-base-1.0`。
- <var class="edit" scope="MACHINE_TYPE" translate="no">MACHINE_TYPE</var>：定義要為模型部署的資源組合，例如 `g2-standard-4`。
- <var class="edit" scope="ACCELERATOR_TYPE" translate="no">ACCELERATOR_TYPE</var>：指定要加入部署的加速器，在處理密集工作負載時有助於提升效能，例如 `NVIDIA_L4`
- <var class="edit" scope="ACCELERATOR_COUNT" translate="no">ACCELERATOR_COUNT</var>：部署中要使用的加速器數量。
- `reservation_affinity_type`：如要為部署使用既有的 Compute Engine 預留資源，請指定任一預留資源或特定預留資源。如果指定此值，請勿指定 `spot`。
- `spot`：是否為部署使用 Spot VM。
- <var class="edit" scope="IMAGE_URI" translate="no">IMAGE_URI</var>：要使用的容器映像檔位置，例如 `us-docker.pkg.dev/vertex-ai/vertex-vision-model-garden-dockers/pytorch-vllm-serve:20241016_0916_RC00_maas`
- <var class="edit" scope="CONTAINER_ARGS" translate="no">CONTAINER_ARGS</var>：部署期間要傳遞給容器的引數。
- <var class="edit" scope="CONTAINER_PORT" translate="no">CONTAINER_PORT</var>：容器的通訊埠號。
- `fast_tryout_enabled`：測試模型時，您可以選擇使用更快速的部署方式。此選項僅適用於特定機器類型的熱門模型。啟用後，您無法指定模型或部署設定。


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

如要傳送請求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **Note:** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以使用者帳戶登入 `gcloud` CLI，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)（會自動將您登入 `gcloud` CLI）。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中。
在終端機中執行下列指令，在目前目錄中建立或覆寫
此檔案：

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
> **Note:** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中。
在終端機中執行下列指令，在目前目錄中建立或覆寫
此檔案：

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

您會收到類似下列內容的 JSON 回應。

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

### gcloud

開始之前，請指定配額專案來執行下列指令。您執行的指令會計入該專案的配額。如需詳細資訊，請參閱[設定配額專案](https://docs.cloud.google.com/docs/quotas/set-quota-project.md.txt)。

1. 執行 `gcloud ai model-garden
   models list` 指令，列出您可以部署的模型。此指令會列出所有模型 ID，以及哪些模型可以自行部署。

   ```bash
   gcloud ai model-garden models list
   ```

   在輸出內容中，找到要部署的模型 ID。下列範例顯示
   精簡後的輸出內容。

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

   輸出內容不包含任何已調校的模型或 Hugging Face 模型。如要查看
   哪些 Hugging Face 模型受支援，請加入
   `--can-deploy-hugging-face-models` 旗標。
2. 如要查看模型的部署規格，請執行 `gcloud ai
   model-garden models list-deployment-config` 指令。您可以查看
   Model Garden 為特定模型支援的機器類型、加速器類型與容器映像檔 URI。

   ```bash
   gcloud ai model-garden models list-deployment-config \
       --model=MODEL_ID
   ```

   將 <var translate="no">MODEL_ID</var> 替換為上一個清單指令中的模型 ID，
   例如 `google/gemma@gemma-2b` 或
   `stabilityai/stable-diffusion-xl-base-1.0`。
3. 執行 `gcloud ai model-garden models
   deploy` 指令，將模型部署至端點。Model Garden 會為您的
   端點生成顯示名稱，並使用預設部署設定，除非您指定
   額外的引數與值。

   如要以非同步方式執行指令，請加入 `--asynchronous` 旗標。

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
   - <var translate="no">MODEL_ID</var>：上一個清單指令中的模型 ID。對於 Hugging Face 模型，請使用 Hugging Face 模型 URL 格式，例如 `stabilityai/stable-diffusion-xl-base-1.0`。
   - <var translate="no">MACHINE_TYPE</var>：定義要為模型部署的資源組合，例如 `g2-standard-4`。
   - <var translate="no">ACCELERATOR_TYPE</var>：指定要加入部署的加速器，在處理密集工作負載時有助於提升效能，例如 `NVIDIA_L4`。
   - <var translate="no">ENDPOINT_NAME</var>：已部署之 Gemini Enterprise Agent Platform 端點的名稱。
   - <var translate="no">HF_ACCESS_TOKEN</var>：對於 Hugging Face 模型，如果模型有存取限制，請提供[存取 token](https://huggingface.co/docs/hub/en/security-tokens)。
   - <var translate="no">RESERVATION_RESOURCE_NAME</var>：如要使用特定的 [Compute Engine 預留資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/use-reservations.md.txt)，請指定預留資源的名稱。如果您指定特定預留資源，就無法指定 `any-reservation`。

   輸出內容包括 Model Garden
   使用的部署設定、端點 ID 與部署作業 ID，您可以用它來
   查看部署狀態。

       Using the default deployment configuration:
        Machine type: g2-standard-12
        Accelerator type: NVIDIA_L4
        Accelerator count: 1

       The project has enough quota. The current usage of quota for accelerator type NVIDIA_L4 in region us-central1 is 0 out of 28.

       Deploying the model to the endpoint. To check the deployment status, you can try one of the following methods:
       1) Look for endpoint `ENDPOINT_DISPLAY_NAME` at the [Agent Platform] -> [Online prediction] tab in Cloud Console
       2) Use `gcloud ai operations describe OPERATION_ID --region=LOCATION` to find the status of the deployment long-running operation

4. 如要查看部署的詳細資訊，請執行 `gcloud ai endpoints list
   --list-model-garden-endpoints-only` 指令：

   ```bash
   gcloud ai endpoints list --list-model-garden-endpoints-only \
       --region=LOCATION_ID
   ```

   將 <var translate="no">LOCATION_ID</var> 替換為您部署模型所在的區域。

   輸出內容包括所有從
   Model Garden 建立的端點，並包含端點 ID、
   端點名稱，以及端點是否與已部署模型相關聯等資訊。
   如要找到您的部署，請尋找上一個指令傳回的端點名稱。


### Terraform


如要了解如何套用或移除 Terraform 設定，請參閱
[Terraform 基本指令](https://docs.cloud.google.com/docs/terraform/basic-commands.md.txt)。


如需詳細資訊，請參閱
[Terraform 供應商參考文件](https://registry.terraform.io/providers/hashicorp/google/latest/docs)。

### 部署模型

下列範例使用預設
設定，將 `gemma-3-1b-it` 模型部署至 `us-central1` 中新的
Agent Platform 端點。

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

如要部署自訂設定的模型，請參閱 [Agent Platform Endpoint
with Model Garden
Deployment](https://registry.terraform.io/providers/hashicorp/google/latest/docs/resources/vertex_ai_endpoint_with_model_garden_deployment)
了解詳情。

### 套用設定

```bash
terraform init
terraform plan
terraform apply
```

套用設定後，Terraform 會佈建新的
Agent Platform 端點，並部署指定的開放模型。

### 清除

如要刪除端點與模型部署，請執行下列指令：

```bash
terraform destroy
```

<br />

## 部署合作夥伴模型並提出預測請求

在 Google Cloud 主控台中，前往 **Model Garden** 頁面，使用
**Model collections** 篩選器查看 **Self-deploy partner models**。
從可自行部署的合作夥伴模型清單中選擇，並按一下 **Enable** 購買模型。

您必須部署在合作夥伴要求的機器類型上，如其 Model Garden
模型資訊卡中「Recommended hardware configuration」部分所述。部署後，模型服務資源會位於安全的
Google 代管專案中。

> [!NOTE]
> **Note:** 對於自行部署的合作夥伴模型，如果您的配額充足，但在部署期間遇到服務配額問題，請參閱[取得支援](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/support/getting-support.md.txt)。

### Console

1. 在 Google Cloud 主控台中，前往 **Model Garden** 頁面。

   [前往 Model Garden](https://console.cloud.google.com/agent-platform/model-garden)
2. 如要找到特定模型，請在 Model Garden
   搜尋框中輸入其名稱。

3. 如要查看所有您可以自行部署的模型，請在篩選窗格的 **Model
   collections** 部分中，選取 **Self-deploy partner
   models**。產生的清單包含所有可自行部署的合作夥伴
   模型。

4. 按一下要部署之模型的名稱，開啟其模型資訊卡。

5. 按一下 **Deploy options**。

6. 在 **Deploy on Agent Platform** 窗格中，設定您的部署，
   例如位置與機器類型。

7. 按一下 **Deploy**。

部署完成後，您可以使用 SDK
或 API 提出預測請求。模型資訊卡的「Documentation」部分提供額外說明。

### Python

如要了解如何安裝或更新 Vertex AI SDK for Python，請參閱[安裝 Vertex AI SDK for Python](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk)。

如需詳細資訊，請參閱
[Python API 參考文件](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest.md.txt)。

### 一鍵部署模型

您可以透過一鍵部署，自行部署合作夥伴模型。

1. 使用上一個步驟的模型 ID，查看模型的部署規格。您可以查看
   Model Garden 已為特定模型驗證過的機器類型、加速器類型與
   容器映像檔 URI。

   ```python
   import agentplatform

   client = agentplatform.Client(
       project="PROJECT_ID",
       location="us-central1",
   )

   deploy_options = client.model_garden.list_publisher_model_deploy_options(
       model="PUBLISHER/MODEL@VERSION",
   )
   print(deploy_options)
   ```
2. 透過一鍵部署部署模型。此呼叫會等待模型
   開始提供服務，並傳回端點與已部署
   模型的資源名稱。

   ```python
   import agentplatform
   from agentplatform import types

   client = agentplatform.Client(
       project="PROJECT_ID",
       location="us-central1",
   )

   response = client.model_garden.deploy_publisher_model(
       model="PUBLISHER/MODEL@VERSION",
       config=types.DeployPublisherModelConfig(
           machine_type="MACHINE_TYPE",
           accelerator_type="ACCELERATOR_TYPE",
           accelerator_count=ACCELERATOR_COUNT,
           min_replica_count=1,
           max_replica_count=1,
       ),
   )
   print(response.endpoint)
   ```

### 多步驟部署

您也可以上傳合作夥伴模型、建立端點，並手動部署
模型。

在程式碼中，請替換下列預留位置：

> [!NOTE]
> **Note:** **machine type**、**accelerator type** 與 **accelerator count** 的值，都必須符合合作夥伴的其中一組建議設定。請查看合作夥伴的 Model Garden 模型資訊卡，了解建議設定。

- <var translate="no">LOCATION</var>：您打算部署模型與端點的區域。
- <var translate="no">PROJECT_ID</var>：您的專案 ID。
- <var translate="no">DISPLAY_NAME</var>：相關資源的描述性名稱。
- <var translate="no">PUBLISHER_NAME</var>：提供要上傳或部署之模型的合作夥伴名稱。
- <var translate="no">PUBLISHER_MODEL_NAME</var>：要上傳的模型名稱。
- <var translate="no">MACHINE_TYPE</var>：定義要為模型部署的資源組合，例如 `g2-standard-4`。您必須符合合作夥伴提供的其中一組設定。
- <var translate="no">ACCELERATOR_TYPE</var>：指定要加入部署的加速器，在處理密集工作負載時有助於提升效能，例如 `NVIDIA_L4`。您必須符合合作夥伴提供的其中一組設定。
- <var translate="no">ACCELERATOR_COUNT</var>：要使用的加速器數量。您必須符合合作夥伴提供的其中一組設定。
- <var translate="no">REQUEST_PAYLOAD</var>：要納入預測請求的欄位與值。請查看合作夥伴的 Model Garden 模型資訊卡，了解可用欄位。

```python
from google.cloud import aiplatform

aiplatform.init(project=PROJECT_ID, location=LOCATION)

# Upload a model
model = aiplatform.Model.upload(
    display_name="DISPLAY_NAME_MODEL",
    model_garden_source_model_name = f"publishers/PUBLISHER_NAME/models/PUBLISHER_MODEL_NAME",
)

# Create endpoint
my_endpoint = aiplatform.Endpoint.create(display_name="DISPLAY_NAME_ENDPOINT")

# Deploy model
MACHINE_TYPE = "MACHINE_TYPE"  # @param {type: "string"}
ACCELERATOR_TYPE = "ACCELERATOR_TYPE" # @param {type: "string"}
ACCELERATOR_COUNT = ACCELERATOR_COUNT # @param {type: "number"}

model.deploy(
    endpoint=my_endpoint,
    deployed_model_display_name="DISPLAY_NAME_DEPLOYED_MODEL",
    traffic_split={"0": 100},
    machine_type=MACHINE_TYPE,
    accelerator_type=ACCELERATOR_TYPE,
    accelerator_count=ACCELERATOR_COUNT,
    min_replica_count=1,
    max_replica_count=1,
)

# Unary call for predictions
PAYLOAD = {
    REQUEST_PAYLOAD
}

request = json.dumps(PAYLOAD)

response = my_endpoint.raw_predict(
    body = request,
    headers = {'Content-Type':'application/json'}
)

print(response)

# Streaming call for predictions
PAYLOAD = {
    REQUEST_PAYLOAD
}

request = json.dumps(PAYLOAD)

for stream_response in my_endpoint.stream_raw_predict(
    body = request,
    headers = {'Content-Type':'application/json'}
):
    print(stream_response)
```

### REST

先列出所有可部署的模型，再取得要部署之模型的 ID。接著，您可以使用其預設設定與端點部署模型，或者自訂部署方式，例如設定特定的機器類型或使用專用端點。


在範例 curl 指令中，請替換下列預留位置：

> [!NOTE]
> **Note:** **machine type**、**accelerator type** 與 **accelerator count** 的值，都必須符合合作夥伴的其中一組建議設定。請查看合作夥伴的 Model Garden 模型資訊卡，了解建議設定。

- <var translate="no">LOCATION</var>：您打算部署模型與端點的區域。
- <var translate="no">PROJECT_ID</var>：您的專案 ID。
- <var translate="no">DISPLAY_NAME</var>：相關資源的描述性名稱。
- <var translate="no">PUBLISHER_NAME</var>：提供要上傳或部署之模型的合作夥伴名稱。
- <var translate="no">PUBLISHER_MODEL_NAME</var>：要上傳的模型名稱。
- <var translate="no">ENDPOINT_ID</var>：端點的 ID。
- <var translate="no">MACHINE_TYPE</var>：定義要為模型部署的資源組合，例如 `g2-standard-4`。您必須符合合作夥伴提供的其中一組設定。
- <var translate="no">ACCELERATOR_TYPE</var>：指定要加入部署的加速器，在處理密集工作負載時有助於提升效能，例如 `NVIDIA_L4`。您必須符合合作夥伴提供的其中一組設定。
- <var translate="no">ACCELERATOR_COUNT</var>：要使用的加速器數量。您必須符合合作夥伴提供的其中一組設定。
- <var translate="no">REQUEST_PAYLOAD</var>：要納入預測請求的欄位與值。請查看合作夥伴的 Model Garden 模型資訊卡，了解可用欄位。

1. 上傳模型，將其加入您的 Model Registry。

   ```bash
   curl -X POST \
   -H "Authorization: Bearer $(gcloud auth print-access-token)" \
   -H "Content-Type: application/json" \
   https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/models:upload \
   -d '{
   "model": {
     "displayName": "DISPLAY_NAME_MODEL",
     "baseModelSource": {
       "modelGardenSource": {
         "publicModelName": f"publishers/PUBLISHER_NAME/models/PUBLISHER_MODEL_NAME",
       }
     }
   }
   }'
   ```
2. 建立端點。

   ```bash
   curl -X POST \
   -H "Authorization: Bearer $(gcloud auth print-access-token)" \
   -H "Content-Type: application/json" \
   https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/endpoints \
   -d '{
   "displayName": "DISPLAY_NAME_ENDPOINT"
   }'
   ```
3. 將上傳的模型部署至端點。

   ```bash
   curl -X POST \
   -H "Authorization: Bearer $(gcloud auth print-access-token)" \
   -H "Content-Type: application/json" \
   https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/endpoints/ENDPOINT_ID:deployModel \
   -d '{
   "deployedModel": {
     "model": f"projects/PROJECT_ID/locations/LOCATION/models/MODEL_ID",
     "displayName": "DISPLAY_NAME_DEPLOYED_MODEL",
     "dedicatedResources": {
      "machineSpec": {
         "machineType": "MACHINE_TYPE",
         "acceleratorType": "ACCELERATOR_TYPE",
         "acceleratorCount":"ACCELERATOR_COUNT",
      },
      "minReplicaCount": 1,
      "maxReplicaCount": 1
     },
   },
   "trafficSplit": {
     "0": 100
   }
   }'
   ```
4. 模型部署後，您可以提出一元或串流呼叫來取得
   預測結果。請查看合作夥伴的 Model Garden 模型資訊卡，了解
   支援哪些 API 方法。

   - 一元呼叫範例：

   ```bash
   curl -X POST \
   -H "Authorization: Bearer $(gcloud auth print-access-token)" \
   -H "Content-Type: application/json" \
   https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/endpoints/ENDPOINT_ID:rawPredict \
   -d 'REQUEST_PAYLOAD'
   ```
   - 串流呼叫範例：

   ```bash
   curl -X POST \
   -H "Authorization: Bearer $(gcloud auth print-access-token)" \
   -H "Content-Type: application/json" \
   https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/endpoints/ENDPOINT_ID:streamRawPredict \
   -d 'REQUEST_PAYLOAD'
   ```

## 將模型部署至私人端點

您可以將 Model Garden 的模型部署至 Private Service Connect (PSC) 端點，為模型建立安全且私密的連線。部署時搭配 PSC Network Endpoint Group，此設定也可以與內部及外部的區域 Application Load Balancer 整合。請按照下列步驟為您的模型設定 PSC 端點，確保私密連線。

1. 在 Google Cloud 主控台中，前往 **Model Garden** 頁面。

   [前往 Model Garden](https://console.cloud.google.com/agent-platform/model-garden)
2. 找到要部署的模型，按一下其模型資訊卡。

3. 按一下 **Deploy model**。
   在 **Deploy model** 窗格中，預先定義的部署設定是以公開專用端點為基礎。

4. 選取 **edit setting**，啟用包括私人存取在內的更多部署選項。

5. 設定您的部署設定。

   - 選取建立模型端點的位置。
   - 接受或修改系統生成的模型與端點名稱。
   - 為部署選取機器類型是選用項目，因為系統已為您預先選取建議設定。
   - 在 **Reservation type** 欄位中，選取預留類型。預留資源必須符合您指定的機器規格。
     - **Automatically use created reservation**：Gemini Enterprise Agent Platform 會選取屬性相符的可用預留資源。如果選取的預留資源沒有可用容量，Gemini Enterprise Agent Platform 會使用一般 Google Cloud 資源池。
     - **Select specific reservations**：Gemini Enterprise Agent Platform 會使用特定預留資源。如果您選取的預留資源沒有可用容量，部署會失敗。
     - **No reservation**（預設）：Gemini Enterprise Agent Platform 會使用一般 Google Cloud 資源池。
   - 設定您的可用性政策。
     - **Standard**：適合大多數工作負載。
     - **Spot**：適合可容忍錯誤的工作負載。
     - **Flex Start**：使用 Dynamic Workload Scheduling (DWS) 管理資源分配請求並排定優先順序
6. 設定端點的私人網路存取。

   - 選取 **Private (Private Service Connect)**
   - 選取 **Project IDs**。如要授予其他專案存取權，請在此輸入其專案 ID。如果留空，端點只能從目前專案內存取。
7. 按一下 **Deploy**

8. 如要查看您的部署，請前往 **Model Garden** 頁面並選取
   **View my endpoints and models**，在 **My Endpoints**
   部分中查看清單。請確認您已選取正確的區域，確保
   端點可見。選取端點後，狀態會顯示為
   **Deploying**，完成後會變更為 **Ready**。

9. 取得 Endpoint ID，然後開啟 Cloud Shell 執行下列操作，
   取得 Private Service Attachment URI：

   ```bash
   gcloud ai endpoints describe ENDPOINT_ID --region=REGION  | grep -i serviceAttachment:
   ```

   以下為範例：

       user@cloudshell:$ gcloud ai endpoints describe 2124795225560842240 --region=europe-west4 | grep -i serviceAttachment:
       Using endpoint [https://europe-west4-aiplatform.googleapis.com/]
           serviceAttachment: projects/o9457b320a852208e-tp/regions/europe-west4/serviceAttachments/gkedpm-52065579567eaf39bfe24f25f7981d

取得服務連結後，您可以透過下列方式存取
模型：

- 在與獲授權專案相同的 VPC 中[部署 PSC 端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/private-service-connect.md.txt#create_a_forwarding_rule)。這種方式可在混合式網路以及同一個 VPC 內連通。請注意，PSC 端點無法透過 VPC 對等互連連通。
- 部署 [Private Service Connect (PSC) Network Endpoint Group (NEG)](https://docs.cloud.google.com/vpc/docs/access-apis-managed-services-private-service-connect-backends.md.txt#create-neg)，您可以與允許的專案在同一個 VPC 中進行此操作。這可讓您透過內部或外部負載平衡器公開模型，帶來多項好處：
  - 透過 VPC 對等互連存取：負載平衡器可跨對等互連的 VPC 網路存取。
  - 安全功能：支援 Cloud Armor 與 Model Armor，協助保護您的端點。
  - 流量管理：支援進階流量轉送，例如主機與路徑重寫。
  - 集中存取：可使用單一 Application Load Balancer，透過路徑規則將流量轉送至模型。

## 查看或管理端點

如要查看及管理您的端點，請前往 Agent Platform
**Online prediction** 頁面。

[前往 Online prediction](https://console.cloud.google.com/agent-platform/online-prediction/endpoints)

Agent Platform 會列出您專案中特定
區域的所有端點。按一下端點即可查看其詳細資訊，例如哪些模型已部署
至該端點。

## 取消部署模型並刪除資源

如要停止已部署模型使用專案中的資源，請從其端點取消部署
模型。您必須先取消部署模型，才能刪除
端點與模型。

### 取消部署模型

從端點取消部署模型。

### Console

1. 在 Google Cloud 主控台中，前往 **Online
   prediction** 頁面上的 **Endpoints** 分頁。

   [前往 Endpoints](https://console.cloud.google.com/agent-platform/endpoints)
2. 在 **Region** 下拉式清單中，選擇端點所在的
   區域。

3. 按一下端點名稱，開啟詳細資訊頁面。

4. 在模型的該列中，按一下 **Actions**，然後選取
   **Undeploy model from endpoint**。

5. 在 **Undeploy model from endpoint** 對話框中，按一下 **Undeploy**。


### Python

如要了解如何安裝或更新 Vertex AI SDK for Python，請參閱[安裝 Vertex AI SDK for Python](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk)。

如需詳細資訊，請參閱
[Python API 參考文件](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest.md.txt)。

在程式碼中，請替換：

- <var translate="no">PROJECT_ID</var> 替換為您的專案 ID
- <var translate="no">LOCATION</var> 替換為您的區域，例如「us-central1」
- <var translate="no">ENDPOINT_ID</var> 替換為您的端點 ID

```python
from google.cloud import aiplatform

aiplatform.init(project=PROJECT_ID, location=LOCATION)

# To find out which endpoints are available, un-comment the line below:
# endpoints = aiplatform.Endpoint.list()

endpoint = aiplatform.Endpoint(ENDPOINT_ID)
endpoint.undeploy_all()
```

### gcloud

在這些指令中，請替換：

- <var translate="no">PROJECT_ID</var> 替換為您的專案名稱
- <var translate="no">LOCATION_ID</var> 替換為您部署模型與端點所在的區域
- <var translate="no">ENDPOINT_ID</var> 替換為端點 ID
- <var translate="no">MODEL_ID</var> 替換為清單模型指令中的模型 ID
- <var translate="no">DEPLOYED_MODEL_ID</var> 替換為已部署模型的 ID

1. 執行
   [`gcloud ai endpoints list`](https://docs.cloud.google.com/sdk/gcloud/reference/ai/endpoints/list.md.txt) 指令，找到與您的部署相關聯的端點 ID。

   ```bash
   gcloud ai endpoints list \
       --project=PROJECT_ID \
       --region=LOCATION_ID
   ```
2. 執行 [`gcloud ai models list`](https://docs.cloud.google.com/sdk/gcloud/reference/ai/models/list.md.txt)
   指令，找到模型 ID。

   ```bash
   gcloud ai models list \
       --project=PROJECT_ID \
       --region=LOCATION_ID
   ```
3. 使用上一個指令的模型 ID，執行 [`gcloud ai models describe`](https://docs.cloud.google.com/sdk/gcloud/reference/ai/models/describe.md.txt) 指令，取得已部署模型的 ID。

   ```bash
   gcloud ai models describe MODEL_ID \
       --project=PROJECT_ID \
       --region=LOCATION_ID
   ```

   精簡後的輸出內容類似下列範例。在輸出內容中，
   此 ID 稱為 `deployedModelId`。

       Using endpoint [https://us-central1-aiplatform.googleapis.com/]
       artifactUri: [URI removed]
       baseModelSource:
         modelGardenSource:
           publicModelName: publishers/google/models/gemma2
       ...
       deployedModels:
       -   deployedModelId: '1234567891234567891'
         endpoint: projects/12345678912/locations/us-central1/endpoints/12345678912345
       displayName: gemma2-2b-it-12345678912345
       etag: [ETag removed]
       modelSourceInfo:
         sourceType: MODEL_GARDEN
       name: projects/123456789123/locations/us-central1/models/gemma2-2b-it-12345678912345
       ...

4. 執行 [`gcloud ai endpoints undeploy-model`](https://docs.cloud.google.com/sdk/gcloud/reference/ai/endpoints/undeploy-model.md.txt) 指令，使用前面指令取得的端點 ID 與已部署模型
   ID，從端點取消部署
   模型。

   ```bash
   gcloud ai endpoints undeploy-model ENDPOINT_ID \
       --project=PROJECT_ID \
       --region=LOCATION_ID \
       --deployed-model-id=DEPLOYED_MODEL_ID
   ```

   此指令不會產生任何輸出。


<br />

### 刪除端點

刪除與您的模型
部署相關聯的 Gemini Enterprise Agent Platform 端點。

### Console

1. 在 Google Cloud 主控台中，前往 **Online
   prediction** 頁面上的 **Endpoints** 分頁。

   [前往 Endpoints](https://console.cloud.google.com/agent-platform/endpoints)
2. 在 **Region** 下拉式清單中，選擇端點所在的
   區域。

3. 在端點該列的結尾，按一下 **Actions**，然後選取
   **Delete endpoint**。

4. 在確認提示中，按一下 **Confirm**。


### Python

如要了解如何安裝或更新 Vertex AI SDK for Python，請參閱[安裝 Vertex AI SDK for Python](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk)。

如需詳細資訊，請參閱
[Python API 參考文件](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest.md.txt)。

在程式碼中，請替換：

- <var translate="no">PROJECT_ID</var> 替換為您的專案 ID
- <var translate="no">LOCATION</var> 替換為您的區域，例如「us-central1」
- <var translate="no">ENDPOINT_ID</var> 替換為您的端點 ID

```python
from google.cloud import aiplatform

aiplatform.init(project=PROJECT_ID, location=LOCATION)

# To find out which endpoints are available, un-comment the line below:
# endpoints = aiplatform.Endpoint.list()

endpoint = aiplatform.Endpoint(ENDPOINT_ID)
endpoint.delete()
```

### gcloud

在這些指令中，請替換：

<br />

- <var translate="no">PROJECT_ID</var> 替換為您的專案名稱
- <var translate="no">LOCATION_ID</var> 替換為您部署模型與端點所在的區域
- <var translate="no">ENDPOINT_ID</var> 替換為端點 ID

1. 執行
   [`gcloud ai endpoints list`](https://docs.cloud.google.com/sdk/gcloud/reference/ai/endpoints/list.md.txt) 指令，取得要刪除的端點 ID。此指令會列出
   您專案中所有端點的端點 ID。

   ```bash
   gcloud ai endpoints list \
       --project=PROJECT_ID \
       --region=LOCATION_ID
   ```
2. 執行 [`gcloud ai endpoints delete`](https://docs.cloud.google.com/sdk/gcloud/reference/ai/endpoints/delete.md.txt) 指令，刪除
   端點。

   ```bash
   gcloud ai endpoints delete ENDPOINT_ID \
       --project=PROJECT_ID \
       --region=LOCATION_ID
   ```

   系統提示時，請輸入 `y` 確認。此指令不會產生任何輸出。


<br />

### 刪除模型

刪除與您的模型部署相關聯的模型資源。

### Console

1. 從 Google Cloud 主控台的 Agent Platform 部分，前往 **Model Registry** 頁面。

   [前往 Model Registry 頁面](https://console.cloud.google.com/agent-platform/models)
2. 在 **Region** 下拉式清單中，選擇您部署
   模型的區域。

3. 在模型的該列中，按一下 **Actions**，然後選取
   **Delete model**。

   刪除模型時，所有相關聯的模型版本與評估結果都會
   從您的 Google Cloud 專案中刪除。
4. 在確認提示中，按一下 **Delete**。


### Python

如要了解如何安裝或更新 Vertex AI SDK for Python，請參閱[安裝 Vertex AI SDK for Python](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk)。

如需詳細資訊，請參閱
[Python API 參考文件](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest.md.txt)。

在程式碼中，請替換：

- <var translate="no">PROJECT_ID</var> 替換為您的專案 ID
- <var translate="no">LOCATION</var> 替換為您的區域，例如「us-central1」
- <var translate="no">MODEL_ID</var> 替換為您的模型 ID

```python
from google.cloud import aiplatform

aiplatform.init(project=PROJECT_ID, location=LOCATION)

# To find out which models are available in Model Registry, un-comment the line below:
# models = aiplatform.Model.list()

model = aiplatform.Model(MODEL_ID)
model.delete()
```

### gcloud

在這些指令中，請替換：

<br />

- <var translate="no">PROJECT_ID</var> 替換為您的專案名稱
- <var translate="no">LOCATION_ID</var> 替換為您部署模型與端點所在的區域
- <var translate="no">MODEL_ID</var> 替換為清單模型指令中的模型 ID

1. 執行
   [`gcloud ai models list`](https://docs.cloud.google.com/sdk/gcloud/reference/ai/models/list.md.txt) 指令，找到要刪除的模型 ID。

   ```bash
   gcloud ai models list \
       --project=PROJECT_ID \
       --region=LOCATION_ID
   ```
2. 執行 [`gcloud ai models delete`](https://docs.cloud.google.com/sdk/gcloud/reference/ai/models/delete.md.txt) 指令，透過提供模型 ID 與模型的位置來刪除模型。

   ```bash
   gcloud ai models delete MODEL_ID \
       --project=PROJECT_ID \
       --region=LOCATION_ID
   ```

<br />

## 查看程式碼範例

大多數特定任務解決方案模型的模型資訊卡都包含程式碼範例，
您可以複製並測試。

1. 在 Google Cloud 主控台中，前往 **Model Garden** 頁面。

   [前往 Model Garden](https://console.cloud.google.com/agent-platform/model-garden)
2. 找到您要查看程式碼範例的受支援模型，按一下
   **Documentation** 分頁。

3. 頁面會捲動至文件部分，範例程式碼會嵌入其中。

## 建立視覺應用程式

適用的電腦視覺模型的模型資訊卡支援建立視覺
應用程式。

1. 在 Google Cloud 主控台中，前往 **Model Garden** 頁面。

   [前往 Model Garden](https://console.cloud.google.com/agent-platform/model-garden)
2. 在 Task specific solutions 部分中找到您要
   用來建立視覺應用程式的視覺模型，按一下 **View details**。

3. 按一下 **Build app**。

   系統會將您帶往 Gemini Enterprise Agent Platform Vision。
4. 在 **Application name** 中，輸入應用程式的名稱，然後按一下
   **Continue**。

5. 選取計費方案並按一下 **Create**。

   系統會將您帶往 Agent Platform Vision Studio，您可以在該處繼續
   建立您的電腦視覺應用程式。
