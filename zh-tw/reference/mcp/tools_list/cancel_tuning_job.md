---
title: "MCP 工具參考：aiplatform.googleapis.com"
original_title: "MCP Tools Reference: aiplatform.googleapis.com"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/cancel_tuning_job"
lastmod: "2026-06-09T17:57:34+00:00"
---

# MCP 工具參考：aiplatform.googleapis.com

## Tool: `cancel_tuning_job`

針對執行中的 GenAI 微調工作啟動非同步取消請求。伺服器會盡力取消工作，但不保證成功。取消作業不會刪除微調工作資源，而是將其狀態轉換為 CANCELLED。當工作已不再需要，或是以錯誤的參數啟動時，請使用此工具停止工作。格式：'projects/{project_id}/locations/{region}'。重要：{region} 請使用目前上下文視窗中指定的區域。如果未指定區域，請提示使用者提供區域。請勿使用 'global'。重要：此參數需要 19 位數字 ID。如果提供的是較短的 ID，請要求提供完整 ID。

下列範例示範如何使用 `curl` 呼叫 `cancel_tuning_job` MCP 工具。

| Curl 請求 |
|---|
| ```bash curl --location 'https://aiplatform.googleapis.com/mcp/generate' \ --header 'content-type: application/json' \ --header 'accept: application/json, text/event-stream' \ --data '{ "method": "tools/call", "params": { "name": "cancel_tuning_job", "arguments": { // provide these details according to the tool's MCP specification } }, "jsonrpc": "2.0", "id": 1 }' ``` |

## 輸入結構描述

`GenAiTuningService.CancelTuningJob` 的請求訊息。

### CancelTuningJobRequest

| JSON 表示法 |
|---|
| ``` { "name": string } ``` |

| 欄位 ||
|---|---|
| `name` | `string` 必填。 要取消的微調工作名稱。格式：`projects/{project}/locations/{location}/tuningJobs/{tuning_job}` |

## 輸出結構描述

通用的空白訊息，可重複使用，避免在 API 中定義重複的空白訊息。典型的用法是將其用作 API 方法的請求或回應類型。例如：

    service Foo {
      rpc Bar(google.protobuf.Empty) returns (google.protobuf.Empty);
    }

### 工具註解

破壞性提示：❌ | 冪等性提示：✅ | 唯讀提示：❌ | 開放世界提示：❌