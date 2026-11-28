---
title: "稽核記錄"
original_title: "Audit Logging"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/audit-logging"
lastmod: "2026-11-25T11:28:48+00:00"
---

Agent Retrieval 的 Cloud Audit Logs 可讓您追蹤資源上的管理與
資料存取操作，協助您監控存取與設定變更。您可以在 Logs Explorer 中查詢這些記錄，並
查看哪些 Agent Retrieval API 方法會產生 Cloud Audit Logs。

如需 Cloud Audit Logs 的更多資訊，
請參閱下列文件：

- [稽核記錄的類型](https://docs.cloud.google.com/logging/docs/audit.md.txt#types)
- [稽核記錄條目結構](https://docs.cloud.google.com/logging/docs/audit.md.txt#audit_log_entry_structure)
- [儲存與轉送稽核記錄](https://docs.cloud.google.com/logging/docs/audit.md.txt#storing_and_routing_audit_logs)
- [Cloud Logging 定價摘要](https://docs.cloud.google.com/stackdriver/pricing#logs-pricing-summary)
- [啟用 Data Access 稽核記錄](https://docs.cloud.google.com/logging/docs/audit/configure-data-access.md.txt)

<br />

## 服務名稱

如要查看 Agent Retrieval 稽核記錄，請按照下列步驟操作：

1. 在 Google Cloud 主控台中，前往 Logs Explorer 頁面：

   [前往 Logs Explorer](https://console.cloud.google.com/logs/query)
2. 將下列查詢複製並貼上至 Logs Explorer 的 **Query** 欄位，
   然後按一下 **Run query**。

   ```
       protoPayload.serviceName="vectorsearch.googleapis.com"
     
   ```

## 依權限類型分類的方法

每個 IAM 權限都有一個 `type` 屬性，其值為列舉，
可以是四個值之一：`ADMIN_READ`、`ADMIN_WRITE`、
`DATA_READ` 或 `DATA_WRITE`。當您呼叫方法時，
Agent Retrieval 產生的稽核記錄類別，取決於
執行該方法所需權限的 `type` 屬性。

需要 IAM 權限且其 `type` 屬性值為
`DATA_READ`、`DATA_WRITE` 或 `ADMIN_READ` 的方法，會產生
[Data Access](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access) 稽核記錄。

需要 IAM 權限且其 `type` 屬性值為
`ADMIN_WRITE` 的方法，會產生
[Admin Activity](https://docs.cloud.google.com/logging/docs/audit.md.txt#admin-activity) 稽核記錄。
下列清單中標示 (LRO) 的 API 方法是長時間執行作業 (LRO)。這些方法通常會產生兩筆稽核記錄條目：一筆在作業開始時產生，另一筆在作業結束時產生。如需更多資訊，請參閱 [Audit logs for long-running operations](https://docs.cloud.google.com/logging/docs/audit/understanding-audit-logs.md.txt#lro)。

| 權限類型 | 方法 |
|---|---|
| `ADMIN_READ` | `google.cloud.vectorsearch.v1.VectorSearchService.GetCollection` `google.cloud.vectorsearch.v1.VectorSearchService.GetIndex` `google.cloud.vectorsearch.v1.VectorSearchService.ListCollections` `google.cloud.vectorsearch.v1.VectorSearchService.ListIndexes` `google.cloud.vectorsearch.v1alpha.VectorSearchService.GetCollection` `google.cloud.vectorsearch.v1alpha.VectorSearchService.GetIndex` `google.cloud.vectorsearch.v1alpha.VectorSearchService.ListCollections` `google.cloud.vectorsearch.v1alpha.VectorSearchService.ListIndexes` `google.cloud.vectorsearch.v1beta.VectorSearchService.GetCollection` `google.cloud.vectorsearch.v1beta.VectorSearchService.GetIndex` `google.cloud.vectorsearch.v1beta.VectorSearchService.ListCollections` `google.cloud.vectorsearch.v1beta.VectorSearchService.ListIndexes` `google.longrunning.Operations.GetOperation` `google.longrunning.Operations.ListOperations` |
| `ADMIN_WRITE` | `google.cloud.vectorsearch.v1.VectorSearchService.CreateCollection` (LRO) `google.cloud.vectorsearch.v1.VectorSearchService.CreateIndex` (LRO) `google.cloud.vectorsearch.v1.VectorSearchService.DeleteCollection` (LRO) `google.cloud.vectorsearch.v1.VectorSearchService.DeleteIndex` (LRO) `google.cloud.vectorsearch.v1.VectorSearchService.UpdateCollection` (LRO) `google.cloud.vectorsearch.v1.VectorSearchService.UpdateIndex` (LRO) `google.cloud.vectorsearch.v1alpha.DataStoreService.UpdateDataStore` (LRO) `google.cloud.vectorsearch.v1alpha.VectorSearchService.CreateCollection` (LRO) `google.cloud.vectorsearch.v1alpha.VectorSearchService.CreateIndex` (LRO) `google.cloud.vectorsearch.v1alpha.VectorSearchService.DeleteCollection` (LRO) `google.cloud.vectorsearch.v1alpha.VectorSearchService.DeleteIndex` (LRO) `google.cloud.vectorsearch.v1alpha.VectorSearchService.UpdateCollection` (LRO) `google.cloud.vectorsearch.v1alpha.VectorSearchService.UpdateIndex` (LRO) `google.cloud.vectorsearch.v1beta.DataStoreService.UpdateDataStore` (LRO) `google.cloud.vectorsearch.v1beta.VectorSearchService.CreateCollection` (LRO) `google.cloud.vectorsearch.v1beta.VectorSearchService.CreateIndex` (LRO) `google.cloud.vectorsearch.v1beta.VectorSearchService.DeleteCollection` (LRO) `google.cloud.vectorsearch.v1beta.VectorSearchService.DeleteIndex` (LRO) `google.cloud.vectorsearch.v1beta.VectorSearchService.UpdateCollection` (LRO) `google.cloud.vectorsearch.v1beta.VectorSearchService.UpdateIndex` (LRO) `google.longrunning.Operations.CancelOperation` `google.longrunning.Operations.DeleteOperation` |
| `DATA_READ` | `google.cloud.vectorsearch.v1.DataObjectSearchService.AggregateDataObjects` `google.cloud.vectorsearch.v1.DataObjectSearchService.BatchSearchDataObjects` `google.cloud.vectorsearch.v1.DataObjectSearchService.QueryDataObjects` `google.cloud.vectorsearch.v1.DataObjectSearchService.SearchDataObjects` `google.cloud.vectorsearch.v1.DataObjectService.GetDataObject` `google.cloud.vectorsearch.v1.VectorSearchService.ExportDataObjects` (LRO) `google.cloud.vectorsearch.v1alpha.DataObjectSearchService.AggregateDataObjects` `google.cloud.vectorsearch.v1alpha.DataObjectSearchService.BatchSearchDataObjects` `google.cloud.vectorsearch.v1alpha.DataObjectSearchService.QueryDataObjects` `google.cloud.vectorsearch.v1alpha.DataObjectSearchService.SearchDataObjects` `google.cloud.vectorsearch.v1alpha.DataObjectService.GetDataObject` `google.cloud.vectorsearch.v1alpha.DocumentService.GetDocument` `google.cloud.vectorsearch.v1alpha.DocumentService.ListDocuments` `google.cloud.vectorsearch.v1alpha.VectorSearchService.ExportDataObjects` (LRO) `google.cloud.vectorsearch.v1beta.DataObjectSearchService.AggregateDataObjects` `google.cloud.vectorsearch.v1beta.DataObjectSearchService.BatchSearchDataObjects` `google.cloud.vectorsearch.v1beta.DataObjectSearchService.QueryDataObjects` `google.cloud.vectorsearch.v1beta.DataObjectSearchService.SearchDataObjects` `google.cloud.vectorsearch.v1beta.DataObjectService.GetDataObject` `google.cloud.vectorsearch.v1beta.DocumentService.GetDocument` `google.cloud.vectorsearch.v1beta.DocumentService.ListDocuments` `google.cloud.vectorsearch.v1beta.VectorSearchService.ExportDataObjects` (LRO) |
| `DATA_WRITE` | `google.cloud.vectorsearch.v1.DataObjectService.BatchCreateDataObjects` `google.cloud.vectorsearch.v1.DataObjectService.BatchDeleteDataObjects` `google.cloud.vectorsearch.v1.DataObjectService.BatchUpdateDataObjects` `google.cloud.vectorsearch.v1.DataObjectService.CreateDataObject` `google.cloud.vectorsearch.v1.DataObjectService.DeleteDataObject` `google.cloud.vectorsearch.v1.DataObjectService.UpdateDataObject` `google.cloud.vectorsearch.v1.VectorSearchService.ImportDataObjects` (LRO) `google.cloud.vectorsearch.v1alpha.DataObjectService.BatchCreateDataObjects` `google.cloud.vectorsearch.v1alpha.DataObjectService.BatchDeleteDataObjects` `google.cloud.vectorsearch.v1alpha.DataObjectService.BatchUpdateDataObjects` `google.cloud.vectorsearch.v1alpha.DataObjectService.CreateDataObject` `google.cloud.vectorsearch.v1alpha.DataObjectService.DeleteDataObject` `google.cloud.vectorsearch.v1alpha.DataObjectService.UpdateDataObject` `google.cloud.vectorsearch.v1alpha.VectorSearchService.ImportDataObjects` (LRO) `google.cloud.vectorsearch.v1beta.DataObjectService.BatchCreateDataObjects` `google.cloud.vectorsearch.v1beta.DataObjectService.BatchDeleteDataObjects` `google.cloud.vectorsearch.v1beta.DataObjectService.BatchUpdateDataObjects` `google.cloud.vectorsearch.v1beta.DataObjectService.CreateDataObject` `google.cloud.vectorsearch.v1beta.DataObjectService.DeleteDataObject` `google.cloud.vectorsearch.v1beta.DataObjectService.UpdateDataObject` `google.cloud.vectorsearch.v1beta.VectorSearchService.ImportDataObjects` (LRO) |

## API 介面稽核記錄

如需瞭解每個方法如何評估權限、以及評估哪些權限，
請參閱 Agent Retrieval 的 Identity and Access Management 文件。

### `google.cloud.vectorsearch.v1.DataObjectSearchService`

下列稽核記錄與屬於以下服務的方法相關聯：
`google.cloud.vectorsearch.v1.DataObjectSearchService`.

#### `AggregateDataObjects`

- **方法**： `google.cloud.vectorsearch.v1.DataObjectSearchService.AggregateDataObjects`  
- **稽核記錄類型**：[資料存取](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access)  
- **權限**：
  - `vectorsearch.dataObjects.query - DATA_READ`
- **方法是否為長時間執行或串流操作**：否。  
- **此方法的篩選條件**： `
  protoPayload.methodName="google.cloud.vectorsearch.v1.DataObjectSearchService.AggregateDataObjects"
  `  

#### `BatchSearchDataObjects`

- **方法**： `google.cloud.vectorsearch.v1.DataObjectSearchService.BatchSearchDataObjects`  
- **稽核記錄類型**：[資料存取](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access)  
- **權限**：
  - `vectorsearch.dataObjects.search - DATA_READ`
- **方法是否為長時間執行或串流操作**：否。  
- **此方法的篩選條件**： `
  protoPayload.methodName="google.cloud.vectorsearch.v1.DataObjectSearchService.BatchSearchDataObjects"
  `  

#### `QueryDataObjects`

- **方法**： `google.cloud.vectorsearch.v1.DataObjectSearchService.QueryDataObjects`  
- **稽核記錄類型**：[資料存取](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access)  
- **權限**：
  - `vectorsearch.dataObjects.query - DATA_READ`
- **方法是否為長時間執行或串流操作**：否。  
- **此方法的篩選條件**： `
  protoPayload.methodName="google.cloud.vectorsearch.v1.DataObjectSearchService.QueryDataObjects"
  `  

#### `SearchDataObjects`

- **方法**： `google.cloud.vectorsearch.v1.DataObjectSearchService.SearchDataObjects`  
- **稽核記錄類型**：[資料存取](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access)  
- **權限**：
  - `vectorsearch.dataObjects.search - DATA_READ`
- **方法是否為長時間執行或串流操作**：否。  
- **此方法的篩選條件**： `
  protoPayload.methodName="google.cloud.vectorsearch.v1.DataObjectSearchService.SearchDataObjects"
  `  

### `google.cloud.vectorsearch.v1.DataObjectService`

下列稽核記錄與屬於以下服務的方法相關聯：
`google.cloud.vectorsearch.v1.DataObjectService`.

#### `BatchCreateDataObjects`

- **方法**： `google.cloud.vectorsearch.v1.DataObjectService.BatchCreateDataObjects`  
- **稽核記錄類型**：[資料存取](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access)  
- **權限**：
  - `vectorsearch.dataObjects.create - DATA_WRITE`
- **方法是否為長時間執行或串流操作**：否。  
- **此方法的篩選條件**： `
  protoPayload.methodName="google.cloud.vectorsearch.v1.DataObjectService.BatchCreateDataObjects"
  `  

#### `BatchDeleteDataObjects`

- **方法**： `google.cloud.vectorsearch.v1.DataObjectService.BatchDeleteDataObjects`  
- **稽核記錄類型**：[資料存取](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access)  
- **權限**：
  - `vectorsearch.dataObjects.delete - DATA_WRITE`
- **方法是否為長時間執行或串流操作**：否。  
- **此方法的篩選條件**： `
  protoPayload.methodName="google.cloud.vectorsearch.v1.DataObjectService.BatchDeleteDataObjects"
  `  

#### `BatchUpdateDataObjects`

- **方法**： `google.cloud.vectorsearch.v1.DataObjectService.BatchUpdateDataObjects`  
- **稽核記錄類型**：[資料存取](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access)  
- **權限**：
  - `vectorsearch.dataObjects.update - DATA_WRITE`
- **方法是否為長時間執行或串流操作**：否。  
- **此方法的篩選條件**： `
  protoPayload.methodName="google.cloud.vectorsearch.v1.DataObjectService.BatchUpdateDataObjects"
  `  

#### `CreateDataObject`

- **方法**： `google.cloud.vectorsearch.v1.DataObjectService.CreateDataObject`  
- **稽核記錄類型**：[資料存取](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access)  
- **權限**：
  - `vectorsearch.dataObjects.create - DATA_WRITE`
- **方法是否為長時間執行或串流操作**：否。  
- **此方法的篩選條件**： `
  protoPayload.methodName="google.cloud.vectorsearch.v1.DataObjectService.CreateDataObject"
  `  

#### `DeleteDataObject`

- **方法**： `google.cloud.vectorsearch.v1.DataObjectService.DeleteDataObject`  
- **稽核記錄類型**：[資料存取](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access)  
- **權限**：
  - `vectorsearch.dataObjects.delete - DATA_WRITE`
- **方法是否為長時間執行或串流操作**：否。  
- **此方法的篩選條件**： `
  protoPayload.methodName="google.cloud.vectorsearch.v1.DataObjectService.DeleteDataObject"
  `  

#### `GetDataObject`

- **方法**： `google.cloud.vectorsearch.v1.DataObjectService.GetDataObject`  
- **稽核記錄類型**：[資料存取](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access)  
- **權限**：
  - `vectorsearch.dataObjects.get - DATA_READ`
- **方法是否為長時間執行或串流操作**：否。  
- **此方法的篩選條件**： `
  protoPayload.methodName="google.cloud.vectorsearch.v1.DataObjectService.GetDataObject"
  `  

#### `UpdateDataObject`

- **方法**： `google.cloud.vectorsearch.v1.DataObjectService.UpdateDataObject`  
- **稽核記錄類型**：[資料存取](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access)  
- **權限**：
  - `vectorsearch.dataObjects.update - DATA_WRITE`
- **方法是否為長時間執行或串流操作**：否。  
- **此方法的篩選條件**： `
  protoPayload.methodName="google.cloud.vectorsearch.v1.DataObjectService.UpdateDataObject"
  `  

### `google.cloud.vectorsearch.v1.VectorSearchService`

下列稽核記錄與屬於以下服務的方法相關聯：
`google.cloud.vectorsearch.v1.VectorSearchService`.

#### `CreateCollection`

- **方法**： `google.cloud.vectorsearch.v1.VectorSearchService.CreateCollection`  
- **稽核記錄類型**：[管理員活動](https://docs.cloud.google.com/logging/docs/audit.md.txt#admin-activity)  
- **權限**：
  - `vectorsearch.collections.create - ADMIN_WRITE`
- **方法是否為長時間執行或串流操作**：[**長時間執行作業**](https://docs.cloud.google.com/logging/docs/audit/understanding-audit-logs.md.txt#lro)   
- **此方法的篩選條件**： `
  protoPayload.methodName="google.cloud.vectorsearch.v1.VectorSearchService.CreateCollection"
  `  

#### `CreateIndex`

- **方法**： `google.cloud.vectorsearch.v1.VectorSearchService.CreateIndex`  
- **稽核記錄類型**：[管理員活動](https://docs.cloud.google.com/logging/docs/audit.md.txt#admin-activity)  
- **權限**：
  - `vectorsearch.indexes.create - ADMIN_WRITE`
- **方法是否為長時間執行或串流操作**：[**長時間執行作業**](https://docs.cloud.google.com/logging/docs/audit/understanding-audit-logs.md.txt#lro)   
- **此方法的篩選條件**： `
  protoPayload.methodName="google.cloud.vectorsearch.v1.VectorSearchService.CreateIndex"
  `  

#### `DeleteCollection`

- **方法**： `google.cloud.vectorsearch.v1.VectorSearchService.DeleteCollection`  
- **稽核記錄類型**：[管理員活動](https://docs.cloud.google.com/logging/docs/audit.md.txt#admin-activity)  
- **權限**：
  - `vectorsearch.indexes.delete - ADMIN_WRITE`
- **方法是否為長時間執行或串流操作**：[**長時間執行作業**](https://docs.cloud.google.com/logging/docs/audit/understanding-audit-logs.md.txt#lro)   
- **此方法的篩選條件**： `
  protoPayload.methodName="google.cloud.vectorsearch.v1.VectorSearchService.DeleteCollection"
  `  

#### `DeleteIndex`

- **方法**： `google.cloud.vectorsearch.v1.VectorSearchService.DeleteIndex`  
- **稽核記錄類型**：[管理員活動](https://docs.cloud.google.com/logging/docs/audit.md.txt#admin-activity)  
- **權限**：
  - `vectorsearch.indexes.delete - ADMIN_WRITE`
- **方法是否為長時間執行或串流操作**：[**長時間執行作業**](https://docs.cloud.google.com/logging/docs/audit/understanding-audit-logs.md.txt#lro)   
- **此方法的篩選條件**： `
  protoPayload.methodName="google.cloud.vectorsearch.v1.VectorSearchService.DeleteIndex"
  `  

#### `ExportDataObjects`

- **方法**： `google.cloud.vectorsearch.v1.VectorSearchService.ExportDataObjects`  
- **稽核記錄類型**：[資料存取](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access)  
- **權限**：
  - `vectorsearch.dataObjects.export - DATA_READ`
- **方法是否為長時間執行或串流操作**：[**長時間執行作業**](https://docs.cloud.google.com/logging/docs/audit/understanding-audit-logs.md.txt#lro)   
- **此方法的篩選條件**： `
  protoPayload.methodName="google.cloud.vectorsearch.v1.VectorSearchService.ExportDataObjects"
  `  

#### `GetCollection`

- **方法**： `google.cloud.vectorsearch.v1.VectorSearchService.GetCollection`  
- **稽核記錄類型**：[資料存取](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access)  
- **權限**：
  - `vectorsearch.collections.get - ADMIN_READ`
- **方法是否為長時間執行或串流操作**：否。  
- **此方法的篩選條件**： `
  protoPayload.methodName="google.cloud.vectorsearch.v1.VectorSearchService.GetCollection"
  `  

#### `GetIndex`

- **方法**： `google.cloud.vectorsearch.v1.VectorSearchService.GetIndex`  
- **稽核記錄類型**：[資料存取](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access)  
- **權限**：
  - `vectorsearch.indexes.get - ADMIN_READ`
- **方法是否為長時間執行或串流操作**：否。  
- **此方法的篩選條件**： `
  protoPayload.methodName="google.cloud.vectorsearch.v1.VectorSearchService.GetIndex"
  `  

#### `ImportDataObjects`

- **方法**： `google.cloud.vectorsearch.v1.VectorSearchService.ImportDataObjects`  
- **稽核記錄類型**：[資料存取](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access)  
- **權限**：
  - `vectorsearch.dataObjects.import - DATA_WRITE`
- **方法是否為長時間執行或串流操作**：[**長時間執行作業**](https://docs.cloud.google.com/logging/docs/audit/understanding-audit-logs.md.txt#lro)   
- **此方法的篩選條件**： `
  protoPayload.methodName="google.cloud.vectorsearch.v1.VectorSearchService.ImportDataObjects"
  `  

#### `ListCollections`

- **方法**： `google.cloud.vectorsearch.v1.VectorSearchService.ListCollections`  
- **稽核記錄類型**：[資料存取](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access)  
- **權限**：
  - `vectorsearch.collections.list - ADMIN_READ`
- **方法是否為長時間執行或串流操作**：否。  
- **此方法的篩選條件**： `
  protoPayload.methodName="google.cloud.vectorsearch.v1.VectorSearchService.ListCollections"
  `  

#### `ListIndexes`

- **方法**： `google.cloud.vectorsearch.v1.VectorSearchService.ListIndexes`  
- **稽核記錄類型**：[資料存取](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access)  
- **權限**：
  - `vectorsearch.indexes.list - ADMIN_READ`
- **方法是否為長時間執行或串流操作**：否。  
- **此方法的篩選條件**： `
  protoPayload.methodName="google.cloud.vectorsearch.v1.VectorSearchService.ListIndexes"
  `  

#### `UpdateCollection`

- **方法**： `google.cloud.vectorsearch.v1.VectorSearchService.UpdateCollection`  
- **稽核記錄類型**：[管理員活動](https://docs.cloud.google.com/logging/docs/audit.md.txt#admin-activity)  
- **權限**：
  - `vectorsearch.collections.update - ADMIN_WRITE`
- **方法是否為長時間執行或串流操作**：[**長時間執行作業**](https://docs.cloud.google.com/logging/docs/audit/understanding-audit-logs.md.txt#lro)   
- **此方法的篩選條件**： `
  protoPayload.methodName="google.cloud.vectorsearch.v1.VectorSearchService.UpdateCollection"
  `  

#### `UpdateIndex`

- **方法**： `google.cloud.vectorsearch.v1.VectorSearchService.UpdateIndex`  
- **稽核記錄類型**：[管理員活動](https://docs.cloud.google.com/logging/docs/audit.md.txt#admin-activity)  
- **權限**：
  - `vectorsearch.indexes.update - ADMIN_WRITE`
- **方法是否為長時間執行或串流操作**：[**長時間執行作業**](https://docs.cloud.google.com/logging/docs/audit/understanding-audit-logs.md.txt#lro)   
- **此方法的篩選條件**： `
  protoPayload.methodName="google.cloud.vectorsearch.v1.VectorSearchService.UpdateIndex"
  `  

### `google.cloud.vectorsearch.v1alpha.DataObjectSearchService`

下列稽核記錄與屬於以下服務的方法相關聯：
`google.cloud.vectorsearch.v1alpha.DataObjectSearchService`.

#### `AggregateDataObjects`

- **方法**： `google.cloud.vectorsearch.v1alpha.DataObjectSearchService.AggregateDataObjects`  
- **稽核記錄類型**：[資料存取](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access)  
- **權限**：
  - `vectorsearch.dataObjects.query - DATA_READ`
- **方法是否為長時間執行或串流操作**：否。  
- **此方法的篩選條件**： `
  protoPayload.methodName="google.cloud.vectorsearch.v1alpha.DataObjectSearchService.AggregateDataObjects"
  `  

#### `BatchSearchDataObjects`

- **方法**： `google.cloud.vectorsearch.v1alpha.DataObjectSearchService.BatchSearchDataObjects`  
- **稽核記錄類型**：[資料存取](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access)  
- **權限**：
  - `vectorsearch.dataObjects.search - DATA_READ`
- **方法是否為長時間執行或串流操作**：否。  
- **此方法的篩選條件**： `
  protoPayload.methodName="google.cloud.vectorsearch.v1alpha.DataObjectSearchService.BatchSearchDataObjects"
  `  

#### `QueryDataObjects`

- **方法**： `google.cloud.vectorsearch.v1alpha.DataObjectSearchService.QueryDataObjects`  
- **稽核記錄類型**：[資料存取](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access)  
- **權限**：
  - `vectorsearch.dataObjects.query - DATA_READ`
- **方法是否為長時間執行或串流操作**：否。  
- **此方法的篩選條件**： `
  protoPayload.methodName="google.cloud.vectorsearch.v1alpha.DataObjectSearchService.QueryDataObjects"
  `  

#### `SearchDataObjects`

- **方法**： `google.cloud.vectorsearch.v1alpha.DataObjectSearchService.SearchDataObjects`  
- **稽核記錄類型**：[資料存取](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access)  
- **權限**：
  - `vectorsearch.dataObjects.search - DATA_READ`
- **方法是否為長時間執行或串流操作**：否。  
- **此方法的篩選條件**： `
  protoPayload.methodName="google.cloud.vectorsearch.v1alpha.DataObjectSearchService.SearchDataObjects"
  `  

### `google.cloud.vectorsearch.v1alpha.DataObjectService`

下列稽核記錄與屬於以下服務的方法相關聯：
`google.cloud.vectorsearch.v1alpha.DataObjectService`.

#### `BatchCreateDataObjects`

- **方法**： `google.cloud.vectorsearch.v1alpha.DataObjectService.BatchCreateDataObjects`  
- **稽核記錄類型**：[資料存取](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access)  
- **權限**：
  - `vectorsearch.dataObjects.create - DATA_WRITE`
- **方法是否為長時間執行或串流操作**：否。  
- **此方法的篩選條件**： `
  protoPayload.methodName="google.cloud.vectorsearch.v1alpha.DataObjectService.BatchCreateDataObjects"
  `  

#### `BatchDeleteDataObjects`

- **方法**： `google.cloud.vectorsearch.v1alpha.DataObjectService.BatchDeleteDataObjects`  
- **稽核記錄類型**：[資料存取](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access)  
- **權限**：
  - `vectorsearch.dataObjects.delete - DATA_WRITE`
- **方法是否為長時間執行或串流操作**：否。  
- **此方法的篩選條件**： `
  protoPayload.methodName="google.cloud.vectorsearch.v1alpha.DataObjectService.BatchDeleteDataObjects"
  `  

#### `BatchUpdateDataObjects`

- **方法**： `google.cloud.vectorsearch.v1alpha.DataObjectService.BatchUpdateDataObjects`  
- **稽核記錄類型**：[資料存取](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access)  
- **權限**：
  - `vectorsearch.dataObjects.update - DATA_WRITE`
- **方法是否為長時間執行或串流操作**：否。  
- **此方法的篩選條件**： `
  protoPayload.methodName="google.cloud.vectorsearch.v1alpha.DataObjectService.BatchUpdateDataObjects"
  `  

#### `CreateDataObject`

- **方法**： `google.cloud.vectorsearch.v1alpha.DataObjectService.CreateDataObject`  
- **稽核記錄類型**：[資料存取](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access)  
- **權限**：
  - `vectorsearch.dataObjects.create - DATA_WRITE`
- **方法是否為長時間執行或串流操作**：否。  
- **此方法的篩選條件**： `
  protoPayload.methodName="google.cloud.vectorsearch.v1alpha.DataObjectService.CreateDataObject"
  `  

#### `DeleteDataObject`

- **方法**： `google.cloud.vectorsearch.v1alpha.DataObjectService.DeleteDataObject`  
- **稽核記錄類型**：[資料存取](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access)  
- **權限**：
  - `vectorsearch.dataObjects.delete - DATA_WRITE`
- **方法是否為長時間執行或串流操作**：否。  
- **此方法的篩選條件**： `
  protoPayload.methodName="google.cloud.vectorsearch.v1alpha.DataObjectService.DeleteDataObject"
  `  

#### `GetDataObject`

- **方法**： `google.cloud.vectorsearch.v1alpha.DataObjectService.GetDataObject`  
- **稽核記錄類型**：[資料存取](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access)  
- **權限**：
  - `vectorsearch.dataObjects.get - DATA_READ`
- **方法是否為長時間執行或串流操作**：否。  
- **此方法的篩選條件**： `
  protoPayload.methodName="google.cloud.vectorsearch.v1alpha.DataObjectService.GetDataObject"
  `  

#### `UpdateDataObject`

- **方法**： `google.cloud.vectorsearch.v1alpha.DataObjectService.UpdateDataObject`  
- **稽核記錄類型**：[資料存取](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access)  
- **權限**：
  - `vectorsearch.dataObjects.update - DATA_WRITE`
- **方法是否為長時間執行或串流操作**：否。  
- **此方法的篩選條件**： `
  protoPayload.methodName="google.cloud.vectorsearch.v1alpha.DataObjectService.UpdateDataObject"
  `  

### `google.cloud.vectorsearch.v1alpha.DataStoreService`

下列稽核記錄與屬於以下服務的方法相關聯：
`google.cloud.vectorsearch.v1alpha.DataStoreService`.

#### `UpdateDataStore`

- **方法**： `google.cloud.vectorsearch.v1alpha.DataStoreService.UpdateDataStore`  
- **稽核記錄類型**：[管理員活動](https://docs.cloud.google.com/logging/docs/audit.md.txt#admin-activity)  
- **權限**：
  - `vectorsearch.dataStores.update - ADMIN_WRITE`
- **方法是否為長時間執行或串流操作**：[**長時間執行作業**](https://docs.cloud.google.com/logging/docs/audit/understanding-audit-logs.md.txt#lro)   
- **此方法的篩選條件**： `
  protoPayload.methodName="google.cloud.vectorsearch.v1alpha.DataStoreService.UpdateDataStore"
  `  

### `google.cloud.vectorsearch.v1alpha.DocumentService`

下列稽核記錄與屬於以下服務的方法相關聯：
`google.cloud.vectorsearch.v1alpha.DocumentService`.

#### `GetDocument`

- **方法**： `google.cloud.vectorsearch.v1alpha.DocumentService.GetDocument`  
- **稽核記錄類型**：[資料存取](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access)  
- **權限**：
  - `vectorsearch.documents.get - DATA_READ`
- **方法是否為長時間執行或串流操作**：否。  
- **此方法的篩選條件**： `
  protoPayload.methodName="google.cloud.vectorsearch.v1alpha.DocumentService.GetDocument"
  `  

#### `ListDocuments`

- **方法**： `google.cloud.vectorsearch.v1alpha.DocumentService.ListDocuments`  
- **稽核記錄類型**：[資料存取](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access)  
- **權限**：
  - `vectorsearch.documents.list - DATA_READ`
- **方法是否為長時間執行或串流操作**：否。  
- **此方法的篩選條件**： `
  protoPayload.methodName="google.cloud.vectorsearch.v1alpha.DocumentService.ListDocuments"
  `  

### `google.cloud.vectorsearch.v1alpha.VectorSearchService`

下列稽核記錄與屬於以下服務的方法相關聯：
`google.cloud.vectorsearch.v1alpha.VectorSearchService`.

#### `CreateCollection`

- **方法**： `google.cloud.vectorsearch.v1alpha.VectorSearchService.CreateCollection`  
- **稽核記錄類型**：[管理員活動](https://docs.cloud.google.com/logging/docs/audit.md.txt#admin-activity)  
- **權限**：
  - `vectorsearch.collections.create - ADMIN_WRITE`
- **方法是否為長時間執行或串流操作**：[**長時間執行作業**](https://docs.cloud.google.com/logging/docs/audit/understanding-audit-logs.md.txt#lro)   
- **此方法的篩選條件**： `
  protoPayload.methodName="google.cloud.vectorsearch.v1alpha.VectorSearchService.CreateCollection"
  `  

#### `CreateIndex`

- **方法**： `google.cloud.vectorsearch.v1alpha.VectorSearchService.CreateIndex`  
- **稽核記錄類型**：[管理員活動](https://docs.cloud.google.com/logging/docs/audit.md.txt#admin-activity)  
- **權限**：
  - `vectorsearch.indexes.create - ADMIN_WRITE`
- **方法是否為長時間執行或串流操作**：[**長時間執行作業**](https://docs.cloud.google.com/logging/docs/audit/understanding-audit-logs.md.txt#lro)   
- **此方法的篩選條件**： `
  protoPayload.methodName="google.cloud.vectorsearch.v1alpha.VectorSearchService.CreateIndex"
  `  

#### `DeleteCollection`

- **方法**： `google.cloud.vectorsearch.v1alpha.VectorSearchService.DeleteCollection`  
- **稽核記錄類型**：[管理員活動](https://docs.cloud.google.com/logging/docs/audit.md.txt#admin-activity)  
- **權限**：
  - `vectorsearch.indexes.delete - ADMIN_WRITE`
- **方法是否為長時間執行或串流操作**：[**長時間執行作業**](https://docs.cloud.google.com/logging/docs/audit/understanding-audit-logs.md.txt#lro)   
- **此方法的篩選條件**： `
  protoPayload.methodName="google.cloud.vectorsearch.v1alpha.VectorSearchService.DeleteCollection"
  `  

#### `DeleteIndex`

- **方法**： `google.cloud.vectorsearch.v1alpha.VectorSearchService.DeleteIndex`  
- **稽核記錄類型**：[管理員活動](https://docs.cloud.google.com/logging/docs/audit.md.txt#admin-activity)  
- **權限**：
  - `vectorsearch.indexes.delete - ADMIN_WRITE`
- **方法是否為長時間執行或串流操作**：[**長時間執行作業**](https://docs.cloud.google.com/logging/docs/audit/understanding-audit-logs.md.txt#lro)   
- **此方法的篩選條件**： `
  protoPayload.methodName="google.cloud.vectorsearch.v1alpha.VectorSearchService.DeleteIndex"
  `  

#### `ExportDataObjects`

- **方法**： `google.cloud.vectorsearch.v1alpha.VectorSearchService.ExportDataObjects`  
- **稽核記錄類型**：[資料存取](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access)  
- **權限**：
  - `vectorsearch.dataObjects.export - DATA_READ`
- **方法是否為長時間執行或串流操作**：[**長時間執行作業**](https://docs.cloud.google.com/logging/docs/audit/understanding-audit-logs.md.txt#lro)   
- **此方法的篩選條件**： `
  protoPayload.methodName="google.cloud.vectorsearch.v1alpha.VectorSearchService.ExportDataObjects"
  `  

#### `GetCollection`

- **方法**： `google.cloud.vectorsearch.v1alpha.VectorSearchService.GetCollection`  
- **稽核記錄類型**：[資料存取](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access)  
- **權限**：
  - `vectorsearch.collections.get - ADMIN_READ`
- **方法是否為長時間執行或串流操作**：否。  
- **此方法的篩選條件**： `
  protoPayload.methodName="google.cloud.vectorsearch.v1alpha.VectorSearchService.GetCollection"
  `  

#### `GetIndex`

- **方法**： `google.cloud.vectorsearch.v1alpha.VectorSearchService.GetIndex`  
- **稽核記錄類型**：[資料存取](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access)  
- **權限**：
  - `vectorsearch.indexes.get - ADMIN_READ`
- **方法是否為長時間執行或串流操作**：否。  
- **此方法的篩選條件**： `
  protoPayload.methodName="google.cloud.vectorsearch.v1alpha.VectorSearchService.GetIndex"
  `  

#### `ImportDataObjects`

- **方法**： `google.cloud.vectorsearch.v1alpha.VectorSearchService.ImportDataObjects`  
- **稽核記錄類型**：[資料存取](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access)  
- **權限**：
  - `vectorsearch.dataObjects.import - DATA_WRITE`
- **方法是否為長時間執行或串流操作**：[**長時間執行作業**](https://docs.cloud.google.com/logging/docs/audit/understanding-audit-logs.md.txt#lro)   
- **此方法的篩選條件**： `
  protoPayload.methodName="google.cloud.vectorsearch.v1alpha.VectorSearchService.ImportDataObjects"
  `  

#### `ListCollections`

- **方法**： `google.cloud.vectorsearch.v1alpha.VectorSearchService.ListCollections`  
- **稽核記錄類型**：[資料存取](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access)  
- **權限**：
  - `vectorsearch.collections.list - ADMIN_READ`
- **方法是否為長時間執行或串流操作**：否。  
- **此方法的篩選條件**： `
  protoPayload.methodName="google.cloud.vectorsearch.v1alpha.VectorSearchService.ListCollections"
  `  

#### `ListIndexes`

- **方法**： `google.cloud.vectorsearch.v1alpha.VectorSearchService.ListIndexes`  
- **稽核記錄類型**：[資料存取](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access)  
- **權限**：
  - `vectorsearch.indexes.list - ADMIN_READ`
- **方法是否為長時間執行或串流操作**：否。  
- **此方法的篩選條件**： `
  protoPayload.methodName="google.cloud.vectorsearch.v1alpha.VectorSearchService.ListIndexes"
  `  

#### `UpdateCollection`

- **方法**： `google.cloud.vectorsearch.v1alpha.VectorSearchService.UpdateCollection`  
- **稽核記錄類型**：[管理員活動](https://docs.cloud.google.com/logging/docs/audit.md.txt#admin-activity)  
- **權限**：
  - `vectorsearch.collections.update - ADMIN_WRITE`
- **方法是否為長時間執行或串流操作**：[**長時間執行作業**](https://docs.cloud.google.com/logging/docs/audit/understanding-audit-logs.md.txt#lro)   
- **此方法的篩選條件**： `
  protoPayload.methodName="google.cloud.vectorsearch.v1alpha.VectorSearchService.UpdateCollection"
  `  

#### `UpdateIndex`

- **方法**： `google.cloud.vectorsearch.v1alpha.VectorSearchService.UpdateIndex`  
- **稽核記錄類型**：[管理員活動](https://docs.cloud.google.com/logging/docs/audit.md.txt#admin-activity)  
- **權限**：
  - `vectorsearch.indexes.update - ADMIN_WRITE`
- **方法是否為長時間執行或串流操作**：[**長時間執行作業**](https://docs.cloud.google.com/logging/docs/audit/understanding-audit-logs.md.txt#lro)   
- **此方法的篩選條件**： `
  protoPayload.methodName="google.cloud.vectorsearch.v1alpha.VectorSearchService.UpdateIndex"
  `  

### `google.cloud.vectorsearch.v1beta.DataObjectSearchService`

下列稽核記錄與屬於以下服務的方法相關聯：
`google.cloud.vectorsearch.v1beta.DataObjectSearchService`.

#### `AggregateDataObjects`

- **方法**： `google.cloud.vectorsearch.v1beta.DataObjectSearchService.AggregateDataObjects`  
- **稽核記錄類型**：[資料存取](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access)  
- **權限**：
  - `vectorsearch.dataObjects.query - DATA_READ`
- **方法是否為長時間執行或串流操作**：否。  
- **此方法的篩選條件**： `
  protoPayload.methodName="google.cloud.vectorsearch.v1beta.DataObjectSearchService.AggregateDataObjects"
  `  

#### `BatchSearchDataObjects`

- **方法**： `google.cloud.vectorsearch.v1beta.DataObjectSearchService.BatchSearchDataObjects`  
- **稽核記錄類型**：[資料存取](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access)  
- **權限**：
  - `vectorsearch.dataObjects.search - DATA_READ`
- **方法是否為長時間執行或串流操作**：否。  
- **此方法的篩選條件**： `
  protoPayload.methodName="google.cloud.vectorsearch.v1beta.DataObjectSearchService.BatchSearchDataObjects"
  `  

#### `QueryDataObjects`

- **方法**： `google.cloud.vectorsearch.v1beta.DataObjectSearchService.QueryDataObjects`  
- **稽核記錄類型**：[資料存取](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access)  
- **權限**：
  - `vectorsearch.dataObjects.query - DATA_READ`
- **方法是否為長時間執行或串流操作**：否。  
- **此方法的篩選條件**： `
  protoPayload.methodName="google.cloud.vectorsearch.v1beta.DataObjectSearchService.QueryDataObjects"
  `  

#### `SearchDataObjects`

- **方法**： `google.cloud.vectorsearch.v1beta.DataObjectSearchService.SearchDataObjects`  
- **稽核記錄類型**：[資料存取](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access)  
- **權限**：
  - `vectorsearch.dataObjects.search - DATA_READ`
- **方法是否為長時間執行或串流操作**：否。  
- **此方法的篩選條件**： `
  protoPayload.methodName="google.cloud.vectorsearch.v1beta.DataObjectSearchService.SearchDataObjects"
  `  

### `google.cloud.vectorsearch.v1beta.DataObjectService`

下列稽核記錄與屬於以下服務的方法相關聯：
`google.cloud.vectorsearch.v1beta.DataObjectService`.

#### `BatchCreateDataObjects`

- **方法**： `google.cloud.vectorsearch.v1beta.DataObjectService.BatchCreateDataObjects`  
- **稽核記錄類型**：[資料存取](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access)  
- **權限**：
  - `vectorsearch.dataObjects.create - DATA_WRITE`
- **方法是否為長時間執行或串流操作**：否。  
- **此方法的篩選條件**： `
  protoPayload.methodName="google.cloud.vectorsearch.v1beta.DataObjectService.BatchCreateDataObjects"
  `  

#### `BatchDeleteDataObjects`

- **方法**： `google.cloud.vectorsearch.v1beta.DataObjectService.BatchDeleteDataObjects`  
- **稽核記錄類型**：[資料存取](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access)  
- **權限**：
  - `vectorsearch.dataObjects.delete - DATA_WRITE`
- **方法是否為長時間執行或串流操作**：否。  
- **此方法的篩選條件**： `
  protoPayload.methodName="google.cloud.vectorsearch.v1beta.DataObjectService.BatchDeleteDataObjects"
  `  

#### `BatchUpdateDataObjects`

- **方法**： `google.cloud.vectorsearch.v1beta.DataObjectService.BatchUpdateDataObjects`  
- **稽核記錄類型**：[資料存取](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access)  
- **權限**：
  - `vectorsearch.dataObjects.update - DATA_WRITE`
- **方法是否為長時間執行或串流操作**：否。  
- **此方法的篩選條件**： `
  protoPayload.methodName="google.cloud.vectorsearch.v1beta.DataObjectService.BatchUpdateDataObjects"
  `  

#### `CreateDataObject`

- **方法**： `google.cloud.vectorsearch.v1beta.DataObjectService.CreateDataObject`  
- **稽核記錄類型**：[資料存取](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access)  
- **權限**：
  - `vectorsearch.dataObjects.create - DATA_WRITE`
- **方法是否為長時間執行或串流操作**：否。  
- **此方法的篩選條件**： `
  protoPayload.methodName="google.cloud.vectorsearch.v1beta.DataObjectService.CreateDataObject"
  `  

#### `DeleteDataObject`

- **方法**： `google.cloud.vectorsearch.v1beta.DataObjectService.DeleteDataObject`  
- **稽核記錄類型**：[資料存取](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access)  
- **權限**：
  - `vectorsearch.dataObjects.delete - DATA_WRITE`
- **方法是否為長時間執行或串流操作**：否。  
- **此方法的篩選條件**： `
  protoPayload.methodName="google.cloud.vectorsearch.v1beta.DataObjectService.DeleteDataObject"
  `  

#### `GetDataObject`

- **方法**： `google.cloud.vectorsearch.v1beta.DataObjectService.GetDataObject`  
- **稽核記錄類型**：[資料存取](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access)  
- **權限**：
  - `vectorsearch.dataObjects.get - DATA_READ`
- **方法是否為長時間執行或串流操作**：否。  
- **此方法的篩選條件**： `
  protoPayload.methodName="google.cloud.vectorsearch.v1beta.DataObjectService.GetDataObject"
  `  

#### `UpdateDataObject`

- **方法**： `google.cloud.vectorsearch.v1beta.DataObjectService.UpdateDataObject`  
- **稽核記錄類型**：[資料存取](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access)  
- **權限**：
  - `vectorsearch.dataObjects.update - DATA_WRITE`
- **方法是否為長時間執行或串流操作**：否。  
- **此方法的篩選條件**： `
  protoPayload.methodName="google.cloud.vectorsearch.v1beta.DataObjectService.UpdateDataObject"
  `  

### `google.cloud.vectorsearch.v1beta.DataStoreService`

下列稽核記錄與屬於以下服務的方法相關聯：
`google.cloud.vectorsearch.v1beta.DataStoreService`.

#### `UpdateDataStore`

- **方法**： `google.cloud.vectorsearch.v1beta.DataStoreService.UpdateDataStore`  
- **稽核記錄類型**：[管理員活動](https://docs.cloud.google.com/logging/docs/audit.md.txt#admin-activity)  
- **權限**：
  - `vectorsearch.dataStores.update - ADMIN_WRITE`
- **方法是否為長時間執行或串流操作**：[**長時間執行作業**](https://docs.cloud.google.com/logging/docs/audit/understanding-audit-logs.md.txt#lro)   
- **此方法的篩選條件**： `
  protoPayload.methodName="google.cloud.vectorsearch.v1beta.DataStoreService.UpdateDataStore"
  `  

### `google.cloud.vectorsearch.v1beta.DocumentService`

下列稽核記錄與屬於以下服務的方法相關聯：
`google.cloud.vectorsearch.v1beta.DocumentService`.

#### `GetDocument`

- **方法**： `google.cloud.vectorsearch.v1beta.DocumentService.GetDocument`  
- **稽核記錄類型**：[資料存取](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access)  
- **權限**：
  - `vectorsearch.documents.get - DATA_READ`
- **方法是否為長時間執行或串流操作**：否。  
- **此方法的篩選條件**： `
  protoPayload.methodName="google.cloud.vectorsearch.v1beta.DocumentService.GetDocument"
  `  

#### `ListDocuments`

- **方法**： `google.cloud.vectorsearch.v1beta.DocumentService.ListDocuments`  
- **稽核記錄類型**：[資料存取](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access)  
- **權限**：
  - `vectorsearch.documents.list - DATA_READ`
- **方法是否為長時間執行或串流操作**：否。  
- **此方法的篩選條件**： `
  protoPayload.methodName="google.cloud.vectorsearch.v1beta.DocumentService.ListDocuments"
  `  

### `google.cloud.vectorsearch.v1beta.VectorSearchService`

下列稽核記錄與屬於以下服務的方法相關聯：
`google.cloud.vectorsearch.v1beta.VectorSearchService`.

#### `CreateCollection`

- **方法**： `google.cloud.vectorsearch.v1beta.VectorSearchService.CreateCollection`  
- **稽核記錄類型**：[管理員活動](https://docs.cloud.google.com/logging/docs/audit.md.txt#admin-activity)  
- **權限**：
  - `vectorsearch.collections.create - ADMIN_WRITE`
- **方法是否為長時間執行或串流操作**：[**長時間執行作業**](https://docs.cloud.google.com/logging/docs/audit/understanding-audit-logs.md.txt#lro)   
- **此方法的篩選條件**： `
  protoPayload.methodName="google.cloud.vectorsearch.v1beta.VectorSearchService.CreateCollection"
  `  

#### `CreateIndex`

- **方法**： `google.cloud.vectorsearch.v1beta.VectorSearchService.CreateIndex`  
- **稽核記錄類型**：[管理員活動](https://docs.cloud.google.com/logging/docs/audit.md.txt#admin-activity)  
- **權限**：
  - `vectorsearch.indexes.create - ADMIN_WRITE`
- **方法是否為長時間執行或串流操作**：[**長時間執行作業**](https://docs.cloud.google.com/logging/docs/audit/understanding-audit-logs.md.txt#lro)   
- **此方法的篩選條件**： `
  protoPayload.methodName="google.cloud.vectorsearch.v1beta.VectorSearchService.CreateIndex"
  `  

#### `DeleteCollection`

- **方法**： `google.cloud.vectorsearch.v1beta.VectorSearchService.DeleteCollection`  
- **稽核記錄類型**：[管理員活動](https://docs.cloud.google.com/logging/docs/audit.md.txt#admin-activity)  
- **權限**：
  - `vectorsearch.indexes.delete - ADMIN_WRITE`
- **方法是否為長時間執行或串流操作**：[**長時間執行作業**](https://docs.cloud.google.com/logging/docs/audit/understanding-audit-logs.md.txt#lro)   
- **此方法的篩選條件**： `
  protoPayload.methodName="google.cloud.vectorsearch.v1beta.VectorSearchService.DeleteCollection"
  `  

#### `DeleteIndex`

- **方法**： `google.cloud.vectorsearch.v1beta.VectorSearchService.DeleteIndex`  
- **稽核記錄類型**：[管理員活動](https://docs.cloud.google.com/logging/docs/audit.md.txt#admin-activity)  
- **權限**：
  - `vectorsearch.indexes.delete - ADMIN_WRITE`
- **方法是否為長時間執行或串流操作**：[**長時間執行作業**](https://docs.cloud.google.com/logging/docs/audit/understanding-audit-logs.md.txt#lro)   
- **此方法的篩選條件**： `
  protoPayload.methodName="google.cloud.vectorsearch.v1beta.VectorSearchService.DeleteIndex"
  `  

#### `ExportDataObjects`

- **方法**： `google.cloud.vectorsearch.v1beta.VectorSearchService.ExportDataObjects`  
- **稽核記錄類型**：[資料存取](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access)  
- **權限**：
  - `vectorsearch.dataObjects.export - DATA_READ`
- **方法是否為長時間執行或串流操作**：[**長時間執行作業**](https://docs.cloud.google.com/logging/docs/audit/understanding-audit-logs.md.txt#lro)   
- **此方法的篩選條件**： `
  protoPayload.methodName="google.cloud.vectorsearch.v1beta.VectorSearchService.ExportDataObjects"
  `  

#### `GetCollection`

- **方法**： `google.cloud.vectorsearch.v1beta.VectorSearchService.GetCollection`  
- **稽核記錄類型**：[資料存取](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access)  
- **權限**：
  - `vectorsearch.collections.get - ADMIN_READ`
- **方法是否為長時間執行或串流操作**：否。  
- **此方法的篩選條件**： `
  protoPayload.methodName="google.cloud.vectorsearch.v1beta.VectorSearchService.GetCollection"
  `  

#### `GetIndex`

- **方法**： `google.cloud.vectorsearch.v1beta.VectorSearchService.GetIndex`  
- **稽核記錄類型**：[資料存取](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access)  
- **權限**：
  - `vectorsearch.indexes.get - ADMIN_READ`
- **方法是否為長時間執行或串流操作**：否。  
- **此方法的篩選條件**： `
  protoPayload.methodName="google.cloud.vectorsearch.v1beta.VectorSearchService.GetIndex"
  `  

#### `ImportDataObjects`

- **方法**： `google.cloud.vectorsearch.v1beta.VectorSearchService.ImportDataObjects`  
- **稽核記錄類型**：[資料存取](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access)  
- **權限**：
  - `vectorsearch.dataObjects.import - DATA_WRITE`
- **方法是否為長時間執行或串流操作**：[**長時間執行作業**](https://docs.cloud.google.com/logging/docs/audit/understanding-audit-logs.md.txt#lro)   
- **此方法的篩選條件**： `
  protoPayload.methodName="google.cloud.vectorsearch.v1beta.VectorSearchService.ImportDataObjects"
  `  

#### `ListCollections`

- **方法**： `google.cloud.vectorsearch.v1beta.VectorSearchService.ListCollections`  
- **稽核記錄類型**：[資料存取](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access)  
- **權限**：
  - `vectorsearch.collections.list - ADMIN_READ`
- **方法是否為長時間執行或串流操作**：否。  
- **此方法的篩選條件**： `
  protoPayload.methodName="google.cloud.vectorsearch.v1beta.VectorSearchService.ListCollections"
  `  

#### `ListIndexes`

- **方法**： `google.cloud.vectorsearch.v1beta.VectorSearchService.ListIndexes`  
- **稽核記錄類型**：[資料存取](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access)  
- **權限**：
  - `vectorsearch.indexes.list - ADMIN_READ`
- **方法是否為長時間執行或串流操作**：否。  
- **此方法的篩選條件**： `
  protoPayload.methodName="google.cloud.vectorsearch.v1beta.VectorSearchService.ListIndexes"
  `  

#### `UpdateCollection`

- **方法**： `google.cloud.vectorsearch.v1beta.VectorSearchService.UpdateCollection`  
- **稽核記錄類型**：[管理員活動](https://docs.cloud.google.com/logging/docs/audit.md.txt#admin-activity)  
- **權限**：
  - `vectorsearch.collections.update - ADMIN_WRITE`
- **方法是否為長時間執行或串流操作**：[**長時間執行作業**](https://docs.cloud.google.com/logging/docs/audit/understanding-audit-logs.md.txt#lro)   
- **此方法的篩選條件**： `
  protoPayload.methodName="google.cloud.vectorsearch.v1beta.VectorSearchService.UpdateCollection"
  `  

#### `UpdateIndex`

- **方法**： `google.cloud.vectorsearch.v1beta.VectorSearchService.UpdateIndex`  
- **稽核記錄類型**：[管理員活動](https://docs.cloud.google.com/logging/docs/audit.md.txt#admin-activity)  
- **權限**：
  - `vectorsearch.indexes.update - ADMIN_WRITE`
- **方法是否為長時間執行或串流操作**：[**長時間執行作業**](https://docs.cloud.google.com/logging/docs/audit/understanding-audit-logs.md.txt#lro)   
- **此方法的篩選條件**： `
  protoPayload.methodName="google.cloud.vectorsearch.v1beta.VectorSearchService.UpdateIndex"
  `  

### `google.longrunning.Operations`

下列稽核記錄與屬於以下服務的方法相關聯：
`google.longrunning.Operations`.

#### `CancelOperation`

- **方法**： `google.longrunning.Operations.CancelOperation`  
- **稽核記錄類型**：[管理員活動](https://docs.cloud.google.com/logging/docs/audit.md.txt#admin-activity)  
- **權限**：
  - `vectorsearch.operations.cancel - ADMIN_WRITE`
- **方法是否為長時間執行或串流操作**：否。  
- **此方法的篩選條件**： `
  protoPayload.methodName="google.longrunning.Operations.CancelOperation"
  `  

#### `DeleteOperation`

- **方法**： `google.longrunning.Operations.DeleteOperation`  
- **稽核記錄類型**：[管理員活動](https://docs.cloud.google.com/logging/docs/audit.md.txt#admin-activity)  
- **權限**：
  - `vectorsearch.operations.delete - ADMIN_WRITE`
- **方法是否為長時間執行或串流操作**：否。  
- **此方法的篩選條件**： `
  protoPayload.methodName="google.longrunning.Operations.DeleteOperation"
  `  

#### `GetOperation`

- **方法**： `google.longrunning.Operations.GetOperation`  
- **稽核記錄類型**：[資料存取](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access)  
- **權限**：
  - `vectorsearch.operations.get - ADMIN_READ`
- **方法是否為長時間執行或串流操作**：否。  
- **此方法的篩選條件**： `
  protoPayload.methodName="google.longrunning.Operations.GetOperation"
  `  

#### `ListOperations`

- **方法**： `google.longrunning.Operations.ListOperations`  
- **稽核記錄類型**：[資料存取](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access)  
- **權限**：
  - `vectorsearch.operations.list - ADMIN_READ`
- **方法是否為長時間執行或串流操作**：否。  
- **此方法的篩選條件**： `
  protoPayload.methodName="google.longrunning.Operations.ListOperations"
  `  

## 不產生稽核記錄的方法

方法可能基於下列一項或多項原因而不產生稽核記錄：

- 這是高流量方法，會產生大量的記錄產生與儲存成本。
- 其稽核價值低。
- 其他稽核記錄或平台記錄已涵蓋該方法。

<br />

下列方法不會產生稽核記錄：

- `google.cloud.location.Locations.GetLocation`
- `google.cloud.location.Locations.ListLocations`
- `google.longrunning.Operations.WaitOperation`