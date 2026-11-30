---
title: "Chunk"
original_title: "Chunk"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Chunk"
lastmod: "2026-07-10T18:06:00+00:00"
---

用於存放位元組編碼資料（例如影片影格、音訊取樣或完整的二進位／文字資料）的容器。
欄位 `mimeType` `string` 必填。區塊資料的 MIME 類型。完整清單請見 <https://www.iana.org/assignments/media-types/media-types.xhtml>。
`data` `string (https://developers.google.com/discovery/v1/type-format format)` 必填。區塊中的資料。

Base64 編碼的字串。
`metadata` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Chunk#Metadata`)`` 選填。與承載中的資料相關聯的中繼資料。

| JSON 表示法 |
|---|
| ``` { "mimeType": string, "data": string, "metadata": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Chunk#Metadata`) } } ``` |

## Metadata

區塊的中繼資料。
欄位 `attributes` `map (key: string, value: string (https://developers.google.com/discovery/v1/type-format format))` 選填。附加至資料的屬性。鍵具有語意慣例，屬性的取用者應知道如何根據鍵將值位元組還原序列化。

| JSON 表示法 |
|---|
| ``` { "attributes": { string: string, ... } } ``` |
