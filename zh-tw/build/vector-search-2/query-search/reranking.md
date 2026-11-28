---
title: "重新排名"
original_title: "Reranking"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/query-search/reranking"
lastmod: "2026-11-20T00:25:09+00:00"
---

Agent Retrieval（前身為 Vector Search 2.0）提供用於語意重新排名的 *VertexRanker*，其技術基礎為 [Ranking API](https://docs.cloud.google.com/generative-ai-app-builder/docs/ranking.md.txt)。

Agent Retrieval 擷取並融合候選結果（使用 Reciprocal Rank Fusion (RRF)）後，VertexRanker 會以專用的語意模型，針對您的自然語言查詢為合併後的候選結果重新評分。這能提升 top-k 結果的相關性，特別是當查詢僅靠搜尋難以捕捉細微差異時。重新排名在伺服器端透過呼叫 `BatchSearchDataObjects` 進行，無需額外的用戶端串接，也不需要額外的來回請求。

## VertexRanker

VertexRanker 設定為 `BatchSearchDataObjectsRequest` 物件 `combine.ranker` 欄位的重新排名器。您必須設定一個主要排名器（目前僅支援 RRF）。重新排名器會在 RRF 融合步驟之後執行，並以語意重新評分後的清單取代輸出結果。

下表列出排名器的設定欄位。

| 欄位 | 必填 | 說明 |
|---|---|---|
| `combine.ranker.rrf.weights` | 是 | 底層搜尋結果進行 RRF 融合時所用的權重。 |
| `combine.ranker.vertex_ranker.model` | 是 | 排名模型名稱。支援的值：`semantic-ranker-fast@latest`、`semantic-ranker-default@latest`、`semantic-ranker-fast-004`、`semantic-ranker-default-004`。各模型的詳細資訊請參閱 [Ranking API 模型](https://docs.cloud.google.com/generative-ai-app-builder/docs/ranking.md.txt#models)。 |
| `combine.ranker.vertex_ranker.top_n` | 是 | 從融合清單傳送至排名器的候選結果數量上限。有效值為 `1` 到 `1000`。 |
| `combine.ranker.vertex_ranker.text_record_spec.query` | 是 | 排名器用來為記錄評分的自然語言查詢。 |
| `combine.ranker.vertex_ranker.text_record_spec.title_template` | 是 | 範本字串（例如 `{title}`），指定如何為每筆記錄擷取（建構）標題。使用點路徑指定資料欄位。 |
| `combine.ranker.vertex_ranker.text_record_spec.content_template` | 是 | 範本字串（例如 `{body.text}`），指定如何為每筆記錄擷取（建構）主要內容。使用點路徑指定資料欄位。 |
| `combine.top_k` | 選填 | 重新排名後要傳回的最終結果數量。必須小於或等於 `vertex_ranker.top_n`，且小於或等於 1000。 |

> [!NOTE]
> **注意：** 如要依 Data Object 欄位重新排序重新排名後的結果，請使用 `combine.sorts`（預覽版）。詳細資訊請參閱[排序合併結果](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/query-search/search.md.txt#sort-combined)。

下列範例示範請求的內文。

```json
{
  "searches": [
    { "semantic_search": { "search_text": "running shoes", "search_field": "embedding", "task_type": "RETRIEVAL_QUERY", "top_k": 50 } },
    { "text_search":     { "search_text": "running shoes", "data_field_names": ["title"], "top_k": 50 } }
  ],
  "combine": {
    "top_k": 10,
    "ranker": {
      "rrf": { "weights": [1.0, 1.0] },
      "vertex_ranker": {
        "model": "semantic-ranker-fast@latest",
        "top_n": 50,
        "text_record_spec": {
          "query": "running shoes",
          "title_template": "{title}",
          "content_template": "{body.text}"
        }
      }
    }
  }
}
```

範本使用 Data Object 資料欄位的點路徑，例如 `{title}` 或 `{nested.field}`。這些欄位必須存在於 Collection 結構定義中，否則請求會在驗證時遭到拒絕。如果某個 Data Object 缺少指定的欄位，伺服器會自動從儲存空間重新擷取完整記錄，讓範本仍能填入資料。

## 配額與定價

Agent Retrieval 上的 VertexRanker 採用**免費層級額度加上用量超額計費**。每個專案在每 30 天期間內都有一筆排名用量的免費額度，額度內的用量不計費。超出額度的用量，消費者專案將依標準 [Ranking API 定價](https://docs.cloud.google.com/generative-ai-app-builder/pricing#ranking-api) 計費。

下表列出配額值。

| 項目 | 值 |
|---|---|
| 免費層級額度 | 每個消費者專案每 30 天期間 80,000 個排名單位。 |
| 超額 | 依標準 Ranking API 定價向消費者專案計費。 |
| 每次重新排名呼叫的記錄數上限 | 1000（`top_n` 必須在 `[1, 1000]` 範圍內，且 `top_k` \<= `top_n`）。 |

達到免費層級額度並不會讓您的請求失敗。用完 80,000 個排名單位的額度後，後續的 VertexRanker 用量仍可正常執行，並以超額方式計費。額度會在您首次使用起算 30 天後重設。

排名單位的計算方式，是依據傳送至排名器的記錄數量，以及其標題與內容範本的大小，計算方式與獨立的 [Ranking API](https://docs.cloud.google.com/generative-ai-app-builder/docs/ranking.md.txt) 相同。完整詳情請參閱 [Ranking API 定價](https://docs.cloud.google.com/generative-ai-app-builder/pricing#ranking-api)。

使用 VertexRanker 之前，必須先在消費者專案中啟用 Discovery Engine。詳細資訊請參閱[失敗條件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/query-search/reranking.md.txt#failure-conditions)。

## 失敗處理與警告

VertexRanker 是盡力而為的重新排名器。如果排名呼叫失敗，`BatchSearchDataObjects` RPC 仍會成功，並傳回截斷至 top_k 的 RRF 融合結果。失敗會記錄在回應的 `search_response_metadata.warnings` 欄位中，並保留 Ranking API 的完整狀態碼。非預期狀態的警告代碼為 `UNAVAILABLE`，警告訊息為：
`"Reranking is temporarily unavailable. Returning fused (RRF) results without
semantic reranking."`

### 失敗條件

在下列情況下，整個 `BatchSearchDataObjects` RPC 會以 `FAILED_PRECONDITION` 失敗（不會改用 RRF 結果）。

- **未啟用 Discovery Engine API** --- Ranking API 傳回 `FAILED_PRECONDITION`，並附帶訊息 `Discovery Engine API is not enabled for the consumer project /<N/>. Please enable the API and try again."` 修正方式：在消費者專案中啟用 Discovery Engine API。

客戶必須為消費者專案啟用 Discovery Engine，重新排名才能進行。

下表列出警告代碼、產生警告的典型原因，以及說明警告的訊息。

> [!NOTE]
> **注意：** 警告訊息僅供示範之用，不應用於驗證。

| 警告代碼 | 典型原因 | 警告訊息 |
|---|---|---|
| `RESOURCE_EXHAUSTED` | 超出消費者專案的 Ranking API 配額。注意：超出 80,000 個排名單位額度不會產生此警告，而是改以超額計費。 | `<Quota exceeded message>; RankService.Rank call failed for consumer project <N> with request query: <query> and <model>: semantic-ranker-fast@latest number of records: <N>` |
| `DEADLINE_EXCEEDED` | `Ranker.Rank` 未在請求期限內完成。 | `<deadline-exceeded message from Ranker.Rank>; RankService.Rank call failed for consumer project <N> with request query: <query> and <model>: semantic-ranker-fast@latest number of records: <N>` |
| `UNAVAILABLE` | `Ranker.Rank` 傳回 `UNAVAILABLE`，或傳回未保留的代碼（例如 `INTERNAL`）而被歸併為 `UNAVAILABLE`。 | 若底層代碼為 `UNAVAILABLE`：`"RankService.Rank call failed for consumer project...` 否則：`"Reranking is temporarily unavailable. Returning fused (RRF) results without semantic reranking."` |
| `FAILED_PRECONDITION` | Ranking API 傳回的任何 `FAILED_PRECONDITION`。 | `RankService.Rank call failed for consumer project <N> with request query: <query> and <model>: semantic-ranker-fast@latest number of records: <N>` |
| `CANCELLED` | 呼叫端在重新排名完成前取消了 `BatchSearchDataObjects` RPC。 | `<cancellation message from the cancelled RankService.Rank RPC>; RankService.Rank call failed for consumer project <N> with request query: <query> and <model>: semantic-ranker-fast@latest number of records: <N>` |
