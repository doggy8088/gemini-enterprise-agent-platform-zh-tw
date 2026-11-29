---
title: "FunctionCallingConfig"
original_title: "FunctionCallingConfig"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/FunctionCallingConfig"
lastmod: "2026-06-09T17:56:36+00:00"
---

# FunctionCallingConfig

函式呼叫設定。
欄位 `mode` ``enum (`Mode`)`` 選填。函式呼叫模式。
`allowedFunctionNames[]` `string` 選填。要呼叫的函式名稱。僅在 Mode 為 ANY 時設定。函式名稱應符合 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/FunctionDeclaration#FIELDS.name`。將 mode 設為 ANY 時，模型會從提供的函式名稱集合中預測要呼叫的函式。
`streamFunctionCallArguments` `boolean` 選填。設為 true 時，單一函式呼叫的引數會以多個部分／內容／回應串流輸出。部分參數結果會在 `FunctionCall.partial_args` 欄位中傳回。

| JSON representation |
|---|
| ``` { "mode": enum (`Mode`), "allowedFunctionNames": [ string ], "streamFunctionCallArguments": boolean } ``` |
