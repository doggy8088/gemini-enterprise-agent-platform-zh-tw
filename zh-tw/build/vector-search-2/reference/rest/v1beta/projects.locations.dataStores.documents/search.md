---
title: "方法：projects.locations.dataStores.documents.search"
original_title: "Method: projects.locations.dataStores.documents.search"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.dataStores.documents/search"
lastmod: "2026-11-11T17:59:14+00:00"
---

搜尋單一 DataStore 的 Documents。

傳回經排名的子文件片段，每個片段都會參照回其來源 Document，並附帶引用所需的出處資訊。

### HTTP 請求

`POST https://vectorsearch.googleapis.com/v1beta/{parent}/documents:search`

### 路徑參數

| Parameters ||
|---|---|
| `parent` | `string` 必填。要搜尋的 DataStore。格式：`projects/{project}/locations/{location}/dataStores/{dataStore}` |

### 請求主體

請求主體包含具有下列結構的資料：

| JSON representation |
|---|
| ``` { "topK": integer, "documentIds": [ string ], "rankingSpec": { object (`RankingSpec`) }, "filter": { object }, "outputFields": { object (`OutputFields`) }, // The following is a list of mutually exclusive fields. At most one of the // fields will be set in a response: "textQuery": { object (`TextQuery`) } // End of mutually exclusive fields. } ``` |

| Fields ||
|---|---|
| `topK` | `integer` 選填。要傳回的結果數量。預設為 10。大於 100 的值會強制轉換為 100。 |
| `documentIds[]` | `string` 選填。將搜尋限制在這些 Document ID。最多 100 個。若為空，則搜尋整個 DataStore。 |
| `rankingSpec` | ``object (`RankingSpec`)`` 選填。控制結果的排名方式。 |
| `filter` | ``object (`Struct` format)`` 選填。將搜尋限制在符合此篩選條件的片段，此為以 `DocumentSearchResult` 欄位路徑構成的 JSON 物件： - `metadata.<property>`：在 DataStore 的 `documentMetadataSchema` 中宣告的屬性，例如 `metadata.category`。 - `unstructured_details.page_range.start_page` 與 `.end_page`：適用於 `UNSTRUCTURED` DataStore。並非每個片段都有頁面範圍；請參閱 `UnstructuredSegmentDetails.page_range`。 - `video_details.start_offset` 與 `.end_offset`：以秒為單位，適用於 `VIDEO` DataStore。 比較運算子：`$eq`、`$ne`、`$lt`、`$lte`、`$gt`、`$gte`、`$in`、`$nin`、`$all` 與 `$exists`。可使用 `$and`、`$or` 與 `$not` 組合，巢狀深度最多兩層。例如：{"$and": \[{"metadata.year": {"$gte": 2025}}, {"unstructured_details.page_range.start_page": {"$lte": 20}}\]} |
| `outputFields` | ``object (`OutputFields`)`` 選填。要在每個結果上傳回的欄位。 |
| 必填。要搜尋的查詢。必須恰好設定一種類型的查詢。以下為互斥欄位清單。回應中最多只會設定其中一個欄位： ||
| `textQuery` | ``object (`TextQuery`)`` 文字查詢。 |
| 互斥欄位清單結束。 ||

### 回應主體

`DocumentSearchService.SearchDocuments` 的回應訊息。

若成功，回應主體包含具有下列結構的資料：

| JSON representation |
|---|
| ``` { "results": [ { object (`DocumentSearchResult`) } ], "warnings": [ { object (`Status`) } ] } ``` |

| Fields ||
|---|---|
| `results[]` | ``object (`DocumentSearchResult`)`` 僅供輸出。符合搜尋條件的相符文件片段，依相關性排序。 |
| `warnings[]` | ``object (`Status`)`` 僅供輸出。執行期間發生的警告或非嚴重錯誤。 |

### 授權範圍

需要下列其中一個 OAuth 範圍：

- `https://www.googleapis.com/auth/cloud-platform`
- `https://www.googleapis.com/auth/vectorsearch`
- `https://www.googleapis.com/auth/vectorsearch.readonly`

