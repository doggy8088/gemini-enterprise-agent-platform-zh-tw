---
title: "方法：projects.locations.instances.testIamPermissions"
original_title: "Method: projects.locations.instances.testIamPermissions"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances/testIamPermissions"
lastmod: "2026-10-05T21:26:09+00:00"
---

回傳呼叫者在指定資源上擁有的權限。如果資源不存在，將回傳空的權限集合，而非 `NOT_FOUND` 錯誤。

注意：這項操作專為建構可感知權限的使用者介面與命令列工具而設計，並非用於授權檢查。這項操作可能會在沒有警告的情況下「fail open」。

### HTTP 請求

`POST https://notebooks.googleapis.com/v1/{resource}:testIamPermissions`

### 路徑參數

| 參數 ||
|---|---|
| `resource` | `string` 必填：要請求政策詳細資料的資源。請參閱[資源名稱](https://cloud.google.com/apis/design/resource_names)，瞭解此欄位的適當值。 |

### 請求主體

請求主體包含具有下列結構的資料：

| JSON 表示法 |
|---|
| ``` { "permissions": [ string ] } ``` |

| 欄位 ||
|---|---|
| `permissions[]` | `string` 要檢查 `resource` 的權限集合。不允許使用萬用字元的權限（例如 `*` 或 `storage.*`）。詳情請參閱 [IAM 總覽](https://cloud.google.com/iam/docs/overview#permissions)。 |

### 回應主體

若成功，回應主體將包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/Shared.Types/TestIamPermissionsResponse` 的執行個體。

### 授權範圍

需要下列其中一個 OAuth 範圍：

- `https://www.googleapis.com/auth/cloud-platform`
- `
  https://www.googleapis.com/auth/notebooks`

詳情請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication#authorization-gcp)。
