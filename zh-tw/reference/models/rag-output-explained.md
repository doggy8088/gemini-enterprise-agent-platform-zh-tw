---
title: "RAG 輸出說明"
original_title: "RAG output explained"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/rag-output-explained"
lastmod: "2026-11-20T00:25:16+00:00"
---

本頁說明 Gemini Enterprise Agent Platform 上 RAG Engine 輸出的各個欄位。

## `retrieveContexts`

本節說明 `retrieveContexts` API 中定義的每個欄位，並在範例程式碼中使用這些欄位。

### 欄位

| **欄位名稱** | **說明** |
|---|---|
| `source_uri` | 匯入 RAG 之前的原始來源檔案。如果檔案是從 Cloud Storage 或 Google Drive 匯入， `source_uri` 是原始檔案在 Cloud Storage 或 Drive 中的 URI。如果檔案是上傳的， `source_uri` 是檔案的顯示名稱。 |
| `source_display_name` | 檔案的顯示名稱。 |
| `text` | 與查詢相關的文字區塊。 |
| `score` | 查詢與文字區塊之間的相似度或距離。相似度或距離取決於 `vectorDB` 的選擇。對於 `ragManagedDB`，分數即為 `COSINE_DISTANCE`. |

### 範例輸出

此程式碼範例示範如何使用這些欄位來產生範例輸出。

```bash
contexts {
    source_uri: "gs://sample_folder/hello_world.txt"
    source_display_name: "hello_world.txt"
    text: "Hello World!"
    score: 0.60545359030757784
  }
```

## `generateContent`

`generateContent` API 中定義的大部分欄位，請參閱 [回應主體](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/inference.md.txt#response).

### 欄位

本節說明 `grounding_metadata` 部分的 `generateContent` API 中定義的每個欄位，並在範例程式碼中使用這些欄位。

| **欄位名稱** | **說明** |
|---|---|
| `text` | Gemini 產生的回應。 |
| `grounding_chunks` | RAG Engine 傳回的區塊。 |
| `retrieved_context` | 重複欄位，可包含零個或多個用於為所產生的內容提供接地的區塊。 |
| - `uri` | - `source_uri` 指定資料最初儲存的位置。 |
| - `title` | - `source_display_name` 是原始檔案的檔名或顯示名稱。 |
| - `text` | - 用於接地 Gemini 回應的文字區塊。 |
| `grounding_supports` | 產生內容與接地區塊之間的關係。這是重複欄位。每個 `grounding_supports` 欄位顯示所生成內容的某個文字片段與一或多個經 RAG 擷取的文字區塊之間的關係。 |
| `segment` | 產生文字的接地文字片段。 |
| - `start_index` | - 接地文字的第一個索引。如果 `start_index` 缺少時，則 `start_index` 為 `0`. |
| - `end_index` | - 接地文字的最後一個索引。 |
| - `text` | - 接地文字。 |
| `grounding_chunk_indices` | 用來接地文字片段的區塊。可能有多個區塊用於接地文字。索引從 `0`，代表其中的第一個區塊。 `grounding_chunks` 欄位。接地範圍為整個區塊。未指定區塊中用以接地回覆的部分。 |
| `confidence_scores` | 用來將文字接地至指定區塊的分數。可能最高分為 `1` 且分數越高，信心水準越高。每個分數分別對應每個 `grounding_chunk_indices`。只有信心分數至少為 `0.6` 會包含在輸出中。 |

### 範例輸出

此程式碼範例示範如何使用這些欄位來產生範例輸出。

```bash
candidates {
  content {
    role: "model"
    parts {
      text: "The rectangle is red and the background is white. The rectangle appears to be on some type of document editing software. \n"
    }
  }
  grounding_metadata {
    grounding_chunks {
      retrieved_context {
        uri: "a.txt"
        title: "a.txt"
        text: "Okay ,  I  see  a  red  rectangle  on  a  white  background .  It looks like it\'s on some sort of document editing software. It has those small squares and circles around it, indicating that it\'s a selected object ."
      }
    }
    grounding_chunks {
      retrieved_context {
        uri: "b.txt"
        title: "b.txt"
        text: "The  video  is  identical  to  the  last  time  I  described  it .  It shows a blue rectangle on a white background."
      }
    }
    grounding_chunks {
      retrieved_context {
        uri: "c.txt"
        title: "c.txt"
        text: "Okay ,  I  remember  the  rectangle  was  blue  in  the  past  session . Now it is red.\n The  red  rectangle  is  still  there .  It \' s  still  in  the same position on the white background, with the same handles around it. Nothing new is visible since last time.\n You \' re  welcome .  The  red  rectangle  is  still  the  only  thing visible."
      }
    }
    grounding_supports {
      segment {
        end_index: 49
        text: "The rectangle is red and the background is white."
      }
      grounding_chunk_indices: 2
      grounding_chunk_indices: 0
      confidence_scores: 0.958192229
      confidence_scores: 0.992316723
    }
    grounding_supports {
      segment {
        start_index: 50
        end_index: 120
        text: "The rectangle appears to be on some type of document editing software."
      }
      grounding_chunk_indices: 0
      confidence_scores: 0.98374176
    }
  }
}
```

## 後續步驟

- 如要進一步瞭解 API 參考文件中的 RAG 上下文，請參閱 [Context](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/retrieveContexts.md.txt).
- 如要進一步瞭解 RAG，請參閱 [RAG Engine 總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-overview.md.txt).