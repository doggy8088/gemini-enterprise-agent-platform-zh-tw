---
title: "方法：projects.locations.datasets.datasetVersions.list"
original_title: "Method: projects.locations.datasets.datasetVersions.list"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.datasets.datasetVersions/list"
lastmod: "2026-10-22T16:02:32+00:00"
---

**完整名稱**：projects.locations.datasets.datasetVersions.list

列出 Dataset 中的 DatasetVersion。

### 端點

get `https://{service-endpoint}/v1beta1/{parent}/datasetVersions`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`parent` `string` 必填。要列出 DatasetVersion 的 Dataset 資源名稱。格式：`projects/{project}/locations/{location}/datasets/{dataset}`

### 查詢參數

`filter` `string` 選填。標準清單篩選條件。
`pageSize` `integer` 選填。標準清單頁面大小。
`pageToken` `string` 選填。標準清單頁面 token。
`readMask` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#field-mask` format)`` 選填。指定要讀取哪些欄位的遮罩。

這是以逗號分隔的欄位完整名稱清單。範例：`"user.displayName,photo"`.
`orderBy` `string` 選填。以逗號分隔的排序欄位清單，依遞增順序排序。在欄位名稱後加上 "desc" 可改為遞減排序。

### 請求主體

請求主體必須為空。

### 回應主體

回應訊息：`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.datasets.datasetVersions/list#google.cloud.aiplatform.v1beta1.DatasetService.ListDatasetVersions`.

若成功，回應主體包含以下結構的資料：
欄位 `datasetVersions[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.datasets.datasetVersions#DatasetVersion`)`` 符合請求中指定篩選條件的 DatasetVersion 清單。
`nextPageToken` `string` 標準清單下一頁 token。

| JSON representation |
|---|
| ``` { "datasetVersions": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.datasets.datasetVersions#DatasetVersion`) } ], "nextPageToken": string } ``` |

### IAM 權限

在 `parent` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.datasetVersions.list`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。