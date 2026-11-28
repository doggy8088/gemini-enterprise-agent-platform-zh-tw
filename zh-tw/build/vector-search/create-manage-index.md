---
title: "建立與管理索引"
original_title: "Create and manage indexes"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/create-manage-index"
lastmod: "2026-11-20T00:25:30+00:00"
---

下列各節說明如何設定、建立、列出與刪除您的
索引。

## 索引總覽

索引是由您的嵌入向量組成的一個或多個檔案。這些向量
來自您想用 Vector Search 部署與查詢的大量資料。
使用 Vector Search，您可以建立兩種類型的索引，
取決於您打算如何用資料更新它們。您可以建立專為
[批次更新](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/create-manage-index.md.txt#create-index-batch)設計的索引，或專為[串流更新](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/create-manage-index.md.txt#create-stream-index)設計的索引。

批次索引適用於您想以批次方式更新索引的情況，資料
是在一段固定時間內儲存累積的，例如每週或每月
處理的系統。串流索引則適用於您想在新資料加入資料儲存區時就更新索引資料的情況，例如
您經營一家書店，想盡快在線上展示新庫存。您
選擇哪一種類型很重要，因為設定與需求各不相同。

## 設定索引參數

在您[建立
索引](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.indexes/create)之前，
請先設定索引的參數。

例如，建立一個名為 `index_metadata.json` 的檔案：

```json
{
  "contentsDeltaUri": "gs://BUCKET_NAME/path",
  "config": {
    "dimensions": 100,
    "approximateNeighborsCount": 150,
    "distanceMeasureType": "DOT_PRODUCT_DISTANCE",
    "shardSize": "SHARD_SIZE_MEDIUM",
    "algorithm_config": {
      "treeAhConfig": {
        "leafNodeEmbeddingCount": 5000,
        "fractionLeafNodesToSearch": 0.03
      }
    }
  }
}
```

您可以在
[Index configuration parameters](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/configuring-indexes.md.txt) 中找到這些欄位各自的定義。

## 建立索引

### 索引大小

索引資料會被拆分為稱為分片的等大部份來處理。當您
建立索引時，必須指定要使用的分片大小。稠密與稀疏嵌入合併計算時，支援的
大小如下：

- `SHARD_SIZE_SMALL`：每個分片 2 GiB。
- `SHARD_SIZE_MEDIUM`：每個分片 20 GiB。
- `SHARD_SIZE_LARGE`：每個分片 50 GiB。

對於稀疏嵌入，支援的大小為分片位元組大小的 20%。

您可以用來部署索引的機器類型
（[使用公開端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/deploy-index-public.md.txt)或
[使用 VPC 端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/deploy-index-vpc.md.txt)）
取決於索引的分片大小。下表顯示每種機器類型支援的分片
大小：

| Machine type | `SHARD_SIZE_SMALL` | `SHARD_SIZE_MEDIUM` | `SHARD_SIZE_LARGE` |
|---|---|---|---|
| `n1-standard-16` | Yes | Yes |   |
| `n1-standard-32` | Yes | Yes | Yes |
| `e2-standard-2` | Yes (default) |   |   |
| `e2-standard-16` | Yes | Yes (default) |   |
| `e2-highmem-16` | Yes | Yes | Yes (default) |
| `n2d-standard-32` | Yes | Yes | Yes |

如要瞭解分片大小與機器類型如何影響定價，請參閱
[Gemini Enterprise Agent Platform 定價頁面](https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing#vector-search)。如要瞭解
分片大小如何影響效能，請參閱
[Configuration parameters that impact performance](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/create-manage-index.md.txt#performance-parameters)。

### 建立用於批次更新的索引

使用這些說明來建立與部署您的索引。如果您的
嵌入還沒準備好，您可以跳至[建立空白批次索引](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/create-manage-index.md.txt#create-empty-index-batch)。
使用這個選項，在建立索引時不需要嵌入資料。

> [!NOTE]
> **注意：** `dimensions` 欄位僅與稠密嵌入有關。

如要[建立
索引](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.indexes/create)：


### gcloud


在使用下方任何指令資料之前，
請進行下列替換：

- <var translate="no">LOCAL_PATH_TO_METADATA_FILE</var>：中繼資料檔案的本機路徑。
- <var translate="no">INDEX_NAME</var>：索引的顯示名稱。
- <var translate="no">LOCATION</var>：您使用 Agent Platform 的區域。
- <var translate="no">PROJECT_ID</var>：您的 Google Cloud [專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifying_projects)。


執行

下列

指令：

#### Linux、macOS 或 Cloud Shell

> [!NOTE]
> **注意：** 請確保您已執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init)，或執行 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)，完成 Google Cloud CLI 的驗證與專案初始化。

```bash
gcloud ai indexes create \
    --metadata-file=LOCAL_PATH_TO_METADATA_FILE \
    --display-name=INDEX_NAME \
    --region=LOCATION \
    --project=PROJECT_ID
```

#### Windows (PowerShell)

> [!NOTE]
> **注意：** 請確保您已執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init)，或執行 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)，完成 Google Cloud CLI 的驗證與專案初始化。

```bash
gcloud ai indexes create `
    --metadata-file=LOCAL_PATH_TO_METADATA_FILE `
    --display-name=INDEX_NAME `
    --region=LOCATION `
    --project=PROJECT_ID
```

#### Windows (cmd.exe)

> [!NOTE]
> **注意：** 請確保您已執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init)，或執行 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)，完成 Google Cloud CLI 的驗證與專案初始化。

