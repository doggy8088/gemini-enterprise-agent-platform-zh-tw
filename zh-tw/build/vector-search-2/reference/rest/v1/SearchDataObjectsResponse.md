---
title: "SearchDataObjectsResponse"
original_title: "SearchDataObjectsResponse"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1/SearchDataObjectsResponse"
lastmod: "2026-06-09T17:56:22+00:00"
---

# SearchDataObjectsResponse

搜尋請求的回應。

| JSON 表示法 |
|---|
| ``` { "results": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1/SearchDataObjectsResponse#SearchResult`) } ], "nextPageToken": string } ``` |

| 欄位 ||
|---|---|
| `results[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1/SearchDataObjectsResponse#SearchResult`)`` 僅供輸出。符合搜尋條件的 dataObject 清單。 |
| `nextPageToken` | `string` 僅供輸出。用於擷取下一頁結果的 token。將其傳入 \[DataObjectSearchService.SearchDataObjectsRequest.page_token\]\[\] 即可取得該頁。 |

## SearchResult

單筆搜尋結果。

| JSON 表示法 |
|---|
| ``` { "dataObject": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1/projects.locations.collections.dataObjects#DataObject`) }, "distance": number } ``` |

| 欄位 ||
|---|---|
| `dataObject` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1/projects.locations.collections.dataObjects#DataObject`)`` 僅供輸出。相符的資料物件。 |
| `distance` | `number` 僅供輸出。BatchSearchDataObjects 傳回的相似度距離或排序器分數。 |
