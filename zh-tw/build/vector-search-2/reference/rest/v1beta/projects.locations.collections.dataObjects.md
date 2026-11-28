---
title: "REST 資源：projects.locations.collections.dataObjects"
original_title: "REST Resource: projects.locations.collections.dataObjects"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.dataObjects"
lastmod: "2026-06-09T17:56:50+00:00"
---

# REST 資源：projects.locations.collections.dataObjects

## Resource: DataObject

Vector Search 中的 dataObject 資源。

| JSON representation |
|---|
| ``` { "name": string, "dataObjectId": string, "createTime": string, "updateTime": string, "data": { object }, "vectors": { string: { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.dataObjects#Vector`) }, ... }, "etag": string } ``` |

| Fields ||
|---|---|
| `name` | `string` 識別碼。dataObject 的完整資源名稱。格式：`projects/{project}/locations/{location}/collections/{collection}/dataObjects/{dataObjectId}` dataObjectId 的長度必須為 1 到 63 個字元，且符合 [RFC1035](https://www.ietf.org/rfc/rfc1035.txt)。 |
| `dataObjectId` | `string` 僅供輸出。dataObject 的 id。 |
| `createTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。dataObject 的建立時間戳記。採用 RFC 3339 格式，產生的輸出永遠會正規化為 Z 格式，並使用 0、3、6 或 9 位小數位數。也接受「Z」以外的偏移值。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。 |
| `updateTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。dataObject 上次更新的時間戳記。採用 RFC 3339 格式，產生的輸出永遠會正規化為 Z 格式，並使用 0、3、6 或 9 位小數位數。也接受「Z」以外的偏移值。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。 |
| `data` | ``object (`https://protobuf.dev/reference/protobuf/google.protobuf#struct` format)`` 選填。dataObject 的資料。 |
| `vectors` | ``map (key: string, value: object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.dataObjects#Vector`))`` 選填。dataObject 的向量。包含一組 `"key": value` 配對清單的物件。範例：`{ "name": "wrench", "mass": "1.3kg", "count": "3" }`。 |
| `etag` | `string` 選填。dataObject 的 etag。 |

## Vector

可以是稠密或稀疏的向量。

| JSON representation |
|---|
| ``` { "values": [ number ], // Union field `vector_type` can be only one of the following: "dense": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.dataObjects#DenseVector`) }, "sparse": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.dataObjects#SparseVector`) } // End of list of possible types for union field `vector_type`. } ``` |

| Fields ||
|---|---|
| `values[] (deprecated)` | `number` > [!WARNING] > This item is deprecated! 已淘汰：請改用 `dense` 或 `sparse`。 |
| Union field `vector_type`. The type of the vector. `vector_type` can be only one of the following: ||
| `dense` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.dataObjects#DenseVector`)`` 稠密向量。 |
| `sparse` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.dataObjects#SparseVector`)`` 稀疏向量。 |

## DenseVector

稠密向量。

| JSON representation |
|---|
| ``` { "values": [ number ] } ``` |

| Fields ||
|---|---|
| `values[]` | `number` 必填。向量的值。 |

## SparseVector

稀疏向量。

| JSON representation |
|---|
| ``` { "values": [ number ], "indices": [ integer ] } ``` |

| Fields ||
|---|---|
| `values[]` | `number` 必填。向量的值。 |
| `indices[]` | `integer` 必填。與值相對應的索引。 |

| ## Methods ||
|---|---|
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.dataObjects/aggregate` | 彙總資料物件。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.dataObjects/batchCreate` | 建立一批 dataObjects。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.dataObjects/batchDelete` | 以批次方式刪除 dataObjects。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.dataObjects/batchSearch` | 以批次方式搜尋資料物件。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.dataObjects/batchUpdate` | 以批次方式更新 dataObjects。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.dataObjects/create` | 建立 dataObject。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.dataObjects/delete` | 刪除 dataObject。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.dataObjects/get` | 取得資料物件。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.dataObjects/patch` | 更新 dataObject。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.dataObjects/query` | 查詢資料物件。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.dataObjects/search` | 搜尋資料物件。 |
