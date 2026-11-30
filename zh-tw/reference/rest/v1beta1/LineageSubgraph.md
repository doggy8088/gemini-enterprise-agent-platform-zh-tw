---
title: "LineageSubgraph"
original_title: "LineageSubgraph"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/LineageSubgraph"
lastmod: "2026-06-09T17:56:54+00:00"
---

# LineageSubgraph

整體譜系圖的子圖。事件邊會連接 Artifact 與 Execution 節點。
欄位 `artifacts[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.metadataStores.artifacts#Artifact`)`` 子圖中的 Artifact 節點。
`executions[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.metadataStores.executions#Execution`)`` 子圖中的 Execution 節點。
`events[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Event`)`` 子圖中 Artifact 與 Execution 之間的 Event 邊。

| JSON 表示法 |
|---|
| ``` { "artifacts": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.metadataStores.artifacts#Artifact`) } ], "executions": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.metadataStores.executions#Execution`) } ], "events": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Event`) } ] } ``` |
