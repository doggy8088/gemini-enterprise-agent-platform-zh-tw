---
title: "SearchDataObjectsResponse"
original_title: "SearchDataObjectsResponse"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/SearchDataObjectsResponse"
lastmod: "2026-06-09T17:56:40+00:00"
---

# SearchDataObjectsResponse

搜尋請求的回應。

| JSON 表示法 |
|---|
| ``` { "results": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/SearchDataObjectsResponse#SearchResult`) } ], "nextPageToken": string, "searchResponseMetadata": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/SearchDataObjectsResponse#SearchResponseMetadata`) } } ``` |

| 欄位 ||
|---|---|
| `results[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/SearchDataObjectsResponse#SearchResult`)`` 僅供輸出。符合搜尋條件的 dataObject 清單。 |
| `nextPageToken` | `string` 僅供輸出。用於擷取下一頁結果的 token。將其傳入 \[DataObjectSearchService.SearchDataObjectsRequest.page_token\]\[\] 即可取得該頁。 |
| `searchResponseMetadata` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/SearchDataObjectsResponse#SearchResponseMetadata`)`` 僅供輸出。搜尋執行相關的中繼資料。 |

## SearchResult

單筆搜尋結果。

| JSON 表示法 |
|---|
| ``` { "dataObject": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.dataObjects#DataObject`) }, "distance": number } ``` |

| 欄位 ||
|---|---|
| `dataObject` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.dataObjects#DataObject`)`` 僅供輸出。相符的資料物件。 |
| `distance` | `number` 僅供輸出。BatchSearchDataObjects 傳回的相似度距離或排序器分數。 |

## SearchResponseMetadata

搜尋執行相關的中繼資料。

| JSON 表示法 |
|---|
| ``` { "warnings": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/Shared.Types/ListOperationsResponse#Status`) } ], // Union field `index_type` can be only one of the following: "usedIndex": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/SearchDataObjectsResponse#IndexInfo`) }, "usedKnn": boolean // End of list of possible types for union field `index_type`. } ``` |

| 欄位 ||
|---|---|
| `warnings[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/Shared.Types/ListOperationsResponse#Status`)`` 僅供輸出。執行期間發生的警告或非嚴重錯誤。 |
| Union field `index_type`。所使用的索引類型。`index_type` 只能是下列其中之一： ||
| `usedIndex` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/SearchDataObjectsResponse#IndexInfo`)`` 表示搜尋使用了特定的索引。 |
| `usedKnn` | `boolean` 僅供輸出。若為 true，表示搜尋使用了系統預設的 K 近鄰（KNN）索引引擎。 |

## IndexInfo

表示搜尋所用索引的訊息。

| JSON 表示法 |
|---|
| ``` { "name": string } ``` |

| 欄位 ||
|---|---|
| `name` | `string` 僅供輸出。搜尋所用索引的資源名稱。格式：`projects/{project}/locations/{location}/collections/{collection}/indexes/{index}` |