```bash
gcloud ai indexes create ^
    --metadata-file=LOCAL_PATH_TO_METADATA_FILE ^
    --display-name=INDEX_NAME ^
    --region=LOCATION ^
    --project=PROJECT_ID
```

您應該會收到與下列內容相似的回應：

```
You can poll for the status of the operation for the response
to include "done": true. Use the following example to poll the status.

  $ gcloud ai operations describe 1234567890123456789 --project=my-test-project --region=us-central1
```

請參閱 [gcloud ai operations](https://docs.cloud.google.com/sdk/gcloud/reference/ai/operations/describe.md.txt)，進一步瞭解
`describe` 指令。

### REST


在使用任何請求資料之前，
請進行下列替換：

- <var translate="no">INPUT_DIR</var>：索引內容的 Cloud Storage 目錄路徑。
- <var translate="no">INDEX_NAME</var>：索引的顯示名稱。
- <var translate="no">LOCATION</var>：您使用 Agent Platform 的區域。
- <var translate="no">PROJECT_ID</var>：您的 Google Cloud [專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifying_projects)。
- <var translate="no">PROJECT_NUMBER</var>：您專案自動產生的[專案編號](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)。


HTTP 方法與 URL：

```
POST https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/indexes
```


請求 JSON 主體：

```
{
  "display_name": "INDEX_NAME",
  "metadata": {
    "contentsDeltaUri": "INPUT_DIR",
    "config": {
      "dimensions": 100,
      "approximateNeighborsCount": 150,
      "distanceMeasureType": "DOT_PRODUCT_DISTANCE",
      "algorithm_config": {
        "treeAhConfig": {
          "leafNodeEmbeddingCount": 500,
          "leafNodesToSearchPercent": 7
        }
      }
    }
  }
}
```

如要傳送您的請求，請展開下列其中一個選項：

#### curl (Linux、macOS 或 Cloud Shell)

> [!NOTE]
> **注意：** 下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，以您的使用者帳戶登入 `gcloud` CLI，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)，它會自動讓您登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，
並執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/indexes"
```

#### PowerShell (Windows)

> [!NOTE]
> **注意：** 下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，
並執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/indexes" | Select-Object -Expand Content
```

您應該會收到與下列內容相似的 JSON 回應：

```
{
  "name": "projects/PROJECT_NUMBER/locations/LOCATION/indexes/INDEX_ID/operations/OPERATION_ID",
  "metadata": {
    "@type": "type.googleapis.com/google.cloud.aiplatform.v1.CreateIndexOperationMetadata",
    "genericMetadata": {
      "createTime": "2022-01-08T01:21:10.147035Z",
      "updateTime": "2022-01-08T01:21:10.147035Z"
    }
  }
}
```

### Terraform

