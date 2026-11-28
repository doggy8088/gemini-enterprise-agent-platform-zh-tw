---
title: "使用中繼資料"
original_title: "Using Metadata"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/using-metadata"
lastmod: "2026-11-20T00:25:09+00:00"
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

本指南提供向量嵌入選用中繼資料的相關資訊。Vector Search 可讓您為每個嵌入定義中繼資料。

中繼資料是不可篩選的任意資訊，Vector Search 可以為每個嵌入儲存這類資訊。這能為嵌入提供實用的背景資訊，例如：

- 產品詳細資訊，例如名稱、價格和圖片 URL。

- 文字嵌入的描述、摘要、日期和出處。

- 使用者嵌入的使用者資訊。

- 地點嵌入的座標。

## 主要功能與優點

使用中繼資料的功能與優點包括：

- **結果附帶背景資訊**：資訊可以直接在搜尋結果中提供，無需另外查詢，進而降低延遲。

- **彈性結構**：中繼資料以 **JSON 物件**的形式提供，因此可以定義為複雜的巢狀資料。

- **不可篩選**：向量嵌入中繼資料用於儲存和擷取不可篩選的資訊，與 `restricts` 和 `numeric_restricts` 有所區別。

- **高效率更新**：`update_mask` 欄位可讓您指定 API *只* 更新中繼資料，避免重新提交嵌入向量。

- **資訊解耦**：不可篩選的資訊可以與 `restricts` 等可篩選屬性分開。

- **簡化開發流程**：搜尋回應會包含與向量嵌入相關聯的中繼資料，同時降低顯示豐富搜尋結果、執行以背景資訊為基礎的後處理等功能所需的複雜度。

## 資料格式

選用的 `embedding_metadata` 欄位保存一個 JSON 物件，能以彈性的方式將豐富的不可篩選資訊與 Vector Search 中的嵌入建立關聯。這可以讓應用程式在結果中一併傳回背景資訊，進而簡化應用程式，並能使用 `upsertDatapoints` API 的 `update_mask` 高效率地執行僅更新中繼資料的操作。

> [!NOTE]
> **注意：** 請使用 `restricts` 和 `numeric_restricts` 來篩選資料。

資料點結構範例：

```json
    {
        "id": "movie_001",
        "embedding": [0.1, 0.2, ..., 0.3],
        "sparse_embedding": {
            "values": [-0.4, 0.2, -1.3],
            "dimensions": [10, 20, 30]
        },
        "numeric_restricts": [{'namespace': 'year', 'value_int': 2022}],
        "restricts": [{'namespace': 'genre', 'allow': ['action', 'comedy']}],

        # --- New embedding_metadata field ---
        "embedding_metadata": {
            "title": "Ballet Train",
            "runtime": {
                "hours": 2,
                "minutes": 6
            },
            "review_info": {
                "review": "This movie is fun and...",
                "rotten_potatoes_rating": 76
            }
        }
        # ---
    },
    # ... other data points
```

## 使用 `embedding_metadata` 擷取資料

新增資料點時，您可以在下列任一操作發生時加入 `embedding_metadata`：

- 上傳檔案（Cloud Storage）：
  - 使用 **JSON** 或 **AVRO** [格式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/format-structure.md.txt)。**CSV 不支援** `embedding_metadata`。
- 使用 `upsertDatapoints` API：
  - 在 API 請求酬載中傳入資料點物件（包括 `embedding_metadata`）。

> [!NOTE]
> **注意：** 每個資料點的 `embedding_metadata` 大小上限為 2 KB。

## 在查詢期間擷取 `embedding_metadata`

使用 `findNeighbors` API 執行標準最近鄰搜尋時，如果 `returnFullDatapoint` 設為 `True`，每個鄰近項的 `embedding_metadata` 欄位會**自動包含**在回應中。

### curl

```console
curl -X POST -H "Authorization: Bearer $(gcloud auth print-access-token)" \
"https://${PUBLIC_ENDPOINT_DOMAIN}/v1/projects/${PROJECT_ID}/locations/${LOCATION}/indexEndpoints/${INDEX_ENDPOINT_ID}:findNeighbors" \
-d '{deployedIndexId:"${DEPLOYED_INDEX_ID}", "queries":[{datapoint:{"featureVector":"<FEATURE_VECTOR>"}}], returnFullDatapoint:true}'
```

## 更新 `embedding_metadata`

使用 `upsertDatapoints` API 和值為 `embedding_metadata` 的 `update_mask` 來更新中繼資料。`update_mask` 欄位也可以包含其他遮罩值。欄位遮罩的用法請參閱[更新嵌入中繼資料](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/update-rebuild-index.md.txt#upsert-metadata)。

`update_mask` 欄位有助於確保只更新 `embedding_metadata`，避免重新提交 restrict 和嵌入欄位。

> [!NOTE]
> **注意：** 請求中也可以在 `embedding_metadata` 之外，包含既有的 `FieldMask` 值，例如 [all_restricts](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/update-rebuild-index.md.txt#upsert-metadata)。

下列範例示範如何定義及更新中繼資料，以建立目標 `IndexDatapoint`、指定 `update_mask`，並呼叫 `upsertDatapoints`。

### curl

```console
curl -H "Content-Type: application/json" -H "Authorization: Bearer `gcloud auth print-access-token`" https://${LOCATION}-aiplatform.googleapis.com/v1/projects/${PROJECT_ID}/locations/${LOCATION}/indexes/${INDEX_ID}:upsertDatapoints \
-d '{
datapoints:[
    {
        datapoint_id: "'${DATAPOINT_ID_1}'",
        feature_vector: [...],
        embedding_metadata:{"title": "updated title", "rating": 4.5, "tags": ["updated", "reviewed"]
    }, update_mask: "embedding_metadata"}'
```
