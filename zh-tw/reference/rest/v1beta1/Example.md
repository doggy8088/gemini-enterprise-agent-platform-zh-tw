---
title: "Example"
original_title: "Example"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Example"
lastmod: "2026-09-01T18:06:28+00:00"
---

欄位 `displayName` `string` 選填。Example 的顯示名稱。
`exampleId` `string` 選填。不可變更。範例的專屬識別碼。如果在新增範例時未指定，系統會產生 exampleId。
`createTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。這個 Example 建立的時間戳記。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的偏移量也可以接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`example_type` `Union type` 範例的類型。每種範例類型都有既定的格式。以下為互斥欄位清單，回應中最多只會設定其中一個欄位： `storedContentsExample` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Example#StoredContentsExample`)`` 供 GenerateContent 使用的對話記錄範例及其預期結果。
互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { "displayName": string, "exampleId": string, "createTime": string, // example_type "storedContentsExample": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Example#StoredContentsExample`) } // Union type } ``` |

## StoredContentsExample

供 GenerateContent 使用的 ContentsExample，並附 Example Store 儲存與擷取所需的資訊。
欄位 `searchKey` `string` 選填。(選填) 用於擷取的搜尋鍵。如果在上傳時未提供，搜尋鍵會依據 `searchKeyGenerationMethod` 提供的方法，從 `contentsExample.contents` 產生。產生的搜尋鍵會包含在擷取到的範例中。
`contentsExample` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Example#ContentsExample`)`` 必填。供 GenerateContent 使用的範例。
`searchKeyGenerationMethod` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/SearchKeyGenerationMethod`)`` 選填。用於從 `contentsExample.contents` 產生搜尋鍵的方法。如果提供了 `searchKey`，上傳範例時會忽略這個方法。

| JSON 表示法 |
|---|
| ``` { "searchKey": string, "contentsExample": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Example#ContentsExample`) }, "searchKeyGenerationMethod": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/SearchKeyGenerationMethod`) } } ``` |

## ContentsExample

與模型對話的單一範例。
欄位 `contents[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/Content`)`` 必填。與模型對話的內容，該對話產生了預期的輸出。
`expectedContents[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Example#ExpectedContent`)`` 必填。指定 `contents` 的預期輸出。為了表示多步驟推理，這是重複欄位，包含預期輸出的反覆步驟。

| JSON 表示法 |
|---|
| ``` { "contents": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/Content`) } ], "expectedContents": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Example#ExpectedContent`) } ] } ``` |

## ExpectedContent

預期輸出的單一步驟。
欄位 `content` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/Content`)`` 必填。單一步驟的內容。

| JSON 表示法 |
|---|
| ``` { "content": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/Content`) } } ``` |
