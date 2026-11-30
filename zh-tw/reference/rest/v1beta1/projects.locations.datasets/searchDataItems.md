---
title: "方法：projects.locations.datasets.searchDataItems"
original_title: "Method: projects.locations.datasets.searchDataItems"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.datasets/searchDataItems"
lastmod: "2026-10-22T16:02:32+00:00"
---

**完整名稱**：projects.locations.datasets.searchDataItems

搜尋 Dataset 中的 DataItem。

### 端點

get `https://{service-endpoint}/v1beta1/{dataset}:searchDataItems`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`dataset` `string` 必填。要從中搜尋 DataItem 的 Dataset 資源名稱。格式：`projects/{project}/locations/{location}/datasets/{dataset}`

### 查詢參數

`savedQuery
(deprecated)` `string` SavedQuery 的資源名稱（使用者介面中的註解集）。格式：`projects/{project}/locations/{location}/datasets/{dataset}/savedQueries/{savedQuery}` 所有搜尋都會在此 SavedQuery 的脈絡下進行。
`dataLabelingJob` `string` DataLabelingJob 的資源名稱。格式：`projects/{project}/locations/{location}/dataLabelingJobs/{dataLabelingJob}` 若設定此欄位，所有搜尋都會在此 DataLabelingJob 的脈絡下進行。
`dataItemFilter` `string` 用於篩選要傳回的 DataItem 的運算式。

- `data_item_id` - 適用於 = 或 !=。
- `labeled` - 適用於 = 或 !=。
- `has_annotation(ANNOTATION_SPEC_ID)` - 僅適用於在 SavedQuery 或 DataLabelingJob 的脈絡下，至少有一個 annotationSpecId = `ANNOTATION_SPEC_ID` 的註解的 DataItem。

例如：

- `dataItem=1`
- `has_annotation(5)`
`annotationsFilter
(deprecated)` `string` 用於篩選每個 DataItem 要傳回的 Annotation 的運算式。\* `annotationSpecId` - 適用於 = 或 !=。
`annotationFilters[]` `string` 指定每個 DataItem 要傳回哪些 Annotation 的運算式。符合任一條件的 Annotation 都會傳回。\* `annotationSpecId` - 適用於 = 或 !=。必須指定 `savedQueryId=` - 註解應屬的已儲存查詢 ID。
`fieldMask` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#field-mask` format)`` 遮罩，用於指定要讀取 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.datasets/searchDataItems#DataItemView` 的哪些欄位。

這是以逗號分隔的欄位完整名稱清單。範例：`"user.displayName,photo"`。
`annotationsLimit` `integer` 若設定此值，每個 DataItemView 最多只會傳回這麼多個 Annotation。最大值為 1000。若未設定，則會使用最大值。
`pageSize` `integer` 要求的頁面大小。伺服器傳回的結果可能會少於要求的數量。預設與最大頁面大小為 100。
`orderBy
(deprecated)` `string` 以逗號分隔的排序欄位清單，依遞增順序排序。在欄位名稱後加上 "desc" 可改為遞減排序。
`pageToken` `string` 用於識別伺服器要傳回的結果頁面的 token，通常透過前一次 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.datasets/searchDataItems#google.cloud.aiplatform.v1beta1.DatasetService.SearchDataItems` 呼叫的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.datasets/searchDataItems#body.SearchDataItemsResponse.FIELDS.next_page_token` 取得。
`order` `Union type` 以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `orderByDataItem` `string` 以逗號分隔的資料項目欄位清單，依遞增順序排序。在欄位名稱後加上 "desc" 可改為遞減排序。
`orderByAnnotation` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.datasets/searchDataItems#OrderByAnnotation`)`` 可根據註解屬性為結果排序的運算式。
互斥欄位結束。

### 請求主體

請求主體必須為空。

### 回應主體

針對 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.datasets/searchDataItems#google.cloud.aiplatform.v1beta1.DatasetService.SearchDataItems` 的回應訊息。

若成功，回應主體包含以下結構的資料：
欄位 `dataItemViews[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.datasets/searchDataItems#DataItemView`)`` 讀取到的 DataItemView。
`nextPageToken` `string` 用於擷取下一頁結果的 token。請傳遞至 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.datasets/searchDataItems#body.QUERY_PARAMETERS.page_token` 以取得該頁。

| JSON 表示法 |
|---|
| ``` { "dataItemViews": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.datasets/searchDataItems#DataItemView`) } ], "nextPageToken": string } ``` |

### IAM 權限

在 `dataset` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.dataItems.list`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。

## OrderByAnnotation

可根據註解屬性為結果排序的運算式。
欄位 `savedQuery` `string` 必填。Annotation 的已儲存查詢。只有屬於此已儲存查詢的 Annotation 才會納入排序考量。
`orderBy` `string` 以逗號分隔的註解欄位清單，依遞增順序排序。在欄位名稱後加上 "desc" 可改為遞減排序。還必須指定 savedQuery。

| JSON 表示法 |
|---|
| ``` { "savedQuery": string, "orderBy": string } ``` |

## DataItemView

單一 DataItem 及其 Annotation 的容器。
欄位 `dataItem` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/DataItem`)`` 該 DataItem。
`annotations[]` ``object (`Annotation`)`` DataItem 上的 Annotation。若 DataItem 應傳回的 Annotation 過多，此欄位會依請求中的 annotationsLimit 截斷。若有截斷，hasTruncatedAnnotations 會設為 true。
`hasTruncatedAnnotations` `boolean` 僅在 Annotation 欄位遭到截斷時才為 True。若此 DataItem 符合請求 annotationFilter 的 Annotation 數量，超過 annotationsLimit 允許傳回的數量，便會發生這種情況。請注意，若因欄位遮罩而未傳回 Annotation 欄位，則無論 Annotation 有多少個，此欄位都不會設為 true。

| JSON 表示法 |
|---|
| ``` { "dataItem": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/DataItem`) }, "annotations": [ { object (`Annotation`) } ], "hasTruncatedAnnotations": boolean } ``` |
