---
title: "方法：projects.locations.corroborateContent"
original_title: "Method: projects.locations.corroborateContent"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/corroborateContent"
lastmod: "2026-10-22T16:02:47+00:00"
---

**完整名稱**： projects.locations.corroborateContent

根據輸入的文字，回傳評估該文字事實性的分數。同時會從文字中擷取主張並回傳，並提供支持的事實。

### 端點

post `https://{service-endpoint}/v1beta1/{parent}:corroborateContent`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`parent` `string` 必填。 要佐證文字的 Location 資源名稱。使用者必須具備在專案中進行呼叫的權限。格式：`projects/{project}/locations/{location}`。

### 請求主體

請求主體包含下列結構的資料：
欄位 `facts[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Fact`)`` 選填。 用於產生文字的事實，也可用於佐證該文字。
`parameters` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/corroborateContent#Parameters`)`` 選填。 可依每個請求設定以覆寫預設設定的參數。
`content` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/Content`)`` 選填。 要佐證的輸入內容，目前僅支援文字格式。

### 回應主體

locations.corroborateContent 的回應訊息。

若成功，回應主體包含下列結構的資料：
欄位 `claims[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/corroborateContent#Claim`)`` 從輸入內容中擷取的主張，以及支持這些主張的事實。
`corroborationScore` `number` 佐證內容的信心分數。值為 \[0,1\]，1 表示信心最高。

| JSON 表示法 |
|---|
| ``` { "claims": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/corroborateContent#Claim`) } ], "corroborationScore": number } ``` |

### IAM 權限

在 `parent` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.ragCorpora.get`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。

## Parameters

可依每個請求覆寫的參數。
欄位 `citationThreshold` `number` 選填。 僅回傳引用分數大於此閾值的主張。

| JSON 表示法 |
|---|
| ``` { "citationThreshold": number } ``` |

## Claim

從輸入文字中擷取、且有事實支持的主張。
欄位 `factIndexes[]` `integer` 支持此主張的事實索引。
`startIndex` `integer` 主張在輸入文字中開始的索引（包含該位置）。
`endIndex` `integer` 主張在輸入文字中結束的索引（不含該位置）。
`score` `number` 此次佐證的信心分數。

| JSON 表示法 |
|---|
| ``` { "factIndexes": [ integer ], "startIndex": integer, "endIndex": integer, "score": number } ``` |