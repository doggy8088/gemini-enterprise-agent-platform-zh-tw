---
title: "自動產生嵌入"
original_title: "Autogenerating embeddings"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/embeddings/autogenerating-embeddings"
lastmod: "2026-11-20T00:25:30+00:00"
---

您可以使用 Agent Retrieval（原 Vector Search 2.0）為您的 [Collections](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/collections/collections.md.txt) 自動產生嵌入。這讓您能建立新的嵌入並立即部署，簡化從原始資料到上線生產規模搜尋引擎的路徑。

## 支援的 Gemini Enterprise 嵌入模型

> [!NOTE]
> **Note:** 嵌入模型的支援受 Gemini Enterprise 版本管理與生命週期規範約束。詳情（包括淘汰日期）請參閱[模型版本與生命週期](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-versions.md.txt)。

Agent Retrieval（原 Vector Search 2.0）支援下列嵌入模型：

- Gemini --- 為文字嵌入（僅英文與多語言）提供最先進的效能。

- Text --- 專精於（僅英文與多語言）及原始碼資料。

> [!NOTE]
> **Note:** 多模態嵌入（`multimodalembedding@001`）的支援即將推出。

下表提供每個支援模型的詳細資訊。

| 模型 | 說明 | 最大輸出維度 | 最大序列長度（tokens） | 支援的模態與文字語言 | 其他限制 |
|---|---|---|---|---|---|
| `gemini-embedding-001` | 在英文、多語言與程式碼任務上皆有最先進的效能。它整合了先前專門化的模型，如 `text-embedding-005` 與 `text-multilingual-embedding-002`，並在各自領域達到更佳效能。 | 3072 | 2048 | [支援的文字語言](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/text-embeddings-api.md.txt#supported_text_languages) | [嵌入限制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/quotas.md.txt#text-embedding-limits) |
| `gemini-embedding-2-preview` | 這是 Google 的次世代多模態嵌入模型。它建構於最新的 Gemini 模型架構之上，這個「全模態嵌入模型」將文字、圖片、影片與 PDF 資料對映到單一、統一的嵌入空間。 | 3072 | 8192 | 交錯的文字、圖片、影片與 PDF | [API 限制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/get-multimodal-embeddings.md.txt#api-limits) |
| `gemini-embedding-2` | 這是 Google 的次世代多模態嵌入模型。它建構於最新的 Gemini 模型架構之上，這個「全模態嵌入模型」將文字、圖片、影片與 PDF 資料對映到單一、統一的嵌入空間。 | 3072 | 8192 | 交錯的文字、圖片、影片與 PDF | [API 限制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/get-multimodal-embeddings.md.txt#api-limits) |
| `text-embedding-004` | 專精於英文與程式碼任務。 | 768 | 2048 | 英文 | [API 限制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/get-text-embeddings.md.txt#api_limits) |
| `text-embedding-005` | 專精於英文與程式碼任務。 | 768 | 2048 | 英文 | [API 限制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/get-text-embeddings.md.txt#api_limits) |
| `text-multilingual-embedding-002` | 專精於多語言任務。 | 768 | 2048 | [支援的文字語言](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/text-embeddings-api.md.txt#supported_text_languages) | [API 限制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/get-text-embeddings.md.txt#api_limits) |

> [!NOTE]
> **Note:** 如需 `gemini-embedding-001` 的技術詳細資訊，請前往 [Gemini Embedding: Generalizable Embeddings from Gemini](https://deepmind.google/research/publications/157741/)。

## 建立具有自動產生嵌入的 Collection

建立 Collection 時，請在 `vertex_embedding_config` 的 `model_id` 欄位中指定嵌入模型。每當建立的 [Data Object](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/data-objects/data-objects.md.txt) 未定義 `genre_embedding` 資料時，就會使用這個模型。

下列程式碼示範如何在自動產生嵌入時指定要使用的嵌入模型。

```python
request = vectorsearch.CreateCollectionRequest(
   parent=f"projects/{PROJECT_ID}/locations/{LOCATION}",
   collection_id=collection_id,
   collection={
       "data_schema": {
           "type": "object",
           "properties": {
               "year": {"type": "number"},
               "genre": {"type": "string"},
               "director": {"type": "string"},
               "title": {"type": "string"},
           },
       },
       "vector_schema": {
           "plot_embedding": {"dense_vector": {"dimensions": 3} },
           "soundtrack_embedding": {"dense_vector": {"dimensions": 5} },
           "genre_embedding": {
               "dense_vector": {
                   "dimensions": 4,
                   "vertex_embedding_config": {
                       # If a data object is created without a supplied value for genre_embedding, it will be
                       # auto-generated based on this config.
                       "model_id": "text-embedding-004",
                       "text_template": ("Movie: {title} Genre: {genre} Year: {year}"),
                       "task_type": "RETRIEVAL_DOCUMENT",
                   },
               }
           },
           "sparse_embedding": {"sparse_vector": { } },
       },
   },
)
operation = vector_search_service_client.create_collection(request=request)
operation.result()
```

在範例程式碼中，新建立的 Collection 將 `model_id` 欄位設為 `text-embedding-004`。可為 `model_id` 指定哪些嵌入模型，請參閱[支援的 Gemini Enterprise 嵌入模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/embeddings/autogenerating-embeddings.md.txt#supported-models)。

## 配額

自動產生的嵌入仰賴底層 Gemini Enterprise 嵌入模型的客戶配額，主要受以下兩項主要配額限制：

- 每分鐘每區域每 base_model 的嵌入內容輸入 tokens。

- 每分鐘每區域每 base_model 的線上預測請求（依 base model 計）。

在建立 Data Object 或執行匯入工作之前，請確認您有足夠的配額。

如需如何要求提高配額的資訊，請參閱[使用主控台管理配額](https://docs.cloud.google.com/docs/quotas/view-manage.md.txt#viewing_your_quota_console)。

## 另請參閱

- [Collections](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/collections/collections.md.txt)
- [Indexes](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/indexes/indexes.md.txt)
- [Data Objects](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/data-objects/data-objects.md.txt)
