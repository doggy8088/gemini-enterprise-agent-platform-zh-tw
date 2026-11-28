Cloud Audit Logs for Agent Retrieval let you track administrative and
data-access operations on your resources to help you monitor access and
configuration changes. You can query these logs in the Logs Explorer and
check which Agent Retrieval API methods generate Cloud Audit Logs.

For more information about Cloud Audit Logs,
see the following documents:

- [Types of audit logs](https://docs.cloud.google.com/logging/docs/audit.md.txt#types)
- [Audit log entry structure](https://docs.cloud.google.com/logging/docs/audit.md.txt#audit_log_entry_structure)
- [Storing and routing audit logs](https://docs.cloud.google.com/logging/docs/audit.md.txt#storing_and_routing_audit_logs)
- [Cloud Logging pricing summary](https://docs.cloud.google.com/stackdriver/pricing#logs-pricing-summary)
- [Enable Data Access audit logs](https://docs.cloud.google.com/logging/docs/audit/configure-data-access.md.txt)

<br />

## Service name

To view the Agent Retrieval audit logs, do the following:

1. In the Google Cloud console, go to the Logs Explorer page:

   [Go to Logs Explorer](https://console.cloud.google.com/logs/query)
2. Copy and paste the following query into the **Query** field of the
   Logs Explorer, and then click **Run query**.

   ```
       protoPayload.serviceName="vectorsearch.googleapis.com"
     
   ```

## Methods by permission type

Each IAM permission has a `type` property, whose value is an enum
that can be one of four values: `ADMIN_READ`, `ADMIN_WRITE`,
`DATA_READ`, or `DATA_WRITE`. When you call a method,
Agent Retrieval generates an audit log whose category is dependent on the
`type` property of the permission required to perform the method.

Methods that require an IAM permission with the `type` property value
of `DATA_READ`, `DATA_WRITE`, or `ADMIN_READ` generate
[Data Access](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access) audit logs.

Methods that require an IAM permission with the `type` property value
of `ADMIN_WRITE` generate
[Admin Activity](https://docs.cloud.google.com/logging/docs/audit.md.txt#admin-activity) audit logs.
API methods in the following list that are marked with (LRO) are long-running operations (LROs). These methods usually generate two audit log entries: one when the operation starts and another when it ends. For more information see [Audit logs for long-running operations](https://docs.cloud.google.com/logging/docs/audit/understanding-audit-logs.md.txt#lro).

| Permission type | Methods |
|---|---|
| `ADMIN_READ` | `google.cloud.vectorsearch.v1.VectorSearchService.GetCollection` `google.cloud.vectorsearch.v1.VectorSearchService.GetIndex` `google.cloud.vectorsearch.v1.VectorSearchService.ListCollections` `google.cloud.vectorsearch.v1.VectorSearchService.ListIndexes` `google.cloud.vectorsearch.v1alpha.VectorSearchService.GetCollection` `google.cloud.vectorsearch.v1alpha.VectorSearchService.GetIndex` `google.cloud.vectorsearch.v1alpha.VectorSearchService.ListCollections` `google.cloud.vectorsearch.v1alpha.VectorSearchService.ListIndexes` `google.cloud.vectorsearch.v1beta.VectorSearchService.GetCollection` `google.cloud.vectorsearch.v1beta.VectorSearchService.GetIndex` `google.cloud.vectorsearch.v1beta.VectorSearchService.ListCollections` `google.cloud.vectorsearch.v1beta.VectorSearchService.ListIndexes` `google.longrunning.Operations.GetOperation` `google.longrunning.Operations.ListOperations` |
| `ADMIN_WRITE` | `google.cloud.vectorsearch.v1.VectorSearchService.CreateCollection` (LRO) `google.cloud.vectorsearch.v1.VectorSearchService.CreateIndex` (LRO) `google.cloud.vectorsearch.v1.VectorSearchService.DeleteCollection` (LRO) `google.cloud.vectorsearch.v1.VectorSearchService.DeleteIndex` (LRO) `google.cloud.vectorsearch.v1.VectorSearchService.UpdateCollection` (LRO) `google.cloud.vectorsearch.v1.VectorSearchService.UpdateIndex` (LRO) `google.cloud.vectorsearch.v1alpha.DataStoreService.UpdateDataStore` (LRO) `google.cloud.vectorsearch.v1alpha.VectorSearchService.CreateCollection` (LRO) `google.cloud.vectorsearch.v1alpha.VectorSearchService.CreateIndex` (LRO) `google.cloud.vectorsearch.v1alpha.VectorSearchService.DeleteCollection` (LRO) `google.cloud.vectorsearch.v1alpha.VectorSearchService.DeleteIndex` (LRO) `google.cloud.vectorsearch.v1alpha.VectorSearchService.UpdateCollection` (LRO) `google.cloud.vectorsearch.v1alpha.VectorSearchService.UpdateIndex` (LRO) `google.cloud.vectorsearch.v1beta.DataStoreService.UpdateDataStore` (LRO) `google.cloud.vectorsearch.v1beta.VectorSearchService.CreateCollection` (LRO) `google.cloud.vectorsearch.v1beta.VectorSearchService.CreateIndex` (LRO) `google.cloud.vectorsearch.v1beta.VectorSearchService.DeleteCollection` (LRO) `google.cloud.vectorsearch.v1beta.VectorSearchService.DeleteIndex` (LRO) `google.cloud.vectorsearch.v1beta.VectorSearchService.UpdateCollection` (LRO) `google.cloud.vectorsearch.v1beta.VectorSearchService.UpdateIndex` (LRO) `google.longrunning.Operations.CancelOperation` `google.longrunning.Operations.DeleteOperation` |
| `DATA_READ` | `google.cloud.vectorsearch.v1.DataObjectSearchService.AggregateDataObjects` `google.cloud.vectorsearch.v1.DataObjectSearchService.BatchSearchDataObjects` `google.cloud.vectorsearch.v1.DataObjectSearchService.QueryDataObjects` `google.cloud.vectorsearch.v1.DataObjectSearchService.SearchDataObjects` `google.cloud.vectorsearch.v1.DataObjectService.GetDataObject` `google.cloud.vectorsearch.v1.VectorSearchService.ExportDataObjects` (LRO) `google.cloud.vectorsearch.v1alpha.DataObjectSearchService.AggregateDataObjects` `google.cloud.vectorsearch.v1alpha.DataObjectSearchService.BatchSearchDataObjects` `google.cloud.vectorsearch.v1alpha.DataObjectSearchService.QueryDataObjects` `google.cloud.vectorsearch.v1alpha.DataObjectSearchService.SearchDataObjects` `google.cloud.vectorsearch.v1alpha.DataObjectService.GetDataObject` `google.cloud.vectorsearch.v1alpha.DocumentService.GetDocument` `google.cloud.vectorsearch.v1alpha.DocumentService.ListDocuments` `google.cloud.vectorsearch.v1alpha.VectorSearchService.ExportDataObjects` (LRO) `google.cloud.vectorsearch.v1beta.DataObjectSearchService.AggregateDataObjects` `google.cloud.vectorsearch.v1beta.DataObjectSearchService.BatchSearchDataObjects` `google.cloud.vectorsearch.v1beta.DataObjectSearchService.QueryDataObjects` `google.cloud.vectorsearch.v1beta.DataObjectSearchService.SearchDataObjects` `google.cloud.vectorsearch.v1beta.DataObjectService.GetDataObject` `google.cloud.vectorsearch.v1beta.DocumentService.GetDocument` `google.cloud.vectorsearch.v1beta.DocumentService.ListDocuments` `google.cloud.vectorsearch.v1beta.VectorSearchService.ExportDataObjects` (LRO) |
| `DATA_WRITE` | `google.cloud.vectorsearch.v1.DataObjectService.BatchCreateDataObjects` `google.cloud.vectorsearch.v1.DataObjectService.BatchDeleteDataObjects` `google.cloud.vectorsearch.v1.DataObjectService.BatchUpdateDataObjects` `google.cloud.vectorsearch.v1.DataObjectService.CreateDataObject` `google.cloud.vectorsearch.v1.DataObjectService.DeleteDataObject` `google.cloud.vectorsearch.v1.DataObjectService.UpdateDataObject` `google.cloud.vectorsearch.v1.VectorSearchService.ImportDataObjects` (LRO) `google.cloud.vectorsearch.v1alpha.DataObjectService.BatchCreateDataObjects` `google.cloud.vectorsearch.v1alpha.DataObjectService.BatchDeleteDataObjects` `google.cloud.vectorsearch.v1alpha.DataObjectService.BatchUpdateDataObjects` `google.cloud.vectorsearch.v1alpha.DataObjectService.CreateDataObject` `google.cloud.vectorsearch.v1alpha.DataObjectService.DeleteDataObject` `google.cloud.vectorsearch.v1alpha.DataObjectService.UpdateDataObject` `google.cloud.vectorsearch.v1alpha.VectorSearchService.ImportDataObjects` (LRO) `google.cloud.vectorsearch.v1beta.DataObjectService.BatchCreateDataObjects` `google.cloud.vectorsearch.v1beta.DataObjectService.BatchDeleteDataObjects` `google.cloud.vectorsearch.v1beta.DataObjectService.BatchUpdateDataObjects` `google.cloud.vectorsearch.v1beta.DataObjectService.CreateDataObject` `google.cloud.vectorsearch.v1beta.DataObjectService.DeleteDataObject` `google.cloud.vectorsearch.v1beta.DataObjectService.UpdateDataObject` `google.cloud.vectorsearch.v1beta.VectorSearchService.ImportDataObjects` (LRO) |

## API interface audit logs

For information about how and which permissions are evaluated for each method,
see the Identity and Access Management documentation for Agent Retrieval.

### `google.cloud.vectorsearch.v1.DataObjectSearchService`

The following audit logs are associated with methods belonging to
`google.cloud.vectorsearch.v1.DataObjectSearchService`.

#### `AggregateDataObjects`

- **Method** : `google.cloud.vectorsearch.v1.DataObjectSearchService.AggregateDataObjects`  
- **Audit log type** : [Data access](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access)  
- **Permissions** :
  - `vectorsearch.dataObjects.query - DATA_READ`
- **Method is a long-running or streaming operation** : No.  
- **Filter for this method** : `
  protoPayload.methodName="google.cloud.vectorsearch.v1.DataObjectSearchService.AggregateDataObjects"
  `  

#### `BatchSearchDataObjects`

- **Method** : `google.cloud.vectorsearch.v1.DataObjectSearchService.BatchSearchDataObjects`  
- **Audit log type** : [Data access](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access)  
- **Permissions** :
  - `vectorsearch.dataObjects.search - DATA_READ`
- **Method is a long-running or streaming operation** : No.  
- **Filter for this method** : `
  protoPayload.methodName="google.cloud.vectorsearch.v1.DataObjectSearchService.BatchSearchDataObjects"
  `  

#### `QueryDataObjects`

- **Method** : `google.cloud.vectorsearch.v1.DataObjectSearchService.QueryDataObjects`  
- **Audit log type** : [Data access](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access)  
- **Permissions** :
  - `vectorsearch.dataObjects.query - DATA_READ`
- **Method is a long-running or streaming operation** : No.  
- **Filter for this method** : `
  protoPayload.methodName="google.cloud.vectorsearch.v1.DataObjectSearchService.QueryDataObjects"
  `  

#### `SearchDataObjects`

- **Method** : `google.cloud.vectorsearch.v1.DataObjectSearchService.SearchDataObjects`  
- **Audit log type** : [Data access](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access)  
- **Permissions** :
  - `vectorsearch.dataObjects.search - DATA_READ`
- **Method is a long-running or streaming operation** : No.  
- **Filter for this method** : `
  protoPayload.methodName="google.cloud.vectorsearch.v1.DataObjectSearchService.SearchDataObjects"
  `  

### `google.cloud.vectorsearch.v1.DataObjectService`

The following audit logs are associated with methods belonging to
`google.cloud.vectorsearch.v1.DataObjectService`.

#### `BatchCreateDataObjects`

- **Method** : `google.cloud.vectorsearch.v1.DataObjectService.BatchCreateDataObjects`  
- **Audit log type** : [Data access](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access)  
- **Permissions** :
  - `vectorsearch.dataObjects.create - DATA_WRITE`
- **Method is a long-running or streaming operation** : No.  
- **Filter for this method** : `
  protoPayload.methodName="google.cloud.vectorsearch.v1.DataObjectService.BatchCreateDataObjects"
  `  

#### `BatchDeleteDataObjects`

- **Method** : `google.cloud.vectorsearch.v1.DataObjectService.BatchDeleteDataObjects`  
- **Audit log type** : [Data access](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access)  
- **Permissions** :
  - `vectorsearch.dataObjects.delete - DATA_WRITE`
- **Method is a long-running or streaming operation** : No.  
- **Filter for this method** : `
  protoPayload.methodName="google.cloud.vectorsearch.v1.DataObjectService.BatchDeleteDataObjects"
  `  

#### `BatchUpdateDataObjects`

- **Method** : `google.cloud.vectorsearch.v1.DataObjectService.BatchUpdateDataObjects`  
- **Audit log type** : [Data access](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access)  
- **Permissions** :
  - `vectorsearch.dataObjects.update - DATA_WRITE`
- **Method is a long-running or streaming operation** : No.  
- **Filter for this method** : `
  protoPayload.methodName="google.cloud.vectorsearch.v1.DataObjectService.BatchUpdateDataObjects"
  `  

#### `CreateDataObject`

- **Method** : `google.cloud.vectorsearch.v1.DataObjectService.CreateDataObject`  
- **Audit log type** : [Data access](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access)  
- **Permissions** :
  - `vectorsearch.dataObjects.create - DATA_WRITE`
- **Method is a long-running or streaming operation** : No.  
- **Filter for this method** : `
  protoPayload.methodName="google.cloud.vectorsearch.v1.DataObjectService.CreateDataObject"
  `  

#### `DeleteDataObject`

- **Method** : `google.cloud.vectorsearch.v1.DataObjectService.DeleteDataObject`  
- **Audit log type** : [Data access](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access)  
- **Permissions** :
  - `vectorsearch.dataObjects.delete - DATA_WRITE`
- **Method is a long-running or streaming operation** : No.  
- **Filter for this method** : `
  protoPayload.methodName="google.cloud.vectorsearch.v1.DataObjectService.DeleteDataObject"
  `  

#### `GetDataObject`

- **Method** : `google.cloud.vectorsearch.v1.DataObjectService.GetDataObject`  
- **Audit log type** : [Data access](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access)  
- **Permissions** :
  - `vectorsearch.dataObjects.get - DATA_READ`
- **Method is a long-running or streaming operation** : No.  
- **Filter for this method** : `
  protoPayload.methodName="google.cloud.vectorsearch.v1.DataObjectService.GetDataObject"
  `  

#### `UpdateDataObject`

- **Method** : `google.cloud.vectorsearch.v1.DataObjectService.UpdateDataObject`  
- **Audit log type** : [Data access](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access)  
- **Permissions** :
  - `vectorsearch.dataObjects.update - DATA_WRITE`
- **Method is a long-running or streaming operation** : No.  
- **Filter for this method** : `
  protoPayload.methodName="google.cloud.vectorsearch.v1.DataObjectService.UpdateDataObject"
  `  

### `google.cloud.vectorsearch.v1.VectorSearchService`

The following audit logs are associated with methods belonging to
`google.cloud.vectorsearch.v1.VectorSearchService`.

#### `CreateCollection`

- **Method** : `google.cloud.vectorsearch.v1.VectorSearchService.CreateCollection`  
- **Audit log type** : [Admin activity](https://docs.cloud.google.com/logging/docs/audit.md.txt#admin-activity)  
- **Permissions** :
  - `vectorsearch.collections.create - ADMIN_WRITE`
- **Method is a long-running or streaming operation** : [**Long-running operation**](https://docs.cloud.google.com/logging/docs/audit/understanding-audit-logs.md.txt#lro)   
- **Filter for this method** : `
  protoPayload.methodName="google.cloud.vectorsearch.v1.VectorSearchService.CreateCollection"
  `  

#### `CreateIndex`

- **Method** : `google.cloud.vectorsearch.v1.VectorSearchService.CreateIndex`  
- **Audit log type** : [Admin activity](https://docs.cloud.google.com/logging/docs/audit.md.txt#admin-activity)  
- **Permissions** :
  - `vectorsearch.indexes.create - ADMIN_WRITE`
- **Method is a long-running or streaming operation** : [**Long-running operation**](https://docs.cloud.google.com/logging/docs/audit/understanding-audit-logs.md.txt#lro)   
- **Filter for this method** : `
  protoPayload.methodName="google.cloud.vectorsearch.v1.VectorSearchService.CreateIndex"
  `  

#### `DeleteCollection`

- **Method** : `google.cloud.vectorsearch.v1.VectorSearchService.DeleteCollection`  
- **Audit log type** : [Admin activity](https://docs.cloud.google.com/logging/docs/audit.md.txt#admin-activity)  
- **Permissions** :
  - `vectorsearch.indexes.delete - ADMIN_WRITE`
- **Method is a long-running or streaming operation** : [**Long-running operation**](https://docs.cloud.google.com/logging/docs/audit/understanding-audit-logs.md.txt#lro)   
- **Filter for this method** : `
  protoPayload.methodName="google.cloud.vectorsearch.v1.VectorSearchService.DeleteCollection"
  `  

#### `DeleteIndex`

- **Method** : `google.cloud.vectorsearch.v1.VectorSearchService.DeleteIndex`  
- **Audit log type** : [Admin activity](https://docs.cloud.google.com/logging/docs/audit.md.txt#admin-activity)  
- **Permissions** :
  - `vectorsearch.indexes.delete - ADMIN_WRITE`
- **Method is a long-running or streaming operation** : [**Long-running operation**](https://docs.cloud.google.com/logging/docs/audit/understanding-audit-logs.md.txt#lro)   
- **Filter for this method** : `
  protoPayload.methodName="google.cloud.vectorsearch.v1.VectorSearchService.DeleteIndex"
  `  

#### `ExportDataObjects`

- **Method** : `google.cloud.vectorsearch.v1.VectorSearchService.ExportDataObjects`  
- **Audit log type** : [Data access](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access)  
- **Permissions** :
  - `vectorsearch.dataObjects.export - DATA_READ`
- **Method is a long-running or streaming operation** : [**Long-running operation**](https://docs.cloud.google.com/logging/docs/audit/understanding-audit-logs.md.txt#lro)   
- **Filter for this method** : `
  protoPayload.methodName="google.cloud.vectorsearch.v1.VectorSearchService.ExportDataObjects"
  `  

#### `GetCollection`

- **Method** : `google.cloud.vectorsearch.v1.VectorSearchService.GetCollection`  
- **Audit log type** : [Data access](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access)  
- **Permissions** :
  - `vectorsearch.collections.get - ADMIN_READ`
- **Method is a long-running or streaming operation** : No.  
- **Filter for this method** : `
  protoPayload.methodName="google.cloud.vectorsearch.v1.VectorSearchService.GetCollection"
  `  

#### `GetIndex`

- **Method** : `google.cloud.vectorsearch.v1.VectorSearchService.GetIndex`  
- **Audit log type** : [Data access](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access)  
- **Permissions** :
  - `vectorsearch.indexes.get - ADMIN_READ`
- **Method is a long-running or streaming operation** : No.  
- **Filter for this method** : `
  protoPayload.methodName="google.cloud.vectorsearch.v1.VectorSearchService.GetIndex"
  `  

#### `ImportDataObjects`

- **Method** : `google.cloud.vectorsearch.v1.VectorSearchService.ImportDataObjects`  
- **Audit log type** : [Data access](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access)  
- **Permissions** :
  - `vectorsearch.dataObjects.import - DATA_WRITE`
- **Method is a long-running or streaming operation** : [**Long-running operation**](https://docs.cloud.google.com/logging/docs/audit/understanding-audit-logs.md.txt#lro)   
- **Filter for this method** : `
  protoPayload.methodName="google.cloud.vectorsearch.v1.VectorSearchService.ImportDataObjects"
  `  

#### `ListCollections`

- **Method** : `google.cloud.vectorsearch.v1.VectorSearchService.ListCollections`  
- **Audit log type** : [Data access](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access)  
- **Permissions** :
  - `vectorsearch.collections.list - ADMIN_READ`
- **Method is a long-running or streaming operation** : No.  
- **Filter for this method** : `
  protoPayload.methodName="google.cloud.vectorsearch.v1.VectorSearchService.ListCollections"
  `  

#### `ListIndexes`

- **Method** : `google.cloud.vectorsearch.v1.VectorSearchService.ListIndexes`  
- **Audit log type** : [Data access](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access)  
- **Permissions** :
  - `vectorsearch.indexes.list - ADMIN_READ`
- **Method is a long-running or streaming operation** : No.  
- **Filter for this method** : `
  protoPayload.methodName="google.cloud.vectorsearch.v1.VectorSearchService.ListIndexes"
  `  

#### `UpdateCollection`

- **Method** : `google.cloud.vectorsearch.v1.VectorSearchService.UpdateCollection`  
- **Audit log type** : [Admin activity](https://docs.cloud.google.com/logging/docs/audit.md.txt#admin-activity)  
- **Permissions** :
  - `vectorsearch.collections.update - ADMIN_WRITE`
- **Method is a long-running or streaming operation** : [**Long-running operation**](https://docs.cloud.google.com/logging/docs/audit/understanding-audit-logs.md.txt#lro)   
- **Filter for this method** : `
  protoPayload.methodName="google.cloud.vectorsearch.v1.VectorSearchService.UpdateCollection"
  `  

#### `UpdateIndex`

- **Method** : `google.cloud.vectorsearch.v1.VectorSearchService.UpdateIndex`  
- **Audit log type** : [Admin activity](https://docs.cloud.google.com/logging/docs/audit.md.txt#admin-activity)  
- **Permissions** :
  - `vectorsearch.indexes.update - ADMIN_WRITE`
- **Method is a long-running or streaming operation** : [**Long-running operation**](https://docs.cloud.google.com/logging/docs/audit/understanding-audit-logs.md.txt#lro)   
- **Filter for this method** : `
  protoPayload.methodName="google.cloud.vectorsearch.v1.VectorSearchService.UpdateIndex"
  `  

### `google.cloud.vectorsearch.v1alpha.DataObjectSearchService`

The following audit logs are associated with methods belonging to
`google.cloud.vectorsearch.v1alpha.DataObjectSearchService`.

#### `AggregateDataObjects`

- **Method** : `google.cloud.vectorsearch.v1alpha.DataObjectSearchService.AggregateDataObjects`  
- **Audit log type** : [Data access](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access)  
- **Permissions** :
  - `vectorsearch.dataObjects.query - DATA_READ`
- **Method is a long-running or streaming operation** : No.  
- **Filter for this method** : `
  protoPayload.methodName="google.cloud.vectorsearch.v1alpha.DataObjectSearchService.AggregateDataObjects"
  `  

#### `BatchSearchDataObjects`

- **Method** : `google.cloud.vectorsearch.v1alpha.DataObjectSearchService.BatchSearchDataObjects`  
- **Audit log type** : [Data access](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access)  
- **Permissions** :
  - `vectorsearch.dataObjects.search - DATA_READ`
- **Method is a long-running or streaming operation** : No.  
- **Filter for this method** : `
  protoPayload.methodName="google.cloud.vectorsearch.v1alpha.DataObjectSearchService.BatchSearchDataObjects"
  `  

#### `QueryDataObjects`

- **Method** : `google.cloud.vectorsearch.v1alpha.DataObjectSearchService.QueryDataObjects`  
- **Audit log type** : [Data access](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access)  
- **Permissions** :
  - `vectorsearch.dataObjects.query - DATA_READ`
- **Method is a long-running or streaming operation** : No.  
- **Filter for this method** : `
  protoPayload.methodName="google.cloud.vectorsearch.v1alpha.DataObjectSearchService.QueryDataObjects"
  `  

#### `SearchDataObjects`

- **Method** : `google.cloud.vectorsearch.v1alpha.DataObjectSearchService.SearchDataObjects`  
- **Audit log type** : [Data access](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access)  
- **Permissions** :
  - `vectorsearch.dataObjects.search - DATA_READ`
- **Method is a long-running or streaming operation** : No.  
- **Filter for this method** : `
  protoPayload.methodName="google.cloud.vectorsearch.v1alpha.DataObjectSearchService.SearchDataObjects"
  `  

### `google.cloud.vectorsearch.v1alpha.DataObjectService`

The following audit logs are associated with methods belonging to
`google.cloud.vectorsearch.v1alpha.DataObjectService`.

#### `BatchCreateDataObjects`

- **Method** : `google.cloud.vectorsearch.v1alpha.DataObjectService.BatchCreateDataObjects`  
- **Audit log type** : [Data access](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access)  
- **Permissions** :
  - `vectorsearch.dataObjects.create - DATA_WRITE`
- **Method is a long-running or streaming operation** : No.  
- **Filter for this method** : `
  protoPayload.methodName="google.cloud.vectorsearch.v1alpha.DataObjectService.BatchCreateDataObjects"
  `  

#### `BatchDeleteDataObjects`

- **Method** : `google.cloud.vectorsearch.v1alpha.DataObjectService.BatchDeleteDataObjects`  
- **Audit log type** : [Data access](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access)  
- **Permissions** :
  - `vectorsearch.dataObjects.delete - DATA_WRITE`
- **Method is a long-running or streaming operation** : No.  
- **Filter for this method** : `
  protoPayload.methodName="google.cloud.vectorsearch.v1alpha.DataObjectService.BatchDeleteDataObjects"
  `  

#### `BatchUpdateDataObjects`

- **Method** : `google.cloud.vectorsearch.v1alpha.DataObjectService.BatchUpdateDataObjects`  
- **Audit log type** : [Data access](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access)  
- **Permissions** :
  - `vectorsearch.dataObjects.update - DATA_WRITE`
- **Method is a long-running or streaming operation** : No.  
- **Filter for this method** : `
  protoPayload.methodName="google.cloud.vectorsearch.v1alpha.DataObjectService.BatchUpdateDataObjects"
  `  

#### `CreateDataObject`

- **Method** : `google.cloud.vectorsearch.v1alpha.DataObjectService.CreateDataObject`  
- **Audit log type** : [Data access](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access)  
- **Permissions** :
  - `vectorsearch.dataObjects.create - DATA_WRITE`
- **Method is a long-running or streaming operation** : No.  
- **Filter for this method** : `
  protoPayload.methodName="google.cloud.vectorsearch.v1alpha.DataObjectService.CreateDataObject"
  `  

#### `DeleteDataObject`

- **Method** : `google.cloud.vectorsearch.v1alpha.DataObjectService.DeleteDataObject`  
- **Audit log type** : [Data access](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access)  
- **Permissions** :
  - `vectorsearch.dataObjects.delete - DATA_WRITE`
- **Method is a long-running or streaming operation** : No.  
- **Filter for this method** : `
  protoPayload.methodName="google.cloud.vectorsearch.v1alpha.DataObjectService.DeleteDataObject"
  `  

#### `GetDataObject`

- **Method** : `google.cloud.vectorsearch.v1alpha.DataObjectService.GetDataObject`  
- **Audit log type** : [Data access](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access)  
- **Permissions** :
  - `vectorsearch.dataObjects.get - DATA_READ`
- **Method is a long-running or streaming operation** : No.  
- **Filter for this method** : `
  protoPayload.methodName="google.cloud.vectorsearch.v1alpha.DataObjectService.GetDataObject"
  `  

#### `UpdateDataObject`

- **Method** : `google.cloud.vectorsearch.v1alpha.DataObjectService.UpdateDataObject`  
- **Audit log type** : [Data access](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access)  
- **Permissions** :
  - `vectorsearch.dataObjects.update - DATA_WRITE`
- **Method is a long-running or streaming operation** : No.  
- **Filter for this method** : `
  protoPayload.methodName="google.cloud.vectorsearch.v1alpha.DataObjectService.UpdateDataObject"
  `  

### `google.cloud.vectorsearch.v1alpha.DataStoreService`

The following audit logs are associated with methods belonging to
`google.cloud.vectorsearch.v1alpha.DataStoreService`.

#### `UpdateDataStore`

- **Method** : `google.cloud.vectorsearch.v1alpha.DataStoreService.UpdateDataStore`  
- **Audit log type** : [Admin activity](https://docs.cloud.google.com/logging/docs/audit.md.txt#admin-activity)  
- **Permissions** :
  - `vectorsearch.dataStores.update - ADMIN_WRITE`
- **Method is a long-running or streaming operation** : [**Long-running operation**](https://docs.cloud.google.com/logging/docs/audit/understanding-audit-logs.md.txt#lro)   
- **Filter for this method** : `
  protoPayload.methodName="google.cloud.vectorsearch.v1alpha.DataStoreService.UpdateDataStore"
  `  

### `google.cloud.vectorsearch.v1alpha.DocumentService`

The following audit logs are associated with methods belonging to
`google.cloud.vectorsearch.v1alpha.DocumentService`.

#### `GetDocument`

- **Method** : `google.cloud.vectorsearch.v1alpha.DocumentService.GetDocument`  
- **Audit log type** : [Data access](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access)  
- **Permissions** :
  - `vectorsearch.documents.get - DATA_READ`
- **Method is a long-running or streaming operation** : No.  
- **Filter for this method** : `
  protoPayload.methodName="google.cloud.vectorsearch.v1alpha.DocumentService.GetDocument"
  `  

#### `ListDocuments`

- **Method** : `google.cloud.vectorsearch.v1alpha.DocumentService.ListDocuments`  
- **Audit log type** : [Data access](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access)  
- **Permissions** :
  - `vectorsearch.documents.list - DATA_READ`
- **Method is a long-running or streaming operation** : No.  
- **Filter for this method** : `
  protoPayload.methodName="google.cloud.vectorsearch.v1alpha.DocumentService.ListDocuments"
  `  

### `google.cloud.vectorsearch.v1alpha.VectorSearchService`

The following audit logs are associated with methods belonging to
`google.cloud.vectorsearch.v1alpha.VectorSearchService`.

#### `CreateCollection`

- **Method** : `google.cloud.vectorsearch.v1alpha.VectorSearchService.CreateCollection`  
- **Audit log type** : [Admin activity](https://docs.cloud.google.com/logging/docs/audit.md.txt#admin-activity)  
- **Permissions** :
  - `vectorsearch.collections.create - ADMIN_WRITE`
- **Method is a long-running or streaming operation** : [**Long-running operation**](https://docs.cloud.google.com/logging/docs/audit/understanding-audit-logs.md.txt#lro)   
- **Filter for this method** : `
  protoPayload.methodName="google.cloud.vectorsearch.v1alpha.VectorSearchService.CreateCollection"
  `  

#### `CreateIndex`

- **Method** : `google.cloud.vectorsearch.v1alpha.VectorSearchService.CreateIndex`  
- **Audit log type** : [Admin activity](https://docs.cloud.google.com/logging/docs/audit.md.txt#admin-activity)  
- **Permissions** :
  - `vectorsearch.indexes.create - ADMIN_WRITE`
- **Method is a long-running or streaming operation** : [**Long-running operation**](https://docs.cloud.google.com/logging/docs/audit/understanding-audit-logs.md.txt#lro)   
- **Filter for this method** : `
  protoPayload.methodName="google.cloud.vectorsearch.v1alpha.VectorSearchService.CreateIndex"
  `  

#### `DeleteCollection`

- **Method** : `google.cloud.vectorsearch.v1alpha.VectorSearchService.DeleteCollection`  
- **Audit log type** : [Admin activity](https://docs.cloud.google.com/logging/docs/audit.md.txt#admin-activity)  
- **Permissions** :
  - `vectorsearch.indexes.delete - ADMIN_WRITE`
- **Method is a long-running or streaming operation** : [**Long-running operation**](https://docs.cloud.google.com/logging/docs/audit/understanding-audit-logs.md.txt#lro)   
- **Filter for this method** : `
  protoPayload.methodName="google.cloud.vectorsearch.v1alpha.VectorSearchService.DeleteCollection"
  `  

#### `DeleteIndex`

- **Method** : `google.cloud.vectorsearch.v1alpha.VectorSearchService.DeleteIndex`  
- **Audit log type** : [Admin activity](https://docs.cloud.google.com/logging/docs/audit.md.txt#admin-activity)  
- **Permissions** :
  - `vectorsearch.indexes.delete - ADMIN_WRITE`
- **Method is a long-running or streaming operation** : [**Long-running operation**](https://docs.cloud.google.com/logging/docs/audit/understanding-audit-logs.md.txt#lro)   
- **Filter for this method** : `
  protoPayload.methodName="google.cloud.vectorsearch.v1alpha.VectorSearchService.DeleteIndex"
  `  

#### `ExportDataObjects`

- **Method** : `google.cloud.vectorsearch.v1alpha.VectorSearchService.ExportDataObjects`  
- **Audit log type** : [Data access](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access)  
- **Permissions** :
  - `vectorsearch.dataObjects.export - DATA_READ`
- **Method is a long-running or streaming operation** : [**Long-running operation**](https://docs.cloud.google.com/logging/docs/audit/understanding-audit-logs.md.txt#lro)   
- **Filter for this method** : `
  protoPayload.methodName="google.cloud.vectorsearch.v1alpha.VectorSearchService.ExportDataObjects"
  `  

#### `GetCollection`

- **Method** : `google.cloud.vectorsearch.v1alpha.VectorSearchService.GetCollection`  
- **Audit log type** : [Data access](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access)  
- **Permissions** :
  - `vectorsearch.collections.get - ADMIN_READ`
- **Method is a long-running or streaming operation** : No.  
- **Filter for this method** : `
  protoPayload.methodName="google.cloud.vectorsearch.v1alpha.VectorSearchService.GetCollection"
  `  

#### `GetIndex`

- **Method** : `google.cloud.vectorsearch.v1alpha.VectorSearchService.GetIndex`  
- **Audit log type** : [Data access](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access)  
- **Permissions** :
  - `vectorsearch.indexes.get - ADMIN_READ`
- **Method is a long-running or streaming operation** : No.  
- **Filter for this method** : `
  protoPayload.methodName="google.cloud.vectorsearch.v1alpha.VectorSearchService.GetIndex"
  `  

#### `ImportDataObjects`

- **Method** : `google.cloud.vectorsearch.v1alpha.VectorSearchService.ImportDataObjects`  
- **Audit log type** : [Data access](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access)  
- **Permissions** :
  - `vectorsearch.dataObjects.import - DATA_WRITE`
- **Method is a long-running or streaming operation** : [**Long-running operation**](https://docs.cloud.google.com/logging/docs/audit/understanding-audit-logs.md.txt#lro)   
- **Filter for this method** : `
  protoPayload.methodName="google.cloud.vectorsearch.v1alpha.VectorSearchService.ImportDataObjects"
  `  

#### `ListCollections`

- **Method** : `google.cloud.vectorsearch.v1alpha.VectorSearchService.ListCollections`  
- **Audit log type** : [Data access](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access)  
- **Permissions** :
  - `vectorsearch.collections.list - ADMIN_READ`
- **Method is a long-running or streaming operation** : No.  
- **Filter for this method** : `
  protoPayload.methodName="google.cloud.vectorsearch.v1alpha.VectorSearchService.ListCollections"
  `  

#### `ListIndexes`

- **Method** : `google.cloud.vectorsearch.v1alpha.VectorSearchService.ListIndexes`  
- **Audit log type** : [Data access](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access)  
- **Permissions** :
  - `vectorsearch.indexes.list - ADMIN_READ`
- **Method is a long-running or streaming operation** : No.  
- **Filter for this method** : `
  protoPayload.methodName="google.cloud.vectorsearch.v1alpha.VectorSearchService.ListIndexes"
  `  

#### `UpdateCollection`

- **Method** : `google.cloud.vectorsearch.v1alpha.VectorSearchService.UpdateCollection`  
- **Audit log type** : [Admin activity](https://docs.cloud.google.com/logging/docs/audit.md.txt#admin-activity)  
- **Permissions** :
  - `vectorsearch.collections.update - ADMIN_WRITE`
- **Method is a long-running or streaming operation** : [**Long-running operation**](https://docs.cloud.google.com/logging/docs/audit/understanding-audit-logs.md.txt#lro)   
- **Filter for this method** : `
  protoPayload.methodName="google.cloud.vectorsearch.v1alpha.VectorSearchService.UpdateCollection"
  `  

#### `UpdateIndex`

- **Method** : `google.cloud.vectorsearch.v1alpha.VectorSearchService.UpdateIndex`  
- **Audit log type** : [Admin activity](https://docs.cloud.google.com/logging/docs/audit.md.txt#admin-activity)  
- **Permissions** :
  - `vectorsearch.indexes.update - ADMIN_WRITE`
- **Method is a long-running or streaming operation** : [**Long-running operation**](https://docs.cloud.google.com/logging/docs/audit/understanding-audit-logs.md.txt#lro)   
- **Filter for this method** : `
  protoPayload.methodName="google.cloud.vectorsearch.v1alpha.VectorSearchService.UpdateIndex"
  `  

### `google.cloud.vectorsearch.v1beta.DataObjectSearchService`

The following audit logs are associated with methods belonging to
`google.cloud.vectorsearch.v1beta.DataObjectSearchService`.

#### `AggregateDataObjects`

- **Method** : `google.cloud.vectorsearch.v1beta.DataObjectSearchService.AggregateDataObjects`  
- **Audit log type** : [Data access](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access)  
- **Permissions** :
  - `vectorsearch.dataObjects.query - DATA_READ`
- **Method is a long-running or streaming operation** : No.  
- **Filter for this method** : `
  protoPayload.methodName="google.cloud.vectorsearch.v1beta.DataObjectSearchService.AggregateDataObjects"
  `  

#### `BatchSearchDataObjects`

- **Method** : `google.cloud.vectorsearch.v1beta.DataObjectSearchService.BatchSearchDataObjects`  
- **Audit log type** : [Data access](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access)  
- **Permissions** :
  - `vectorsearch.dataObjects.search - DATA_READ`
- **Method is a long-running or streaming operation** : No.  
- **Filter for this method** : `
  protoPayload.methodName="google.cloud.vectorsearch.v1beta.DataObjectSearchService.BatchSearchDataObjects"
  `  

#### `QueryDataObjects`

- **Method** : `google.cloud.vectorsearch.v1beta.DataObjectSearchService.QueryDataObjects`  
- **Audit log type** : [Data access](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access)  
- **Permissions** :
  - `vectorsearch.dataObjects.query - DATA_READ`
- **Method is a long-running or streaming operation** : No.  
- **Filter for this method** : `
  protoPayload.methodName="google.cloud.vectorsearch.v1beta.DataObjectSearchService.QueryDataObjects"
  `  

#### `SearchDataObjects`

- **Method** : `google.cloud.vectorsearch.v1beta.DataObjectSearchService.SearchDataObjects`  
- **Audit log type** : [Data access](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access)  
- **Permissions** :
  - `vectorsearch.dataObjects.search - DATA_READ`
- **Method is a long-running or streaming operation** : No.  
- **Filter for this method** : `
  protoPayload.methodName="google.cloud.vectorsearch.v1beta.DataObjectSearchService.SearchDataObjects"
  `  

### `google.cloud.vectorsearch.v1beta.DataObjectService`

The following audit logs are associated with methods belonging to
`google.cloud.vectorsearch.v1beta.DataObjectService`.

#### `BatchCreateDataObjects`

- **Method** : `google.cloud.vectorsearch.v1beta.DataObjectService.BatchCreateDataObjects`  
- **Audit log type** : [Data access](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access)  
- **Permissions** :
  - `vectorsearch.dataObjects.create - DATA_WRITE`
- **Method is a long-running or streaming operation** : No.  
- **Filter for this method** : `
  protoPayload.methodName="google.cloud.vectorsearch.v1beta.DataObjectService.BatchCreateDataObjects"
  `  

#### `BatchDeleteDataObjects`

- **Method** : `google.cloud.vectorsearch.v1beta.DataObjectService.BatchDeleteDataObjects`  
- **Audit log type** : [Data access](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access)  
- **Permissions** :
  - `vectorsearch.dataObjects.delete - DATA_WRITE`
- **Method is a long-running or streaming operation** : No.  
- **Filter for this method** : `
  protoPayload.methodName="google.cloud.vectorsearch.v1beta.DataObjectService.BatchDeleteDataObjects"
  `  

#### `BatchUpdateDataObjects`

- **Method** : `google.cloud.vectorsearch.v1beta.DataObjectService.BatchUpdateDataObjects`  
- **Audit log type** : [Data access](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access)  
- **Permissions** :
  - `vectorsearch.dataObjects.update - DATA_WRITE`
- **Method is a long-running or streaming operation** : No.  
- **Filter for this method** : `
  protoPayload.methodName="google.cloud.vectorsearch.v1beta.DataObjectService.BatchUpdateDataObjects"
  `  

#### `CreateDataObject`

- **Method** : `google.cloud.vectorsearch.v1beta.DataObjectService.CreateDataObject`  
- **Audit log type** : [Data access](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access)  
- **Permissions** :
  - `vectorsearch.dataObjects.create - DATA_WRITE`
- **Method is a long-running or streaming operation** : No.  
- **Filter for this method** : `
  protoPayload.methodName="google.cloud.vectorsearch.v1beta.DataObjectService.CreateDataObject"
  `  

#### `DeleteDataObject`

- **Method** : `google.cloud.vectorsearch.v1beta.DataObjectService.DeleteDataObject`  
- **Audit log type** : [Data access](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access)  
- **Permissions** :
  - `vectorsearch.dataObjects.delete - DATA_WRITE`
- **Method is a long-running or streaming operation** : No.  
- **Filter for this method** : `
  protoPayload.methodName="google.cloud.vectorsearch.v1beta.DataObjectService.DeleteDataObject"
  `  

#### `GetDataObject`

- **Method** : `google.cloud.vectorsearch.v1beta.DataObjectService.GetDataObject`  
- **Audit log type** : [Data access](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access)  
- **Permissions** :
  - `vectorsearch.dataObjects.get - DATA_READ`
- **Method is a long-running or streaming operation** : No.  
- **Filter for this method** : `
  protoPayload.methodName="google.cloud.vectorsearch.v1beta.DataObjectService.GetDataObject"
  `  

#### `UpdateDataObject`

- **Method** : `google.cloud.vectorsearch.v1beta.DataObjectService.UpdateDataObject`  
- **Audit log type** : [Data access](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access)  
- **Permissions** :
  - `vectorsearch.dataObjects.update - DATA_WRITE`
- **Method is a long-running or streaming operation** : No.  
- **Filter for this method** : `
  protoPayload.methodName="google.cloud.vectorsearch.v1beta.DataObjectService.UpdateDataObject"
  `  

### `google.cloud.vectorsearch.v1beta.DataStoreService`

The following audit logs are associated with methods belonging to
`google.cloud.vectorsearch.v1beta.DataStoreService`.

#### `UpdateDataStore`

- **Method** : `google.cloud.vectorsearch.v1beta.DataStoreService.UpdateDataStore`  
- **Audit log type** : [Admin activity](https://docs.cloud.google.com/logging/docs/audit.md.txt#admin-activity)  
- **Permissions** :
  - `vectorsearch.dataStores.update - ADMIN_WRITE`
- **Method is a long-running or streaming operation** : [**Long-running operation**](https://docs.cloud.google.com/logging/docs/audit/understanding-audit-logs.md.txt#lro)   
- **Filter for this method** : `
  protoPayload.methodName="google.cloud.vectorsearch.v1beta.DataStoreService.UpdateDataStore"
  `  

### `google.cloud.vectorsearch.v1beta.DocumentService`

The following audit logs are associated with methods belonging to
`google.cloud.vectorsearch.v1beta.DocumentService`.

#### `GetDocument`

- **Method** : `google.cloud.vectorsearch.v1beta.DocumentService.GetDocument`  
- **Audit log type** : [Data access](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access)  
- **Permissions** :
  - `vectorsearch.documents.get - DATA_READ`
- **Method is a long-running or streaming operation** : No.  
- **Filter for this method** : `
  protoPayload.methodName="google.cloud.vectorsearch.v1beta.DocumentService.GetDocument"
  `  

#### `ListDocuments`

- **Method** : `google.cloud.vectorsearch.v1beta.DocumentService.ListDocuments`  
- **Audit log type** : [Data access](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access)  
- **Permissions** :
  - `vectorsearch.documents.list - DATA_READ`
- **Method is a long-running or streaming operation** : No.  
- **Filter for this method** : `
  protoPayload.methodName="google.cloud.vectorsearch.v1beta.DocumentService.ListDocuments"
  `  

### `google.cloud.vectorsearch.v1beta.VectorSearchService`

The following audit logs are associated with methods belonging to
`google.cloud.vectorsearch.v1beta.VectorSearchService`.

#### `CreateCollection`

- **Method** : `google.cloud.vectorsearch.v1beta.VectorSearchService.CreateCollection`  
- **Audit log type** : [Admin activity](https://docs.cloud.google.com/logging/docs/audit.md.txt#admin-activity)  
- **Permissions** :
  - `vectorsearch.collections.create - ADMIN_WRITE`
- **Method is a long-running or streaming operation** : [**Long-running operation**](https://docs.cloud.google.com/logging/docs/audit/understanding-audit-logs.md.txt#lro)   
- **Filter for this method** : `
  protoPayload.methodName="google.cloud.vectorsearch.v1beta.VectorSearchService.CreateCollection"
  `  

#### `CreateIndex`

- **Method** : `google.cloud.vectorsearch.v1beta.VectorSearchService.CreateIndex`  
- **Audit log type** : [Admin activity](https://docs.cloud.google.com/logging/docs/audit.md.txt#admin-activity)  
- **Permissions** :
  - `vectorsearch.indexes.create - ADMIN_WRITE`
- **Method is a long-running or streaming operation** : [**Long-running operation**](https://docs.cloud.google.com/logging/docs/audit/understanding-audit-logs.md.txt#lro)   
- **Filter for this method** : `
  protoPayload.methodName="google.cloud.vectorsearch.v1beta.VectorSearchService.CreateIndex"
  `  

#### `DeleteCollection`

- **Method** : `google.cloud.vectorsearch.v1beta.VectorSearchService.DeleteCollection`  
- **Audit log type** : [Admin activity](https://docs.cloud.google.com/logging/docs/audit.md.txt#admin-activity)  
- **Permissions** :
  - `vectorsearch.indexes.delete - ADMIN_WRITE`
- **Method is a long-running or streaming operation** : [**Long-running operation**](https://docs.cloud.google.com/logging/docs/audit/understanding-audit-logs.md.txt#lro)   
- **Filter for this method** : `
  protoPayload.methodName="google.cloud.vectorsearch.v1beta.VectorSearchService.DeleteCollection"
  `  

#### `DeleteIndex`

- **Method** : `google.cloud.vectorsearch.v1beta.VectorSearchService.DeleteIndex`  
- **Audit log type** : [Admin activity](https://docs.cloud.google.com/logging/docs/audit.md.txt#admin-activity)  
- **Permissions** :
  - `vectorsearch.indexes.delete - ADMIN_WRITE`
- **Method is a long-running or streaming operation** : [**Long-running operation**](https://docs.cloud.google.com/logging/docs/audit/understanding-audit-logs.md.txt#lro)   
- **Filter for this method** : `
  protoPayload.methodName="google.cloud.vectorsearch.v1beta.VectorSearchService.DeleteIndex"
  `  

#### `ExportDataObjects`

- **Method** : `google.cloud.vectorsearch.v1beta.VectorSearchService.ExportDataObjects`  
- **Audit log type** : [Data access](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access)  
- **Permissions** :
  - `vectorsearch.dataObjects.export - DATA_READ`
- **Method is a long-running or streaming operation** : [**Long-running operation**](https://docs.cloud.google.com/logging/docs/audit/understanding-audit-logs.md.txt#lro)   
- **Filter for this method** : `
  protoPayload.methodName="google.cloud.vectorsearch.v1beta.VectorSearchService.ExportDataObjects"
  `  

#### `GetCollection`

- **Method** : `google.cloud.vectorsearch.v1beta.VectorSearchService.GetCollection`  
- **Audit log type** : [Data access](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access)  
- **Permissions** :
  - `vectorsearch.collections.get - ADMIN_READ`
- **Method is a long-running or streaming operation** : No.  
- **Filter for this method** : `
  protoPayload.methodName="google.cloud.vectorsearch.v1beta.VectorSearchService.GetCollection"
  `  

#### `GetIndex`

- **Method** : `google.cloud.vectorsearch.v1beta.VectorSearchService.GetIndex`  
- **Audit log type** : [Data access](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access)  
- **Permissions** :
  - `vectorsearch.indexes.get - ADMIN_READ`
- **Method is a long-running or streaming operation** : No.  
- **Filter for this method** : `
  protoPayload.methodName="google.cloud.vectorsearch.v1beta.VectorSearchService.GetIndex"
  `  

#### `ImportDataObjects`

- **Method** : `google.cloud.vectorsearch.v1beta.VectorSearchService.ImportDataObjects`  
- **Audit log type** : [Data access](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access)  
- **Permissions** :
  - `vectorsearch.dataObjects.import - DATA_WRITE`
- **Method is a long-running or streaming operation** : [**Long-running operation**](https://docs.cloud.google.com/logging/docs/audit/understanding-audit-logs.md.txt#lro)   
- **Filter for this method** : `
  protoPayload.methodName="google.cloud.vectorsearch.v1beta.VectorSearchService.ImportDataObjects"
  `  

#### `ListCollections`

- **Method** : `google.cloud.vectorsearch.v1beta.VectorSearchService.ListCollections`  
- **Audit log type** : [Data access](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access)  
- **Permissions** :
  - `vectorsearch.collections.list - ADMIN_READ`
- **Method is a long-running or streaming operation** : No.  
- **Filter for this method** : `
  protoPayload.methodName="google.cloud.vectorsearch.v1beta.VectorSearchService.ListCollections"
  `  

#### `ListIndexes`

- **Method** : `google.cloud.vectorsearch.v1beta.VectorSearchService.ListIndexes`  
- **Audit log type** : [Data access](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access)  
- **Permissions** :
  - `vectorsearch.indexes.list - ADMIN_READ`
- **Method is a long-running or streaming operation** : No.  
- **Filter for this method** : `
  protoPayload.methodName="google.cloud.vectorsearch.v1beta.VectorSearchService.ListIndexes"
  `  

#### `UpdateCollection`

- **Method** : `google.cloud.vectorsearch.v1beta.VectorSearchService.UpdateCollection`  
- **Audit log type** : [Admin activity](https://docs.cloud.google.com/logging/docs/audit.md.txt#admin-activity)  
- **Permissions** :
  - `vectorsearch.collections.update - ADMIN_WRITE`
- **Method is a long-running or streaming operation** : [**Long-running operation**](https://docs.cloud.google.com/logging/docs/audit/understanding-audit-logs.md.txt#lro)   
- **Filter for this method** : `
  protoPayload.methodName="google.cloud.vectorsearch.v1beta.VectorSearchService.UpdateCollection"
  `  

#### `UpdateIndex`

- **Method** : `google.cloud.vectorsearch.v1beta.VectorSearchService.UpdateIndex`  
- **Audit log type** : [Admin activity](https://docs.cloud.google.com/logging/docs/audit.md.txt#admin-activity)  
- **Permissions** :
  - `vectorsearch.indexes.update - ADMIN_WRITE`
- **Method is a long-running or streaming operation** : [**Long-running operation**](https://docs.cloud.google.com/logging/docs/audit/understanding-audit-logs.md.txt#lro)   
- **Filter for this method** : `
  protoPayload.methodName="google.cloud.vectorsearch.v1beta.VectorSearchService.UpdateIndex"
  `  

### `google.longrunning.Operations`

The following audit logs are associated with methods belonging to
`google.longrunning.Operations`.

#### `CancelOperation`

- **Method** : `google.longrunning.Operations.CancelOperation`  
- **Audit log type** : [Admin activity](https://docs.cloud.google.com/logging/docs/audit.md.txt#admin-activity)  
- **Permissions** :
  - `vectorsearch.operations.cancel - ADMIN_WRITE`
- **Method is a long-running or streaming operation** : No.  
- **Filter for this method** : `
  protoPayload.methodName="google.longrunning.Operations.CancelOperation"
  `  

#### `DeleteOperation`

- **Method** : `google.longrunning.Operations.DeleteOperation`  
- **Audit log type** : [Admin activity](https://docs.cloud.google.com/logging/docs/audit.md.txt#admin-activity)  
- **Permissions** :
  - `vectorsearch.operations.delete - ADMIN_WRITE`
- **Method is a long-running or streaming operation** : No.  
- **Filter for this method** : `
  protoPayload.methodName="google.longrunning.Operations.DeleteOperation"
  `  

#### `GetOperation`

- **Method** : `google.longrunning.Operations.GetOperation`  
- **Audit log type** : [Data access](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access)  
- **Permissions** :
  - `vectorsearch.operations.get - ADMIN_READ`
- **Method is a long-running or streaming operation** : No.  
- **Filter for this method** : `
  protoPayload.methodName="google.longrunning.Operations.GetOperation"
  `  

#### `ListOperations`

- **Method** : `google.longrunning.Operations.ListOperations`  
- **Audit log type** : [Data access](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access)  
- **Permissions** :
  - `vectorsearch.operations.list - ADMIN_READ`
- **Method is a long-running or streaming operation** : No.  
- **Filter for this method** : `
  protoPayload.methodName="google.longrunning.Operations.ListOperations"
  `  

## Methods that don't produce audit logs

A method might not produce audit logs for one or more of the following
reasons:

- It is a high volume method involving significant log generation and storage costs.
- It has low auditing value.
- Another audit or platform log already provides method coverage.

<br />

The following methods don't produce audit logs:

- `google.cloud.location.Locations.GetLocation`
- `google.cloud.location.Locations.ListLocations`
- `google.longrunning.Operations.WaitOperation`