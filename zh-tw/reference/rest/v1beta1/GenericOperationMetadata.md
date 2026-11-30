---
title: "GenericOperationMetadata"
original_title: "GenericOperationMetadata"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/GenericOperationMetadata"
lastmod: "2026-06-09T17:56:40+00:00"
---

# GenericOperationMetadata

所有作業共用的一般中繼資料。
欄位 `partialFailures[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Status`)`` 僅供輸出。遇到的部分失敗。例如無法讀取的單一檔案。此欄位不應超過 20 個項目。status details 欄位將包含標準的 Google Cloud 錯誤詳細資訊。
`createTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。作業建立的時間。

使用 RFC 3339，產生的輸出一定會以 Z 為準進行正規化，並使用 0、3、6 或 9 位小數位數。除了 "Z" 以外的偏移量也可以接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`updateTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。作業上次更新的時間。如果作業已完成（無論成功與否），此即完成時間。

使用 RFC 3339，產生的輸出一定會以 Z 為準進行正規化，並使用 0、3、6 或 9 位小數位數。除了 "Z" 以外的偏移量也可以接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。

| JSON 表示法 |
|---|
| ``` { "partialFailures": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Status`) } ], "createTime": string, "updateTime": string } ``` |
