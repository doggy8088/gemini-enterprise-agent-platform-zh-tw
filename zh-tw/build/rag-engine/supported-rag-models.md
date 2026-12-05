---
title: "支援的 RAG 模型"
original_title: "Supported RAG Models"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/supported-rag-models"
lastmod: "2026-12-04T00:47:13+00:00"
---

Gemini Enterprise Agent Platform 上的 RAG Engine 支援 [VPC-SC 安全控制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/security-controls.md.txt) 與
CMEK，但不支援資料駐留與 AXT 安全控制。

本頁列出 Gemini Enterprise Agent Platform 上支援 RAG Engine 的 Gemini 模型、自行部署的模型，以及在 Agent Platform 上具有代管 API 的模型。

## Gemini 模型

下列模型支援 RAG Engine：

#### 點按展開支援的模型

- [Gemini 4 Neon](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-neon.md.txt)
- [Gemini 4 Hydrogen](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-hydrogen.md.txt)
- [Gemini 4 Carbon](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-carbon.md.txt)
- [Gemini 4 Argon](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-argon.md.txt)
- [Gemini 3.8 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash.md.txt)
- [Gemini 3.7 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-7-flash.md.txt)
- [Gemini 3.6 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-6-flash.md.txt)
- [Gemini 3.5 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-flash-lite.md.txt)
- [Gemini 3.5 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-flash.md.txt)
- [Gemini 3.1 Pro](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-pro.md.txt) preview
- [Gemini 3.1 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-lite.md.txt)
- [Gemini 3 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-flash.md.txt) preview
- [Gemini 2.5 Pro](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-pro.md.txt)
- [Gemini 2.5 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-lite.md.txt)
- [Gemini 2.5 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash.md.txt)

當 Gemini 模型在 Gemini Enterprise Agent Platform 上使用 RAG Engine 時，不支援微調過的 Gemini 模型。

## 自行部署的模型

Gemini Enterprise Agent Platform 上的 RAG Engine 支援
[Model Garden](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-garden/explore-models.md.txt) 中的所有模型。

您可以將 RAG Engine 與自行部署的開放模型端點搭配使用。

請替換程式碼範例中使用的變數：

- **<var translate="no">PROJECT_ID</var>**：您的專案 ID。
- **<var translate="no">LOCATION</var>**：處理您請求的區域。
- **<var translate="no">ENDPOINT_ID</var>**：您的端點 ID。

  ```python
    # Create a model instance with your self-deployed open model endpoint
    rag_model = GenerativeModel(
        "projects/PROJECT_ID/locations/LOCATION/endpoints/ENDPOINT_ID",
        tools=[rag_retrieval_tool]
    )
  ```

## 在 Agent Platform 上具有代管 API 的模型

在 Agent Platform 上具有代管 API 且支援 RAG Engine 的模型包括下列模型：

- [Mistral on
  Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/mistral)
- [Llama 3.1 and 3.2](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/llama.md.txt)

下列程式碼範例示範如何使用 Gemini
`GenerateContent` API 建立生成式模型執行個體。模型 ID
`/publisher/meta/models/llama-3.1-405B-instruct-maas` 可在
[模型卡](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-garden/explore-models.md.txt) 中找到。

請替換程式碼範例中使用的變數：

- **<var translate="no">PROJECT_ID</var>**：您的專案 ID。
- **<var translate="no">LOCATION</var>**：處理您請求的區域。
- **<var translate="no">RAG_RETRIEVAL_TOOL</var>**：您的 RAG 擷取工具。

  ```python
    # Create a model instance with Llama 3.1 MaaS endpoint
    rag_model = GenerativeModel(
        "projects/PROJECT_ID/locations/LOCATION/publisher/meta/models/llama-3.1-405B-instruct-maas",
        tools=RAG_RETRIEVAL_TOOL
    )
  ```

下列程式碼範例示範如何使用與 OpenAI 相容的
`ChatCompletions` API 產生模型回應。

請替換程式碼範例中使用的變數：

- **<var translate="no">PROJECT_ID</var>**：您的專案 ID。
- **<var translate="no">LOCATION</var>**：處理您請求的區域。
- **<var translate="no">MODEL_ID</var>** ：用於內容生成的 LLM 模型。例如 `meta/llama-3.1-405b-instruct-maas`。
- **<var translate="no">INPUT_PROMPT</var>**：傳送給 LLM 進行內容生成的文字。請使用與 Agent Search 中文件相關的提示詞。
- **<var translate="no">RAG_CORPUS_ID</var>**：RAG 語料庫資源的 ID。
- **<var translate="no">ROLE</var>**：您的角色。
- **<var translate="no">USER</var>**：您的使用者名稱。
- **<var translate="no">CONTENT</var>**：您的內容。

  ```python
    # Generate a response with Llama 3.1 MaaS endpoint
    response = client.chat.completions.create(
        model="MODEL_ID",
        messages=[{"ROLE": "USER", "content": "CONTENT"}],
        extra_body={
            "extra_body": {
                "google": {
                    "vertex_rag_store": {
                        "rag_resources": {
                            "rag_corpus": "RAG_CORPUS_ID"
                        },
                        "similarity_top_k": 10
                    }
                }
            }
        },
    )
  ```

## 後續步驟

- [將嵌入模型與 RAG Engine 搭配使用](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/use-embedding-models.md.txt)。
