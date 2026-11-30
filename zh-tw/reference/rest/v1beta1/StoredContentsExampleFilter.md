---
title: "StoredContentsExampleFilter"
original_title: "StoredContentsExampleFilter"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/StoredContentsExampleFilter"
lastmod: "2026-06-09T17:57:20+00:00"
---
# StoredContentsExampleFilter

將用於移除或擷取 StoredContentsExamples 的中繼資料篩選器。如果未指定某個欄位，則不會對該欄位套用任何篩選。
欄位 `searchKeys[]` `string` 選填。用於篩選的搜尋鍵。只有具備其中一個指定搜尋鍵 (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Example#StoredContentsExample.FIELDS.search_key`) 的範例才符合回傳資格。
`functionNames` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExamplesArrayFilter`)`` 選填。用於篩選的函式名稱。

| JSON representation |
|---|
| ``` { "searchKeys": [ string ], "functionNames": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExamplesArrayFilter`) } } ``` |