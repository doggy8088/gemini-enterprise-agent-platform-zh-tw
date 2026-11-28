---
title: "使用 GenAI 用戶端評估代理程式"
original_title: "Evaluation agents client"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/evaluation-agents-client"
lastmod: "2026-11-20T00:25:30+00:00"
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

建置並評估生成式 AI 模型之後，您可能會用該模型建置
代理程式，例如聊天機器人。Gemini Enterprise Agent Platform Evals 可讓您衡量
代理程式針對您的使用情境完成任務與目標的能力。

本頁說明如何建立及部署基本代理程式，並使用
Gen AI 評估來評估該代理程式：

- [開發代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/evaluation-agents-client.md.txt#develop-agent)：定義具備基本工具函式的代理程式。

- [部署代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/evaluation-agents-client.md.txt#deploy-agent)：將代理程式部署到
  Agent Runtime。

- [執行代理程式推論](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/evaluation-agents-client.md.txt#generate-responses)：定義評估資料集並
  執行代理程式推論以產生回應。

- [建立評估執行](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/evaluation-agents-client.md.txt#run-agent-evaluation)：建立評估執行以
  執行評估。

- [查看評估結果](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/evaluation-agents-client.md.txt#view-agent-evaluation)：透過評估執行
  查看評估結果。

> [!NOTE]
> 如要查看「為已部署的代理程式建立 Gen AI 代理程式評估」的範例，
> 請在下列其中一個環境中執行「Create & Deploy Agent and Run Gen AI Agent Evaluation」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)Open in Colab](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/gemini/evaluation/create_agent_and_run_evaluation.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)Open in Colab Enterprise](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Fevaluation%2Fcreate_agent_and_run_evaluation.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)Open
> in Agent Platform Workbench](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/generative-ai/main/gemini/evaluation/create_agent_and_run_evaluation.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)View on GitHub](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/evaluation/create_agent_and_run_evaluation.ipynb)

## 開始之前

1. 
2. 安裝適用於 Python 的 Agent Platform SDK：

   ```bash
   %pip install google-cloud-aiplatform[adk,agent_engines]
   %pip install --upgrade --force-reinstall -q google-cloud-aiplatform[evaluation]
   ```
