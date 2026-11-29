---
title: "診斷執行個體"
original_title: "diagnose"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances/diagnose"
lastmod: "2026-10-05T21:17:50+00:00"
---

針對指定執行個體建立診斷檔案並執行診斷工具。

### HTTP 請求

`POST https://notebooks.googleapis.com/v1/{name}:diagnose`

### 路徑參數

| Parameters ||
|---|---|
| `name` | `string` 必要。格式：`projects/{projectId}/locations/{location}/instances/{instanceId}` |

### 請求主體

請求主體包含具有下列結構的資料：

| JSON representation |
|---|
| ``` { "diagnosticConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances/diagnose#DiagnosticConfig`) }, "timeoutMinutes": integer } ``` |

| Fields ||
|---|---|
| `diagnosticConfig` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances/diagnose#DiagnosticConfig`)`` 必要。定義用於執行診斷工具的旗標 |
| `timeoutMinutes` | `integer` 選用。作業逾時前允許的最長分鐘數。 |

### 回應主體

如果成功，回應主體包含一個執行個體，屬於 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/Shared.Types/ListOperationsResponse#Operation`.

### 授權範圍

需要下列其中一個 OAuth 範圍：

- `https://www.googleapis.com/auth/cloud-platform`
- `
  https://www.googleapis.com/auth/notebooks`

如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication#authorization-gcp)。

## DiagnosticConfig

定義用於執行診斷工具的旗標

| JSON representation |
|---|
| ``` { "gcsBucket": string, "relativePath": string, "repairFlagEnabled": boolean, "packetCaptureFlagEnabled": boolean, "copyHomeFilesFlagEnabled": boolean } ``` |

| Fields ||
|---|---|
| `gcsBucket` | `string` 必要。使用者 Cloud Storage 值區位置（必填）。必須以路徑前置詞格式化（`gs://$GCS_BUCKET`）。權限：使用者代管筆記本：- storage.buckets.writer：必須授予附加至 VM 的專案服務帳戶。Google 代管筆記本：- storage.buckets.writer：必須依驗證模式授予附加至 VM 的專案服務帳戶或使用者憑證。Cloud Storage 值區記錄檔將寫入 `gs://$GCS_BUCKET/$RELATIVE_PATH/$VM_DATE_$TIME.tar.gz` |
| `relativePath` | `string` 選用。定義 Cloud Storage 值區中將寫入診斷記錄的相對儲存路徑：預設路徑為 Cloud Storage 值區的根目錄（`gs://$GCS_BUCKET/$DATE_$TIME.tar.gz`）。記錄檔寫入的完整路徑範例：`gs://$GCS_BUCKET/$RELATIVE_PATH/` |
| `repairFlagEnabled` | `boolean` 選用。啟用旗標以修復執行個體的服務 |
| `packetCaptureFlagEnabled` | `boolean` 選用。啟用旗標以從執行個體擷取封包 30 秒 |
| `copyHomeFilesFlagEnabled` | `boolean` 選用。啟用旗標以複製 `/home/jupyter` 資料夾的全部內容 |