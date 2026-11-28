---
title: "查看評估結果"
original_title: "View Results"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/evaluation/view-results"
lastmod: "2026-11-20T00:24:58+00:00"
---

## 事前準備

如要查看及分析評估結果，請確保您已具備下列條件：

- 至少執行過一次評估，如 [Evaluate your agents](https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/evaluation/evaluate-agents.md.txt) 或 [Run offline evaluations](https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/evaluation/evaluate-offline.md.txt) 所述。
- 如果執行離線評估，已設定用於評估輸出的 **Cloud Storage** 值區。
- （選用）如果使用 SDK 擷取結果，請確保您的環境已通過驗證。

執行評估後，Agent Platform 提供診斷工具，協助您識別失敗的根本原因。您可以從三個層級分析結果：資訊主頁中的彙總趨勢、失敗叢集中的語意群組，以及個別追蹤記錄中的細部邏輯路徑。

## 線上監控器的評估資訊主頁

對於具有使用中 **Online Monitors** 的代理程式，您可以在資訊主頁中查看彙總效能趨勢：

1. 在 Google Cloud 控制台中，前往 **Agent Platform \> Agents** 頁面。
2. 在左側導覽選單中，選取 **Deployments**。
3. 選取您的代理程式。


   [前往 Deployments](https://console.cloud.google.com/agent-platform/runtimes)

   <br />

4. 按一下 **Dashboard** 分頁，然後選取 **Evaluation** 子區段。

- **Performance Trends：** 以視覺化方式呈現 **Task
  Success** 或 **Tool Use Quality** 等指標的分數如何隨不同的代理程式版本或時間範圍變化。
- **Zero State：** 對於沒有使用中 **Online Monitors** 的代理程式，這個檢視畫面會指出涵蓋範圍的缺口，並提供開始評估的行動呼籲。

## 使用 SDK 查看評估結果

您可以使用 **Agent Platform SDK** 以程式方式存取評估結果。
SDK 為 Colab
和 Jupyter 筆記本環境提供內建的互動式視覺化功能，可同時顯示彙總摘要指標
和逐案例的詳細結果。

執行評估後，在結果物件上呼叫 `.show()`，即可直接在筆記本中算繪互動式報告：

```python
from vertexai import evals, types

# Run an evaluation
result = client.evals.evaluate(
    dataset=eval_dataset,
    metrics=[
        types.RubricMetric.FINAL_RESPONSE_QUALITY,
        types.RubricMetric.TOOL_USE_QUALITY,
        types.RubricMetric.HALLUCINATION,
        types.RubricMetric.SAFETY,
    ],
)

# Visualize aggregate and per-case results in your notebook
result.show()
```

視覺化內容包括：

- **Summary metrics：** 所有評估案例的彙總分數，包括每個指標的平均分數與通過率。
- **Per-case results：** 個別評估案例的分數，您可以展開來檢查詳細結果。

以下範例顯示 `result.show()` 的摘要指標：

![Evaluation summary report showing mean scores and standard deviation for each metric.](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/optimize/evaluation/images/eval-summary-report.png "Evaluation summary report")

您可以展開個別評估案例，查看逐指標分數、評分標準判定與理由：

![Per-case evaluation results showing metric scores and individual rubric pass or fail verdicts with explanations.](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/optimize/evaluation/images/eval-case-result.png "Per-case evaluation results")

### 解讀評估結果

預先定義的指標會依指標類型以兩種格式傳回結果：

- **Adaptive rubric metrics** 會根據代理程式的設定與使用者的提示詞自動產生評分標準。每條評分標準都會獲得個別的 **Pass** 或 **Fail** 判定，並附上自然語言理由，說明評判 LLM 的推理。整體分數代表通過率——也就是獲得 **Pass** 判定的評分標準所佔的比例。
- **Static rubric metrics** 使用一組固定的評估準則。例如，Hallucination 會將回應切分為原子主張，並逐一對照工具使用證據進行檢查。Safety 會檢查 PII、仇恨言論、危險內容及其他政策違規情形。這些指標會傳回單一數值分數（0 到 1）。

## 識別並分流失敗

查看評估結果後，下一步是識別系統性的失敗模式，並加以分流以改善您的代理程式。Agent Platform
提供 **Automatic Loss Analysis**，它會分析來自評分標準型指標的通過或失敗訊號，
將失敗分類為預先定義的損失模式，
並將它們分組為語意叢集。這能協助您瞭解代理程式不只是*在哪些地方*失敗，還包括*為何*失敗以及*如何*失敗。

### 在控制台中存取失敗叢集

1. 前往 **Agent Platform \> Agents \> Evaluation** 頁面。
2. 選取 **Evaluations** 分頁。
3. 按一下已完成評估執行的名稱，開啟報告。
4. 如果評估偵測到叢集，它們會顯示在報告的 **Failure
   Clusters** 區段中。

### 使用 SDK 產生失敗叢集

您也可以使用
`generate_loss_clusters` 方法以程式方式產生失敗叢集：

```python
# Generate failure clusters from evaluation results
loss_clusters = client.evals.generate_loss_clusters(
    eval_result=result,
)

# Visualize the loss pattern analysis in your notebook
loss_clusters.show()
```

以下範例顯示 `loss_clusters.show()` 的損失模式分析：

![Loss pattern analysis report showing failure clusters grouped by category with example scenarios and rationales.](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/optimize/evaluation/images/eval-loss-clusters.png "Loss pattern analysis report")

### 損失模式分類法

自動損失分析會將每個失敗分類為一或多個預先定義的
損失模式。這些模式的設計力求具體且可付諸行動，
直接對應到您可以改善的代理程式特定領域。

有兩種預先定義的分類法，每種都對齊一個特定指標：

#### 代理程式任務成功分類法

此分類法搭配 **Agent Multi-turn Task Success** 指標
（`multi_turn_task_success_v1`）使用。它涵蓋幻覺、指令遵循、工具呼叫、工具輸出
處理與工具品質等方面的大層級代理程式行為失敗：

| Category | Loss pattern | Description |
|---|---|---|
| **Hallucination** | Hallucination of Action | 代理程式聲稱已完成某個動作，卻未執行必要的工具呼叫。 |
| **Hallucination** | Hallucination of Missing Information | 代理程式捏造使用者查詢或工具輸出中不存在的細節（例如某個值、事實或日期）。 |
| **Hallucination** | Hallucination of Tool or Capability | 代理程式聲稱擁有它實際上並不具備的工具或能力。 |
| **Instruction Following** | Constraint Violation | 代理程式執行了任務，卻違反使用者的明確限制（例如格式規則或負面限制）。 |
| **Instruction Following** | Futile Action (Under-Punting) | 代理程式採取了不相關的動作，而不是說明以現有工具無法完成該任務。 |
| **Instruction Following** | Incomplete Execution | 代理程式部分完成了任務，卻過早停止，或針對明確要求的步驟請求不必要的許可。 |
| **Instruction Following** | Over-Punting | 代理程式拒絕某項任務，聲稱它缺少某個工具或能力，但實際上它具備該工具或能力。 |
| **Tool Calling** | Incorrect Tool Selection | 代理程式從可用選項中選錯了工具。 |
| **Tool Calling** | Semantically Incorrect Tool Parameters | 工具呼叫在語法上有效，但參數值含有邏輯或語意錯誤。 |
| **Tool Calling** | Syntactically Incorrect Tool Call | 工具呼叫有語法錯誤、缺少必要參數，或引數值無效。 |
| **Tool Output Handling** | Incorrect Tool Output Processing | 代理程式收到有效的工具輸出，卻不正確地擷取、處理或解讀其中的資訊。 |
| **Tool Quality** | Insufficient Tool Output | 工具成功執行，卻傳回不足或缺少代理程式繼續處理所需的資料。 |
| **Tool Quality** | Tool Failure | 工具因基礎架構問題而失敗，例如驗證失敗、逾時或內部錯誤。 |

#### 工具使用品質分類法

此分類法搭配 **Agent Multi-turn Tool Use Quality** 指標
（`multi_turn_tool_use_quality_v1`）使用。它專門聚焦於工具呼叫
的正確性與工具回應的處理：

| Category | Loss pattern | Description |
|---|---|---|
| **Hallucination** | Hallucination of Parameter Value | 代理程式為某個參數捏造特定值，而該值並非由使用者提供，也無法從脈絡推導。 |
| **Hallucination** | Hallucination of Tool | 代理程式嘗試呼叫其已定義工具集中不存在的函式。 |
| **Tool Calling** | Failure to Set Parameter | 代理程式遺漏了滿足使用者限制所需的參數，導致採用非預期的預設值。 |
| **Tool Calling** | Incorrect Parameter Data Type | 代理程式為某個參數提供了錯誤資料類型的值（例如需要整數時卻提供字串）。 |
| **Tool Calling** | Incorrect Parameter Mapping | 代理程式將某個值指派給錯誤的參數（例如把開始日期與結束日期對調）。 |
| **Tool Calling** | Incorrect Parameter Value | 代理程式提供的參數值在邏輯或事實上不正確，或未套用必要的資料轉換。 |
| **Tool Calling** | Incorrect Tool Selection | 代理程式從可用工具集中選錯了函式。 |
| **Tool Calling** | Invalid Tool Call Syntax | 代理程式產生的函式呼叫含有語法錯誤，導致無法剖析或執行。 |
| **Tool Calling** | Non-Existent Parameter | 代理程式包含了工具簽章中未定義的參數引數。 |
| **Tool Calling** | Omission of Required Tool Call | 代理程式未執行必要的函式，無論是直接回答、略過複合請求的一部分，或略過某個前置步驟。 |
| **Tool Calling** | Under-Punting | 代理程式在應該以自然語言回應時（例如要求澄清，或拒絕超出範圍的請求）卻強制進行工具呼叫。 |
| **Tool Response** | Irrelevant Tool Response | 工具成功執行，卻傳回與使用者特定查詢無關的資料。 |
| **Tool Response** | Tool Error | 工具因外部問題（例如 API 中斷或權限無效）傳回明確的錯誤或失敗狀態。 |

### 建議的分流工作流程

使用下列工作流程，系統性地分流評估失敗：

1. **從摘要指標著手**，識別評估資料集中分數最低的指標。
2. **深入逐案例結果**，找出失敗的特定評估案例。
3. **產生失敗叢集**，識別各失敗之間的系統性損失模式。
4. **深入追蹤記錄**，找出失敗發生的確切回合或工具呼叫。在控制台中，前往 **Agent Platform \> Agents \> Deployments**，選取您的代理程式，然後開啟 **Traces** 分頁。選取一筆追蹤記錄，即可查看完整的對話記錄，以及模型輸入、工具呼叫與回應的確切順序。
5. **識別根本原因**——使用損失模式類別來判斷問題是提示詞問題、工具設定問題，還是資料問題。
6. **套用具針對性的修正**到代理程式的系統指令、工具定義或少樣本範例。
7. **重新執行評估**並比較分數，以驗證改善成果。
