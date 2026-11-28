---
title: "配額"
original_title: "Quotas"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/quotas"
lastmod: "2026-11-20T00:25:16+00:00"
---

Google Cloud 使用配額來維持公平性，並減少資源用量與可用性的尖峰。配額會限制您的 Google Cloud 專案可使用多少 Google Cloud 資源。配額適用於多種資源類型，包括硬體、軟體與網路元件。舉例來說，配額可以限制對某項服務的 API 呼叫次數、專案同時使用的負載平衡器數量，或您可以建立的專案數量。配額能防止服務過載，保護 Google Cloud 使用者社群；配額也能協助您管理自己的 Google Cloud 資源。

Cloud Quotas 系統會執行下列工作：

- 監控您對 Google Cloud 產品與服務的用量
- 限制您對這些資源的用量
- 提供申請變更配額值的方式：[申請提高配額](https://docs.cloud.google.com/docs/quotas/help/request_increase)，以及[自動調整配額](https://docs.cloud.google.com/docs/quotas/quota-adjuster.md.txt)

在大多數情況下，當您嘗試使用的資源超過配額允許的量時，系統會封鎖對該資源的存取，您嘗試執行的工作也會失敗。

配額通常在 Google Cloud 專案層級套用。您在某個專案中使用資源，不會影響您在另一個專案中的可用配額。在同一個 Google Cloud 專案內，配額會在所有應用程式與 IP 位址之間共用。


如需更多資訊，請參閱
[Cloud Quotas 總覽](https://docs.cloud.google.com/docs/quotas/overview.md.txt)。

在 Agent Retrieval（前身為 Vector Search 2.0）中，配額的執行是為了保護服務、確保各專案之間公平分享容量，並讓您獲得更可預測的效能與成本。配額會依區域獨立追蹤。舉例來說，`us-central` 的用量不會影響您在 `europe-west4` 的配額。

## 指標

所有指標名稱都以 `vectorsearch.googleapis.com/` 為前置字元。

## 速率配額（requests/min 與 bytes/min）

資料速率配額會*每分鐘*評估一次，套用範圍為*每個專案*、*每個區域*（或*多區域*），並可選擇*每個 Collection*。

每次被接受的 API 呼叫會讓計數器增加**一個請求**（位元組配額則為 N 個位元組）。計數器以**每曆分鐘**為單位，並採用滑動視窗評估（在 :`00` 並沒有硬性重設）。

您可以持續在上限值運行，而不會看到「補充」效果。

當計數器超過上限時，額外的請求會傳回
`RESOURCE_EXHAUSTED`（HTTP 429），其中 `reason="RATE_LIMIT_EXCEEDED"`，且 `quota_metric` 欄位會包含確切的指標名稱。

### 控制平面速率配額

下列配額適用於指定專案與區域中 Collections 與索引的資源生命週期，以及讀取與列出作業。

**範圍**：每個專案、每個區域

**單位**：`1/min`

**上限**：每分鐘請求數。

| Metric | Counts |
|---|---|
| `collection_management_requests` | `collections.create` `collections.update` `collections.delete` |
| `collection_read_requests` | `collections.get` |
| `collection_list_requests` | `collections.list` |
| `index_management_requests` | `indexes.create` `indexes.update` `indexes.delete` |
| `index_read_requests` | `indexes.get` |
| `index_list_requests` | `indexes.list` |

### 長時間執行作業（LRO）請求

下列配額適用於指定專案與區域中長時間執行的讀取、列出、取消與刪除作業。

**範圍**：每個專案、每個區域

**單位**：`1/min`

**上限**：每分鐘請求數。

| Metric | Counts |
|---|---|
| `lro_requests` | `operations.get` `operations.list` `operations.cancel` `operations.delete` |

### 資料平面速率配額

下列配額適用於指定專案、區域與 Collection 的 Data Objects、查詢與搜尋流量。

**注意**：搜尋請求配額（`search_requests`）會在文字搜尋與語意搜尋時消耗。

**範圍**：每個專案、每個區域、每個 Collection

**單位**：`1/min`

**上限**：每分鐘請求數，每個 Collection

| Metric | Counts |
|---|---|
| `data_object_writes` | `dataObjects.create` `dataObjects.update` `dataObjects.delete` `batchCreate` `batchUpdate` `batchDelete` 中包含的每個 Data Object |
| `data_object_writes_us` | 與 `data_object_writes` 相同，但適用於 [`us` 多區域。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/multi-region-high-availability.md.txt) |
| `data_object_reads` | `dataObjects.get` |
| `data_object_reads_us` | 與 `data_object_reads` 相同，但適用於 [`us` 多區域。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/multi-region-high-availability.md.txt) |
| `query_requests` | `dataObjects.query`（僅中繼資料篩選查詢） |
| `query_requests_us` | 與 `query_requests` 相同，但適用於 [`us` 多區域。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/multi-region-high-availability.md.txt) |
| `search_requests` | 執行稠密或稀疏 ANN 時的 `dataObjects.search`。 |
| `search_requests_us` | 與 `search_requests` 相同，但適用於 [`us` 多區域。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/multi-region-high-availability.md.txt) |
| `knn_search_requests` | 執行窮舉式 KNN 搜尋時的 `dataObjects.search`。 |
| `batch_search_requests_us` | 與 `batch_search_requests` 相同，但適用於 [`us` 多區域。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/multi-region-high-availability.md.txt) |
| `batch_search_requests` | `dataObjects.batchSearch`（無論子搜尋數量為何，都算一個請求） |
| `batch_search_requests_us` | 與 `batch_search_requests` 相同，但適用於 [`us` 多區域。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/multi-region-high-availability.md.txt) |

### 資料平面輸送量配額

下列配額適用於指定專案、區域與 Collection 每分鐘寫入的位元組數。

**範圍**：每個專案、每個區域、每個 Collection

**單位**：`1/min`

**上限**：每分鐘請求數，每個 Collection

| Metric | Counts |
|---|---|
| `data_object_write_bytes` | Collections、Data Objects 與索引的所有 `create`、`update`、`delete`、`batchCreate`、`batchUpdate` 與 `batchDelete` 呼叫所寫入的序列化資料與向量位元組總和。 |
| `data_object_write_bytes_us` | 與 `data_object_write_bytes` 相同，但適用於 [`us` 多區域。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/multi-region-high-availability.md.txt)。 |

### 批次作業

- `batchCreate, batchUpdate, batchDelete dataObjects`：請求中的每個個別
  Data Object 都會計為**一次寫入**，計入 `data_object_writes`，
  並將其序列化大小（位元組）計入 `data_object_write_bytes`。

- `batchSearch dataObjects`：無論打包了多少個子搜尋，都會計為**一個請求**，
  計入 `batch_search_requests`。批次搜尋也會讓子搜尋配額一併被計入。

## 配置配額（目前數量）

配置配額是*目前數量*。

計數器是專案所擁有的資源或進行中作業的即時數量。

數量會在資源建立或作業開始時增加，並在刪除或作業完成時減少。

達到上限時，下一個建立呼叫會傳回 `RESOURCE_EXHAUSTED`。
刪除現有資源，或等待 LRO 完成，即可釋放配額。

### 控制平面配置配額

下列配額適用於指定專案與區域中，專案可持有的資源數量或進行中作業數量，包括下列項目：

- Collections
- Indexes
- Collections、Data Objects 與索引上同時進行的建立、匯入與匯出作業

**範圍**：每個專案、每個區域

**單位**：`1`

**上限**：絕對數量（精確配額）

| Metric | Counts |
|---|---|
| `collections` | 專案／區域中存在的 Collections 數量。 |
| `collections_us` | 與 `collections` 相同，但適用於 [`us` 多區域。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/multi-region-high-availability.md.txt) |
| `indexes` | 專案／區域中的索引數量（跨所有 Collections 加總）。 |
| `indexes_us` | 與 `indexes` 相同，但適用於 [`us` 多區域。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/multi-region-high-availability.md.txt) |
| `concurrent_index_operations` | 進行中的索引 LRO（Create/Update/Delete）。 |
| `concurrent_index_operations_us` | 與 `concurrent_index_operations` 相同，但適用於 [`us` 多區域。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/multi-region-high-availability.md.txt) |
| `concurrent_collection_operations` | 進行中的 Collection LRO（Create/Update/Delete）。 |
| `concurrent_collection_operations_us` | 與 `concurrent_collection_operations` 相同，但適用於 [`us` 多區域。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/multi-region-high-availability.md.txt) |
| `concurrent_data_object_imports` | 進行中的 `dataObjects.import` LRO。 |
| `concurrent_data_object_imports_us` | 與 `concurrent_data_object_imports` 相同，但適用於 [`us` 多區域。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/multi-region-high-availability.md.txt) |
| `concurrent_data_object_exports` | 進行中的 `dataObjects.export` LRO。 |
| `concurrent_data_object_exports_us` | 與 `concurrent_data_object_exports` 相同，但適用於 [`us` 多區域。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/multi-region-high-availability.md.txt) |

## 自動嵌入

自動嵌入使用 Gemini Enterprise Agent Platform 中的 Gemini API
（`aiplatform.googleapis.com`）。每個 API 請求都會計入
`search_requests` 或 `data_object_writes`，*而且*嵌入呼叫也會
計入預測配額。請確保兩個 API 都有足夠的餘裕。

## 用量範例

下列各節說明不同的使用情境如何影響配額。

### 持續寫入工作負載

您正在將文件（資料加上一個 768 維稠密向量，約 4 KB）
擷取到 `us-central1` 的單一 Collection 中。有兩個配額會同時套用：

    data_object_writes        (requests per minute, per collection)
    data_object_write_bytes   (bytes per minute, per collection)

您會受到**先達到哪個上限**的限制。物件較小時，
通常是請求速率配額先成為瓶頸；物件較大時，則是位元組配額先成為瓶頸。

請在 Google Cloud 控制台檢查這兩個指標，瞭解哪一個最接近其上限。

### 搜尋密集工作負載

向單一 Collection 傳送 ANN 查詢的服務工作負載會消耗
`search_requests`。如果您的尖峰每秒查詢數（QPS）接近
每個 Collection 的上限，請申請提高配額，或將流量分散到
同一區域中的多個 Collections。

### 許多小型 Collections

如果您計畫建立的 Collections 數量超過專案的 `collections` 上限，
請在開始建立**之前**申請提高配額。否則，超過上限的建立
呼叫會以 `RESOURCE_EXHAUSTED` 失敗。

### 批次搜尋

包含 10 個子搜尋的 `batchSearch` 會恰好消耗**一個**
`batch_search_requests`，但每個子搜尋仍只會在其各自的
每子搜尋指標上，以外層批次的層級計入。請據此規劃批次扇出。

## 查看配額

如要查看您的配額：

1. 在 Google Cloud 控制台開啟 [IAM \& Admin \> Quotas 頁面](https://console.cloud.google.com/iam-admin/quotas)。
2. 篩選 `Vector Search API` 服務。
3. 使用 **Dimensions (e.g. location)** 欄，依區域篩選；資料平面配額則再依 Collection 篩選。

每個指標目前的有效上限會顯示在 Google Cloud 控制台
Quotas 頁面中指標名稱旁邊，並依區域篩選；資料平面
配額則再依 Collection 篩選。

## 設定配額快訊

建議您為工作負載所依賴的配額，在**使用率達到 80%** 時設定快訊。如需更多資訊，請前往
[設定配額快訊](https://cloud.google.com/docs/quotas/set-up-quota-alerts)
與[在警示政策中使用配額指標](https://cloud.google.com/monitoring/alerts/using-quota-metrics)。

## 失敗

因超過配額而遭拒絕的請求，**不會**
計入配額本身。

因其他原因失敗的請求（`INVALID_ARGUMENT, NOT_FOUND` 等）
**會計入**速率配額，因為服務仍須評估這些請求。

**`vector_schema` 驗證失敗會被計入**。這類請求會在
速率配額檢查完成後，於 API 層遭到拒絕。

## 超過配額

當請求遭到節流時，API 會傳回：

    gRPC:   RESOURCE_EXHAUSTED (8)
    HTTP:   429 Too Many Requests

錯誤訊息會包含被超過的確切指標。

舉例來說：

    Quota exceeded for quota metric 'vectorsearch.googleapis.com/search_requests'
    and limit 'SearchRequestsPerMinutePerProjectPerRegionPerCollection' of service
    'vectorsearch.googleapis.com' for consumer 'project_number:123456789012'.

發生這種情況時，您可以[申請提高配額](https://docs.cloud.google.com/docs/quotas/view-manage.md.txt#requesting_higher_quota)。

## 建議的用戶端行為

用戶端應：

- 針對暫時性的速率限制錯誤，**以指數退避與抖動方式重試**。從約 1 秒開始，退避至最多約 32 秒。
- **不要重試**由配置配額造成的錯誤（例如 `"too many collections"`）。請刪除資源，或改為[申請提高配額](https://docs.cloud.google.com/docs/quotas/view-manage.md.txt#requesting_higher_quota)。
- 如果單一 Collection 讓其 `data_object_writes` 或 `data_object_write_bytes` 配額成為熱點，請將**寫入分散**到多個 Collections 或區域。
- **預先暖機**。如果您知道某次上線會超過目前的上限，請至少提前幾個工作天申請提高配額。

### 申請提高配額（QIR）

如要申請提高配額：

1. 在 Google Cloud 控制台開啟 [IAM \& Admin \> Quotas 頁面](https://console.cloud.google.com/iam-admin/quotas)。
2. 選取您要提高的列。
3. 按一下 **Edit Quotas**，輸入新值與簡短的業務理由後送出。請包含：
   - **指標名稱**（例如 `vectorsearch.googleapis.com/search_requests`）。
   - **區域**，以及（資料平面適用的）**Collection ID**。
   - 您的**目標輸送量**，以及工作負載的簡短說明（穩定或尖峰型、預期尖峰 QPS、預期資料集大小等）。

申請會送交 Agent Retrieval 團隊審查。大多數提高至預設值 2 倍以內的
申請都會自動核准。提高幅度較大者可能需要額外審查。

## 另請參閱

- [Collections](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/collections/collections.md.txt)
- [Data Objects](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/data-objects/data-objects.md.txt)
- [Indexes](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/indexes/indexes.md.txt)
- [Cloud Quotas 文件](https://cloud.google.com/docs/quotas)
- [設定配額快訊與監控](https://cloud.google.com/docs/quotas/set-up-quota-alerts)
- [繪製與監控配額指標圖表](https://cloud.google.com/monitoring/alerts/using-quota-metrics)
