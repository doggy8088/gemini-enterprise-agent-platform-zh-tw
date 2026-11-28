---
title: "快速入門"
original_title: "Quickstart"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/quickstart"
lastmod: "2026-11-20T00:24:58+00:00"
---

> [!NOTE]
> 若要查看開始使用 Vector Search 的範例，
> 請在下列其中一個環境中執行「Get started with Vector Search」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)在 Colab 中開啟](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/embeddings/vector-search-quickstart.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)在 Colab Enterprise 中開啟](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fembeddings%2Fvector-search-quickstart.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)在
> Agent Platform Workbench 中開啟](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/generative-ai/main/embeddings/vector-search-quickstart.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)在 GitHub 上查看](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/embeddings/vector-search-quickstart.ipynb)

在 Gemini Enterprise Agent Platform Vector Search 快速入門中，您將瞭解如何從
一家虛構電子商務服飾網站的範例資料集建立索引。為了
本快速入門的目的，嵌入已經建立完成。本
快速入門旨在讓您在 30 分鐘內開始建立並部署
索引。

## 必要條件

本教學課程需要一個已連結帳單
帳戶的 Google Cloud 專案。若要建立新專案，請參閱[設定專案與開發
環境](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/cloud-environment)。
您需要建立專案並設定帳單帳戶。

### 選擇執行階段環境

本教學課程可以在 Colab 或 Gemini Enterprise Agent Platform Workbench 上執行。

- **Colab**：在 [Colab](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/embeddings/vector-search-quickstart.ipynb) 中開啟本教學課程
- **Gemini Enterprise Agent Platform Workbench**：在 [Gemini Enterprise Agent Platform Workbench](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/generative-ai/main/embeddings/vector-search-quickstart.ipynb) 中開啟本教學課程。如果這是您第一次在 Google Cloud 專案中使用 Gemini Enterprise Agent Platform Workbench，請前往 Google Cloud 控制台的 Gemini Enterprise Agent Platform Workbench 區段，按一下**啟用**以啟用 Notebooks API。

若要在 GitHub 上查看此筆記本，請參閱 [GitHub](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/embeddings/vector-search-quickstart.ipynb)。

### 完成本快速入門的費用

完成本教學課程大約需要幾美元。本教學課程所用 Google Cloud 服務的定價
可在下列頁面查看：

