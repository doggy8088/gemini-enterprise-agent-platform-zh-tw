---
title: "在 Agent Runtime 上開發與部署代理程式"
original_title: "Develop and deploy agents on Agent Runtime"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/quickstart"
lastmod: "2026-11-20T00:25:30+00:00"
---

# 在 Agent Runtime 上開發與部署代理程式

Agent Runtime 可讓你託管以各種架構開發的代理程式。本文件說明如何使用 LangGraph、LangChain、AG2 或 LlamaIndex 建立、部署及測試代理程式。

本快速入門指南將引導你完成以下步驟：

- 設定你的 Google Cloud 專案。
- 安裝 Agent Platform SDK for Python 與你選擇的架構。
- 開發一個貨幣兌換代理程式。
- 將代理程式部署到 Agent Runtime。
- 測試已部署的代理程式。

如需使用 Agent Development Kit (ADK) 的快速入門指南，請參閱[在 Agent Platform 上使用 ADK 開發與部署代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/quickstart-adk.md.txt)。

## 事前準備

> [!NOTE]
> **注意：** 如要啟用 API，你需要 `serviceusage.services.enable` 權限。如果你沒有這項權限，請要求管理員授予你 Service Usage Admin（`roles/serviceusage.serviceUsageAdmin`）角色。


如要取得使用 Agent Runtime 所需的權限，

請要求管理員在你的專案上授予你
下列 IAM 角色：

