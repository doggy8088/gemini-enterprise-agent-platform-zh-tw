---
title: "使用嵌入模型"
original_title: "Use Embedding Models"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/use-embedding-models"
lastmod: "2026-11-20T00:25:09+00:00"
---

Gemini Enterprise Agent Platform 上的 RAG Engine 支援 [VPC-SC 安全控制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/security-controls.md.txt) 與
CMEK，但不支援資料駐留與 AXT 安全控制。

本頁說明嵌入模型的選擇，並向您展示如何使用
您的嵌入模型來建立 RAG 語料庫。您的
嵌入模型與 RAG 語料庫之間的關聯，在 RAG 語料庫的整個生命週期內保持固定。

## 嵌入簡介

嵌入是輸入的數值表示。您可以在
應用程式中使用嵌入來辨識複雜的含義與語意關係，並
處理與產生語言。

嵌入的運作方式是將文字、圖片與影片轉換為稱為 *vectors* 的浮點數陣列。兩個向量在嵌入
空間中越接近，其輸入的相似度就越高。

嵌入模型是語意擷取系統的重要組成部分。
擷取系統的效能取決於嵌入模型
對您資料中關係的對映品質。

## 嵌入模型的選擇

RAG Engine 實作了擷取增強生成
(RAG)，並提供您下列嵌入模型的選擇，可在
RAG 語料庫中使用：

| Embedding model type | Description |
|---|---|
| Gemini Enterprise Agent Platform text embedding models | 由發布者（例如 Google）訓練的模型。這些模型在大型文字資料集上訓練，為許多工作提供強大的基準。 |
| Fine-tuned Agent Platform text embedding models | Agent Platform 文字嵌入模型經過微調，具備專業知識或高度量身打造的效能。 |
| OSS embedding models | 第三方開放原始碼嵌入模型，提供僅英文與多語言兩種變體。 |

## 支援的嵌入模型

嵌入模型用於建立語料庫，並在回應生成期間用於搜尋與擷取。本節列出支援的嵌入模型。

| Model version | Description |
|---|---|
| `text-embedding-005` | 預設嵌入模型。建議與 RAG 語料庫搭配使用。 |
| `text-embedding-004` | `text-embedding-004` 直接透過嵌入 API 存取，不在 Model Garden 中提供。 |
| `text-multilingual-embedding-002` | 建議與 RAG 語料庫搭配使用。 |

### 開放原始碼嵌入模型

同時也支援下列開放嵌入模型。您可以在
[Model Garden](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-garden/explore-models.md.txt) 中找到它們。

- `e5-base-v2`
- `e5-large-v2`
- `e5-small-v2`
- `multilingual-e5-large`
- `multilingual-e5-small`

## 使用 Agent Platform 文字嵌入模型

Agent Platform 文字嵌入 API 支援多種嵌入
模型，可產生具有 768 個維度的 *dense embedding vector*。*Dense
embeddings* 儲存文字的含義，不同於往往直接將字詞對映為數字的 *sparse vectors*。在
生成式 AI 中使用稠密向量嵌入的好處是，您不必搜尋直接的字詞或語法比對，
而能更有效地搜尋與查詢含義相符的段落，即使
這些段落並未使用相同的語言。

