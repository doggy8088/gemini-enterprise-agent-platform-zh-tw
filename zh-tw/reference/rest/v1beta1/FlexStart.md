---
title: "FlexStart"
original_title: "FlexStart"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FlexStart"
lastmod: "2026-06-09T17:56:17+00:00"
---

# FlexStart 用於在 DWS 資源上排程部署工作負載，包含部署的最長持續時間。
欄位 `maxRuntimeDuration` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#duration` format)`` 部署的最長持續時間為 maxRuntimeDuration。部署將在該持續時間過後終止。maxRuntimeDuration 最多可設定為 7 天。

以秒為單位的持續時間，最多九位小數，以 '`s`' 結尾。範例：`"3.5s"`。

| JSON 表示法 |
|---|
| ``` { "maxRuntimeDuration": string } ``` |