---
title: "方法：projects.locations.datasets.import"
original_title: "Method: projects.locations.datasets.import"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.datasets/import"
lastmod: "2026-10-22T16:02:47+00:00"
---

**完整名稱**：projects.locations.datasets.import

將資料匯入資料集。

### 端點

post `https://{service-endpoint}/v1beta1/{name}:import`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`name` `string` 必填。資料集資源的名稱。格式：`projects/{project}/locations/{location}/datasets/{dataset}`

### 請求主體

請求主體包含下列結構的資料：
欄位 `importConfigs[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.datasets/import#ImportDataConfig`)`` 必填。所需的輸入位置。所有輸入位置的內容將會以一批次匯入。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Operation` 的執行個體。

### IAM 權限

在 `name` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.datasets.import`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。

## ImportDataConfig

說明我們將資料匯入資料集的來源位置，以及將套用到 DataItems 與 Annotations 的標籤。
欄位 `dataItemLabels` `map (key: string, value: string)` 將套用到新匯入 DataItems 的標籤。若要匯入的 DataItem 與資料集中已存在的 DataItem 相同，這些標籤會附加到已存在 DataItem 的標籤上；若先前已匯入具有相同 key 的標籤，則舊的標籤值會被覆寫。若同一匯入資料作業中的兩個 DataItems 相同，標籤會合併；若此時發生 key 衝突，則會隨機選取其中一個值。若內容位元組相同（例如圖片位元組或 PDF 位元組），兩個 DataItems 即視為相同。這些標籤會被 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.datasets/import#ImportDataConfig.FIELDS.import_schema_uri` 所參照的索引檔案（例如 jsonl 檔案）中指定的 Annotation 標籤覆寫。
`annotationLabels` `map (key: string, value: string)` 將套用到新匯入 Annotations 的標籤。若兩個 Annotations 相同，其中一個會被去重。若其 `payload`、`payloadSchemaUri` 與所有 `labels` 均相同，兩個 Annotations 即視為相同。這些標籤會被 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.datasets/import#ImportDataConfig.FIELDS.import_schema_uri` 所參照的索引檔案（例如 jsonl 檔案）中指定的 Annotation 標籤覆寫。
`importSchemaUri` `string` 必填。指向存放於 Google Cloud Storage、描述匯入格式的 YAML 檔案。驗證將依據此結構描述進行。結構描述定義為 [OpenAPI 3.0.2 Schema Object](https://github.com/OAI/OpenAPI-Specification/blob/main/versions/3.0.2.md#schemaObject)。
`source` `Union type` 輸入的來源。以下是互斥欄位清單。在回應中最多只會設定其中一個欄位：`gcsSource` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/GcsSource`)`` 輸入內容的 Google Cloud Storage 位置。
互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { "dataItemLabels": { string: string, ... }, "annotationLabels": { string: string, ... }, "importSchemaUri": string, // source "gcsSource": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/GcsSource`) } // Union type } ``` |
