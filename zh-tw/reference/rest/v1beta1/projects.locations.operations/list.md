---
title: "方法：operations.list"
original_title: "Method: operations.list"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.operations/list"
lastmod: "2026-06-09T17:56:58+00:00"
---

# 方法：operations.list

**完整名稱**：projects.locations.operations.list

列出符合請求中指定篩選條件的作業。若伺服器不支援此方法，會傳回 `UNIMPLEMENTED`。

### 端點

get `https://{service-endpoint}/v1beta1/{name}/operations`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`name` `string` 作業父項資源的名稱。

### 查詢參數

`filter` `string` 標準清單篩選條件。
`pageSize` `integer` 標準清單頁面大小。
`pageToken` `string` 標準清單頁面 token。
`returnPartialSuccess` `boolean` 設為 `true` 時，可連線的作業會照常傳回，無法連線的作業則會傳回於 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#FIELDS.unreachable` 欄位中。

此欄位僅可在跨集合讀取時設為 `true`。例如，當 `parent` 設為 `"projects/example/locations/-"` 時。

此欄位預設不受支援，若設定將導致 `UNIMPLEMENTED` 錯誤，除非服務或產品專屬文件另有明確記載。

### 請求主體

請求主體必須為空。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse` 的執行個體。