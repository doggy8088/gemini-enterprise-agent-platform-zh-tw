---
title: "方法：projects.locations.instances.testIamPermissions"
original_title: "Method: projects.locations.instances.testIamPermissions"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances/testIamPermissions"
lastmod: "2026-10-05T21:20:18+00:00"
---

傳回呼叫者在指定資源上擁有的權限。若資源不存在，會傳回空的權限集合，而非 `NOT_FOUND` 錯誤。

注意：此作業的設計用途是建立可感知權限的使用者介面和指令列工具，而非用於授權檢查。此作業可能會在未發出警告的情況下開放失敗（fail open）。

### HTTP 請求

`POST https://notebooks.googleapis.com/v2/{resource}:testIamPermissions`

### 路徑參數

| 參數 ||
|---|---|
| `resource` | `string` 必填：要請求其政策詳細資訊的資源。請參閱[資源名稱](https://cloud.google.com/apis/design/resource_names)以瞭解此欄位的適當值。 |

### 請求主體

請求主體包含下列結構的資料：

| JSON representation |
|---|
| ``` { "permissions": [ string ] } ``` |

| Fields ||
|---|---|
| `permissions[]` | `string` 要檢查 `resource` 的權限集合。不允許使用萬用字元的權限（例如 `*` 或 `storage.*`）。詳情請參閱 [IAM 總覽](https://cloud.google.com/iam/docs/overview#permissions)。 |

### 回應主體

若成功，回應主體將包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/Shared.Types/TestIamPermissionsResponse` 的 TestIamPermissionsResponse 執行個體。

### 授權範圍

需要下列其中一個 OAuth 範圍：

- `https://www.googleapis.com/auth/cloud-platform`
- `
  https://www.googleapis.com/auth/notebooks`

詳情請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication#authorization-gcp)。
