---
title: "Vector Search Private Service Connect"
original_title: "Private Service Connect"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/private-service-connect"
lastmod: "2026-11-20T00:24:58+00:00"
---

Private Service Connect 允許跨 VPC 網路私下使用服務，
這些網路可屬於不同的群組、團隊、專案
與組織。您可以使用自己定義、且在 VPC 網路內部的 IP 地址來發布及使用服務，並讓
Vector Search 端點執行向量相似度搜尋。

在 Vector Search
端點上啟用 Private Service Connect，適用於以下使用案例：

1. 需要低延遲且安全的連線至 Vector Search 服務後端。
2. 專屬 VPC 對等互連保留的 IP 空間有限。
3. 需要從多個使用者 VPC 網路存取服務後端。

如要進一步瞭解如何設定 Private Service Connect，請前往
Virtual Private Cloud (VPC) 文件中的 [Private Service Connect 總覽](https://docs.cloud.google.com/vpc/docs/private-service-connect.md.txt)。

## 建立索引端點

您必須在建立端點時啟用 Private Service Connect。
這個程序與在 Gemini Enterprise Agent Platform 中建立其他端點類似。

### REST

- <var translate="no">PROJECT</var>：您要在其中建立 Gemini Enterprise Agent Platform 資源的服務專案 ID。

- <var translate="no">REGION</var>：網路區域。

- <var translate="no">DISPLAY_NAME</var>：要為端點指定的顯示名稱。
  這個名稱用於建立端點的 ID，之後無法更新。

- <var translate="no">VPC_PROJECTS</var>：若為共用 VPC 設定，
  這是以逗號分隔的 VPC 主專案清單。
  若為獨立 VPC 設定，這與 <var translate="no">PROJECT</var> 相同。

```bash
PROJECT=PROJECT_ID
VPC_PROJECT=VPC_PROJECT_ID
REGION=us-central1
VERTEX_ENDPOINT=REGION-aiplatform.googleapis.com
curl -H "Content-Type: application/json" \
  -H "Authorization: Bearer `gcloud auth print-access-token`" \
  https://REGION-aiplatform.googleapis.com/v1/projects/PROJECT/locations/REGION/indexEndpoints \
  -d '{
     "displayName": "DISPLAY_NAME",
     "privateServiceConnectConfig": {
       "enablePrivateServiceConnect": true,
       "projectAllowlist": [ "VPC_PROJECT_1", "VPC_PROJECT_2", "VPC_PROJECT_N"]
     }
   }
```

### 主控台

如要建立端點：

1. 按一下下列按鈕，前往 Google Cloud 主控台中的 Vector Search。畫面會顯示您作用中的索引清單。

   [前往 Vector Search](https://console.cloud.google.com/agent-platform/matching-engine/indexes)
2. 選取「Index endpoints」分頁。畫面會顯示您的索引端點。

3. 按一下「Create new endpoint」。「Create a new index endpoint」面板隨即開啟。

4. 在「Display name」中，輸入索引端點的顯示名稱。
   這個名稱用於建立端點的 ID，之後無法更新。

5. 從「Region」下拉式選單中選取區域。

6. 在「Access」底下，按一下「Private Service Connect (Preview)」。

7. 畫面會顯示文字欄位，讓您指定要使用哪些 VPC
   專案。加入您要使用的 VPC 專案 ID 或編號。

8. 按一下「Create」。

## 關於索引部署選項

> [!NOTE]
> **注意：**如果您的 `DeployedIndex` 每個分片使用的副本少於兩個，則不在 [Agent Platform 服務水準協議](https://cloud.google.com/terms/vector-search/sla)涵蓋範圍內。若要讓您的 `DeployedIndex` 受 SLA 涵蓋，您必須將 `minReplicaCount` 設為至少 2 以上，且必須針對工作負載大小充分佈建。若要充分佈建，我們建議在 CPU／記憶體用量持續運作於 60% 時加入額外的副本。

您可以透過自動或手動服務連線來部署索引。

- [使用 Private Service Connect 自動化部署](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/private-service-connect.md.txt#automate)：設定服務連線政策並部署索引。設定服務連線政策可讓您部署至特定網路，無須每次都建立運算地址與轉送規則。
- [使用手動連線部署](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/private-service-connect.md.txt#manual-connect)：部署索引，並手動建立運算地址與轉送規則。如果您需要為同一個服務連結 URI 使用多個 IP 地址，可以選擇這個選項，不過這不是常見的使用案例。

## 使用 Private Service Connect 自動化部署

您可以設定服務連線政策，這樣在每次部署索引後，就不必手動
建立運算地址與轉送規則。

1. 首先，[建立服務連線政策](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/private-service-connect.md.txt#create-scp)，指定要部署索引的網路、服務類別與區域。這是一次性的設定。如果您已完成此步驟，請跳至下一個程序。
2. [部署索引](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/private-service-connect.md.txt#deploy-index-automatic)。

### 限制

自動化每個專案每個網路只允許一個 IP 地址。如果您需要
使用多個 IP 地址，請參閱[手動部署索引](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/private-service-connect.md.txt#manual-connect)。

### 建立服務連線政策

您必須是網路管理員，才能建立用於
自動化索引部署的服務連線政策。

如要自動化索引部署，請按照下列步驟操作：

1. 建立您的服務連線政策。

   - <var translate="no">PROJECT</var>：您要在其中建立
     Gemini Enterprise Agent Platform 資源的服務專案。

   - <var translate="no">VPC_PROJECT</var>：您的用戶端 VPC 所在的專案。若為
     單一 VPC 設定，這與 $PROJECT 相同。若為
     共用 VPC 設定，這是 VPC 主專案。

   - <var translate="no">NETWORK_NAME</var>：要部署至的網路名稱，格式為
     `projects//global/networks/`。

   - <var translate="no">REGION</var>：網路區域。

   - <var translate="no">PSC_SUBNETS</var>：要使用的 Private Service Connect
     子網路。

   ```bash
   gcloud network-connectivity service-connection-policies create <policy_name> \
   --project=<vpc_project> --network=<network_name> # in the format projects/<project_id>/global/networks/<network_name> \
   --service-class=gcp-vertexai --region=<region> --subnets=<psc subnets>
   ```
2. 查看您的服務連線政策。

   ```bash
   gcloud network-connectivity service-connection-policies list --project=<vpc_project> ---region=<region>
   ```

如需服務連線政策的更多資訊，請前往
[設定服務連線政策](https://docs.cloud.google.com/vpc/docs/configure-service-connection-policies.md.txt)。

### 部署索引

### REST

- <var translate="no">PROJECT</var>：您要在其中建立
  Gemini Enterprise Agent Platform 資源的服務專案。

- <var translate="no">VPC_PROJECT</var>：您的用戶端 VPC 所在的專案。若為
  共用 VPC 設定，這是 VPC 主專案。

- <var translate="no">DISPLAY_NAME</var>：要為端點指定的顯示名稱。
  這個名稱用於建立端點的 ID，之後無法更新。

- <var translate="no">NETWORK_NAME</var>：要部署至的網路名稱，格式為
  `projects//global/networks/`。

- <var translate="no">REGION</var>：網路區域。

- <var translate="no">PSC_SUBNETS</var>：要使用的 Private Service Connect 子網路。

```bash
PROJECT=PROJECT
VPC_PROJECTS=VPC_PROJECTS
REGION=REGION
curl -X POST -H "Authorization: Bearer $(gcloud auth print-access-token)"
-H "Content-Type: application/json; charset=utf-8" "https://LOCATIONAL_ENDPOINT.googleapis.com/v1/projects/PROJECT_NUMBER/locations/REGION/indexEndpoints/INDEX_ENDPOINT_ID:deployIndex"
-d '{
  "deployedIndex": {
    "id": "DEPLOYED_INDEX_ID",
    "index": "projects/PROJECT/locations/us-central1/indexes/INDEX_ID ",
    "displayName": "DISPLAY_NAME",
    "psc_automation_configs": [
      { "project_id": "PROJECT_1", "network": "NETWORK_NAME_1" },
      { "project_id": "PROJECT_2", "network": "NETWORK_NAME_2" },
      { "project_id": "PROJECT_N", "network": "NETWORK_NAME_N" }]
    }
}'
```

### 主控台

如要部署端點：

1. 按一下下列按鈕，前往 Google Cloud 主控台中的 Vector Search。畫面會顯示您作用中的索引清單。

   [前往 Vector Search](https://console.cloud.google.com/agent-platform/matching-engine/indexes)
2. 按一下您要部署之已啟用 Private Service Connect 的
   Vector Search 端點的「Deploy」按鈕。「Deploy index」滑出
   面板隨即顯示。

3. 在「Display name」中，輸入已部署索引的顯示名稱。
   這個名稱用於建立 ID，之後無法更新。

4. 按一下「Endpoint」，選擇您要部署至的索引端點。

5. 您可以選擇按一下「Machine type」，手動選擇要將索引部署至的機器類型。依預設，機器類型會依據索引
   分片大小自動選取。

您現在需要加入 Private Service Connect 自動化設定。方法如下：

1. 在「PSC automation configs」區段中，
   按一下「Add new config」。

2. 輸入要連線的 VPC 專案名稱。

3. 輸入要連線之 VPC 專案的網路名稱。格式必須為
   `projects/`**`<project_number>`** `/global/networks/`**`<network_name>`**。

4. 您可以選擇按一下「Add new config」，
   繼續加入 Private Service Connect 自動化設定。

5. 按一下「Deploy」完成。

> [!NOTE]
> **注意：**部署可能需要超過 30 分鐘才能完成。

### 刪除服務連線政策

如果您需要刪除服務連線政策，請執行下列指令：

```bash
gcloud network-connectivity service-connection-policies delete --project=<vpc_project> ---region=<region> <policy_name>
```

如需服務連線政策的更多資訊，請前往
[設定服務連線政策](https://docs.cloud.google.com/vpc/docs/configure-service-connection-policies.md.txt)。

## 使用手動連線部署

部署索引，並在您的 VPC 專案中建立轉送規則。

### 部署索引

索引準備就緒後，在這個步驟中，您要將索引
部署至先前以啟用 Private Service Connect 所建立的端點。


### gcloud

本範例使用 [`gcloud ai index-endpoints deploy-index`
指令](https://docs.cloud.google.com/sdk/gcloud/reference/ai/index-endpoints/deploy-index)。


使用下列任何指令資料之前，
請先進行下列替換：

- <var translate="no">INDEX_ENDPOINT_ID</var>：索引端點的 ID。
- <var translate="no">DEPLOYED_INDEX_ID</var>：由使用者指定的字串，用於唯一識別已部署的索引。必須以英文字母開頭，且只能包含英文字母、數字或底線。格式規範請參閱 [DeployedIndex.id](https://cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.DeployedIndex)。
- <var translate="no">DEPLOYED_INDEX_ENDPOINT_NAME</var>：已部署索引端點的顯示名稱。
- <var translate="no">INDEX_ID</var>：索引的 ID。
- <var translate="no">LOCATION</var>：您使用 Agent Platform 的區域。
- <var translate="no">PROJECT_ID</var>：您的 Google Cloud [專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifying_projects)。


執行

下列

指令：

#### Linux、macOS 或 Cloud Shell

> [!NOTE]
> **注意：**請確認您已執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init) 初始化具有驗證與專案的 Google Cloud CLI；或執行 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)。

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
> **注意：**請確認您已執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init) 初始化具有驗證與專案的 Google Cloud CLI；或執行 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)。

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
> **注意：**請確認您已執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init) 初始化具有驗證與專案的 Google Cloud CLI；或執行 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)。

```bash
gcloud ai index-endpoints deploy-index INDEX_ENDPOINT_ID ^
    --deployed-index-id=DEPLOYED_INDEX_ID ^
    --display-name=DEPLOYED_INDEX_ENDPOINT_NAME ^
    --index=INDEX_ID ^
    --region=LOCATION ^
    --project=PROJECT_ID
```

### REST


使用任何請求資料之前，
請先進行下列替換：

- <var translate="no">INDEX_ENDPOINT_ID</var>：索引端點的 ID。
- <var translate="no">DEPLOYED_INDEX_ID</var>：由使用者指定的字串，用於唯一識別已部署的索引。必須以英文字母開頭，且只能包含英文字母、數字或底線。格式規範請參閱 [DeployedIndex.id](https://cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.DeployedIndex)。
- <var translate="no">DEPLOYED_INDEX_ENDPOINT_NAME</var>：已部署索引端點的顯示名稱。
- <var translate="no">INDEX_ID</var>：索引的 ID。
- <var translate="no">LOCATION</var>：您使用 Agent Platform 的區域。
- <var translate="no">PROJECT_ID</var>：您的 Google Cloud [專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifying_projects)。
- <var translate="no">PROJECT_NUMBER</var>：您專案自動生成的[專案編號](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)。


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
> **注意：**下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，以您的使用者帳戶登入 `gcloud` CLI，或使用會自動將您登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前作用中的帳戶。


將請求主體存入名為 `request.json` 的檔案中，
並執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/indexEndpoints/INDEX_ENDPOINT_ID:deployIndex"
```

#### PowerShell (Windows)

> [!NOTE]
> **注意：**下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前作用中的帳戶。


將請求主體存入名為 `request.json` 的檔案中，
並執行下列指令：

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

您應該會收到類似下列的 JSON 回應：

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
  deployed_index_id = "deployed_index_for_psc"
}

resource "google_vertex_ai_index_endpoint" "default" {
  display_name = "sample-endpoint"
  description  = "A sample index endpoint with Private Service Connect enabled"
  region       = "us-central1"
  private_service_connect_config {
    enable_private_service_connect = true
    project_allowlist = [
      data.google_project.project.project_id,
    ]
  }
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

### 主控台


請使用下列說明部署您的索引。

1. 在 Google Cloud 主控台的 Agent Platform 區段中，前往「Deploy and Use」區段。選取「Vector Search」。

   [前往
   Vector Search](https://console.cloud.google.com/agent-platform/matching-engine/indexes)。畫面會顯示您作用中的索引清單。
2. 選取您要部署的索引名稱。索引詳細資料頁面隨即開啟。
3. 在索引詳細資料頁面中，按一下「Deploy to endpoint」。索引部署面板隨即開啟。
4. 輸入顯示名稱 — 這個名稱會作為 ID，之後無法更新。
5. 從「Endpoint」下拉式選單中，選取您要將這個索引部署至的端點。注意：如果索引已部署至該端點，該端點將無法選取。
6. 選用：在「Machine type」欄位中，選取 standard 或 high-memory。
7. 選用。選取「Enable autoscaling」，依據工作負載的需求自動調整節點數量。如果停用自動調整規模，副本的預設數量為 2。
8. 按一下「Deploy」，將索引部署至端點。注意：部署大約需要 30 分鐘。

<br />

### 在 VPC 專案中建立轉送規則

索引部署完成後，索引端點會傳回服務連結
URI，*而非* IP 地址。您需要在 VPC 專案中建立運算地址，以及
以使用所建立運算地址的服務連結為目標的轉送規則。如要建立運算地址，請使用下列範例：

```bash
gcloud compute addresses create ${ADDRESS_NAME:?} \
    --region=${REGION:?} \
    --subnet=${SUBNET_NAME:?} \
    --project=${VPC_PROJECT:?}
```

如要使用所建立的
運算地址，建立以服務連結 URI 為目標的轉送規則，請使用下列範例：

```bash
SERVICE_ATTACHMENT_URI=`gcloud ai index-endpoints describe {INDEX_ENDPOINT_ID}
--format="value(deployedIndexes.privateEndpoints.serviceAttachment)"`

gcloud compute forwarding-rules create ${ENDPOINT_NAME:?} \
    --network=${NETWORK_NAME:?} \
    --address=${ADDRESS_NAME:?} \
    --target-service-attachment=${SERVICE_ATTACHMENT_URI:?} \
    --project=${VPC_PROJECT:?} \
    --region=${REGION:?}
```

#### （選用）為 IP 地址建立 DNS 記錄

如果您想連線及載入時不必記住實際的 IP 地址，可以
建立 DNS 記錄。這個步驟是選用的。

```bash
DNS_NAME_SUFFIX=matchingengine.vertexai.goog. # Don't forget the "." in the end.
DNS_NAME=${INDEX_ENDPOINT_ID:?}.${REGION:?}.${DNS_NAME_SUFFIX:?}

gcloud dns managed-zones create ${DNS_ZONE_NAME:?} \
    --dns-name=${DNS_NAME_SUFFIX:?} \
    --visibility=private \
    --project=${VPC_PROJECT:?} \
    --region=${REGION:?}

gcloud dns record-sets create ${DNS_NAME:?} \
    --rrdatas=${IP_ADDRESS:?} \
    --type=A --ttl=60 \
    --zone=${DNS_ZONE_NAME:?} \
    --project=${VPC_PROJECT:?} \
    --region=${REGION:?}
```

## 將查詢傳送至索引端點

現在您已使用 Private Service Connect 建立端點
並建立索引，可以開始執行查詢。

如要查詢索引，請參閱[查詢索引以取得最近鄰](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/query-index-vpc.md.txt)。

## 後續步驟

- 瞭解如何[更新及重建索引](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/update-rebuild-index.md.txt)
- 瞭解如何[監控索引端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/monitor.md.txt)
