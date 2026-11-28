---
title: "將索引部署至 VPC 端點"
original_title: "Deploy Index VPC"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/deploy-index-vpc"
lastmod: "2026-11-20T00:25:30+00:00"
---

將索引部署至端點包含下列三項工作：

1. 視需要建立 `IndexEndpoint`，或重複使用現有的 `IndexEndpoint`。
2. 取得 `IndexEndpoint` ID。
3. 將索引部署至 `IndexEndpoint`。

## 在您的 VPC 網路內建立 `IndexEndpoint`

如果您要將 `Index` 部署至現有的 `IndexEndpoint`，可以略過這個步驟。

在您使用索引提供線上向量比對查詢之前，必須將 `Index` 部署至 [VPC Network Peering 網路](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/vpc) 內的 `IndexEndpoint`。第一步是建立 `IndexEndpoint`。您可以將多個索引部署至共用同一個 VPC 網路的 `IndexEndpoint`。


### gcloud

下列範例使用 [`gcloud ai index-endpoints create`](https://docs.cloud.google.com/sdk/gcloud/reference/ai/index-endpoints/create.md.txt) 指令。


使用以下任何指令資料之前，
請先進行下列替換：

- <var translate="no">INDEX_ENDPOINT_NAME</var>：索引端點的顯示名稱。
- <var translate="no">VPC_NETWORK_NAME</var>：索引端點應對等連接的 Compute Engine 網路名稱。
- <var translate="no">VPC_NETWORK_NAME</var>：索引端點應對等連接的 Compute Engine 網路名稱。
- <var translate="no">LOCATION</var>：您使用 Agent Platform 的區域。
- <var translate="no">PROJECT_ID</var>：您的 Google Cloud [專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifying_projects)。

執行

下列

指令：

#### Linux、macOS 或 Cloud Shell

> [!NOTE]
> **注意：**請確認您已執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init) 初始化 Google Cloud CLI 並完成驗證與專案設定；或執行 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)。

```bash
gcloud ai index-endpoints create \
    --display-name=INDEX_ENDPOINT_NAME \
    --network=VPC_NETWORK_NAME \
    --region=LOCATION \
    --project=PROJECT_ID
```

#### Windows (PowerShell)

> [!NOTE]
> **注意：**請確認您已執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init) 初始化 Google Cloud CLI 並完成驗證與專案設定；或執行 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)。

```bash
gcloud ai index-endpoints create `
    --display-name=INDEX_ENDPOINT_NAME `
    --network=VPC_NETWORK_NAME `
    --region=LOCATION `
    --project=PROJECT_ID
```

#### Windows (cmd.exe)

> [!NOTE]
> **注意：**請確認您已執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init) 初始化 Google Cloud CLI 並完成驗證與專案設定；或執行 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)。

```bash
gcloud ai index-endpoints create ^
    --display-name=INDEX_ENDPOINT_NAME ^
    --network=VPC_NETWORK_NAME ^
    --region=LOCATION ^
    --project=PROJECT_ID
```

您應該會收到類似以下的回應：

    Google Cloud CLI 工具可能需要幾分鐘來建立 IndexEndpoint。

### REST


使用以下任何請求資料之前，
請先進行下列替換：

- <var translate="no">INDEX_ENDPOINT_NAME</var>：索引端點的顯示名稱。
- <var translate="no">LOCATION</var>：您使用 Agent Platform 的區域。
- <var translate="no">PROJECT_ID</var>：您的 Google Cloud [專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifying_projects)。
- <var translate="no">PROJECT_NUMBER</var>：您專案自動產生的[專案編號](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)。

HTTP 方法與 URL：

```
POST https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/indexEndpoints
```


請求 JSON 主體：

```
{
  "display_name": "INDEX_ENDPOINT_NAME",
  "network": "VPC_NETWORK_NAME"
}
```

如要傳送請求，請展開下列其中一個選項：

#### curl (Linux、macOS 或 Cloud Shell)

> [!NOTE]
> **注意：**下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，以使用者帳號登入 `gcloud` CLI；或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)（會自動為您登入 `gcloud` CLI）。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 查看目前啟用的帳號。


將請求主體儲存在名為 `request.json` 的檔案中，
然後執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/indexEndpoints"
```

#### PowerShell (Windows)

> [!NOTE]
> **注意：**下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，以使用者帳號登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 查看目前啟用的帳號。


將請求主體儲存在名為 `request.json` 的檔案中，
然後執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/indexEndpoints" | Select-Object -Expand Content
```

您應該會收到類似以下的 JSON 回應：

```
{
  "name": "projects/PROJECT_NUMBER/locations/LOCATION/indexEndpoints/INDEX_ENDPOINT_ID/operations/OPERATION_ID",
  "metadata": {
    "@type": "type.googleapis.com/google.cloud.aiplatform.v1.CreateIndexEndpointOperationMetadata",
    "genericMetadata": {
      "createTime": "2022-01-13T04:09:56.641107Z",
      "updateTime": "2022-01-13T04:09:56.641107Z"
    }
  }
}
```
您可以輪詢這項作業的狀態，直到回應包含 `"done": true` 為止。

### Terraform

