---
title: "Embeddings 搜尋"
original_title: "Embeddings Search"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/embeddings-search"
lastmod: "2026-11-20T00:25:38+00:00"
---

> [!CAUTION]
>
> Gemini Enterprise Agent Platform Feature Store 的 Optimized 線上供應已淘汰。
> 自 2026 年 5 月 17 日起，將不再加入新功能，只提供重大
> 修補程式。2027 年 2 月 17 日，這項功能將完全
> 停用，API 將不再提供。
>
>
> 如要改善延遲與費用最佳化，請遷移至
> [Bigtable 線上供應](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/online-serving-types.md.txt#bigtable_serving)。
> 如要有效率地儲存及供應 embeddings，請使用專為此打造的
> [Vector Search](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/overview.md.txt)。

<br />

對於為 Optimized 線上供應建立的線上商店執行個體，您可以執行向量相似度搜尋，擷取語意上相似或相關的實體清單，這類實體也稱為近似最近鄰。您可以根據實體 ID 或 embedding 進行搜尋。

視線上商店執行個體設定的端點類型而定，您可以執行下列其中一項操作：

- [使用公開端點搜尋最近鄰比對結果](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/embeddings-search.md.txt#public-endpoint)：
  只有在線上商店設定為透過公開端點進行 Optimized 線上供應時，才選擇這個選項。

- [使用 Private Service Connect 端點搜尋最近鄰比對結果](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/embeddings-search.md.txt#private-endpoint)：
  只有在線上商店設定為透過 Private Service Connect 的專屬供應端點進行 Optimized 線上供應時，才選擇這個選項。

## 開始之前

如要搜尋近似最近鄰，您必須先完成下列事項：

- 設定 BigQuery 資料來源以支援 embeddings，方法是加入
  `embedding` 資料欄。您可以視需要加入篩選和 crowding 資料欄。
  詳情請參閱
  [資料來源準備指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/prepare-data-source.md.txt#guidelines)。

- [為 Optimized 線上供應建立線上商店執行個體](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/create-onlinestore.md.txt#create_fos_optimized)。

- 建立支援 embeddings 的特徵檢視，方法是直接將
  BigQuery 資料來源與其建立關聯。建立特徵檢視時，
  請指定 `embedding` 資料欄。如需瞭解如何建立
  支援 embeddings 的特徵檢視，請參閱
  [為特徵檢視設定向量擷取](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/create-featureview.md.txt#configure-vectorretrieval)。

- 如果您想使用 Private Service Connect
  端點搜尋最近鄰比對結果，請安裝或升級至最新版的 Python SDK。
  執行下列指令：  
  `pip3 install --upgrade --quiet google-cloud-aiplatform`

- 請按照下列指示向 Agent Platform 進行驗證（如果您尚未完成）。


  請選取您打算如何使用本頁範例的分頁：

  ### Python


  如要在本機開發環境中使用本頁的 Python 範例，請安裝並
  初始化 gcloud CLI，然後以您的使用者憑證設定應用程式預設憑證。
  1.
     [安裝](https://docs.cloud.google.com/sdk/docs/install) Google Cloud CLI。

  2. 如果您使用外部身分提供者（IdP），必須先
     [使用聯合身分登入 gcloud CLI](https://docs.cloud.google.com/iam/docs/workforce-log-in-gcloud.md.txt)。

  3.

     如果您使用本機殼層，請為您的使用者帳戶建立本機驗證憑證：

     ```bash
     gcloud auth application-default login
     ```

     如果您使用 Cloud Shell，則不需要執行這個步驟。


     如果系統傳回驗證錯誤，且您使用的是外部身分提供者
     （IdP），請確認您已
     [使用聯合身分登入 gcloud CLI](https://docs.cloud.google.com/iam/docs/workforce-log-in-gcloud.md.txt)。


  詳情請參閱
  [為本機開發環境設定驗證](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/authentication.md.txt#local-development)。

  ### REST


  如要在本機開發環境中使用本頁的 REST API 範例，請使用您提供給 gcloud CLI 的憑證。
  1. [安裝](https://docs.cloud.google.com/sdk/docs/install) Google Cloud CLI。
  2. 如果您使用外部身分提供者（IdP），必須先[使用聯合身分登入 gcloud CLI](https://docs.cloud.google.com/iam/docs/workforce-log-in-gcloud.md.txt)。


  詳情請參閱 Google Cloud 驗證文件中的
  [驗證以使用 REST](https://docs.cloud.google.com/docs/authentication/rest.md.txt)。

  <br />

## 使用公開端點搜尋最近鄰比對結果

如果您已將線上商店執行個體設定為透過公開端點使用 Optimized 線上供應供應特徵值，您必須執行下列操作才能擷取近似最近鄰比對結果：

1. [擷取線上商店的公開端點網域名稱](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/embeddings-search.md.txt#retrieve-publicendpoint)

2. [擷取 embedding 或實體的最近鄰比對結果](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/embeddings-search.md.txt#search-embeddingvalue)

### 擷取線上商店的公開端點網域名稱

當您為 Optimized 線上供應建立線上商店執行個體時，
Vertex AI Feature Store 會為線上商店產生公開
端點網域名稱。在您開始從線上商店的特徵檢視中搜尋最近鄰之前，您
必須先從線上商店詳細資料中擷取公開端點網域名稱。

使用下列範例，擷取線上商店執行個體的詳細資料。

### REST


如要擷取專案中 [`FeatureOnlineStore`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featureOnlineStores.md.txt#resource:-featureOnlineStore) 資源的詳細資料，請使用
[`featureOnlineStores.get`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featureOnlineStores/get.md.txt)
方法傳送 `GET`
請求。


使用任何請求資料之前，請先進行下列替換：

- <var translate="no">LOCATION_ID</var>：線上商店所在的區域，例如 `us-central1`。
- <var translate="no">PROJECT_ID</var>：您的專案 ID。
- <var translate="no">FEATUREONLINESTORE_NAME</var>：線上商店執行個體的名稱。


HTTP 方法和 URL：

```
GET https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME
```

如要傳送請求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) ，以您的使用者帳戶登入 `gcloud` CLI；或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)，它會自動將您登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 查看目前使用中的帳戶。


執行下列指令：

```
curl -X GET \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) ，以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 查看目前使用中的帳戶。


執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method GET `
    -Headers $headers `
    -Uri "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME" | Select-Object -Expand Content
```

您應該會收到類似以下的 JSON 回應：

```
{
  "name": "projects/PROJECT_NUMBER/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME_1",
  "createTime": "2023-09-06T23:25:04.256314Z",
  "updateTime": "2023-09-06T23:25:04.256314Z",
  "etag": "AMEw9yMgoV0bAsYuKwVxz4Y7lOmxV7riNVHg217KaQAKORqvdqGCrQ1DIt8yHgoGXf8=",
  "state": "STABLE",
  "dedicatedServingEndpoint": {
    "publicEndpointDomainName": "PUBLIC_ENDPOINT_DOMAIN_NAME"
  },
  "optimized": {}
}
```

<br />

在下一個步驟中擷取近似最近鄰時，您會需要回應中的 <var translate="no">PUBLIC_ENDPOINT_DOMAIN_NAME</var>。

### 使用公開端點擷取近似最近鄰

擷取線上商店的公開端點網域名稱後，您就可以用它來搜尋 embedding 或實體的近似最近鄰。

#### 擷取 embedding 的近似最近鄰

使用下列範例，在使用公開端點的情況下，透過指定 embedding 搜尋語意相關的實體。

### REST


如要搜尋 embedding 的最近鄰，請使用
[featureViews.searchNearestEntities](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featureOnlineStores.featureViews/searchNearestEntities.md.txt)
方法傳送 `POST` 請求。


使用任何請求資料之前，請先進行下列替換：

- <var translate="no">PUBLIC_ENDPOINT_DOMAIN_NAME</var>：您使用 [`featureOnlineStores.get`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featureOnlineStores/get.md.txt) 方法擷取的線上商店執行個體公開端點網域名稱。
- <var translate="no">PROJECT_ID</var>：您的專案 ID。
- <var translate="no">LOCATION_ID</var>：線上商店執行個體所在的區域，例如 `us-central1`。
- <var translate="no">FEATUREONLINESTORE_NAME</var>：包含您要搜尋近似最近鄰比對結果的特徵檢視的線上商店執行個體名稱。
- <var translate="no">FEATUREVIEW_NAME</var>：您要搜尋近似最近鄰比對結果的特徵檢視名稱。
- <var translate="no">EMBEDDING</var>：您要擷取近似最近鄰比對結果的 embedding。embedding 以 `double` 值的陣列表示。
- <var translate="no">RETURN_FULL_ENTITY</var>：選用。指定是否要在回應中納入或排除實體的特徵。如要在回應中連同實體一併納入特徵，請輸入 `true`。預設值為 `false`。
- <var translate="no">NEIGHBOR_COUNT</var>：您要擷取的近似最近鄰數量。


HTTP 方法和 URL：

```
POST https://PUBLIC_ENDPOINT_DOMAIN_NAME/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/featureViews/FEATUREVIEW_NAME:searchNearestEntities
```


請求 JSON 主體：

```
{
  "query": {
    "embedding": {
      "value": EMBEDDING
    },
    "neighbor_count": NEIGHBOR_COUNT
  },
  "return_full_entity": RETURN_FULL_ENTITY
}
```

如要傳送請求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) ，以您的使用者帳戶登入 `gcloud` CLI；或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)，它會自動將您登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 查看目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，然後執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://PUBLIC_ENDPOINT_DOMAIN_NAME/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/featureViews/FEATUREVIEW_NAME:searchNearestEntities"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) ，以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 查看目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，然後執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://PUBLIC_ENDPOINT_DOMAIN_NAME/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/featureViews/FEATUREVIEW_NAME:searchNearestEntities" | Select-Object -Expand Content
```

您應該會收到類似以下的 JSON 回應：

```
{
  "nearestNeighbors": {
    "neighbors": [
    {
      "entityId": "305281",
      "distance": -41.115459442138672
    },
    {
      "entityId": "80280",
      "distance": -38.703567504882812
    },
    {
      "entityId": "80280",
      "distance":-38.703567504882812
    },
    {
      "entityId": "903779",
      "distance": -38.214759826660156
    },
    {
      "entityId": "1008145",
      "distance": -36.271354675292969
    },
    {
      "entityId": "606431",
      "distance": -34.791431427001953
    } ]
  }
}
```

<br />

#### 擷取實體的近似最近鄰

使用下列範例，在使用公開端點的情況下，透過指定實體 ID 搜尋語意相關的實體。

### REST


如要搜尋實體 ID 的最近鄰，請使用
[featureViews.searchNearestEntities](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featureOnlineStores.featureViews/searchNearestEntities.md.txt)
方法傳送 `POST` 請求。


使用任何請求資料之前，請先進行下列替換：

- <var translate="no">PUBLIC_ENDPOINT_DOMAIN_NAME</var>：您使用 [`featureOnlineStores.get`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featureOnlineStores/get.md.txt) 方法擷取的線上商店執行個體公開端點網域名稱。
- <var translate="no">PROJECT_ID</var>：您的專案 ID。
- <var translate="no">LOCATION_ID</var>：線上商店執行個體所在的區域，例如 `us-central1`。
- <var translate="no">FEATUREONLINESTORE_NAME</var>：包含您要搜尋近似最近鄰比對結果的特徵檢視的線上商店執行個體名稱。
- <var translate="no">FEATUREVIEW_NAME</var>：您要搜尋近似最近鄰比對結果的特徵檢視名稱。
- <var translate="no">ENTITY_ID</var>：您要擷取近似最近鄰比對結果的實體的實體 ID。
- <var translate="no">RETURN_FULL_ENTITY</var>：選用。指定是否要在回應中納入或排除實體的特徵。如要在回應中連同實體一併納入特徵，請輸入 `true`。預設值為 `false`。
- <var translate="no">NEIGHBOR_COUNT</var>：您要擷取的近似最近鄰數量。


HTTP 方法和 URL：

```
POST https://PUBLIC_ENDPOINT_DOMAIN_NAME/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/featureViews/FEATUREVIEW_NAME:searchNearestEntities
```


請求 JSON 主體：

```
{
  "query": {
    "entity_id": ENTITY_ID,
    "neighbor_count": NEIGHBOR_COUNT
  },
  "return_full_entity": RETURN_FULL_ENTITY
}
```

如要傳送請求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) ，以您的使用者帳戶登入 `gcloud` CLI；或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)，它會自動將您登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 查看目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，然後執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://PUBLIC_ENDPOINT_DOMAIN_NAME/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/featureViews/FEATUREVIEW_NAME:searchNearestEntities"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) ，以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 查看目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，然後執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://PUBLIC_ENDPOINT_DOMAIN_NAME/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/featureViews/FEATUREVIEW_NAME:searchNearestEntities" | Select-Object -Expand Content
```

您應該會收到類似以下的 JSON 回應：

```
{
  "nearestNeighbors": {
    "neighbors": [
    {
      "entityId": "305281",
      "distance": -41.115459442138672
    },
    {
      "entityId": "80280",
      "distance": -38.703567504882812
    },
    {
      "entityId": "80280",
      "distance":-38.703567504882812
    },
    {
      "entityId": "903779",
      "distance": -38.214759826660156
    },
    {
      "entityId": "1008145",
      "distance": -36.271354675292969
    },
    {
      "entityId": "606431",
      "distance": -34.791431427001953
    } ]
  }
}
```

<br />

## 使用 Private Service Connect 端點搜尋最近鄰比對結果

如果您已將線上商店執行個體設定為透過 Private Service Connect
端點使用 Optimized 線上供應供應特徵值，則必須執行下列操作才能擷取近似最近
鄰比對結果：

1. [擷取線上商店的服務附件字串。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/embeddings-search.md.txt#private-serviceattachmentstring)

2. [為 Private Service Connect 在您的網路設定中加入端點。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/embeddings-search.md.txt#private-addendpoint)

3. [透過 gRPC 連線至 Private Service Connect 端點。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/embeddings-search.md.txt#private-connect)

4. [擷取 embedding 或實體的最近鄰比對結果](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/embeddings-search.md.txt#private-search-embeddingvalue)

### 擷取線上商店的服務附件字串

當您以 Private Service Connect 端點為 Optimized 線上供應建立線上商店執行個體時，Vertex AI Feature Store
會產生服務附件字串。您可以從線上商店詳細資料中擷取服務附件
字串，並使用這個字串設定
Private Service Connect 端點。

使用下列範例，擷取線上商店執行個體的詳細資料。

### REST


如要擷取專案中 [`FeatureOnlineStore`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featureOnlineStores.md.txt#resource:-featureOnlineStore) 資源的詳細資料，請使用
[`featureOnlineStores.get`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featureOnlineStores/get.md.txt)
方法傳送 `GET`
請求。


使用任何請求資料之前，請先進行下列替換：

- <var translate="no">LOCATION_ID</var>：線上商店所在的區域，例如 `us-central1`。
- <var translate="no">PROJECT_ID</var>：您的專案 ID。
- <var translate="no">FEATUREONLINESTORE_NAME</var>：線上商店執行個體的名稱。


HTTP 方法和 URL：

```
GET https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME
```

如要傳送請求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) ，以您的使用者帳戶登入 `gcloud` CLI；或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)，它會自動將您登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 查看目前使用中的帳戶。


執行下列指令：

```
curl -X GET \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) ，以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 查看目前使用中的帳戶。


執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method GET `
    -Headers $headers `
    -Uri "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME" | Select-Object -Expand Content
```

您應該會收到類似以下的 JSON 回應：

```
{
  "name": "projects/PROJECT_NUMBER/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME_1",
  "createTime": "2023-09-06T23:25:04.256314Z",
  "updateTime": "2023-09-06T23:25:04.256314Z",
  "etag": "AMEw9yMgoV0bAsYuKwVxz4Y7lOmxV7riNVHg217KaQAKORqvdqGCrQ1DIt8yHgoGXf8=",
  "state": "STABLE",
  "dedicatedServingEndpoint": {
    "privateServiceConnectConfig": {
      "enablePrivateServiceConnect": "true",
      "projectAllowlist": [
        "PROJECT_NAME"
      ]
    },
    serviceAttachment: "SERVICE_ATTACHMENT_STRING"
  },
  "optimized": {}
}
```

<br />

在下一個步驟中擷取特徵值時，您會需要回應中的 <var translate="no">SERVICE_ATTACHMENT_STRING</var>。

### 為 Private Service Connect 加入端點

如要將 Optimized 線上供應的 Private Service Connect 端點加入您的網路
設定，請執行下列步驟：

1. 在 Google Cloud 主控台中，選取包含線上商店
   執行個體的專案。

2. [建立 Private Service Connect 端點](https://docs.cloud.google.com/vpc/docs/configure-private-service-connect-services.md.txt#create-endpoint)
   ，並將 <var translate="no">SERVICE_ATTACHMENT_STRING</var> 指定為 **Target service**。

建立端點後，它會出現在 **Private Service Connect** 頁面的 **Connected endpoints** 分頁中。端點的 IP 位址會出現在
**IP addresses** 資料欄中。

[前往 Connected endpoints 分頁](https://console.cloud.google.com/net-services/psc)

在下一個步驟中透過 gRPC 將線上商店執行個體連線至 Private Service Connect 端點時，您會需要使用這個 IP 位址。

### 透過 gRPC 連線至 Private Service Connect 端點

> [!NOTE]
> **注意：** 如要完成這個步驟，您必須按照[開始之前](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/embeddings-search.md.txt#before-you-begin)一節所述，安裝或升級至最新版的 Python SDK。

使用下列程式碼範例，透過 gRPC 連線至為您的線上商店建立的 Private Service Connect 端點。

### Python

```python
from google.cloud.aiplatform_v1 import FeatureOnlineStoreServiceClient
from google.cloud.aiplatform_v1.services.feature_online_store_service.transports.grpc import FeatureOnlineStoreServiceGrpcTransport
import grpc

data_client = FeatureOnlineStoreServiceClient(
  transport = FeatureOnlineStoreServiceGrpcTransport(
    # Add the IP address of the Endpoint you just created.
    channel = grpc.insecure_channel("ENDPOINT_IP:10002")
  )
)
```

請替換下列內容：

- <var translate="no">ENDPOINT_IP</var>：**Private Service Connect** 頁面上 **IP addresses** 資料欄中端點的 IP 位址。

### 使用 Private Service Connect 端點擷取近似最近鄰

透過 gRPC 連線至 Private Service Connect 端點
後，您就可以搜尋 embedding 或
實體的近似最近鄰。

#### 擷取 embedding 的近似最近鄰

使用下列範例，在使用私人端點的情況下，透過指定 embedding 搜尋語意相關的實體。

### Python

```python
data_client.search_nearest_entities(
  request=feature_online_store_service_pb2.SearchNearestEntitiesRequest(
      feature_view=f"projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/featureViews/FEATUREVIEW_NAME",
      query=feature_online_store_service_pb2.NearestNeighborQuery(
          embedding = "EMBEDDING",
          neighbor_count = NEIGHBOR_COUNT,
      ),
      return_full_entity=RETURN_FULL_ENTITY
  ))
```

請替換下列內容：

- <var translate="no">LOCATION_ID</var>：線上商店所在的區域，例如 `us-central1`。

- <var translate="no">PROJECT_ID</var>：您的專案 ID。

- <var translate="no">FEATUREONLINESTORE_NAME</var>：包含
  該特徵檢視的線上商店名稱。

- <var translate="no">FEATUREVIEW_NAME</var>：您要
  搜尋近似最近鄰比對結果的特徵檢視名稱。

- <var translate="no">EMBEDDING</var>：您要擷取近似
  最近鄰比對結果的 embedding。embedding 以 `double` 值的陣列表示。

- <var translate="no">FORMAT</var>：選用。您要用來擷取特徵
  值的格式。支援的格式包括 JSON 鍵值對和 proto `Struct`
  格式。請注意，proto `Struct` 格式不支援 bytes 特徵
  值類型。如果您想擷取格式為 bytes 的特徵值，請使用
  JSON 做為回應格式。

- <var translate="no">RETURN_FULL_ENTITY</var>：選用。指定是否要納入
  或排除回應中實體的特徵。如要在
  回應中連同實體一併納入特徵，請輸入 `true`。預設
  值為 `false`。

- <var translate="no">NEIGHBOR_COUNT</var>：您要擷取的近似最近鄰
  數量。

#### 擷取實體的近似最近鄰

使用下列範例，在使用私人端點的情況下，透過指定實體 ID 搜尋語意相關的實體。

### Python

````python
data_client.search_nearest_entities(
  request=feature_online_store_service_pb2.SearchNearestEntitiesRequest(
      feature_view=f"projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/featureViews/FEATUREVIEW_NAME",
      query=feature_online_store_service_pb2.NearestNeighborQuery(
          entity_id = "ENTITY_ID",
          neighbor_count = NEIGHBOR_COUNT,
      ),
      return_full_entity=RETURN_FULL_ENTITY
  ))
 ```
````

請替換下列內容：

- <var translate="no">LOCATION_ID</var>：線上商店所在的區域，例如 `us-central1`。

- <var translate="no">PROJECT_ID</var>：您的專案 ID。

- <var translate="no">FEATUREONLINESTORE_NAME</var>：包含
  該特徵檢視的線上商店名稱。

- <var translate="no">FEATUREVIEW_NAME</var>：您要
  搜尋近似最近鄰比對結果的特徵檢視名稱。

- <var translate="no">ENTITY_ID</var>：您要擷取
  近似最近鄰比對結果的實體的實體 ID。

- <var translate="no">FORMAT</var>：選用。您要用來擷取特徵
  值的格式。支援的格式包括 JSON 鍵值對和 proto `Struct`
  格式。請注意，proto `Struct` 格式不支援 bytes 特徵
  值類型。如果您想擷取格式為 bytes 的特徵值，請使用
  JSON 做為回應格式。

- <var translate="no">RETURN_FULL_ENTITY</var>：選用。指定是否要納入
  或排除回應中實體的特徵。如要在
  回應中連同實體一併納入特徵，請輸入 `true`。預設
  值為 `false`。

- <var translate="no">NEIGHBOR_COUNT</var>：您要擷取的近似最近鄰
  數量。

> [!NOTE]
> **注意：** 如果您在同步失敗後遇到供應錯誤，請聯絡[支援](https://cloud.google.com/support-hub)。
