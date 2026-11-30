---
title: "資源：ReasoningEngineRuntimeRevision"
original_title: "Resource: ReasoningEngineRuntimeRevision"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.runtimeRevisions"
lastmod: "2026-11-07T05:27:57+00:00"
---

## 資源：ReasoningEngineRuntimeRevision

ReasoningEngineRuntimeRevision 是 ReasoningEngine 中與執行階段相關部分的特定版本。僅包含修訂版本專屬的欄位。
欄位 `name` `string` 識別碼。此 ReasoningEngineRuntimeRevision 的資源名稱。格式：`projects/{project}/locations/{location}/reasoningEngines/{reasoningEngine}/runtimeRevisions/{runtimeRevision}`
`spec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ReasoningEngineSpec`)`` 不可變更。此 ReasoningEngineRuntimeRevision 的設定。僅包含修訂版本專屬的欄位。
`createTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 ReasoningEngineRuntimeRevision 建立的時間。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。除了「Z」以外的偏移量也可以接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`state` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.runtimeRevisions#State`)`` 僅供輸出。修訂版本的狀態。

| JSON 表示法 |
|---|
| ``` { "name": string, "spec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ReasoningEngineSpec`) }, "createTime": string, "state": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.runtimeRevisions#State`) } ``` |

## 狀態

修訂版本狀態的可能值。

| 列舉 ||
|---|---|
| `STATE_UNSPECIFIED` | 未指定的狀態。 |
| `ACTIVE` | 已部署，可供使用。 |
| `ARCHIVED` | 已封存，不再接收流量，僅為保留歷史紀錄而保存。 |

| ## 方法 ||
|---|---|
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.runtimeRevisions/delete` | 刪除推理引擎修訂版本。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.runtimeRevisions/get` | 取得推理引擎執行階段修訂版本。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.runtimeRevisions/list` | 列出推理引擎中的執行階段修訂版本。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.runtimeRevisions/query` | 使用推理引擎進行查詢。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.runtimeRevisions/streamQuery` | 使用推理引擎串流查詢。 |