下列範例使用 [`vertex_ai_index_endpoint`](https://registry.terraform.io/providers/hashicorp/google/latest/docs/resources/vertex_ai_index_endpoint) Terraform 資源來建立索引端點。

如要瞭解如何套用或移除 Terraform 設定，請參閱
[Terraform 基本指令](https://docs.cloud.google.com/docs/terraform/basic-commands.md.txt)。

```terraform
resource "google_vertex_ai_index_endpoint" "default" {
  display_name = "sample-endpoint"
  description  = "A sample index endpoint within a VPC network"
  region       = "us-central1"
  network      = "projects/${data.google_project.project.number}/global/networks/${google_compute_network.default.name}"
  depends_on = [
    google_service_networking_connection.default
  ]
}

resource "google_service_networking_connection" "default" {
  network                 = google_compute_network.default.id
  service                 = "servicenetworking.googleapis.com"
  reserved_peering_ranges = [google_compute_global_address.default.name]
  # Workaround to allow `terraform destroy`, see https://github.com/hashicorp/terraform-provider-google/issues/18729
  deletion_policy = "ABANDON"
}

resource "google_compute_global_address" "default" {
  name          = "sample-address"
  purpose       = "VPC_PEERING"
  address_type  = "INTERNAL"
  prefix_length = 16
  network       = google_compute_network.default.id
}

resource "google_compute_network" "default" {
  name = "sample-network"
}

data "google_project" "project" {}

# Cloud Storage bucket name must be unique
resource "random_id" "default" {
  byte_length = 8
}

# Create a Cloud Storage bucket
resource "google_storage_bucket" "bucket" {
  name                        = "vertex-ai-index-bucket-${random_id.default.hex}"
  location                    = "us-central1"
  uniform_bucket_level_access = true
}

# Create index content
resource "google_storage_bucket_object" "data" {
  name    = "contents/data.json"
  bucket  = google_storage_bucket.bucket.name
  content = <<EOF
{"id": "42", "embedding": [0.5, 1.0], "restricts": [{"namespace": "class", "allow": ["cat", "pet"]},{"namespace": "category", "allow": ["feline"]}]}
{"id": "43", "embedding": [0.6, 1.0], "restricts": [{"namespace": "class", "allow": ["dog", "pet"]},{"namespace": "category", "allow": ["canine"]}]}
EOF
}

resource "google_vertex_ai_index" "default" {
  region       = "us-central1"
  display_name = "sample-index-batch-update"
  description  = "A sample index for batch update"
  labels = {
    foo = "bar"
  }

  metadata {
    contents_delta_uri = "gs://${google_storage_bucket.bucket.name}/contents"
    config {
      dimensions                  = 2
      approximate_neighbors_count = 150
      distance_measure_type       = "DOT_PRODUCT_DISTANCE"
      algorithm_config {
        tree_ah_config {
          leaf_node_embedding_count    = 500
          leaf_nodes_to_search_percent = 7
        }
      }
    }
  }
  index_update_method = "BATCH_UPDATE"

  timeouts {
    create = "2h"
    update = "1h"
  }
}
```

### Python

如要瞭解如何安裝或更新 Vertex AI SDK for Python，請參閱[安裝 Vertex AI SDK for Python](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk)。

如需更多資訊，請參閱
[Python API 參考文件](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest.md.txt)。

    def vector_search_create_index_endpoint_vpc(
        project: str, location: str, display_name: str, network: str
    ) -> aiplatform.MatchingEngineIndexEndpoint:
        """Create a vector search index endpoint within a VPC network.

        Args:
            project (str): Required. Project ID
            location (str): Required. The region name
            display_name (str): Required. The index endpoint display name
            network(str): Required. The VPC network name, in the format of
                projects/{project number}/global/networks/{network name}.

        Returns:
            aiplatform.MatchingEngineIndexEndpoint - The created index endpoint.
        """
        # Initialize the Vertex AI client
        aiplatform.init(project=project, location=location)

        # Create Index Endpoint
        index_endpoint = aiplatform.MatchingEngineIndexEndpoint.create(
            display_name=display_name,
            network=network,
            description="Matching Engine VPC Index Endpoint",
        )

        return index_endpoint

### Console

請按照這些指示建立索引端點。

1. 在 Google Cloud 控制台的 Agent Platform 區段中，前往 **Deploy and Use** 區段。選取 **Vector Search**

   [前往
   Vector Search](https://console.cloud.google.com/agent-platform/matching-engine/indexes)
2. 系統會顯示您使用中的索引清單。
3. 在頁面頂端選取 **Index endpoints** 分頁標籤。系統會顯示您的索引端點。
4. 按一下 **Create new index endpoint**。「Create a new index endpoint」面板隨即開啟。
5. 輸入索引端點的顯示名稱。
6. 在 **Region** 欄位中，從下拉式清單選取一個區域。
7. 在 **Access** 欄位中，選取 **Private**。
8. 輸入您對等連接的 VPC 網路詳細資料。輸入工作應對等連接的 Compute Engine 網路完整名稱。格式應為 `projects/{project_num}/global/networks/{network_id}`
9. 按一下 **Create**。

## 部署索引

> [!NOTE]
> **注意：**如果您的 `DeployedIndex` 每個分片使用的副本少於兩個，就不在 [Agent Platform 服務等級協議](https://cloud.google.com/terms/vector-search/sla) 的涵蓋範圍內。您的 `DeployedIndex` 若要受 SLA 涵蓋，必須將 `minReplicaCount` 設為至少 2 以上，且必須針對工作負載大小充分佈建。如要充分佈建，建議在 CPU／記憶體使用率持續運作於 60% 時新增副本。

> [!IMPORTANT]
> **重要：**首次部署至端點通常需要 20 到 30 分鐘。


### gcloud

本範例使用 [`gcloud ai index-endpoints deploy-index` 指令](https://docs.cloud.google.com/sdk/gcloud/reference/ai/index-endpoints/deploy-index)。


使用以下任何指令資料之前，
請先進行下列替換：

- <var translate="no">INDEX_ENDPOINT_ID</var>：索引端點的 ID。
- <var translate="no">DEPLOYED_INDEX_ID</var>：使用者指定的字串，用來唯一識別已部署的索引。必須以英文字母開頭，且只能包含英文字母、數字或底線。格式規範請參閱 [DeployedIndex.id](https://cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.DeployedIndex)。
- <var translate="no">DEPLOYED_INDEX_ENDPOINT_NAME</var>：已部署索引端點的顯示名稱。
- <var translate="no">INDEX_ID</var>：索引的 ID。
- <var translate="no">LOCATION</var>：您使用 Agent Platform 的區域。
- <var translate="no">PROJECT_ID</var>：您的 Google Cloud [專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifying_projects)。


執行

下列

指令：

#### Linux、macOS 或 Cloud Shell

> [!NOTE]
> **注意：**請確認您已執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init) 初始化 Google Cloud CLI 並完成驗證與專案設定；或執行 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)。

```bash
gcloud ai index-endpoints deploy-index INDEX_ENDPOINT_ID \
    --deployed-index-id=DEPLOYED_INDEX_ID \
    --display-name=DEPLOYED_INDEX_ENDPOINT_NAME \
    --index=INDEX_ID \
    --region=LOCATION \
    --project=PROJECT_ID
```

#### Windows (PowerShell)

> [!NOTE]
> **注意：**請確認您已執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init) 初始化 Google Cloud CLI 並完成驗證與專案設定；或執行 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)。

```bash
gcloud ai index-endpoints deploy-index INDEX_ENDPOINT_ID `
    --deployed-index-id=DEPLOYED_INDEX_ID `
    --display-name=DEPLOYED_INDEX_ENDPOINT_NAME `
    --index=INDEX_ID `
    --region=LOCATION `
    --project=PROJECT_ID
```

#### Windows (cmd.exe)

> [!NOTE]
> **注意：**請確認您已執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init) 初始化 Google Cloud CLI 並完成驗證與專案設定；或執行 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)。

```bash
gcloud ai index-endpoints deploy-index INDEX_ENDPOINT_ID ^
    --deployed-index-id=DEPLOYED_INDEX_ID ^
    --display-name=DEPLOYED_INDEX_ENDPOINT_NAME ^
    --index=INDEX_ID ^
    --region=LOCATION ^
    --project=PROJECT_ID
```

您應該會收到類似以下的回應：

    Google Cloud CLI 工具可能需要幾分鐘來建立 IndexEndpoint。

### REST


使用以下任何請求資料之前，
請先進行下列替換：

- <var translate="no">INDEX_ENDPOINT_ID</var>：索引端點的 ID。
- <var translate="no">DEPLOYED_INDEX_ID</var>：使用者指定的字串，用來唯一識別已部署的索引。必須以英文字母開頭，且只能包含英文字母、數字或底線。格式規範請參閱 [DeployedIndex.id](https://cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.DeployedIndex)。
- <var translate="no">DEPLOYED_INDEX_ENDPOINT_NAME</var>：已部署索引端點的顯示名稱。
- <var translate="no">INDEX_ID</var>：索引的 ID。
- <var translate="no">LOCATION</var>：您使用 Agent Platform 的區域。
- <var translate="no">PROJECT_ID</var>：您的 Google Cloud [專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifying_projects)。
- <var translate="no">PROJECT_NUMBER</var>：您專案自動產生的[專案編號](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)。


HTTP 方法與 URL：

```
POST https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/indexEndpoints/INDEX_ENDPOINT_ID:deployIndex
```


請求 JSON 主體：

```
{
 "deployedIndex": {
   "id": "DEPLOYED_INDEX_ID",
   "index": "projects/PROJECT_ID/locations/LOCATION/indexes/INDEX_ID",
   "displayName": "DEPLOYED_INDEX_ENDPOINT_NAME"
 }
}
```

如要傳送請求，請展開下列其中一個選項：

#### curl (Linux、macOS 或 Cloud Shell)

> [!NOTE]
> **注意：**下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，以使用者帳號登入 `gcloud` CLI；或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)（會自動為您登入 `gcloud` CLI）。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 查看目前啟用的帳號。


將請求主體儲存在名為 `request.json` 的檔案中，
然後執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/indexEndpoints/INDEX_ENDPOINT_ID:deployIndex"
```

#### PowerShell (Windows)

> [!NOTE]
> **注意：**下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，以使用者帳號登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 查看目前啟用的帳號。


將請求主體儲存在名為 `request.json` 的檔案中，
然後執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/indexEndpoints/INDEX_ENDPOINT_ID:deployIndex" | Select-Object -Expand Content
```

您應該會收到類似以下的 JSON 回應：

```
{
 "name": "projects/PROJECT_NUMBER/locations/LOCATION/indexEndpoints/INDEX_ENDPOINT_ID/operations/OPERATION_ID",
 "metadata": {
   "@type": "type.googleapis.com/google.cloud.aiplatform.v1.DeployIndexOperationMetadata",
   "genericMetadata": {
     "createTime": "2022-10-19T17:53:16.502088Z",
     "updateTime": "2022-10-19T17:53:16.502088Z"
   },
   "deployedIndexId": "DEPLOYED_INDEX_ID"
 }
}
```

### Terraform

下列範例使用 [`vertex_ai_index_endpoint_deployed_index`](https://registry.terraform.io/providers/hashicorp/google/latest/docs/resources/vertex_ai_index_endpoint_deployed_index) Terraform 資源來建立已部署的索引端點。

如要瞭解如何套用或移除 Terraform 設定，請參閱
[Terraform 基本指令](https://docs.cloud.google.com/docs/terraform/basic-commands.md.txt)。

```terraform
provider "google" {
  region = "us-central1"
}

resource "google_vertex_ai_index_endpoint_deployed_index" "default" {
  depends_on        = [google_vertex_ai_index_endpoint.default]
  index_endpoint    = google_vertex_ai_index_endpoint.default.id
  index             = google_vertex_ai_index.default.id
  deployed_index_id = "deployed_index_for_vpc"
}

resource "google_vertex_ai_index_endpoint" "default" {
  display_name = "sample-endpoint"
  description  = "A sample index endpoint within a VPC network"
  region       = "us-central1"
  network      = "projects/${data.google_project.project.number}/global/networks/${google_compute_network.default.name}"
  depends_on = [
    google_service_networking_connection.default
  ]
}

resource "google_service_networking_connection" "default" {
  network                 = google_compute_network.default.id
  service                 = "servicenetworking.googleapis.com"
  reserved_peering_ranges = [google_compute_global_address.default.name]
  # Workaround to allow `terraform destroy`, see https://github.com/hashicorp/terraform-provider-google/issues/18729
  deletion_policy = "ABANDON"
}

resource "google_compute_global_address" "default" {
  name          = "sample-address"
  purpose       = "VPC_PEERING"
  address_type  = "INTERNAL"
  prefix_length = 16
  network       = google_compute_network.default.id
}

resource "google_compute_network" "default" {
  name = "sample-network"
}

data "google_project" "project" {}

# Cloud Storage bucket name must be unique
resource "random_id" "default" {
  byte_length = 8
}

# Create a Cloud Storage bucket
resource "google_storage_bucket" "bucket" {
  name                        = "vertex-ai-index-bucket-${random_id.default.hex}"
  location                    = "us-central1"
  uniform_bucket_level_access = true
}

# Create index content
resource "google_storage_bucket_object" "data" {
  name    = "contents/data.json"
  bucket  = google_storage_bucket.bucket.name
  content = <<EOF
{"id": "42", "embedding": [0.5, 1.0], "restricts": [{"namespace": "class", "allow": ["cat", "pet"]},{"namespace": "category", "allow": ["feline"]}]}
{"id": "43", "embedding": [0.6, 1.0], "restricts": [{"namespace": "class", "allow": ["dog", "pet"]},{"namespace": "category", "allow": ["canine"]}]}
EOF
}

resource "google_vertex_ai_index" "default" {
  region       = "us-central1"
  display_name = "sample-index-batch-update"
  description  = "A sample index for batch update"
  labels = {
    foo = "bar"
  }

  metadata {
    contents_delta_uri = "gs://${google_storage_bucket.bucket.name}/contents"
    config {
      dimensions                  = 2
      approximate_neighbors_count = 150
      distance_measure_type       = "DOT_PRODUCT_DISTANCE"
      algorithm_config {
        tree_ah_config {
          leaf_node_embedding_count    = 500
          leaf_nodes_to_search_percent = 7
        }
      }
    }
  }
  index_update_method = "BATCH_UPDATE"

  timeouts {
    create = "2h"
    update = "1h"
  }
}
```

### Python

如要瞭解如何安裝或更新 Vertex AI SDK for Python，請參閱[安裝 Vertex AI SDK for Python](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk)。

如需更多資訊，請參閱
[Python API 參考文件](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest.md.txt)。

    def vector_search_deploy_index(
        project: str,
        location: str,
        index_name: str,
        index_endpoint_name: str,
        deployed_index_id: str,
    ) -> None:
        """Deploy a vector search index to a vector search index endpoint.

        Args:
            project (str): Required. Project ID
            location (str): Required. The region name
            index_name (str): Required. The index to update. A fully-qualified index
              resource name or a index ID.  Example:
              "projects/123/locations/us-central1/indexes/my_index_id" or
              "my_index_id".
            index_endpoint_name (str): Required. Index endpoint to deploy the index
              to.
            deployed_index_id (str): Required. The user specified ID of the
              DeployedIndex.
        """
        # Initialize the Vertex AI client
        aiplatform.init(project=project, location=location)

        # Create the index instance from an existing index
        index = aiplatform.MatchingEngineIndex(index_name=index_name)

        # Create the index endpoint instance from an existing endpoint.
        index_endpoint = aiplatform.MatchingEngineIndexEndpoint(
            index_endpoint_name=index_endpoint_name
        )

        # Deploy Index to Endpoint
        index_endpoint = index_endpoint.deploy_index(
            index=index, deployed_index_id=deployed_index_id
        )

        print(index_endpoint.deployed_indexes)

### Console


請按照這些指示將索引部署至端點。

1. 在 Google Cloud 控制台的 Agent Platform 區段中，前往 **Deploy and Use** 區段。選取 **Vector Search**

   [前往
   Vector Search](https://console.cloud.google.com/agent-platform/matching-engine/indexes)
2. 系統會顯示您使用中的索引清單。
3. 選取您要部署的索引名稱。索引詳細資料頁面隨即開啟。
4. 在索引詳細資料頁面中，按一下 **Deploy to endpoint**。索引部署面板隨即開啟。
5. 輸入顯示名稱 — 此名稱同時作為 ID，無法更新。
6. 從 **Endpoint** 下拉式清單中，選取您要將此索引部署至的端點。注意：如果索引已部署至該端點，該端點將無法選取。
7. 選用：在 **Machine type** 欄位中，選取 standard 或 high-memory。
8. 選用：選取 **Enable autoscaling**，即可依據工作負載的需求自動調整節點數量。如果停用自動調度，副本的預設數量為 2。
9. 按一下 **Deploy**，將索引部署至端點。注意：部署大約需要 30 分鐘。

<br />

## 啟用自動調度

Vector Search 支援自動調度，可依據您工作負載的
需求自動調整節點數量。需求高時，系統會將節點新增至節點集區，
但不會超過您指定的大小上限。需求低時，節點集區會
縮減至您指定的大小下限。您可以[監控目前的副本](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/monitor.md.txt)來查看實際使用的節點及其變化。

如要啟用自動調度，請在部署索引時指定 `maxReplicaCount` 和
`minReplicaCount`：

### gcloud

下列範例使用 [`gcloud ai index-endpoints deploy-index`](https://docs.cloud.google.com/sdk/gcloud/reference/ai/index-endpoints/deploy-index.md.txt) 指令。


使用以下任何指令資料之前，
請先進行下列替換：

- <var translate="no">INDEX_ENDPOINT_ID</var>：索引端點的 ID。
- <var translate="no">DEPLOYED_INDEX_ID</var>：使用者指定的字串，用來唯一識別已部署的索引。必須以英文字母開頭，且只能包含英文字母、數字或底線。格式規範請參閱 [DeployedIndex.id](https://cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.DeployedIndex)。
- <var translate="no">DEPLOYED_INDEX_NAME</var>：已部署索引的顯示名稱。
- <var translate="no">INDEX_ID</var>：索引的 ID。
- <var translate="no">MIN_REPLICA_COUNT</var>：已部署索引永遠會部署於其上的機器副本數量下限。如有指定，該值必須等於或大於 1。
- <var translate="no">MAX_REPLICA_COUNT</var>：已部署索引可部署於其上的機器副本數量上限。
- <var translate="no">LOCATION</var>：您使用 Agent Platform 的區域。
- <var translate="no">PROJECT_ID</var>：您的 Google Cloud [專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifying_projects)。


執行

下列

指令：

#### Linux、macOS 或 Cloud Shell

> [!NOTE]
> **注意：**請確認您已執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init) 初始化 Google Cloud CLI 並完成驗證與專案設定；或執行 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)。

```bash
gcloud ai index-endpoints deploy-index INDEX_ENDPOINT_ID \
    --deployed-index-id=DEPLOYED_INDEX_ID \
    --display-name=DEPLOYED_INDEX_NAME \
    --index=INDEX_ID \
    --min-replica-count=MIN_REPLICA_COUNT \
    --max-replica-count=MAX_REPLICA_COUNT \
    --region=LOCATION \
    --project=PROJECT_ID
```

#### Windows (PowerShell)

> [!NOTE]
> **注意：**請確認您已執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init) 初始化 Google Cloud CLI 並完成驗證與專案設定；或執行 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)。

```bash
gcloud ai index-endpoints deploy-index INDEX_ENDPOINT_ID `
    --deployed-index-id=DEPLOYED_INDEX_ID `
    --display-name=DEPLOYED_INDEX_NAME `
    --index=INDEX_ID `
    --min-replica-count=MIN_REPLICA_COUNT `
    --max-replica-count=MAX_REPLICA_COUNT `
    --region=LOCATION `
    --project=PROJECT_ID
```

#### Windows (cmd.exe)

> [!NOTE]
> **注意：**請確認您已執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init) 初始化 Google Cloud CLI 並完成驗證與專案設定；或執行 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)。