下列範例使用 [`google_vertex_ai_index`](https://registry.terraform.io/providers/hashicorp/google/latest/docs/resources/vertex_ai_index) Terraform 資源，建立用於批次更新的索引。

如要瞭解如何套用或移除 Terraform 設定，請參閱
[Basic Terraform commands](https://docs.cloud.google.com/docs/terraform/basic-commands.md.txt)。

```terraform
# Cloud Storage bucket name must be unique
resource "random_id" "bucket_name_suffix" {
  byte_length = 8
}

# Create a Cloud Storage bucket
resource "google_storage_bucket" "bucket" {
  name                        = "vertex-ai-index-bucket-${random_id.bucket_name_suffix.hex}"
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

如要瞭解如何安裝或更新 Vertex AI SDK for Python，請參閱 [Install the Vertex AI SDK for Python](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk)。

如要進一步瞭解，請參閱
[Python API reference documentation](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest.md.txt)。

    def vector_search_create_index(
        project: str, location: str, display_name: str, gcs_uri: Optional[str] = None
    ) -> aiplatform.MatchingEngineIndex:
        """Create a vector search index.

        Args:
            project (str): Required. Project ID
            location (str): Required. The region name
            display_name (str): Required. The index display name
            gcs_uri (str): Optional. The Google Cloud Storage uri for index content

        Returns:
            The created MatchingEngineIndex.
        """
        # Initialize the Vertex AI client
        aiplatform.init(project=project, location=location)

        # Create Index
        index = aiplatform.MatchingEngineIndex.create_tree_ah_index(
            display_name=display_name,
            contents_delta_uri=gcs_uri,
            description="Matching Engine Index",
            dimensions=100,
            approximate_neighbors_count=150,
            leaf_node_embedding_count=500,
            leaf_nodes_to_search_percent=7,
            index_update_method="BATCH_UPDATE",  # Options: STREAM_UPDATE, BATCH_UPDATE
            distance_measure_type=aiplatform.matching_engine.matching_engine_index_config.DistanceMeasureType.DOT_PRODUCT_DISTANCE,
        )

        return index

### Java


在試用這個範例之前，請先按照
[使用用戶端程式庫的 Agent Platform 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries)中的 Java 設定說明操作。


如要進一步瞭解，請參閱
[Agent Platform Java API
參考文件](https://docs.cloud.google.com/java/docs/reference/google-cloud-aiplatform/latest/com.google.cloud.aiplatform.v1)。


如要向 Agent Platform 進行驗證，請設定 Application Default Credentials。
如要進一步瞭解，請參閱

[Set up authentication for a local development environment](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt)。

```java

import com.google.cloud.aiplatform.v1.CreateIndexRequest;
import com.google.cloud.aiplatform.v1.Index;
import com.google.cloud.aiplatform.v1.Index.IndexUpdateMethod;
import com.google.cloud.aiplatform.v1.IndexServiceClient;
import com.google.cloud.aiplatform.v1.IndexServiceSettings;
import com.google.cloud.aiplatform.v1.LocationName;
import com.google.protobuf.Value;
import com.google.protobuf.util.JsonFormat;
import java.util.concurrent.TimeUnit;

public class CreateIndexSample {

  public static void main(String[] args) throws Exception {
    // TODO(developer): Replace these variables before running the sample.
    String project = "YOUR_PROJECT_ID";
    String location = "YOUR_LOCATION";
    String displayName = "YOUR_INDEX_DISPLAY_NAME";
    String contentsDeltaUri = "gs://YOUR_BUCKET/";
    String metadataJson =
        String.format(
            "{\n"
                + "  \"contentsDeltaUri\": \"%s\",\n"
                + "  \"config\": {\n"
                + "    \"dimensions\": 100,\n"
                + "        \"approximateNeighborsCount\": 150,\n"
                + "        \"distanceMeasureType\": \"DOT_PRODUCT_DISTANCE\",\n"
                + "        \"shardSize\": \"SHARD_SIZE_MEDIUM\",\n"
                + "        \"algorithm_config\": {\n"
                + "      \"treeAhConfig\": {\n"
                + "        \"leafNodeEmbeddingCount\": 5000,\n"
                + "            \"fractionLeafNodesToSearch\": 0.03\n"
                + "      }\n"
                + "    }\n"
                + "  }\n"
                + "}",
            contentsDeltaUri);

    createIndexSample(project, location, displayName, metadataJson);
  }

  public static Index createIndexSample(
      String project, String location, String displayName, String metadataJson) throws Exception {
    // Initialize client that will be used to send requests. This client only needs to be created
    // once, and can be reused for multiple requests.
    try (IndexServiceClient indexServiceClient =
        IndexServiceClient.create(
            IndexServiceSettings.newBuilder()
                .setEndpoint(location + "-aiplatform.googleapis.com:443")
                .build())) {
      Value.Builder metadataBuilder = Value.newBuilder();
      JsonFormat.parser().merge(metadataJson, metadataBuilder);

      CreateIndexRequest request =
          CreateIndexRequest.newBuilder()
              .setParent(LocationName.of(project, location).toString())
              .setIndex(
                  Index.newBuilder()
                      .setDisplayName(displayName)
                      .setMetadata(metadataBuilder)
                      .setIndexUpdateMethod(IndexUpdateMethod.BATCH_UPDATE))
              .build();

      return indexServiceClient.createIndexAsync(request).get(5, TimeUnit.MINUTES);
    }
  }
}
```

### Console

使用這些說明來建立用於批次更新的索引。

1. 在 Google Cloud 主控台的 Agent Platform 區段中，前往 **Deploy and Use** 區段。選取 **Vector Search**

   [Go to Vector Search](https://console.cloud.google.com/agent-platform/matching-engine/indexes)
2. 點按 **Create new index** 開啟 **Index** 窗格。**Create a new index** 窗格隨即出現。
3. 在 **Display name** 欄位中，提供一個可唯一識別您索引的名稱。
4. 在 **Description** 欄位中，提供這個索引用途的說明。
5. 在 **Region** 欄位中，從下拉式選單選取一個區域。
6. 在 Cloud Storage 欄位中，搜尋並選取儲存您向量資料的 Cloud Storage 資料夾。
7. 在 **Algorithm type** 下拉式選單中，選取 Vector Search 用於高效搜尋的演算法類型。如果您選取 treeAh 演算法，請輸入近似鄰居數量。
8. 在 **Dimensions** 欄位中，輸入您輸入向量的維度數。
9. 在 **Update method** 欄位中，選取 **Batch**。
10. 在 **Shard size** 欄位中，從下拉式選單選取您想要的分片大小。
11. 點按 **Create**。您的新索引準備好後，就會出現在索引清單中。注意：建置時間最多可能需要一小時才能完成。

#### 建立空白批次索引

如要立即建立並部署您的索引，您可以建立空白批次索引。
使用這個選項，在建立索引時不需要嵌入資料。

如要建立空白索引，請求與建立用於批次更新的索引
幾乎相同。差異在於您移除了 `contentsDeltaUri` 欄位，
因為您沒有連結資料位置。以下是一個空白批次索引範例：

#### 空白索引請求範例

```
{
  "display_name": INDEX_NAME,
  "indexUpdateMethod": "BATCH_UPDATE",
  "metadata": {
    "config": {
      "dimensions": 100,
      "approximateNeighborsCount": 150,
      "distanceMeasureType": "DOT_PRODUCT_DISTANCE",
      "algorithm_config": {
        "treeAhConfig": {
          "leafNodeEmbeddingCount": 500,
          "fractionLeafNodesToSearch": 0.07
        }
      }
    }
  }
}
  
```

### 建立用於串流更新的索引

使用這些說明來建立與部署您的串流索引。如果您的
嵌入還沒準備好，請跳至[建立用於串流更新的空白索引](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/create-manage-index.md.txt#create-stream-index-empty)。
使用這個選項，在建立索引時不需要嵌入資料。

> [!NOTE]
> **注意：** `dimensions` 欄位僅與稠密嵌入有關。


### REST


在使用任何請求資料之前，
請進行下列替換：

- <var translate="no">INDEX_NAME</var>：索引的顯示名稱。
- <var translate="no">DESCRIPTION</var>：索引的說明。
- <var translate="no">INPUT_DIR</var>：索引內容的 Cloud Storage 目錄路徑。
- <var translate="no">DIMENSIONS</var>：嵌入向量的維度數。
- <var translate="no">PROJECT_ID</var>：您的 Google Cloud [專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifying_projects)。
- <var translate="no">PROJECT_NUMBER</var>：您專案自動產生的[專案編號](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)。
- <var translate="no">LOCATION</var>：您使用 Agent Platform 的區域。


HTTP 方法與 URL：

```
POST https://ENDPOINT-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/indexes
```


請求 JSON 主體：

```
{
  displayName: "INDEX_NAME",
  description: "DESCRIPTION",
  metadata: {
     contentsDeltaUri: "INPUT_DIR",
     config: {
        dimensions: "DIMENSIONS",
        approximateNeighborsCount: 150,
        distanceMeasureType: "DOT_PRODUCT_DISTANCE",
        algorithmConfig: {treeAhConfig: {leafNodeEmbeddingCount: 10000, leafNodesToSearchPercent: 2}}
     },
  },
  indexUpdateMethod: "STREAM_UPDATE"
}
```

如要傳送您的請求，請展開下列其中一個選項：

#### curl (Linux、macOS 或 Cloud Shell)

> [!NOTE]
> **注意：** 下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，以您的使用者帳戶登入 `gcloud` CLI，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)，它會自動讓您登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，
並執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://ENDPOINT-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/indexes"
```

#### PowerShell (Windows)

> [!NOTE]
> **注意：** 下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，
並執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://ENDPOINT-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/indexes" | Select-Object -Expand Content
```

您應該會收到與下列內容相似的 JSON 回應：

```
{
  "name": "projects/PROJECT_NUMBER/locations/LOCATION/operations/OPERATION_ID",
  "metadata": {
    "@type": "type.googleapis.com/google.cloud.aiplatform.ui.CreateIndexOperationMetadata",
    "genericMetadata": {
      "createTime": "2023-12-05T23:17:45.416117Z",
      "updateTime": "2023-12-05T23:17:45.416117Z",
      "state": "RUNNING",
      "worksOn": [
        "projects/PROJECT_NUMBER/locations/LOCATION/indexes/INDEX_ID"
      ]
    }
  }
}
```

### Terraform

下列範例使用 [`google_vertex_ai_index`](https://registry.terraform.io/providers/hashicorp/google/latest/docs/resources/vertex_ai_index) Terraform 資源，建立用於串流更新的索引。

如要瞭解如何套用或移除 Terraform 設定，請參閱
[Basic Terraform commands](https://docs.cloud.google.com/docs/terraform/basic-commands.md.txt)。

```terraform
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

resource "google_vertex_ai_index" "streaming_index" {
  region       = "us-central1"
  display_name = "sample-index-streaming-update"
  description  = "A sample index for streaming update"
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
  index_update_method = "STREAM_UPDATE"

  timeouts {
    create = "2h"
    update = "1h"
  }
}
```

### Python

如要瞭解如何安裝或更新 Vertex AI SDK for Python，請參閱 [Install the Vertex AI SDK for Python](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk)。

如要進一步瞭解，請參閱
[Python API reference documentation](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest.md.txt)。

    def vector_search_create_streaming_index(
        project: str, location: str, display_name: str, gcs_uri: Optional[str] = None
    ) -> aiplatform.MatchingEngineIndex:
        """Create a vector search index.

        Args:
            project (str): Required. Project ID
            location (str): Required. The region name
            display_name (str): Required. The index display name
            gcs_uri (str): Optional. The Google Cloud Storage uri for index content

        Returns:
            The created MatchingEngineIndex.
        """
        # Initialize the Vertex AI client
        aiplatform.init(project=project, location=location)

        # Create Index
        index = aiplatform.MatchingEngineIndex.create_tree_ah_index(
            display_name=display_name,
            contents_delta_uri=gcs_uri,
            description="Matching Engine Index",
            dimensions=100,
            approximate_neighbors_count=150,
            leaf_node_embedding_count=500,
            leaf_nodes_to_search_percent=7,
            index_update_method="STREAM_UPDATE",  # Options: STREAM_UPDATE, BATCH_UPDATE
            distance_measure_type=aiplatform.matching_engine.matching_engine_index_config.DistanceMeasureType.DOT_PRODUCT_DISTANCE,
        )

        return index

### Java


在試用這個範例之前，請先按照
[使用用戶端程式庫的 Agent Platform 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries)中的 Java 設定說明操作。


如要進一步瞭解，請參閱
[Agent Platform Java API
參考文件](https://docs.cloud.google.com/java/docs/reference/google-cloud-aiplatform/latest/com.google.cloud.aiplatform.v1)。


如要向 Agent Platform 進行驗證，請設定 Application Default Credentials。
如要進一步瞭解，請參閱

[Set up authentication for a local development environment](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt)。

```java

import com.google.cloud.aiplatform.v1.CreateIndexRequest;
import com.google.cloud.aiplatform.v1.Index;
import com.google.cloud.aiplatform.v1.Index.IndexUpdateMethod;
import com.google.cloud.aiplatform.v1.IndexServiceClient;
import com.google.cloud.aiplatform.v1.IndexServiceSettings;
import com.google.cloud.aiplatform.v1.LocationName;
import com.google.protobuf.Value;
import com.google.protobuf.util.JsonFormat;
import java.util.concurrent.TimeUnit;

public class CreateStreamingIndexSample {

  public static void main(String[] args) throws Exception {
    // TODO(developer): Replace these variables before running the sample.
    String project = "YOUR_PROJECT_ID";
    String location = "YOUR_LOCATION";
    String displayName = "YOUR_INDEX_DISPLAY_NAME";
    String contentsDeltaUri = "gs://YOUR_BUCKET/";
    String metadataJson =
        String.format(
            "{\n"
                + "  \"contentsDeltaUri\": \"%s\",\n"
                + "  \"config\": {\n"
                + "    \"dimensions\": 100,\n"
                + "        \"approximateNeighborsCount\": 150,\n"
                + "        \"distanceMeasureType\": \"DOT_PRODUCT_DISTANCE\",\n"
                + "        \"shardSize\": \"SHARD_SIZE_MEDIUM\",\n"
                + "        \"algorithm_config\": {\n"
                + "      \"treeAhConfig\": {\n"
                + "        \"leafNodeEmbeddingCount\": 5000,\n"
                + "            \"fractionLeafNodesToSearch\": 0.03\n"
                + "      }\n"
                + "    }\n"
                + "  }\n"
                + "}",
            contentsDeltaUri);

    createStreamingIndexSample(project, location, displayName, metadataJson);
  }

  public static Index createStreamingIndexSample(
      String project, String location, String displayName, String metadataJson) throws Exception {
    // Initialize client that will be used to send requests. This client only needs to be created
    // once, and can be reused for multiple requests.
    try (IndexServiceClient indexServiceClient =
        IndexServiceClient.create(
            IndexServiceSettings.newBuilder()
                .setEndpoint(location + "-aiplatform.googleapis.com:443")
                .build())) {
      Value.Builder metadataBuilder = Value.newBuilder();
      JsonFormat.parser().merge(metadataJson, metadataBuilder);

      CreateIndexRequest request =
          CreateIndexRequest.newBuilder()
              .setParent(LocationName.of(project, location).toString())
              .setIndex(
                  Index.newBuilder()
                      .setDisplayName(displayName)
                      .setMetadata(metadataBuilder)
                      .setIndexUpdateMethod(IndexUpdateMethod.STREAM_UPDATE))
              .build();

      return indexServiceClient.createIndexAsync(request).get(5, TimeUnit.MINUTES);
    }
  }
}
```

### Console


使用這些說明在 Google Cloud 主控台中建立用於串流更新的索引。

如要[建立索引](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.indexes/create.md.txt)，使其可用於
串流更新，步驟與設定批次更新索引相似，
只是您需要將 `indexUpdateMethod` 設為 `STREAM_UPDATE`。


1. 在 Google Cloud 主控台的 Agent Platform 區段中，前往
   **Deploy and Use** 區段。選取 **Vector Search**

   [Go to
   Vector Search](https://console.cloud.google.com/agent-platform/matching-engine/indexes)
2. 點按 **Create new index** 開啟 **Index** 窗格。**Create a new index** 窗格隨即出現。
3. 在 **Display name** 欄位中，提供一個可唯一識別您索引的名稱。
4. 在 **Description** 欄位中，提供這個索引用途的說明。
5. 在 **Region** 欄位中，從下拉式選單選取一個區域。
6. 在 Cloud Storage 欄位中，搜尋並選取儲存您向量資料的 Cloud Storage 資料夾。
7. 在 **Algorithm type** 下拉式選單中，選取 Vector Search 用於執行搜尋的演算法類型。如果您選取 treeAh 演算法，請輸入近似鄰居數量。
8. 在 **Dimensions** 欄位中，輸入您輸入向量的維度數。
9. 在 **Update method** 欄位中，選取 **Stream**。
10. 在 **Shard size** 欄位中，從下拉式選單選取您想要的分片大小。
11. 點按 **Create**。您的新索引準備好後，就會出現在索引清單中。注意：建置時間最多可能需要一小時才能完成。

#### 建立用於串流更新的空白索引

如要立即建立並部署您的索引，您可以建立用於串流的空白索引。
使用這個選項，在建立索引時不需要嵌入資料。

如要建立空白索引，請求與建立用於串流的索引
幾乎相同。差異在於您移除了 `contentsDeltaUri` 欄位，
因為您沒有連結資料位置。以下是一個空白串流索引範例：

#### 空白索引請求範例

```
{
  "display_name": INDEX_NAME,
  "indexUpdateMethod": "STREAM_UPDATE",
  "metadata": {
    "config": {
      "dimensions": 100,
      "approximateNeighborsCount": 150,
      "distanceMeasureType": "DOT_PRODUCT_DISTANCE",
      "algorithm_config": {
        "treeAhConfig": {
          "leafNodeEmbeddingCount": 500,
          "leafNodesToSearchPercent": 7
        }
      }
    }
  }
}
  
```

## 列出索引

### gcloud


在使用下方任何指令資料之前，
請進行下列替換：

- <var translate="no">INDEX_NAME</var>：索引的顯示名稱。
- <var translate="no">LOCATION</var>：您使用 Agent Platform 的區域。
- <var translate="no">PROJECT_ID</var>：您的 Google Cloud [專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifying_projects)。


執行

下列

指令：

#### Linux、macOS 或 Cloud Shell

> [!NOTE]
> **注意：** 請確保您已執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init)，或執行 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)，完成 Google Cloud CLI 的驗證與專案初始化。

```bash
gcloud ai indexes list \
    --region=LOCATION \
    --project=PROJECT_ID
```

#### Windows (PowerShell)

> [!NOTE]
> **注意：** 請確保您已執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init)，或執行 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)，完成 Google Cloud CLI 的驗證與專案初始化。

```bash
gcloud ai indexes list `
    --region=LOCATION `
    --project=PROJECT_ID
```

#### Windows (cmd.exe)

> [!NOTE]
> **注意：** 請確保您已執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init)，或執行 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)，完成 Google Cloud CLI 的驗證與專案初始化。

```bash
gcloud ai indexes list ^
    --region=LOCATION ^
    --project=PROJECT_ID
```

您應該會收到與下列內容相似的回應：

```
You can poll for the status of the operation for the response
to include "done": true. Use the following example to poll the status.

  $ gcloud ai operations describe 1234567890123456789 --project=my-test-project --region=us-central1
```

請參閱 [gcloud ai operations](https://docs.cloud.google.com/sdk/gcloud/reference/ai/operations/describe.md.txt)，進一步瞭解
`describe` 指令。

### REST


在使用任何請求資料之前，
請進行下列替換：

- <var translate="no">INDEX_NAME</var>：索引的顯示名稱。
- <var translate="no">LOCATION</var>：您使用 Agent Platform 的區域。
- <var translate="no">PROJECT_ID</var>：您的 Google Cloud [專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifying_projects)。
- <var translate="no">PROJECT_NUMBER</var>：您專案自動產生的[專案編號](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)。


HTTP 方法與 URL：

```
GET https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/indexes
```

如要傳送您的請求，請展開下列其中一個選項：

#### curl (Linux、macOS 或 Cloud Shell)

> [!NOTE]
> **注意：** 下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，以您的使用者帳戶登入 `gcloud` CLI，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)，它會自動讓您登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


執行下列指令：

```
curl -X GET \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/indexes"
```

#### PowerShell (Windows)

> [!NOTE]
> **注意：** 下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method GET `
    -Headers $headers `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/indexes" | Select-Object -Expand Content
```

您應該會收到與下列內容相似的 JSON 回應：

```
{
 "indexes": [
   {
     "name": "projects/PROJECT_NUMBER/locations/LOCATION/indexes/INDEX_ID",
     "displayName": "INDEX_NAME",
     "metadataSchemaUri": "gs://google-cloud-aiplatform/schema/matchingengine/metadata/nearest_neighbor_search_1.0.0.yaml",
     "metadata": {
       "config": {
         "dimensions": 100,
         "approximateNeighborsCount": 150,
         "distanceMeasureType": "DOT_PRODUCT_DISTANCE",
         "featureNormType": "NONE",
         "algorithmConfig": {
           "treeAhConfig": {
             "maxLeavesToSearch": 50,
             "leafNodeCount": 10000
           }
         }
       }
     },
     "etag": "AMEw9yNU8YX5IvwuINeBkVv3yNa7VGKk11GBQ8GkfRoVvO7LgRUeOo0qobYWuU9DiEc=",
     "createTime": "2020-11-08T21:56:30.558449Z",
     "updateTime": "2020-11-08T22:39:25.048623Z"
   }
 ]
}
```

### Python

如要瞭解如何安裝或更新 Vertex AI SDK for Python，請參閱 [Install the Vertex AI SDK for Python](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk)。

如要進一步瞭解，請參閱
[Python API reference documentation](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest.md.txt)。

    def vector_search_list_index(
        project: str, location: str
    ) -> List[aiplatform.MatchingEngineIndex]:
        """List vector search indexes.

        Args:
            project (str): Required. Project ID
            location (str): Required. The region name

        Returns:
            List of aiplatform.MatchingEngineIndex
        """
        # Initialize the Vertex AI client
        aiplatform.init(project=project, location=location)

        # List Indexes
        return aiplatform.MatchingEngineIndex.list()

### Java


在試用這個範例之前，請先按照
[使用用戶端程式庫的 Agent Platform 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries)中的 Java 設定說明操作。


如要進一步瞭解，請參閱
[Agent Platform Java API
參考文件](https://docs.cloud.google.com/java/docs/reference/google-cloud-aiplatform/latest/com.google.cloud.aiplatform.v1)。


如要向 Agent Platform 進行驗證，請設定 Application Default Credentials。
如要進一步瞭解，請參閱

[Set up authentication for a local development environment](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt)。

```java

import com.google.cloud.aiplatform.v1.Index;
import com.google.cloud.aiplatform.v1.IndexServiceClient;
import com.google.cloud.aiplatform.v1.IndexServiceClient.ListIndexesPagedResponse;
import com.google.cloud.aiplatform.v1.IndexServiceSettings;
import com.google.cloud.aiplatform.v1.LocationName;

public class ListIndexesSample {

  public static void main(String[] args) throws Exception {
    // TODO(developer): Replace these variables before running the sample.
    String project = "YOUR_PROJECT_ID";
    String location = "YOUR_LOCATION";

    for (Index index : listIndexesSample(project, location).iterateAll()) {
      System.out.println(index.getName());
    }
  }

  public static ListIndexesPagedResponse listIndexesSample(String project, String location)
      throws Exception {
    // Initialize client that will be used to send requests. This client only needs to be created
    // once, and can be reused for multiple requests.
    try (IndexServiceClient indexServiceClient =
        IndexServiceClient.create(
            IndexServiceSettings.newBuilder()
                .setEndpoint(location + "-aiplatform.googleapis.com:443")
                .build())) {
      String parent = LocationName.of(project, location).toString();
      return indexServiceClient.listIndexes(parent);
    }
  }
}
```

### Console

使用這些說明來查看您的索引清單。

1. 在 Google Cloud 主控台的 Agent Platform 區段中，前往 **Deploy and Use** 區段。選取 **Vector Search**

   [Go to
   Vector Search](https://console.cloud.google.com/agent-platform/matching-engine/indexes)
2. 畫面會顯示您使用中的索引清單。

## 調校索引

調校索引需要設定會影響
已部署索引效能的設定參數，尤其是召回率與延遲。這些
參數在您首次建立索引時設定。您可以
[使用暴力索引](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/create-manage-index.md.txt#brute-force-index)來測量召回率。

### 影響效能的設定參數

下列設定參數可在建立索引時設定，
並在使用
Vector Search 時影響召回率、延遲、可用性與成本。本指南適用於大多數情況。不過，請務必
以您的設定進行實驗，確保它們適合您的用途
。

參數定義請參閱 [Index configuration parameters](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/configuring-indexes.md.txt)。

| Parameter | About | Performance impact |
|---|---|---|
| `shardSize` | 控制每部機器上的資料量。選取分片大小時，請估計您的資料集未來會有多大。如果您的資料集大小有上限，請選取適當的分片大小來容納它。如果沒有上限，或您的用途對延遲變異極為敏感，建議選取較大的分片大小。 | 如果您設定較多數量、*較小*的分片，搜尋期間會處理較多候選結果。較多分片可能以下列方式影響效能： - 召回率：提高 - 延遲：可能增加，變異較大 - 可用性：分片中斷影響的資料百分比較小 - 成本：如果使用相同機器類型搭配較多分片，成本可能增加 如果您設定較少數量、*較大*的分片，搜尋期間處理的候選結果較少。較少分片可能以下列方式影響效能： - 召回率：降低 - 延遲：減少，變異較小 - 可用性：分片中斷影響的資料百分比較大 - 成本：如果使用相同機器類型搭配較少分片，成本可能降低 |
| `distanceMeasureType` | 決定用於計算資料點與查詢向量之間距離的演算法。 | 下列 `distanceMeasureType` 設定有助於降低查詢延遲： - `DOT_PRODUCT_DISTANCE` 對降低延遲最佳化得最好 - 餘弦相似度建議使用 `DOT_PRODUCT_DISTANCE` 結合將 `FeatureNormType` 設為 `UNIT_L2_NORM` |
| `leafNodeEmbeddingCount` | 每個葉節點的嵌入數量。依預設，這個數字設為 1000。一般而言，變更 `leafNodeEmbeddingCount` 的值，影響比變更其他參數的值小。 | *增加*每個葉節點的嵌入數量可以降低延遲，但會降低召回品質。它可能以下列方式影響效能： - 召回率：因搜尋目標較不精準而降低 - 延遲：降低，只要在大多數用途中該值不超過 15k - 可用性：無影響 - 成本：可能降低，因為相同 QPS 需要的複本較少 *減少*每個葉節點的嵌入數量可能以下列方式影響效能： - 召回率：可能提高，因為收集到更精準鎖定的葉節點 - 延遲：增加 - 可用性：無影響 - 成本：可能增加，因為相同 QPS 需要的複本較多 |

### 使用暴力索引測量召回率

如要取得精確的最近鄰，請使用採用暴力演算法的索引。
暴力演算法以較高延遲為代價，提供 100% 的召回率。
使用暴力索引測量召回率，通常不是正式環境提供服務的好選擇，但您可能會發現它在離線評估
各種索引選項的召回率時很有用。

如要建立採用暴力演算法的索引，請在索引中繼資料中指定
`brute_force_config`：

```sh
curl -X POST -H "Content-Type: application/json" \
-H "Authorization: Bearer `gcloud auth print-access-token`" \
https://us-central1-aiplatform.googleapis.com/v1/projects/${PROJECT_ID}/locations/us-central1/indexes \
-d '{
    displayName: "'${DISPLAY_NAME}'",
    description: "'${DESCRIPTION}'",
    metadata: {
       contentsDeltaUri: "'${INPUT_DIR}'",
       config: {
          dimensions: 100,
          approximateNeighborsCount: 150,
          distanceMeasureType: "DOT_PRODUCT_DISTANCE",
          featureNormType: "UNIT_L2_NORM",
          algorithmConfig: {
             bruteForceConfig: {}
          }
       },
    },
}'
```

## 刪除索引

> [!NOTE]
> **注意：** 在所有 `index.deployed_indexes` 都取消部署之前，您無法刪除該 `index`。

### gcloud


在使用下方任何指令資料之前，
請進行下列替換：

- <var translate="no">INDEX_ID</var>：索引的 ID。
- <var translate="no">LOCATION</var>：您使用 Agent Platform 的區域。
- <var translate="no">PROJECT_ID</var>：您的 Google Cloud [專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifying_projects)。


執行

下列

指令：

#### Linux、macOS 或 Cloud Shell

> [!NOTE]
> **注意：** 請確保您已執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init)，或執行 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)，完成 Google Cloud CLI 的驗證與專案初始化。

```bash
gcloud ai indexes delete INDEX_ID \
    --region=LOCATION \
    --project=PROJECT_ID
```

#### Windows (PowerShell)

> [!NOTE]
> **注意：** 請確保您已執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init)，或執行 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)，完成 Google Cloud CLI 的驗證與專案初始化。

```bash
gcloud ai indexes delete INDEX_ID `
    --region=LOCATION `
    --project=PROJECT_ID
```

#### Windows (cmd.exe)

> [!NOTE]
> **注意：** 請確保您已執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init)，或執行 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)，完成 Google Cloud CLI 的驗證與專案初始化。

