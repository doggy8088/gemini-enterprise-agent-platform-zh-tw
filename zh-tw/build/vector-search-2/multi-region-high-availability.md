---
title: "多區域高可用性"
original_title: "Multi-region high availability"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/multi-region-high-availability"
lastmod: "2026-11-20T00:25:30+00:00"
---

> [!WARNING]
>
> **Preview**
>
>
> This feature is
>
> subject to the "Pre-GA Offerings Terms" in the General Service Terms section of the
> [Service Specific
> Terms](https://docs.cloud.google.com/terms/service-terms#1).
>
> Pre-GA features are available "as is" and might have limited support.
>
> For more information, see the
> [launch stage descriptions](https://cloud.google.com/products/#product-launch-stages).

## 高可用性部署

在 `us` 多區域使用 Agent Retrieval 服務時，您可享有更強的服務可用性 SLA，即使發生區域性中斷也能持續運作不中斷。

`us` 多區域提供與 Agent Retrieval 其餘部分相同的 API，但有一些[限制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/multi-region-high-availability.md.txt#limitations)。您在 `us` 多區域位置的資料會複寫至美國本土各區域，且 `us` 多區域中所有有效 Index 都在這些區域各布建了備援伺服器。在正常運作條件下，您的查詢會由您的網路用戶端延遲最佳的區域提供服務。若發生中斷或服務容量損失，Google 的負載平衡器會將您的查詢重新導向至最近的可用區域。負載平衡與複寫的設定與維護完全由 Agent Retrieval 管理。

注意：由於支援高可用性 Agent Retrieval 需要投入硬體與工程資源，客戶專案必須經過專門審核並列入允許清單後，才能導入高可用性多區域。若要申請高可用性多區域的存取資格，請填寫[連結的申請表單](https://forms.gle/Nd8YHTPirwczNtrq6)。

## 導入

您必須申請列入允許清單，才能存取高可用性多區域。

在收到您的專案已列入高可用性多區域存取允許清單的確認後，您就可以在 `us` 多區域位置建立新的集合、資料物件與索引。請遵循標準 Agent Retrieval API 文件，將您平常指定的單一區域（例如 `us-central1` 或 `europe-central2`）改為 `us`。

在 `us` 多區域上傳的所有資料與執行的所有操作，都享有強化複寫、備援與更高可用性的好處。

## 計費

多區域位置的計費費率高於標準單一區域，反映了複寫成本增加與更高的營運優先順序。

詳情請參閱[定價](https://cloud.google.com/gemini-enterprise-agent-platform/pricing#agent-retrieval)。

## 限制

**尚未實作儲存空間最佳化。** 只有 Performance Optimized 層級的 Index 可以部署在多區域位置。

**在多區域位置，對使用未正規化嵌入向量的 Index 進行 SearchDataObjects 呼叫，可能會回報非預期的距離指標**。從這些 Index 擷取與排名資料點的結果會是正確的（在近似最近鄰索引的限制範圍內）。我們建議您一律提供正規化的嵌入向量，或仰賴自動嵌入產生功能。

**多區域位置僅支援 DOT_PRODUCT_DISTANCE**。

**多區域位置不支援 Sparse 嵌入**。對於特定 token 必須出現在特定欄位的向量搜尋請求，可以在請求的篩選運算式中使用 `$search` 運算子。

**CreateIndex 與 UpdateIndex 請求中的 `Index.dedicated_infrastructure.autoscaling_spec` 欄位不會被使用**（在多區域位置）。

**SearchDataObjectsRequests 中的 `SearchHint.IndexHint.dense_scann_params` 欄位不會被使用**（在多區域位置）。多區域 ANN Index 經過調校，可提供約 95% 的召回率，但召回率可能因您的資料特性而有所不同。

## 從區域部署遷移

若您在區域 Agent Retrieval 集合中有資料，可以使用下列高層級工作流程將該資料複製到 `us` 位置：

- 將您的集合資料匯出至託管該集合的區域中的值區，並移除 etag；
- 從該值區匯入至託管於 `us` 位置的集合。

## 開始之前

請確認您已具備：

- 來源區域中的一個值區，用作匯出暫存區。
- 已安裝 `gcloud` CLI。
- IAM 權限：來源集合的讀取權限、目的地集合的寫入權限、值區的讀取與寫入權限。
- 已在 `us` 建立目的地集合，其結構定義與來源相同。

`PROJECT_ID`：包含要遷移集合的專案。下列指令假設來源與目的地專案相同。

`SOURCE_LOCATION`：來源集合的位置，例如 `us-central1`。

`SOURCE_COLLECTION`：要遷移的集合名稱。

`STAGING_BUCKET`：您要將集合資料匯出至的值區內目錄路徑，例如 `gs://your-bucket-id`。

### 步驟

每個程式碼片段都可以直接複製貼上。請將每個區塊頂端的預留位置替換為您專案、來源位置、集合與值區的專屬值。

#### 1. 從來源區域匯出

```bash
cat > request.json <<EOF
{
  "gcsDestination": {
    "exportUri": "STAGING_BUCKET/export/",
    "format": "JSONL"
  },
  "field_filter": {
    "excluded_fields": {
      "fields": ["etag"]
    }
  }
}
EOF

curl -X POST \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json; charset=utf-8" \
  -d @request.json \
  "https://vectorsearch.googleapis.com/v1/projects/PROJECT_ID/locations/SOURCE_LOCATION/collections/SOURCE_COLLECTION:exportDataObjects"
```

回應中包含類似 `projects/.../locations/us-central1/operations/operation-...` 的操作名稱。請輪詢它，直到 `"done": true`。

`EXPORT_OPERATION_NAME`

```bash
gcloud vector-search operations describe "EXPORT_OPERATION_NAME" \
  --location="SOURCE_LOCATION"
```

#### 2. 匯入至 us

`DEST_COLLECTION`：遷移後集合的名稱（可以與原名稱相同）。

```bash
gcloud vector-search collections import-data-objects "DEST_COLLECTION" \
  --location="us" \
  --project="PROJECT_ID" \
  --gcs-import-contents-uri="STAGING_BUCKET/export/" \
  --gcs-import-error-uri="STAGING_BUCKET/import-errors/" \
  --gcs-import-output-uri="STAGING_BUCKET/import-output/" \
  --async
```

以與匯出相同的方式輪詢傳回的操作：

`IMPORT_OPERATION_NAME`

```bash
gcloud vector-search operations describe "IMPORT_OPERATION_NAME" \
  --location="us"
```

#### 3. 驗證匯入

- 檢查 `gs://your-bucket-uscentral1/import-errors/` 是否有任何被拒絕的記錄。
- 比較來源與目的地的記錄數量。
- 對兩者執行少數幾個已知查詢並比較結果。
