---
title: "InstanceData"
original_title: "InstanceData"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InstanceData"
lastmod: "2026-09-01T18:06:28+00:00"
---

用於填入指標提示詞範本中預留位置的執行個體資料。
欄位 `data` `Union type` 執行個體資料支援的格式。 以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `text` `string` 文字資料。
`contents` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InstanceData#Contents`)`` Gemini 內容資料清單。
互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { // data "text": string, "contents": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/InstanceData#Contents`) } // Union type } ``` |

## Contents

Gemini API 的標準 Content 訊息清單。
欄位 `contents[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/Content`)`` 選填。 重複的內容。

| JSON 表示法 |
|---|
| ``` { "contents": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/Content`) } ] } ``` |