---
title: "模型共同代管"
original_title: "Model co-hosting"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/model-co-hosting"
lastmod: "2026-11-20T00:25:24+00:00"
---

> [!NOTE]
> To learn more,
> run the " Endpoint and shared VM" notebook in one of the following
> environments:
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)Open in Colab](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/community/ml_ops/stage5/get_started_with_vertex_endpoint_and_shared_vm.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)Open in Colab Enterprise](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fcommunity%2Fml_ops%2Fstage5%2Fget_started_with_vertex_endpoint_and_shared_vm.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)Open
> in Agent Platform Workbench](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/vertex-ai-samples/main/notebooks/community/ml_ops/stage5/get_started_with_vertex_endpoint_and_shared_vm.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)View on GitHub](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/community/ml_ops/stage5/get_started_with_vertex_endpoint_and_shared_vm.ipynb)

Gemini Enterprise Agent Platform 模型預設會部署到各自的虛擬機器（VM）執行個體。Gemini Enterprise Agent Platform 提供在同一部 VM 上共同代管模型的功能，具有下列優點：

- 跨多個部署共用資源。
- 以符合成本效益的方式提供模型服務。
- 提升記憶體與運算資源的利用率。

本指南說明如何在 Gemini Enterprise Agent Platform 上跨多個部署共用資源。

## 總覽

模型共同代管支援引入了 [`DeploymentResourcePool`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.deploymentResourcePools.md.txt) 的概念，它會將在單一 VM 內共用資源的模型部署分組。多個端點可以部署在 `DeploymentResourcePool` 內的同一部 VM 上。每個端點有一或多個已部署模型。指定端點的已部署模型可以分組到相同或不同的 `DeploymentResourcePool` 下。

在以下範例中，您有四個模型與兩個端點：

<br />

![Cohosting models from multiple endpoints](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/predictions/images/cohosting-webdoc-image.png)

<br />

`Model_A`、`Model_B` 與 `Model_C` 部署到 `Endpoint_1`，流量會路由到全部三個模型。`Model_D` 部署到 `Endpoint_2`，該端點會收到該端點 100% 的流量。您可以將模型分組為下列其中一種方式，而不必為每個模型指派各自的 VM：

- 將 `Model_A` 與 `Model_B` 分組以共用一部 VM，使其成為 `DeploymentResourcePool_X` 的一部分。
- 將 `Model_C` 與 `Model_D`（目前不在同一端點）分組以共用一部 VM，使其成為 `DeploymentResourcePool_Y` 的一部分。

不同的部署資源集區無法共用一部 VM。

## 考量事項

可部署到單一部署資源集區的模型數量沒有上限，取決於所選的 VM 規格、模型大小與流量模式。當您有許多流量稀疏的已部署模型時，共同代管的效果很好，因為為每個已部署模型指派專用機器無法有效利用資源。

您可以同時將模型部署到同一個部署資源集區。不過，任何時間的並行部署請求上限為 20 個。

空的部署資源集區不會耗用您的資源配額。當部署第一個模型時，資源會佈建到部署資源集區，並在取消部署最後一個模型時釋放。

單一部署資源集區內的模型彼此之間並非隔離，可能會競爭 CPU 與記憶體。如果另一個模型同時正在處理推論請求，某個模型的效能可能會變差。

## 限制

