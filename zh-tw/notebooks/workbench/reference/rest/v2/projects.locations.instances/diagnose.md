---
title: "方法：projects.locations.instances.diagnose"
original_title: "Method: projects.locations.instances.diagnose"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances/diagnose"
lastmod: "2026-10-05T21:26:13+00:00"
---

針對指定的 Instance 建立診斷檔案並執行診斷工具。

### HTTP 請求

`POST https://notebooks.googleapis.com/v2/{name}:diagnose`

### 路徑參數

| 參數 ||
|---|---|
| `name` | `string` 必填。格式：`projects/{projectId}/locations/{location}/instances/{instanceId}` 針對指定的資源 `name`，授權需要下列 [IAM](https://cloud.google.com/iam/docs/) 權限： - `notebooks.instances.diagnose` |

### 請求主體

請求主體包含以下結構的資料：

| JSON 表示法 |
|---|
| ``` { "diagnosticConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances/diagnose#DiagnosticConfig`) }, "timeoutMinutes": integer } ``` |

| 欄位 ||
|---|---|
| `diagnosticConfig` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances/diagnose#DiagnosticConfig`)`` 必填。定義執行診斷工具時使用的旗標 |
| `timeoutMinutes` | `integer` 選填。作業逾時前允許的最長時間（以分鐘為單位）。 |

### 回應主體

若成功，回應主體將包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/Shared.Types/ListOperationsResponse#Operation` 的執行個體。

### 授權範圍

需要下列其中一個 OAuth 範圍：

- `https://www.googleapis.com/auth/cloud-platform`
- `
  https://www.googleapis.com/auth/notebooks`

詳情請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication#authorization-gcp)。

## DiagnosticConfig

定義執行診斷工具時使用的旗標

| JSON 表示法 |
|---|
| ``` { "gcsBucket": string, "relativePath": string, "enableRepairFlag": boolean, "enablePacketCaptureFlag": boolean, "enableCopyHomeFilesFlag": boolean } ``` |

| 欄位 ||
|---|---|
| `gcsBucket` | `string` 必填。使用者 Cloud Storage 值區位置（必填）。必須以路徑前置字元格式化（`gs://$GCS_BUCKET`）。權限：User Managed Notebooks： - storage.buckets.writer：必須授與附加到 VM 的專案服務帳戶。Google Managed Notebooks： - storage.buckets.writer：必須依驗證模式授與附加到 VM 的專案服務帳戶或使用者憑證。Cloud Storage 值區記錄檔將寫入 `gs://$GCS_BUCKET/$RELATIVE_PATH/$VM_DATE_$TIME.tar.gz` |
| `relativePath` | `string` 選填。定義診斷記錄檔寫入的 Cloud Storage 值區相對儲存路徑：預設路徑為 Cloud Storage 值區的根目錄（`gs://$GCS_BUCKET/$DATE_$TIME.tar.gz`）。記錄檔寫入位置的完整路徑範例：`gs://$GCS_BUCKET/$RELATIVE_PATH/` |
| `enableRepairFlag` | `boolean` 選填。啟用為執行個體修復服務的旗標 |
| `enablePacketCaptureFlag` | `boolean` 選填。啟用從執行個體擷取封包 30 秒的旗標 |
| `enableCopyHomeFilesFlag` | `boolean` 選填。啟用複製所有 `/home/jupyter` 資料夾內容的旗標 |
