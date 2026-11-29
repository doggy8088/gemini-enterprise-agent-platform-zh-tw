---
title: "ListOperationsRequest"
original_title: "ListOperationsRequest"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsRequest"
lastmod: "2026-06-09T17:57:02+00:00"
---

# ListOperationsRequest

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.operations/list#google.longrunning.Operations.ListOperations` 的請求訊息。
欄位 `name` `string` 作業父系資源的名稱。
`filter` `string` 標準清單篩選條件。
`pageSize` `integer` 標準清單頁面大小。
`pageToken` `string` 標準清單頁面 token。
`returnPartialSuccess` `boolean` 設為 `true` 時，可連線的作業會照常傳回，無法連線的作業則會傳回於 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#FIELDS.unreachable` 欄位。

只有在跨集合讀取時才能設為 `true`。例如，當 `parent` 設為 `"projects/example/locations/-"` 時。

依預設不支援此欄位；若設定，將導致 `UNIMPLEMENTED` 錯誤，除非服務或產品專屬文件另有明確記載。

| JSON 表示法 |
|---|
| ``` { "name": string, "filter": string, "pageSize": integer, "pageToken": string, "returnPartialSuccess": boolean } ``` |
