---
title: "評估代理程式"
original_title: "Evaluation agents"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/evaluation-agents"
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

建置並評估 Gen AI 模型之後，您可能會用該模型建置代理程式，例如聊天機器人。Gen AI 評估服務可讓您衡量代理程式針對您的使用情境完成任務與目標的能力。

## 總覽

您可以透過下列方式評估代理程式：

- **最終回應評估**：評估代理程式的最終輸出（無論代理程式是否達成目標）。

- **軌跡評估**：評估代理程式為得出最終回應所採取的路徑（工具呼叫序列）。

透過 Gen AI 評估服務，您可以在單一 Vertex AI SDK 查詢中觸發代理程式執行，並同時取得軌跡評估與最終回應評估的指標。

## 支援的代理程式

Gen AI 評估服務支援下列類別的代理程式：

| 支援的代理程式 | 說明 |
|---|---|
| 使用 Agent Runtime 範本建置的代理程式 | [Agent Runtime](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime.md.txt) 是 Google Cloud 平台，可讓您部署及管理代理程式。 |
| 使用 Agent Runtime 可自訂範本建置的 LangChain 代理程式 | [LangChain](https://www.langchain.com/) 是開放原始碼平台。 |
| 自訂代理程式函式 | 自訂代理程式函式是彈性的函式，接受代理程式的提示詞，並以字典形式傳回回應與軌跡。 |

## 為代理程式評估定義指標

為最終回應或軌跡評估定義您的指標：

### 最終回應評估

最終回應評估與模型回應評估採用相同的流程。詳情請參閱[定義評估指標](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/determine-eval.md.txt)。

### 軌跡評估

下列指標可協助您評估模型遵循預期軌跡的能力：

### 完全相符

若預測軌跡與參考軌跡完全相同，工具呼叫與順序皆一致，`trajectory_exact_match` 指標會傳回 1 分，否則為 0 分。

#### 指標輸入參數

| 輸入參數 | 說明 |
|---|---|
| `predicted_trajectory` | 代理程式為得出最終回應所使用的工具呼叫清單。 |
| `reference_trajectory` | 代理程式為滿足查詢所應採用的預期工具用法。 |

#### 輸出分數

| 值 | 說明 |
|---|---|
| 0 | 預測軌跡與參考軌跡不相符。 |
| 1 | 預測軌跡與參考軌跡相符。 |

### 依序相符

若預測軌跡包含參考軌跡的全部工具呼叫且順序相同，且可能包含額外的工具呼叫，`trajectory_in_order_match` 指標會傳回 1 分，否則為 0 分。

#### 指標輸入參數

| 輸入參數 | 說明 |
|---|---|
| `predicted_trajectory` | 代理程式為得出最終回應所使用的預測軌跡。 |
| `reference_trajectory` | 代理程式為滿足查詢所應採用的預期預測軌跡。 |

#### 輸出分數

| 值 | 說明 |
|---|---|
| 0 | 預測軌跡中的工具呼叫順序與參考軌跡不相符。 |
| 1 | 預測軌跡與參考軌跡相符。 |

### 任意順序相符

若預測軌跡包含參考軌跡的全部工具呼叫，但順序不限，且可能包含額外的工具呼叫，`trajectory_any_order_match` 指標會傳回 1 分，否則為 0 分。

#### 指標輸入參數

| 輸入參數 | 說明 |
|---|---|
| `predicted_trajectory` | 代理程式為得出最終回應所使用的工具呼叫清單。 |
| `reference_trajectory` | 代理程式為滿足查詢所應採用的預期工具用法。 |

#### 輸出分數

| 值 | 說明 |
|---|---|
| 0 | 預測軌跡未包含參考軌跡的全部工具呼叫。 |
| 1 | 預測軌跡與參考軌跡相符。 |

### 精確率

`trajectory_precision` 指標衡量預測軌跡中的工具呼叫，有多少確實與參考軌跡相關或符合參考軌跡。

精確率的計算方式如下：計算預測軌跡中有多少動作也出現在參考軌跡中，再將該數量除以預測軌跡的動作總數。

#### 指標輸入參數

| 輸入參數 | 說明 |
|---|---|
| `predicted_trajectory` | 代理程式為得出最終回應所使用的工具呼叫清單。 |
| `reference_trajectory` | 代理程式為滿足查詢所應採用的預期工具用法。 |

#### 輸出分數

| 值 | 說明 |
|---|---|
| \[0,1\] 範圍內的浮點數 | 分數越高，預測軌跡越精確。 |

### 召回率

`trajectory_recall` 指標衡量參考軌跡中的必要工具呼叫，有多少確實被納入預測軌跡。

召回率的計算方式如下：計算參考軌跡中有多少動作也出現在預測軌跡中，再將該數量除以參考軌跡的動作總數。

#### 指標輸入參數

| 輸入參數 | 說明 |
|---|---|
| `predicted_trajectory` | 代理程式為得出最終回應所使用的工具呼叫清單。 |
| `reference_trajectory` | 代理程式為滿足查詢所應採用的預期工具用法。 |

#### 輸出分數

| 值 | 說明 |
|---|---|
| \[0,1\] 範圍內的浮點數 | 分數越高，表示預測軌跡的召回率越好。 |

### 單一工具使用

`trajectory_single_tool_use` 指標檢查指標規格中指定的特定工具是否用於預測軌跡。它不檢查工具呼叫的順序或工具的使用次數，只檢查該工具是否存在。

#### 指標輸入參數

| 輸入參數 | 說明 |
|---|---|
| `predicted_trajectory` | 代理程式為得出最終回應所使用的工具呼叫清單。 |

#### 輸出分數

| 值 | 說明 |
|---|---|
| 0 | 工具不存在 |
| 1 | 工具存在。 |

此外，下列兩個代理程式效能指標會預設加入評估結果，您不需要在 `EvalTask` 中指定。

### `latency`

代理程式傳回回應所花的時間。

| 值 | 說明 |
|---|---|
| 浮點數 | 以秒計算。 |

### `failure`

布林值，說明代理程式呼叫是否發生錯誤或成功。

#### 輸出分數

| 值 | 說明 |
|---|---|
| 1 | 錯誤 |
| 0 | 已傳回有效回應 |

## 為代理程式評估準備資料集

為最終回應或軌跡評估準備您的資料集。

最終回應評估的資料結構與[模型回應評估](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/evaluation-dataset.md.txt)相似。

若要進行以運算為基礎的軌跡評估，您的資料集需要提供下列資訊：

| 輸入類型 | 輸入欄位內容 |
|---|---|
| `predicted_trajectory` | 代理程式為得出最終回應所使用的工具呼叫清單。 |
| `reference_trajectory`（`trajectory_single_tool_use metric` 不需要） | 代理程式為滿足查詢所應採用的預期工具用法。 |

## 評估資料集範例

下列範例顯示用於軌跡評估的資料集。請注意，除 `trajectory_single_tool_use` 外，所有指標都需要 `reference_trajectory`。

> [!NOTE]
> **注意：**範例資料集僅供示範之用，不應用於正式環境。

```python
reference_trajectory = [
# example 1
[
  {
    "tool_name": "set_device_info",
    "tool_input": {
        "device_id": "device_2",
        "updates": {
            "status": "OFF"
        }
    }
  }
],
# example 2
[
    {
      "tool_name": "get_user_preferences",
      "tool_input": {
          "user_id": "user_y"
      }
  },
  {
      "tool_name": "set_temperature",
      "tool_input": {
          "location": "Living Room",
          "temperature": 23
      }
    },
  ]
]

predicted_trajectory = [
# example 1
[
  {
    "tool_name": "set_device_info",
    "tool_input": {
        "device_id": "device_3",
        "updates": {
            "status": "OFF"
        }
    }
  }
],
# example 2
[
    {
      "tool_name": "get_user_preferences",
      "tool_input": {
          "user_id": "user_z"
      }
    },
    {
      "tool_name": "set_temperature",
      "tool_input": {
          "location": "Living Room",
          "temperature": 23
      }
    },
  ]
]

eval_dataset = pd.DataFrame({
    "predicted_trajectory": predicted_trajectory,
    "reference_trajectory": reference_trajectory,
})
```

## 匯入評估資料集

您可以以下列格式匯入資料集：

- 儲存在 Cloud Storage 中的 JSONL 或 CSV 檔案

- BigQuery 表格

- Pandas DataFrame

Gen AI 評估服務提供公開的範例資料集，示範如何評估代理程式。下列程式碼顯示如何從 Cloud Storage 值區匯入公開資料集：

```python
# dataset name to be imported
dataset = "on-device" # Alternatives: "customer-support", "content-creation"

# copy the tools and dataset file
!gcloud storage cp gs://cloud-ai-demo-datasets/agent-eval-datasets/{dataset}/tools.py .
!gcloud storage cp gs://cloud-ai-demo-datasets/agent-eval-datasets/{dataset}/eval_dataset.json .

# load the dataset examples
import json

eval_dataset = json.loads(open('eval_dataset.json').read())

# run the tools file
%run -i tools.py
```

其中 `dataset` 是下列其中一個公開資料集：

- `"on-device"`：On-Device Home Assistant，可控制居家裝置。
  此代理程式可協助處理這類查詢：「將臥室的空調排定在晚上 11 點到早上 8 點開啟，其餘時間關閉。」

- `"customer-support"`：Customer Support Agent。此代理程式可協助處理
  這類查詢：「你可以取消所有待處理的訂單，並升級所有未結案的支援票證嗎？」

- `"content-creation"`：Marketing Content Creation Agent。此代理程式可協助處理
  這類查詢：「將行銷活動 X 重新排定為 2024 年 12 月 25 日在社群媒體網站 Y 上的一次性活動，預算減少 50%。」

## 執行代理程式評估

執行軌跡評估或最終回應評估：

進行代理程式評估時，您可以像下列程式碼一樣混合使用回應評估指標與軌跡評估指標：

```python
single_tool_use_metric = TrajectorySingleToolUse(tool_name='tool_name')

eval_task = EvalTask(
    dataset=EVAL_DATASET,
    metrics=[
        "rouge_l_sum",
        "bleu",
        custom_trajectory_eval_metric, # custom computation-based metric
        "trajectory_exact_match",
        "trajectory_precision",
        single_tool_use_metric,
        response_follows_trajectory_metric # llm-based metric
    ],
)
eval_result = eval_task.evaluate(
    runnable=RUNNABLE,
)
```

### 指標自訂

您可以使用範本化介面或從零開始，自訂用於軌跡評估的以大型語言模型為基礎的指標，詳情請參閱
[定義評估指標](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/determine-eval.md.txt)。
以下是一個範本化範例：

```python
response_follows_trajectory_prompt_template = PointwiseMetricPromptTemplate(
    criteria={
        "Follows trajectory": (
            "Evaluate whether the agent's response logically follows from the "
            "sequence of actions it took. Consider these sub-points:\n"
            "  - Does the response reflect the information gathered during the trajectory?\n"
            "  - Is the response consistent with the goals and constraints of the task?\n"
            "  - Are there any unexpected or illogical jumps in reasoning?\n"
            "Provide specific examples from the trajectory and response to support your evaluation."
        )
    },
    rating_rubric={
        "1": "Follows trajectory",
        "0": "Does not follow trajectory",
    },
    input_variables=["prompt", "predicted_trajectory"],
)

response_follows_trajectory_metric = PointwiseMetric(
    metric="response_follows_trajectory",
    metric_prompt_template=response_follows_trajectory_prompt_template,
)
```

您也可以依下列方式，為軌跡評估或回應評估定義自訂的以運算為基礎的指標：

```python
def essential_tools_present(instance, required_tools = ["tool1", "tool2"]):
    trajectory = instance["predicted_trajectory"]
    tools_present = [tool_used['tool_name'] for tool_used in trajectory]
    if len(required_tools) == 0:
      return {"essential_tools_present": 1}
    score = 0
    for tool in required_tools:
      if tool in tools_present:
        score += 1
    return {
        "essential_tools_present": score/len(required_tools),
    }

custom_trajectory_eval_metric = CustomMetric(name="essential_tools_present", metric_function=essential_tools_present)
```

## 查看及解讀結果

進行軌跡評估或最終回應評估時，評估結果會如下顯示：

![代理程式評估指標表格](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/agent-evaluation.png)

評估結果包含下列資訊：

### 最終回應指標

### 執行個體層級結果

| 資料欄 | 說明 |
|---|---|
| response | 代理程式產生的最終回應。 |
| latency_in_seconds | 產生回應所花的時間。 |
| failure | 表示是否產生了有效回應。 |
| score | 依指標規格為回應計算出的分數。 |
| explanation | 指標規格中指定分數的說明。 |

### 匯總結果

| 資料欄 | 說明 |
|---|---|
| mean | 所有執行個體的平均分數。 |
| standard deviation | 所有分數的標準差。 |

### 軌跡指標

### 執行個體層級結果

| 資料欄 | 說明 |
|---|---|
| predicted_trajectory | 代理程式為得出最終回應所遵循的工具呼叫序列。 |
| reference_trajectory | 預期的工具呼叫序列。 |
| score | 依指標規格為預測軌跡與參考軌跡計算出的分數。 |
| latency_in_seconds | 產生回應所花的時間。 |
| failure | 表示是否產生了有效回應。 |

### 匯總結果

| 資料欄 | 說明 |
|---|---|
| mean | 所有執行個體的平均分數。 |
| standard deviation | 所有分數的標準差。 |

## Agent2Agent (A2A) 通訊協定

如果您正在建置多代理程式系統，我們強烈建議您參閱 [A2A Protocol](https://a2a-protocol.org/)。A2A Protocol 是開放標準，可讓 AI 代理程式之間無縫通訊與協作，不受其底層框架限制。此協定已由 [Google Cloud 於 2025 年 6 月捐贈給 Linux Foundation](https://developers.googleblog.com/en/google-cloud-donates-a2a-to-linux-foundation/)。如要使用 A2A SDK 或試用範例，請參閱 [GitHub 存放區](https://github.com/a2aproject/A2A)。

## 後續步驟

試用下列代理程式評估筆記本：

- [評估 Langraph 代理程式](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/evaluation/evaluating_langgraph_agent.ipynb)

- [評估 CrewAI 代理程式](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/evaluation/evaluating_crewai_agent.ipynb)

- [使用 Agent Engine 評估 Langchain 代理程式](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/agent-engine/evaluating_langchain_agent_engine_prebuilt_template.ipynb)

- [使用 Agent Engine 評估 LangGraph 代理程式](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/agent-engine/evaluating_langgraph_agent_engine_customized_template.ipynb)

- [使用 Agent Engine 評估 CrewAI 代理程式](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/agent-engine/evaluating_crewai_agent_engine_customized_template.ipynb)
