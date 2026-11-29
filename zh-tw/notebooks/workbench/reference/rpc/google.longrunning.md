---
title: "套件 google.longrunning"
original_title: "Package google.longrunning"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.longrunning"
lastmod: "2026-10-05T21:31:04+00:00"
---

## 索引

- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.longrunning#google.longrunning.Operations` （介面）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.longrunning#google.longrunning.CancelOperationRequest` （訊息）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.longrunning#google.longrunning.DeleteOperationRequest` （訊息）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.longrunning#google.longrunning.GetOperationRequest` （訊息）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.longrunning#google.longrunning.ListOperationsRequest` （訊息）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.longrunning#google.longrunning.ListOperationsResponse` （訊息）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.longrunning#google.longrunning.Operation` （訊息）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.longrunning#google.longrunning.WaitOperationRequest` （訊息）

## Operations

透過 API 服務管理長時間執行的作業。

當 API 方法通常需要很長時間才能完成時，可以設計成向用戶端傳回 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.longrunning#google.longrunning.Operation`，用戶端可以使用這個介面，透過輪詢作業資源以非同步方式接收實際回應，或將作業資源傳遞給另一個 API（例如 Pub/Sub API）來接收回應。任何傳回長時間執行作業的 API 服務都應實作 `Operations` 介面，讓開發人員獲得一致的用戶端體驗。

| CancelOperation |
|---|
| `` rpc CancelOperation(`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.longrunning#google.longrunning.CancelOperationRequest`) returns (`https://protobuf.dev/reference/protobuf/google.protobuf#empty`) `` 開始對長時間執行的作業進行非同步取消。伺服器會盡力取消作業，但不保證成功。如果伺服器不支援這個方法，會傳回 `google.rpc.Code.UNIMPLEMENTED`。用戶端可以使用 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.longrunning#google.longrunning.Operations.GetOperation` 或其他方法，檢查取消是否成功，或作業是否已在取消前完成。取消成功時，作業不會遭到刪除，而是變成帶有 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.longrunning#google.longrunning.Operation.FIELDS.google.rpc.Status.google.longrunning.Operation.error` 值的作業，其 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.rpc#google.rpc.Status.FIELDS.int32.google.rpc.Status.code` 為 `1`，對應於 `Code.CANCELLED`。 授權範圍：需要下列其中一個 OAuth 範圍：- `https://www.googleapis.com/auth/cloud-platform` - ` https://www.googleapis.com/auth/notebooks` 詳情請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication#authorization-gcp)。 |

| DeleteOperation |
|---|
| `` rpc DeleteOperation(`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.longrunning#google.longrunning.DeleteOperationRequest`) returns (`https://protobuf.dev/reference/protobuf/google.protobuf#empty`) `` 刪除長時間執行的作業。這個方法表示用戶端不再對作業結果感興趣。它不會取消作業。如果伺服器不支援這個方法，會傳回 `google.rpc.Code.UNIMPLEMENTED`。 授權範圍：需要下列其中一個 OAuth 範圍：- `https://www.googleapis.com/auth/cloud-platform` - ` https://www.googleapis.com/auth/notebooks` 詳情請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication#authorization-gcp)。 |

