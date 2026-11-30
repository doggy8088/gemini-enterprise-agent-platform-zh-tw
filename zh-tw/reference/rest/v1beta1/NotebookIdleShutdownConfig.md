---
title: "NotebookIdleShutdownConfig"
original_title: "NotebookIdleShutdownConfig"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/NotebookIdleShutdownConfig"
lastmod: "2026-06-09T17:56:50+00:00"
---

# NotebookIdleShutdownConfig

NotebookRuntimeTemplate 的閒置關機設定，其中包含必填欄位 idleTimeout。
欄位 `idleTimeout` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#duration` format)`` 必填。持續時間精確到秒。在 Notebook 中，閒置逾時精確到分鐘，因此 idleTimeout（秒）的範圍為：10 \* 60 \~ 1440 \* 60。

以秒為單位的持續時間，最多可有九位小數，以 '`s`' 結尾。範例：`"3.5s"`。
`idleShutdownDisabled` `boolean` 是否停用此 NotebookRuntimeTemplate 中的閒置關機功能。

| JSON 表示法 |
|---|
| ``` { "idleTimeout": string, "idleShutdownDisabled": boolean } ``` |
