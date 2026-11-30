---
title: "GroundingMetadata"
original_title: "GroundingMetadata"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/GroundingMetadata"
lastmod: "2026-09-01T18:06:28+00:00"
---

關於支持回應內容之來源的資訊。

啟用接地功能時，模型會針對回應中的主張傳回引用資訊。此物件包含擷取到的來源。
欄位 `webSearchQueries[]` `string` 選填。 用於產生內容的網頁搜尋查詢。 只有在接地來源為 Google Search 時，才會填入此欄位。
`imageSearchQueries[]` `string` 選填。 用於產生內容的圖片搜尋查詢。只有在接地來源為 Google Search 且已啟用 Image Search searchType 時，才會填入此欄位。
`retrievalQueries[]` `string` 選填。 由擷取工具執行的查詢。只有在接地來源為擷取工具（例如 Agent Platform Search）時，才會填入此欄位。
`groundingChunks[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/GroundingMetadata#GroundingChunk`)`` 從接地來源擷取的支持參照清單。當接地來源為 Google Search、Agent Platform Search 或 Google Maps 時，會填入此欄位。
`groundingSupports[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/GroundingMetadata#GroundingSupport`)`` 選填。 將產生的內容連結至接地片段的接地支持資訊清單。當接地來源為 Google Search 或 Agent Platform Search 時，會填入此欄位。
`sourceFlaggingUris[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/GroundingMetadata#SourceFlaggingUri`)`` 選填。 僅供輸出。 可用於檢舉地點或評論不當內容的 URI 清單。 只有在接地來源為 Google Maps 時，才會填入此欄位。
`searchEntryPoint` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/GroundingMetadata#SearchEntryPoint`)`` 選填。 可用於顯示搜尋結果的網頁搜尋進入點。 只有在接地來源為 Google Search 時，才會填入此欄位。
`retrievalMetadata` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/GroundingMetadata#RetrievalMetadata`)`` 選填。 僅供輸出。 與擷取接地來源相關的中繼資料。
`googleMapsWidgetContextToken
(deprecated)` `string`

> [!WARNING]
> This item is deprecated!

選填。 僅供輸出。 已淘汰：Grounding with Google Maps 中的 Google Maps 情境小工具行為即將淘汰；此欄位計畫移除，移除後將不再填入。

可用於搭配情境資料轉譯 Google Maps 小工具的 token。 只有在接地來源為 Google Maps 時，才會填入此欄位。

| JSON 表示法 |
|---|
| ``` { "webSearchQueries": [ string ], "imageSearchQueries": [ string ], "retrievalQueries": [ string ], "groundingChunks": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/GroundingMetadata#GroundingChunk`) } ], "groundingSupports": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/GroundingMetadata#GroundingSupport`) } ], "sourceFlaggingUris": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/GroundingMetadata#SourceFlaggingUri`) } ], "searchEntryPoint": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/GroundingMetadata#SearchEntryPoint`) }, "retrievalMetadata": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/GroundingMetadata#RetrievalMetadata`) }, "googleMapsWidgetContextToken": string } ``` |

## SearchEntryPoint

用於顯示 Google Search 結果的進入點。

當模型回應的接地來源為 Google Search 時，會填入 `SearchEntryPoint`。其中提供的資訊可用於在應用程式中顯示搜尋結果。
欄位 `renderedContent` `string` 選填。 可內嵌於網頁或應用程式 webview 的 HTML 片段。此片段會顯示搜尋結果，包含標題、URL 以及搜尋結果的簡短描述。
`sdkBlob` `string (https://developers.google.com/discovery/v1/type-format format)` 選填。 Base64 編碼的 JSON 物件，包含搜尋查詢清單及其對應的搜尋 URL。這些資訊可用於建立自訂搜尋 UI。

Base64 編碼的字串。

| JSON 表示法 |
|---|
| ``` { "renderedContent": string, "sdkBlob": string } ``` |

## GroundingChunk

支持模型所作主張的一項證據。

用於顯示模型主張的引用資訊。啟用接地功能時，模型會傳回 `GroundingChunk`，其中包含資訊來源的參照。
欄位 `chunk_type` `Union type` 接地片段的來源，可以是 Google Search、Agent Platform Search 或 Google Maps。 以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `web` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/GroundingMetadata#Web`)`` 來自網頁的接地片段，通常來自 Google Search。詳情請參閱 `Web` 訊息。
`retrievedContext` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/GroundingMetadata#RetrievedContext`)`` 由擷取工具（例如 Agent Platform Search）從資料來源擷取的接地片段。詳情請參閱 `RetrievedContext` 訊息
`maps` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/GroundingMetadata#Maps`)`` 來自 Google Maps 的接地片段。詳情請參閱 `Maps` 訊息。
互斥欄位結束。

| JSON 表示法 |
|---|
| ``` { // chunk_type "web": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/GroundingMetadata#Web`) }, "retrievedContext": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/GroundingMetadata#RetrievedContext`) }, "maps": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/GroundingMetadata#Maps`) } // Union type } ``` |

## Web

`Web` 片段是來自網頁的一項證據，包含網頁的 URI、頁面標題與網域。用於提供使用者連至資訊來源的連結。
欄位 `uri` `string` 包含證據的網頁 URI。
`title` `string` 包含證據的網頁標題。
`domain` `string` 包含證據的網頁網域。可用於篩除低品質來源。

| JSON 表示法 |
|---|
| ``` { "uri": string, "title": string, "domain": string } ``` |

## RetrievedContext

