---
title: "REST 資源：projects.locations.skills.revisions"
original_title: "REST Resource: projects.locations.skills.revisions"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.skills.revisions"
lastmod: "2026-06-09T17:56:54+00:00"
---

# REST 資源：projects.locations.skills.revisions

## 資源：SkillRevision

Skill 的修訂版本。
欄位 `name` `string` 識別碼。Skill 修訂版本的資源名稱。格式：`projects/{project}/locations/{location}/skills/{skill}/revisions/{revision}`
`createTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 Skill 修訂版本建立的時間戳記。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 之外的偏移量也接受。例如：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`skill` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.skills#Skill`)`` 僅供輸出。此修訂版本中 Skill 的狀態。
`state` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.skills.revisions#State`)`` 僅供輸出。Skill 修訂版本的狀態。

| JSON 表示法 |
|---|
| ``` { "name": string, "createTime": string, "skill": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.skills#Skill`) }, "state": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.skills.revisions#State`) } ``` |

## 狀態

Skill 修訂版本的狀態。

| Enums ||
|---|---|
| `STATE_UNSPECIFIED` | Skill 修訂版本的狀態未指定。 |
| `ACTIVE` | Skill 修訂版本處於啟用狀態。 |
| `CREATING` | Skill 修訂版本正在建立。 |
| `FAILED` | Skill 修訂版本已建立，但處理失敗。 |
| `DELETING` | Skill 修訂版本正在刪除。 |

| ## 方法 ||
|---|---|
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.skills.revisions/get` | 取得 Skill 修訂版本。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.skills.revisions/list` | 列出某 Skill 的 Skill 修訂版本。 |