```bash
gcloud ai indexes delete INDEX_ID ^
    --region=LOCATION ^
    --project=PROJECT_ID
```

### REST


在使用任何請求資料之前，
請進行下列替換：

- <var translate="no">INDEX_ID</var>：索引的 ID。
- <var translate="no">LOCATION</var>：您使用 Agent Platform 的區域。
- <var translate="no">PROJECT_ID</var>：您的 Google Cloud [專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifying_projects)。
- <var translate="no">PROJECT_NUMBER</var>：您專案自動產生的[專案編號](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)。


HTTP 方法與 URL：

```
DELETE https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_NUMBER/locations/LOCATION/indexes/INDEX_ID
```

如要傳送您的請求，請展開下列其中一個選項：

#### curl (Linux、macOS 或 Cloud Shell)

> [!NOTE]
> **注意：** 下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，以您的使用者帳戶登入 `gcloud` CLI，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)，它會自動讓您登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


執行下列指令：

```
curl -X DELETE \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_NUMBER/locations/LOCATION/indexes/INDEX_ID"
```

#### PowerShell (Windows)

> [!NOTE]
> **注意：** 下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method DELETE `
    -Headers $headers `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_NUMBER/locations/LOCATION/indexes/INDEX_ID" | Select-Object -Expand Content
