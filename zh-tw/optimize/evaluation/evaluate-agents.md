---
title: "評估代理程式"
original_title: "Evaluate Agents"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/evaluation/evaluate-agents"
lastmod: "2026-11-20T00:25:24+00:00"
---

這項功能可讓您評估 AI 代理程式。您可以使用 [Gen AI 評估服務](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/evaluation-overview.md.txt)來衡量並提升代理程式的效能、安全性與品質。

<br />

## 評估類型

| 評估類型 | 使用案例 | 頻率 |
|---|---|---|
| **Rapid Evaluation** | 測試新的代理程式邏輯或模型變更。 | Frequent (Development) |
| **Test Case Evaluation** | 針對特定資料集進行迴歸測試。 | Scheduled (CI/CD) |
| **Online Monitoring** | 追蹤正式環境代理程式部署的品質。 | Continuous (Production) |

## 評估工作流程

您可以使用 **Google Cloud console** 或 **Agent Platform SDK** 來評估您的代理程式。

### Google Cloud console

<br />

如要為代理程式部署執行基本評估：

1. 在 Google Cloud 控制台中，前往 **Agent Platform \> Agents** 頁面。
2. 在左側導覽選單中，選取 **Deployments**，然後選取您的代理程式。

   [前往 Deployments](https://console.cloud.google.com/agent-platform/runtimes)
3. 選取 **Dashboard** 分頁標籤，然後選取 **Evaluation** 子區段。
4. 按一下 **New Evaluation**。
5. 依照提示定義您的測試案例並選取指標。
6. 按一下 **Run Evaluation**。

如需更詳細的指南，請參閱[執行離線評估](https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/evaluation/evaluate-offline.md.txt)或[使用線上監控器進行持續評估](https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/evaluation/evaluate-online.md.txt)。

### Agent Platform SDK

代理程式改進工作流程建立在 **Quality Flywheel** 之上，這是一個由評估、分析與最佳化組成的持續循環。您先評估代理程式的效能，分析結果以識別失敗叢集，然後最佳化您的提示詞或設定來處理這些問題。這個反覆進行的程序可協助您主動偵測並解決效能落差。

#### 事前準備

1. 安裝具備所需擴充功能的 **Agent Platform SDK**：

   ```bash
   pip install google-cloud-aiplatform[adk,evaluation]
   ```
2. 初始化 **Agent Platform SDK** 用戶端：

   ```python
   import vertexai
   from vertexai import Client

   client = Client(project="YOUR_PROJECT_ID", location="YOUR_LOCATION")
   ```

   其中：
   - `YOUR_PROJECT_ID`：您的 Google Cloud 專案 ID。
   - `YOUR_LOCATION`：您的雲端區域，例如 `us-central1`。

#### 1. 定義評估案例（User Simulation）

與其手動撰寫測試案例，不如使用 **User Simulation**，根據代理程式的指令產生合成的多輪對話計畫。

```python
# Generate scenarios from agent info
eval_dataset = client.evals.generate_conversation_scenarios(
    agent_info=my_agent_info,
    config={
        "count": 5,
        "generation_instruction": "Generate scenarios where a user asks for a refund.",
    },
)
```

如需進一步資訊，請參閱 [**Agent Platform SDK** 參考資料](https://docs.cloud.google.com/python/docs/reference/vertexai/latest/vertexai._genai.evals.Evals.md.txt#vertexai__genai_evals_Evals_generate_conversation_scenarios)。

#### 2. 執行推論

對您的代理程式執行評估案例，以擷取 **Traces**。

```python
# Generate behavior traces using a multi-turn user simulator
traces = client.evals.run_inference(
    agent=my_agent,
    src=eval_dataset,
    config={"user_simulator_config": {"max_turn": 5}}
)
```

#### 3. 計算指標（AutoRaters）

使用 **Multi-turn AutoRaters** 為擷取到的追蹤記錄評分。這些評分器會分析完整的對話歷史紀錄，以驗證指令遵循度與工具使用情形。

```python
# Evaluate the traces using multi-turn metrics
eval_result = client.evals.evaluate(
    traces=traces,
    metrics=[
        "MULTI_TURN_TASK_SUCCESS",
        "MULTI_TURN_TOOL_USE_QUALITY"
    ]
)
```

#### 4. 進行分析（Failure Clusters）

系統會自動將失敗的評估分組為 **Loss Clusters**，以識別關鍵的代理程式問題。

```python
# Identify the top failure patterns in the results
loss_clusters = client.evals.generate_loss_clusters(eval_result=eval_result)
```

#### 5. 最佳化代理程式

最後，使用 **Optimizer** 服務，根據失敗資料以程式化方式改進代理程式的系統指令或工具說明。

```python
# Automatically refine the system prompt to fix identified issues
optimize_result = client.optimizer.optimize(
    targets=["system_prompt"],
    benchmark=eval_result,
    tests=eval_dataset
)
```

<br />

<br />

## 後續步驟

- [執行離線評估](https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/evaluation/evaluate-offline.md.txt)
- [查看評估結果](https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/evaluation/view-results.md.txt)
- 進一步瞭解 [Gen AI 評估服務](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/evaluation-overview.md.txt)
