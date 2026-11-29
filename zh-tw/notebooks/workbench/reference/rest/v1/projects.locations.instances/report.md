---
title: "回報執行個體"
original_title: "report"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances/report"
lastmod: "2026-10-05T21:23:28+00:00"
---

允許筆記本執行個體向 Notebooks API 伺服器回報最新的執行個體資訊。伺服器會將回報的資訊合併至執行個體中繼資料存放區。請勿直接使用這個方法。

### HTTP 請求

`POST https://notebooks.googleapis.com/v1/{name}:report`

### 路徑參數

| 參數 ||
|---|---|
| `name` | `string` 必填。格式：`projects/{projectId}/locations/{location}/instances/{instanceId}` |

### 請求主體

請求主體包含下列結構的資料：

| JSON 表示法 |
|---|
| ``` { "vmId": string, "metadata": { string: string, ... } } ``` |

| 欄位 ||
|---|---|
| `vmId` | `string` 必填。用於驗證 VM 身分的 VM 硬體 token。<https://cloud.google.com/compute/docs/instances/verifying-instance-identity> |
| `metadata` | `map (key: string, value: string)` 回報給 Notebooks API 的中繼資料。這會合併至執行個體中繼資料存放區 一個包含 `"key": value` 配對清單的物件。範例：`{ "name": "wrench", "mass": "1.3kg", "count": "3" }`。 |

### 回應主體

若成功，回應主體將包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/Shared.Types/ListOperationsResponse#Operation` 的執行個體。

### 授權範圍

需要下列其中一個 OAuth 範圍：

- `https://www.googleapis.com/auth/cloud-platform`
- `
  https://www.googleapis.com/auth/notebooks`

如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication#authorization-gcp)。