3. 設定您的憑證。如果您是在 Colaboratory 中執行本教學課程，
   請執行下列程式碼：

   ```python
   from google.colab import auth
   auth.authenticate_user()
   ```

   其他環境請參閱[向
   Agent Platform 進行驗證](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/authentication#client-libraries)。
4. 在 Agent Platform SDK 中初始化 GenAI Client：

   ```python
   import vertexai
   from vertexai import Client
   from google.genai import types as genai_types

   GCS_DEST = "gs://BUCKET_NAME/output-path"
   vertexai.init(
       project=PROJECT_ID,
       location=LOCATION,
   )

   client = Client(
       project=PROJECT_ID,
       location=LOCATION,
       http_options=genai_types.HttpOptions(api_version="v1beta1"),
     )
   ```

   請替換下列項目：
   - <var translate="no">BUCKET_NAME</var>：Cloud Storage 值區名稱。如要進一步瞭解如何建立
     值區，請參閱[建立
     值區](https://docs.cloud.google.com/storage/docs/creating-buckets)。

   - <var translate="no">PROJECT_ID</var>：您的專案 ID。

   - <var translate="no">LOCATION</var>：您選取的區域。

## 開發代理程式

透過定義模型、指令與工具集，開發 Agent Development Kit (ADK) 代理程式。如要進一步瞭解如何開發代理程式，請參閱[開發
ADK 代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-an-adk-agent)。

```python
from google.adk import Agent

# Define Agent Tools
def search_products(query: str):
    """Searches for products based on a query."""
    # Mock response for demonstration
    if "headphones" in query.lower():
        return {"products": [{"name": "Wireless Headphones", "id": "B08H8H8H8H"}]}
    else:
        return {"products": []}

def get_product_details(product_id: str):
    """Gets the details for a given product ID."""
    if product_id == "B08H8H8H8H":
        return {"details": "Noise-cancelling, 20-hour battery life."}
    else:
        return {"error": "Product not found."}

def add_to_cart(product_id: str, quantity: int):
    """Adds a specified quantity of a product to the cart."""
    return {"status": f"Added {quantity} of {product_id} to cart."}

# Define Agent
my_agent = Agent(
    model="gemini-2.5-flash",
    name='ecommerce_agent',
    instruction='You are an ecommerce expert',
    tools=[search_products, get_product_details, add_to_cart],
)
```

## 部署代理程式

將您的代理程式[部署](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent.md.txt)到
Runtime。這最多可能需要 10 分鐘。請從已部署的代理程式取得
資源名稱。

```python
def deploy_adk_agent(root_agent):
  """Deploy agent to agent engine.
  Args:
    root_agent: The ADK agent to deploy.
  """
  app = vertexai.agent_engines.AdkApp(
      agent=root_agent,
  )
  remote_app = client.agent_engines.create(
      agent=app,
      config = {
          "staging_bucket": gs://BUCKET_NAME,
          "requirements": ['google-cloud-aiplatform[adk,agent_engines]'],
          "env_vars": {"GOOGLE_CLOUD_AGENT_ENGINE_ENABLE_TELEMETRY": "true"}
      }
  )
  return remote_app

agent_engine = deploy_adk_agent(my_agent)
agent_engine_resource_name = agent_engine.api_resource.name
```

如要取得已部署至 Agent Platform 的代理程式清單，
請參閱[管理已部署的代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/manage-deployed-agents.md.txt)。

## 產生回應

1. 使用 `run_inference()` 為您的資料集產生模型回應：

   將您的[資料集準備](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/evaluation-dataset)為 Pandas
   DataFrame。提示詞應專屬於您的代理程式。追蹤記錄需要工作階段輸入。詳情請參閱 [Session: Tracking Individual
   Conversations](https://google.github.io/adk-docs/sessions/session/)。

   ```python
   import pandas as pd
   from vertexai import types

   session_inputs = types.evals.SessionInput(
       user_id="user_123",
       state={},
   )
   agent_prompts = [
       "Search for 'noise-cancelling headphones'.",
       "Show me the details for product 'B08H8H8H8H'.",
       "Add one pair of 'B08H8H8H8H' to my shopping cart.",
       "Find 'wireless earbuds' and then add the first result to my cart.",
       "I need a new laptop for work, can you find one with at least 16GB of RAM?",
   ]
   agent_dataset = pd.DataFrame({
       "prompt": agent_prompts,
       "session_inputs": [session_inputs] * len(agent_prompts),
   })
   ```
2. 使用 `run_inference()` 產生模型回應：

   ```python
   agent_dataset_with_inference = client.evals.run_inference(
       agent=agent_engine_resource_name,
       src=agent_dataset,
   )
   ```
3. 對 `EvaluationDataset` 物件呼叫 `.show()`，[以視覺化方式查看推論
   結果](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/view-evaluation#visualizing-inference-results)，
   檢視模型的
   輸出以及您原始的提示詞與參考資料：

   ```python
   agent_dataset_with_inference.show()
   ```

## 執行代理程式評估

[執行 `create_evaluation_run()`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/run-evaluation.md.txt#run-evaluation) 以評估代理程式回應。

1. 使用內建的輔助函式取得 `agent_info`：

   ```python
   agent_info = types.evals.AgentInfo.load_from_agent(
       my_agent,
       agent_engine_resource_name
   )
   ```
2. 使用專屬於代理程式的[以適應性評分標準為基礎的
   指標](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/determine-eval)（`FINAL_RESPONSE_QUALITY`、`TOOL_USE_QUALITY` 與 `HALLUCINATION`）評估模型回應：

   ```python
   evaluation_run = client.evals.create_evaluation_run(
       dataset=agent_dataset_with_inference,
       agent_info=agent_info,
       metrics=[
           types.RubricMetric.FINAL_RESPONSE_QUALITY,
           types.RubricMetric.TOOL_USE_QUALITY,
           types.RubricMetric.HALLUCINATION,
           types.RubricMetric.SAFETY,
       ],
       dest=GCS_DEST,
   )
   ```

## 查看代理程式評估結果

您可以使用 Agent Platform SDK 查看評估結果。

取得評估執行，並呼叫 `.show()` [以視覺化方式查看評估
結果](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/view-evaluation)，以顯示
摘要指標與詳細結果：

```python
evaluation_run = client.evals.get_evaluation_run(
    name=evaluation_run.name,
    include_evaluation_items=True
)

evaluation_run.show()
```

詳細結果也包含顯示代理程式互動的追蹤記錄。如要進一步瞭解追蹤記錄，請參閱[追蹤
代理程式](https://docs.cloud.google.com/agent-builder/agent-engine/manage/tracing)。

## 後續步驟

試用下列代理程式評估筆記本：

- [使用 Agent Engine 評估 Langchain 代理程式](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/agent-engine/evaluating_langchain_agent_engine_prebuilt_template.ipynb)

- [使用 Agent Engine 評估 LangGraph 代理程式](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/agent-engine/evaluating_langgraph_agent_engine_customized_template.ipynb)

- [使用 Agent Engine 評估 CrewAI 代理程式](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/agent-engine/evaluating_crewai_agent_engine_customized_template.ipynb)
