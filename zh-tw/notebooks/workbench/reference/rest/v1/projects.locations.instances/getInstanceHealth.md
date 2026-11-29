---
title: "方法：projects.locations.instances.getInstanceHealth"
original_title: "Method: projects.locations.instances.getInstanceHealth"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances/getInstanceHealth"
lastmod: "2026-10-05T21:32:26+00:00"
---

檢查筆記本執行個體是否健康。

### HTTP 請求

`GET https://notebooks.googleapis.com/v1/{name}:getInstanceHealth`

### 路徑參數

| 參數 ||
|---|---|
| `name` | `string` 必填。格式：`projects/{projectId}/locations/{location}/instances/{instanceId}` 在指定的資源 `name` 上，授權需要下列 [IAM](https://cloud.google.com/iam/docs/) 權限： - `notebooks.instances.getHealth` |

### 請求主體

請求主體必須為空白。

### 回應主體

檢查筆記本執行個體是否健康的回應。

若成功，回應主體包含的資料結構如下：

| JSON 表示法 |
|---|
| ``` { "healthState": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances/getInstanceHealth#HealthState`), "healthInfo": { string: string, ... } } ``` |

| 欄位 ||
|---|---|
| `healthState` | ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances/getInstanceHealth#HealthState`)`` 僅供輸出。執行階段的 healthState。 |
| `healthInfo` | `map (key: string, value: string)` 僅供輸出。關於執行個體健康狀態的其他資訊。範例：healthInfo": { "docker_proxy_agent_status": "1", "docker_status": "1", "jupyterlab_api_status": "-1", "jupyterlab_status": "-1", "updated": "2020-10-18 09:40:03.573409" } 包含 `"key": value` 配對清單的物件。範例：`{ "name": "wrench", "mass": "1.3kg", "count": "3" }`。 |

### 授權範圍

需要下列其中一個 OAuth 範圍：

- `https://www.googleapis.com/auth/cloud-platform`
- `
  https://www.googleapis.com/auth/notebooks`

詳情請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication#authorization-gcp)。

## HealthState

執行個體是否健康。

| 列舉值 ||
|---|---|
| `HEALTH_STATE_UNSPECIFIED` | 執行個體的子狀態未知。 |
| `HEALTHY` | 已知執行個體處於健康狀態（例如關鍵常駐程式正在執行）。適用於 ACTIVE 狀態。 |
| `UNHEALTHY` | 已知執行個體處於不健康狀態（例如關鍵常駐程式未執行）。適用於 ACTIVE 狀態。 |
| `AGENT_NOT_INSTALLED` | 執行個體尚未安裝健康狀態監控代理程式。適用於 ACTIVE 狀態。 |
| `AGENT_NOT_RUNNING` | 執行個體健康狀態監控代理程式未執行。適用於 ACTIVE 狀態。 |
