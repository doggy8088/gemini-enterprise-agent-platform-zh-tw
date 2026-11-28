---
title: "ListOperationsRequest"
original_title: "ListOperationsRequest"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/Shared.Types/ListOperationsRequest"
lastmod: "2026-06-09T17:56:36+00:00"
---

# ListOperationsRequest

`Operations.ListOperations` 的請求訊息。

| JSON representation |
|---|
| ``` { "name": string, "filter": string, "pageSize": integer, "pageToken": string, "returnPartialSuccess": boolean } ``` |

| Fields ||
|---|---|
| `name` | `string` 作業父項資源的名稱。 |
| `filter` | `string` 標準的清單篩選條件。 |
| `pageSize` | `integer` 標準的清單頁面大小。 |
| `pageToken` | `string` 標準的清單分頁 token。 |
| `returnPartialSuccess` | `boolean` 設為 `true` 時，可連線的作業會照常傳回，無法連線的作業則會傳回在 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/Shared.Types/ListOperationsResponse#FIELDS.unreachable` 欄位中。此設定只有在跨集合讀取時才能設為 `true`。例如，當 `parent` 設為 `"projects/example/locations/-"` 時。此欄位預設不受支援，若設定了它，將會產生 `UNIMPLEMENTED` 錯誤，除非服務或產品專屬文件另有明確說明。 |
