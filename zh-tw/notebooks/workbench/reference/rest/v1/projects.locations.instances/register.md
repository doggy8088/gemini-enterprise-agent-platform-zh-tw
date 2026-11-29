---
title: "註冊執行個體"
original_title: "register"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances/register"
lastmod: "2026-10-05T21:30:40+00:00"
---

將現有的舊版筆記本執行個體註冊至 Notebooks API 伺服器。舊版執行個體是指透過舊版 Compute Engine 呼叫建立的執行個體，無法直接由 Notebooks API 管理。這個呼叫可讓 Notebooks API 管理這些執行個體。

### HTTP 請求

`POST https://notebooks.googleapis.com/v1/{parent}/instances:register`

### 路徑參數

| 參數 ||
|---|---|
| `parent` | `string` 必填。格式：`parent=projects/{projectId}/locations/{location}` 在指定的資源 `parent` 上，授權需要下列 [IAM](https://cloud.google.com/iam/docs/) 權限： - `notebooks.instances.create` |

### 請求主體

請求主體包含下列結構的資料：

| JSON 表示法 |
|---|
| ``` { "instanceId": string } ``` |

| 欄位 ||
|---|---|
| `instanceId` | `string` 必填。此執行個體的使用者自訂專屬 ID。`instanceId` 長度必須為 1 至 63 個字元，且只能包含小寫字母、數字字元和連字號。第一個字元必須是小寫字母，最後一個字元不得為連字號。 |

### 回應主體

若成功，回應主體將包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/Shared.Types/ListOperationsResponse#Operation` 的執行個體。

### 授權範圍

需要下列其中一個 OAuth 範圍：

- `https://www.googleapis.com/auth/cloud-platform`
- `
  https://www.googleapis.com/auth/notebooks`

如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication#authorization-gcp)。
