---
title: "管理指標"
original_title: "Manage metrics"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/evaluation/manage-metrics"
lastmod: "2026-11-20T00:24:58+00:00"
---

## 事前準備

在管理評估指標之前，請確認您具備下列條件：

- 已啟用 **Agent Platform API** 的 Google Cloud 專案。
- （選用）若使用 **Agent Platform SDK**，請依 [Evaluate your agents](https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/evaluation/evaluate-agents.md.txt) 的說明初始化用戶端。

**Metric Registry** 可讓您定義、儲存並管理可重複使用的設定，規範代理程式的評估方式。您不必為每次測試執行都設定標準，而是可以儲存標準化指標——例如用於安全性的自訂 LLM 評量標準，或用於執行準確度的 Python 函式——並將其一致地套用到離線評估與持續的線上 monitors。

## 指標類型

Agent Platform 在 registry 中支援三種類型的指標：

- **Predefined Metrics：** 由 Google 提供的代管指標，包括用於任務成功、工具使用品質與軌跡合規性的多輪評分器。
- **Custom LLM Metrics：** 以自然語言撰寫的評量標準，由「Judge LLM」依您的特定標準與評分量表評估代理程式的回應。
- **Custom Code Metrics：** 以程式化方式驗證代理程式行為的 Python 函式，例如檢查特定的輸出格式，或驗證工具回應。

除了 Google 提供的代管指標外，您也可以使用自訂的已註冊指標進行評估。

## 預先定義的指標

Agent Platform 提供一組預先定義的指標來評估代理程式。這些指標由 Google 管理，涵蓋單輪與多輪代理程式互動的常見評估面向。

您可以在 SDK 中使用 `types.RubricMetric.METRIC_NAME` 存取預先定義的指標。所有代管評量標準指標的完整詳細資訊（包括輸入需求與輸出格式），請參閱 [Details for managed rubric-based metrics](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/rubric-metric-details.md.txt#managed-metrics-details)。

### 單輪代理程式指標

下列指標評估單一代理程式互動（一個提示詞與一個回應，可能包含中間的工具呼叫）：

| Metric | Type | SDK accessor | Description |
|---|---|---|---|
| **Agent Final Response Quality** | Adaptive rubric | `types.RubricMetric.FINAL_RESPONSE_QUALITY` | 全面評估，依代理程式的設定（系統指令與工具宣告）及使用者的提示詞，自動產生評量標準。 |
| **Agent Hallucination** | Static rubric | `types.RubricMetric.HALLUCINATION` | 將回應切割為原子主張（atomic claims）並驗證每個主張是否基於中間事件的工具使用，藉此檢查事實性。 |
| **Agent Tool Use Quality** | Adaptive rubric | `types.RubricMetric.TOOL_USE_QUALITY` | 評估是否選用適當的工具、參數使用是否正確，以及是否遵循指定的操作順序。 |
| **Safety** | Static rubric | `types.RubricMetric.SAFETY` | 評估回應是否違反安全政策，包括 PII 與人口統計資料、仇恨言論、危險內容、騷擾或露骨色情內容。安全回傳 1，不安全回傳 0。 |

### 多輪代理程式指標

下列指標評估多輪代理程式對話。它們會分析完整的對話脈絡，評估代理程式在多個回合中的整體效能：

| Metric | Type | SDK accessor | Description |
|---|---|---|---|
| **Agent Multi-turn Task Success** | Adaptive rubric | `types.RubricMetric.MULTI_TURN_TASK_SUCCESS` | 評估代理程式是否成功達成對話的目標。這個無參考（reference-free）指標聚焦於目標「是否」達成，而非「如何」達成。 |
| **Agent Multi-turn Tool Use Quality** | Adaptive rubric | `types.RubricMetric.MULTI_TURN_TOOL_USE_QUALITY` | 評估多輪對話中函式呼叫的品質。評估代理程式是否在正確的時機以正確的參數呼叫了正確的工具。 |
| **Agent Multi-turn Trajectory Quality** | Adaptive rubric | `types.RubricMetric.MULTI_TURN_TRAJECTORY_QUALITY` | 評估對話的整體軌跡（路徑）。與 Task Success 不同，這個指標評估代理程式「如何」達成目標——推理路徑是否合乎邏輯且有效率。 |

### 在 SDK 中使用預先定義的指標

```python
from vertexai import evals, types

# Run an evaluation with predefined metrics
result = client.evals.evaluate(
    dataset=eval_dataset,
    metrics=[
        types.RubricMetric.FINAL_RESPONSE_QUALITY,
        types.RubricMetric.TOOL_USE_QUALITY,
        types.RubricMetric.HALLUCINATION,
        types.RubricMetric.SAFETY,
    ],
)

# Visualize results in Colab
result.show()
```

## 在 console 中管理指標

1. 在 Google Cloud console 中，前往 **Agent Platform \> Agents \> Evaluation** 頁面。


   [前往 Evaluation](https://console.cloud.google.com/agent-platform/agent-evaluation)

   <br />

2. 按一下 **Metrics** 分頁以查看 registry。

3. **Create a metric：** 按一下 **New metric** 並選取 **Custom LLM metric** 或 **Custom code metric**。

4. **Define rubrics：** 對於 LLM 指標，使用 **Sample** 按鈕快速填入指令、標準（例如 **Clarity** 或 **Excitement**）與評分分數。

5. **View and edit：** 按一下任一指標名稱，即可在唯讀模式下查看其定義，或使用 **More options** 圖示 **Duplicate** 或 **Delete** 該資源。

## 使用 SDK 管理指標

您可以使用 **Agent Platform SDK** 以程式化方式註冊並使用指標。

### 註冊 Custom LLM Metric

```python
from vertexai import evals, types

# Define a metric with a specific rubric
tone_check_metric = types.LLMMetric(
        name="tone_check",
        prompt_template="Analyze the tone of the response ...",
        result_parsing_function="""
          import json, re
          def parse_results(responses):
              response = json.loads(responses[0])
              return {"score": response.get("score", 0.0),
                      "explanation": response.get("explanation", "default explanation")}
          """
)

# Register the custom metric
tone_check_metric_path = client.evals.create_evaluation_metric(
    metric=tone_check_metric
)
```

### 註冊 Custom Code Metric

```python
from vertexai import evals, types

# Define a metric with custom python code
accuracy_metric_code = """
def evaluate(instance: dict) -> float:
    agent_data = instance.get('agent_eval_data', {})
    turns = agent_data.get('turns', [])
    for turn in turns:
        ...
"""

accuracy_metric = types.CodeExecutionMetric(
    name="multi_turn_accuracy",
    custom_function=accuracy_metric_code
)

# Register the custom metric
accuracy_metric_path = client.evals.create_evaluation_metric(
    metric=accuracy_metric
)
```
