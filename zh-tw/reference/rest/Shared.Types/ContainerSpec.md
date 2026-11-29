---
title: "ContainerSpec"
original_title: "ContainerSpec"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ContainerSpec"
lastmod: "2026-06-09T17:57:11+00:00"
---

# ContainerSpec

容器的規格。
欄位 `imageUri` `string` 必要。要在每個工作站複本上執行的 Artifact Registry 容器映像檔 URI。
`command[]` `string` 容器啟動時要叫用的命令。提供時會覆寫 Dockerfile 中的 entrypoint 指示。
`args[]` `string` 啟動容器時要傳遞的引數。
`env[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/EnvVar`)`` 要傳遞給容器的環境變數。上限為 100 個。

| JSON representation |
|---|
| ``` { "imageUri": string, "command": [ string ], "args": [ string ], "env": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/EnvVar`) } ] } ``` |