```bash
gcloud ai index-endpoints deploy-index INDEX_ENDPOINT_ID ^
    --deployed-index-id=DEPLOYED_INDEX_ID ^
    --display-name=DEPLOYED_INDEX_NAME ^
    --index=INDEX_ID ^
    --min-replica-count=MIN_REPLICA_COUNT ^
    --max-replica-count=MAX_REPLICA_COUNT ^
    --region=LOCATION ^
    --project=PROJECT_ID
```

### REST


使用以下任何請求資料之前，
請先進行下列替換：

- <var translate="no">INDEX_ENDPOINT_ID</var>：索引端點的 ID。
- <var translate="no">DEPLOYED_INDEX_ID</var>：使用者指定的字串，用來唯一識別已部署的索引。必須以英文字母開頭，且只能包含英文字母、數字或底線。格式規範請參閱 [DeployedIndex.id](https://cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.DeployedIndex)。
- <var translate="no">DEPLOYED_INDEX_NAME</var>：已部署索引的顯示名稱。
- <var translate="no">INDEX_ID</var>：索引的 ID。
- <var translate="no">MIN_REPLICA_COUNT</var>：已部署索引永遠會部署於其上的機器副本數量下限。如有指定，該值必須等於或大於 1。
- <var translate="no">MAX_REPLICA_COUNT</var>：已部署索引可部署於其上的機器副本數量上限。
- <var translate="no">LOCATION</var>：您使用 Agent Platform 的區域。
- <var translate="no">PROJECT_ID</var>：您的 Google Cloud [專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifying_projects)。
- <var translate="no">PROJECT_NUMBER</var>：您專案自動產生的[專案編號](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)。


HTTP 方法與 URL：

```
POST https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/indexEndpoints/INDEX_ENDPOINT_ID:deployIndex
```


請求 JSON 主體：

```
{
 "deployedIndex": {
   "id": "DEPLOYED_INDEX_ID",
   "index": "projects/PROJECT_NUMBER/locations/LOCATION/indexes/INDEX_ID",
   "displayName": "DEPLOYED_INDEX_NAME",
   "automaticResources": {
     "minReplicaCount": MIN_REPLICA_COUNT,
     "maxReplicaCount": MAX_REPLICA_COUNT
   }
 }
}
```

如要傳送請求，請展開下列其中一個選項：

#### curl (Linux、macOS 或 Cloud Shell)

> [!NOTE]
> **注意：**下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，以使用者帳號登入 `gcloud` CLI；或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)（會自動為您登入 `gcloud` CLI）。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 查看目前啟用的帳號。


