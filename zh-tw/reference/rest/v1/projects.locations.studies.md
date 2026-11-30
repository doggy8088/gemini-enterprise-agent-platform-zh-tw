---
title: "REST 資源：projects.locations.studies"
original_title: "REST Resource: projects.locations.studies"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.studies"
lastmod: "2026-06-09T17:56:58+00:00"
---

# REST 資源：projects.locations.studies

## 資源：Study

代表 Study 的訊息。
欄位 `name` `string` 僅供輸出。Study 的名稱。Study 的全域唯一識別碼。格式： `projects/{project}/locations/{location}/studies/{study}`
`displayName` `string` 必填。描述 Study，預設值為空字串。
`studySpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/StudySpec`)`` 必填。Study 的設定。
`state` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.studies#State`)`` 僅供輸出。Study 的詳細狀態。
`createTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。Study 的建立時間。

使用 RFC 3339，產生的輸出一定會以 Z 為準進行正規化，並使用 0、3、6 或 9 位小數位數。除了 "Z" 以外的偏移量也可以接受。範例：`"2014-10-02T15:01:23Z"`, `"2014-10-02T15:01:23.045123456Z"` or `"2014-10-02T15:01:23+05:30"`.
`inactiveReason` `string` 僅供輸出。說明 Study 為何處於非使用中狀態的人類可讀原因。若 Study 為 ACTIVE 或 COMPLETED，此欄位應為空。

| JSON 表示法 |
|---|
| ``` { "name": string, "displayName": string, "studySpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/StudySpec`) }, "state": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.studies#State`), "createTime": string, "inactiveReason": string } ``` |

## 狀態

描述 Study 的狀態。

| 列舉 ||
|---|---|
| `STATE_UNSPECIFIED` | 研究狀態未指定。 |
| `ACTIVE` | 研究處於使用中狀態。 |
| `INACTIVE` | 研究因內部錯誤而停止。 |
| `COMPLETED` | 當服務用盡參數搜尋空間或達到 maxTrialCount 時，研究即完成。 |

| ## Methods ||
|---|---|
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.studies/create` | 建立 Study。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.studies/delete` | 刪除 Study。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.studies/get` | 依名稱取得 Study。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.studies/list` | 列出相關專案在某個區域中的所有 Study。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.studies/lookup` | 使用使用者定義的 display_name 欄位（而非完整資源名稱）查詢 Study。 |