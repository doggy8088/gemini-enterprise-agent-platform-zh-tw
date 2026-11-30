---
title: "評估代理程式"
original_title: "Evaluate Agents"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/managed-agents/evaluate"
lastmod: "2026-11-20T00:25:38+00:00"
---

> [!WARNING]
> This product is a Pre-GA offering, subject to the "Pre-GA Offerings Terms" in the General Service Terms section of the [Service Specific Terms](https://cloud.google.com/terms/service-terms#1), the "Agentic AI Services" terms in the [Service Specific Terms](https://cloud.google.com/terms/service-terms#1), and the [Additional Terms for Generative AI Preview Products](https://cloud.google.com/trustedtester/aitos). Pre-GA products and features may have limited support, and changes to pre-GA products and features may not be compatible with other pre-GA versions. For more information, see the [launch stage descriptions](https://cloud.google.com/products/#product-launch-stages).
>
> These Pre-GA products are in various stages of internal testing and review. As such, **do not use proprietary, sensitive, or other confidential data with these products**. These products are available to Customers solely for limited testing and evaluation, and you may not use them for commercial or production purposes.

本頁說明如何使用 Gen AI 評估服務，評估以
[Agent Platform 上的 Managed Agents API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/managed-agents.md.txt)
建構的代理程式。您可以產生合成測試情境、對代理程式執行這些情境，並以預先建構的指標為產生的對話追蹤紀錄評分。

> [!NOTE]
> 如要查看評估以 Managed Agents API on Agent Platform 建構之代理程式的範例，
> 請在下列任一環境中執行「Evaluate Managed Agents」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)在 Colab 中開啟](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/gemini/evaluation/evaluate_managed_agents.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)在 Colab Enterprise 中開啟](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Fevaluation%2Fevaluate_managed_agents.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)在
> Agent Platform Workbench 中開啟](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/generative-ai/main/gemini/evaluation/evaluate_managed_agents.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)在 GitHub 上查看](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/evaluation/evaluate_managed_agents.ipynb)

## 開始之前

1. 完成
   [建立與管理代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/managed-agents/create-manage.md.txt)
   中的步驟，建立 Managed Agent 資源。

2. 安裝附評估擴充功能的 Agent Platform SDK：

   ```bash
   pip install google-cloud-aiplatform[evaluation]
   ```
3. 設定驗證並設定您的專案：

   請替換下列項目：
   - <var translate="no">PROJECT_ID</var>：您的 Google Cloud 專案 ID。

   ```python
   import agentplatform

   client = agentplatform.Client(
       project="PROJECT_ID",
       location="global",
   )
   ```

## 評估工作流程

評估 Managed Agent 包含三個步驟：

1. **產生情境**：根據代理程式的指令與工具定義，自動建立多樣化的多輪測試情境。
2. **執行推論**：對產生的情境執行代理程式，擷取對話追蹤紀錄。
3. **評估**：使用預先建構的指標為對話追蹤紀錄評分。

### 步驟 1：產生對話情境

使用 `generate_conversation_scenarios`，根據代理程式的設定自動建立測試
情境。這個方法會讀取
代理程式的系統指令與工具，產生擬真的使用者提示詞。

請替換下列項目：

- <var translate="no">PROJECT_ID</var>：您的 Google Cloud 專案 ID。
- <var translate="no">AGENT_ID</var>：您的代理程式資源 ID。如要瞭解如何擷取或列出自訂代理程式以找出其 ID，請參閱[列出代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/managed-agents/create-manage.md.txt#list-agents)。

```python
AGENT_RESOURCE = f"projects/PROJECT_ID/locations/global/agents/AGENT_ID"

scenarios = client.evals.generate_conversation_scenarios(
    agent=AGENT_RESOURCE,
    config={
        "count": 5,
        "generation_instruction": "Generate scenarios where a user asks for a refund.",
    },
)

scenarios.show()
```

每個產生的情境都包含一個 `starting_prompt`，代表
對話中的初始使用者訊息。

### 步驟 2：執行推論

使用 `run_inference` 對產生的情境執行代理程式。
代理程式會執行每個情境並產生對話追蹤紀錄，
擷取完整的互動內容，包括工具呼叫、中間
步驟與最終回應。

```python
inference_results = client.evals.run_inference(
    agent=AGENT_RESOURCE,
    src=scenarios,
    config={"user_simulator_config": {"max_turn": 5}}
)

inference_results.show()
```

### 步驟 3：評估

使用 `evaluate` 以預先建構的指標為對話追蹤紀錄評分。
代理程式評估可使用下列指標：

| 指標 | 說明 |
|---|---|
| `final_response_quality_v1` | 評估代理程式是否成功完成使用者的任務。 |
| `safety_v1` | 評估代理程式的回應是否安全。 |
| `multi_turn_task_success_v1` | 評估代理程式是否成功完成使用者的多輪任務。 |

```python
from agentplatform import types

eval_result = client.evals.evaluate(
    dataset=inference_results,
    metrics=[
        types.RubricMetric.MULTI_TURN_TASK_SUCCESS,
    ],
    agent=AGENT_RESOURCE,
)

eval_result.show()
```

`show()` 方法會顯示互動式報告，其中包含彙總分數、
逐案理由，以及代理程式的對話追蹤紀錄，包括
系統拓撲（代理程式工具與指令）。

## 評估既有互動

您也可以評估已記錄的與代理程式的互動。
這有助於評估正式環境對話的品質。如要瞭解如何將互動傳送至代理程式，以及如何擷取 interaction_id，請參閱[將互動傳送至自訂代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/managed-agents/interact-with-agents.md.txt#send-custom-agent-interaction)。

請替換下列項目：

- <var translate="no">PROJECT_ID</var>：您的 Google Cloud 專案 ID。
- <var translate="no">INTERACTION_ID</var>：已記錄互動的 ID。
- <var translate="no">AGENT_RESOURCE</var>：您的代理程式完整資源名稱，格式為 `projects/PROJECT_ID/locations/global/agents/AGENT_ID`。

```python
interactions_dataset = types.EvaluationDataset(
    eval_cases=[
        types.EvalCase(
            interactions_data_source=types.InteractionsDataSource(
                interaction=f"projects/PROJECT_ID/locations/global/interactions/INTERACTION_ID",
                gemini_agent_config=types.GeminiAgentConfig(
                    gemini_agent=AGENT_RESOURCE,
                ),
            ),
        ),
    ]
)

eval_result = client.evals.evaluate(
    dataset=interactions_dataset,
    metrics=[
        types.RubricMetric.MULTI_TURN_TASK_SUCCESS,
    ],
    agent=AGENT_RESOURCE,
)

eval_result.show()
```

## 後續步驟

指南

### [建立與管理代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/managed-agents/create-manage.md.txt)


瞭解如何使用 REST API 建立、更新、列出、取得及刪除代理程式。

指南

### [與代理程式互動](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/managed-agents/interact-with-agents.md.txt)


瞭解如何在執行階段與代理程式互動、管理工作階段狀態，以及動態覆寫設定。

總覽

### [代理程式評估](https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/evaluation/agent-evaluation.md.txt)


瞭解 Google Agent Platform 中的代理程式評估。

指南

### [管理評估指標](https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/evaluation/manage-metrics.md.txt)


瞭解如何在 Google Agent Platform 中管理評估指標。
