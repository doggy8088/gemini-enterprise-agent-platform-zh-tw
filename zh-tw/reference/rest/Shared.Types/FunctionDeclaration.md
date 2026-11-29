---
title: "FunctionDeclaration"
original_title: "FunctionDeclaration"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/FunctionDeclaration"
lastmod: "2026-06-09T17:57:29+00:00"
---

# FunctionDeclaration

依據 [OpenAPI 3.0 規格](https://spec.openapis.org/oas/v3.0.3)定義的函式宣告結構化表示法。此宣告包含函式名稱、說明、參數與回應類型。此 FunctionDeclaration 代表一段程式碼區塊，可供模型用作 `Tool`，並由用戶端執行。
欄位 `name` `string` 必要。要呼叫的函式名稱。必須以字母或底線開頭。只能使用 a-z、A-Z、0-9，或底線、點、冒號與連字號，長度上限為 128。
`description` `string` 選填。函式的說明與用途。模型會據此決定如何呼叫函式、以及是否呼叫。
`parameters` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/Schema`)`` 選填。以 JSON Schema Object 格式說明此函式的參數。對應 Open API 3.03 Parameter Object。string Key：參數的名稱。參數名稱區分大小寫。Schema value：定義該參數所用類型的 Schema。沒有參數的函式可不設定此欄位。參數名稱必須以字母或底線開頭，且只能包含字元 a-z、A-Z、0-9 或底線，長度上限為 64。包含 1 個必要參數與 1 個選填參數的範例：type: OBJECT properties: param1: type: STRING param2: type: INTEGER required: - param1
`parametersJsonSchema` ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` 選填。以 JSON Schema 格式說明函式的參數。Schema 必須描述一個物件，其屬性即為函式的參數。例如：

    {
      "type": "object",
      "properties": {
        "name": { "type": "string" },
        "age": { "type": "integer" }
      },
      "additionalProperties": false,
      "required": ["name", "age"],
      "propertyOrdering": ["name", "age"]
    }

此欄位與 `parameters` 互斥。
`response` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/Schema`)`` 選填。以 JSON Schema 格式說明此函式的輸出。對應 Open API 3.03 Response Object。Schema 定義函式回應值所用的類型。
`responseJsonSchema` ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` 選填。以 JSON Schema 格式說明此函式的輸出。由 Schema 指定的值即為函式的回應值。

此欄位與 `response` 互斥。

| JSON representation |
|---|
| ``` { "name": string, "description": string, "parameters": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/Schema`) }, "parametersJsonSchema": value, "response": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/Schema`) }, "responseJsonSchema": value } ``` |
