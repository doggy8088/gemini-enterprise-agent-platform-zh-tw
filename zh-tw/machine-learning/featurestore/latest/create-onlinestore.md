---
title: "建立線上商店"
original_title: "Create Onlinestore"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/create-onlinestore"
lastmod: "2026-11-20T00:25:30+00:00"
---

如要設定線上供應，您需要先為
Bigtable 線上供應或 Optimized 線上供應
（[已淘汰](https://docs.cloud.google.com/vertex-ai/docs/deprecations.md.txt)）建立線上商店執行個體。

請注意，在建立線上商店時選擇 Bigtable 線上供應或 Optimized 線上供應之後，
您無法變更線上供應的類型。不過，您可以變更
為 Optimized 線上供應建立的線上商店執行個體的供應端點設定。

建立線上商店之後，您可以[加入特徵檢視](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/create-featureview.md.txt)，
並將這些特徵檢視與 BigQuery 中的特徵資料來源建立關聯。

您可以在建立線上商店執行個體時指定
[客戶管理的加密金鑰（CMEK）](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/cmek.md.txt)，
為線上商店執行個體加密。
只有 Bigtable 線上供應支援使用 CMEK 加密。
如要進一步瞭解使用 CMEK 的好處，並瞭解
CMEK 是否適合您的線上商店，請參閱 [CMEK 的好處](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/cmek.md.txt#benefits)。

使用 CMEK 可能會產生額外的使用費用，視
所使用的金鑰類型而定。定價詳情請參閱
[Cloud Key Management Service 定價](https://cloud.google.com/kms/pricing)。

## 開始之前


to
Gemini Enterprise Agent Platform, unless you've done so already.

請選取您打算如何使用本頁範例的分頁：

### Console


當您使用 Google Cloud 主控台存取 Google Cloud 服務和
API 時，不需要設定驗證。

### Python


如要在本機開發環境中使用本頁的 Python 範例，請安裝並
初始化 gcloud CLI，然後以您的使用者憑證設定應用程式預設憑證。

1.
   [安裝](https://docs.cloud.google.com/sdk/docs/install) Google Cloud CLI。

2. 如果您使用外部身分提供者（IdP），必須先
   [使用聯合身分登入 gcloud CLI](https://docs.cloud.google.com/iam/docs/workforce-log-in-gcloud.md.txt)。

3.

   如果您使用本機殼層，請為您的使用者
   帳戶建立本機驗證憑證：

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

## 為 Bigtable 線上供應建立線上商店

使用 Bigtable 線上供應時，您可以選擇使用 [CMEK](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/cmek.md.txt) 為線上商店加密。

### 建立不使用 CMEK 的 Bigtable 線上供應線上商店

如要為具備自動調度資源功能的
Bigtable 線上供應建立線上商店執行個體，且不指定 CMEK，請使用
Google Cloud 主控台或 REST API。

> [!NOTE]
> **注意：** Bigtable 線上供應不支援 embeddings。如果您想供應 embeddings，請改用 [Vector Search](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/overview.md.txt)。

### Console

請按照下列指示，使用 Google Cloud 主控台為 Bigtable 線上供應建立線上商店。

1. 在 Google Cloud 主控台的 Agent Platform 區段中，前往
   **Feature Store** 頁面。

   [前往 Feature Store 頁面](https://console.cloud.google.com/agent-platform/feature-store)
2. 按一下 **Online store**，前往 **Online store** 區段。

3. 按一下 **Create**，開啟 **Create Online Store** 頁面。

4. 為線上商店指定名稱。

5. 選用：如要加入標籤，請按一下 **Add label**，並指定標籤名稱和值。您可以為線上商店加入多個標籤。

6. 在 **Choose a storage solution for your online store** 欄位中，按一下 **Bigtable**。

7. 視需要修改 **Minimum node count**、**Maximum node count** 和 **CPU utilization target**。

8. 按一下 **Create**。

### Python

如要瞭解如何安裝或更新 Vertex AI SDK for Python，請參閱[安裝 Vertex AI SDK for Python](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk)。

詳情請參閱
[Python API 參考文件](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest.md.txt)。


    from google.cloud import aiplatform
    from vertexai.resources.preview import feature_store


    def create_bigtable_feature_online_store_sample(
        project: str,
        location: str,
        feature_online_store_id: str,
    ):
        aiplatform.init(project=project, location=location)
        fos = feature_store.FeatureOnlineStore.create_bigtable_store(
            feature_online_store_id
        )
        return fos

- `project`：您的專案 ID。
- `location`：線上商店所在的區域，例如 `us-central1`。
- `feature_online_store_id`：新的 `FeatureOnlineStore` 執行個體名稱。

### REST


如要建立 [`FeatureOnlineStore`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featureOnlineStores.md.txt#resource:-featureOnlineStore) 資源，請使用
[featureOnlineStores.create](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featureOnlineStores/create.md.txt)
方法傳送 `POST` 請求。


使用任何請求資料之前，請先進行下列替換：

- <var translate="no">LOCATION_ID</var>：您要建立線上商店的區域，例如 `us-central1`。
- <var translate="no">PROJECT_ID</var>：您的專案 ID。
- <var translate="no">FEATUREONLINESTORE_NAME</var>：新的線上商店執行個體名稱。
- <var translate="no">BOOLEAN</var>：選用：如要建立支援 embedding 管理功能的線上商店，請輸入 `true`。預設值為 `false`。


HTTP 方法和網址：

```
POST https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores?feature_online_store_id=FEATUREONLINESTORE_NAME
```


請求 JSON 主體：

```
{
  "bigtable": {
    "auto_scaling": {
      "min_node_count": 1,
      "max_node_count": 3,
      "cpu_utilization_target": 50
    }
  }
}
```

如要傳送請求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) ，以您的使用者帳戶登入 `gcloud` CLI；或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)，它會自動將您登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 查看目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，
然後執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores?feature_online_store_id=FEATUREONLINESTORE_NAME"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) ，以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 查看目前使用中的帳戶。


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
    -Uri "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores?feature_online_store_id=FEATUREONLINESTORE_NAME" | Select-Object -Expand Content
```

您應該會收到類似以下的 JSON 回應：

```
{
  "name": "projects/PROJECT_NUMBER/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/operations/OPERATION_ID",
  "metadata": {
    "@type": "type.googleapis.com/google.cloud.aiplatform.v1.CreateFeatureOnlineStoreOperationMetadata",
    "genericMetadata": {
      "createTime": "2023-09-18T17:49:23.847496Z",
      "updateTime": "2023-09-18T17:49:23.847496Z"
    }
  }
}
```

<br />

### 建立使用 CMEK 的線上商店

請按照下列步驟，為
Bigtable 線上供應建立以 CMEK 加密的線上商店執行個體。

使用 CMEK 加密可能會產生額外的使用費用，視
所使用的金鑰類型而定。定價詳情請參閱
[Cloud KMS 定價](https://cloud.google.com/kms/pricing)。

> [!NOTE]
> **注意：** Bigtable 線上供應不支援 embeddings。如果您想供應 embeddings，請改用 [Vector Search](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/overview.md.txt)。

1. [使用 Cloud KMS 設定客戶管理的加密金鑰。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/cmek.md.txt#configure-cmek)

2. 如要建立
   [`FeatureOnlineStore`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featureOnlineStores.md.txt#resource:-featureOnlineStore)
   資源，請使用
   [featureOnlineStores.create](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featureOnlineStores/create.md.txt)
   方法傳送下列 `POST` 請求，並指定 CMEK。


   使用任何請求資料之前，
   請先進行下列替換：
   - <var translate="no">LOCATION_ID</var>：您要建立線上商店的區域，例如 `us-central1`。
   - <var translate="no">PROJECT_ID</var>：您的專案 ID。
   - <var translate="no">FEATUREONLINESTORE_NAME</var>：新的線上商店執行個體名稱。
   - <var translate="no">BOOLEAN</var>：選用：如要建立支援 embedding 管理功能的線上商店，請輸入 `true`。預設值為 `false`。
   - <var translate="no">KEY_NAME</var>：您要用於這個中繼資料存放區的加密金鑰名稱。


   HTTP 方法和網址：

   ```
   POST https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores?feature_online_store_id=FEATUREONLINESTORE_NAME
   ```


   請求 JSON 主體：

   ```
   {
     "bigtable": {
       "auto_scaling": {
         "min_node_count": 1,
         "max_node_count": 3,
         "cpu_utilization_target": 50
       }
     },
     "encryption_spec": {
       "kms_key_name": "KEY_NAME"
     }
   }
   ```

   如要傳送請求，請選擇下列其中一種方式：

   #### curl

   > [!NOTE]
   > **注意：** 下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) ，以您的使用者帳戶登入 `gcloud` CLI；或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)，它會自動將您登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 查看目前使用中的帳戶。


   將請求主體儲存在名為 `request.json` 的檔案中，
   然後執行下列指令：

   ```
   curl -X POST \
        -H "Authorization: Bearer $(gcloud auth print-access-token)" \
        -H "Content-Type: application/json; charset=utf-8" \
        -d @request.json \
        "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores?feature_online_store_id=FEATUREONLINESTORE_NAME"
   ```

   #### PowerShell

   > [!NOTE]
   > **注意：** 下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) ，以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 查看目前使用中的帳戶。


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
       -Uri "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores?feature_online_store_id=FEATUREONLINESTORE_NAME" | Select-Object -Expand Content
   ```

   您應該會收到類似以下的 JSON 回應：

   ```
   {
     "name": "projects/PROJECT_NUMBER/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/operations/OPERATION_ID",
     "metadata": {
       "@type": "type.googleapis.com/google.cloud.aiplatform.v1.CreateFeatureOnlineStoreOperationMetadata",
       "genericMetadata": {
         "createTime": "2023-09-18T17:49:23.847496Z",
         "updateTime": "2023-09-18T17:49:23.847496Z"
       }
     }
   }
   ```

   <br />

## 為 Optimized 線上供應建立線上商店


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

使用 Optimized 線上供應時，您可以設定線上商店，
透過公開端點或專用的
Private Service Connect 端點供應特徵。

### 建立使用公開端點的 Optimized 線上供應線上商店

使用下列範例，建立使用公開端點的 Optimized 線上供應線上商店。

### Console

請按照下列指示，使用 Google Cloud 主控台為 Optimized 線上供應建立線上商店。

1. 在 Google Cloud 主控台的 Agent Platform 區段中，前往
   **Feature Store** 頁面。

   [前往 Feature Store 頁面](https://console.cloud.google.com/agent-platform/feature-store)
2. 按一下 **Online store**，前往 **Online store** 區段。

3. 按一下 **Create**，開啟 **Create Online Store** 頁面。

4. 為線上商店指定名稱。

5. 選用：如要加入標籤，請按一下 **Add label**，並指定標籤名稱和值。您可以為線上商店加入多個標籤。

6. 在 **Choose a storage solution for your online store** 欄位中，按一下 **Optimized**。

7. 按一下 **Create**。

### Python

如要瞭解如何安裝或更新 Vertex AI SDK for Python，請參閱[安裝 Vertex AI SDK for Python](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk)。

詳情請參閱
[Python API 參考文件](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest.md.txt)。


    from google.cloud import aiplatform
    from vertexai.resources.preview import feature_store


    def create_optimized_public_feature_online_store_sample(
        project: str,
        location: str,
        feature_online_store_id: str,
    ):
        aiplatform.init(project=project, location=location)
        fos = feature_store.FeatureOnlineStore.create_optimized_store(
            feature_online_store_id
        )
        return fos

- `project`：您的專案 ID。
- `location`：您要建立 `FeatureOnlineStore` 執行個體的區域，例如 `us-central1`。
- `feature_online_store_id`：新的 `FeatureOnlineStore` 執行個體名稱。

### REST


如要建立線上商店執行個體，請使用
[featureOnlineStores.create](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featureOnlineStores/create.md.txt)
方法傳送 `POST` 請求。


使用任何請求資料之前，請先進行下列替換：

- <var translate="no">LOCATION_ID</var>：您要建立 `FeatureOnlineStore` 執行個體的區域，例如 `us-central1`。
- <var translate="no">PROJECT_ID</var>：您的專案 ID。
- <var translate="no">FEATUREONLINESTORE_NAME</var>：新的 `FeatureOnlineStore` 執行個體名稱。


HTTP 方法和網址：

```
POST https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores?feature_online_store_id=FEATUREONLINESTORE_NAME
```


請求 JSON 主體：

```
{
  "optimized": {}
}
```

如要傳送請求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) ，以您的使用者帳戶登入 `gcloud` CLI；或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)，它會自動將您登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 查看目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，
然後執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores?feature_online_store_id=FEATUREONLINESTORE_NAME"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) ，以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 查看目前使用中的帳戶。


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
    -Uri "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores?feature_online_store_id=FEATUREONLINESTORE_NAME" | Select-Object -Expand Content
```

您應該會收到類似以下的 JSON 回應：

```
{
  "name": "projects/PROJECT_NUMBER/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/operations/OPERATION_ID",
  "metadata": {
    "@type": "type.googleapis.com/google.cloud.aiplatform.v1.CreateFeatureOnlineStoreOperationMetadata",
    "genericMetadata": {
      "createTime": "2023-09-18T17:49:23.847496Z",
      "updateTime": "2023-09-18T17:49:23.847496Z"
    }
  }
}
```

<br />

### 建立使用 Private Service Connect 端點的 Optimized 線上供應線上商店

使用下列範例，建立使用
[Private Service Connect](https://docs.cloud.google.com/vpc/docs/private-service-connect.md.txt) 的 Optimized 線上供應線上商店。

### Python

如要瞭解如何安裝或更新 Vertex AI SDK for Python，請參閱[安裝 Vertex AI SDK for Python](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk)。

詳情請參閱
[Python API 參考文件](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest.md.txt)。


    from typing import List

    from google.cloud import aiplatform
    from vertexai.resources.preview import feature_store


    def create_optimized_private_feature_online_store_sample(
        project: str,
        location: str,
        feature_online_store_id: str,
        project_allowlist: List[str],
    ):
        aiplatform.init(project=project, location=location)
        fos = feature_store.FeatureOnlineStore.create_optimized_store(
            name=feature_online_store_id,
            enable_private_service_connect=True,
            project_allowlist=project_allowlist,
        )
        return fos

- `project`：您的專案 ID。
- `location`：您要建立 `FeatureOnlineStore` 執行個體的區域，例如 `us-central1`。
- `feature_online_store_id`：新的 `FeatureOnlineStore` 執行個體名稱。
- `project_allowlist`：要為 Private Service Connect（PSC）列入允許清單的專案名稱清單。

### REST


如要建立線上商店執行個體，請使用
[featureOnlineStores.create](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featureOnlineStores/create.md.txt)
方法傳送 `POST` 請求。


使用任何請求資料之前，請先進行下列替換：

- <var translate="no">LOCATION_ID</var>：您要建立 `FeatureOnlineStore` 執行個體的區域，例如 `us-central1`。
- <var translate="no">PROJECT_ID</var>：您的專案 ID。
- <var translate="no">FEATUREONLINESTORE_NAME</var>：新的 `FeatureOnlineStore` 執行個體名稱。
- <var translate="no">PROJECT_NAMES</var>：要為 Private Service Connect（PSC）列入允許清單的專案名稱清單。


HTTP 方法和網址：

```
POST https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores?feature_online_store_id=FEATUREONLINESTORE_NAME
```


請求 JSON 主體：

```
{
  "optimized": {},
  "dedicated_serving_endpoint": {
    "private_service_connect_config": {
      "enable_private_service_connect": true,
      "project_allowlist": ["PROJECT_NAMES"]
    }
  }
}
```

如要傳送請求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) ，以您的使用者帳戶登入 `gcloud` CLI；或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)，它會自動將您登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 查看目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，
然後執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores?feature_online_store_id=FEATUREONLINESTORE_NAME"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) ，以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 查看目前使用中的帳戶。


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
    -Uri "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores?feature_online_store_id=FEATUREONLINESTORE_NAME" | Select-Object -Expand Content
```

您應該會收到類似以下的 JSON 回應：

```
{
  "name": "projects/PROJECT_NUMBER/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/operations/OPERATION_ID",
  "metadata": {
    "@type": "type.googleapis.com/google.cloud.aiplatform.v1.CreateFeatureOnlineStoreOperationMetadata",
    "genericMetadata": {
      "createTime": "2023-09-18T17:49:23.847496Z",
      "updateTime": "2023-09-18T17:49:23.847496Z"
    }
  }
}
```

<br />

## 後續步驟

- 瞭解如何[建立特徵檢視](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/create-featureview.md.txt)。

- 瞭解如何[更新線上商店](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/update-onlinestore.md.txt)。