將請求主體儲存在名為 `request.json` 的檔案中，
然後執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/indexEndpoints/INDEX_ENDPOINT_ID:deployIndex"
```

#### PowerShell (Windows)

> [!NOTE]
> **注意：**下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，以使用者帳號登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 查看目前啟用的帳號。


將請求主體儲存在名為 `request.json` 的檔案中，
然後執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/indexEndpoints/INDEX_ENDPOINT_ID:deployIndex" | Select-Object -Expand Content
```

您應該會收到類似以下的 JSON 回應：

```
{
 "name": "projects/PROJECT_NUMBER/locations/LOCATION/indexEndpoints/INDEX_ENDPOINT_ID/operations/OPERATION_ID",
 "metadata": {
   "@type": "type.googleapis.com/google.cloud.aiplatform.v1.DeployIndexOperationMetadata",
   "genericMetadata": {
     "createTime": "2023-10-19T17:53:16.502088Z",
     "updateTime": "2023-10-19T17:53:16.502088Z"
   },
   "deployedIndexId": "DEPLOYED_INDEX_ID"
 }
}
```

### Python

如要瞭解如何安裝或更新 Vertex AI SDK for Python，請參閱[安裝 Vertex AI SDK for Python](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk)。

如需更多資訊，請參閱
[Python API 參考文件](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest.md.txt)。

    def vector_search_deploy_autoscaling_index(
        project: str,
        location: str,
        index_name: str,
        index_endpoint_name: str,
        deployed_index_id: str,
        min_replica_count: int,
        max_replica_count: int,
    ) -> None:
        """Deploy a vector search index to a vector search index endpoint.

        Args:
            project (str): Required. Project ID
            location (str): Required. The region name
            index_name (str): Required. The index to update. A fully-qualified index
              resource name or a index ID.  Example:
              "projects/123/locations/us-central1/indexes/my_index_id" or
              "my_index_id".
            index_endpoint_name (str): Required. Index endpoint to deploy the index
              to.
            deployed_index_id (str): Required. The user specified ID of the
              DeployedIndex.
            min_replica_count (int): Required. The minimum number of replicas to
              deploy.
            max_replica_count (int): Required. The maximum number of replicas to
              deploy.
        """
        # Initialize the Vertex AI client
        aiplatform.init(project=project, location=location)

        # Create the index instance from an existing index
        index = aiplatform.MatchingEngineIndex(index_name=index_name)

        # Create the index endpoint instance from an existing endpoint.
        index_endpoint = aiplatform.MatchingEngineIndexEndpoint(
            index_endpoint_name=index_endpoint_name
        )

        # Deploy Index to Endpoint. Specifying min and max replica counts will
        # enable autoscaling.
        index_endpoint.deploy_index(
            index=index,
            deployed_index_id=deployed_index_id,
            min_replica_count=min_replica_count,
            max_replica_count=max_replica_count,
        )

### Console


您只能在索引部署期間從控制台啟用自動調度。

