---
title: "方法：projects.locations.instances.updateShieldedInstanceConfig"
original_title: "Method: projects.locations.instances.updateShieldedInstanceConfig"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances/updateShieldedInstanceConfig"
lastmod: "2026-10-05T21:31:47+00:00"
---

更新單一執行個體的 Shielded 執行個體設定。

### HTTP 請求

`PATCH https://notebooks.googleapis.com/v1/{name}:updateShieldedInstanceConfig`

### 路徑參數

| 參數 ||
|---|---|
| `name` | `string` 必填。格式：`projects/{projectId}/locations/{location}/instances/{instanceId}` 在指定的資源 `name` 上，授權需要下列 [IAM](https://cloud.google.com/iam/docs/) 權限： - `notebooks.instances.updateShieldInstanceConfig` |

### 請求主體

請求主體包含具有下列結構的資料：

| JSON 表示法 |
|---|
| ``` { "shieldedInstanceConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances#ShieldedInstanceConfig`) } } ``` |

| 欄位 ||
|---|---|
| `shieldedInstanceConfig` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances#ShieldedInstanceConfig`)`` 要更新的 ShieldedInstance 設定。 |

### 回應主體

若成功，回應主體將包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/Shared.Types/ListOperationsResponse#Operation` 的執行個體。

### 授權範圍

需要下列其中一個 OAuth 範圍：

- `https://www.googleapis.com/auth/cloud-platform`
- `
  https://www.googleapis.com/auth/notebooks`

詳情請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication#authorization-gcp)。
