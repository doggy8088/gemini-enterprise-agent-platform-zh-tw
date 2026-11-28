---
title: "方法：projects.locations.collections.exportDataObjects"
original_title: "Method: projects.locations.collections.exportDataObjects"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections/exportDataObjects"
lastmod: "2026-06-09T17:57:11+00:00"
---

# 方法：projects.locations.collections.exportDataObjects

啟動長時間執行的作業，將 DataObjects 從 Collection 匯出。

### HTTP 請求

`POST https://vectorsearch.googleapis.com/v1beta/{name}:exportDataObjects`

### 路徑參數

| 參數 ||
|---|---|
| `name` | `string` 必填。要匯出 Data Objects 的 Collection 資源名稱。格式：`projects/{project}/locations/{location}/collections/{collection}`。 |

### 請求主體

請求主體包含以下結構的資料：

| JSON 表示法 |
|---|
| ``` { // Union field `destination` can be only one of the following: "gcsDestination": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections/exportDataObjects#GcsExportDestination`) } // End of list of possible types for union field `destination`. } ``` |

| 欄位 ||
|---|---|
| Union field `destination`。匯出資料的設定。`destination` 只能是以下其中之一： ||
| `gcsDestination` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections/exportDataObjects#GcsExportDestination`)`` 使用者要將 Data Objects 匯出到的 Cloud Storage 位置。 |

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/Shared.Types/ListOperationsResponse#Operation` 的執行個體。

### 授權範圍

需要以下 OAuth 範圍：

- `https://www.googleapis.com/auth/cloud-platform`

詳情請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication#authorization-gcp)。

### IAM 權限

需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：

- `vectorsearch.dataObjects.export`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。

## GcsExportDestination

匯出用的 Google Cloud Storage 設定。

| JSON 表示法 |
|---|
| ``` { "exportUri": string, "format": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections/exportDataObjects#Format`) } ``` |

| 欄位 ||
|---|---|
| `exportUri` | `string` 必填。要匯出 Data Objects 的 Cloud Storage URI 前置字串。該 bucket 必須與 collection 位於相同區域。 |
| `format` | ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections/exportDataObjects#Format`)`` 必填。匯出的 Data Objects 格式。 |

## Format

匯出的 Data Objects 格式選項。

| 列舉 ||
|---|---|
| `FORMAT_UNSPECIFIED` | 未指定的格式。 |
| `JSON` | 已淘汰：以 `JSON` 格式匯出 Data Objects。請改用 `JSONL`。 > [!WARNING] > This item is deprecated! |
| `JSONL` | 以 `JSONL` 格式匯出 Data Objects。 |