1. 在 Google Cloud 控制台的 Agent Platform 區段中，前往 **Deploy and Use** 區段。選取 **Vector Search**

   [前往
   Vector Search](https://console.cloud.google.com/agent-platform/matching-engine/indexes)
2. 系統會顯示您使用中的索引清單。
3. 選取您要部署的索引名稱。索引詳細資料頁面隨即開啟。
4. 在索引詳細資料頁面中，按一下 **Deploy to endpoint**。索引部署面板隨即開啟。
5. 輸入顯示名稱 — 此名稱同時作為 ID，無法更新。
6. 從 **Endpoint** 下拉式清單中，選取您要將此索引部署至的端點。注意：如果索引已部署至該端點，該端點將無法選取。
7. 選用：在 **Machine type** 欄位中，選取 standard 或 high-memory。
8. 選用：選取 **Enable autoscaling**，即可依據工作負載的需求自動調整節點數量。如果停用自動調度，副本的預設數量為 2。

- 如果 `minReplicaCount` 和 `maxReplicaCount` 都未設定，兩者的預設值皆為 2。
- 如果只設定 `maxReplicaCount`，`minReplicaCount` 的預設值為 2。
- 如果只設定 `minReplicaCount`，`maxReplicaCount` 會設為與 `minReplicaCount` 相同。

> [!NOTE]
> **注意：**Google 建議您的 `DeployedIndex` 每個分片至少使用兩個副本。如要這麼做，請將 `minReplicaCount` 設為 2。

## 變更 `DeployedIndex`

您可以使用 `MutateDeployedIndex` API 來更新已部署索引的部署資源
（例如 `minReplicaCount` 和 `maxReplicaCount`）。

- 使用者不可以在索引部署後變更 `machineType`。
- 如果請求中未指定 `maxReplicaCount`，`DeployedIndex` 會繼續使用現有的 `maxReplicaCount`。

### gcloud

下列範例使用 [`gcloud ai index-endpoints mutate-deployed-index`](https://docs.cloud.google.com/sdk/gcloud/reference/ai/index-endpoints/mutate-deployed-index.md.txt) 指令。


使用以下任何指令資料之前，
請先進行下列替換：

- <var translate="no">INDEX_ENDPOINT_ID</var>：索引端點的 ID。
- <var translate="no">DEPLOYED_INDEX_ID</var>：使用者指定的字串，用來唯一識別已部署的索引。必須以英文字母開頭，且只能包含英文字母、數字或底線。格式規範請參閱 [DeployedIndex.id](https://cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.DeployedIndex)。
- <var translate="no">MIN_REPLICA_COUNT</var>：已部署索引永遠會部署於其上的機器副本數量下限。如有指定，該值必須等於或大於 1。
- <var translate="no">MAX_REPLICA_COUNT</var>：已部署索引可部署於其上的機器副本數量上限。
- <var translate="no">LOCATION</var>：您使用 Agent Platform 的區域。
- <var translate="no">PROJECT_ID</var>：您的 Google Cloud [專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifying_projects)。


執行

下列

指令：

#### Linux、macOS 或 Cloud Shell

> [!NOTE]
> **注意：**請確認您已執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init) 初始化 Google Cloud CLI 並完成驗證與專案設定；或執行 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)。

```bash
gcloud ai index-endpoints mutate-deployed-index INDEX_ENDPOINT_ID \
    --deployed-index-id=DEPLOYED_INDEX_ID \
    --min-replica-count=MIN_REPLICA_COUNT \
    --max-replica-count=MAX_REPLICA_COUNT \
    --region=LOCATION \
    --project=PROJECT_ID
```

#### Windows (PowerShell)

> [!NOTE]
> **注意：**請確認您已執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init) 初始化 Google Cloud CLI 並完成驗證與專案設定；或執行 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)。

```bash
gcloud ai index-endpoints mutate-deployed-index INDEX_ENDPOINT_ID `
    --deployed-index-id=DEPLOYED_INDEX_ID `
    --min-replica-count=MIN_REPLICA_COUNT `
    --max-replica-count=MAX_REPLICA_COUNT `
    --region=LOCATION `
    --project=PROJECT_ID
```

#### Windows (cmd.exe)

> [!NOTE]
> **注意：**請確認您已執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init) 初始化 Google Cloud CLI 並完成驗證與專案設定；或執行 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)。

```bash
gcloud ai index-endpoints mutate-deployed-index INDEX_ENDPOINT_ID ^
    --deployed-index-id=DEPLOYED_INDEX_ID ^
    --min-replica-count=MIN_REPLICA_COUNT ^
    --max-replica-count=MAX_REPLICA_COUNT ^
    --region=LOCATION ^
    --project=PROJECT_ID
```

### REST


使用以下任何請求資料之前，
請先進行下列替換：

- <var translate="no">INDEX_ENDPOINT_ID</var>：索引端點的 ID。
- <var translate="no">DEPLOYED_INDEX_ID</var>：使用者指定的字串，用來唯一識別已部署的索引。必須以英文字母開頭，且只能包含英文字母、數字或底線。格式規範請參閱 [DeployedIndex.id](https://cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.DeployedIndex)。
- <var translate="no">MIN_REPLICA_COUNT</var>：已部署索引永遠會部署於其上的機器副本數量下限。如有指定，該值必須等於或大於 1。
- <var translate="no">MAX_REPLICA_COUNT</var>：已部署索引可部署於其上的機器副本數量上限。
- <var translate="no">LOCATION</var>：您使用 Agent Platform 的區域。
- <var translate="no">PROJECT_ID</var>：您的 Google Cloud [專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifying_projects)。
- <var translate="no">PROJECT_NUMBER</var>：您專案自動產生的[專案編號](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)。


HTTP 方法與 URL：

```
POST https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/indexEndpoints/INDEX_ENDPOINT_ID:mutateDeployedIndex
```


請求 JSON 主體：

```
{
  "deployedIndex": {
    "id": "DEPLOYED_INDEX_ID",
    "index": "projects/PROJECT_ID/locations/LOCATION/indexes/INDEX_ID",
    "displayName": "DEPLOYED_INDEX_NAME",
    "min_replica_count": "MIN_REPLICA_COUNT",
    "max_replica_count": "MAX_REPLICA_COUNT"
  }
}
```

如要傳送請求，請展開下列其中一個選項：

#### curl (Linux、macOS 或 Cloud Shell)

> [!NOTE]
> **注意：**下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，以使用者帳號登入 `gcloud` CLI；或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)（會自動為您登入 `gcloud` CLI）。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 查看目前啟用的帳號。


將請求主體儲存在名為 `request.json` 的檔案中，
然後執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/indexEndpoints/INDEX_ENDPOINT_ID:mutateDeployedIndex"
```

#### PowerShell (Windows)

> [!NOTE]
> **注意：**下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，以使用者帳號登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 查看目前啟用的帳號。


將請求主體儲存在名為 `request.json` 的檔案中，
然後執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/indexEndpoints/INDEX_ENDPOINT_ID:mutateDeployedIndex" | Select-Object -Expand Content
```

您應該會收到類似以下的 JSON 回應：

```
{
"name": "projects/PROJECT_NUMBER/locations/LOCATION/indexEndpoints/INDEX_ENDPOINT_ID/operations/OPERATION_ID",
"metadata": {
  "@type": "type.googleapis.com/google.cloud.aiplatform.v1.DeployIndexOperationMetadata",
  "genericMetadata": {
    "createTime": "2020-10-19T17:53:16.502088Z",
    "updateTime": "2020-10-19T17:53:16.502088Z"
  },
  "deployedIndexId": "DEPLOYED_INDEX_ID"
}
}
```

### Terraform


如要瞭解如何套用或移除 Terraform 設定，請參閱
[Terraform 基本指令](https://docs.cloud.google.com/docs/terraform/basic-commands.md.txt)。


如需更多資訊，請參閱
[Terraform 供應商參考文件](https://registry.terraform.io/providers/hashicorp/google/latest/docs)。

```terraform
provider "google" {
  region = "us-central1"
}

