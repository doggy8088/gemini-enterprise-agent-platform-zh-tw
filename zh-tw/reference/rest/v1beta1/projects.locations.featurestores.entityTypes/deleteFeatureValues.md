---
title: "方法：projects.locations.featurestores.entityTypes.deleteFeatureValues"
original_title: "Method: projects.locations.featurestores.entityTypes.deleteFeatureValues"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featurestores.entityTypes/deleteFeatureValues"
lastmod: "2026-10-22T16:02:32+00:00"
---

**完整名稱**：projects.locations.featurestores.entityTypes.deleteFeatureValues

從 Featurestore 刪除特徵值。

刪除進度由傳回的作業追蹤。在作業標示為成功完成後，保證已刪除的特徵值對後續的讀取作業不可見。

如果刪除特徵值作業失敗，讀取與匯出傳回的特徵值可能不一致。如果需要一致性，呼叫端必須再次重試相同的刪除請求，並等到傳回的新作業標示為成功完成。

### 端點

post `https://{service-endpoint}/v1beta1/{entityType}:deleteFeatureValues`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`entityType` `string` 必填。彙整要刪除其值的 Feature 的 EntityType 之資源名稱。格式：`projects/{project}/locations/{location}/featurestores/{featurestore}/entityTypes/{entityType}`

### 請求主體

請求主體包含下列結構的資料：
欄位 `DeleteOption` `Union type` 定義用於選取要刪除的特徵值的選項。以下是互斥欄位清單。在回應中最多只會設定其中一個欄位：`selectEntity` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featurestores.entityTypes/deleteFeatureValues#SelectEntity`)`` 透過指定實體來選取要刪除的特徵值。
`selectTimeRangeAndFeature` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featurestores.entityTypes/deleteFeatureValues#SelectTimeRangeAndFeature`)`` 透過指定時間範圍與特徵來選取要刪除的特徵值。
互斥欄位清單結束。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Operation` 的執行個體。

### IAM 權限

在 `entityType` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.entityTypes.deleteFeatureValues`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。

## SelectEntity

用於選取實體的訊息。如果選取了實體 ID，對應到該實體 ID 的所有特徵值都會被刪除，包括 entityId。
欄位 `entityIdSelector` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featurestores.entityTypes/deleteFeatureValues#EntityIdSelector`)`` 必填。用於選取要從 EntityType 刪除其值的實體 ID 之特徵值的選取器。

| JSON 表示法 |
|---|
| ``` { "entityIdSelector": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featurestores.entityTypes/deleteFeatureValues#EntityIdSelector`) } } ``` |

## EntityIdSelector

entityId 的選取器。從指定的來源取得 ID。
欄位 `entityIdField` `string` 存放實體 ID 的來源資料欄。如果未提供，則從名為 entity_id 的資料欄擷取實體 ID。
`EntityIdsSource` `Union type` 來源資料的詳細資訊，包括儲存位置與格式。以下是互斥欄位清單。在回應中最多只會設定其中一個欄位：`csvSource` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/CsvSource`)`` Csv 的來源
互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { "entityIdField": string, // EntityIdsSource "csvSource": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/CsvSource`) } // Union type } ``` |

## SelectTimeRangeAndFeature

用於選取時間範圍與特徵的訊息。在包含式時間範圍內產生的所選特徵值將會被刪除。使用此選項會永久刪除指定時間範圍內指定特徵 ID 的特徵值。這可能包括線上儲存空間中的資料。如果您想保留線上儲存空間中任何已刪除的歷史資料，必須重新擷取。
欄位 `timeRange` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/Interval`)`` 必填。選取在半包含式時間範圍內產生的特徵。時間範圍下限包含、上限不包含。
`featureSelector` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FeatureSelector`)`` 必填。用於選取要從 EntityType 刪除哪些特徵值的選取器。
`skipOnlineStorageDelete` `boolean` 如果設定，資料將不會從線上儲存空間刪除。當時間範圍早於線上儲存空間中的資料時，將此值設為 true 可讓刪除作業對線上服務沒有影響。

| JSON 表示法 |
|---|
| ``` { "timeRange": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/Interval`) }, "featureSelector": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FeatureSelector`) }, "skipOnlineStorageDelete": boolean } ``` |
