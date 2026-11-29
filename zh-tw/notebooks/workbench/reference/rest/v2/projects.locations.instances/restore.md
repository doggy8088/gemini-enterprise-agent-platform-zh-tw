---
title: "方法：projects.locations.instances.restore"
original_title: "Method: projects.locations.instances.restore"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances/restore"
lastmod: "2026-10-05T21:30:32+00:00"
---

instances.restore 可從 BackupSource 還原 Instance。

### HTTP 請求

`POST https://notebooks.googleapis.com/v2/{name}:restore`

### 路徑參數

| 參數 ||
|---|---|
| `name` | `string` 必填。格式： `projects/{projectId}/locations/{location}/instances/{instanceId}` 針對指定的資源 `name`，授權需要下列 [IAM](https://cloud.google.com/iam/docs/) 權限： - `notebooks.instances.update` |

### 請求主體

請求主體包含以下結構的資料：

| JSON 表示法 |
|---|
| ``` { // The following is a list of mutually exclusive fields. At most one of the // fields will be set in a response: "snapshot": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances/restore#Snapshot`) } // End of mutually exclusive fields. } ``` |

| 欄位 ||
|---|---|
| 要還原的來源。以下為互斥欄位清單，回應中最多只會設定其中一個欄位： ||
| `snapshot` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances/restore#Snapshot`)`` 要用於還原的快照。 |
| 互斥欄位清單結束。 ||

### 回應主體

若成功，回應主體將包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/Shared.Types/ListOperationsResponse#Operation` 的執行個體。

### 授權範圍

需要下列其中一個 OAuth 範圍：

- `https://www.googleapis.com/auth/cloud-platform`
- `
  https://www.googleapis.com/auth/notebooks`

詳情請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication#authorization-gcp)。

## Snapshot

Snapshot 代表用來從中還原 Workbench Instance 的資料磁碟快照。參照：compute/v1/projects/{projectId}/global/snapshots/{snapshotId}

| JSON 表示法 |
|---|
| ``` { "snapshotId": string, "projectId": string } ``` |

| 欄位 ||
|---|---|
| `snapshotId` | `string` 必填。快照的 ID。 |
| `projectId` | `string` 必填。快照的專案 ID。 |