resource "google_vertex_ai_index_endpoint_deployed_index" "default" {
  depends_on        = [google_vertex_ai_index_endpoint.default]
  index_endpoint    = google_vertex_ai_index_endpoint.default.id
  index             = google_vertex_ai_index.default.id
  deployed_index_id = "deployed_index_for_mutate_vpc"
  # This example assumes the deployed index endpoint's resources configuration
  # differs from the values specified below. Terraform will mutate the deployed
  # index endpoint's resource configuration to match.
  automatic_resources {
    min_replica_count = 3
    max_replica_count = 5
  }
}

resource "google_vertex_ai_index_endpoint" "default" {
  display_name = "sample-endpoint"
  description  = "A sample index endpoint within a VPC network"
  region       = "us-central1"
  network      = "projects/${data.google_project.project.number}/global/networks/${google_compute_network.default.name}"
  depends_on = [
    google_service_networking_connection.default
  ]
}

resource "google_service_networking_connection" "default" {
  network                 = google_compute_network.default.id
  service                 = "servicenetworking.googleapis.com"
  reserved_peering_ranges = [google_compute_global_address.default.name]
  # Workaround to allow `terraform destroy`, see https://github.com/hashicorp/terraform-provider-google/issues/18729
  deletion_policy = "ABANDON"
}

resource "google_compute_global_address" "default" {
  name          = "sample-address"
  purpose       = "VPC_PEERING"
  address_type  = "INTERNAL"
  prefix_length = 16
  network       = google_compute_network.default.id
}

resource "google_compute_network" "default" {
  name = "sample-network"
}

data "google_project" "project" {}

# Cloud Storage bucket name must be unique
resource "random_id" "default" {
  byte_length = 8
}

# Create a Cloud Storage bucket
resource "google_storage_bucket" "bucket" {
  name                        = "vertex-ai-index-bucket-${random_id.default.hex}"
  location                    = "us-central1"
  uniform_bucket_level_access = true
}

# Create index content
resource "google_storage_bucket_object" "data" {
  name    = "contents/data.json"
  bucket  = google_storage_bucket.bucket.name
  content = <<EOF
{"id": "42", "embedding": [0.5, 1.0], "restricts": [{"namespace": "class", "allow": ["cat", "pet"]},{"namespace": "category", "allow": ["feline"]}]}
{"id": "43", "embedding": [0.6, 1.0], "restricts": [{"namespace": "class", "allow": ["dog", "pet"]},{"namespace": "category", "allow": ["canine"]}]}
EOF
}

resource "google_vertex_ai_index" "default" {
  region       = "us-central1"
  display_name = "sample-index-batch-update"
  description  = "A sample index for batch update"
  labels = {
    foo = "bar"
  }

  metadata {
    contents_delta_uri = "gs://${google_storage_bucket.bucket.name}/contents"
    config {
      dimensions                  = 2
      approximate_neighbors_count = 150
      distance_measure_type       = "DOT_PRODUCT_DISTANCE"
      algorithm_config {
        tree_ah_config {
          leaf_node_embedding_count    = 500
          leaf_nodes_to_search_percent = 7
        }
      }
    }
  }
  index_update_method = "BATCH_UPDATE"

  timeouts {
    create = "2h"
    update = "1h"
  }
}
```

### Python

如要瞭解如何安裝或更新 Vertex AI SDK for Python，請參閱[安裝 Vertex AI SDK for Python](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk)。

如需更多資訊，請參閱
[Python API 參考文件](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest.md.txt)。

    def vector_search_mutate_deployed_index(
        project: str,
        location: str,
        index_endpoint_name: str,
        deployed_index_id: str,
        min_replica_count: int,
        max_replica_count: int,
    ) -> None:
        """Mutate the deployment resources of an already deployed index.

        Args:
            project (str): Required. Project ID
            location (str): Required. The region name
            index_endpoint_name (str): Required. Index endpoint to run the query
              against.
            deployed_index_id (str): Required. The ID of the DeployedIndex to run
              the queries against.
            min_replica_count (int): Required. The minimum number of replicas to
              deploy.
            max_replica_count (int): Required. The maximum number of replicas to
              deploy.
        """
        # Initialize the Vertex AI client
        aiplatform.init(project=project, location=location)

        # Create the index endpoint instance from an existing endpoint
        index_endpoint = aiplatform.MatchingEngineIndexEndpoint(
            index_endpoint_name=index_endpoint_name
        )

        # Mutate the deployed index
        index_endpoint.mutate_deployed_index(
            deployed_index_id=deployed_index_id,
            min_replica_count=min_replica_count,
            max_replica_count=max_replica_count,
        )

> [!NOTE]
> **注意：**Google 建議您的 `DeployedIndex` 每個分片至少使用兩個副本。如要這麼做，請將 `minReplicaCount` 設為 2。

## 會影響效能的部署設定

下列部署設定在使用 Vector Search 時會影響延遲、可用性和
成本。本指引適用於大多數情況。
不過，請務必以您的設定進行實驗，確保它們適合
您的使用案例。

| 設定 | 效能影響 |
|---|---|
| 機器類型 | 硬體的選擇與所選的分片大小有直接的相互影響。依據您在建立索引時指定的分片選擇，每種機器類型在效能與成本之間各有取捨。請參考定價頁面來判斷可用的硬體與定價。一般而言，效能由低至高依序為： - E2 standard - E2 highmem - N1 standard - N2D standard |
| 副本數量下限 | `minReplicaCount` 會保留最低容量以確保可用性與延遲，讓系統在流量從低水準快速攀升時不會發生冷啟動問題。如果您的工作負載會降至低水準、然後迅速攀升至較高水準，建議將 `minReplicaCount` 設為能應付初期流量爆發的數量。 |
| 副本數量上限 | `maxReplicaCount` 主要讓您控制使用成本。您可以選擇避免成本增加超過某個門檻，代價是延遲可能增加、可用性降低。 |

## 列出 `IndexEndpoints`

如要列出您的 `IndexEndpoint` 資源並查看任何相關聯 `DeployedIndex` 執行個體的資訊，請執行下列
程式碼：

> [!NOTE]
> **注意：**這些方法會列出指定專案與位置中的所有 `IndexEndpoint` 資源，包括位於 VPC 內的端點與具有公開端點的端點。

### gcloud

下列範例使用 [`gcloud ai index-endpoints list` 指令](https://docs.cloud.google.com/sdk/gcloud/reference/ai/index-endpoints/list.md.txt)。


使用以下任何指令資料之前，
請先進行下列替換：

- <var translate="no">LOCATION</var>：您使用 Agent Platform 的區域。
- <var translate="no">PROJECT_ID</var>：您的 Google Cloud [專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifying_projects)。


執行

下列

指令：

#### Linux、macOS 或 Cloud Shell

> [!NOTE]
> **注意：**請確認您已執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init) 初始化 Google Cloud CLI 並完成驗證與專案設定；或執行 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)。

```bash
gcloud ai index-endpoints list \
    --region=LOCATION \
    --project=PROJECT_ID
```

#### Windows (PowerShell)

> [!NOTE]
> **注意：**請確認您已執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init) 初始化 Google Cloud CLI 並完成驗證與專案設定；或執行 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)。

```bash
gcloud ai index-endpoints list `
    --region=LOCATION `
    --project=PROJECT_ID
```

#### Windows (cmd.exe)

> [!NOTE]
> **注意：**請確認您已執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init) 初始化 Google Cloud CLI 並完成驗證與專案設定；或執行 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)。

```bash
gcloud ai index-endpoints list ^
    --region=LOCATION ^
    --project=PROJECT_ID
