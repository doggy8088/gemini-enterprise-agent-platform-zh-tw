---
title: "使用 ETag 進行並行控制"
original_title: "Using ETags for concurrency control"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/data-objects/using-etags-for-concurrency-control"
lastmod: "2026-11-20T00:25:38+00:00"
---

Agent Retrieval（原 Vector Search 2.0）支援使用 ETag（entity tag）的**樂觀並行控制（Optimistic Concurrency Control，OCC）**。ETag 是不透明的識別碼，代表特定 [Data Object](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/data-objects/data-objects.md.txt) 版本。

當多個程序同時對同一資料集操作時，例如即時 API 更新與大量匯入工作，就有彼此覆寫變更的風險（即*後寫者勝出*的情境）。ETag 可讓您確保資料完整性，並確認自您上次讀取以來，沒有其他程序修改過該筆記錄。

## ETag 的運作方式

1. **讀取**：當您[建立](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/data-objects/data-objects.md.txt#creating_a_data_object)或[取得](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/data-objects/data-objects.md.txt#get_a_data_object) Data Object 時，伺服器會傳回代表該 Data Object 確切版本的 ETag 字串。

2. **修改**：您在本機對 Data Object 進行變更。

3. **寫入**：您將[更新](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/data-objects/data-objects.md.txt#updating_a_data_object)或[刪除](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/data-objects/data-objects.md.txt#delete_data_objects)請求送回 Agent Retrieval，並附上您最初收到的 ETag。

4. **驗證**：伺服器會檢查所提供的 ETag 是否與資料庫中目前儲存的 ETag 相符。

   - 若**相符**，操作即成功，伺服器會為更新後的 Data Object 傳回新的 ETag。
   - 若**不相符**，操作會被阻擋，伺服器會傳回 `ABORTED` 錯誤（HTTP **409 Conflict**）。

> [!NOTE]
> **Note:** 若您的請求省略 ETag，Agent Retrieval 會直接覆寫現有資料，不檢查衝突。

## 擷取 ETag

在使用 ETag 進行並行控制之前，您需要先從系統擷取最新版本。

ETag 可透過下列方式擷取：

- **即時 API 回應**：當您對 `DataObjectService` 呼叫讀取或寫入方法（例如 `GetDataObject`、`ListDataObjects`、`CreateDataObject` 或 `UpdateDataObject`）時，傳回的 Data Object 資源會包含其目前的 ETag。

- **Import API 輸出**：當您呼叫 `ImportDataObjects` 時，可以在 `GcsImportConfig` 欄位 `output-uri` 中指定 Cloud Storage 的 URI 前置字元。若匯入工作成功，系統會建立 [JSONL](https://jsonlines.org/) 檔案，每一行都包含已匯入 Data Object 的 ID 與 ETag，格式如下：

  `{ "id": "movie-789", "etag": "a3b8c1d9-e4f2-4a1b-9c8d-0e6f7a8b9c0d"}`

  > [!NOTE]
  > **Note:** 匯入工作期間發生的任何錯誤，都會寫入必要欄位 `error_uri` 所指定 URI 前置字元處的檔案。

- **Export API（`ExportDataObjects`）**：當您將資料從 Agent Retrieval 匯出至 Cloud Storage 時，產生的標準 JSONL 資料檔案會包含所有已匯出 Data Object 的 ETag。

## 建立 Data Object

呼叫 `CreateDataObject` 或 `BatchCreateDataObjects` 時，您在請求中提供的任何 ETag 都會被忽略，因為該 Data Object 尚不存在。

建立請求成功後，伺服器會在傳回的 Data Object 資源中包含新產生的 ETag。

## 更新 Data Object

若要使用 `UpdateDataObject` 或 `BatchUpdateDataObjects` 安全地更新現有記錄，請在請求中直接於 Data Object 資源內包含 ETag。

```json
{
  "name": "projects/my-project/locations/us-central1/collections/my-collection/dataObjects/movie-789",
  "etag": "a3b8c1d9-e4f2-4a1b-9c8d-0e6f7a8b9c0d",
  "data": {
    "genre": ["science-fiction", "thriller", "action"]
  }
}
```

## 刪除 Data Object

由於 `DeleteDataObject` 與 `BatchDeleteDataObjects` 方法的酬載不是完整的 Data Object 資源，因此 ETag 必須以頂層欄位的形式提供於 `DeleteDataObjectRequest` 中。

```json
{
  "name": "projects/my-project/locations/us-central1/collections/my-collection/dataObjects/movie-789",
  "etag": "a3b8c1d9-e4f2-4a1b-9c8d-0e6f7a8b9c0d"
}
```

## 搭配大量擷取使用 ETag（`ImportDataObjects`）

使用 `ImportDataObjects` API 會以非同步方式執行，可能與即時更新發生衝突。請在您的 [JSONL](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/data-objects/using-etags-for-concurrency-control.md.txt#jsonl) 匯入檔案中包含 `etag` 欄位，以便在匯入期間強制執行並行控制。

Gemini Enterprise Agent Platform 上的 Vector Search 會逐筆記錄自動偵測衝突解決模式：

- **有 ETag（OCC）**：若提供了 ETag 且與伺服器目前的版本不符，該筆記錄將無法匯入。失敗會記錄到您指定的錯誤 URI，但匯入工作的其餘部分會繼續進行。

- **無 ETag**：若省略 ETag，該筆記錄會被擷取並覆寫任何現有資料。當不需要並行控制時，這樣可將輸送量最大化。

### JSONL 格式

如下列範例所示，將 ETag 包含在匯入檔案中 JSON 物件的根層級。

```json
{ "id": "movie-789", "etag": "a3b8c1d9-e4f2-4a1b-9c8d-0e6f7a8b9c0d", "data":{ "genre": ["science-fiction", "thriller"] }, "vectors": { ... } }
```

> [!IMPORTANT]
> **Important:** ETag 僅在使用**標準 Agent Retrieval JSONL 格式**時才受支援。舊版 Vector Search 1.0 輸入格式不支援 `etag` 欄位。

## 處理並行錯誤

若操作未通過 ETag 檢查，API 會傳回 `ABORTED`（HTTP **409 Conflict**）錯誤碼。

**建議的錯誤處理方式**：

收到 `ABORTED` 錯誤時，您的應用程式應：

1. 從伺服器重新擷取 Data Object 的最新版本。

2. 解決新擷取的資料與您預計更新內容之間的任何業務邏輯衝突。

3. 使用新的 ETag 重試操作。

## 後續步驟

- 瞭解 [Collection Indexes](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/indexes/indexes.md.txt)。
- 瞭解如何[查詢](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/query-search/query.md.txt)與[搜尋](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/query-search/search.md.txt) Data Object。
