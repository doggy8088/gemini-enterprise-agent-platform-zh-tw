---
title: "設定標籤"
original_title: "setLabels"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances/setLabels"
lastmod: "2026-10-05T21:26:56+00:00"
---

取代執行個體的全部標籤。

### HTTP 請求

`PATCH https://notebooks.googleapis.com/v1/{name}:setLabels`

### 路徑參數

| 參數 ||
|---|---|
| `name` | `string` 必填。格式：`projects/{projectId}/locations/{location}/instances/{instanceId}` 在指定的資源 `name` 上，授權需要下列 [IAM](https://cloud.google.com/iam/docs/) 權限： - `notebooks.instances.setLabels` |

### 請求主體

請求主體包含的資料結構如下：

| JSON 表示法 |
|---|
| ``` { "labels": { string: string, ... } } ``` |

| 欄位 ||
|---|---|
| `labels` | `map (key: string, value: string)` 要套用至此執行個體的標籤。這些標籤日後可由 setLabels 方法修改包含 `"key": value` 配對清單的物件。範例：`{ "name": "wrench", "mass": "1.3kg", "count": "3" }`。 |

### 回應主體

若成功，回應主體將包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/Shared.Types/ListOperationsResponse#Operation` 的執行個體。

### 授權範圍

需要下列其中一個 OAuth 範圍：

- `https://www.googleapis.com/auth/cloud-platform`
- `
  https://www.googleapis.com/auth/notebooks`

詳情請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication#authorization-gcp)。
