---
title: "方法：projects.locations.featureOnlineStores.featureViews.directWrite"
original_title: "Method: projects.locations.featureOnlineStores.featureViews.directWrite"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews/directWrite"
lastmod: "2026-10-22T16:02:47+00:00"
---

**完整名稱**：projects.locations.featureOnlineStores.featureViews.directWrite

可直接將特徵值寫入特徵檢視的雙向串流 RPC。請求與回應之間可能沒有一對一的對應關係，且回應可能會亂序傳回以降低延遲。

### 端點

post `https://{service-endpoint}/v1beta1/{featureView}:directWrite`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`featureView` `string` FeatureView 資源格式 `projects/{project}/locations/{location}/featureOnlineStores/{featureOnlineStore}/featureViews/{featureView}`

### 請求主體

請求主體包含下列結構的資料：
欄位 `dataKeyAndFeatureValues[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews/directWrite#DataKeyAndFeatureValues`)`` 必填。資料鍵與相關聯的特徵值。

### 回應主體

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews/directWrite#google.cloud.aiplatform.v1beta1.FeatureOnlineStoreService.FeatureViewDirectWrite` 的回應訊息。

若成功，回應主體包含下列結構的資料：
欄位 `status` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Status`)`` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews/directWrite#body.FeatureViewDirectWriteResponse.FIELDS.write_responses` 所列資料鍵的回應狀態。

錯誤僅適用於列出的資料鍵，串流將保持開啟，以接受進一步的 \[FeatureOnlineStoreService.FeatureViewDirectWriteRequest\]\[\] 請求。

單一請求的部分失敗（例如請求中前 10 個鍵失敗，其餘鍵成功）可能會產生多個回應：成功的請求鍵會有一個回應，失敗的請求鍵也會有一個回應。
`writeResponses[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews/directWrite#WriteResponse`)`` 各個鍵的寫入詳細資訊。如果狀態不是 OK，`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews/directWrite#WriteResponse.FIELDS.data_key` 會包含發生錯誤的鍵，但不會包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews/directWrite#WriteResponse.FIELDS.online_store_write_time`。

| JSON 表示法 |
|---|
| ``` { "status": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Status`) }, "writeResponses": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews/directWrite#WriteResponse`) } ] } ``` |

### IAM 權限

在 `featureView` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.featureViews.directWrite`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。

## DataKeyAndFeatureValues

要寫入特徵檢視的資料鍵與相關聯的特徵值。
欄位 `dataKey` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FeatureViewDataKey`)`` 資料鍵。
`features[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews/directWrite#Feature`)`` 要寫入的特徵清單。

| JSON 表示法 |
|---|
| ``` { "dataKey": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FeatureViewDataKey`) }, "features": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews/directWrite#Feature`) } ] } ``` |

## Feature

特徵名稱 \& 值配對。
欄位 `name` `string` 特徵簡稱。
`data_oneof` `Union type` 要寫入的特徵值資料。以下是互斥欄位清單。在回應中最多只會設定其中一個欄位：`value` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FeatureValue`)`` 特徵值。使用者提供的時間戳記可設定於 `FeatureValue.metadata.generate_time` 欄位。
`valueAndTimestamp` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews/directWrite#FeatureValueAndTimestamp`)`` 特徵值與時間戳記。
互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { "name": string, // data_oneof "value": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FeatureValue`) }, "valueAndTimestamp": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews/directWrite#FeatureValueAndTimestamp`) } // Union type } ``` |

## FeatureValueAndTimestamp

特徵值與時間戳記。
欄位 `value` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FeatureValue`)`` 特徵值。
`timestamp` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 要與此值一同儲存的特徵時間戳記。若未設定，特徵存放區伺服器會在收到寫入請求時產生時間戳記。

使用 RFC 3339，產生的輸出一定會以 Z 為準進行正規化，並使用 0、3、6 或 9 位小數位數。除了 "Z" 以外的偏移量也可以接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。

| JSON 表示法 |
|---|
| ``` { "value": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FeatureValue`) }, "timestamp": string } ``` |

## WriteResponse

各個鍵的寫入詳細資訊。
欄位 `dataKey` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FeatureViewDataKey`)`` 此寫入回應與哪個鍵相關聯。
`onlineStoreWriteTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 特徵值寫入線上商店的時間。如果 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews/directWrite#body.FeatureViewDirectWriteResponse.FIELDS.status` 不是 OK，就不會填入此欄位。

使用 RFC 3339，產生的輸出一定會以 Z 為準進行正規化，並使用 0、3、6 或 9 位小數位數。除了 "Z" 以外的偏移量也可以接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。

| JSON 表示法 |
|---|
| ``` { "dataKey": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FeatureViewDataKey`) }, "onlineStoreWriteTime": string } ``` |