如需更多資訊，請參閱 [驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。

## TextQuery

文字查詢。

| JSON representation |
|---|
| ``` { "text": string } ``` |

| Fields ||
|---|---|
| `text` | `string` 必填。要搜尋的文字。 |

## RankingSpec

控制結果的排名方式。

| JSON representation |
|---|
| ``` { "rerankingSpec": { object (`RerankingSpec`) } } ``` |

| Fields ||
|---|---|
| `rerankingSpec` | ``object (`RerankingSpec`)`` 選填。控制重新排名階段。 |

## RerankingSpec

在混合檢索與 Reciprocal Rank Fusion (RRF) 之後，對候選結果套用語意重新排名的設定。

| JSON representation |
|---|
| ``` { "enabled": boolean, "rankOversamplingFactor": integer } ``` |

| Fields ||
|---|---|
| `enabled` | `boolean` 選填。是否對融合後的結果重新排名。預設為 false：除非呼叫端選擇啟用，否則結果會依 RRF 融合順序傳回。啟用時，重新排名會在 Vertex Ranking Service 上使用 `semantic-ranker-fast@latest`，且呼叫端的專案必須已啟用 Discovery Engine API。不支援 `VIDEO` DataStore：啟用此功能的請求會以 `INVALID_ARGUMENT` 失敗。 |
| `rankOversamplingFactor` | `integer` 選填。重新排名前對候選結果過度取樣的倍數。為重新排名擷取的候選總數為 `min(rankOversamplingFactor * topK, 200)`。重新排名後，結果會裁減至 `SearchDocumentsRequest.top_k`。除非 `enabled` 為 true，否則會忽略此欄位。啟用時預設為 5（擷取 `min(5 * topK, 200)` 個候選，最多 200 個）。如要在不做過度取樣的情況下重新排名，請將此欄位設為 1。 |

## OutputFields

要在每個 `DocumentSearchResult` 上傳回的欄位（除了每個結果都必然附帶的欄位之外）。

| JSON representation |
|---|
| ``` { "metadata": [ string ] } ``` |

| Fields ||
|---|---|
| `metadata[]` | `string` 選填。要在 `DocumentSearchResult.document.metadata` 中傳回的中繼資料屬性，名稱依 DataStore 的 `documentMetadataSchema` 中的宣告。巢狀屬性以其點分隔路徑命名，例如 `address.city`，不加 `filter` 所用的 `metadata.` 前置詞。`"*"` 會傳回所有已宣告的屬性。未設定則不傳回任何屬性。Document 沒有值的屬性會被省略。 |

## DocumentSearchResult

Document 的單一相符片段。

| JSON representation |
|---|
| ``` { "document": { object (`Document`) }, // The following is a list of mutually exclusive fields. At most one of the // fields will be set in a response: "videoDetails": { object (`VideoSegmentDetails`) }, "unstructuredDetails": { object (`UnstructuredSegmentDetails`) } // End of mutually exclusive fields. } ``` |

| Fields ||
|---|---|
| `document` | ``object (`Document`)`` 僅供輸出。此片段來源的 Document，包括其資源名稱與擷取來源的 Cloud Storage 位置。請注意，並非所有 Document 欄位都會填入。如需完整的 Document，請對傳回的 document 名稱呼叫 documents.get。 |
| 此片段在其 Document 中位置的詳細資訊。設定哪個欄位取決於父項 DataStore 的 `document_type`。以下為互斥欄位清單。回應中最多只會設定其中一個欄位： ||
| `videoDetails` | ``object (`VideoSegmentDetails`)`` 當父項 DataStore 的 `documentType` 為 `VIDEO` 時設定。 |
| `unstructuredDetails` | ``object (`UnstructuredSegmentDetails`)`` 當父項 DataStore 的 `documentType` 為 `UNSTRUCTURED` 時設定。 |
| 互斥欄位清單結束。 ||

## VideoSegmentDetails

定位片段在影片 Document 中的位置。

| JSON representation |
|---|
| ``` { "startOffset": string, "endOffset": string } ``` |

| Fields ||
|---|---|
| `startOffset` | ``string (`Duration` format)`` 僅供輸出。此片段的起始位置，相對於來源影片的開頭。以秒為單位的時間長度，最多九位小數位數，並以 '`s`' 結尾。範例：`"3.5s"`。 |
| `endOffset` | ``string (`Duration` format)`` 僅供輸出。此片段的結束位置，相對於來源影片的開頭。以秒為單位的時間長度，最多九位小數位數，並以 '`s`' 結尾。範例：`"3.5s"`。 |

## UnstructuredSegmentDetails

定位片段在非結構化 Document 中的位置，並附帶其文字。

| JSON representation |
|---|
| ``` { "contentSnippet": string, "pageRange": { object (`PageRange`) } } ``` |

| Fields ||
|---|---|
| `contentSnippet` | `string` 僅供輸出。片段的文字內容。 |
| `pageRange` | ``object (`PageRange`)`` 僅供輸出。片段在來源文件中的位置。適用於 PDF、PowerPoint 與 Excel 檔案，其中一頁分別為 PDF 的一頁、一張投影片或一張工作表。對於 HTML、純文字、Markdown、JSON、XML 與 Word 檔案，僅在檔案被切分為頁面時設定（使用數位剖析的 `pageSegmentationConfig`）；此時頁面為文字的連續區段，依序編號。 |

## PageRange

來源文件中的頁面範圍。頁面以 1 為起始編號，且範圍包含起訖頁；單一頁面以 `startPage == endPage` 表示。

| JSON representation |
|---|
| ``` { "startPage": string, "endPage": string } ``` |

| Fields ||
|---|---|
| `startPage` | `string (int64 format)` 僅供輸出。範圍的第一頁。 |
| `endPage` | `string (int64 format)` 僅供輸出。範圍的最後一頁。 |
