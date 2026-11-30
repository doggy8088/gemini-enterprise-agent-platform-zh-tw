---
title: "建立 LlamaIndex 代理程式"
original_title: "Create a LlamaIndex agent"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-a-llamaindex-agent"
lastmod: "2026-11-20T00:25:16+00:00"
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

Agent Runtime 讓您使用 LlamaIndex
Query Pipelines 範本開發及部署代理程式。透過 `Agent Platform SDK` 中的 `LlamaIndexQueryPipelineAgent` 類別，您可以建立專為檢索增強生成（Retrieval-Augmented
Generation，RAG）設計的代理程式。

本文件說明如何開發 LlamaIndex Query Pipeline 代理程式，
包括定義模型、設定擷取器，以及綜整
回應。

如需管理已部署代理程式的更多資訊，請參閱
[管理已部署的代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/manage-deployed-agents.md.txt)。

## 開始之前

請依照[設定您的環境](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/setup.md.txt) 中的步驟，確認您的環境已設定完成。

## 定義及設定模型

為您的 LlamaIndex Query Pipeline 代理程式定義及設定要使用的模型：

1. 指定您要使用的模型：

   ```python
   model = "gemini-3.5-flash"
   ```
2. 選用：指定[模型參數](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/image-understanding.md.txt#set_model_parameters)：

   ```python
   model_kwargs = {
       # vertexai_config (dict): By providing the region and project_id parameters,
       # you can enable model usage through Agent Platform.
       "vertexai_config": {
           "project": "PROJECT_ID",
           "location": "LOCATION"
       },
       # temperature (float): The sampling temperature controls the degree of
       # randomness in token selection.
       "temperature": 0.28,
       # context_window (int): The context window of the model.
       # If not provided, the default context window is 200000.
       "context_window": 200000,
       # max_tokens (int): Token limit determines the maximum
       # amount of text output from one prompt. If not provided,
       # the default max_tokens is 256.
       "max_tokens": 256,
   }
   ```
3. 使用下列模型設定建立 [`LlamaIndexQueryPipelineAgent`](https://docs.cloud.google.com/python/docs/reference/vertexai/latest/vertexai.preview.reasoning_engines.LlamaIndexQueryPipelineAgent.md.txt)：

   ```python
   from vertexai.preview import reasoning_engines

   agent = reasoning_engines.LlamaIndexQueryPipelineAgent(
       model=model,                # Required.
       model_kwargs=model_kwargs,  # Optional.
   )
   ```
4. 如果您是在互動式環境中執行（例如終端機或 Colab 筆記本），您可以查詢該代理程式：

   ```python
   response = agent.query(input="What is Paul Graham's life in college?")

   print(response)
   ```

   您應該會收到類似下列的回應：

   ```python
   {'message': {'role': 'assistant',
     'additional_kwargs': {},
     'blocks': [{'block_type': 'text',
       'text': "Unfortunately, there's not a lot of publicly available information about Paul Graham's personal life in college. ..."}]},
     'raw': {'content': {'parts': [{'video_metadata': None,
         'thought': None,
         'code_execution_result': None,
         'executable_code': None,
         'file_data': None,
         'function_call': None,
         'function_response': None,
         'inline_data': None,
         'text': "Unfortunately, there's not a lot of publicly available information about Paul Graham's personal life in college. ..."}],
       'role': 'model'},
       'citation_metadata': None,
       'finish_message': None,
       'token_count': None,
       'avg_logprobs': -0.1468650027438327,
       'finish_reason': 'STOP',
       'grounding_metadata': None,
       'index': None,
       'logprobs_result': None,
       'safety_ratings': [{'blocked': None,
         'category': 'HARM_CATEGORY_HATE_SPEECH',
         'probability': 'NEGLIGIBLE',
         'probability_score': 0.022949219,
         'severity': 'HARM_SEVERITY_NEGLIGIBLE',
         'severity_score': 0.014038086},
       {'blocked': None,
         'category': 'HARM_CATEGORY_DANGEROUS_CONTENT',
         'probability': 'NEGLIGIBLE',
         'probability_score': 0.056640625,
         'severity': 'HARM_SEVERITY_NEGLIGIBLE',
         'severity_score': 0.029296875},
       {'blocked': None,
         'category': 'HARM_CATEGORY_HARASSMENT',
         'probability': 'NEGLIGIBLE',
         'probability_score': 0.071777344,
         'severity': 'HARM_SEVERITY_NEGLIGIBLE',
         'severity_score': 0.024047852},
       {'blocked': None,
         'category': 'HARM_CATEGORY_SEXUALLY_EXPLICIT',
         'probability': 'NEGLIGIBLE',
         'probability_score': 0.103515625,
         'severity': 'HARM_SEVERITY_NEGLIGIBLE',
         'severity_score': 0.05102539}],
       'usage_metadata': {'cached_content_token_count': None,
       'candidates_token_count': 222,
       'prompt_token_count': 10,
       'total_token_count': 232}},
     'delta': None,
     'logprobs': None,
     'additional_kwargs': {}}
   ```

> [!NOTE]
> **注意：** `text` 欄位中的回應表明，在沒有相關資訊的情況下，代理程式無法回答關於 Paul Graham 大學生涯的問題。如要協助代理程式提供資訊更充分的答案，您可以為代理程式配備[擷取器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-a-llamaindex-agent.md.txt#define-retriever)。

### 選用：自訂您的模型

[`LlamaIndexQueryPipelineAgent`](https://docs.cloud.google.com/python/docs/reference/vertexai/latest/vertexai.preview.reasoning_engines.LlamaIndexQueryPipelineAgent.md.txt)
範本依預設使用 [`Google
GenAI`](https://docs.llamaindex.ai/en/stable/examples/llm/google_genai/)，以提供 Google Cloud 中所有基礎模型的存取能力。
如要使用無法透過 `Google GenAI` 取得的模型，請如下定義
`model_builder=`：

```python
from typing import Optional

def model_builder(
    *,
    model_name: str,                      # Required. The name of the model
    model_kwargs: Optional[dict] = None,  # Optional. The model keyword arguments.
    **kwargs,                             # Optional. The remaining keyword arguments to be ignored.
):
```

如需 `LlamaIndexQueryPipeline` 支援的聊天模型及其功能清單，請參閱 [Available LLM
integrations](https://docs.llamaindex.ai/en/stable/module_guides/models/llms/modules/)。
每個聊天模型對 `model=` 與
`model_kwargs=` 都使用各自的一組支援值。

### Google GenAI

當您[設定您的環境](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-a-llamaindex-agent.md.txt#before-you-begin) 時，Google GenAI 會依預設安裝，且當您省略 `model_builder` 時，它會自動用於 [`LlamaIndexQueryPipelineAgent`](https://docs.cloud.google.com/python/docs/reference/vertexai/latest/vertexai.preview.reasoning_engines.LlamaIndexQueryPipelineAgent.md.txt)。

```python
from vertexai.preview import reasoning_engines

agent = reasoning_engines.LlamaIndexQueryPipelineAgent(
    model=model,                # Required.
    model_kwargs=model_kwargs,  # Optional.
)
```

### Anthropic

1. 依照 [Anthropic 文件](https://docs.llamaindex.ai/en/stable/examples/llm/anthropic/) 設定帳戶並安裝 `llama-index-llms-anthropic` 套件。

2. 定義 `model_builder` 以傳回 `Anthropic` 模型：

   ```python
   def model_builder(*, model_name: str, model_kwargs = None, **kwargs):
       from llama_index.llms.anthropic import Anthropic

       return Anthropic(model=model_name, **model_kwargs)
   ```
3. 在 [`LlamaIndexQueryPipelineAgent`](https://docs.cloud.google.com/python/docs/reference/vertexai/latest/vertexai.preview.reasoning_engines.LlamaIndexQueryPipelineAgent.md.txt) 中使用 Anthropic 模型：

   ```python
   from vertexai.preview import reasoning_engines

   agent = reasoning_engines.LlamaIndexQueryPipelineAgent(
       model="claude-3-opus-20240229",           # Required.
       model_builder=model_builder,              # Required.
       model_kwargs={
           "api_key": "ANTHROPIC_API_KEY",    # Required.
           "temperature": 0.28,                  # Optional.
       },
   )
   ```

### OpenAILike

您可以搭配 Gemini 的 `ChatCompletions` API 使用 `OpenAILike`。

1. 依照 [`OpenAILike`
   文件](https://docs.llamaindex.ai/en/stable/api_reference/llms/openai_like/)
   安裝套件：

   ```bash
   pip install llama-index-llms-openai-like
   ```
2. 定義傳回 `OpenAILike` 模型的 `model_builder`：

   ```python
   def model_builder(
       *,
       model_name: str,
       model_kwargs = None,
       project: str,   # Specified via vertexai.init
       location: str,  # Specified via vertexai.init
       **kwargs,
   ):
       import google.auth
       from llama_index.llms.openai_like import OpenAILike

       # Note: the credential lives for 1 hour by default.
       # After expiration, it must be refreshed.
       creds, _ = google.auth.default(scopes=["https://www.googleapis.com/auth/cloud-platform"])
       auth_req = google.auth.transport.requests.Request()
       creds.refresh(auth_req)

       if model_kwargs is None:
           model_kwargs = {}

       endpoint = f"https://{location}-aiplatform.googleapis.com"
       api_base = f'{endpoint}/v1beta1/projects/{project}/locations/{location}/endpoints/openapi'

       return OpenAILike(
           model=model_name,
           api_base=api_base,
           api_key=creds.token,
           **model_kwargs,
       )
   ```
3. 在 [`LlamaIndexQueryPipelineAgent`](https://docs.cloud.google.com/python/docs/reference/vertexai/latest/vertexai.preview.reasoning_engines.LlamaIndexQueryPipelineAgent.md.txt) 中使用該模型：

   ```python
   from vertexai.preview import reasoning_engines

   agent = reasoning_engines.LlamaIndexQueryPipelineAgent(
       model="google/gemini-3.5-flash",  # Or "meta/llama3-405b-instruct-maas"
       model_builder=model_builder,        # Required.
       model_kwargs={
           "temperature": 0,               # Optional.
           "max_retries": 2,               # Optional.
       },
   )
   ```

## 定義及使用擷取器

定義模型後，請定義模型用於推理的擷取器。
[擷取器](https://docs.llamaindex.ai/en/stable/module_guides/querying/retriever/)
可以建構在
[索引](https://docs.llamaindex.ai/en/stable/module_guides/indexing/) 之上，但也可以
[完整地](https://docs.llamaindex.ai/en/stable/module_guides/querying/retriever/retrievers/#comprehensive-retriever-guides)定義。
您應該在本地測試您的擷取器。

1. 定義一個傳回相關文件與相似度分數的擷取器：

   ```python
   def retriever_builder(model, retriever_kwargs=None):
       import os
       import requests
       from llama_index.core import (
           StorageContext,
           VectorStoreIndex,
           load_index_from_storage,
       )
       from llama_index.core import SimpleDirectoryReader
       from llama_index.embeddings.vertex import VertexTextEmbedding
       import google.auth

       credentials, _ = google.auth.default()
       embed_model = VertexTextEmbedding(
           model_name="text-embedding-005", project="PROJECT_ID", credentials=credentials
       )

       data_dir = "data/paul_graham"
       essay_file = os.path.join(data_dir, "paul_graham_essay.txt")
       storage_dir = "storage"

       # --- Simple Download (if needed) ---
       if not os.path.exists(essay_file):
           os.makedirs(data_dir, exist_ok=True)  # Make sure the directory exists
           essay_url = "https://raw.githubusercontent.com/run-llama/llama_index/main/docs/docs/examples/data/paul_graham/paul_graham_essay.txt"
           try:
               response = requests.get(essay_url)
               response.raise_for_status()  # Check for download errors
               with open(essay_file, "wb") as f:
                   f.write(response.content)
               print("Essay downloaded.")
           except requests.exceptions.RequestException as e:
               print(f"Download failed: {e}")

       # --- Build/Load Index ---
       if not os.path.exists(storage_dir):
           print("Creating new index...")
           # --- Load Data ---
           reader = SimpleDirectoryReader(data_dir)
           docs = reader.load_data()

           index = VectorStoreIndex.from_documents(docs, model=model, embed_model=embed_model)
           index.storage_context.persist(persist_dir=storage_dir)
       else:
           print("Loading existing index...")
           storage_context = StorageContext.from_defaults(persist_dir=storage_dir)
           index = load_index_from_storage(storage_context, embed_model=embed_model)

       return index.as_retriever()
   ```
2. 測試擷取器：

   ```python
   from llama_index.llms.google_genai import GoogleGenAI

   model = GoogleGenAI(
       model=model,
       **model_kwargs
   )
   retriever = retriever_builder(model)
   retrieved_response = retriever.retrieve("What is Paul Graham's life in College?")
   ```

   擷取到的回應應類似下列內容：

   ```python
   [
     NodeWithScore(
       node=TextNode(
         id_='692a5d5c-cd56-4ed0-8e29-ecadf6eb9933',
         embedding=None,
         metadata={'file_path': '/content/data/paul_graham/paul_graham_essay.txt', 'file_name': 'paul_graham_essay.txt', 'file_type': 'text/plain', 'file_size': 75042, 'creation_date': '2025-03-24', 'last_modified_date': '2025-03-24'},
         excluded_embed_metadata_keys=['file_name', 'file_type', 'file_size', 'creation_date', 'last_modified_date', 'last_accessed_date'],
         excluded_llm_metadata_keys=['file_name', 'file_type', 'file_size', 'creation_date', 'last_modified_date', 'last_accessed_date'],
         relationships={
           <NodeRelationship.SOURCE: '1'>: RelatedNodeInfo(node_id='3e1c4d73-1e1d-4e83-bd16-2dae24abb231', node_type='4', metadata={'file_path': '/content/data/paul_graham/paul_graham_essay.txt', 'file_name': 'paul_graham_essay.txt', 'file_type': 'text/plain', 'file_size': 75042, 'creation_date': '2025-03-24', 'last_modified_date': '2025-03-24'}, hash='0c3c3f46cac874b495d944dfc4b920f6b68817dbbb1699ecc955d1fafb2bf87b'), <NodeRelationship.PREVIOUS: '2'>: RelatedNodeInfo(node_id='782c5787-8753-4f65-85ed-c2833ea6d4d8', node_type='1', metadata={'file_path': '/content/data/paul_graham/paul_graham_essay.txt', 'file_name': 'paul_graham_essay.txt', 'file_type': 'text/plain', 'file_size': 75042, 'creation_date': '2025-03-24', 'last_modified_date': '2025-03-24'}, hash='b8e6463833887a8a2b13f1b5a623672819faedc1b725d9565ba003223628db0e'), <NodeRelationship.NEXT: '3'>: RelatedNodeInfo(node_id='f7d2cb7e-fa0c-40bf-b8e7-b888e36b87f9', node_type='1', metadata={}, hash='db7cc1a67fa3afd1e5f24c8c61583781ce6a00c444da8f25a5374468c17b7de0')
         },
         metadata_template='{key}: {value}',
         metadata_separator='\n',
         text='So I looked around to see what I could salvage from the wreckage of my plans, and there was Lisp...',
         mimetype='text/plain',
         start_char_idx=7166,
         end_char_idx=11549,
         metadata_separator='\n',
         text_template='{metadata_str}\n\n{content}'
       ),
       score=0.7403571819090398
     )
   ]
   ```
3. 要在 [`LlamaIndexQueryPipelineAgent`](https://docs.cloud.google.com/python/docs/reference/vertexai/latest/vertexai.preview.reasoning_engines.LlamaIndexQueryPipelineAgent.md.txt) 內使用擷取器，請將它加入 `retriever_builder=` 引數下：

   ```python
   from vertexai.preview import reasoning_engines

   agent = reasoning_engines.LlamaIndexQueryPipelineAgent(
       model=model,                          # Required.
       model_kwargs=model_kwargs,            # Optional.
       retriever_builder=retriever_builder,  # Optional.
   )
   ```
4. 透過執行測試查詢，在本地測試代理程式：

   ```python
   response = agent.query(
       input="What is Paul Graham's life in College?"
   )
   ```

   回應是一個可 JSON 序列化的、帶有分數的節點清單。

   ```python
   [{'node': {'id_': '692a5d5c-cd56-4ed0-8e29-ecadf6eb9933',
     'embedding': None,
     'metadata': {'file_path': '/content/data/paul_graham/paul_graham_essay.txt',
       'file_name': 'paul_graham_essay.txt',
       'file_type': 'text/plain',
       'file_size': 75042,
       'creation_date': '2025-03-12',
       'last_modified_date': '2025-03-12'},
     'excluded_embed_metadata_keys': ['file_name',
       'file_type',
       'file_size',
       'creation_date',
       'last_modified_date',
       'last_accessed_date'],
     'excluded_llm_metadata_keys': ['file_name',
       'file_type',
       'file_size',
       'creation_date',
       'last_modified_date',
       'last_accessed_date'],
     'relationships': {'1': {'node_id': '07ee9574-04c8-46c7-b023-b22ba9558a1f',
       'node_type': '1',
       'metadata': {},
       'hash': '44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a',
       'class_name': 'RelatedNodeInfo'},
       '2': {'node_id': 'ac7e54aa-6fff-40b5-a15e-89c5eb234936',
       'node_type': '1',
       'metadata': {'file_path': '/content/data/paul_graham/paul_graham_essay.txt',
         'file_name': 'paul_graham_essay.txt',
         'file_type': 'text/plain',
         'file_size': 75042,
         'creation_date': '2025-03-12',
         'last_modified_date': '2025-03-12'},
       'hash': '755327a01efe7104db771e4e6f9683417884ea6895d878da882d2b21a6b66442',
       'class_name': 'RelatedNodeInfo'},
       '3': {'node_id': '3a04be27-ac46-4acd-a8c6-031689508982',
       'node_type': '1',
       'metadata': {},
       'hash': 'db7cc1a67fa3afd1e5f24c8c61583781ce6a00c444da8f25a5374468c17b7de0',
       'class_name': 'RelatedNodeInfo'}},
     'metadata_template': '{key}: {value}',
     'metadata_separator': '\n',
     'text': 'So I looked around to see what I could salvage from the wreckage of my plans, and there was Lisp...',
     'mimetype': 'text/plain',
     'start_char_idx': 7164,
     'end_char_idx': 11547,
     'metadata_separator': '\n',
     'text_template': '{metadata_str}\n\n{content}',
     'class_name': 'TextNode'},
     'score': 0.25325886336265013,
     'class_name': 'NodeWithScore'}
   ]
   ```

## 定義及使用回應綜整器

定義模型與擷取器後，請定義 [response-synthesizer](https://docs.llamaindex.ai/en/stable/module_guides/querying/response_synthesizers/)，它使用使用者查詢與一組給定的文字區塊，從 LLM 生成回應。
您可以使用預設的 [get_response_synthesizer](https://docs.llamaindex.ai/en/stable/module_guides/querying/response_synthesizers/#get-started)
或設定[回應模式](https://docs.llamaindex.ai/en/stable/module_guides/querying/response_synthesizers/#configuring-the-response-mode)。

1. 定義一個傳回答案的回應綜整器：

   ```python
   def response_synthesizer_builder(model, response_synthesizer_kwargs=None):
       from llama_index.core.response_synthesizers import SimpleSummarize

       return SimpleSummarize(llm=model)
   ```
2. 測試函式：

   ```python
   response_synthesizer = response_synthesizer_builder(model=model)
   response = response_synthesizer.get_response(
       "What is Paul Graham's life in College?",
       [node.model_dump_json() for node in retrieved_response],
   )
   ```

   回應應類似下列內容：

   ```python
   "While in a PhD program for computer science, he took art classes and worked on a book about Lisp hacking. He applied to art schools, got accepted to RISD, and later got an invitation to take the entrance exam at the Accademia di Belli Arti in Florence. He was accepted to both. He attended the Accademia, but was disappointed by the lack of instruction."
   ```
3. 要在 [`LlamaIndexQueryPipelineAgent`](https://docs.cloud.google.com/python/docs/reference/vertexai/latest/vertexai.preview.reasoning_engines.LlamaIndexQueryPipelineAgent.md.txt) 內使用回應綜整器，請將它加入 `response_synthesizer_builder=` 引數下：

   ```python
   from vertexai.preview import reasoning_engines

   agent = reasoning_engines.LlamaIndexQueryPipelineAgent(
       model=model,                                                    # Required.
       model_kwargs=model_kwargs,                                      # Optional.
       retriever_builder=retriever_builder,                            # Optional.
       response_synthesizer_builder=response_synthesizer_builder,      # Optional.
   )
   ```
4. 透過執行測試查詢，在本地測試完整的 RAG 查詢管線：

   ```python
   response = agent.query(
       input="What is Paul Graham's life in College?"
   )
   ```

   回應是一個字典，類似下列內容：

   ```python
   {
     'response': "While in college, he was drawn to McCarthy's 1960 Lisp, although he didn't fully grasp the reasons for his interest at the time. He also had a brief encounter with surplus Xerox Dandelions in the computer lab but found them too slow for his liking. \n",
     'source_nodes': [
       '{"node":{"id_":"95889c30-53c7-43d0-bf91-930dbb23bde6"...,"score":0.7077213268404997,"class_name":"NodeWithScore"}'
     ],
     'metadata': {
       '95889c30-53c7-43d0-bf91-930dbb23bde6': {
         'file_path': '/content/data/paul_graham/paul_graham_essay.txt',
         'file_name': 'paul_graham_essay.txt',
         'file_type': 'text/plain',
         'file_size': 75042,
         'creation_date': '2025-03-25',
         'last_modified_date': '2025-03-25'
       }
     }
   }
   ```

## 選用：自訂提示詞範本

提示詞範本將使用者輸入轉換為模型指令，引導回應
產生與上下文相關且連貫的輸出。詳情請參閱
[Prompts](https://docs.llamaindex.ai/en/stable/module_guides/models/prompts/)。

預設提示詞範本依序組織為下列區段：

| Section | 說明 |
|---|---|
| Optional: System instruction | 適用於所有查詢的代理程式指令。 |
| User input | 來自使用者、供代理程式回應的查詢。 |

如果您在建立代理程式時未指定自己的提示詞範本，就會生成預設提示詞範本，其外觀如下：

```python
from llama_index.core import prompts
from llama_index.core.base.llms import types

message_templates = [
  types.ChatMessage(role=types.MessageRole.SYSTEM, content=system_instruction),
  types.ChatMessage(role=types.MessageRole.USER, content="{input}"),
]
prompts.ChatPromptTemplate(message_templates=message_templates)
```

您可以在下列範例中具現化代理程式時，使用完整的提示詞範本：

```python
  from vertexai.preview import reasoning_engines

  system_instruction = "I help to find what is Paul Graham's life in College"

  agent = reasoning_engines.LlamaIndexQueryPipelineAgent(
      model=model,
      system_instruction=system_instruction,
  )
```

您可以用自己的提示詞範本覆寫預設提示詞範本，並在建構代理程式時使用它：

```python
prompt_str = "Please answer {question} about {name}"
prompt_tmpl = PromptTemplate(prompt_str)

from vertexai.preview import reasoning_engines
agent = reasoning_engines.LlamaIndexQueryPipelineAgent(
    model = model,
    prompt = prompt_tmpl,
)

agent.query(
    input={
        "name": "Paul Graham",
        "question": "What is the life in college?",
    }
)
```

## 選用：自訂協調

所有 `LlamaIndexQueryPipeline` 元件都實作 [Query Component
介面](https://docs.llamaindex.ai/en/stable/api_reference/query_pipeline/#llama_index.core.base.query_pipeline.query.QueryComponent)，它提供協調用的輸入與輸出結構描述。
[`LlamaIndexQueryPipelineAgent`](https://docs.cloud.google.com/python/docs/reference/vertexai/latest/vertexai.preview.reasoning_engines.LlamaIndexQueryPipelineAgent.md.txt)
類別需要建構一個 runnable 才能回應查詢。依預設，
[`LlamaIndexQueryPipelineAgent`](https://docs.cloud.google.com/python/docs/reference/vertexai/latest/vertexai.preview.reasoning_engines.LlamaIndexQueryPipelineAgent.md.txt)
會使用 [`Query
Pipeline`](https://docs.llamaindex.ai/en/stable/module_guides/querying/pipeline/) 建構[循序鏈或有向無環圖
(DAG)](https://www.llamaindex.ai/blog/introducing-query-pipelines-025dc2bb0537)。

您可能會想自訂協調，如果您打算執行下列任一事項：

- 實作一個擴充 RAG 管線的代理程式（例如將現有的 Prompt、Model、Retriever、Response Synthesizer 模組擴充為 [Query
  Engine](https://docs.llamaindex.ai/en/stable/module_guides/querying/pipeline/module_usage/#query-engines)、
  [Query
  Transformer](https://docs.llamaindex.ai/en/stable/module_guides/querying/pipeline/module_usage/#query-transforms)、
  [Output
  Parsers](https://docs.llamaindex.ai/en/stable/module_guides/querying/pipeline/module_usage/#output-parsers)、
  [Postprocessor/Rerankers](https://docs.llamaindex.ai/en/stable/module_guides/querying/pipeline/module_usage/#postprocessorsrerankers)
  或 [Custom Query
  Component](https://docs.llamaindex.ai/en/stable/module_guides/querying/pipeline/usage_pattern/#defining-a-custom-query-component))。

- 使用
  [ReAct](https://docs.llamaindex.ai/en/stable/examples/agent/react_agent/) 提示代理程式
  執行工具，並為每個步驟加上註解，說明它執行該步驟的原因。為此，請在建立
  [`LlamaIndexQueryPipelineAgent`](https://docs.cloud.google.com/python/docs/reference/vertexai/latest/vertexai.preview.reasoning_engines.LlamaIndexQueryPipelineAgent.md.txt)
  時，透過指定 `runnable_builder=` 引數來覆寫預設的 runnable：

  ```python
  from typing import Optional
  from llama_index.core.llms import function_calling

  def runnable_builder(
      model: function_calling.FunctionCallingLLM,
      *,
      system_instruction: Optional[str] = None,
      prompt: Optional[query.QUERY_COMPONENT_TYPE] = None,
      retriever: Optional[query.QUERY_COMPONENT_TYPE] = None,
      response_synthesizer: Optional[query.QUERY_COMPONENT_TYPE] = None,
      runnable_kwargs: Optional[Mapping[str, Any]] = None,
  ):
  ```

  其中：
  - `model` 對應從 `model_builder` 傳回的聊天模型（見[定義及設定模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-a-llamaindex-agent.md.txt#custom-model)）。
  - `retriever` 與 `retriever_kwargs` 對應要使用的擷取器與設定（見[定義擷取器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-a-llamaindex-agent.md.txt#define-retriever)）。
  - `response_synthesizer` 與 `response_synthesizer_kwargs` 對應要使用的回應綜整器與設定（見[定義回應綜整器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-a-llamaindex-agent#define-response-synthesizer)）。
  - `system_instruction` 與 `prompt` 對應提示詞設定（見[自訂提示詞範本](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-a-llamaindex-agent.md.txt#prompt-template)）。
  - `agent_executor_kwargs` 與 `runnable_kwargs` 是您可用於自訂 runnable 的關鍵字引數。

您可以使用自訂管線或 ReAct 來自訂協調邏輯：

### 自訂管線

要為代理程式提供額外模組（例如 Postprocessor），請覆寫 [`LlamaIndexQueryPipelineAgent`](https://docs.cloud.google.com/python/docs/reference/vertexai/latest/vertexai.preview.reasoning_engines.LlamaIndexQueryPipelineAgent.md.txt) 的 `runnable_builder`。

1. 定義 Postprocessor：

   ```python
   def post_processor_builder():
     from llama_index.core.postprocessor import SimilarityPostprocessor

     # similarity postprocessor: filter nodes below 0.7 similarity score
     return SimilarityPostprocessor(similarity_cutoff=0.7)

   def runnable_with_postprocessor_builder(
       model, runnable_kwargs, **kwargs
   ):
     from llama_index.core.query_pipeline import QueryPipeline

     pipeline = QueryPipeline(**runnable_kwargs)
     pipeline_modules = {
         "retriever": retriever_builder(model),
         "postprocessor": post_processor_builder(),
     }
     pipeline.add_modules(pipeline_modules)
     pipeline.add_link("retriever", "postprocessor")

     return pipeline

   agent = reasoning_engines.LlamaIndexQueryPipelineAgent(
     model=model,
     runnable_builder=runnable_with_postprocessor_builder,
   )
   ```
2. 查詢代理程式：

   ```python
   result = agent.query(input="What is Paul Graham's life in College?")
   ```

   輸出應類似下列內容：

   ```python
   [
     {
       'node': {'id_': 'bb7d2942-213d-4fb3-a7cb-1a664642a7ff',
       'embedding': None,
       'metadata': {
         'file_path': '/content/data/paul_graham/paul_graham_essay.txt',
         'file_name': 'paul_graham_essay.txt',
         'file_type': 'text/plain',
         'file_size': 75042,
         'creation_date': '2025-03-25',
         'last_modified_date': '2025-03-25'
       },
       'excluded_embed_metadata_keys': [
         'file_name',
         'file_type',
         'file_size',
         'creation_date',
         'last_modified_date',
         'last_accessed_date'
       ],
       'excluded_llm_metadata_keys': [
         'file_name',
         'file_type',
         'file_size',
         'creation_date',
         'last_modified_date',
         'last_accessed_date'
       ],
       'relationships': {'1': {'node_id': 'c508cee5-5ef2-4fdf-a33d-0427dcb78b5c',
         'node_type': '4',
         'metadata': {'file_path': '/content/data/paul_graham/paul_graham_essay.txt',
           'file_name': 'paul_graham_essay.txt',
           'file_type': 'text/plain',
           'file_size': 75042,
           'creation_date': '2025-03-25',
           'last_modified_date': '2025-03-25'},
         'hash': '0c3c3f46cac874b495d944dfc4b920f6b68817dbbb1699ecc955d1fafb2bf87b',
         'class_name': 'RelatedNodeInfo'},
         '2': {'node_id': '97a84b41-62bf-4959-acae-cfd4bdfbd4d9',
         'node_type': '1',
         'metadata': {'file_path': '/content/data/paul_graham/paul_graham_essay.txt',
           'file_name': 'paul_graham_essay.txt',
           'file_type': 'text/plain',
           'file_size': 75042,
           'creation_date': '2025-03-25',
           'last_modified_date': '2025-03-25'},
         'hash': 'a7dd352be97e47e8e553ceda3d2d2c9e9d5c54adb298063c94da06167938d583',
         'class_name': 'RelatedNodeInfo'},
         '3': {'node_id': 'b984eea1-f0bc-4880-812e-3f49f1e304b8',
         'node_type': '1',
         'metadata': {},
         'hash': 'db7cc1a67fa3afd1e5f24c8c61583781ce6a00c444da8f25a5374468c17b7de0',
         'class_name': 'RelatedNodeInfo'}},
       'metadata_template': '{key}: {value}',
       'metadata_separator': '\n',
       'text': 'So I looked around to see what I could salvage from the wreckage of my plans, and there was Lisp...',
       'mimetype': 'text/plain',
       'start_char_idx': 7166,
       'end_char_idx': 11549,
       'metadata_separator': '\n',
       'text_template': '{metadata_str}\n\n{content}',
       'class_name': 'TextNode'},
       'score': 0.7403571819090398,
       'class_name': 'NodeWithScore'
     },
     {
       'node': {'id_': 'b984eea1-f0bc-4880-812e-3f49f1e304b8...'}
       'score': 0.7297395567513889,
       'class_name': 'NodeWithScore'
     }
   ]
   ```

### ReAct Agent

要以您自己的 ReAct 代理程式提供[工具呼叫行為](https://docs.llamaindex.ai/en/stable/module_guides/deploying/agents/tools/#functiontool)，請覆寫 [`LlamaIndexQueryPipelineAgent`](https://docs.cloud.google.com/python/docs/reference/vertexai/latest/vertexai.preview.reasoning_engines.LlamaIndexQueryPipelineAgent.md.txt) 的 `runnable_builder`。

1. 定義一個傳回匯率的範例函式：

   ```python
   def get_exchange_rate(
     currency_from: str = "USD",
     currency_to: str = "EUR",
     currency_date: str = "latest",
   ):
     """Retrieves the exchange rate between two currencies on a specified date.

     Uses the Frankfurter API (https://api.frankfurter.app/) to obtain
     exchange rate data.

     Args:
         currency_from: The base currency (3-letter currency code).
             Defaults to "USD" (US Dollar).
         currency_to: The target currency (3-letter currency code).
             Defaults to "EUR" (Euro).
         currency_date: The date for which to retrieve the exchange rate.
             Defaults to "latest" for the most recent exchange rate data.
             Can be specified in YYYY-MM-DD format for historical rates.

     Returns:
         dict: A dictionary containing the exchange rate information.
             Example: {"amount": 1.0, "base": "USD", "date": "2023-11-24",
                 "rates": {"EUR": 0.95534}}
     """
     import requests
     response = requests.get(
         f"https://api.frankfurter.app/{currency_date}",
         params={"from": currency_from, "to": currency_to},
     )
     return response.json()
   ```
2. 使用工具建立自訂 [ReAct 代理程式](https://docs.llamaindex.ai/en/stable/api_reference/agent/react/#llama_index.core.agent.react.ReActAgent)：

   ```python
   def runnable_with_tools_builder(model, runnable_kwargs=None, **kwargs):
     from llama_index.core.query_pipeline import QueryPipeline
     from llama_index.core.tools import FunctionTool
     from llama_index.core.agent import ReActAgent

     llama_index_tools = []
     for tool in runnable_kwargs.get("tools"):
         llama_index_tools.append(FunctionTool.from_defaults(tool))
     agent = ReActAgent.from_tools(llama_index_tools, llm=model, verbose=True)
     return QueryPipeline(modules = {"agent": agent})

   agent = reasoning_engines.LlamaIndexQueryPipelineAgent(
     model="gemini-3.5-flash",
     runnable_kwargs={"tools": [get_exchange_rate]},
     runnable_builder=runnable_with_tools_builder,
   )
   ```
3. 查詢代理程式：

   ```python
   result = agent.query(input="What is the exchange rate between US and EURO today?")
   ```

   輸出應如下所示：

   ```python
   {
     'response': 'The exchange rate between US and EURO today, 2025-03-19, is 1 USD to 0.91768 EUR.',
     'source_nodes': [],
     'metadata': None
   }
   ```

## 後續步驟

Guide

### [部署代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent.md.txt)


依據您的開發需求，瞭解在 Agent Platform Runtime 上部署代理程式的五種方式。

Guide

### [使用 LlamaIndex Query Pipeline 代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-a-llamaindex-agent.md.txt)


搭配 Agent Platform Runtime 使用 LlamaIndex Query Pipeline 代理程式。

Guide

### [評估您的代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/evaluation/evaluate-agents.md.txt)


建立並部署基本代理程式，並使用 Gen AI 評估服務來評估該代理程式

Troubleshooting

### [排解代理程式建立問題](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/agent-creation.md.txt)


瞭解如何解決建立自訂代理程式時的常見錯誤。

Resource

### [取得支援](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/agent-support.md.txt)


尋找 Google Agent Platform 的資源與支援。
