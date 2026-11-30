---
title: "方法：projects.locations.featurestores.entityTypes.importFeatureValues"
original_title: "Method: projects.locations.featurestores.entityTypes.importFeatureValues"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featurestores.entityTypes/importFeatureValues"
lastmod: "2026-10-22T16:02:42+00:00"
---

**完整名稱**：projects.locations.featurestores.entityTypes.importFeatureValues

將特徵值從來源儲存空間匯入 Featurestore。

匯入進度可透過傳回的作業追蹤。作業標示為成功完成後，保證後續的讀取作業可以看到匯入的特徵。

若匯入作業失敗，讀取與匯出傳回的特徵值可能不一致。若需要一致性，呼叫者必須再次重試相同的匯入請求，並等待新傳回的作業標示為成功完成。

呼叫者也可能造成不一致的情況。

- 匯入的來源資料中，同一實體 ID 與時間戳記有多個不同的特徵值。
- 匯入期間修改了來源。包括新增、更新或移除來源資料及／或中繼資料。更新中繼資料的範例包括但不限於變更儲存位置、儲存類別或保留政策。
- 線上服務叢集佈建不足。

### 端點

post `https://{service-endpoint}/v1beta1/{entityType}:importFeatureValues`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`entityType` `string` 必填。要匯入值的特徵所屬 EntityType 群組的資源名稱。格式：`projects/{project}/locations/{location}/featurestores/{featurestore}/entityTypes/{entityType}`

### 請求主體

請求主體包含下列結構的資料：
欄位 `entityIdField` `string` 存放實體 ID 的來源資料欄。若未提供，實體 ID 會從名為 entity_id 的資料欄擷取。
`featureSpecs[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featurestores.entityTypes/importFeatureValues#FeatureSpec`)`` 必填。定義要從實體匯入哪些特徵值的規格。若未提供 featureSpecs，請求會失敗；同一特徵不得有多個 featureSpecs。
`disableOnlineServing` `boolean` 若設定此值，資料不會匯入以供線上服務使用。這通常用於回填，屆時特徵產生時間戳記不在線上服務所需的時間戳記範圍內。
`workerCount` `integer` 指定用於將資料寫入 Featurestore 的工作器數量。請考量為達到所需的匯入輸送量且不干擾線上服務而需要的線上服務容量。值必須為正數，且小於或等於 100。若未設定，預設使用 1 個工作器。數量較少可確保對線上服務效能的影響降至最低。
`disableIngestionAnalysis` `boolean` 若為 true，API 不會啟動擷取分析管線。
`source` `Union type` 來源資料的詳細資訊，包括儲存位置與格式。以下是互斥欄位清單。在回應中最多只會設定其中一個欄位：`avroSource` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featurestores.entityTypes/importFeatureValues#AvroSource`)`` `bigquerySource` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/BigQuerySource`)`` `csvSource` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/CsvSource`)`` 互斥欄位清單結束。`feature_time_source` `Union type` 各實體所有特徵值的特徵時間戳記來源。時間戳記必須對齊至毫秒。以下是互斥欄位清單。在回應中最多只會設定其中一個欄位：`featureTimeField` `string` 存放各實體所有特徵值之特徵時間戳記的來源資料欄。
`featureTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 所有要匯入實體的單一特徵時間戳記。時間戳記的精確度不得高於毫秒。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的偏移量也可以接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
互斥欄位清單結束。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Operation` 的執行個體。

### IAM 權限

在 `entityType` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.entityTypes.importFeatureValues`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。

## AvroSource

Avro 輸入內容的儲存詳細資訊。
欄位 `gcsSource` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/GcsSource`)`` 必填。Google Cloud Storage 位置。

| JSON 表示法 |
|---|
| ``` { "gcsSource": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/GcsSource`) } } ``` |

## FeatureSpec

定義要匯入的特徵值。
欄位 `id` `string` 必填。要匯入值的特徵 ID。此特徵必須存在於目標 EntityType，否則請求會失敗。
`sourceField` `string` 要取得特徵值的來源資料欄。若未設定，會使用與特徵 ID 同名的資料欄。

| JSON 表示法 |
|---|
| ``` { "id": string, "sourceField": string } ``` |
