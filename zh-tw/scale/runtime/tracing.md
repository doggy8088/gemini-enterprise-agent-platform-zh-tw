---
title: "追蹤"
original_title: "Tracing"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/tracing"
lastmod: "2026-11-20T00:24:58+00:00"
---

Cloud Trace 可讓您追蹤每個查詢的操作時間軸，藉此分析代理程式的效能。您可以使用追蹤來找出瓶頸，並瞭解與大型語言模型（LLM）或工具的互動情況。

本文說明如何為代理程式啟用 Trace，以及如何在 Google Cloud 主控台中查看與分析追蹤。

[**追蹤**](https://opentelemetry.io/docs/concepts/signals/traces/)是代理程式回應每個查詢時，請求的時間軸。例如，下列圖表顯示一個來自 Agent Development Kit（ADK）代理程式的追蹤範例：

![查詢的追蹤範例](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/images/trace-example.png)

追蹤由個別的 [**span**](https://opentelemetry.io/docs/concepts/signals/traces/#spans) 組成，每個 span 代表一個工作單位，例如函式呼叫或與 LLM 的互動，第一個 span 則代表整體請求。每個 span 都提供特定操作的詳細資訊，例如操作的名稱、開始與結束時間，以及請求內任何相關的[屬性](https://opentelemetry.io/docs/concepts/signals/traces/#attributes)。例如，下列 JSON 顯示一個代表呼叫大型語言模型（LLM）的 span：

```python
  {
    "name": "llm",
    "context": {
        "trace_id": "ed7b336d-e71a-46f0-a334-5f2e87cb6cfc",
        "span_id": "ad67332a-38bd-428e-9f62-538ba2fa90d4"
    },
    "span_kind": "LLM",
    "parent_id": "f89ebb7c-10f6-4bf8-8a74-57324d2556ef",
    "start_time": "2023-09-07T12:54:47.597121-06:00",
    "end_time": "2023-09-07T12:54:49.321811-06:00",
    "status_code": "OK",
    "status_message": "",
    "attributes": {
        "llm.input_messages": [
            {
                "message.role": "system",
                "message.content": "You are an expert Q&A system that is trusted around the world.\nAlways answer the query using the provided context information, and not prior knowledge.\nSome rules to follow:\n1. Never directly reference the given context in your answer.\n2. Avoid statements like 'Based on the context, ...' or 'The context information ...' or anything along those lines."
            },
            {
                "message.role": "user",
                "message.content": "Hello?"
            }
        ],
        "output.value": "assistant: Yes I am here",
        "output.mime_type": "text/plain"
    },
    "events": [],
  }
```

> [!NOTE]
> **注意：** 追蹤與 span 的格式取決於您選擇的檢測方式。此範例 span 為實驗性質，可能有所變動，目前不應假設其格式穩定。詳情請參閱 OpenTelemetry 正在制定的 [Semantic Conventions for Generative AI systems](https://opentelemetry.io/docs/specs/semconv/gen-ai/)。

詳情請參閱 Cloud Trace 文件中的[追蹤與 span](https://docs.cloud.google.com/trace/docs/traces-and-spans.md.txt) 與[追蹤情境](https://docs.cloud.google.com/trace/docs/trace-context.md.txt)。

## 事前準備

在收集與寫入追蹤之前，您必須啟用特定的 API 並安裝依附元件。詳情請參閱 Google Cloud Observability 文件中的[收集並查看多模態提示詞與回應](https://docs.cloud.google.com/stackdriver/docs/instrumentation/collect-view-multimodal-prompts-responses#collect)。

## 為代理程式寫入追蹤

若要為代理程式寫入追蹤：

### ADK

若要為 `AdkApp` 啟用 OpenTelemetry，請在將代理程式[部署](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent#environment-variables)至 Agent Runtime 時設定下列環境變數：

```python
env_vars = {
  "GOOGLE_CLOUD_AGENT_ENGINE_ENABLE_TELEMETRY": "true",
  "OTEL_SEMCONV_STABILITY_OPT_IN": "gen_ai_latest_experimental",
  "OTEL_INSTRUMENTATION_GENAI_CAPTURE_MESSAGE_CONTENT": "EVENT_ONLY",
}
```

請注意下列事項：

- `GOOGLE_CLOUD_AGENT_ENGINE_ENABLE_TELEMETRY` 會啟用代理程式的追蹤、記錄與指標（請參閱[查看代理程式的指標](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/monitoring.md.txt#view-metrics)），但不包含提示詞與回應資料。

- `OTEL_SEMCONV_STABILITY_OPT_IN` 會啟用最新的生成式 AI 語意慣例。

- `OTEL_INSTRUMENTATION_GENAI_CAPTURE_MESSAGE_CONTENT` 會啟用輸入提示詞、輸出回應與使用者 ID（`user.id` 欄位）的記錄。擷取這些詳細資訊有助於代理程式的可觀測性與異常偵測，可長期追蹤使用情況與互動。

  > [!NOTE]
  > **注意：** 在收集這類資訊之前，請確保您已備妥任何必要的最終使用者同意、告知事項與資料處理政策。

  > [!IMPORTANT]
  > **重要：** 自 2026 年 5 月 22 日起，使用 Agent Development Kit 2.1 版選擇啟用「Enable logging of prompt inputs and response outputs」時，會一併記錄 `user.id`。如果您在 5 月 22 日之前就已選擇啟用，您的記錄不會包含 `user.id`。您需要重新部署代理程式並再次選擇啟用，此設定才會生效。

- 若要使用追蹤擷取功能，您需要[啟用 Telemetry API](https://console.cloud.google.com/flows/enableapi?apiid=telemetry.googleapis.com)。詳情請參閱 [Telemetry (OTLP) API 總覽](https://docs.cloud.google.com/stackdriver/docs/reference/telemetry/overview.md.txt)。

- 若要使用記錄擷取功能，您需要[啟用 Cloud Logging API](https://console.cloud.google.com/flows/enableapi?apiid=logging.googleapis.com)。詳情請參閱 [Cloud Logging API 總覽](https://docs.cloud.google.com/logging/docs/reference/api-overview.md.txt)。

> [!NOTE]
> **注意：** 如果您先前設定的是 `enable_tracing` 旗標，我們建議改用環境變數。例如，設定 `GOOGLE_CLOUD_AGENT_ENGINE_ENABLE_TELEMETRY=true` 而非 `enable_tracing=true`；設定 `GOOGLE_CLOUD_AGENT_ENGINE_ENABLE_TELEMETRY=false` 而非 `enable_tracing=false`。

### LangchainAgent

若要為 `LangchainAgent` 啟用追蹤，請在[開發 LangChain 代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-a-langchain-agent.md.txt)時指定 `enable_tracing=True`。例如：

```python
from vertexai.agent_engines import LangchainAgent

agent = LangchainAgent(
    model=model,                # Required.
    tools=[get_exchange_rate],  # Optional.
    enable_tracing=True,        # [New] Optional.
)
```

### LanggraphAgent

若要為 `LanggraphAgent` 啟用追蹤，請在[開發 LangGraph 代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-a-langgraph-agent.md.txt)時指定 `enable_tracing=True`。例如：

```python
from vertexai.agent_engines import LanggraphAgent

agent = LanggraphAgent(
    model=model,                # Required.
    tools=[get_exchange_rate],  # Optional.
    enable_tracing=True,        # [New] Optional.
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

若要為 `LlamaIndexQueryPipelineAgent` 啟用追蹤，請在[開發 LlamaIndex 代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-a-llamaindex-agent.md.txt)時指定 `enable_tracing=True`。例如：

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
      enable_tracing=True,        # Optional
  )
```

### 自訂

若要為[自訂代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-a-custom-agent.md.txt)啟用追蹤，請造訪[使用 OpenTelemetry 追蹤](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-a-custom-agent.md.txt#tracing)瞭解詳情。

這會將追蹤匯出至[設定您的 Google Cloud 專案](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/setup.md.txt#project)中專案底下的 Cloud Trace。

## 查看代理程式的追蹤

對於已部署的代理程式，您可以使用 Google Cloud 主控台查看代理程式的追蹤：

1. 在 Google Cloud 主控台中，前往 Agent Platform 的 **Deployments** 頁面。

   [前往 Deployments](https://console.cloud.google.com/agent-platform/runtimes)

   屬於所選專案的 Agent Platform 執行個體會出現在清單中。您可以使用 **Filter** 欄位，依指定的欄篩選清單。
2. 按一下您的 Agent Platform 執行個體名稱。

3. 按一下 **Traces** 分頁。

4. 您可以選取 **Session view** 或 **Span view**。

   按一下工作階段或 span 即可檢查追蹤詳細資訊，包括其 span 的有向無環圖（DAG）、輸入與輸出，以及中繼資料屬性。

## 配額與限制

某些屬性值在達到配額限制時可能會被截斷。詳情請參閱 [Cloud Trace 配額](https://docs.cloud.google.com/trace/docs/quotas.md.txt)。

## 定價

Cloud Trace 提供免費方案。詳情請參閱 [Cloud Trace 定價](https://docs.cloud.google.com/trace#pricing)。
