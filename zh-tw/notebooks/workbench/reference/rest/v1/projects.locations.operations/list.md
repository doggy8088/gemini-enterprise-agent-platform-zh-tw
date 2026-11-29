---
title: "方法：projects.locations.operations.list"
original_title: "Method: projects.locations.operations.list"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.operations/list"
lastmod: "2026-10-05T21:31:58+00:00"
---

列出符合請求中指定篩選條件的作業。如果伺服器不支援此方法，會傳回 `UNIMPLEMENTED`。

### HTTP 請求

`GET https://notebooks.googleapis.com/v1/{name}/operations`

### 路徑參數

| 參數 ||
|---|---|
| `name` | `string` 作業父系資源的名稱。 |

### 查詢參數

| 參數 ||
|---|---|
| `filter` | `string` 標準清單篩選條件。 |
| `pageSize` | `integer` 標準清單頁面大小。 |
| `pageToken` | `string` 標準清單頁面 token。 |
| `returnPartialSuccess` | `boolean` 設定為 `true` 時，可連線的作業會照常傳回，無法連線的作業則會傳回至 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/Shared.Types/ListOperationsResponse#FIELDS.unreachable` 欄位。只有在跨集合讀取時才能設為 `true`。例如，當 `parent` 設為 `"projects/example/locations/-"` 時。依預設不支援此欄位，除非服務或產品專屬文件另有明確記載，否則設定後會導致 `UNIMPLEMENTED` 錯誤。 |

### 請求主體

請求主體必須為空。

### 回應主體

若成功，回應主體將包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/Shared.Types/ListOperationsResponse` 的執行個體。

### 授權範圍

需要下列其中一個 OAuth 範圍：

- `https://www.googleapis.com/auth/cloud-platform`
- `
  https://www.googleapis.com/auth/notebooks`

詳情請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication#authorization-gcp)。
