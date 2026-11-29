---
title: "MCP 工具參考：aiplatform.googleapis.com"
original_title: "MCP Tools Reference: aiplatform.googleapis.com"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/pause_notebook_execution_schedule"
lastmod: "2026-06-09T17:56:54+00:00"
---

# MCP 工具參考：aiplatform.googleapis.com

## Tool: `pause_notebook_execution_schedule`

使用此工具暫停使用中的筆記本執行排程。格式：'projects/{project_id}/locations/{region}/schedules/{schedule_id}'。重要事項：{region} 請使用目前上下文視窗中指定的區域。如果未指定區域，請提示使用者提供一個區域。請勿使用 'global'。

下列範例示範如何使用 `curl` 呼叫 `pause_notebook_execution_schedule` MCP 工具。

| Curl 請求 |
|---|
| ```bash curl --location 'https://aiplatform.googleapis.com/mcp/generate' \ --header 'content-type: application/json' \ --header 'accept: application/json, text/event-stream' \ --data '{ "method": "tools/call", "params": { "name": "pause_notebook_execution_schedule", "arguments": { // provide these details according to the tool's MCP specification } }, "jsonrpc": "2.0", "id": 1 }' ``` |

## 輸入結構描述

`ScheduleService.PauseSchedule` 的請求訊息。

### PauseScheduleRequest

| JSON 表示法 |
|---|
| ``` { "name": string } ``` |

| 欄位 ||
|---|---|
| `name` | `string` 必填。要暫停的 Schedule 資源名稱。格式：`projects/{project}/locations/{location}/schedules/{schedule}`|

## 輸出結構描述

一種通用的空白訊息，可重複使用，以免在您的 API 中定義重複的空白訊息。典型的範例是將其用作 API 方法的請求或回應類型。例如：

    service Foo {
      rpc Bar(google.protobuf.Empty) returns (google.protobuf.Empty);
    }

### Tool Annotations

Destructive Hint: ❌ \| Idempotent Hint: ✅ \| Read Only Hint: ❌ \| Open World Hint: ❌