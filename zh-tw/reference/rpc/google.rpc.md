---
title: "套件 google.rpc"
original_title: "Package google.rpc"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.rpc"
lastmod: "2026-06-09T17:56:54+00:00"
---

# 套件 google.rpc

## 索引

- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.rpc#google.rpc.Code` （列舉）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.rpc#google.rpc.Status` （訊息）

## Code

gRPC API 的標準錯誤代碼。

有時可能同時適用多個錯誤代碼。服務應傳回最適用的錯誤代碼。例如，若兩個代碼都適用，請優先使用 `OUT_OF_RANGE`，而非 `FAILED_PRECONDITION`。同樣地，請優先使用 `NOT_FOUND` 或 `ALREADY_EXISTS`，而非 `FAILED_PRECONDITION`。

| Enums ||
|---|---|
| `OK` | 不是錯誤；成功時傳回。HTTP 對應：200 OK |
| `CANCELLED` | 作業已取消，通常是由呼叫端取消。HTTP 對應：499 Client Closed Request |
| `UNKNOWN` | 未知的錯誤。例如，當從另一個位址空間接收到的 `Status` 值屬於此位址空間未知的錯誤空間時，可能會傳回此錯誤。此外，由未傳回足夠錯誤資訊的 API 引發的錯誤，也可能會轉換為此錯誤。HTTP 對應：500 Internal Server Error |
| `INVALID_ARGUMENT` | 用戶端指定了無效的引數。請注意，這與 `FAILED_PRECONDITION` 不同。`INVALID_ARGUMENT` 表示無論系統處於何種狀態都有問題的引數（例如，格式錯誤的檔案名稱）。HTTP 對應：400 Bad Request |
| `DEADLINE_EXCEEDED` | 期限在作業完成之前已過期。對於會變更系統狀態的作業，即使作業已成功完成，也可能會傳回此錯誤。例如，伺服器的成功回應可能延遲太久，導致期限過期。HTTP 對應：504 Gateway Timeout |
| `NOT_FOUND` | 找不到某些請求的實體（例如，檔案或目錄）。給伺服器開發者的注意事項：如果請求是針對某一類使用者整體遭到拒絕，例如漸進式功能推出或未記錄的允許清單，可以使用 `NOT_FOUND`。如果請求是針對某一類使用者中的部分使用者遭到拒絕，例如以使用者為基礎的存取控制，則必須使用 `PERMISSION_DENIED`。HTTP 對應：404 Not Found |
| `ALREADY_EXISTS` | 用戶端嘗試建立的實體（例如，檔案或目錄）已存在。HTTP 對應：409 Conflict |
| `PERMISSION_DENIED` | 呼叫端沒有權限執行指定的作業。因耗盡某些資源而遭拒絕時，不得使用 `PERMISSION_DENIED`（此類錯誤請改用 `RESOURCE_EXHAUSTED`）。無法識別呼叫端時，不得使用 `PERMISSION_DENIED`（此類錯誤請改用 `UNAUTHENTICATED`）。此錯誤代碼並不表示請求有效，或請求的實體存在或符合其他先決條件。HTTP 對應：403 Forbidden |
| `UNAUTHENTICATED` | 請求沒有執行此作業的有效驗證憑證。HTTP 對應：401 Unauthorized |
| `RESOURCE_EXHAUSTED` | 某些資源已耗盡，可能是每位使用者的配額，也可能是整個檔案系統已無空間。HTTP 對應：429 Too Many Requests |
| `FAILED_PRECONDITION` | 作業遭到拒絕，因為系統未處於執行該作業所需的狀態。例如，要刪除的目錄非空，或對非目錄套用了 rmdir 作業等等。服務實作者可以使用下列準則，在 `FAILED_PRECONDITION`、`ABORTED` 與 `UNAVAILABLE` 之間做選擇：(a) 如果用戶端只需重試失敗的呼叫，請使用 `UNAVAILABLE`。(b) 如果用戶端應在更高層級重試，請使用 `ABORTED`。例如，當用戶端指定的 test-and-set 失敗時，表示用戶端應重新啟動 read-modify-write 序列。(c) 如果用戶端在系統狀態明確修正之前不應重試，請使用 `FAILED_PRECONDITION`。例如，如果「rmdir」因目錄非空而失敗，應傳回 `FAILED_PRECONDITION`，因為除非目錄中的檔案已刪除，否則用戶端不應重試。HTTP 對應：400 Bad Request |
| `ABORTED` | 作業已中止，通常是因為並行問題，例如序列檢查失敗或交易中止。請參閱上述準則，在 `FAILED_PRECONDITION`、`ABORTED` 與 `UNAVAILABLE` 之間做選擇。HTTP 對應：409 Conflict |
| `OUT_OF_RANGE` | 嘗試在有效範圍之外執行作業。例如，搜尋或讀取超出檔案結尾的位置。與 `INVALID_ARGUMENT` 不同，此錯誤表示若系統狀態改變，問題可能得以解決。例如，32 位元檔案系統在被要求讀取不在範圍 \[0,2\^32-1\] 內的位移時，會產生 `INVALID_ARGUMENT`；但在被要求從超過目前檔案大小的位移讀取時，則會產生 `OUT_OF_RANGE`。`FAILED_PRECONDITION` 與 `OUT_OF_RANGE` 之間有相當程度的重疊。我們建議在適用時使用 `OUT_OF_RANGE`（較具體的錯誤），以便在空間中逐一反覆查看的呼叫端能輕鬆尋找 `OUT_OF_RANGE` 錯誤，以偵測何時完成。HTTP 對應：400 Bad Request |
| `UNIMPLEMENTED` | 此服務未實作此作業，或不支援／未啟用此作業。HTTP 對應：501 Not Implemented |
| `INTERNAL` | 內部錯誤。這表示底層系統預期的某些不變條件已被破壞。此錯誤代碼保留給嚴重的錯誤使用。HTTP 對應：500 Internal Server Error |
| `UNAVAILABLE` | 服務目前無法使用。這很可能是暫時性的狀況，可以透過退避重試來修正。請注意，重試非等冪作業不一定安全。請參閱上述準則，在 `FAILED_PRECONDITION`、`ABORTED` 與 `UNAVAILABLE` 之間做選擇。HTTP 對應：503 Service Unavailable |
| `DATA_LOSS` | 無法復原的資料遺失或損毀。HTTP 對應：500 Internal Server Error |

## Status

`Status` 類型定義了一個邏輯錯誤模型，適用於不同的程式設計環境，包括 REST API 與 RPC API，gRPC 會使用它（[gRPC](https://github.com/grpc). 每個 `Status` 訊息包含三項資料：錯誤代碼、錯誤訊息與錯誤詳細資訊。

如要進一步了解此錯誤模型與使用方式，請參閱 [API 設計指南](https://cloud.google.com/apis/design/errors).

| Fields ||
|---|---|
| `code` | `int32` 狀態碼，應為 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.rpc#google.rpc.Code` 的列舉值。 |
| `message` | `string` 開發者導向的錯誤訊息，應以英文撰寫。任何使用者導向的錯誤訊息都應本地化，並於 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.rpc#google.rpc.Status.FIELDS.repeated.google.protobuf.Any.google.rpc.Status.details` 欄位中傳送，或由用戶端本地化。 |
| `details[]` | `https://protobuf.dev/reference/protobuf/google.protobuf#any` 攜帶錯誤詳細資料的訊息清單。API 可使用一組常見的訊息類型。 |