---
title: "RAG 快速入門"
original_title: "RAG Quickstart"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-quickstart"
lastmod: "2026-11-20T00:25:30+00:00"
---

Gemini Enterprise Agent Platform 上的 RAG Engine 支援 [VPC-SC 安全控制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/security-controls.md.txt) 與
CMEK。不支援資料落地（data residency）與 AXT 安全控制。

> [!NOTE]
> 如要查看使用 Gemini Enterprise Agent Platform 上 RAG Engine 的範例，
> 請在下列任一環境中執行「Intro to RAG Engine in Gemini Enterprise Agent Platform」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)Open in Colab](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/gemini/rag-engine/intro_rag_engine.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)Open in Colab Enterprise](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Frag-engine%2Fintro_rag_engine.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)Open
> in Agent Platform Workbench](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/generative-ai/main/gemini/rag-engine/intro_rag_engine.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)View on GitHub](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/rag-engine/intro_rag_engine.ipynb)

> [!IMPORTANT]
> **重要：** 依預設，RAG 語料庫使用 `RagManagedDb`。詳情請參閱[部署模式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/deployment-modes.md.txt)。

本頁說明如何使用 Vertex AI SDK 執行
Gemini Enterprise Agent Platform 上的 RAG Engine 工作。

您也可以跟著這本筆記本操作：[Intro to RAG Engine](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/rag-engine/intro_rag_engine.ipynb)。

## 必要角色


將角色授予您的使用者帳戶。針對下列每個 IAM 角色，各執行一次下列指令：
`roles/aiplatform.user`

```bash
gcloud projects add-iam-policy-binding PROJECT_ID --member="user:USER_IDENTIFIER" --role=ROLE
```

請將下列值換成您的值：

- `PROJECT_ID`：您的專案 ID。
- `USER_IDENTIFIER`：您使用者帳戶的識別碼。例如 `myemail@example.com`。
- `ROLE`：您授予使用者帳戶的 IAM 角色。

## 準備您的 Google Cloud 控制台

如要使用 RAG Engine，請執行下列操作：

1. [安裝 Agent Platform SDK for Python](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/install-sdk.md.txt)。

2. 在 Google Cloud 控制台中執行此指令，設定您的專案。

   `gcloud config set project {project}`
3. 執行此指令，授權您的登入。

   `gcloud auth application-default login`

## 執行 RAG Engine

將這段範例程式碼複製並貼到 Google Cloud 控制台中，即可執行 RAG Engine。

### Python

如要瞭解如何安裝或更新 Vertex AI SDK for Python，請參閱[安裝 Vertex AI SDK for Python](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk)。

詳情請參閱
[Python API 參考文件](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest.md.txt)。

    import agentplatform

    from agentplatform import types
    from google import genai
    from google.genai import types as genai_types

    # Create a RAG Corpus, Import Files, and Generate a response

    # TODO(developer): Update and un-comment below lines
    # PROJECT_ID = "your-project-id"
    # MODEL_ID = "gemini-3.8-flash"
    # display_name = "test_corpus"
    # gcs_path = "gs://my_bucket/my_files_dir/*"

    # Initialize Agent Platform client once per session.
    # See https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-overview#supported-regions
    client = agentplatform.Client(project=PROJECT_ID, location="us-east5")

    # Configure embedding model, for example "text-embedding-005".
    embedding_model_config = types.RagEmbeddingModelConfig(
        vertex_prediction_endpoint=types.RagEmbeddingModelConfigVertexPredictionEndpoint(
            endpoint="publishers/google/models/text-embedding-005"
        ),
    )

    # Create RagCorpus
    rag_corpus = client.rag.create_corpus(
        rag_corpus=types.RagCorpus(
            display_name=display_name,
            rag_vector_db_config=types.RagVectorDbConfig(
                rag_embedding_model_config=embedding_model_config
            )
        )
    )

    # Import Files to the RagCorpus
    client.rag.import_files(
        name=rag_corpus.name,
        import_config=types.ImportRagFilesConfig(
            gcs_source=genai_types.GcsSource(uris=[gcs_path]),
            rag_file_transformation_config=types.RagFileTransformationConfig(
                rag_file_chunking_config=types.RagFileChunkingConfig(
                    chunk_size=512,
                    chunk_overlap=100,
                )
            ),  # optional
            max_embedding_requests_per_min=1000,  # optional
        ),
    )

    # Direct context retrieval
    rag_retrieval_config = genai_types.RagRetrievalConfig(
        top_k=3,  # Optional
        filter=genai_types.RagRetrievalConfigFilter(
            vector_distance_threshold=0.5
        ),  # Optional
    )
    response = client.rag.retrieve_contexts(
        vertex_rag_store=genai_types.VertexRagStore(
            rag_resources=[
                genai_types.VertexRagStoreRagResource(
                    rag_corpus=rag_corpus.name,
                )
            ],
        ),
        query=types.RagQuery(
            text="What is RAG and why it is helpful?",
            rag_retrieval_config=rag_retrieval_config,
        ),
    )
    print(response)

    # Enhance generation
    # Create a RAG retrieval tool
    rag_retrieval_tool = genai_types.Tool(
        retrieval=genai_types.Retrieval(
            vertex_rag_store=genai_types.VertexRagStore(
                rag_resources=[
                    genai_types.VertexRagStoreRagResource(
                        rag_corpus=rag_corpus.name,
                        # Optional: supply IDs from `rag.list_files()`.
                        # rag_file_ids=["rag-file-1", "rag-file-2", ...],
                    )
                ],
                rag_retrieval_config=rag_retrieval_config,
            ),
        )
    )

    # Call generate_content with the tool using the GenAI SDK

    # Create a GenAI SDK client
    genai_client = genai.Client(vertexai=True, project=PROJECT_ID, location="global")

    response = genai_client.models.generate_content(
        model=MODEL_ID,
        contents="What is RAG and why it is helpful?",
        config=genai_types.GenerateContentConfig(
            tools=[rag_retrieval_tool]
        )
    )
    print(response.text)
    # Example response:
    #   RAG stands for Retrieval-Augmented Generation.
    #   It's a technique used in AI to enhance the quality of responses
    # ...