```

您應該會收到與下列內容相似的 JSON 回應：

```
{
  "name": "projects/PROJECT_NUMBER/locations/LOCATION/indexes/INDEX_ID/operations/OPERATION_ID",
  "metadata": {
    "@type": "type.googleapis.com/google.cloud.aiplatform.v1.DeleteOperationMetadata",
    "genericMetadata": {
      "createTime": "2022-01-08T02:35:56.364956Z",
      "updateTime": "2022-01-08T02:35:56.364956Z"
    }
  },
  "done": true,
  "response": {
    "@type": "type.googleapis.com/google.protobuf.Empty"
  }
}
```

### Python

如要瞭解如何安裝或更新 Vertex AI SDK for Python，請參閱 [Install the Vertex AI SDK for Python](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk)。

如要進一步瞭解，請參閱
[Python API reference documentation](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest.md.txt)。

    def vector_search_delete_index(
        project: str, location: str, index_name: str
    ) -> None:
        """Delete a vector search index.

        Args:
            project (str): Required. Project ID
            location (str): Required. The region name
            index_name (str): Required. The index to update. A fully-qualified index
              resource name or a index ID.  Example:
              "projects/123/locations/us-central1/indexes/my_index_id" or
              "my_index_id".
        """
        # Initialize the Vertex AI client
        aiplatform.init(project=project, location=location)

        # Create the index instance from an existing index
        index = aiplatform.MatchingEngineIndex(index_name=index_name)

        # Delete the index
        index.delete()

### Java


在試用這個範例之前，請先按照
[使用用戶端程式庫的 Agent Platform 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries)中的 Java 設定說明操作。


如要進一步瞭解，請參閱
[Agent Platform Java API
參考文件](https://docs.cloud.google.com/java/docs/reference/google-cloud-aiplatform/latest/com.google.cloud.aiplatform.v1)。


如要向 Agent Platform 進行驗證，請設定 Application Default Credentials。
如要進一步瞭解，請參閱

[Set up authentication for a local development environment](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt)。

```java

