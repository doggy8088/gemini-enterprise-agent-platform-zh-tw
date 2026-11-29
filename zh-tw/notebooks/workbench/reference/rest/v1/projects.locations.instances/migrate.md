---
title: "遷移執行個體"
original_title: "migrate"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances/migrate"
lastmod: "2026-10-05T21:30:32+00:00"
---

將現有的使用者代管筆記本遷移至 Workbench 執行個體。

### HTTP 請求

`POST https://notebooks.googleapis.com/v1/{name}:migrate`

### 路徑參數

| 參數 ||
|---|---|
| `name` | `string` 必填。格式：`projects/{projectId}/locations/{location}/instances/{instanceId}` 在指定的資源 `name` 上，授權需要下列其中一或多個 [IAM](https://cloud.google.com/iam/docs/) 權限： - `notebooks.instances.get` - `notebooks.instances.create` |

### 請求主體

請求主體包含下列結構的資料：

| JSON 表示法 |
|---|
| ``` { "postStartupScriptOption": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances/migrate#PostStartupScriptOption`) } ``` |

| 欄位 ||
|---|---|
| `postStartupScriptOption` | ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances/migrate#PostStartupScriptOption`)`` 選填。指定遷移期間啟動後指令碼的行為。 |

### 回應主體

若成功，回應主體將包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/Shared.Types/ListOperationsResponse#Operation` 的執行個體。

### 授權範圍

需要下列其中一個 OAuth 範圍：

- `https://www.googleapis.com/auth/cloud-platform`
- `
  https://www.googleapis.com/auth/notebooks`

如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication#authorization-gcp)。

## PostStartupScriptOption

指定遷移期間啟動後指令碼的行為。

| 列舉 ||
|---|---|
| `POST_STARTUP_SCRIPT_OPTION_UNSPECIFIED` | 未指定啟動後指令碼選項。預設為 POST_STARTUP_SCRIPT_OPTION_SKIP。 |
| `POST_STARTUP_SCRIPT_OPTION_SKIP` | 不將啟動後指令碼遷移至新的 Workbench 執行個體。 |
| `POST_STARTUP_SCRIPT_OPTION_RERUN` | 重新下載並重新執行與使用者代管筆記本相同的啟動後指令碼。 |
