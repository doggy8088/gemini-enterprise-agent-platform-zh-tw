---
title: "REST 資源：projects.locations.executions"
original_title: "REST Resource: projects.locations.executions"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.executions"
lastmod: "2026-10-05T21:32:16+00:00"
---

## Resource: Execution

單一已執行筆記本的定義。

| JSON representation |
|---|
| ``` { "executionTemplate": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/ExecutionTemplate`) }, "name": string, "displayName": string, "description": string, "createTime": string, "updateTime": string, "state": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.executions#Execution.State`), "outputNotebookFile": string, "jobUri": string } ``` |

| Fields ||
|---|---|
| `executionTemplate` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/ExecutionTemplate`)`` 執行中繼資料，包含名稱、硬體規格、區域、標籤等。 |
| `name` | `string` 僅供輸出。執行的資源名稱。格式：`projects/{projectId}/locations/{location}/executions/{executionId}` |
| `displayName` | `string` 僅供輸出。用於 UI 的名稱。名稱只能包含英數字元與底線「_」。 |
| `description` | `string` 此執行的簡短說明。 |
| `createTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。Execution 執行個體化的時間。採用 RFC 3339 格式，產生的輸出永遠會正規化為 Z 格式，並使用 0、3、6 或 9 位小數位數。也接受「Z」以外的偏移值。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。 |
| `updateTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。Execution 上次更新的時間。採用 RFC 3339 格式，產生的輸出永遠會正規化為 Z 格式，並使用 0、3、6 或 9 位小數位數。也接受「Z」以外的偏移值。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。 |
| `state` | ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.executions#Execution.State`)`` 僅供輸出。底層 AI Platform 工作的狀態。 |
| `outputNotebookFile` | `string` 此執行產生的輸出筆記本檔案 |
| `jobUri` | `string` 僅供輸出。用來執行筆記本的外部工作 URI。 |

### 狀態

底層 AIP 工作狀態的列舉說明。

| Enums ||
|---|---|
| `STATE_UNSPECIFIED` | 工作狀態未指定。 |
| `QUEUED` | 工作剛建立，尚未開始處理。 |
| `PREPARING` | 服務正在準備執行工作。 |
| `RUNNING` | 工作進行中。 |
| `SUCCEEDED` | 工作已順利完成。 |
| `FAILED` | 工作失敗。`errorMessage` 應包含失敗的詳細資訊。 |
| `CANCELLING` | 工作正在取消。`errorMessage` 應說明取消的原因。 |
| `CANCELLED` | 工作已取消。`errorMessage` 應說明取消的原因。 |
| `EXPIRED` | 工作已過期（與 Vertex AI 工作相關） |
| `INITIALIZING` | 正在建立 Execution。 |

| ## Methods ||
|---|---|
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.executions/create` | 在指定的專案與位置中建立新的 Execution。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.executions/delete` | 刪除 execution |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.executions/get` | 取得 executions 的詳細資訊 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.executions/list` | 列出指定專案與位置中的 executions |