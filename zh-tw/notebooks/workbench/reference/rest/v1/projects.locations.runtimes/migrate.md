---
title: "遷移 Runtime"
original_title: "migrate"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.runtimes/migrate"
lastmod: "2026-10-05T21:30:17+00:00"
---

將現有的 Runtime 遷移至新的 Workbench 執行個體。

### HTTP 請求

`POST https://notebooks.googleapis.com/v1/{name}:migrate`

### 路徑參數

| 參數 ||
|---|---|
| `name` | `string` 必填。格式：`projects/{projectId}/locations/{location}/runtimes/{runtimeId}` 在指定的資源 `name` 上，授權需要下列其中一或多個 [IAM](https://cloud.google.com/iam/docs/) 權限： - `notebooks.runtimes.get` - `notebooks.instances.create` |

### 請求主體

請求主體包含下列結構的資料：

| JSON 表示法 |
|---|
| ``` { "network": string, "subnet": string, "serviceAccount": string, "requestId": string, "postStartupScriptOption": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.runtimes/migrate#PostStartupScriptOption`) } ``` |

| 欄位 ||
|---|---|
| `network` | `string` 選填。新的執行個體所在的 VPC 名稱。如果 Runtime 使用 Google 代管網路，此欄位為必填。如果 Runtime 使用客戶自有網路，將沿用相同的 VPC，且此欄位必須為空。格式：`projects/{projectId}/global/networks/{network_id}` |
| `subnet` | `string` 選填。新的執行個體所在的子網路名稱。如果 Runtime 使用 Google 代管網路，此欄位為必填。如果 Runtime 使用客戶自有網路，將沿用相同的子網路，且此欄位必須為空。格式：`projects/{projectId}/regions/{region}/subnetworks/{subnetwork_id}` |
| `serviceAccount` | `string` 選填。當 Runtime 使用「僅限單一使用者」模式進行授權時，要納入新 Workbench 執行個體的 Compute Engine 執行個體中的服務帳戶。如果未指定，則使用 [Compute Engine 預設服務帳戶](https://cloud.google.com/compute/docs/access/service-accounts#default_service_account)。當 Runtime 使用服務帳戶模式進行授權時，將沿用相同的服務帳戶，且此欄位必須為空。 |
| `requestId` | `string` 選填。冪等請求 UUID。 |
| `postStartupScriptOption` | ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.runtimes/migrate#PostStartupScriptOption`)`` 選填。指定遷移期間啟動後指令碼的行為。 |

### 回應主體

若成功，回應主體將包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/Shared.Types/ListOperationsResponse#Operation` 的執行個體。

### 授權範圍

需要下列其中一個 OAuth 範圍：

- `https://www.googleapis.com/auth/cloud-platform`
- `
  https://www.googleapis.com/auth/notebooks`

詳情請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication#authorization-gcp)。

## PostStartupScriptOption

指定遷移期間啟動後指令碼的行為。

| 列舉 ||
|---|---|
| `POST_STARTUP_SCRIPT_OPTION_UNSPECIFIED` | 未指定啟動後指令碼選項。預設為 POST_STARTUP_SCRIPT_OPTION_SKIP。 |
| `POST_STARTUP_SCRIPT_OPTION_SKIP` | 不將啟動後指令碼遷移至新的 Workbench 執行個體。 |
| `POST_STARTUP_SCRIPT_OPTION_RERUN` | 重新下載並重新執行與 Google 代管筆記本相同的啟動後指令碼。 |