```

### REST


使用以下任何請求資料之前，
請先進行下列替換：

- <var translate="no">LOCATION</var>：您使用 Agent Platform 的區域。
- <var translate="no">PROJECT_ID</var>：您的 Google Cloud [專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifying_projects)。
- <var translate="no">PROJECT_NUMBER</var>：您專案自動產生的[專案編號](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)。


HTTP 方法與 URL：

```
GET https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/indexEndpoints
```

如要傳送請求，請展開下列其中一個選項：

#### curl (Linux、macOS 或 Cloud Shell)

> [!NOTE]
> **注意：**下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，以使用者帳號登入 `gcloud` CLI；或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)（會自動為您登入 `gcloud` CLI）。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 查看目前啟用的帳號。


執行下列指令：

```
curl -X GET \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/indexEndpoints"
```

#### PowerShell (Windows)

> [!NOTE]
> **注意：**下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，以使用者帳號登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 查看目前啟用的帳號。


執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method GET `
    -Headers $headers `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/indexEndpoints" | Select-Object -Expand Content
```

您應該會收到類似以下的 JSON 回應：

```
{
 "indexEndpoints": [
   {
     "name": "projects/PROJECT_NUMBER/locations/LOCATION/indexEndpoints/INDEX_ENDPOINT_ID",
     "displayName": "INDEX_ENDPOINT_DISPLAY_NAME",
     "deployedIndexes": [
       {
         "id": "DEPLOYED_INDEX_ID",
         "index": "projects/PROJECT_NUMBER/locations/LOCATION/indexes/INDEX_ID",
         "displayName": "DEPLOYED_INDEX_DISPLAY_NAME",
         "createTime": "2021-06-04T02:23:40.178286Z",
         "privateEndpoints": {
           "matchGrpcAddress": "GRPC_ADDRESS"
         },
         "indexSyncTime": "2022-01-13T04:22:00.151916Z",
         "automaticResources": {
           "minReplicaCount": 2,
           "maxReplicaCount": 10
         }
       }
     ],
     "etag": "AMEw9yP367UitPkLo-khZ1OQvqIK8Q0vLAzZVF7QjdZ5O3l7Zow-mzBo2l6xmiuuMljV",
     "createTime": "2021-03-17T04:47:28.460373Z",
     "updateTime": "2021-06-04T02:23:40.930513Z",
     "network": "VPC_NETWORK_NAME"
   }
 ]
}
```

### Python

如要瞭解如何安裝或更新 Vertex AI SDK for Python，請參閱[安裝 Vertex AI SDK for Python](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk)。

如需更多資訊，請參閱
[Python API 參考文件](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest.md.txt)。

    def vector_search_list_index_endpoint(
        project: str, location: str
    ) -> List[aiplatform.MatchingEngineIndexEndpoint]:
        """List vector search index endpoints.

        Args:
            project (str): Required. Project ID
            location (str): Required. The region name

        Returns:
            List of aiplatform.MatchingEngineIndexEndpoint
        """
        # Initialize the Vertex AI client
        aiplatform.init(project=project, location=location)

        # List Index Endpoints
        return aiplatform.MatchingEngineIndexEndpoint.list()

### Console


請按照這些指示查看您的索引端點清單。

1. 在 Google Cloud 控制台的 Agent Platform 區段中，前往 **Deploy and Use** 區段。選取 **Vector Search**

   [前往
   Vector Search](https://console.cloud.google.com/agent-platform/matching-engine/indexes)
2. 在頁面頂端選取 **Index endpoint** 分頁標籤。
3. 系統會顯示所有現有的索引端點。

如需更多資訊，請參閱
[`IndexEndpoint`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.indexEndpoints.md.txt) 的參考文件。

## 取消部署索引

如要取消部署索引，請執行下列程式碼：

### gcloud

下列範例使用 [`gcloud ai index-endpoints undeploy-index` 指令](https://docs.cloud.google.com/sdk/gcloud/reference/ai/index-endpoints/undeploy-index.md.txt)。


使用以下任何指令資料之前，
請先進行下列替換：

- <var translate="no">INDEX_ENDPOINT_ID</var>：索引端點的 ID。
- <var translate="no">DEPLOYED_INDEX_ID</var>：使用者指定的字串，用來唯一識別已部署的索引。必須以英文字母開頭，且只能包含英文字母、數字或底線。格式規範請參閱 [DeployedIndex.id](https://cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.DeployedIndex)。
- <var translate="no">LOCATION</var>：您使用 Agent Platform 的區域。
- <var translate="no">PROJECT_ID</var>：您的 Google Cloud [專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifying_projects)。


執行

下列

指令：

#### Linux、macOS 或 Cloud Shell

> [!NOTE]
> **注意：**請確認您已執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init) 初始化 Google Cloud CLI 並完成驗證與專案設定；或執行 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)。

```bash
gcloud ai index-endpoints undeploy-index INDEX_ENDPOINT_ID \
    --deployed-index-id=DEPLOYED_INDEX_ID \
    --region=LOCATION \
    --project=PROJECT_ID
```

#### Windows (PowerShell)

> [!NOTE]
> **注意：**請確認您已執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init) 初始化 Google Cloud CLI 並完成驗證與專案設定；或執行 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)。

```bash
gcloud ai index-endpoints undeploy-index INDEX_ENDPOINT_ID `
    --deployed-index-id=DEPLOYED_INDEX_ID `
    --region=LOCATION `
    --project=PROJECT_ID
```

#### Windows (cmd.exe)

> [!NOTE]
> **注意：**請確認您已執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init) 初始化 Google Cloud CLI 並完成驗證與專案設定；或執行 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)。

```bash
gcloud ai index-endpoints undeploy-index INDEX_ENDPOINT_ID ^
    --deployed-index-id=DEPLOYED_INDEX_ID ^
    --region=LOCATION ^
    --project=PROJECT_ID
```

### REST


使用以下任何請求資料之前，
請先進行下列替換：

- <var translate="no">INDEX_ENDPOINT_ID</var>：索引端點的 ID。
- <var translate="no">DEPLOYED_INDEX_ID</var>：使用者指定的字串，用來唯一識別已部署的索引。必須以英文字母開頭，且只能包含英文字母、數字或底線。格式規範請參閱 [DeployedIndex.id](https://cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.DeployedIndex)。
- <var translate="no">LOCATION</var>：您使用 Agent Platform 的區域。
- <var translate="no">PROJECT_ID</var>：您的 Google Cloud [專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifying_projects)。
- <var translate="no">PROJECT_NUMBER</var>：您專案自動產生的[專案編號](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)。


HTTP 方法與 URL：

```
POST https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/indexEndpoints/INDEX_ENDPOINT_ID:undeployIndex
```


請求 JSON 主體：

```
{
 "deployed_index_id": "DEPLOYED_INDEX_ID"
}
```

如要傳送請求，請展開下列其中一個選項：

#### curl (Linux、macOS 或 Cloud Shell)

> [!NOTE]
> **注意：**下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，以使用者帳號登入 `gcloud` CLI；或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)（會自動為您登入 `gcloud` CLI）。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 查看目前啟用的帳號。


將請求主體儲存在名為 `request.json` 的檔案中，
然後執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/indexEndpoints/INDEX_ENDPOINT_ID:undeployIndex"
```

#### PowerShell (Windows)

> [!NOTE]
> **注意：**下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，以使用者帳號登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 查看目前啟用的帳號。


