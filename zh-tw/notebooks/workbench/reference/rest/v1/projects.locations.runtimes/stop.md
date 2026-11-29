---
title: "方法：projects.locations.runtimes.stop"
original_title: "Method: projects.locations.runtimes.stop"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.runtimes/stop"
lastmod: "2026-10-05T21:26:37+00:00"
---

停止 Managed Notebook Runtime。在 GPU 執行個體上執行「Stop」；在 CPU 執行個體上執行「Suspend」，請參閱：<https://cloud.google.com/compute/docs/instances/stop-start-instance> <https://cloud.google.com/compute/docs/instances/suspend-resume-instance>

### HTTP 請求

`POST https://notebooks.googleapis.com/v1/{name}:stop`

### 路徑參數

| 參數 ||
|---|---|
| `name` | `string` 必填。格式：`projects/{projectId}/locations/{location}/runtimes/{runtimeId}` 在指定資源 `name` 上進行授權需要下列 [IAM](https://cloud.google.com/iam/docs/) 權限： - `notebooks.runtimes.stop` |

### 請求主體

請求主體包含具有下列結構的資料：

| JSON representation |
|---|
| ``` { "requestId": string } ``` |

| Fields ||
|---|---|
| `requestId` | `string` 冪等請求 UUID。 |

### 回應主體

若成功，回應主體將包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/Shared.Types/ListOperationsResponse#Operation` 的執行個體。

### 授權範圍

需要下列其中一個 OAuth 範圍：

- `https://www.googleapis.com/auth/cloud-platform`
- `
  https://www.googleapis.com/auth/notebooks`

詳情請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication#authorization-gcp)。