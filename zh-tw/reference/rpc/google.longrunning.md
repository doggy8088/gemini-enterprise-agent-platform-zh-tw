---
title: "套件 google.longrunning"
original_title: "Package google.longrunning"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.longrunning"
lastmod: "2026-12-01T21:37:31+00:00"
---

## 索引

- `Operations` （介面）
- `CancelOperationRequest` （訊息）
- `DeleteOperationRequest` （訊息）
- `GetOperationRequest` （訊息）
- `ListOperationsRequest` （訊息）
- `ListOperationsResponse` （訊息）
- `Operation` （訊息）
- `WaitOperationRequest` （訊息）

## Operations

透過 API 服務管理長時間執行的作業。

當 API 方法通常需要很長時間才能完成時，可設計為將 `Operation` 傳回給用戶端，用戶端可使用此介面藉由輪詢作業資源來非同步接收實際回應，或將作業資源傳遞給另一個 API（例如 Pub/Sub API）以接收回應。任何會傳回長時間執行作業的 API 服務都應實作 `Operations` 介面，讓開發者享有一致性的用戶端體驗。

| CancelOperation |
|---|
| `` rpc CancelOperation(`CancelOperationRequest`) returns (`Empty`) `` 在長時間執行的作業上啟動非同步取消。伺服器會盡力取消該作業，但不保證成功。若伺服器不支援此方法，會傳回 `google.rpc.Code.UNIMPLEMENTED`。用戶端可以使用 `Operations.GetOperation` 或其他方法，檢查取消是否成功，或作業是否在取消後仍完成。取消成功時，該作業不會被刪除；而是會變成一個帶有 `Operation.error` 值的作業，其 `google.rpc.Status.code` 為 `1`，對應到 `Code.CANCELLED`。授權範圍：需要下列其中一個 OAuth 範圍：- `https://www.googleapis.com/auth/cloud-platform` - `https://www.googleapis.com/auth/aiplatform` 如需詳細資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 |

| DeleteOperation |
|---|
| `` rpc DeleteOperation(`DeleteOperationRequest`) returns (`Empty`) `` 刪除長時間執行的作業。此方法表示用戶端不再對作業結果感興趣。它不會取消作業。若伺服器不支援此方法，會傳回 `google.rpc.Code.UNIMPLEMENTED`。授權範圍：需要下列 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需詳細資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 |

| GetOperation |
|---|
| `` rpc GetOperation(`GetOperationRequest`) returns (`Operation`) `` 取得長時間執行作業的最新狀態。用戶端可以使用這個方法，依照 API 服務建議的間隔輪詢作業結果。授權範圍：需要下列其中一個 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` - `https://www.googleapis.com/auth/aiplatform` - `https://www.googleapis.com/auth/discoveryengine.assist.readwrite` - `https://www.googleapis.com/auth/discoveryengine.serving.readwrite` - `https://www.googleapis.com/auth/discoveryengine.readwrite` 如需詳細資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 |

| ListOperations |
|---|
| `` rpc ListOperations(`ListOperationsRequest`) returns (`ListOperationsResponse`) `` 列出請求中符合指定篩選條件的作業。若伺服器不支援此方法，會傳回 `UNIMPLEMENTED`。授權範圍：需要下列其中一個 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` - `https://www.googleapis.com/auth/aiplatform` 如需詳細資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 |

| WaitOperation |
|---|
| `` rpc WaitOperation(`WaitOperationRequest`) returns (`Operation`) `` 等待指定的長時間執行的作業完成，或最多等到指定的逾時時間，並傳回最新狀態。如果作業已完成，會立即傳回最新狀態。如果指定的逾時時間大於預設 HTTP/RPC 逾時時間，則會使用 HTTP/RPC 逾時時間。若伺服器不支援此方法，會傳回 `google.rpc.Code.UNIMPLEMENTED`。請注意，此方法採盡力而為的方式。它可能在指定的逾時時間前傳回最新狀態（包括立即傳回），這表示即使立即回應，也不保證作業已完成。授權範圍：   需要下列其中一個 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` - `https://www.googleapis.com/auth/aiplatform` 如需詳細資訊，請參閱 [驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 |

