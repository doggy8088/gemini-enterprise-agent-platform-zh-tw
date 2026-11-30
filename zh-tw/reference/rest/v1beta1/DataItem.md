---
title: "DataItem"
original_title: "DataItem"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/DataItem"
lastmod: "2026-06-09T17:57:34+00:00"
---

# DataItem

Dataset 中的一筆資料。可以是圖片、影片、文件或純文字。
欄位 `name` `string` 僅供輸出。DataItem 的資源名稱。
`createTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。這個 DataItem 建立的時間戳記。

使用 RFC 3339，產生的輸出一定會以 Z 為準進行正規化，並使用 0、3、6 或 9 位小數位數。除了 "Z" 以外的偏移量也可以接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`updateTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。這個 DataItem 上次更新的時間戳記。

使用 RFC 3339，產生的輸出一定會以 Z 為準進行正規化，並使用 0、3、6 或 9 位小數位數。除了 "Z" 以外的偏移量也可以接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`labels` `map (key: string, value: string)` 選填。帶有使用者自訂中繼資料的標籤，用於整理您的 DataItem。

標籤鍵和值不得超過 64 個字元（Unicode 碼位），只能包含小寫字母、數字字元、底線和破折號。允許使用國際字元。一個 DataItem 最多只能關聯 64 個使用者標籤（系統標籤除外）。

如需更多關於標籤的資訊與範例，請參閱 <https://goo.gl/xmQnxf>。系統保留的標籤鍵會加上前置詞 "aiplatform.googleapis.com/"，且不可變更。
`payload` ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` 必填。DataItem 所代表的資料（例如圖片或文字片段）。承載的結構描述儲存在父層 Dataset 的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.datasets#Dataset.FIELDS.metadata_schema_uri` dataItemSchemaUri 欄位中。
`etag` `string` 選填。用於執行一致的讀取-修改-寫入更新。如果未設定，就會進行盲目的 "overwrite" 更新。
`satisfiesPzs` `boolean` 僅供輸出。保留供日後使用。
`satisfiesPzi` `boolean` 僅供輸出。保留供日後使用。

| JSON 表示法 |
|---|
| ``` { "name": string, "createTime": string, "updateTime": string, "labels": { string: string, ... }, "payload": value, "etag": string, "satisfiesPzs": boolean, "satisfiesPzi": boolean } ``` |