如需支援模型的清單，請參閱 [Embeddings
models](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-versions#embeddings-models)。

### Gecko 模型

Gecko 模型提供僅英文與多語言版本。不同於
微調過的 Gecko 模型，發布者 Gecko 模型不需要部署，
因此是與 RAG Engine 搭配使用的首選模型組合。

若要辨識所使用的預設嵌入模型，或需要建議與 RAG 語料庫搭配使用的 Gecko 模型清單，請參閱 [支援的嵌入
模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/use-embedding-models#supported-embedding-models)。

### 當 Gecko 模型停止提供時

發布者 Gecko 模型可能會停止提供。若發生此情況，發布者
Gecko 模型將無法與 RAG Engine 搭配使用，即使是
在停止提供之前建立的 RAG 語料庫也不例外。當您的 Gecko 模型
停止提供時，您必須遷移 RAG 語料庫，也就是建立
新的 RAG 語料庫並重新匯入資料。另一種做法是使用微調過的
Gecko 模型或自行部署的 OSS 嵌入模型，這些在
模型停止提供後仍受支援。

### 使用發布者 Gecko 模型建立 RAG 語料庫

這些程式碼範例示範如何使用發布者 Gecko
模型建立 RAG 語料庫。

### curl

```bash
  ENDPOINT=us-central1-aiplatform.googleapis.com
  PROJECT_ID=YOUR_PROJECT_ID

  // Set this to your choice of publisher Gecko model. Note that the full resource name of the publisher model is required.
  // Example: projects/${PROJECT_ID}/locations/us-central1/publishers/google/models/text-embedding-004
  ENDPOINT_NAME=YOUR_ENDPOINT_NAME

  // Set a display name for your corpus.
  // For example, "my test corpus"
  CORPUS_DISPLAY_NAME=YOUR_CORPUS_DISPLAY_NAME

  // CreateRagCorpus
  // Input: ENDPOINT, PROJECT_ID, ENDPOINT_NAME, CORPUS_DISPLAY_NAME
  curl -X POST \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  https://${ENDPOINT}/v1beta1/projects/${PROJECT_ID}/locations/us-central1/ragCorpora \
  -d '{
        "display_name" : '\""${CORPUS_DISPLAY_NAME}"\"',
        "rag_embedding_model_config" : {
              "vertex_prediction_endpoint": {
                    "endpoint": '\""${ENDPOINT_NAME}"\"'
              }
        }
  }'
```

### Agent Platform SDK for Python

```python
  import vertexai
  from vertexai import rag

  # Set Project
  PROJECT_ID = "YOUR_PROJECT_ID"
  vertexai.init(project=${PROJECT_ID}, location="us-central1")

  # Configure a Google first-party embedding model
  embedding_model_config = rag.RagEmbeddingModelConfig(
        publisher_model="publishers/google/models/text-embedding-004"
  )

  # Name your corpus
  DISPLAY_NAME = "YOUR_CORPUS_DISPLAY_NAME"

  rag_corpus = rag.create_corpus(
        display_name=DISPLAY_NAME, rag_embedding_model_config=embedding_model_config
  )
```

## 使用微調過的 Agent Platform 文字嵌入模型

雖然基礎發布者模型在大型文字資料集上訓練，
並為許多工作提供強大的基準，但有些情境下，您
可能需要模型具備專業知識或高度量身打造的
效能。在這類情況下，模型調校可讓您使用相關資料微調模型的
表示。這種做法的另一項好處是，當模型經過微調後，產生的映像由您擁有，
且不受 Gecko 模型淘汰的影響。所有微調過的 Gecko 嵌入模型
產生的嵌入都具有 768 維向量。如需進一步瞭解這些
模型，請參閱 [取得文字
嵌入](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/get-text-embeddings)。

如需調校嵌入模型的更多資訊，請參閱
[調校文字嵌入](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/embeddings.md.txt)。

這些程式碼範例示範如何使用您已部署的、
微調過的 Gecko 模型建立 RAG 語料庫。

### curl

```console
  ENDPOINT=us-central1-aiplatform.googleapis.com
  PROJECT_ID=YOUR_PROJECT_ID

  // Your Agent Platform endpoint resource with the deployed fine-tuned Gecko model
  // Example: projects/${PROJECT_ID}/locations/${LOCATION}/endpoints/${ENDPOINT_ID}
  ENDPOINT_NAME=YOUR_ENDPOINT_NAME

  // Set a display name for your corpus.
  // For example, "my test corpus"
  CORPUS_DISPLAY_NAME=YOUR_CORPUS_DISPLAY_NAME

  // CreateRagCorpus
  // Input: ENDPOINT, PROJECT_ID, ENDPOINT_NAME, CORPUS_DISPLAY_NAME
  curl -X POST \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  https://${ENDPOINT}/v1beta1/projects/${PROJECT_ID}/locations/us-central1/ragCorpora \
  -d '{
        "display_name" : '\""${CORPUS_DISPLAY_NAME}"\"',
        "rag_embedding_model_config" : {
                "vertex_prediction_endpoint": {
                      "endpoint": '\""${ENDPOINT_NAME}"\"'
                }
        }
    }'
```

### Agent Platform SDK for Python

```python
  import vertexai
  from vertexai import rag

  # Set Project
  PROJECT_ID = "YOUR_PROJECT_ID"
  vertexai.init(project=${PROJECT_ID}, location="us-central1")

  # Your Vertex Endpoint resource with the deployed fine-tuned Gecko model
  ENDPOINT_ID = "YOUR_MODEL_ENDPOINT_ID"
  MODEL_ENDPOINT = "projects/${PROJECT_ID}/locations/us-central1/endpoints/${ENDPOINT_ID}"

  embedding_model_config = rag.RagEmbeddingModelConfig(
      endpoint=${MODEL_ENDPOINT},
  )

  # Name your corpus
  DISPLAY_NAME = "YOUR_CORPUS_DISPLAY_NAME"

  rag_corpus = rag.create_corpus(
      display_name=${DISPLAY_NAME}, rag_embedding_model_config=embedding_model_config
  )
```

## 使用 OSS 嵌入模型

RAG Engine 支援第三方開放原始碼嵌入
模型，提供僅英文與多語言變體。下表列出支援的
E5 模型。

| Model version | Base model | Parameters | embedding dimension | English only |
|---|---|---|---|---|
| `e5-base-v2` | `MiniLM` | 109M | 768 | ✔ |
| `e5-large-v2` | `MiniLM` | 335M | 1,024 | ✔ |
| `e5-small-v2` | `MiniLM` | 33M | 384 | ✔ |
| `multilingual-e5-large` | `xlm-roberta-large` | 560M | 1,024 | ✗ |
| `multilingual-e5-small` | `microsoft/Multilingual-MiniLM-L12-H384` | 118M | 384 | ✗ |

若要將 E5 模型與 RAG Engine 搭配使用，E5 模型
必須從 Model Garden 部署。若要部署您的 E5 模型，請參閱 Google Cloud 主控台中的 [E5
Text
Embedding](https://console.cloud.google.com/agent-platform/publishers/intfloat/model-garden/e5)。

這些程式碼範例示範如何使用您已部署的 E5
模型建立 RAG 語料庫。

### curl

```bash
  ENDPOINT=us-central1-aiplatform.googleapis.com
  PROJECT_ID=YOUR_PROJECT_ID

  // Your Vertex Endpoint resource with the deployed E5 model
  // Example: projects/${PROJECT_ID}/locations/${LOCATION}/endpoints/${ENDPOINT_ID}
  ENDPOINT_NAME=YOUR_ENDPOINT_NAME

  // Set a display name for your corpus.
  // For example, "my test corpus"
  CORPUS_DISPLAY_NAME=YOUR_CORPUS_DISPLAY_NAME

  // CreateRagCorpus
  // Input: ENDPOINT, PROJECT_ID, ENDPOINT_NAME, CORPUS_DISPLAY_NAME
  curl -X POST \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  https://${ENDPOINT}/v1beta1/projects/${PROJECT_ID}/locations/us-central1/ragCorpora \
  -d '{
        "display_name" : '\""${CORPUS_DISPLAY_NAME</var>}"\"',
        "rag_embedding_model_config" : {
                "vertex_prediction_endpoint": {
                      "endpoint": '\""${ENDPOINT_NAME}"\"'
                }
        }
    }'
```

### Agent Platform SDK for Python

      import vertexai
      from vertexai import rag

      # Set Project
      PROJECT_ID = "YOUR_PROJECT_ID"
      vertexai.init(project=PROJECT_ID, location="us-central1")

      # Your Vertex Endpoint resource with the deployed E5 model
      ENDPOINT_ID = "YOUR_MODEL_ENDPOINT_ID"
      MODEL_ENDPOINT = "projects/{PROJECT_ID}/locations/us-central1/endpoints/{ENDPOINT_ID}"

      embedding_model_config = rag.RagEmbeddingModelConfig(
          endpoint=MODEL_ENDPOINT,
      )

      # Name your corpus
      DISPLAY_NAME = "YOUR_CORPUS_DISPLAY_NAME"

      rag_corpus = rag.create_corpus(
          display_name=DISPLAY_NAME, rag_embedding_model_config=embedding_model_config
      )

## 後續步驟

- [RAG Engine 的文件類型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/supported-documents)
