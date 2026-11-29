---
title: "MCP 工具參考：aiplatform.googleapis.com"
original_title: "MCP Tools Reference: aiplatform.googleapis.com"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/resume_notebook_execution_schedule"
lastmod: "2026-06-09T17:57:29+00:00"
---

# MCP 工具參考：aiplatform.googleapis.com

## Tool: `resume_notebook_execution_schedule`

使用此工具恢復已暫停的筆記本執行排程。格式：'projects/{project_id}/locations/{region}/schedules/{schedule_id}'。重要事項：{region} 請使用目前內容中指定的區域。如果未指定區域，請提示使用者提供一個區域。請勿使用 'global'。

下列範例示範如何使用 `curl` 呼叫 `resume_notebook_execution_schedule` MCP 工具。

| Curl 請求 |
|---|
| ```bash curl --location 'https://aiplatform.googleapis.com/mcp/generate' \ --header 'content-type: application/json' \ --header 'accept: application/json, text/event-stream' \ --data '{ "method": "tools/call", "params": { "name": "resume_notebook_execution_schedule", "arguments": { // provide these details according to the tool's MCP specification } }, "jsonrpc": "2.0", "id": 1 }' ``` |

## 輸入結構描述

`ScheduleService.ResumeSchedule` 的請求訊息。

### ResumeScheduleRequest

| JSON 表示法 |
|---|
| ``` { "name": string, "catchUp": boolean } ``` |

| 欄位 ||
|---|---|
| `name` | `string` 必填。要恢復的 Schedule 資源名稱。格式：`projects/{project}/locations/{location}/schedules/{schedule}` |
| `catchUp` | `boolean` 選填。是否在排程從 PAUSED 狀態恢復時，回填錯過的執行作業。如果設為 true，所有錯過的執行作業都會排定。新的執行作業會在回填完成後排定。這也會更新 `Schedule.catch_up` 欄位。預設為 false。 |

## 輸出結構描述

一種通用的空白訊息，可重複使用，以免在您的 API 中定義重複的空白訊息。典型的範例是將其用作 API 方法的請求或回應類型。例如：

    service Foo {
      rpc Bar(google.protobuf.Empty) returns (google.protobuf.Empty);
    }

### 工具註解

Destructive Hint: ❌ \| Idempotent Hint: ✅ \| Read Only Hint: ❌ \| Open World Hint: ❌