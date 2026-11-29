---
title: "設定機器類型"
original_title: "setMachineType"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances/setMachineType"
lastmod: "2026-10-05T21:20:39+00:00"
---

更新單一執行個體的機器類型。

### HTTP 請求

`PATCH https://notebooks.googleapis.com/v1/{name}:setMachineType`

### 路徑參數

| 參數 ||
|---|---|
| `name` | `string` 必填。格式：`projects/{projectId}/locations/{location}/instances/{instanceId}` 在指定的資源 `name` 上，授權需要下列 [IAM](https://cloud.google.com/iam/docs/) 權限： - `notebooks.instances.setMachineType` |

### 請求主體

請求主體包含的資料結構如下：

| JSON 表示法 |
|---|
| ``` { "machineType": string } ``` |

| 欄位 ||
|---|---|
| `machineType` | `string` 必填。[Compute Engine 機器類型](https://cloud.google.com/compute/docs/machine-resource)。 |

### 回應主體

若成功，回應主體將包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/Shared.Types/ListOperationsResponse#Operation` 的執行個體。

### 授權範圍

需要下列其中一個 OAuth 範圍：

- `https://www.googleapis.com/auth/cloud-platform`
- `
  https://www.googleapis.com/auth/notebooks`

詳情請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication#authorization-gcp)。
