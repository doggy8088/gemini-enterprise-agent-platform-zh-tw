---
title: "REST 資源：projects.locations.datasets.annotationSpecs"
original_title: "REST Resource: projects.locations.datasets.annotationSpecs"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.datasets.annotationSpecs"
lastmod: "2026-06-09T17:56:26+00:00"
---

# REST 資源：projects.locations.datasets.annotationSpecs

## 資源：AnnotationSpec

用於識別 DataItems 可據以標註的概念。
欄位 `name` `string` 僅供輸出。AnnotationSpec 的資源名稱。
`displayName` `string` 必填。使用者定義的 AnnotationSpec 名稱。名稱最長可為 128 個字元，可由任何 UTF-8 字元組成。
`createTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 AnnotationSpec 建立的時間。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的位移也接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`updateTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。AnnotationSpec 最近一次更新的時間。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的位移也接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`etag` `string` 選填。用於執行一致的讀取-修改-寫入更新。若未設定，則會執行盲目「overwrite」更新。

| JSON 表示法 |
|---|
| ``` { "name": string, "displayName": string, "createTime": string, "updateTime": string, "etag": string } ``` |

| ## 方法 ||
|---|---|
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.datasets.annotationSpecs/get` | 取得 AnnotationSpec。 |
