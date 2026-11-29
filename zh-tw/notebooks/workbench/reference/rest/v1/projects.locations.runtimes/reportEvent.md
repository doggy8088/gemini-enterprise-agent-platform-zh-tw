---
title: "回報事件"
original_title: "reportEvent"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.runtimes/reportEvent"
lastmod: "2026-10-05T21:20:13+00:00"
---

回報並處理 Runtime 事件。

### HTTP 請求

`POST https://notebooks.googleapis.com/v1/{name}:reportEvent`

### 路徑參數

| 參數 ||
|---|---|
| `name` | `string` 必填。格式：`projects/{projectId}/locations/{location}/runtimes/{runtimeId}` 在指定資源 `name` 上進行授權需要下列 [IAM](https://cloud.google.com/iam/docs/) 權限： - `iam.permissions.none` |

### 請求主體

請求主體包含下列結構的資料：

| JSON 表示法 |
|---|
| ``` { "vmId": string, "event": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.runtimes/reportEvent#Event`) } } ``` |

| 欄位 ||
|---|---|
| `vmId` | `string` 必填。用於驗證 VM 的 VM 硬體 token。<https://cloud.google.com/compute/docs/instances/verifying-instance-identity> |
| `event` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.runtimes/reportEvent#Event`)`` 必填。要回報的 Event。 |

### 回應主體

若成功，回應主體將包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/Shared.Types/ListOperationsResponse#Operation` 的執行個體。

### 授權範圍

需要下列其中一個 OAuth 範圍：

- `https://www.googleapis.com/auth/cloud-platform`
- `
  https://www.googleapis.com/auth/notebooks`

詳情請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication#authorization-gcp)。

## Event

受管／半受管筆記本執行個體的 Event 定義。

| JSON 表示法 |
|---|
| ``` { "reportTime": string, "type": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.runtimes/reportEvent#EventType`), "details": { string: string, ... } } ``` |

| 欄位 ||
|---|---|
| `reportTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 事件回報時間。採用 RFC 3339，產生的輸出一律會正規化為 Z 格式，並使用 0、3、6 或 9 位小數位數。也接受「Z」以外的偏移值。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。 |
| `type` | ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.runtimes/reportEvent#EventType`)`` 事件類型。 |
| `details` | `map (key: string, value: string)` 選填。事件詳細資料。此欄位用於傳遞事件資訊。一個包含 `"key": value` 配對清單的物件。範例：`{ "name": "wrench", "mass": "1.3kg", "count": "3" }`。 |

## EventType

事件類型的定義。

| 列舉 ||
|---|---|
| `EVENT_TYPE_UNSPECIFIED` | 未指定事件。 |
| `IDLE` | 執行個體／Runtime 處於閒置狀態 |
| `HEARTBEAT` | 執行個體／Runtime 可用。此事件表示執行個體／Runtime 底層運算正常運作。 |
| `HEALTH` | 執行個體／Runtime 的健康狀態可用。此事件表示執行個體／Runtime 的健康狀態資訊。 |
| `MAINTENANCE` | 執行個體／Runtime 可用。此事件可讓執行個體／Runtime 將主機維護資訊傳送至控制層。<https://cloud.google.com/compute/docs/gpus/gpu-host-maintenance> |