- [Gemini Enterprise Agent Platform Vector Search](https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing#vector-search)
- [Cloud Storage](https://cloud.google.com/storage/pricing)
- [Gemini Enterprise Agent Platform Workbench](https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing#notebooks)

您也可以使用[定價計算工具](https://cloud.google.com/gemini-enterprise-agent-platform/generative-ai/pricing)
，根據您的預估用量產生費用估算。

> [!IMPORTANT]
> **重要：** 教學課程結束後請刪除您的物件。完成本教學課程後，請務必刪除所有索引、索引端點、Cloud Storage 值區，以及 Gemini Enterprise Agent Platform Workbench 執行個體（若有使用）。如果不刪除這些物件，這些殘留資產可能產生意料之外的費用。

## 設定

在開始使用 Gemini Enterprise Agent Platform 之前，您需要設定下列事項：

- [安裝 Agent Platform SDK for Python](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/quickstart.md.txt#install-sdk)
- [設定環境變數](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/quickstart.md.txt#variables)
- [驗證（僅限 Colab）](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/quickstart.md.txt#authentication)
- [設定 IAM 權限](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/quickstart.md.txt#permissions)
- [啟用 API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/quickstart.md.txt#enable-apis)

### 安裝 Agent Platform SDK for Python

Gemini Enterprise Agent Platform 與 Cloud Storage API 可以透過多種方式存取，
包括 REST API 與 Agent Platform SDK for Python。在本教學課程中，使用的是 Agent Platform SDK for Python。

```python
!pip install --upgrade --user google-cloud-aiplatform>=1.29.0 google-cloud-storage
```

若要在此 Jupyter 執行階段中使用新安裝的套件，您需要重新啟動
執行階段，如下列程式碼片段所示。

```python
# Restart kernel after installs so that your environment can access the new packages
import IPython

app = IPython.Application.instance()
app.kernel.do_shutdown(True)
```

### 環境變數

設定環境變數。如果系統要求，請將 `your-project-id`
換成您的專案 ID 並執行儲存格。

```python
# get project ID
PROJECT_ID = ! gcloud config get-value project
PROJECT_ID = PROJECT_ID[0]
LOCATION = "us-central1"
if PROJECT_ID == "(unset)":
    print(f"Please set the project ID manually below")
```

```python
# define project information
if PROJECT_ID == "(unset)":
  PROJECT_ID = "[your-project-id]"

# generate a unique id for this session
from datetime import datetime
UID = datetime.now().strftime("%m%d%H%M")
```

#### 驗證（僅限 Colab）

如果您是在 Colab 上執行此筆記本，您需要執行下列
儲存格進行驗證。如果您使用
Gemini Enterprise Agent Platform Workbench，則不需要此步驟，因為它已預先驗證。

```python
import sys

# if it's Colab runtime, authenticate the user with Google Cloud
if 'google.colab' in sys.modules:
    from google.colab import auth
    auth.authenticate_user()
```

### 設定 IAM 權限

您需要為預設服務帳戶新增存取權限，才能使用
這些服務。

1. 前往 Google Cloud 控制台的 IAM 頁面。
2. 找到預設運算服務帳戶的主體。它看起來應該像這樣：`compute@developer.gserviceaccount.com`
3. 按一下編輯按鈕，授予預設運算服務帳戶下列角色：Agent Platform User、Storage Admin 與 Service Usage Admin。

### 啟用 API

執行下列指令，為此 Google Cloud 專案啟用 Compute Engine、Gemini Enterprise Agent Platform
與 Cloud Storage 的 API。

```bash
! gcloud services enable compute.googleapis.com aiplatform.googleapis.com storage.googleapis.com --project {PROJECT_ID}
```

## 準備範例資料

在本教學課程中，我們使用 [TheLook 資料集](https://console.cloud.google.com/marketplace/product/bigquery-public-data/thelook-ecommerce)，其中有一個 products 資料表，包含約
5,000 列來自一家虛構電子商務服飾網站的合成產品資料。

![範例資料集](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/build/vector-search/images/products-table.png)

我們已從此資料表準備了 `product-embs.json` 檔案。

![範例產品嵌入](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/build/vector-search/images/product-embs-json.png)

此檔案為 JSONL 格式，每一列都有產品 ID 的 ID、產品名稱的 name，
以及產品名稱在 768 個維度上的 embedding，該嵌入先前已使用 Gemini Enterprise Agent Platform 文字嵌入產生。

文字嵌入代表服飾產品名稱的意涵。在
本教學課程中，我們使用 Vector Search 對
項目進行語意搜尋。此範例程式碼可作為其他快速推薦
系統的基礎，讓您能快速找到「與此產品相似的其他產品」。

若要進一步瞭解如何從 BigQuery 資料表上的資料建立嵌入
並將其儲存在 JSON 檔案中，請參閱 [Getting Started with Text Embeddings + Gemini Enterprise Agent Platform Vector Search](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/embeddings/intro-textemb-vectorsearch.ipynb)。

### 在 Cloud Storage 上準備資料

若要使用 Gemini Enterprise Agent Platform 建立索引，請將嵌入檔案
放在 Cloud Storage 值區中。下列程式碼完成兩項工作：

1. 建立 Cloud Storage 值區。
2. 將範例檔案複製到您的 Cloud Storage 值區。

```python
BUCKET_URI = f"gs://{PROJECT_ID}-vs-quickstart-{UID}"
```

```python
! gcloud storage buckets create $BUCKET_URI --location=$LOCATION --project=$PROJECT_ID
! gcloud storage cp "gs://github-repo/data/vs-quickstart/product-embs.json" $BUCKET_URI
```

若要使用 Vector Search 執行查詢，您也需要將
嵌入檔案複製到本機目錄：

```python
! gcloud storage cp "gs://github-repo/data/vs-quickstart/product-embs.json" . # for query tests
```

## 建構並部署 Vector Search 索引

瞭解如何建立索引、建立索引端點，然後將您的
索引部署到端點。

### 建立索引

現在是將嵌入載入 Vector Search 的時候了。
這些 API 可在 SDK 的 `aiplatform` 套件下使用。

```python
# init the aiplatform package
from google.cloud import aiplatform
aiplatform.init(project=PROJECT_ID, location=LOCATION)
```

使用其 `create_tree_ah_index` 函式建立 [MatchingEngineIndex](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.MatchingEngineIndex.md.txt)（Matching Engine 是 Vector Search 的舊稱）。

```python
# create Index
my_index = aiplatform.MatchingEngineIndex.create_tree_ah_index(
    display_name = f"vs-quickstart-index-{UID}",
    contents_delta_uri = BUCKET_URI,
    dimensions = 768,
    approximate_neighbors_count = 100,
)
```

`MatchingEngineIndex.create_tree_ah_index()` 方法會建構索引。
如果資料集較小，這需要不到 10 分鐘，否則大約需要 60
分鐘或更久，取決於資料集的大小。您可以在 Vector Search Google Cloud 控制台上查看索引建立的狀態

[查看索引](https://console.cloud.google.com/agent-platform/matching-engine/indexes)

<br />

建立索引的參數：

- `contents_delta_uri`：您存放嵌入 JSON 檔案的 Cloud Storage 目錄 URI
- `dimensions`：每個嵌入的維度大小。在此例中為 768，因為您使用的是文字嵌入 API 的嵌入。
- `approximate_neighbors_count`：在一般情況下您想擷取多少個相似項目

若要進一步瞭解如何建立索引與可用參數，請參閱
[建立及管理您的索引](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/create-manage-index.md.txt)

### 建立索引端點並部署索引

若要使用索引，您需要建立索引端點。它就像一個伺服器
執行個體，接受您索引的查詢請求。

```python
## create `IndexEndpoint`
my_index_endpoint = aiplatform.MatchingEngineIndexEndpoint.create(
    display_name = f"vs-quickstart-index-endpoint-{UID}",
    public_endpoint_enabled = True
)
```

有了索引端點後，指定唯一的已部署索引
ID 來部署索引。

```python
DEPLOYED_INDEX_ID = f"vs_quickstart_deployed_{UID}"
```

```python
# deploy the Index to the Index Endpoint
my_index_endpoint.deploy_index(
    index = my_index, deployed_index_id = DEPLOYED_INDEX_ID
)
```

如果是第一次將此索引部署到索引端點，可能需要
約 30 分鐘才能自動建構並啟動後端。若要查看
索引部署的狀態，請在 Google Cloud 控制台的 Agent Platform 區段中，前往 **Deploy and Use** 區段。選取 **Indexes**。

[查看
索引](https://console.cloud.google.com/agent-platform/matching-engine/indexes)

<br />

## 使用 Vector Search 執行查詢

在下列程式碼中，它會為指定的產品名稱找到嵌入，
並使用 Vector Search 找到相似的產品名稱。

### 取得用於執行查詢的嵌入

首先，載入嵌入 JSON 檔案，建立產品名稱與嵌入的 `dict`。

```python
import json

# build dicts for product names and embs
product_names = {}
product_embs = {}
with open('product-embs.json') as f:
    for l in f.readlines():
        p = json.loads(l)
        id = p['id']
        product_names[id] = p['name']
        product_embs[id] = p['embedding']
```

有了 `product_embs` 字典，您可以指定產品 ID 來取得其嵌入。

```python
 # Get the embedding for ID 6523 "cloudveil women's excursion short"
 # You can also try with other IDs such as 12711, 18090, 19536 and 11863
query_emb = product_embs['6523']
```

### 執行查詢

將嵌入傳入 `Endpoint.find_neighbors()` 方法，以找到相似的產品名稱。

```python
# run query
response = my_index_endpoint.find_neighbors(
    deployed_index_id = DEPLOYED_INDEX_ID,
    queries = [query_emb],
    num_neighbors = 10
)

# show the results
for idx, neighbor in enumerate(response[0]):
    print(f"{neighbor.distance:.2f} {product_names[neighbor.id]}")
```

即使您的索引上有數十億個項目，`find_neighbors()` 方法也只需要幾毫秒就能擷取相似項目，這要歸功於
[ScaNN 演算法](https://blog.research.google/2020/07/announcing-scann-efficient-vector.html)。
Vector Search 也支援自動調度資源，可根據工作負載的需求自動調整
節點數量。

## 清理

如果您使用的是自己的 Cloud 專案，而非 Qwiklabs 上的臨時專案，
請務必在完成本教學課程後刪除所有索引、索引端點與 Cloud Storage
值區。否則，殘留的資源可能讓您產生
意料之外的費用。

如果您使用了 Workbench，您可能也需要從控制台刪除筆記本。

```python

# wait for a confirmation
input("Press Enter to delete Index Endpoint, Index and Cloud Storage bucket:")

# delete Index Endpoint
my_index_endpoint.undeploy_all()
my_index_endpoint.delete(force = True)

# delete Index
my_index.delete()

# delete Cloud Storage bucket
! gcloud storage rm {BUCKET_URI} --recursive
```

## 公用程式

建立或部署索引可能需要一些時間，在這段期間您可能
與 Colab 執行階段中斷連線。如果中斷連線，與其
重新建立或部署新索引，不如查看 Vector Search
Google Cloud 控制台，並使用現有的索引繼續。

### 取得現有索引

若要取得已存在的索引物件，請將下列 `your-index-id`
換成索引 ID 並執行儲存格。您可以透過查看
Vector Search Google Cloud 控制台取得索引 ID。在 Google Cloud 控制台的 Agent Platform 區段
中，前往
**Deploy and Use** 區段。選取 **Indexes**。

[查看
索引](https://console.cloud.google.com/agent-platform/matching-engine/indexes)

<br />

```python
my_index_id = "[your-index-id]"
my_index = aiplatform.MatchingEngineIndex(my_index_id)
```

### 取得現有索引端點

若要取得已存在的索引端點物件，請將下列
`your-index-endpoint-id` 換成索引端點 ID 並執行儲存格。
您可以透過查看 Vector Search Google Cloud 控制台取得索引端點。
在 Google Cloud 控制台的 Agent Platform 區段中，前往
**Deploy and Use** 區段。選取 **Index Endpoints**。

[查看
Index Endpoints](https://console.cloud.google.com/agent-platform/matching-engine/index-endpoints)

<br />

```python
my_index_endpoint_id = "[your-index-endpoint-id]"
my_index_endpoint = aiplatform.MatchingEngineIndexEndpoint(my_index_endpoint_id)
```
