---
title: "更新 Runtime"
original_title: "patch"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.runtimes/patch"
lastmod: "2026-10-05T21:30:25+00:00"
---

更新筆記本 Runtime 設定。

### HTTP 請求

`PATCH https://notebooks.googleapis.com/v1/{runtime.name}`

### 路徑參數

| 參數 ||
|---|---|
| `runtime.name` | `string` 僅供輸出。Runtime 的資源名稱。格式：`projects/{project}/locations/{location}/runtimes/{runtimeId}` |

### 查詢參數

| 參數 ||
|---|---|
| `updateMask` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#field-mask` format)`` 必填。指定要更新的欄位路徑（相對於 `Runtime`）。例如，若要變更軟體設定核心，`updateMask` 參數應指定為 `softwareConfig.kernels`，而 `PATCH` 請求主體應指定新值，如下所示：{ "softwareConfig":{ "kernels": [{ 'repository': 'gcr.io/deeplearning-platform-release/pytorch-gpu', 'tag': 'latest' }], } } 目前僅可更新下列欄位： - `softwareConfig.kernels` - `softwareConfig.post_startup_script` - `softwareConfig.custom_gpu_driver_path` - `softwareConfig.idle_shutdown` - `softwareConfig.idle_shutdown_timeout` - `softwareConfig.disable_terminal` - `labels` 這是以半形逗號分隔的完整欄位名稱清單。範例：`"user.displayName,photo"`。 |
| `requestId` | `string` 冪等請求 UUID。 |

### 請求主體

請求主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.runtimes#Runtime` 的執行個體。

### 回應主體

若成功，回應主體將包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/Shared.Types/ListOperationsResponse#Operation` 的執行個體。

### 授權範圍

需要下列其中一個 OAuth 範圍：

- `https://www.googleapis.com/auth/cloud-platform`
- `
  https://www.googleapis.com/auth/notebooks`

詳情請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication#authorization-gcp)。
