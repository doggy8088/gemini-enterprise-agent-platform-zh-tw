---
title: "設定加速器"
original_title: "setAccelerator"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances/setAccelerator"
lastmod: "2026-10-05T21:23:19+00:00"
---

更新單一執行個體的客體加速器。

### HTTP 請求

`PATCH https://notebooks.googleapis.com/v1/{name}:setAccelerator`

### 路徑參數

| 參數 ||
|---|---|
| `name` | `string` 必填。格式：`projects/{projectId}/locations/{location}/instances/{instanceId}` 在指定的資源 `name` 上，授權需要下列 [IAM](https://cloud.google.com/iam/docs/) 權限： - `notebooks.instances.setAccelerator` |

### 請求主體

請求主體包含的資料結構如下：

| JSON 表示法 |
|---|
| ``` { "type": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances#AcceleratorType`), "coreCount": string } ``` |

| 欄位 ||
|---|---|
| `type` | ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances#AcceleratorType`)`` 必填。此加速器的類型。 |
| `coreCount` | `string (https://developers.google.com/discovery/v1/type-format format)` 必填。此加速器的核心數量。請注意，並非所有 `type` 與 `coreCount` 的組合都有效。請參閱 [GPUs on Compute Engine](https://cloud.google.com/compute/docs/gpus/#gpus-list) 以找出有效的組合。不支援 TPU。 |

### 回應主體

若成功，回應主體將包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/Shared.Types/ListOperationsResponse#Operation` 的執行個體。

### 授權範圍

需要下列其中一個 OAuth 範圍：

- `https://www.googleapis.com/auth/cloud-platform`
- `
  https://www.googleapis.com/auth/notebooks`

詳情請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication#authorization-gcp)。