## CancelOperationRequest

`Operations.CancelOperation` 的請求（訊息）。

| Fields ||
|---|---|
| `name` | `string` 要取消的作業資源名稱。 |

## DeleteOperationRequest

`Operations.DeleteOperation` 的請求（訊息）。

| Fields ||
|---|---|
| `name` | `string` 要刪除的作業資源名稱。 |

## GetOperationRequest

`Operations.GetOperation` 的請求（訊息）。

| Fields ||
|---|---|
| `name` | `string` 作業資源的名稱。 |

## ListOperationsRequest

`Operations.ListOperations` 的請求（訊息）。

| Fields ||
|---|---|
| `name` | `string` 作業父項資源的名稱。 |
| `filter` | `string` 標準清單篩選條件。 |
| `page_size` | `int32` 標準清單頁面大小。 |
| `page_token` | `string` 標準清單頁面 token。 |
| `return_partial_success` | `bool` 設為 `true` 時，可連線的作業會正常傳回，無法連線的作業則會傳回在 `ListOperationsResponse.unreachable` 欄位中。只有在跨集合讀取時，這個值才能是 `true`。例如，當 `parent` 設為 `"projects/example/locations/-"` 時。根據預設，系統不支援這個欄位；除非服務或產品專屬說明文件另有明確記載，否則設定這個欄位會導致 `UNIMPLEMENTED` 錯誤。 |

## ListOperationsResponse

`Operations.ListOperations` 的回應（訊息）。

| Fields ||
|---|---|
| `operations[]` | `Operation` 請求中符合指定篩選條件的作業清單。 |
| `next_page_token` | `string` 標準清單的下一頁 token。 |
| `unreachable[]` | `string` 未排序的清單。無法連線的資源。當請求設定 `ListOperationsRequest.return_partial_success` 且跨集合讀取時，會填入這個欄位。例如，嘗試列出所有支援位置中的所有資源時。 |

## Operation

這個資源代表由網路 API 呼叫所產生的長時間執行作業。

| Fields ||
|---|---|
| `name` | `string` 伺服器指派的名稱，僅在最初傳回它的同一個服務內唯一。如果您使用預設 HTTP 對應，`name` 應為以 `operations/{unique_id}` 結尾的資源名稱。 |
| `metadata` | `Any` 與作業相關的服務專屬中繼資料。它通常包含進度資訊及建立時間等常見中繼資料。有些服務可能不會提供這類中繼資料。任何會傳回長時間執行作業的方法都應記載中繼資料類型（若有）。 |
| `done` | `bool` 如果值為 `false`，表示作業仍在進行中。如果為 `true`，表示作業已完成，且 `error` 或 `response` 其中一個可以使用。 |
| Union field `result`. 作業結果，可以是 `error` 或有效的 `response`。如果 `done` == `false`，則 `error` 和 `response` 都未設定。如果 `done` == `true`，則只能設定 `error` 或 `response` 其中一個。有些服務可能不會提供結果。`result` can be only one of the following: ||
| `error` | `Status` 作業在失敗或取消情況下的錯誤結果。 |
| `response` | `Any` 作業在正常成功情況下的回應。如果原始方法在成功時未傳回任何資料（例如 `Delete`），則回應為 `google.protobuf.Empty`。如果原始方法是標準的 `Get`/`Create`/`Update`，則回應應為該資源。對於其他方法，回應的類型應為 `XxxResponse`，其中 `Xxx` 是原始方法名稱。例如，如果原始方法名稱是 `TakeSnapshot()`，推斷的回應類型為 `TakeSnapshotResponse`。 |

## WaitOperationRequest

`Operations.WaitOperation` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 要等候的作業資源名稱。 |
| `timeout` | `Duration` 逾時前的最長等候持續時間。若留空，等候時間最多為底層 HTTP/RPC 協定允許的時間。若同時指定 RPC 上下文截止期限，則會採用較短者。 |