> [!WARNING]
> **Preview:** Support for Pytorch is in [Preview](https://cloud.google.com/products#product-launch-stages). Support for TensorFlow is generally available (GA).

在啟用資源共用的情況下部署模型時，存在下列限制：

- 這項功能僅支援下列設定：
  - 使用 [TensorFlow 預先建置容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/pre-built-containers.md.txt#tensorflow) 的 TensorFlow 模型部署
  - 使用 [PyTorch 預先建置容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/pre-built-containers.md.txt#pytorch) 的 PyTorch 模型部署
- 不支援為其他架構設定的預先建置容器。
- 不支援自訂容器。
- 僅支援[自訂訓練模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/overview.md.txt)與[匯入的模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-registry/import-model.md.txt)。不支援 AutoML 模型。
- 只有使用相同容器映像檔（包括架構版本）的 Gemini Enterprise Agent Platform 推論用 TensorFlow 或 PyTorch 預先建置容器模型，才能部署在同一個部署資源集區中。
- 不支援 [Vertex Explainable AI](https://docs.cloud.google.com/vertex-ai/docs/explainable-ai/overview.md.txt)。

## 部署模型

若要將模型部署到 `DeploymentResourcePool`，請完成下列步驟：

1. [建立部署資源集區](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/model-co-hosting.md.txt#create-deployment-resource-pool)（如有需要）。
2. [建立端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/model-co-hosting.md.txt#create-endpoint)（如有需要）。
3. [擷取端點 ID](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/model-co-hosting.md.txt#retrieve-endpoint-id)。
4. 在部署資源集區中[將模型部署到端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/model-co-hosting.md.txt#deploy-model-deployment-resource-pool)。

### 建立部署資源集區

如果您要將模型部署到現有的 `DeploymentResourcePool`，請跳過這個步驟：

使用 [`CreateDeploymentResourcePool`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.deploymentResourcePools/create.md.txt) 建立資源集區。

### Cloud Console

1. 在 Google Cloud 控制台中，前往 Agent Platform 的**部署資源集區**頁面。

   [前往部署資源集區](https://console.cloud.google.com/agent-platform/online-prediction/deployment-resource-pools)
2. 按一下**建立**並填寫表單（如下所示）。

   ![Create deployment resource pool form, with minimum and maximum node count set to 1 and Autoscale nodes by CPU threshold set to 60](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/predictions/images/create-deployment-resource-pool.png)

### REST


在使用任何請求資料之前，請先進行下列替換：

- <var translate="no">LOCATION_ID</var>：您使用 Agent Platform 的區域。
- <var translate="no">PROJECT_ID</var>：您的[專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)。 。
- <var translate="no">MACHINE_TYPE</var>：選用。此部署每個節點使用的機器資源。預設設定為 `n1-standard-2`。[進一步瞭解機器類型。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/configure-compute.md.txt)
- <var translate="no">ACCELERATOR_TYPE</var>：要附加到機器的加速器類型。如果未指定 <var translate="no">ACCELERATOR_COUNT</var> 或其值為零，則為選用。不建議用於 AutoML 模型或使用非 GPU 映像檔的自訂訓練模型。[進一步瞭解](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/configure-compute.md.txt#gpus)。
- <var translate="no">ACCELERATOR_COUNT</var>：每個副本要使用的加速器數量。選用。對於 AutoML 模型或使用非 GPU 映像檔的自訂訓練模型，應為零或不指定。
- <var translate="no">MIN_REPLICA_COUNT</var>：此部署的節點數量下限。節點數量可依推論負載需求增加或減少，最多不超過節點數量上限，且絕不少於這個節點數量。這個值必須大於或等於 1。
- <var translate="no">MAX_REPLICA_COUNT</var>：此部署的節點數量上限。節點數量可依推論負載需求增加或減少，最多不超過這個節點數量，且絕不少於節點數量下限。
- <var translate="no">REQUIRED_REPLICA_COUNT</var>：選用。此部署要標示為成功所需的節點數量。必須大於或等於 1，且小於或等於節點數量下限。如果未指定，預設值為節點數量下限。
- <var translate="no">DEPLOYMENT_RESOURCE_POOL_ID</var>：您的 `DeploymentResourcePool` 名稱。長度上限為 63 個字元，有效字元為 /\^\[a-z\](\[a-z0-9-\]{0,61}\[a-z0-9\])?$/。


HTTP 方法與 URL：

```
POST https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/deploymentResourcePools
```


請求 JSON 主體：

```
{
  "deploymentResourcePool":{
    "dedicatedResources":{
      "machineSpec":{
        "machineType":"MACHINE_TYPE",
        "acceleratorType":"ACCELERATOR_TYPE",
        "acceleratorCount":"ACCELERATOR_COUNT"
      },
      "minReplicaCount":MIN_REPLICA_COUNT,
      "maxReplicaCount":MAX_REPLICA_COUNT,
      "requiredReplicaCount":REQUIRED_REPLICA_COUNT
    }
  },
  "deploymentResourcePoolId":"DEPLOYMENT_RESOURCE_POOL_ID"
}
```

若要傳送您的請求，請展開下列其中一個選項：

#### curl (Linux、macOS 或 Cloud Shell)

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 登入 `gcloud` CLI，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)，它會自動讓您登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，並執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/deploymentResourcePools"
```

#### PowerShell (Windows)

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，並執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/deploymentResourcePools" | Select-Object -Expand Content
```

您應該會收到類似下列內容的 JSON 回應：

```
{
  "name": "projects/PROJECT_NUMBER/locations/LOCATION_ID/deploymentResourcePools/DEPLOYMENT_RESOURCE_POOL_ID/operations/OPERATION_ID",
  "metadata": {
    "@type": "type.googleapis.com/google.cloud.aiplatform.v1.CreateDeploymentResourcePoolOperationMetadata",
    "genericMetadata": {
      "createTime": "2022-06-15T05:48:06.383592Z",
      "updateTime": "2022-06-15T05:48:06.383592Z"
    }
  }
}
```

<br />

您可以輪詢作業狀態，直到回應包含 `"done": true`。

### Python

```python
# Create a deployment resource pool.
deployment_resource_pool = aiplatform.DeploymentResourcePool.create(
    deployment_resource_pool_id="DEPLOYMENT_RESOURCE_POOL_ID",  # User-specified ID
    machine_type="MACHINE_TYPE",  # Machine type
    min_replica_count=MIN_REPLICA_COUNT,  # Minimum number of replicas
    max_replica_count=MAX_REPLICA_COUNT,  # Maximum number of replicas
)
```

請替換以下內容：

- <var translate="no">`DEPLOYMENT_RESOURCE_POOL_ID`</var>：您的 `DeploymentResourcePool` 名稱。長度上限為 63 個字元，有效字元為 /\^\[a-z\](\[a-z0-9-\]{0,61}\[a-z0-9\])?$/。
- <var translate="no">`MACHINE_TYPE`</var>：選用。此部署每個節點使用的機器資源。預設值為 `n1-standard-2`。[進一步瞭解機器類型。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/configure-compute.md.txt)
- <var translate="no">`MIN_REPLICA_COUNT`</var>：此部署的節點數量下限。節點數量可依推論負載需求增加或減少，最多不超過節點數量上限，且絕不少於這個節點數量。這個值必須大於或等於 1。
- <var translate="no">`MAX_REPLICA_COUNT`</var>：此部署的節點數量上限。節點數量可依推論負載需求增加或減少，最多不超過這個節點數量，且絕不少於節點數量下限。

### 建立端點

如需建立端點，請參閱[使用 gcloud CLI 或 Agent Platform API 建立公開端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/create-public-endpoint.md.txt)。這個步驟與單一模型部署相同。

### 擷取端點 ID

如需擷取端點 ID，請參閱[使用 gcloud CLI 或 Agent Platform API 部署模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/deploy-model-api.md.txt#get-the-endpoint-id)。這個步驟與單一模型部署相同。

### 在部署資源集區中部署模型

建立 `DeploymentResourcePool` 與端點後，您就可以使用 `DeployModel` API 方法進行部署。這個程序與單一模型部署類似。如果有 `DeploymentResourcePool`，請使用要部署的 `DeploymentResourcePool` 的資源名稱，指定 `DeployModel` 的 `shared_resources`。

### Cloud Console

1. 在 Google Cloud 控制台中，前往 Agent Platform 的 **Model Registry** 頁面。

   [前往 Model Registry](https://console.cloud.google.com/agent-platform/models)
2. 找到您的模型，然後按一下**部署到端點**。

3. 在**模型設定**（如下所示）下，選取**部署到共用部署資源集區**。

   ![Model settings form, with traffic split set to 100 and Deploy to a shared deployment resource pool selected](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/predictions/images/deploy-to-pool.png)

### REST


在使用任何請求資料之前，請先進行下列替換：

- <var translate="no">LOCATION_ID</var>：您使用 Agent Platform 的區域。
- <var translate="no">PROJECT</var>：您的[專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)。 。
- <var translate="no">ENDPOINT_ID</var>：端點的 ID。
- <var translate="no">MODEL_ID</var>：要部署的模型 ID。
- <var translate="no">DEPLOYED_MODEL_NAME</var>：`DeployedModel` 的名稱。您也可以使用 `Model` 的顯示名稱作為 `DeployedModel` 的名稱。
- <var translate="no">DEPLOYMENT_RESOURCE_POOL_ID</var>：您的 `DeploymentResourcePool` 名稱。長度上限為 63 個字元，有效字元為 /\^\[a-z\](\[a-z0-9-\]{0,61}\[a-z0-9\])?$/。
- <var translate="no">TRAFFIC_SPLIT_THIS_MODEL</var>：要路由到使用這項作業部署的模型的預測流量百分比，佔此端點預測流量的比例。預設值為 100。所有流量百分比加總必須等於 100。[進一步瞭解流量分配](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/deployment.md.txt#models-endpoint)。
- <var translate="no">DEPLOYED_MODEL_ID_N</var>：選用。如果這個端點已部署其他模型，您必須更新其流量分配百分比，讓所有百分比加總等於 100。
- <var translate="no">TRAFFIC_SPLIT_MODEL_N</var>：已部署模型 ID 索引鍵的流量分配百分比值。
- <var translate="no">PROJECT_NUMBER</var>：您的專案自動產生的[專案編號](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)


HTTP 方法與 URL：

```
POST https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT/locations/LOCATION/endpoints/ENDPOINT_ID:deployModel
```


請求 JSON 主體：

```
{
  "deployedModel": {
    "model": "projects/PROJECT/locations/us-central1/models/MODEL_ID",
    "displayName": "DEPLOYED_MODEL_NAME",
    "sharedResources":"projects/PROJECT/locations/us-central1/deploymentResourcePools/DEPLOYMENT_RESOURCE_POOL_ID"
  },
  "trafficSplit": {
    "0": TRAFFIC_SPLIT_THIS_MODEL,
    "DEPLOYED_MODEL_ID_1": TRAFFIC_SPLIT_MODEL_1,
    "DEPLOYED_MODEL_ID_2": TRAFFIC_SPLIT_MODEL_2
  },
}
```

若要傳送您的請求，請展開下列其中一個選項：

#### curl (Linux、macOS 或 Cloud Shell)

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 登入 `gcloud` CLI，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)，它會自動讓您登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，並執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT/locations/LOCATION/endpoints/ENDPOINT_ID:deployModel"
```

#### PowerShell (Windows)

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，並執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT/locations/LOCATION/endpoints/ENDPOINT_ID:deployModel" | Select-Object -Expand Content
```

您應該會收到類似下列內容的 JSON 回應：

```
{
  "name": "projects/PROJECT_NUMBER/locations/LOCATION/endpoints/ENDPOINT_ID/operations/OPERATION_ID",
  "metadata": {
    "@type": "type.googleapis.com/google.cloud.aiplatform.v1.DeployModelOperationMetadata",
    "genericMetadata": {
      "createTime": "2022-06-19T17:53:16.502088Z",
      "updateTime": "2022-06-19T17:53:16.502088Z"
    }
  }
}
```

<br />

### Python

```python
# Deploy model in a deployment resource pool.
model = aiplatform.Model("MODEL_ID")
model.deploy(deployment_resource_pool=deployment_resource_pool)
```

請將 <var translate="no">`MODEL_ID`</var> 替換為要部署的模型 ID。

請使用不同的模型重複上述請求，這些模型須使用相同的共用資源，才能將多個模型部署到同一個部署資源集區。

### 取得推論

您可以像對待部署在 Gemini Enterprise Agent Platform 上的任何其他模型一樣，[傳送推論請求](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/get-online-predictions.md.txt)給 `DeploymentResourcePool` 中的模型。
