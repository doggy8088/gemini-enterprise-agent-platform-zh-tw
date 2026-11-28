---
title: "稽核記錄"
original_title: "Audit Logging"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/audit-logging"
lastmod: "2026-11-20T00:25:24+00:00"
---

Anthropic 託管 Claude API 的 Cloud Audit Logs 可讓您追蹤資源上的管理與資料存取操作，協助您監控存取與設定變更。您可以在 Logs Explorer 中查詢這些記錄，並查看哪些 Anthropic 託管 Claude API 方法會產生 Cloud Audit Logs。

如需 Cloud Audit Logs 的詳細資訊，請參閱下列文件：

- [稽核記錄的類型](https://docs.cloud.google.com/logging/docs/audit.md.txt#types)
- [稽核記錄項目結構](https://docs.cloud.google.com/logging/docs/audit.md.txt#audit_log_entry_structure)
- [儲存與轉送稽核記錄](https://docs.cloud.google.com/logging/docs/audit.md.txt#storing_and_routing_audit_logs)
- [Cloud Logging 定價摘要](https://docs.cloud.google.com/stackdriver/pricing#logs-pricing-summary)
- [啟用資料存取稽核記錄](https://docs.cloud.google.com/logging/docs/audit/configure-data-access.md.txt)

<br />

## 服務名稱

若要查看 Anthropic 託管 Claude API 的稽核記錄，請執行下列操作：

1. 在 Google Cloud console 中，前往 Logs Explorer 頁面：

   [前往 Logs Explorer](https://console.cloud.google.com/logs/query)
2. 將下列查詢複製並貼到 Logs Explorer 的 **Query** 欄位中，然後按一下 **Run query**。

   ```
       protoPayload.serviceName="claude.googleapis.com"
     
   ```

## 依權限類型分類的方法

每個 IAM 權限都有一個 `type` 屬性，其值為列舉，可為四個值之一：`ADMIN_READ`、`ADMIN_WRITE`、`DATA_READ` 或 `DATA_WRITE`。當您呼叫某個方法時，Anthropic 託管 Claude API 會產生稽核記錄，其類別取決於執行該方法所需權限的 `type` 屬性。

需要 `type` 屬性值為 `DATA_READ`、`DATA_WRITE` 或 `ADMIN_READ` 的 IAM 權限的方法，會產生[資料存取](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access)稽核記錄。

需要 `type` 屬性值為 `ADMIN_WRITE` 的 IAM 權限的方法，會產生[管理活動](https://docs.cloud.google.com/logging/docs/audit.md.txt#admin-activity)稽核記錄。下列清單中標示為 (LRO) 的 API 方法為長時間執行的操作（LRO）。這類方法通常會產生兩個稽核記錄項目：一個在操作開始時，另一個在操作結束時。詳情請參閱[長時間執行操作的稽核記錄](https://docs.cloud.google.com/logging/docs/audit/understanding-audit-logs.md.txt#lro)。

| 權限類型 | 方法 |
|---|---|
| `ADMIN_READ` | `google.cloud.ai.claude.v1.ClaudeManagementService.GetClaudeOrganization` `google.longrunning.Operations.GetOperation` `google.longrunning.Operations.ListOperations` |
| `ADMIN_WRITE` | `google.cloud.ai.claude.v1.ClaudeGatewayService.InvokeClaudeOrganization` `google.cloud.ai.claude.v1.ClaudeManagementService.ActivateClaudeOrganization` (LRO) `google.cloud.ai.claude.v1.ClaudeManagementService.GenerateConsoleAdminUrl` `google.longrunning.Operations.CancelOperation` `google.longrunning.Operations.DeleteOperation` |
| `DATA_WRITE` | `google.cloud.ai.claude.v1.ClaudeGatewayService.InvokeWorkspace` |

## API 介面稽核記錄

如需瞭解每個方法的權限如何評估及評估哪些權限，請參閱 Anthropic 託管 Claude API 的 Identity and Access Management 文件。

### `google.cloud.ai.claude.v1.ClaudeGatewayService`

下列稽核記錄與屬於 `google.cloud.ai.claude.v1.ClaudeGatewayService` 的方法相關。

#### `InvokeClaudeOrganization`

- **方法**：`google.cloud.ai.claude.v1.ClaudeGatewayService.InvokeClaudeOrganization`  
- **稽核記錄類型**：[管理活動](https://docs.cloud.google.com/logging/docs/audit.md.txt#admin-activity)  
- **權限**：權限請參閱 IAM 文件。
- **方法是否為長時間執行或串流操作**：[**串流 RPC**](https://docs.cloud.google.com/logging/docs/audit/understanding-audit-logs.md.txt#streaming)   
- **此方法的篩選條件**：`
  protoPayload.methodName="google.cloud.ai.claude.v1.ClaudeGatewayService.InvokeClaudeOrganization"
  `  

#### `InvokeWorkspace`

- **方法**：`google.cloud.ai.claude.v1.ClaudeGatewayService.InvokeWorkspace`  
- **稽核記錄類型**：[資料存取](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access)  
- **權限**：
  - `claude.googleapis.com/messageBatches.get - DATA_READ`
  - `claude.googleapis.com/messages.create - DATA_WRITE`
- **方法是否為長時間執行或串流操作**：[**串流 RPC**](https://docs.cloud.google.com/logging/docs/audit/understanding-audit-logs.md.txt#streaming)   
- **此方法的篩選條件**：`
  protoPayload.methodName="google.cloud.ai.claude.v1.ClaudeGatewayService.InvokeWorkspace"
  `  

### `google.cloud.ai.claude.v1.ClaudeManagementService`

下列稽核記錄與屬於 `google.cloud.ai.claude.v1.ClaudeManagementService` 的方法相關。

#### `ActivateClaudeOrganization`

- **方法**：`google.cloud.ai.claude.v1.ClaudeManagementService.ActivateClaudeOrganization`  
- **稽核記錄類型**：[管理活動](https://docs.cloud.google.com/logging/docs/audit.md.txt#admin-activity)  
- **權限**：
  - `claude.claudeOrganizations.activate - ADMIN_WRITE`
- **方法是否為長時間執行或串流操作**：[**長時間執行的操作**](https://docs.cloud.google.com/logging/docs/audit/understanding-audit-logs.md.txt#lro)   
- **此方法的篩選條件**：`
  protoPayload.methodName="google.cloud.ai.claude.v1.ClaudeManagementService.ActivateClaudeOrganization"
  `  

#### `GenerateConsoleAdminUrl`

- **方法**：`google.cloud.ai.claude.v1.ClaudeManagementService.GenerateConsoleAdminUrl`  
- **稽核記錄類型**：[管理活動](https://docs.cloud.google.com/logging/docs/audit.md.txt#admin-activity)  
- **權限**：
  - `claude.claudeOrganizations.generateConsoleAdminUrl - ADMIN_WRITE`
- **方法是否為長時間執行或串流操作**：否。  
- **此方法的篩選條件**：`
  protoPayload.methodName="google.cloud.ai.claude.v1.ClaudeManagementService.GenerateConsoleAdminUrl"
  `  

#### `GetClaudeOrganization`

- **方法**：`google.cloud.ai.claude.v1.ClaudeManagementService.GetClaudeOrganization`  
- **稽核記錄類型**：[資料存取](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access)  
- **權限**：
  - `claude.claudeOrganizations.get - ADMIN_READ`
- **方法是否為長時間執行或串流操作**：否。  
- **此方法的篩選條件**：`
  protoPayload.methodName="google.cloud.ai.claude.v1.ClaudeManagementService.GetClaudeOrganization"
  `  

### `google.longrunning.Operations`

下列稽核記錄與屬於 `google.longrunning.Operations` 的方法相關。

#### `CancelOperation`

- **方法**：`google.longrunning.Operations.CancelOperation`  
- **稽核記錄類型**：[管理活動](https://docs.cloud.google.com/logging/docs/audit.md.txt#admin-activity)  
- **權限**：
  - `claude.operations.cancel - ADMIN_WRITE`
- **方法是否為長時間執行或串流操作**：否。  
- **此方法的篩選條件**：`
  protoPayload.methodName="google.longrunning.Operations.CancelOperation"
  `  

#### `DeleteOperation`

- **方法**：`google.longrunning.Operations.DeleteOperation`  
- **稽核記錄類型**：[管理活動](https://docs.cloud.google.com/logging/docs/audit.md.txt#admin-activity)  
- **權限**：
  - `claude.operations.delete - ADMIN_WRITE`
- **方法是否為長時間執行或串流操作**：否。  
- **此方法的篩選條件**：`
  protoPayload.methodName="google.longrunning.Operations.DeleteOperation"
  `  

#### `GetOperation`

- **方法**：`google.longrunning.Operations.GetOperation`  
- **稽核記錄類型**：[資料存取](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access)  
- **權限**：
  - `claude.operations.get - ADMIN_READ`
- **方法是否為長時間執行或串流操作**：否。  
- **此方法的篩選條件**：`
  protoPayload.methodName="google.longrunning.Operations.GetOperation"
  `  

#### `ListOperations`

- **方法**：`google.longrunning.Operations.ListOperations`  
- **稽核記錄類型**：[資料存取](https://docs.cloud.google.com/logging/docs/audit.md.txt#data-access)  
- **權限**：
  - `claude.operations.list - ADMIN_READ`
- **方法是否為長時間執行或串流操作**：否。  
- **此方法的篩選條件**：`
  protoPayload.methodName="google.longrunning.Operations.ListOperations"
  `