### curl

1. 建立 RAG 語料庫。

   ```console
     export LOCATION=LOCATION
     export PROJECT_ID=PROJECT_ID
     export CORPUS_DISPLAY_NAME=CORPUS_DISPLAY_NAME

     // CreateRagCorpus
     // Output: CreateRagCorpusOperationMetadata
     curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json" \
     https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/ragCorpora \
     -d '{
           "display_name" : "'"CORPUS_DISPLAY_NAME"'"
       }'
   ```

   詳情請參閱[建立 RAG 語料庫
   範例](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.ragCorpora/create)。
2. 匯入 RAG 檔案。

   ```console
     // ImportRagFiles
     // Import a single Cloud Storage file or all files in a Cloud Storage bucket.
     // Input: LOCATION, PROJECT_ID, RAG_CORPUS_ID, GCS_URIS
     export RAG_CORPUS_ID=RAG_CORPUS_ID
     export GCS_URIS=GCS_URIS
     export CHUNK_SIZE=CHUNK_SIZE
     export CHUNK_OVERLAP=CHUNK_OVERLAP
     export EMBEDDING_MODEL_QPM_RATE=EMBEDDING_MODEL_QPM_RATE

     // Output: ImportRagFilesOperationMetadataNumber
     // Use ListRagFiles, or import_result_sink to get the correct rag_file_id.
     curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json" \
     https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/ragCorpora/RAG_CORPUS_ID/ragFiles:import \
     -d '{
       "import_rag_files_config": {
         "gcs_source": {
           "uris": "GCS_URIS"
         },
         "rag_file_chunking_config": {
           "chunk_size": CHUNK_SIZE,
           "chunk_overlap": CHUNK_OVERLAP
         },
         "max_embedding_requests_per_min": EMBEDDING_MODEL_QPM_RATE
       }
     }'
   ```

   詳情請參閱[匯入 RAG 檔案
   範例](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.ragCorpora.ragFiles/import)。
3. 執行 RAG 擷取查詢。

   ```console
     export RAG_CORPUS_RESOURCE=RAG_CORPUS_RESOURCE
     export VECTOR_DISTANCE_THRESHOLD=VECTOR_DISTANCE_THRESHOLD
     export SIMILARITY_TOP_K=SIMILARITY_TOP_K

     {
     "vertex_rag_store": {
         "rag_resources": {
           "rag_corpus": "RAG_CORPUS_RESOURCE"
         },
         "vector_distance_threshold": VECTOR_DISTANCE_THRESHOLD
       },
       "query": {
       "text": TEXT
       "similarity_top_k": SIMILARITY_TOP_K
       }
     }

     curl -X POST \
         -H "Authorization: Bearer $(gcloud auth print-access-token)" \
         -H "Content-Type: application/json; charset=utf-8" \
         -d @request.json \
         "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION:retrieveContexts"
   ```

   詳情請參閱 [RAG Engine
   API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/retrieveContexts)。
4. 生成內容。

   ```console
   {
   "contents": {
     "role": "USER",
     "parts": {
       "text": "INPUT_PROMPT"
     }
   },
   "tools": {
     "retrieval": {
     "disable_attribution": false,
     "vertex_rag_store": {
       "rag_resources": {
         "rag_corpus": "RAG_CORPUS_RESOURCE"
       },
       "similarity_top_k": "SIMILARITY_TOP_K",
       "vector_distance_threshold": VECTOR_DISTANCE_THRESHOLD
     }
     }
   }
   }

   curl -X POST \
       -H "Authorization: Bearer $(gcloud auth print-access-token)" \
       -H "Content-Type: application/json; charset=utf-8" \
       -d @request.json \
       "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/MODEL_ID:GENERATION_METHOD"
   ```

   詳情請參閱 [RAG Engine
   API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations/retrieveContexts)。


<br />

## 後續步驟

- 如要進一步瞭解 RAG API，請參閱 [RAG Engine
  API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.ragCorpora)。

- 如要進一步瞭解 RAG 的回應，請參閱 [RAG Engine 的擷取與生成
  輸出](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/rag-output-explained)。

- 如要瞭解 RAG Engine，請參閱
  [RAG Engine 總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-overview.md.txt)。
