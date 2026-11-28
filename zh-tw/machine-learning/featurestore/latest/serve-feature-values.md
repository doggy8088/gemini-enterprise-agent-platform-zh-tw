---
title: "供應特徵值"
original_title: "Serve Feature Values"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/serve-feature-values"
lastmod: "2026-11-20T00:24:58+00:00"
---

Vertex AI Feature Store 可讓您即時從線上商店內的特徵檢視線上供應特徵值。舉例來說，您可以從特徵檢視供應特徵值，用於線上預測。特徵檢視必須至少同步一次，您才能從該特徵線上供應特徵。

如果特徵檢視是根據特徵群組與特徵定義，Vertex AI Feature Store 會擷取對應特定實體 ID 的最新特徵值。如果 ID 資料欄中有多筆記錄的值相同，Vertex AI Feature Store 會根據 `feature_timestamp` 資料欄，擷取最近的非 null 特徵值。

如果特徵檢視直接與 BigQuery 資料來源建立關聯，未關聯特徵群組與特徵，那麼 Vertex AI Feature Store 會擷取資料來源中的所有特徵值。在這種情況下，資料來源中的每一列都必須包含不重複的 ID。

視線上商店設定的線上供應類型而定，您可以透過下列其中一種方式供應特徵值：

- [使用 Bigtable 線上供應擷取特徵值](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/serve-feature-values.md.txt#bigtable_serving)：只有在線上商店設定為 Bigtable 線上供應時，才選擇這個選項。

- [使用具有公開端點的 Optimized 線上供應（已淘汰）擷取特徵值](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/serve-feature-values.md.txt#optimized_serving_public)：
  只有在線上商店設定為透過公開端點進行 Optimized 線上供應（[已淘汰](https://docs.cloud.google.com/vertex-ai/docs/deprecations.md.txt)）時，才選擇這個選項。

- [使用具有 Private Service Connect 端點的 Optimized 線上供應（已淘汰）擷取特徵值](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/serve-feature-values.md.txt#optimized_serving_private)：
  只有在線上商店設定為透過 Private Service Connect 的專用供應端點進行 Optimized 線上供應（[已淘汰](https://docs.cloud.google.com/vertex-ai/docs/deprecations.md.txt)）時，才選擇這個選項。

## 開始之前


to
Gemini Enterprise Agent Platform, unless you've done so already.

請選取您打算如何使用本頁範例的分頁：

### Python


如要在本機開發環境中使用本頁的 Python 範例，請安裝並初始化 gcloud CLI，然後以您的使用者憑證設定應用程式預設憑證。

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

## 使用 Bigtable 線上供應擷取特徵值

您可以使用 Bigtable 線上供應進行下列操作：

- [指定單一實體 ID 來擷取特徵值](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/serve-feature-values.md.txt#bigtable_single_entity)

- [為一組實體擷取特徵值](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/serve-feature-values.md.txt#bigtable_multiple_entities)（預覽版）

### 為單一實體擷取特徵值

如果您的特徵檢視只有一個實體 ID 資料欄，您可以指定該資料欄中的值來供應特徵。不過，如果特徵檢視有多個實體 ID 資料欄，您可以指定這些資料欄中的值來組合出特徵記錄不重複的實體 ID，藉此找出特徵記錄。

#### 從只有一個實體 ID 資料欄的特徵檢視擷取特徵值

使用下列範例，為特定實體 ID 擷取特徵值，其中特徵檢視只有一個實體 ID 資料欄。

### REST


如要從 [`FeatureView`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featureOnlineStores.featureViews.md.txt#resource:-featureView) 執行個體擷取特定實體 ID 的所有最新特徵值，請使用
[featureViews.fetchFeatureValues](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featureOnlineStores.featureViews/fetchFeatureValues.md.txt)
方法傳送 `POST` 要求。


在使用任何要求資料之前，請進行下列取代：

- <var translate="no">LOCATION_ID</var>：線上商店所在的區域，例如 `us-central1`。
- <var translate="no">PROJECT_ID</var>：您的專案 ID。
- <var translate="no">FEATUREONLINESTORE_NAME</var>：包含特徵檢視的線上商店名稱。
- <var translate="no">FEATUREVIEW_NAME</var>：您要從中供應特徵值的特徵檢視名稱。
- <var translate="no">ENTITY_ID</var>：您要從中供應最新特徵值的特徵記錄中 ID 資料欄的值。
- <var translate="no">FORMAT</var>：選用：您要用來擷取特徵值的格式。支援下列格式：
  - `KEY_VALUE`
  - `PROTO_STRUCT`


HTTP 方法和 URL：

```
POST https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/featureViews/FEATUREVIEW_NAME:fetchFeatureValues
```


要求 JSON 主體：

```
{
  data_key: { key: "ENTITY_ID" },
  data_format: "FORMAT"
}
```

如要傳送要求，請選擇下列其中一個選項：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) ，以您的使用者帳戶登入 `gcloud` CLI；或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)，它會自動將您登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 查看目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，然後執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/featureViews/FEATUREVIEW_NAME:fetchFeatureValues"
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
    -Uri "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/featureViews/FEATUREVIEW_NAME:fetchFeatureValues" | Select-Object -Expand Content
```

您應該會收到類似以下的 JSON 回應：

```
key_values {
  features {
    value {
      int64_value: 258348
    }
    name: "feature_0"
  }
  features {
    value {
      double_value: 0.96300036744534068
    }
    name: "feature_1"
  }
  features {
    value {
      double_value: 0.42787383695351083
    }
    name: "feature_2"
  }
  features {
    value {
      double_value: 0.12219888824743128
    }
    name: "feature_3"
  }
  features {
    value {
      double_value: 0.037523154697944622
    }
    name: "feature_4"
  }
  features {
    value {
      double_value: 0.1766952509448767
    }
    name: "feature_5"
  }
}
```

### Python

> [!NOTE]
> **注意：** 您需要安裝或升級至最新版 Python SDK 才能完成這個步驟。如要執行此操作，請執行下列指令：  
> `pip3 install --upgrade --quiet google-cloud-aiplatform`。  
> 如要進一步瞭解使用 Python SDK 進行線上供應，請參閱 [Online feature serving and fetching of BigQuery data with Bigtable online serving notebook tutorial](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/feature_store/online_feature_serving_and_fetching_bigquery_data_with_feature_store_bigtable.ipynb)

使用下列範例，透過 Bigtable 線上供應，根據特定實體 ID 擷取特徵值。

```python
from google.cloud import aiplatform
from vertexai.resources.preview.feature_store import FeatureOnlineStore, FeatureView

aiplatform.init(project="PROJECT_ID", location="LOCATION_ID")
fos = FeatureOnlineStore("FEATUREONLINESTORE_NAME")
fv = FeatureView("FEATUREVIEW_NAME", feature_online_store_id=fos.name)
fv.read("ENTITY_ID")
```

請取代下列項目：

- <var translate="no">LOCATION_ID</var>：線上商店所在的區域，例如 `us-central1`。

- <var translate="no">PROJECT_ID</var>：您的專案 ID。

- <var translate="no">FEATUREONLINESTORE_NAME</var>：包含特徵檢視的線上商店名稱。

- <var translate="no">FEATUREVIEW_NAME</var>：您要從中供應特徵值的特徵檢視名稱。

- <var translate="no">ENTITY_ID</var>：您要為其供應最新特徵值的 ID 資料欄值。

- <var translate="no">FORMAT</var>：選用：您要用來擷取特徵值的格式。支援的格式包括 JSON `KEY_VALUE` 配對與 proto `PROTO_STRUCT` 格式。

<br />

#### 從具有多個實體 ID 資料欄的特徵檢視擷取特徵值

使用下列範例，為特定實體 ID 擷取特徵值，其中特徵檢視具有多個實體 ID 資料欄。

### REST


如要從 [`FeatureView`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featureOnlineStores.featureViews.md.txt#resource:-featureView) 執行個體擷取特定實體 ID 的所有最新特徵值，請使用
[featureViews.fetchFeatureValues](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featureOnlineStores.featureViews/fetchFeatureValues.md.txt)
方法傳送 `POST` 要求。


在使用任何要求資料之前，請進行下列取代：

- <var translate="no">LOCATION_ID</var>：線上商店所在的區域，例如 `us-central1`。
- <var translate="no">PROJECT_ID</var>：您的專案 ID。
- <var translate="no">FEATUREONLINESTORE_NAME</var>：包含特徵檢視的線上商店名稱。
- <var translate="no">FEATUREVIEW_NAME</var>：您要從中供應特徵值的特徵檢視名稱。
- <var translate="no">ENTITY_ID_PART_1</var>、<var translate="no">ENTITY_ID_PART_2</var> 與 <var translate="no">ENTITY_ID_PART_3</var>：為特徵檢視設定的實體 ID 資料欄中，實體 ID 的各個部分。這些部分共同構成特徵記錄不重複的實體 ID。
- <var translate="no">FORMAT</var>：選用：您要用來擷取特徵值的格式。支援下列格式：
  - `KEY_VALUE`
  - `PROTO_STRUCT`


HTTP 方法和 URL：

```
POST https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/featureViews/FEATUREVIEW_NAME:fetchFeatureValues
```


要求 JSON 主體：

```
{
  data_key: { composite_key: { parts: ["ENTITY_ID_PART_1", "ENTITY_ID_PART_2", "ENTITY_ID_PART_3"] } },
  data_format: "FORMAT"
}
```

如要傳送要求，請選擇下列其中一個選項：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) ，以您的使用者帳戶登入 `gcloud` CLI；或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)，它會自動將您登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 查看目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，然後執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/featureViews/FEATUREVIEW_NAME:fetchFeatureValues"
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
    -Uri "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/featureViews/FEATUREVIEW_NAME:fetchFeatureValues" | Select-Object -Expand Content
```

您應該會收到類似以下的 JSON 回應：

```
key_values {
  features {
    value {
      int64_value: 258348
    }
    name: "feature_0"
  }
  features {
    value {
      double_value: 0.96300036744534068
    }
    name: "feature_1"
  }
  features {
    value {
      double_value: 0.42787383695351083
    }
    name: "feature_2"
  }
  features {
    value {
      double_value: 0.12219888824743128
    }
    name: "feature_3"
  }
  features {
    value {
      double_value: 0.037523154697944622
    }
    name: "feature_4"
  }
  features {
    value {
      double_value: 0.1766952509448767
    }
    name: "feature_5"
  }
}
```

### Python

> [!NOTE]
> **注意：** 您需要安裝或升級至最新版 Python SDK 才能完成這個步驟。如要執行此操作，請執行下列指令：  
> `pip3 install --upgrade --quiet google-cloud-aiplatform`。  
> 如要進一步瞭解使用 Python SDK 進行線上供應，請參閱 [Online feature serving and fetching of BigQuery data with Bigtable online serving notebook tutorial](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/feature_store/online_feature_serving_and_fetching_bigquery_data_with_feature_store_bigtable.ipynb)

使用下列範例，透過 Bigtable 線上供應，根據特定實體 ID 擷取特徵值。

```python
from google.cloud import aiplatform
from vertexai.resources.preview.feature_store import FeatureOnlineStore, FeatureView

aiplatform.init(project="PROJECT_ID", location="LOCATION_ID")
fos = FeatureOnlineStore("FEATUREONLINESTORE_NAME")
fv = FeatureView("FEATUREVIEW_NAME", feature_online_store_id=fos.name)
fv.read(["ENTITY_ID_PART_1", "ENTITY_ID_PART_2", "ENTITY_ID_PART_3"])
```

請取代下列項目：

- <var translate="no">LOCATION_ID</var>：線上商店所在的區域，例如 `us-central1`。

- <var translate="no">PROJECT_ID</var>：您的專案 ID。

- <var translate="no">FEATUREONLINESTORE_NAME</var>：包含特徵檢視的線上商店名稱。

- <var translate="no">FEATUREVIEW_NAME</var>：您要從中供應特徵值的特徵檢視名稱。

- <var translate="no">ENTITY_ID_PART_1</var>、<var translate="no">ENTITY_ID_PART_2</var> 與 <var translate="no">ENTITY_ID_PART_3</var>：為特徵檢視設定的實體 ID 資料欄中，實體 ID 的各個部分。這些部分共同構成特徵記錄不重複的實體 ID。

- <var translate="no">FORMAT</var>：選用：您要用來擷取特徵值的格式。支援的格式包括 JSON `KEY_VALUE` 配對與 proto `PROTO_STRUCT` 格式。

<br />

### 為一組實體擷取特徵值

> [!WARNING]
>
> **Preview**
>
>
> This feature is
>
> subject to the "Pre-GA Offerings Terms" in the General Service Terms section of the
> [Service Specific
> Terms](https://docs.cloud.google.com/terms/service-terms#1).
>
> Pre-GA features are available "as is" and might have limited support.
>
> For more information, see the
> [launch stage descriptions](https://cloud.google.com/products/#product-launch-stages).

使用下列範例，透過 Bigtable 線上供應，指定多個實體 ID 資料欄的一組 ID 來擷取特徵值。

### REST


如要從 [`FeatureView`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews.md.txt#resource:-featureView) 執行個體擷取特定實體 ID 的所有最新特徵值，請使用
[featureViews.streamingFetchFeatureValues](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews/streamingFetchFeatureValues.md.txt)
方法傳送 `POST` 要求。


在使用任何要求資料之前，請進行下列取代：

- <var translate="no">LOCATION_ID</var>：線上商店所在的區域，例如 `us-central1`。
- <var translate="no">PROJECT_ID</var>：您的專案 ID。
- <var translate="no">FEATUREONLINESTORE_NAME</var>：包含特徵檢視的線上商店名稱。
- <var translate="no">FEATUREVIEW_NAME</var>：您要從中供應特徵值的特徵檢視名稱。
- <var translate="no">ENTITY_ID_1</var>、<var translate="no">ENTITY_ID_2</var>、<var translate="no">ENTITY_ID_3</var> 與 <var translate="no">ENTITY_ID_4</var>：您要從中供應最新特徵值的特徵記錄中，ID 資料欄的一組值。請注意，將實體 ID 在要求中分組為多個巢狀清單，有助於降低延遲，因為 Vertex AI Feature Store 會為每個巢狀 ID 清單執行各自獨立的讀取操作。


HTTP 方法和 URL：

```
POST https://LOCATION_ID-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/featureViews/FEATUREVIEW_NAME:streamingFetchFeatureValues
```


要求 JSON 主體：

```
[
  {
    data_keys: [{key: "ENTITY_ID_1"}, {key: "ENTITY_ID_2"}],
    feature_view: "projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/featureViews/FEATUREVIEW_NAME"
  },
  {
    data_keys: [{key: "ENTITY_ID_3"}, {key: "ENTITY_ID_4"}],
    feature_view: "projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/featureViews/FEATUREVIEW_NAME"
  }
]
```

如要傳送要求，請選擇下列其中一個選項：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) ，以您的使用者帳戶登入 `gcloud` CLI；或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)，它會自動將您登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 查看目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，然後執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION_ID-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/featureViews/FEATUREVIEW_NAME:streamingFetchFeatureValues"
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
    -Uri "https://LOCATION_ID-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/featureViews/FEATUREVIEW_NAME:streamingFetchFeatureValues" | Select-Object -Expand Content
```

您應該會收到類似以下的 JSON 回應：

```
[data {
  key_values {
    features {
      name: "movies"
      value {
        string_value: "movie_04"
      }
    }
    features {
      name: "feature_timestamp"
      value {
        int64_value: 1631694494000000
      }
    }
  }
  data_key {
    key: "eve"
  }
}
, data {
  key_values {
    features {
      name: "movies"
      value {
        string_value: "movie_03"
      }
    }
    features {
      name: "feature_timestamp"
      value {
        int64_value: 1631612115000000
      }
    }
  }
  data_key {
    key: "alice"
  }
}
data {
  key_values {
    features {
      name: "movies"
      value {
        string_value: "movie_02"
      }
    }
    features {
      name: "feature_timestamp"
      value {
        int64_value: 1631694494000000
      }
    }
  }
  data_key {
    key: "bob"
  }
}
]
```

### Python

> [!NOTE]
> **注意：** 您需要安裝或升級至最新版 Python SDK 才能完成這個步驟。如要執行此操作，請執行下列指令：  
> `pip3 install --upgrade --quiet google-cloud-aiplatform`。  
> 如要進一步瞭解使用 Python SDK 從多個實體線上供應特徵，請參閱 [Fetch multiple entities notebook tutorial](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/feature_store/online_feature_serving_fetching_multiple_entities.ipynb)

使用下列範例，透過 Bigtable 線上供應，從多個實體 ID 資料欄擷取特徵值。

```python
from google.cloud.aiplatform_v1beta1 import FeatureOnlineStoreServiceClient
from google.cloud.aiplatform_v1beta1.types import feature_online_store_service as feature_online_store_service_pb2

data_client = FeatureOnlineStoreServiceClient(
  client_options={"api_endpoint": f"LOCATION_ID-aiplatform.googleapis.com"}
)

feature_view = "projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/featureViews/FEATUREVIEW_NAME"

keys_list=[
    ["ENTITY_ID_1","ENTITY_ID_2"],
    ["ENTITY_ID_3","ENTITY_ID_4"]
  ]

requests = []

for keys in keys_list:
  requests.append(
    feature_online_store_service_pb2.StreamingFetchFeatureValuesRequest(
      feature_view=feature_view,
      data_keys=[
          feature_online_store_service_pb2.FeatureViewDataKey(key=key)
          for key in keys
      ]
    )
  )

responses = data_client.streaming_fetch_feature_values(
    requests=iter(requests)
)
responses = [response for response in responses]

```

請取代下列項目：

- <var translate="no">LOCATION_ID</var>：線上商店所在的區域，例如 `us-central1`。

- <var translate="no">PROJECT_ID</var>：您的專案 ID。

- <var translate="no">FEATUREONLINESTORE_NAME</var>：包含特徵檢視的線上商店名稱。

- <var translate="no">FEATUREVIEW_NAME</var>：您要從中供應特徵值的特徵檢視名稱。

- <var translate="no">ENTITY_ID_1</var>、<var translate="no">ENTITY_ID_2</var>、<var translate="no">ENTITY_ID_3</var> 與 <var translate="no">ENTITY_ID_4</var>：您要從中供應最新特徵值的實體 ID。請注意，將實體 ID 在要求中分組為多個巢狀清單，有助於降低延遲，因為
  Vertex AI Feature Store 會為每個巢狀 ID 清單執行各自獨立的讀取操作。


<br />

## 使用 Optimized 線上供應從公開端點擷取特徵值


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
> 如要有效儲存與供應嵌入，請使用專用的
> [Vector Search](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/overview.md.txt)。

<br />

如果您已將線上商店執行個體設定為使用 Optimized 線上供應從公開端點供應特徵值，那麼您需要執行下列步驟，從線上商店內的特徵檢視擷取特徵值：

1. [擷取 `FeatureOnlineStore` 執行個體的公開端點網域名稱。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/serve-feature-values.md.txt#lowlatency_public_step1)

2. [使用公開端點網域名稱，從實體 ID 擷取特徵值。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/serve-feature-values.md.txt#lowlatency_public_step2)

### 擷取線上商店的公開端點網域名稱

當您建立並設定使用公開端點進行 Optimized 線上供應的線上商店執行個體時，Vertex AI Feature Store 會產生該線上商店的公開端點網域名稱。在您開始從線上商店中的特徵檢視供應特徵值之前，需要先從線上商店詳細資料中擷取公開端點網域名稱。

使用下列範例，擷取線上商店執行個體的詳細資料。

### REST


如要擷取專案中 [`FeatureOnlineStore`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featureOnlineStores.md.txt#resource:-featureOnlineStore) 資源的詳細資料，請使用
[`featureOnlineStores.get`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featureOnlineStores/get.md.txt)
方法傳送 `GET` 要求。


在使用任何要求資料之前，請進行下列取代：

- <var translate="no">LOCATION_ID</var>：線上商店所在的區域，例如 `us-central1`。
- <var translate="no">PROJECT_ID</var>：您的專案 ID。
- <var translate="no">FEATUREONLINESTORE_NAME</var>：線上商店執行個體的名稱。


HTTP 方法和 URL：

```
GET https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME
```

如要傳送要求，請選擇下列其中一個選項：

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

在後續步驟擷取特徵值時，您需要使用回應中的 <var translate="no">PUBLIC_ENDPOINT_DOMAIN_NAME</var>。

### 從實體 ID 擷取特徵值

擷取線上商店執行個體的公開端點網域名稱之後，使用下列範例，透過 Optimized 線上供應，為特定實體 ID 擷取特徵值。

### REST


如要從 [`FeatureView`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featureOnlineStores.featureViews.md.txt#resource:-featureView) 執行個體擷取特定實體 ID 的所有最新特徵值，請使用
[`featureViews.fetchFeatureValues`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featureOnlineStores.featureViews/fetchFeatureValues.md.txt)
方法傳送 `POST` 要求。


在使用任何要求資料之前，請進行下列取代：

- <var translate="no">PUBLIC_ENDPOINT_DOMAIN_NAME</var>：您使用 [`featureOnlineStores.get`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featureOnlineStores/get.md.txt) 方法擷取的線上商店執行個體公開端點網域名稱。
- <var translate="no">LOCATION_ID</var>：線上商店所在的區域，例如 `us-central1`。
- <var translate="no">PROJECT_ID</var>：您的專案 ID。
- <var translate="no">FEATUREONLINESTORE_NAME</var>：包含特徵檢視的線上商店名稱。
- <var translate="no">FEATUREVIEW_NAME</var>：您要從中供應特徵值的特徵檢視名稱。
- <var translate="no">ENTITY_ID</var>：您要從中供應最新特徵值的特徵記錄中 ID 資料欄的值。
- <var translate="no">FORMAT</var>：選用：用來擷取特徵值的格式。支援下列格式：
  - `KEY_VALUE`
  - `PROTO_STRUCT`


HTTP 方法和 URL：

```
POST https://PUBLIC_ENDPOINT_DOMAIN_NAME/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/featureViews/FEATUREVIEW_NAME:fetchFeatureValues
```


要求 JSON 主體：

```
{
  data_key: { key: "ENTITY_ID" },
  data_format: "FORMAT"
}
```

如要傳送要求，請選擇下列其中一個選項：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) ，以您的使用者帳戶登入 `gcloud` CLI；或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)，它會自動將您登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 查看目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，然後執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://PUBLIC_ENDPOINT_DOMAIN_NAME/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/featureViews/FEATUREVIEW_NAME:fetchFeatureValues"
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
    -Uri "https://PUBLIC_ENDPOINT_DOMAIN_NAME/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/featureViews/FEATUREVIEW_NAME:fetchFeatureValues" | Select-Object -Expand Content
```

您應該會收到類似以下的 JSON 回應：

```
key_values {
  features {
    value {
      int64_value: 258348
    }
    name: "feature_0"
  }
  features {
    value {
      double_value: 0.96300036744534068
    }
    name: "feature_1"
  }
  features {
    value {
      double_value: 0.42787383695351083
    }
    name: "feature_2"
  }
  features {
    value {
      double_value: 0.12219888824743128
    }
    name: "feature_3"
  }
  features {
    value {
      double_value: 0.037523154697944622
    }
    name: "feature_4"
  }
  features {
    value {
      double_value: 0.1766952509448767
    }
    name: "feature_5"
  }
}
```

### Python

> [!NOTE]
> **注意：** 您需要安裝或升級至最新版 Python SDK 才能完成這個步驟。如要執行此操作，請執行下列指令：  
> `pip3 install --upgrade --quiet google-cloud-aiplatform`。  
> 如要進一步瞭解使用 Python SDK 進行線上供應，請參閱 [Online feature serving and fetching of BigQuery data with Optimized online serving notebook tutorial](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/feature_store/online_feature_serving_and_fetching_bigquery_data_with_feature_store_optimized.ipynb)。

使用下列範例，透過 Optimized 線上供應，根據特定實體 ID 擷取特徵值。

```python
from google.cloud.aiplatform_v1 import FeatureOnlineStoreServiceClient
from google.cloud.aiplatform_v1.types import feature_online_store_service as feature_online_store_service_pb2

data_client = FeatureOnlineStoreServiceClient(
  client_options={"api_endpoint": f"PUBLIC_ENDPOINT_DOMAIN_NAME"}
)
data_client.fetch_feature_values(
  request=feature_online_store_service_pb2.FetchFeatureValuesRequest(
    feature_view=f"projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/featureViews/FEATUREVIEW_NAME",
    data_key=feature_online_store_service_pb2.FeatureViewDataKey(key=f"ENTITY_ID"),
    data_format=feature_online_store_service_pb2.FeatureViewDataFormat.FORMAT,
  )
)
```

請取代下列項目：

- <var translate="no">PUBLIC_ENDPOINT_DOMAIN_NAME</var>：您使用 [`featureOnlineStores.get`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featureOnlineStores/get.md.txt) 方法擷取的線上商店執行個體公開端點網域名稱。

- <var translate="no">LOCATION_ID</var>：線上商店所在的區域，例如 `us-central1`。

- <var translate="no">PROJECT_ID</var>：您的專案 ID。

- <var translate="no">FEATUREONLINESTORE_NAME</var>：包含特徵檢視的線上商店名稱。

- <var translate="no">FEATUREVIEW_NAME</var>：您要從中供應特徵值的特徵檢視名稱。

- <var translate="no">ENTITY_ID</var>：您要從中供應最新特徵值的特徵記錄中 ID 資料欄的值。

- <var translate="no">FORMAT</var>：選用：您要用來擷取特徵值的格式。支援的格式包括 JSON `KEY_VALUE` 配對與 proto `PROTO_STRUCT` 格式。

<br />

> [!NOTE]
> **注意：** 如果您在同步失敗後遇到供應錯誤，請聯絡 [Support](https://cloud.google.com/support-hub)。

## 使用 Optimized 線上供應從 Private Service Connect 端點擷取特徵值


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
> 如要有效儲存與供應嵌入，請使用專用的
> [Vector Search](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/overview.md.txt)。

<br />

如果您已將線上商店執行個體設定為使用 Optimized 線上供應從 Private Service Connect 端點供應特徵值，那麼您需要執行下列步驟，從線上商店內的特徵檢視擷取特徵值：

1. [擷取 `FeatureOnlineStore` 執行個體的 Private Service Connect 設定。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/serve-feature-values.md.txt#lowlatency_private_step1)

2. [在網路設定中加入 Private Service Connect 的端點。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/serve-feature-values.md.txt#lowlatency_private_step2)

3. [透過 gRPC 連線至 Private Service Connect 端點。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/serve-feature-values.md.txt#lowlatency_private_step3)

4. [從實體 ID 擷取特徵值。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/serve-feature-values.md.txt#lowlatency_private_step4)

### 擷取線上商店的服務連結字串

當您建立並設定使用 Private Service Connect 端點進行 Optimized 線上供應的線上商店執行個體時，Vertex AI Feature Store 會產生服務連結字串，您可以用它來設定 Private Service Connect 端點。您可以從線上商店詳細資料中擷取服務連結字串。

使用下列範例，擷取線上商店執行個體的詳細資料。

### REST


如要擷取專案中 [`FeatureOnlineStore`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featureOnlineStores.md.txt#resource:-featureOnlineStore) 資源的詳細資料，請使用
[`featureOnlineStores.get`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featureOnlineStores/get.md.txt)
方法傳送 `GET` 要求。


在使用任何要求資料之前，請進行下列取代：

- <var translate="no">LOCATION_ID</var>：線上商店所在的區域，例如 `us-central1`。
- <var translate="no">PROJECT_ID</var>：您的專案 ID。
- <var translate="no">FEATUREONLINESTORE_NAME</var>：線上商店執行個體的名稱。


HTTP 方法和 URL：

```
GET https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME
```

如要傳送要求，請選擇下列其中一個選項：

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

在後續步驟擷取特徵值時，您需要使用回應中的 <var translate="no">SERVICE_ATTACHMENT_STRING</var>。

### 加入 Private Service Connect 的端點

如要將 Optimized 線上供應的 Private Service Connect 端點加入網路設定，請執行下列步驟：

1. 在 Google Cloud 主控台中，選取包含線上商店執行個體的專案。

2. 建立 Private Service Connect 端點，將 <var translate="no">SERVICE_ATTACHMENT_STRING</var> 指定為「目標服務」。
   如需瞭解如何建立 Private Service Connect 端點，請參閱[建立端點](https://docs.cloud.google.com/vpc/docs/configure-private-service-connect-services.md.txt#create-endpoint)。

建立端點之後，它會出現在「Private Service Connect」頁面的「已連線端點」分頁中。端點的 IP 位址會出現在「IP 位址」資料欄中。

[前往「已連線端點」分頁](https://console.cloud.google.com/net-services/psc)

在後續步驟中，您需要使用這個 IP 位址，透過 gRPC 將線上商店執行個體連線至 Private Service Connect 端點。

### 透過 gRPC 連線至 Private Service Connect 端點

> [!NOTE]
> **注意：** 您需要安裝或升級至最新版 Python SDK 才能完成這個步驟。如要執行此操作，請執行下列指令：  
> `pip3 install --upgrade --quiet google-cloud-aiplatform`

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

請取代下列項目：

- <var translate="no">ENDPOINT_IP</var>：「Private Service Connect」頁面「IP 位址」資料欄中端點的 IP 位址。

### 從實體 ID 擷取特徵值

透過 gRPC 連線至 Private Service Connect 端點之後，使用下列範例，透過 Optimized 線上供應，為特定實體 ID 擷取特徵值。

### Python

```python
data_client.fetch_feature_values(
  request=feature_online_store_service_pb2.FetchFeatureValuesRequest(
  feature_view=f"projects/PROJECT_ID/locations/LOCATION_ID/featureOnlineStores/FEATUREONLINESTORE_NAME/featureViews/FEATUREVIEW_NAME",
  data_key=feature_online_store_service_pb2.FeatureViewDataKey(ENTITY_ID),
  data_format=feature_online_store_service_pb2.FeatureViewDataFormat.PROTO_STRUCT,
  )
)
```

請取代下列項目：

- <var translate="no">LOCATION_ID</var>：線上商店所在的區域，例如 `us-central1`。

- <var translate="no">PROJECT_ID</var>：您的專案 ID。

- <var translate="no">FEATUREONLINESTORE_NAME</var>：包含特徵檢視的線上商店名稱。

- <var translate="no">FEATUREVIEW_NAME</var>：您要從中供應特徵值的特徵檢視名稱。

- <var translate="no">ENTITY_ID</var>：您要從中供應最新特徵值的特徵記錄中 ID 資料欄的值。

- <var translate="no">FORMAT</var>：選用：您要用來擷取特徵值的格式。支援的格式包括 JSON 鍵值配對與 proto `Struct` 格式。請注意，proto `Struct` 格式不支援位元組特徵值類型。如果您想擷取格式化為位元組的特徵值，請使用 JSON 作為回應格式。

> [!NOTE]
> **注意：** 如果您在同步失敗後遇到供應錯誤，請聯絡 [Support](https://cloud.google.com/support-hub)。

## 後續步驟

- 瞭解如何[同步特徵檢視的資料](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/sync-data.md.txt)。

- 瞭解如何[更新線上商店](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/update-onlinestore.md.txt)。
