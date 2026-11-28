---
title: "模擬評估"
original_title: "Simulated evaluation"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/evaluation/evaluate-simulated"
lastmod: "2026-11-20T00:24:58+00:00"
---

## 事前準備

若要模擬並評估代理程式行為，請確認您已完成下列事項：

- **Create an agent version**：模擬需要您的代理程式設定的不可變快照，包括系統指令、工具與模型等。請確認您已在 [Agent Registry](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/agent-registry.md.txt) 中建立至少一個版本的代理程式。
- **Initialize the SDK**：若您打算以程式化方式執行模擬，請安裝 **Agent Platform SDK**，並依 [Evaluate your agents](https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/evaluation/evaluate-agents.md.txt) 的說明初始化用戶端。

模擬可讓您從零開始建立完整的評估套件，即使沒有現成的生產資料也沒問題。這個流程使用 LLM 自動產生測試案例，再扮演使用者來對您代理程式的多輪對話邏輯進行壓力測試。

## 兩步驟的模擬工作流程

測試新代理程式通常遵循兩階段流程：

1. **Generate Scenarios：** 依您代理程式的指令與工具定義，建立一組「test specs」資料集。

2. **Simulate Sessions：** 讓模擬使用者與您的代理程式互動來執行這些 specs，產生行為 **traces**。**trace** 是代理程式行為的事實性、不可變紀錄，包括模型輸入、回應與工具呼叫。

在第一個步驟中，系統會建立 **eval cases**。**eval case** 是定義代理程式任務的規格。每個案例由兩個元素組成：

- **Starting Prompt：** 使用者傳送給代理程式的第一則訊息。
- **Conversation Plan：** 給模擬使用者的隱藏「指令」，描述他們的目標，以及當代理程式提出某些問題時應如何反應。

在第二個步驟中，系統會以標準代理程式資料格式產生代理程式行為清單。

### 在 console 中產生情境

1. 在 Google Cloud console 中，前往 **Agent Platform \> Agents \> Evaluation** 頁面。


   [前往 Evaluation](https://console.cloud.google.com/agent-platform/agent-evaluation)

   <br />

2. 按一下 **New evaluation** 並選取 **Simulate sessions**。

3. 輸入 **Generation instruction** 來引導情境（例如「Generate scenarios where the user tries to book a flight but then changes their mind」）。

4. 檢視產生的表格。您可以編輯提示詞，或手動加入您自己的測試案例。

## 執行使用者模擬

情境產生後，**User Simulator** 會扮演使用者，推動對話進行。

### 使用者模擬設定

執行模擬時，您可以設定下列屬性：

- **Max Turn：** 多輪代理程式執行允許的最大呼叫次數。這個屬性讓我們能在代理程式與使用者模擬器陷入無止盡迴圈時，停止失控的對話。（預設值為 5）。
- **Model Name：** 用於為多輪代理程式執行模擬下一則使用者訊息的模型名稱。
- **Model Configuration：** 用於模擬使用者訊息的模型設定。

### SDK 範例：程式化模擬

您也可以使用 **Agent Platform SDK** 來啟動您的評估套件：

```python
# 1. Define agent
travel_agent = Agent(
    model="gemini-3-flash-preview",
    name='travel_agent',
    instruction='You are a travel expert, help users to find flights, book flights with flight ID',
    tools=[find_flights, book_flight],
)

# 2. Generate scenarios from agent info
travel_agent_info = types.evals.AgentInfo.load_from_agent(agent=travel_agent)

eval_dataset = client.evals.generate_conversation_scenarios(
    agent_info=travel_agent_info,
    config={
        "count": 5,
        "generation_instruction": "Generate scenarios where the user tries to book a flight.",
        "environment_context": "Today is Monday. I am located in San Francisco. Flights to Paris, New York, Tokyo, Chicago, Sydney, etc are available.",
    },
)

# 3. Simulate multi-turn interactions
eval_dataset_with_traces = client.evals.run_inference(
    agent=travel_agent,
    src=eval_dataset,
    config={
        "user_simulator_config": {
            "max_turn": 5
        }
    }
)
```