從資料來源擷取、用於為模型回應接地的上下文。當擷取工具從使用者提供的語料庫或公開資料集擷取資訊時使用。
欄位 `context_details` `Union type` 提供關於擷取上下文的工具專屬詳細資訊。如此可讓不同類型的擷取工具傳回各自專屬的中繼資料。 以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `ragChunk` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/RagChunk`)`` 檢索增強生成（RAG）擷取結果的額外上下文。只有在使用 RAG 擷取工具時，才會填入此欄位。
互斥欄位結束。 `uri` `string` 擷取之資料來源的 URI。
`title` `string` 擷取之資料來源的標題。
`text` `string` 擷取之資料來源的內容。
`documentName` `string` 僅供輸出。 所參照之 Agent Platform Search 文件的完整資源名稱。用於識別擷取到的特定文件。格式為 `projects/{project}/locations/{location}/collections/{collection}/dataStores/{dataStore}/branches/{branch}/documents/{document}`.

| JSON 表示法 |
|---|
| ``` { // context_details "ragChunk": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/RagChunk`) } // Union type "uri": string, "title": string, "text": string, "documentName": string } ``` |

## Maps

`Maps` 片段是來自 Google Maps 的一項證據，包含地點或路線資訊。用於提供使用者豐富的在地資訊。
欄位 `placeAnswerSources` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/GroundingMetadata#PlaceAnswerSources`)`` 用於產生地點答案的來源，包括用於產生答案的評論片段與相片，以及用於檢舉內容的 URI。
`uri` `string` 該地點的 URI。
`title` `string` 該地點的標題。
`text` `string` 地點答案的文字。
`placeId` `string` 此 Place 的資源名稱，格式為 `places/{placeId}`。可用於在 Google Maps API 中查詢該地點。

| JSON 表示法 |
|---|
| ``` { "placeAnswerSources": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/GroundingMetadata#PlaceAnswerSources`) }, "uri": string, "title": string, "text": string, "placeId": string } ``` |

## PlaceAnswerSources

用於產生地點答案的來源，包括用於產生答案的評論片段與相片，以及用於檢舉內容的 URI。
欄位 `reviewSnippets[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/GroundingMetadata#ReviewSnippet`)`` 用於產生答案的評論片段。

| JSON 表示法 |
|---|
| ``` { "reviewSnippets": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/GroundingMetadata#ReviewSnippet`) } ] } ``` |

## ReviewSnippet

用於產生答案的評論片段。
欄位 `reviewId` `string` 所參照評論的 ID。
`googleMapsUri` `string` 用於在 Google Maps 上顯示該評論的連結。
`title` `string` 該評論的標題。

| JSON 表示法 |
|---|
| ``` { "reviewId": string, "googleMapsUri": string, "title": string } ``` |

## GroundingSupport

模型回應中某個區段或部分的相關支持參照集合。
欄位 `groundingChunkIndices[]` `integer` `GroundingMetadata` 訊息中 `groundingChunks` 欄位的索引清單。這些索引會指出哪些接地片段支持內容區段中的主張。

例如，若此欄位的值為 `[1, 3]`，表示 `groundingChunks[1]` 與 `groundingChunks[3]` 是內容區段中該主張的來源。
`confidenceScores[]` `number` 支持參照的信心分數。此清單與 `groundingChunkIndices` 清單平行。分數介於 0.0 與 1.0 之間，分數越高，表示參照支持該主張的信心越高。

對於 Gemini 2.0 及更早版本，此清單的大小與 `groundingChunkIndices` 相同。對於 Gemini 2.5 及更新版本，此清單為空，應予以忽略。
`renderedParts[]` `integer` `GroundingMetadata` 訊息中 `renderedParts` 欄位的索引。這些索引會指出哪些轉譯部分與此支持訊息相關。
`segment` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/GroundingMetadata#Segment`)`` 此支持訊息適用的內容區段。

| JSON 表示法 |
|---|
| ``` { "groundingChunkIndices": [ integer ], "confidenceScores": [ number ], "renderedParts": [ integer ], "segment": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/GroundingMetadata#Segment`) } } ``` |

## Segment

內容的一個區段。
欄位 `partIndex` `integer` 僅供輸出。 此區段所屬 `Part` 物件的索引。可用於將此區段與內容的特定部分建立關聯。
`startIndex` `integer` 僅供輸出。 區段在 `Part` 中的起始索引，以位元組為單位。此為區段的起點（含），表示此索引處的位元組即為區段的第一個位元組。
`endIndex` `integer` 僅供輸出。 區段在 `Part` 中的結束索引，以位元組為單位。此為區段的終點（不含），表示區段包含的內容截至、但不包括此索引處的位元組。
`text` `string` 僅供輸出。 該區段的文字。

| JSON 表示法 |
|---|
| ``` { "partIndex": integer, "startIndex": integer, "endIndex": integer, "text": string } ``` |

## RetrievalMetadata

與擷取接地來源相關的中繼資料。 此為啟用接地功能時所傳回 `GroundingMetadata` 的一部分。
欄位 `googleSearchDynamicRetrievalScore` `number` 選填。 表示 Google Search 查詢有助於回答提示詞之可能性的分數。分數範圍為 `[0, 1]`。分數為 1 表示模型確信搜尋將有幫助，0 則表示無幫助。只有在啟用 Google Search 接地功能與動態擷取時，才會填入此分數。此分數用於判斷是否觸發搜尋。

| JSON 表示法 |
|---|
| ``` { "googleSearchDynamicRetrievalScore": number } ``` |

## SourceFlaggingUri

可用於檢舉地點或評論不當內容的 URI。只有在接地來源為 Google Maps 時，才會填入此欄位。
欄位 `sourceId` `string` 該地點或評論的 ID。
`flagContentUri` `string` 可用於檢舉該內容的 URI。

| JSON 表示法 |
|---|
| ``` { "sourceId": string, "flagContentUri": string } ``` |