| GetOperation |
|---|
| `` rpc GetOperation(`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.longrunning#google.longrunning.GetOperationRequest`) returns (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.longrunning#google.longrunning.Operation`) `` 取得長時間執行作業的最新狀態。用戶端可以使用這個方法，按照 API 服務建議的間隔輪詢作業結果。 授權範圍：需要下列其中一個 OAuth 範圍：- `https://www.googleapis.com/auth/cloud-platform` - ` https://www.googleapis.com/auth/notebooks` 詳情請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication#authorization-gcp)。 |

| ListOperations |
|---|
| `` rpc ListOperations(`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.longrunning#google.longrunning.ListOperationsRequest`) returns (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.longrunning#google.longrunning.ListOperationsResponse`) `` 列出符合請求中指定篩選條件的作業。如果伺服器不支援這個方法，會傳回 `UNIMPLEMENTED`。 授權範圍：需要下列其中一個 OAuth 範圍：- `https://www.googleapis.com/auth/cloud-platform` - ` https://www.googleapis.com/auth/notebooks` 詳情請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication#authorization-gcp)。 |

| WaitOperation |
|---|
| `` rpc WaitOperation(`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.longrunning#google.longrunning.WaitOperationRequest`) returns (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.longrunning#google.longrunning.Operation`) `` 等待指定的長時間執行作業完成，或達到指定的逾時上限，然後傳回最新狀態。如果作業已完成，會立即傳回最新狀態。如果指定的逾時大於預設的 HTTP/RPC 逾時，則使用 HTTP/RPC 逾時。如果伺服器不支援這個方法，會傳回 `google.rpc.Code.UNIMPLEMENTED`。請注意，這個方法是盡力而為。可能會在指定的逾時之前（包括立即）傳回最新狀態，也就是說，即使立即收到回應，也不能保證作業已完成。 授權範圍：需要下列其中一個 OAuth 範圍：- `https://www.googleapis.com/auth/cloud-platform` - ` https://www.googleapis.com/auth/notebooks` 詳情請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication#authorization-gcp)。 |

## CancelOperationRequest

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.longrunning#google.longrunning.Operations.CancelOperation` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 要取消的作業資源名稱。 |

## DeleteOperationRequest

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.longrunning#google.longrunning.Operations.DeleteOperation` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 要刪除的作業資源名稱。 |

## GetOperationRequest

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.longrunning#google.longrunning.Operations.GetOperation` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 作業資源的名稱。 |

## ListOperationsRequest

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.longrunning#google.longrunning.Operations.ListOperations` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 作業父項資源的名稱。 |
| `filter` | `string` 標準清單篩選條件。 |
| `page_size` | `int32` 標準清單頁面大小。 |
| `page_token` | `string` 標準清單頁面 token。 |
| `return_partial_success` | `bool` 設為 `true` 時，可連線的作業會照常傳回，無法連線的作業則會傳回於 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.longrunning#google.longrunning.ListOperationsResponse.FIELDS.repeated.string.google.longrunning.ListOperationsResponse.unreachable` 欄位。此值只有在跨集合讀取時才能為 `true`。例如，當 `parent` 設為 `"projects/example/locations/-"` 時。這個欄位預設不受支援，除非服務或產品專屬文件另有明確說明，否則設定後會導致 `UNIMPLEMENTED` 錯誤。 |

## ListOperationsResponse

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.longrunning#google.longrunning.Operations.ListOperations` 的回應訊息。

| Fields ||
|---|---|
| `operations[]` | `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.longrunning#google.longrunning.Operation` 符合請求中指定篩選條件的作業清單。 |
| `next_page_token` | `string` 標準清單下一頁 token。 |
| `unreachable[]` | `string` 未排序的清單。無法連線的資源。當請求設定 `ListOperationsRequest.return_partial_success` 並跨集合讀取時會填入此欄位。例如，嘗試列出所有支援位置的全部資源時。 |

## Operation

這個資源代表長時間執行的作業，是網路 API 呼叫的結果。

| Fields ||
|---|---|
| `name` | `string` 伺服器指派的名稱，只在最初傳回它的相同服務內具有唯一性。如果您使用預設的 HTTP 對應，`name` 應為以 `operations/{unique_id}` 結尾的資源名稱。 |
| `metadata` | `https://protobuf.dev/reference/protobuf/google.protobuf#any` 與作業相關聯的服務專屬中繼資料。通常包含進度資訊和建立時間等一般中繼資料。某些服務可能不會提供這類中繼資料。任何傳回長時間執行作業的方法都應記錄中繼資料類型（如果有的話）。 |
| `done` | `bool` 如果值為 `false`，表示作業仍在進行中。如果為 `true`，表示作業已完成，且 `error` 或 `response` 其中之一可用。 |
| Union field `result`. 作業結果，可以是 `error` 或有效的 `response`。如果 `done` == `false`，則 `error` 和 `response` 皆未設定。如果 `done` == `true`，則 `error` 或 `response` 恰好只能設定其中一個。某些服務可能不會提供結果。`result` 只能是下列其中之一： ||
| `error` | `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.rpc#google.rpc.Status` 作業在失敗或取消時的錯誤結果。 |
| `response` | `https://protobuf.dev/reference/protobuf/google.protobuf#any` 作業的正常成功回應。如果原始方法在成功時不傳回任何資料（例如 `Delete`），回應為 `google.protobuf.Empty`。如果原始方法是標準的 `Get`/`Create`/`Update`，回應應為該資源。對於其他方法，回應的類型應為 `XxxResponse`，其中 `Xxx` 是原始方法名稱。舉例來說，如果原始方法名稱為 `TakeSnapshot()`，推斷的回應類型為 `TakeSnapshotResponse`。 |

## WaitOperationRequest

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.longrunning#google.longrunning.Operations.WaitOperation` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 要等待的作業資源名稱。 |
| `timeout` | `https://protobuf.dev/reference/protobuf/google.protobuf#duration` 逾時前等待的最長持續時間。如果留空，等待時間最多為底層 HTTP/RPC 通訊協定允許的時間。如果同時指定了 RPC 內容期限，則使用較短者。 |
