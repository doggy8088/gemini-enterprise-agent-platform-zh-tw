---
title: "NearestNeighborSearchOperationMetadata"
original_title: "NearestNeighborSearchOperationMetadata"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/NearestNeighborSearchOperationMetadata"
lastmod: "2026-06-09T17:57:15+00:00"
---

# NearestNeighborSearchOperationMetadata

與 Matching Engine 索引相關的執行階段作業中繼資料。
欄位 `contentValidationStats[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/NearestNeighborSearchOperationMetadata#ContentValidationStats`)`` 要插入或更新至 Matching Engine 索引資源的內容（依檔案區分）的驗證統計資料。若在 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.indexes#Index.FIELDS.metadata` 中提供 contentsDeltaUri，即會填入此欄位。請注意，目前對於毀損或格式不受支援的檔案，我們不會提供這些檔案的統計資料。
`dataBytesCount` `string (https://developers.google.com/discovery/v1/type-format format)` 已擷取的資料大小（以位元組為單位）。

| JSON 表示法 |
|---|
| ``` { "contentValidationStats": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/NearestNeighborSearchOperationMetadata#ContentValidationStats`) } ], "dataBytesCount": string } ``` |

## ContentValidationStats

欄位 `sourceGcsUri` `string` 指向使用者值區中原始檔案的 Cloud Storage URI。
`validRecordCount` `string (https://developers.google.com/discovery/v1/type-format format)` 此檔案中已成功處理的記錄數量。
`invalidRecordCount` `string (https://developers.google.com/discovery/v1/type-format format)` 此檔案中因驗證錯誤而略過的記錄數量。
`partialErrors[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/NearestNeighborSearchOperationMetadata#RecordError`)`` 無法剖析的無效記錄所遇到的部分失敗詳細資訊。最多會回報 50 個部分錯誤。
`validSparseRecordCount` `string (https://developers.google.com/discovery/v1/type-format format)` 此檔案中已成功處理的稀疏記錄數量。
`invalidSparseRecordCount` `string (https://developers.google.com/discovery/v1/type-format format)` 此檔案中因驗證錯誤而略過的稀疏記錄數量。

| JSON 表示法 |
|---|
| ``` { "sourceGcsUri": string, "validRecordCount": string, "invalidRecordCount": string, "partialErrors": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/NearestNeighborSearchOperationMetadata#RecordError`) } ], "validSparseRecordCount": string, "invalidSparseRecordCount": string } ``` |

## RecordError

欄位 `errorType` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/RecordErrorType`)`` 此記錄的錯誤類型。
`errorMessage` `string` 向使用者顯示、協助其修正錯誤的人類可讀訊息。請注意，此訊息可能不時變更，您的程式碼應以 errorType 作為判斷依據。
`sourceGcsUri` `string` 指向使用者值區中原始檔案的 Cloud Storage URI。
`embeddingId` `string` 若無法剖析嵌入 ID，則為空值。
`rawRecord` `string` 此記錄的原始內容。

| JSON 表示法 |
|---|
| ``` { "errorType": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/RecordErrorType`), "errorMessage": string, "sourceGcsUri": string, "embeddingId": string, "rawRecord": string } ``` |
