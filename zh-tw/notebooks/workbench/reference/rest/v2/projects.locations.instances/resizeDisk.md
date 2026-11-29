---
title: "方法：projects.locations.instances.resizeDisk"
original_title: "Method: projects.locations.instances.resizeDisk"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances/resizeDisk"
lastmod: "2026-10-05T21:19:46+00:00"
---

將筆記本執行個體的磁碟調整為更高的容量。

### HTTP 請求

`POST https://notebooks.googleapis.com/v2/{notebookInstance}:resizeDisk`

### 路徑參數

| 參數 ||
|---|---|
| `notebookInstance` | `string` 必填。格式： `projects/{projectId}/locations/{location}/instances/{instanceId}` 針對指定的資源 `notebookInstance`，授權需要下列 [IAM](https://cloud.google.com/iam/docs/) 權限： - `notebooks.instances.update` |

### 請求主體

請求主體包含以下結構的資料：

| JSON 表示法 |
|---|
| ``` { // The following is a list of mutually exclusive fields. At most one of the // fields will be set in a response: "bootDisk": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances#BootDisk`) }, "dataDisk": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances#DataDisk`) } // End of mutually exclusive fields. } ``` |

| 欄位 ||
|---|---|
| 可調整大小的磁碟類型：開機磁碟或資料磁碟。以下為互斥欄位清單，回應中最多只會設定其中一個欄位： ||
| `bootDisk` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances#BootDisk`)`` 必填。要調整大小的開機磁碟。只會使用 diskSizeGb。 |
| `dataDisk` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances#DataDisk`)`` 必填。要調整大小的資料磁碟。只會使用 diskSizeGb。 |
| 互斥欄位清單結束。 ||

### 回應主體

若成功，回應主體將包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/Shared.Types/ListOperationsResponse#Operation` 的執行個體。

### 授權範圍

需要下列其中一個 OAuth 範圍：

- `https://www.googleapis.com/auth/cloud-platform`
- `
  https://www.googleapis.com/auth/notebooks`

詳情請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication#authorization-gcp)。