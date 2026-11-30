---
title: "DirectMemoriesSource"
original_title: "DirectMemoriesSource"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/DirectMemoriesSource"
lastmod: "2026-07-02T09:36:04+00:00"
---

定義應上傳至 Memory Bank 並加以整合的記憶直接來源。
欄位 `directMemories[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/DirectMemoriesSource#DirectMemory`)`` 必填。要上傳至 Memory Bank 的直接記憶。每個請求最多允許 5 則直接記憶。

| JSON 表示法 |
|---|
| ``` { "directMemories": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/DirectMemoriesSource#DirectMemory`) } ] } ``` |

## DirectMemory

要上傳至 Memory Bank 的直接記憶。
欄位 `fact` `string` 必填。要與既有記憶整合的事實。

| JSON 表示法 |
|---|
| ``` { "fact": string } ``` |
