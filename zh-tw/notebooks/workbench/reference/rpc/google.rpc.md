---
title: "套件 google.rpc"
original_title: "Package google.rpc"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.rpc"
lastmod: "2026-06-09T17:56:40+00:00"
---

# 套件 google.rpc

## 索引

- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.rpc#google.rpc.Code` （列舉）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.rpc#google.rpc.Status` （訊息）

## Code

gRPC API 的標準錯誤代碼。

有時可能適用多個錯誤代碼。服務應傳回最適用的最具體錯誤代碼。舉例來說，如果兩個代碼都適用，請優先使用 `OUT_OF_RANGE` 而非 `FAILED_PRECONDITION`。同樣地，請優先使用 `NOT_FOUND` 或 `ALREADY_EXISTS` 而非 `FAILED_PRECONDITION`。

| Enums ||
|---|---|
| `OK` | 不是錯誤；成功時傳回。HTTP 對應：200 OK |
| `CANCELLED` | 作業已取消，通常由呼叫者取消。HTTP 對應：499 Client Closed Request |
| `UNKNOWN` | 未知的錯誤。舉例來說，當從另一個位址空間接收到的 `Status` 值屬於此位址空間未知的錯誤空間時，可能會傳回這個錯誤。此外，未傳回足夠錯誤資訊的 API 所引發的錯誤也可能轉換為這個錯誤。HTTP 對應：500 Internal Server Error |
| `INVALID_ARGUMENT` | 用戶端指定了無效的引數。請注意，這與 `FAILED_PRECONDITION` 不同。`INVALID_ARGUMENT` 表示無論系統狀態為何都有問題的引數（例如格式錯誤的檔案名稱）。HTTP 對應：400 Bad Request |
| `DEADLINE_EXCEEDED` | 作業完成前期限已屆滿。對於會變更系統狀態的作業，即使作業已成功完成，也可能會傳回這個錯誤。舉例來說，伺服器的成功回應可能延遲太久，導致期限屆滿。HTTP 對應：504 Gateway Timeout |
| `NOT_FOUND` | 找不到某些要求的實體（例如檔案或目錄）。給伺服器開發人員的注意事項：如果整個類別的使用者遭到拒絕要求（例如逐步推出功能或未記錄的 allowlist），可以使用 `NOT_FOUND`。如果某個類別中的部分使用者遭到拒絕要求（例如以使用者為基礎的存取權控管），則必須使用 `PERMISSION_DENIED`。HTTP 對應：404 Not Found |
| `ALREADY_EXISTS` | 用戶端嘗試建立的實體（例如檔案或目錄）已存在。HTTP 對應：409 Conflict |
| `PERMISSION_DENIED` | 呼叫者沒有權限執行指定的作業。不得將 `PERMISSION_DENIED` 用於因耗盡某些資源而遭拒絕的情況（這類錯誤請改用 `RESOURCE_EXHAUSTED`）。如果無法識別呼叫者，不得使用 `PERMISSION_DENIED`（這類錯誤請改用 `UNAUTHENTICATED`）。這個錯誤代碼並不表示請求有效，或要求的實體存在或滿足其他先決條件。HTTP 對應：403 Forbidden |
| `UNAUTHENTICATED` | 請求沒有執行此作業的有效驗證憑證。HTTP 對應：401 Unauthorized |
| `RESOURCE_EXHAUSTED` | 某些資源已耗盡，可能是每位使用者的配額，或整個檔案系統已無空間。HTTP 對應：429 Too Many Requests |
| `FAILED_PRECONDITION` | 作業遭到拒絕，因為系統未處於執行作業所需的狀態。舉例來說，要刪除的目錄非空，或將 rmdir 作業套用至非目錄等。服務實作者可以使用下列準則，在 `FAILED_PRECONDITION`、`ABORTED` 和 `UNAVAILABLE` 之間做選擇：(a) 如果用戶端只需重試失敗的呼叫，請使用 `UNAVAILABLE`。(b) 如果用戶端應在較高層級重試，請使用 `ABORTED`。舉例來說，當用戶端指定的 test-and-set 失敗時，表示用戶端應重新啟動讀取-修改-寫入序列。(c) 如果用戶端不應重試，直到系統狀態已明確修正，請使用 `FAILED_PRECONDITION`。舉例來說，如果「rmdir」因目錄非空而失敗，應傳回 `FAILED_PRECONDITION`，因為除非目錄中的檔案已刪除，否則用戶端不應重試。HTTP 對應：400 Bad Request |
| `ABORTED` | 作業已中止，通常是因為並行問題，例如定序器檢查失敗或交易中止。請參閱上述準則，在 `FAILED_PRECONDITION`、`ABORTED` 和 `UNAVAILABLE` 之間做選擇。HTTP 對應：409 Conflict |
| `OUT_OF_RANGE` | 作業嘗試超出有效範圍。例如，搜尋或讀取超出檔案結尾。與 `INVALID_ARGUMENT` 不同，這個錯誤表示系統狀態改變後可能修正的問題。舉例來說，32 位元檔案系統在被要求讀取不在 \[0,2\^32-1\] 範圍內的位移時，會產生 `INVALID_ARGUMENT`，但在被要求從超出目前檔案大小的位移讀取時，會產生 `OUT_OF_RANGE`。`FAILED_PRECONDITION` 和 `OUT_OF_RANGE` 之間有相當程度的重疊。我們建議在適用時使用 `OUT_OF_RANGE`（較具體的錯誤），讓逐一查看某個空間的呼叫者可以輕鬆尋找 `OUT_OF_RANGE` 錯誤，以偵測何時完成。HTTP 對應：400 Bad Request |
| `UNIMPLEMENTED` | 作業未實作，或此服務不支援／未啟用。HTTP 對應：501 Not Implemented |
| `INTERNAL` | 內部錯誤。這表示底層系統預期的某些不變條件遭到破壞。這個錯誤代碼保留給嚴重錯誤使用。HTTP 對應：500 Internal Server Error |
| `UNAVAILABLE` | 服務目前無法使用。這很可能是暫時性狀況，可以透過退避重試來修正。請注意，重試非等冪作業不一定安全。請參閱上述準則，在 `FAILED_PRECONDITION`、`ABORTED` 和 `UNAVAILABLE` 之間做選擇。HTTP 對應：503 Service Unavailable |
| `DATA_LOSS` | 無法復原的資料遺失或毀損。HTTP 對應：500 Internal Server Error |

## Status

`Status` 類型定義了一種邏輯錯誤模型，適用於不同的程式設計環境，包括 REST API 和 RPC API。它由 [gRPC](https://github.com/grpc) 使用。每個 `Status` 訊息包含三項資料：錯誤代碼、錯誤訊息和錯誤詳細資料。

如需進一步瞭解這個錯誤模型及其使用方式，請參閱 [API 設計指南](https://cloud.google.com/apis/design/errors)。

| Fields ||
|---|---|
| `code` | `int32` 狀態代碼，應為 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.rpc#google.rpc.Code` 的列舉值。 |
| `message` | `string` 開發人員可見的錯誤訊息，應為英文。任何使用者可見的錯誤訊息都應本地化，並在 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.rpc#google.rpc.Status.FIELDS.repeated.google.protobuf.Any.google.rpc.Status.details` 欄位中傳送，或由用戶端進行本地化。 |
| `details[]` | `https://protobuf.dev/reference/protobuf/google.protobuf#any` 承載錯誤詳細資料的訊息清單。API 可使用一組通用的訊息類型。 |
