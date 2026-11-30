---
title: "方法：projects.locations.featurestores.batchReadFeatureValues"
original_title: "Method: projects.locations.featurestores.batchReadFeatureValues"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featurestores/batchReadFeatureValues"
lastmod: "2026-10-22T16:02:47+00:00"
---

**完整名稱**：projects.locations.featurestores.batchReadFeatureValues

從 Featurestore 批次讀取特徵值。

此 API 支援批次讀取特徵值，批次中的每個讀取執行個體可讀取一個或多個 EntityType 之實體的特徵值。系統保證每個讀取執行個體的特徵值在各執行個體讀取時間戳記當下的時間點正確性。

### 端點

post `https://{service-endpoint}/v1beta1/{featurestore}:batchReadFeatureValues`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`featurestore` `string` 必填。要查詢特徵值的 Featurestore 資源名稱。格式：`projects/{project}/locations/{location}/featurestores/{featurestore}`

### 請求主體

請求主體包含下列結構的資料：
欄位 `destination` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FeatureValueDestination`)`` 必填。指定輸出位置與格式。
`passThroughFields[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featurestores/batchReadFeatureValues#PassThroughField`)`` 非空時，\*_read_instances 來源中指定的欄位會原樣聯結至輸出中，此外還包括來自 Featurestore 實體的那些欄位。

若為 BigQuery 來源，傳遞值的類型會自動推斷。若為 CSV 來源，傳遞值會以不透明位元組傳遞。
`entityTypeSpecs[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featurestores/batchReadFeatureValues#EntityTypeSpec`)`` 必填。指定要讀取其值的特徵所屬 EntityType 分組與設定。
`startTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 選填。排除特徵產生時間戳記早於此時間戳記的特徵值。若未設定，則擷取 feature Store 中保留的最舊值。若有時間戳記，其精確度不得高於毫秒。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。除了 "Z" 以外的偏移量也可以接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`read_option` `Union type` 以下是互斥欄位清單。在回應中最多只會設定其中一個欄位：`csvReadInstances` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/CsvSource`)`` 每個讀取執行個體恰好包含一個讀取時間戳記，以及一個或多個實體 ID，用於識別所請求特徵所屬對應 EntityType 的實體。

每個輸出執行個體包含所請求實體在讀取時間當下的特徵值，串連在一起。

讀取執行個體範例可能是 `foo_entity_id, bar_entity_id,
2020-01-01T10:00:00.123Z`。

輸出執行個體範例可能是 `foo_entity_id, bar_entity_id,
2020-01-01T10:00:00.123Z, foo_entity_feature1_value,
bar_entity_feature2_value`。

每個讀取執行個體中的時間戳記必須對齊至毫秒。

`csvReadInstances` 是儲存在純文字 CSV 檔案中的讀取執行個體。標頭應為：\[ENTITY_TYPE_ID1\], \[ENTITY_TYPE_ID2\], ..., timestamp

資料欄可以是任何順序。

時間戳記資料欄中的值必須使用 RFC 3339 格式，例如 `2012-07-30T10:43:17.123Z`。
`bigqueryReadInstances` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/BigQuerySource`)`` 與 csvReadInstances 類似，但來源為 BigQuery。
互斥欄位清單結束。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Operation` 的執行個體。

### IAM 權限

在 `featurestore` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.featurestores.batchReadFeatureValues`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。

## PassThroughField

描述 read_instance 來源中的傳遞欄位。
欄位 `fieldName` `string` 必填。CSV 標頭中的欄位名稱，或 BigQuery 資料表中的資料欄名稱。命名限制與 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureGroups.features#Feature.FIELDS.name` 相同。

| JSON representation |
|---|
| ``` { "fieldName": string } ``` |

## EntityTypeSpec

選取 EntityType 的特徵以讀取其值，並指定讀取設定。
欄位 `entityTypeId` `string` 必填。要選取特徵的 EntityType ID。EntityType ID 是在建立 EntityType 時指定的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featurestores.entityTypes/create#body.QUERY_PARAMETERS.entity_type_id`。
`featureSelector` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FeatureSelector`)`` 必填。選擇要從 EntityType 讀取哪些特徵值的選取器。
`settings[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/DestinationFeatureSetting`)`` 批次讀取的逐特徵設定。

| JSON representation |
|---|
| ``` { "entityTypeId": string, "featureSelector": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FeatureSelector`) }, "settings": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/DestinationFeatureSetting`) } ] } ``` |