import com.google.cloud.aiplatform.v1.IndexName;
import com.google.cloud.aiplatform.v1.IndexServiceClient;
import com.google.cloud.aiplatform.v1.IndexServiceSettings;
import java.util.concurrent.TimeUnit;

public class DeleteIndexSample {

  public static void main(String[] args) throws Exception {
    // TODO(developer): Replace these variables before running the sample.
    String project = "YOUR_PROJECT_ID";
    String location = "YOUR_LOCATION";
    String indexId = "YOUR_INDEX_ID";

    deleteIndexSample(project, location, indexId);
  }

  public static void deleteIndexSample(String project, String location, String indexId)
      throws Exception {
    // Initialize client that will be used to send requests. This client only needs to be created
    // once, and can be reused for multiple requests.
    try (IndexServiceClient indexServiceClient =
        IndexServiceClient.create(
            IndexServiceSettings.newBuilder()
                .setEndpoint(location + "-aiplatform.googleapis.com:443")
                .build())) {
      String indexName = IndexName.of(project, location, indexId).toString();
      indexServiceClient.deleteIndexAsync(indexName).get(5, TimeUnit.MINUTES);
    }
  }
}
```

### Console


使用這些說明來刪除一個或多個索引。

1. 在 Google Cloud 主控台的 Agent Platform 區段中，前往 **Deploy and Use** 區段。選取 **Vector Search**

   [Go to Vector Search](https://console.cloud.google.com/agent-platform/matching-engine/indexes)
2. 畫面會顯示您使用中的索引清單。
3. 如要刪除索引，請前往與該索引同一列的選項選單，選取 **Delete**。

## 後續步驟

- 瞭解 [Index configuration parameters](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/configuring-indexes.md.txt)
- 瞭解如何[部署與管理公開索引端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/deploy-index-public.md.txt)
- 瞭解如何[在 VPC 網路中部署與管理索引端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/deploy-index-vpc.md.txt)
- 瞭解如何[更新與重建您的索引](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/update-rebuild-index.md.txt)
- 瞭解如何[監控索引](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/monitor.md.txt)
