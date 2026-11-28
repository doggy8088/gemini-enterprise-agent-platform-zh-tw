---
title: "Vector Search API"
original_title: "Vector Search API"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest"
lastmod: "2026-10-27T03:34:49+00:00"
---

# Vector Search API

Vector Search API 提供全代管、高效能且可擴展的向量資料庫，旨在支援新一代搜尋、推薦與生成式 AI 應用程式。它讓您透過簡單直覺的介面，儲存、索引並查詢您的資料及其對應的向量嵌入。透過 Vector Search，您可以為資料定義自訂結構定義、插入帶有相關中繼資料的物件、從資料自動產生嵌入，並執行快速的近似最近鄰（ANN）搜尋，大規模找出語意相似的項目。

## Service: vectorsearch.googleapis.com

若要呼叫此服務，建議您使用 Google 提供的[用戶端程式庫](https://cloud.google.com/apis/docs/client-libraries-explained)。如果您的應用程式需要使用自己的程式庫來呼叫此服務，請在發出 API 請求時使用下列資訊。

### 探索文件

[探索文件](https://developers.google.com/discovery/v1/reference/apis)是一種機器可讀的規格，用於描述及使用 REST API。它可用來建構用戶端程式庫、IDE 外掛程式，以及其他與 Google API 互動的工具。單一服務可能提供多份探索文件。此服務提供下列探索文件：

- <https://vectorsearch.googleapis.com/$discovery/rest?version=v1>
- <https://vectorsearch.googleapis.com/$discovery/rest?version=v1beta>

### 服務端點

[服務端點](https://cloud.google.com/apis/design/glossary#api_service_endpoint)是指指定 API 服務網路位址的基礎 URL。單一服務可能有多個服務端點。此服務有下列服務端點，且以下所有 URI 均相對於此服務端點：

- `https://vectorsearch.googleapis.com`

## REST 資源： [v1.projects.locations](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1/projects.locations)

| 方法 ||
|---|---|
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1/projects.locations/get` | `GET /v1/{name}` 取得位置的相關資訊。 |
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1/projects.locations/list` | `GET /v1/{name}/locations` 列出此服務所支援位置的相關資訊。 |

## REST 資源： [v1.projects.locations.collections](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1/projects.locations.collections)

| 方法 ||
|---|---|
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1/projects.locations.collections/create` | `POST /v1/{parent}/collections` 在指定的專案和位置中建立新的 Collection。 |
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1/projects.locations.collections/delete` | `DELETE /v1/{name}` 刪除單一 Collection。 |
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1/projects.locations.collections/exportDataObjects` | `POST /v1/{name}:exportDataObjects` 啟動長時間執行的操作，將 DataObjects 從 Collection 匯出。 |
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1/projects.locations.collections/get` | `GET /v1/{name}` 取得單一 Collection 的詳細資料。 |
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1/projects.locations.collections/importDataObjects` | `POST /v1/{name}:importDataObjects` 啟動長時間執行的操作，將 DataObjects 匯入 Collection。 |
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1/projects.locations.collections/list` | `GET /v1/{parent}/collections` 列出指定專案和位置中的 Collection。 |
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1/projects.locations.collections/patch` | `PATCH /v1/{collection.name}` 更新單一 Collection 的參數。 |

## REST 資源： [v1.projects.locations.collections.dataObjects](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1/projects.locations.collections.dataObjects)

| 方法 ||
|---|---|
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1/projects.locations.collections.dataObjects/aggregate` | `POST /v1/{parent}/dataObjects:aggregate` 彙總資料物件。 |
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1/projects.locations.collections.dataObjects/batchCreate` | `POST /v1/{parent}/dataObjects:batchCreate` 建立一批 dataObjects。 |
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1/projects.locations.collections.dataObjects/batchDelete` | `POST /v1/{parent}/dataObjects:batchDelete` 批次刪除 dataObjects。 |
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1/projects.locations.collections.dataObjects/batchSearch` | `POST /v1/{parent}/dataObjects:batchSearch` 批次搜尋資料物件。 |
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1/projects.locations.collections.dataObjects/batchUpdate` | `POST /v1/{parent}/dataObjects:batchUpdate` 批次更新 dataObjects。 |
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1/projects.locations.collections.dataObjects/create` | `POST /v1/{parent}/dataObjects` 建立 dataObject。 |
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1/projects.locations.collections.dataObjects/delete` | `DELETE /v1/{name}` 刪除 dataObject。 |
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1/projects.locations.collections.dataObjects/get` | `GET /v1/{name}` 取得資料物件。 |
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1/projects.locations.collections.dataObjects/patch` | `PATCH /v1/{dataObject.name}` 更新 dataObject。 |
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1/projects.locations.collections.dataObjects/query` | `POST /v1/{parent}/dataObjects:query` 查詢資料物件。 |
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1/projects.locations.collections.dataObjects/search` | `POST /v1/{parent}/dataObjects:search` 搜尋資料物件。 |

## REST 資源： [v1.projects.locations.collections.indexes](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1/projects.locations.collections.indexes)

| 方法 ||
|---|---|
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1/projects.locations.collections.indexes/create` | `POST /v1/{parent}/indexes` 在指定的專案和位置中建立新的 Index。 |
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1/projects.locations.collections.indexes/delete` | `DELETE /v1/{name}` 刪除單一 Index。 |
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1/projects.locations.collections.indexes/get` | `GET /v1/{name}` 取得單一 Index 的詳細資料。 |
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1/projects.locations.collections.indexes/list` | `GET /v1/{parent}/indexes` 列出指定專案和位置中的 Index。 |
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1/projects.locations.collections.indexes/patch` | `PATCH /v1/{index.name}` 更新單一 Index 的參數。 |

## REST 資源： [v1.projects.locations.operations](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1/projects.locations.operations)

| 方法 ||
|---|---|
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1/projects.locations.operations/cancel` | `POST /v1/{name}:cancel` 對長時間執行的操作啟動非同步取消。 |
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1/projects.locations.operations/delete` | `DELETE /v1/{name}` 刪除長時間執行的操作。 |
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1/projects.locations.operations/get` | `GET /v1/{name}` 取得長時間執行操作的最新狀態。 |
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1/projects.locations.operations/list` | `GET /v1/{name}/operations` 列出符合請求中指定篩選條件的操作。 |

## REST 資源： [v1beta.projects.locations](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations)

| 方法 ||
|---|---|
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations/get` | `GET /v1beta/{name}` 取得位置的相關資訊。 |
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations/list` | `GET /v1beta/{name}/locations` 列出此服務所支援位置的相關資訊。 |

## REST 資源： [v1beta.projects.locations.collections](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections)

| 方法 ||
|---|---|
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections/create` | `POST /v1beta/{parent}/collections` 在指定的專案和位置中建立新的 Collection。 |
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections/delete` | `DELETE /v1beta/{name}` 刪除單一 Collection。 |
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections/exportDataObjects` | `POST /v1beta/{name}:exportDataObjects` 啟動長時間執行的操作，將 DataObjects 從 Collection 匯出。 |
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections/get` | `GET /v1beta/{name}` 取得單一 Collection 的詳細資料。 |
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections/importDataObjects` | `POST /v1beta/{name}:importDataObjects` 啟動長時間執行的操作，將 DataObjects 匯入 Collection。 |
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections/list` | `GET /v1beta/{parent}/collections` 列出指定專案和位置中的 Collection。 |
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections/patch` | `PATCH /v1beta/{collection.name}` 更新單一 Collection 的參數。 |

## REST 資源： [v1beta.projects.locations.collections.dataObjects](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.dataObjects)

| 方法 ||
|---|---|
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.dataObjects/aggregate` | `POST /v1beta/{parent}/dataObjects:aggregate` 彙總資料物件。 |
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.dataObjects/batchCreate` | `POST /v1beta/{parent}/dataObjects:batchCreate` 建立一批 dataObjects。 |
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.dataObjects/batchDelete` | `POST /v1beta/{parent}/dataObjects:batchDelete` 批次刪除 dataObjects。 |
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.dataObjects/batchSearch` | `POST /v1beta/{parent}/dataObjects:batchSearch` 批次搜尋資料物件。 |
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.dataObjects/batchUpdate` | `POST /v1beta/{parent}/dataObjects:batchUpdate` 批次更新 dataObjects。 |
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.dataObjects/create` | `POST /v1beta/{parent}/dataObjects` 建立 dataObject。 |
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.dataObjects/delete` | `DELETE /v1beta/{name}` 刪除 dataObject。 |
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.dataObjects/get` | `GET /v1beta/{name}` 取得資料物件。 |
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.dataObjects/patch` | `PATCH /v1beta/{dataObject.name}` 更新 dataObject。 |
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.dataObjects/query` | `POST /v1beta/{parent}/dataObjects:query` 查詢資料物件。 |
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.dataObjects/search` | `POST /v1beta/{parent}/dataObjects:search` 搜尋資料物件。 |

## REST 資源： [v1beta.projects.locations.collections.indexes](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.indexes)

| 方法 ||
|---|---|
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.indexes/create` | `POST /v1beta/{parent}/indexes` 在指定的專案和位置中建立新的 Index。 |
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.indexes/delete` | `DELETE /v1beta/{name}` 刪除單一 Index。 |
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.indexes/get` | `GET /v1beta/{name}` 取得單一 Index 的詳細資料。 |
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.indexes/list` | `GET /v1beta/{parent}/indexes` 列出指定專案和位置中的 Index。 |
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.indexes/patch` | `PATCH /v1beta/{index.name}` 更新單一 Index 的參數。 |

## REST 資源： [v1beta.projects.locations.operations](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.operations)

| 方法 ||
|---|---|
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.operations/cancel` | `POST /v1beta/{name}:cancel` 對長時間執行的操作啟動非同步取消。 |
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.operations/delete` | `DELETE /v1beta/{name}` 刪除長時間執行的操作。 |
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.operations/get` | `GET /v1beta/{name}` 取得長時間執行操作的最新狀態。 |
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.operations/list` | `GET /v1beta/{name}/operations` 列出符合請求中指定篩選條件的操作。 |