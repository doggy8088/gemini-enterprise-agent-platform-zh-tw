---
title: "在 Live API 中使用 RAG"
original_title: "Use RAG in Live API"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/use-rag-in-live-api"
lastmod: "2026-12-04T00:47:26+00:00"
---

> [!WARNING]
> **Experimental**
>
> Some of the RAG features are Experimental offerings, subject to the "Pre-GA Offerings Terms"
> of the [Google Cloud Service Specific
> Terms](https://cloud.google.com/terms/service-terms). Pre-GA products and features are available "as-is" and may have limited support, and
> changes to Pre-GA products and features may not be compatible with other Pre-GA versions. For
> more information, see the [launch stage descriptions](https://cloud.google.com/products#product-launch-stages).
>
Gemini Enterprise Agent Platform 上的 RAG Engine 支援 [VPC-SC 安全控制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/security-controls.md.txt) 與 CMEK。不支援資料落地（data residency）與 AXT 安全控制。

檢索增強生成（RAG）是一種用來擷取並提供相關資訊給 LLM、以產生可驗證回應的技術。這些資訊可以包括最新資訊、主題與上下文，或真實依據（ground truth）。

本頁說明如何搭配 [Gemini Live API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api.md.txt) 使用 RAG Engine，讓您能從 RAG 語料庫指定並擷取資訊。

## 必要條件

使用 RAG Engine 搭配 Gemini Live API 之前，必須先完成下列必要條件：

1. 在 Agent Platform 中啟用 RAG API。

2. [建立 RAG 語料庫範例](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora/create)。

3. 如要將檔案上傳至 RAG 語料庫，請參閱[匯入 RAG 檔案範例 API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora.ragFiles/import)。

## 設定

您可以將 RAG Engine 指定為工具，搭配 Gemini Live API 使用。下列程式碼範例示範如何將 RAG Engine 指定為工具：

請替換下列變數：

- **<var translate="no">YOUR_PROJECT_ID</var>**：您的 Google Cloud 專案 ID。
- **<var translate="no">YOUR_CORPUS_ID</var>**：您的語料庫 ID。
- **<var translate="no">YOUR_LOCATION</var>**：處理請求的區域。

```python
PROJECT_ID = "YOUR_PROJECT_ID"
RAG_CORPUS_ID = "YOUR_CORPUS_ID"
LOCATION = "YOUR_LOCATION"

TOOLS = {
  "retrieval": {
    "vertex_rag_store": {
      "rag_resources": [
        {
          "rag_corpus": f"projects/{PROJECT_ID}/locations/{LOCATION}/ragCorpora/{RAG_CORPUS_ID}"
        }
      ]
    }
  }
}
```

## 使用 WebSocket 進行即時通訊

若要啟用用戶端與伺服器之間的即時通訊，您必須使用 WebSocket。下列程式碼範例示範如何透過 WebSocket 連線，使用 Python API 與 Python SDK。由於對話型 Gemini Live API 模型在 `response_modalities` 中不支援 `TEXT`，每個範例都會請求 `AUDIO` 回應，並從[輸出音訊轉錄](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/start-manage-session.md.txt#enable-audio-transcription)讀取回應文字。

請將 `MODEL_ID` 替換為對話型 Gemini Live API 模型 ID（`gemini-3.8-live` 或 `gemini-live-2.5-flash-native-audio`）。如需 Gemini Live API 模型的清單，請參閱[支援的模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api#supported-models)。

### Python API

```python
CONFIG = {
    "response_modalities": ["AUDIO"],
    "speech_config": {"language_code": "en-US"},
}
headers = {
  "Content-Type": "application/json",
  "Authorization": f"Bearer {bearer_token[0]}",
}
HOST = f"{LOCATION}-aiplatform.googleapis.com"
SERVICE_URL = f"wss://{HOST}/ws/google.cloud.aiplatform.v1beta1.LlmBidiService/BidiGenerateContent"
MODEL_ID = "MODEL_ID"
MODEL = f"projects/{PROJECT_ID}/locations/{LOCATION}/publishers/google/models/{MODEL_ID}"

# Connect to the server
async with connect(SERVICE_URL, additional_headers=headers) as ws:
  # Setup the session
  await ws.send(
json.dumps(
          {
              "setup": {
                  "model": MODEL,
                  "generation_config": CONFIG,
                  "output_audio_transcription": {},
                  # Setup RAG as a retrieval tool
                  "tools": [TOOLS],
              }
          }
      )
  )

  # Receive setup response
  raw_response = await ws.recv(decode=False)
  setup_response = json.loads(raw_response.decode("ascii"))

  # Send text message
  text_input = "What are popular LLMs?"
  display(Markdown(f"**Input:** {text_input}"))

  msg = {
      "client_content": {
          "turns": [{"role": "user", "parts": [{"text": text_input}]}],
          "turn_complete": True,
      }
  }

  await ws.send(json.dumps(msg))

  responses = []

  # Receive chunks of server response
  async for raw_response in ws:
      response = json.loads(raw_response.decode())
      server_content = response.pop("serverContent", None)
      if server_content is None:
          continue

      output_transcription = server_content.pop("outputTranscription", None)
      if output_transcription and output_transcription.get("text"):
          display(
              Markdown(f"**outputTranscription >** {output_transcription}")
          )
          responses.append(output_transcription["text"])

      # End of turn
      turn_complete = server_content.pop("turnComplete", None)
      if turn_complete:
          grounding_metadata = server_content.pop("groundingMetadata", None)
          if grounding_metadata is not None:
            grounding_chunks = grounding_metadata.pop("groundingChunks", None)
            if grounding_chunks is not None:
              for chunk in grounding_chunks:
                display(Markdown(f"**grounding_chunk >** {chunk}"))
          break

  # Print the server response
  display(Markdown(f"**Response >** {''.join(responses)}"))
```

### Python SDK

如需瞭解如何安裝生成式 AI SDK，請參閱[安裝程式庫](https://ai.google.dev/gemini-api/docs/libraries#install)：

```python
from google import genai
from google.genai import types
from google.genai.types import (Content, LiveConnectConfig, HttpOptions, Modality, Part,)
from IPython import display

MODEL = "MODEL_ID"

client = genai.Client(
  vertexai=True,
  project=PROJECT_ID,
  location=LOCATION
)

async with client.aio.live.connect(
  model=MODEL,
  config=LiveConnectConfig(
      response_modalities=[Modality.AUDIO],
      output_audio_transcription=types.AudioTranscriptionConfig(),
      tools=[TOOLS],
  ),
) as session:
  text_input = "\'What are core LLM techniques?\'"
  print("> ", text_input, "\n")
  await session.send_client_content(
      turns=Content(role="user", parts=[Part(text=text_input)])
  )

  async for message in session.receive():
      if (
          message.server_content
          and message.server_content.output_transcription
          and message.server_content.output_transcription.text
      ):
          transcript = message.server_content.output_transcription.text
          display.display(display.Markdown(transcript))
          continue
```

## 將 RAG Engine 用作上下文儲存庫

您可以將 RAG Engine 用作 Gemini Live API 的上下文儲存庫，儲存工作階段上下文，以形成並擷取與您的對話相關的過往上下文，豐富目前上下文供模型產生內容。您也可以利用此功能，在不同的 Gemini Live API 工作階段之間共用上下文。

RAG Engine 支援儲存及索引下列形式的工作階段上下文資料：

- 文字
- 音訊語音

### 建立 MemoryCorpus 類型的語料庫

如要儲存及索引工作階段上下文中的對話文字，您必須建立 `MemoryCorpus` 類型的 RAG 語料庫。您也必須在記憶語料庫設定中指定一個 LLM 解析器，用來解析從 Gemini Live API 儲存的工作階段上下文，以建立供索引用的記憶。

下列程式碼範例示範如何建立語料庫。不過，請先將變數替換為實際值。

```python
# Currently supports Google first-party embedding models
EMBEDDING_MODEL = YOUR_EMBEDDING_MODEL  # Such as "publishers/google/models/text-embedding-005"
MEMORY_CORPUS_DISPLAY_NAME = YOUR_MEMORY_CORPUS_DISPLAY_NAME
LLM_PARSER_MODEL_NAME = YOUR_LLM_PARSER_MODEL_NAME  # Such as "projects/{project_id}/locations/{location}/publishers/google/models/gemini-3.8-flash"

memory_corpus = rag.create_corpus(
   display_name=MEMORY_CORPUS_DISPLAY_NAME,
   corpus_type_config=rag.RagCorpusTypeConfig(
       corpus_type_config=rag.MemoryCorpus(
           llm_parser=rag.LlmParserConfig(
               model_name=LLM_PARSER_MODEL_NAME,
           )
       )
   ),
   backend_config=rag.RagVectorDbConfig(
       rag_embedding_model_config=rag.RagEmbeddingModelConfig(
           vertex_prediction_endpoint=rag.VertexPredictionEndpoint(
               publisher_model=EMBEDDING_MODEL
           )
       )
   ),
)
```

### 指定記憶語料庫以儲存上下文

搭配 Gemini Live API 使用記憶語料庫時，您必須將記憶語料庫指定為擷取工具，然後將 `store_context` 設為 `true`，讓 Gemini Live API 能儲存工作階段上下文。

下列程式碼範例示範如何指定記憶語料庫以儲存上下文、請求 `AUDIO` 回應，並從[輸出音訊轉錄](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/start-manage-session.md.txt#enable-audio-transcription)讀取回應文字。使用 `store_context=True` 儲存工作階段上下文時，支援 `gemini-live-2.5-flash-native-audio`（不支援 `gemini-3.8-live`）。執行範例之前，請先將預留位置變數替換為實際值。

```python
from google import genai
from google.genai import types
from google.genai.types import (Content, LiveConnectConfig, HttpOptions, Modality, Part)
from IPython import display

PROJECT_ID = "YOUR_PROJECT_ID"
LOCATION = "YOUR_LOCATION"
TEXT_INPUT = "YOUR_TEXT_INPUT"
MODEL_ID = "gemini-live-2.5-flash-native-audio"
MODEL_NAME = f"projects/{PROJECT_ID}/locations/{LOCATION}/publishers/google/models/{MODEL_ID}"

client = genai.Client(
   vertexai=True,
   project=PROJECT_ID,
   location=LOCATION,
)

memory_store=types.VertexRagStore(
   rag_resources=[
       types.VertexRagStoreRagResource(
           rag_corpus=memory_corpus.name
       )
   ],
   store_context=True
)

async with client.aio.live.connect(
   model=MODEL_NAME,
   config=LiveConnectConfig(
       response_modalities=[Modality.AUDIO],
       output_audio_transcription=types.AudioTranscriptionConfig(),
       tools=[
           types.Tool(
               retrieval=types.Retrieval(vertex_rag_store=memory_store)
           )
       ],
   ),
) as session:
   text_input=TEXT_INPUT
   await session.send_client_content(
       turns=Content(role="user", parts=[Part(text=text_input)])
   )

   async for message in session.receive():
       if (
           message.server_content
           and message.server_content.output_transcription
           and message.server_content.output_transcription.text
       ):
           transcript = message.server_content.output_transcription.text
           display.display(display.Markdown(transcript))
           continue
```

## 後續步驟

- 如需進一步瞭解 Gemini Enterprise Agent Platform 上的 RAG Engine，請參閱 [RAG Engine 總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-overview.md.txt)。

- 如需進一步瞭解 RAG API，請參閱 [RAG Engine API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.ragCorpora)。

- 如要管理 RAG 語料庫，請參閱[語料庫管理](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/manage-your-rag-corpus#corpus-management)。

- 如要管理 RAG 檔案，請參閱[檔案管理](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/manage-your-rag-corpus#file-management)。

- 如需瞭解如何使用 Vertex AI SDK 執行 Gemini Enterprise Agent Platform 上的 RAG Engine 工作，請參閱 [Python 版 RAG 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-quickstart)。