將請求主體儲存在名為 `request.json` 的檔案中，
然後執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/indexEndpoints/INDEX_ENDPOINT_ID:undeployIndex" | Select-Object -Expand Content
```

您應該會收到類似以下的 JSON 回應：

```
{
 "name": "projects/PROJECT_NUMBER/locations/LOCATION/indexEndpoints/INDEX_ENDPOINT_ID/operations/OPERATION_ID",
 "metadata": {
   "@type": "type.googleapis.com/google.cloud.aiplatform.v1.UndeployIndexOperationMetadata",
   "genericMetadata": {
     "createTime": "2022-01-13T04:09:56.641107Z",
     "updateTime": "2022-01-13T04:09:56.641107Z"
   }
 }
}
```

### Python

如要瞭解如何安裝或更新 Vertex AI SDK for Python，請參閱[安裝 Vertex AI SDK for Python](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk)。

如需更多資訊，請參閱
[Python API 參考文件](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest.md.txt)。

    def vector_search_undeploy_index(
        project: str,
        location: str,
        index_endpoint_name: str,
        deployed_index_id: str,
    ) -> None:
        """Mutate the deployment resources of an already deployed index.

        Args:
            project (str): Required. Project ID
            location (str): Required. The region name
            index_endpoint_name (str): Required. Index endpoint to run the query
              against.
            deployed_index_id (str): Required. The ID of the DeployedIndex to run
              the queries against.
        """
        # Initialize the Vertex AI client
        aiplatform.init(project=project, location=location)

        # Create the index endpoint instance from an existing endpoint
        index_endpoint = aiplatform.MatchingEngineIndexEndpoint(
            index_endpoint_name=index_endpoint_name
        )

        # Undeploy the index
        index_endpoint.undeploy_index(
            deployed_index_id=deployed_index_id,
        )

### Console


請按照這些指示取消部署索引。

1. 在 Google Cloud 控制台的 Agent Platform 區段中，前往 **Deploy and Use** 區段。選取 **Vector Search**

   [前往
   Vector Search](https://console.cloud.google.com/agent-platform/matching-engine/indexes)
2. 系統會顯示您使用中的索引清單。
3. 選取您要取消部署的索引。索引詳細資料頁面隨即開啟。
4. 在 **Deployed indexes** 區段之下，找出您要取消部署的索引端點。
5. 按一下與該索引端點同一列的選項選單，然後選取 **Undeploy**。
6. 確認畫面隨即開啟。按一下 **Undeploy**。注意：取消部署最多可能需要 30 分鐘。

> [!NOTE]
> **注意：**Google 後端工作需要 10 到 20 分鐘來清理部署。在部署清理完成之前，您無法重複使用 `DeployedIndex` ID。

## 刪除 `IndexEndpoint`

刪除 `IndexEndpoint` 之前，您必須先
[取消部署](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/deploy-index-vpc.md.txt#undeploy-index)部署至該端點的所有索引。

### gcloud

下列範例使用 [`gcloud ai index-endpoints delete` 指令](https://docs.cloud.google.com/sdk/gcloud/reference/ai/index-endpoints/delete.md.txt)。


使用以下任何指令資料之前，
請先進行下列替換：

- <var translate="no">INDEX_ENDPOINT_ID</var>：索引端點的 ID。
- <var translate="no">LOCATION</var>：您使用 Agent Platform 的區域。
- <var translate="no">PROJECT_ID</var>：您的 Google Cloud [專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifying_projects)。


執行

下列

指令：

#### Linux、macOS 或 Cloud Shell

> [!NOTE]
> **注意：**請確認您已執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init) 初始化 Google Cloud CLI 並完成驗證與專案設定；或執行 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)。

```bash
gcloud ai index-endpoints delete INDEX_ENDPOINT_ID \
    --region=LOCATION \
    --project=PROJECT_ID
```

#### Windows (PowerShell)

> [!NOTE]
> **注意：**請確認您已執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init) 初始化 Google Cloud CLI 並完成驗證與專案設定；或執行 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)。

```bash
gcloud ai index-endpoints delete INDEX_ENDPOINT_ID `
    --region=LOCATION `
    --project=PROJECT_ID
```

#### Windows (cmd.exe)

> [!NOTE]
> **注意：**請確認您已執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init) 初始化 Google Cloud CLI 並完成驗證與專案設定；或執行 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)。

```bash
gcloud ai index-endpoints delete INDEX_ENDPOINT_ID ^
    --region=LOCATION ^
    --project=PROJECT_ID
```

### REST


使用以下任何請求資料之前，
請先進行下列替換：

- <var translate="no">INDEX_ENDPOINT_ID</var>：索引端點的 ID。
- <var translate="no">LOCATION</var>：您使用 Agent Platform 的區域。
- <var translate="no">PROJECT_ID</var>：您的 Google Cloud [專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifying_projects)。
- <var translate="no">PROJECT_NUMBER</var>：您專案自動產生的[專案編號](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)。


HTTP 方法與 URL：

```
DELETE https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/indexEndpoints/INDEX_ENDPOINT_ID
```

如要傳送請求，請展開下列其中一個選項：

#### curl (Linux、macOS 或 Cloud Shell)

> [!NOTE]
> **注意：**下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，以使用者帳號登入 `gcloud` CLI；或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)（會自動為您登入 `gcloud` CLI）。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 查看目前啟用的帳號。


執行下列指令：

```
curl -X DELETE \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/indexEndpoints/INDEX_ENDPOINT_ID"
```

#### PowerShell (Windows)

> [!NOTE]
> **注意：**下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，以使用者帳號登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 查看目前啟用的帳號。


執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method DELETE `
    -Headers $headers `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/indexEndpoints/INDEX_ENDPOINT_ID" | Select-Object -Expand Content
```

您應該會收到類似以下的 JSON 回應：

```
{
 "name": "projects/PROJECT_NUMBER/locations/LOCATION/indexEndpoints/INDEX_ENDPOINT_ID/operations/OPERATION_ID",
 "metadata": {
   "@type": "type.googleapis.com/google.cloud.aiplatform.v1.DeleteOperationMetadata",
   "genericMetadata": {
     "createTime": "2022-01-13T04:36:19.142203Z",
     "updateTime": "2022-01-13T04:36:19.142203Z"
   }
 },
 "done": true,
 "response": {
   "@type": "type.googleapis.com/google.protobuf.Empty"
 }
}
```

### Python

如要瞭解如何安裝或更新 Vertex AI SDK for Python，請參閱[安裝 Vertex AI SDK for Python](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk)。

如需更多資訊，請參閱
[Python API 參考文件](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest.md.txt)。

    def vector_search_delete_index_endpoint(
        project: str, location: str, index_endpoint_name: str, force: bool = False
    ) -> None:
        """Delete a vector search index endpoint.

        Args:
            project (str): Required. Project ID
            location (str): Required. The region name
            index_endpoint_name (str): Required. Index endpoint to run the query
              against.
            force (bool): Required. If true, undeploy any deployed indexes on this
              endpoint before deletion.
        """
        # Initialize the Vertex AI client
        aiplatform.init(project=project, location=location)

        # Create the index endpoint instance from an existing endpoint
        index_endpoint = aiplatform.MatchingEngineIndexEndpoint(
            index_endpoint_name=index_endpoint_name
        )

        # Delete the index endpoint
        index_endpoint.delete(force=force)

### Console


請按照這些指示刪除索引端點。

1. 在 Google Cloud 控制台的 Agent Platform 區段中，前往 **Deploy and Use** 區段。選取 **Vector Search**

   [前往
   Vector Search](https://console.cloud.google.com/agent-platform/matching-engine/indexes)
2. 在頁面頂端選取 **Index endpoints** 分頁標籤。
3. 系統會顯示所有現有的索引端點。
4. 按一下與您要刪除的索引端點同一列的選項選單，然後選取 **Delete**。
5. 確認畫面隨即開啟。按一下 **Delete**。您的索引端點現已刪除。

