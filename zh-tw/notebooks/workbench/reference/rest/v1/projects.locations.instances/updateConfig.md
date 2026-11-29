---
title: "方法：projects.locations.instances.updateConfig"
original_title: "Method: projects.locations.instances.updateConfig"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances/updateConfig"
lastmod: "2026-10-05T21:32:32+00:00"
---

更新筆記本執行個體設定。

### HTTP 請求

`PATCH https://notebooks.googleapis.com/v1/{name}:updateConfig`

### 路徑參數

| 參數 ||
|---|---|
| `name` | `string` 必填。格式：`projects/{projectId}/locations/{location}/instances/{instanceId}` 在指定的資源 `name` 上，授權需要下列 [IAM](https://cloud.google.com/iam/docs/) 權限： - `notebooks.instances.updateConfig` |

### 請求主體

請求主體包含具有下列結構的資料：

| JSON 表示法 |
|---|
| ``` { "config": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances/updateConfig#InstanceConfig`) } } ``` |

| 欄位 ||
|---|---|
| `config` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances/updateConfig#InstanceConfig`)`` 要更新的執行個體設定。 |

### 回應主體

若成功，回應主體將包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/Shared.Types/ListOperationsResponse#Operation` 的執行個體。

### 授權範圍

需要下列其中一個 OAuth 範圍：

- `https://www.googleapis.com/auth/cloud-platform`
- `
  https://www.googleapis.com/auth/notebooks`

詳情請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication#authorization-gcp)。

## InstanceConfig

可更新的筆記本執行個體設定。

| JSON 表示法 |
|---|
| ``` { "notebookUpgradeSchedule": string, "enableHealthMonitoring": boolean } ``` |

| 欄位 ||
|---|---|
| `notebookUpgradeSchedule` | `string` 以 UTC 時區表示的 Cron 運算式，用於排定執行個體自動升級。請遵循 [cron 格式](https://en.wikipedia.org/wiki/Cron)。 |
| `enableHealthMonitoring` | `boolean` 驗證核心內部服務是否正在執行。 |