- [Agent Platform User](https://docs.cloud.google.com/iam/docs/roles-permissions/aiplatform.md.txt#aiplatform.user)（`roles/aiplatform.user`）
- [Storage Admin](https://docs.cloud.google.com/iam/docs/roles-permissions/storage.md.txt#storage.admin)（`roles/storage.admin`）


如需授予角色的詳細資訊，請參閱[管理專案、資料夾與機構的存取權](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access.md.txt)。


你也可能透過[自訂
角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles)或其他[預先定義
角色](https://docs.cloud.google.com/iam/docs/roles-overview#predefined)取得所需權限。

## 安裝並初始化 Agent Platform SDK for Python

1. 執行下列指令，安裝 [Agent Platform SDK for Python](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/python-sdk/use-python-sdk.md.txt) 與其他
   所需套件：

   ### LangGraph

   ```bash
   pip install --upgrade --quiet google-cloud-aiplatform[agent_engines,langchain]>=1.112
   ```

   ### LangChain

   ```bash
   pip install --upgrade --quiet google-cloud-aiplatform[agent_engines,langchain]>=1.112
   ```

   ### AG2

   ```bash
   pip install --upgrade --quiet google-cloud-aiplatform[agent_engines,ag2]>=1.112
   ```

   ### LlamaIndex


   > [!WARNING]
   >
   > **Preview**
   >
   >
   > 這項功能
   >
   > 適用《服務專屬條款》「一般服務條款」一節中的「Pre-GA 產品條款」
   > [Service Specific
   > Terms](https://docs.cloud.google.com/terms/service-terms#1)。
   >
   > Pre-GA 功能以「現況」提供，支援可能有限。
   >
   > 如需詳細資訊，請參閱
   > [產品發布階段說明](https://cloud.google.com/products/#product-launch-stages)。

   <br />

   ```bash
   pip install --upgrade --quiet google-cloud-aiplatform[agent_engines,llama_index]>=1.112
   ```
2. 以使用者身分進行驗證

   ### Colab

   執行下列程式碼：

   ```python
   from google.colab import auth

   auth.authenticate_user(project_id="PROJECT_ID")
   ```

   ### Cloud Shell

   無須任何操作。

   ### Local Shell

   執行下列指令：

   ```bash
   gcloud auth application-default login
   ```
3. 執行下列程式碼，匯入 Agent Platform 並
   初始化 SDK：

   1. （選用）在測試[你開發的代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/quickstart.md.txt#develop-agent)之前，你需要依下列方式匯入 Agent Platform 並初始化 SDK：

      ### Google Cloud 專案

      ```python
      import vertexai

      vertexai.init(
          project="PROJECT_ID",               # Your project ID.
          location="LOCATION",                # Your cloud region.
      )
      ```

      其中：
      - `PROJECT_ID` 是你[開發](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-an-agent.md.txt)與[部署](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent.md.txt)代理程式所屬的 Google Cloud [專案 ID](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/quickstart.md.txt#project)

      - `LOCATION` 是[支援的區域](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime.md.txt#supported-regions)之一。

   2. 在[部署代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/quickstart.md.txt#deploy-agent)之前，你需要依下列方式匯入 Agent Platform 並初始化 SDK：

      ### Google Cloud 專案

      ```python
      import vertexai

      client = vertexai.Client(
          project="PROJECT_ID",               # Your project ID.
          location="LOCATION",                # Your cloud region.
      )
      ```

      其中：
      - `PROJECT_ID` 是你[開發](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-an-agent.md.txt)與[部署](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent.md.txt)代理程式所屬的 Google Cloud [專案 ID](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/quickstart.md.txt#project)

      - `LOCATION` 是[支援的區域](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/agent-locations.md.txt)之一。

## 開發代理程式

1. 為你的代理程式開發一個貨幣兌換工具：

   ```python
   def get_exchange_rate(
       currency_from: str = "USD",
       currency_to: str = "EUR",
       currency_date: str = "latest",
   ):
       """Retrieves the exchange rate between two currencies on a specified date."""
       import requests

       response = requests.get(
           f"https://api.frankfurter.app/{currency_date}",
           params={"from": currency_from, "to": currency_to},
       )
       return response.json()
   ```
2. 建立代理程式執行個體：

   ### LangGraph

   ```python
   from vertexai import agent_engines

   agent = agent_engines.LanggraphAgent(
       model="gemini-3.5-flash",
       tools=[get_exchange_rate],
       model_kwargs={
           "temperature": 0.28,
           "max_output_tokens": 1000,
           "top_p": 0.95,
       },
   )
   ```

   ### LangChain

   ```python
   from vertexai import agent_engines

   agent = agent_engines.LangchainAgent(
       model="gemini-3.5-flash",
       tools=[get_exchange_rate],
       model_kwargs={
           "temperature": 0.28,
           "max_output_tokens": 1000,
           "top_p": 0.95,
       },
   )
   ```

   ### AG2

   ```python
   from vertexai import agent_engines

   agent = agent_engines.AG2Agent(
       model="gemini-3.5-flash",
       runnable_name="Get Exchange Rate Agent",
       tools=[get_exchange_rate],
   )
   ```

   ### LlamaIndex


   > [!WARNING]
   >
   > **Preview**
   >
   >
   > 這項功能
   >
   > 適用《服務專屬條款》「一般服務條款」一節中的「Pre-GA 產品條款」
   > [Service Specific
   > Terms](https://docs.cloud.google.com/terms/service-terms#1)。
   >
   > Pre-GA 功能以「現況」提供，支援可能有限。
   >
   > 如需詳細資訊，請參閱
   > [產品發布階段說明](https://cloud.google.com/products/#product-launch-stages)。

   <br />

   ```python
   from vertexai.preview import reasoning_engines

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
3. 在本機測試代理程式：

   ### LangGraph

   ```python
   agent.query(input={"messages": [
       ("user", "What is the exchange rate from US dollars to SEK today?"),
   ]})
   ```

   ### LangChain

   ```python
   agent.query(
       input="What is the exchange rate from US dollars to SEK today?"
   )
   ```

   ### AG2

   ```python
   agent.query(
       input="What is the exchange rate from US dollars to SEK today?"
   )
   ```

   ### LlamaIndex


   > [!WARNING]
   >
   > **Preview**
   >
   >
   > 這項功能
   >
   > 適用《服務專屬條款》「一般服務條款」一節中的「Pre-GA 產品條款」
   > [Service Specific
   > Terms](https://docs.cloud.google.com/terms/service-terms#1)。
   >
   > Pre-GA 功能以「現況」提供，支援可能有限。
   >
   > 如需詳細資訊，請參閱
   > [產品發布階段說明](https://cloud.google.com/products/#product-launch-stages)。

   <br />

   ```python
   agent.query(
       input="What is the exchange rate from US dollars to SEK today?"
   )
   ```

## 部署代理程式

在 Agent Platform 中建立 [`reasoningEngine`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.reasoningEngines.md.txt) 資源，即可部署代理程式：

### LangGraph

```python
remote_agent = client.agent_engines.create(
    agent,
    config={
        "display_name": "LangGraph currency exchange agent",
        "requirements": ["google-cloud-aiplatform[agent_engines,langchain]"],
        "identity_type": types.IdentityType.AGENT_IDENTITY,
    },
)
```

### LangChain

```python
remote_agent = client.agent_engines.create(
    agent,
    config={
        "display_name": "LangChain currency exchange agent",
        "requirements": ["google-cloud-aiplatform[agent_engines,langchain]"],
        "identity_type": types.IdentityType.AGENT_IDENTITY,
    },
)
```

### AG2

```python
remote_agent = client.agent_engines.create(
    agent,
    config={
        "display_name": "AG2 currency exchange agent",
        "requirements": ["google-cloud-aiplatform[agent_engines,ag2]"],
        "identity_type": types.IdentityType.AGENT_IDENTITY,
    },
)
```

### LlamaIndex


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

<br />

```python
remote_agent = client.agent_engines.create(
    agent,
    config={
        "display_name": "LlamaIndex currency exchange agent",
        "requirements": ["google-cloud-aiplatform[agent_engines,llama_index]"],
        "identity_type": types.IdentityType.AGENT_IDENTITY,
    },
)
```

## 使用代理程式

傳送查詢來測試已部署的代理程式：

### LangGraph

```python
remote_agent.query(input={"messages": [
    ("user", "What is the exchange rate from US dollars to SEK today?"),
]})
```

### LangChain

```python
remote_agent.query(
    input="What is the exchange rate from US dollars to SEK today?"
)
```

### AG2

```python
remote_agent.query(
    input="What is the exchange rate from US dollars to SEK today?"
)
```

### LlamaIndex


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

<br />

```python
remote_agent.query(
    input="What is the exchange rate from US dollars to SEK today?"
)
```

## 清理資源


為避免你的 Google Cloud 帳戶因本頁所用資源而產生費用，請按照下列步驟操作。

```python
remote_agent.delete(force=True)
```

## 後續步驟

指南

### [Agent Platform Runtime 設定](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/setup.md.txt)


設定你的環境以使用 Agent Platform Runtime。

指南

### [部署代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent.md.txt)


瞭解依據你的開發需求，在 Agent Platform Runtime 上部署代理程式的五種方式。

指南

### [管理已部署的代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/manage-deployed-agents.md.txt)


瞭解如何管理已部署到 Agent Platform 受管理執行階段的代理程式。

指南

### [使用代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-an-agent.md.txt)


透過 Agent Platform Runtime 使用代理程式。

資源

### [取得支援](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/agent-support.md.txt)


尋找 Google Agent Platform 的資源與支援。
