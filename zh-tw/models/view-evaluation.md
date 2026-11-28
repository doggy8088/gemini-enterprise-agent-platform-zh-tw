---
title: "查看評估結果"
original_title: "View Evaluation"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/view-evaluation"
lastmod: "2026-11-20T00:25:09+00:00"
---

本頁說明如何在使用 Gen AI 評估服務執行模型評估後，查看並解讀模型評估結果。

## 查看評估結果

Gen AI 評估服務可讓您直接在開發環境（例如 Colab 或 Jupyter 筆記本）中視覺化呈現評估結果。`EvaluationDataset` 與 `EvaluationResult` 物件都提供的 `.show()` 方法，會算繪出互動式 HTML 報告供分析使用。

### 在資料集中視覺化呈現產生的評分標準

如果您執行 `client.evals.generate_rubrics()`，產生的 `EvaluationDataset` 物件會包含 `rubric_groups` 欄。您可以將這個資料集視覺化呈現，在執行評估前先檢查為每個提示詞產生的評分標準。

```python
# Example: Generate rubrics using a predefined method
data_with_rubrics = client.evals.generate_rubrics(
    src=prompts_df,
    rubric_group_name="general_quality_rubrics",
    predefined_spec_name=types.RubricMetric.GENERAL_QUALITY,
)

# Display the dataset with the generated rubrics
data_with_rubrics.show()
```

系統會顯示互動式表格，列出每個提示詞，以及為其產生的相關評分標準（巢狀置於 `rubric_groups` 欄中）：

![在資料集中視覺化呈現產生的評分標準](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/eval-dataset.png)

### 視覺化呈現推論結果

使用 `run_inference()` 產生回應後，您可以對產生的 `EvaluationDataset` 物件呼叫 `.show()`，將模型的輸出與原始提示詞及參照內容並列檢查。這在執行完整評估前先做快速品質檢查時非常實用：

```python
# First, run inference to get an EvaluationDataset
gpt_response = client.evals.run_inference(
    model='gpt-4o',
    src=prompt_df
)

# Now, visualize the inference results
gpt_response.show()
```

系統會顯示表格，列出每個提示詞、對應的參照內容（若有提供），以及新產生的回應：

![視覺化呈現推論結果](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/inference-results.png)

對於代理程式推論，系統也會顯示工作階段輸入（若有提供）與中間事件（若有產生）。

### 視覺化呈現評估報告

當您對 `EvaluationResult` 或 `EvaluationRun` 物件呼叫 `.show()` 時，報告會顯示下列區段：

- **摘要指標**：所有指標的彙總檢視，顯示整個資料集的平均分數與標準差。

- **詳細結果**：逐案細分，讓您可以檢查每個指標的提示詞、參照內容、候選回應，以及具體分數與說明。對於代理程式評估，詳細結果還包含顯示代理程式互動的追蹤記錄。如要進一步瞭解追蹤記錄，請參閱[追蹤代理程式](https://docs.cloud.google.com/agent-builder/agent-engine/manage/tracing)。

- **代理程式資訊（僅適用於代理程式評估）**：說明受評估代理程式的資訊，例如開發人員指令、代理程式說明與工具定義。

## 單一候選評估報告

對於單一模型評估，報告會詳列每個指標的分數：

```python
# First, run an evaluation on a single candidate
eval_result = client.evals.evaluate(
    dataset=eval_dataset,
    metrics=[
        types.RubricMetric.TEXT_QUALITY,
        types.RubricMetric.FLUENCY,
        types.Metric(name='rouge_1'),
    ]
)

# Visualize the detailed evaluation report
eval_result.show()
```

![評估報告](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/eval-report.png)

對於所有報告，您都可以展開 **View Raw JSON** 區段，檢查 Gemini 或 OpenAI Chat Completion API 格式等任何結構化格式的資料。

## 含判定結果的自適應評分標準評估報告

使用自適應評分標準指標時，結果會包含套用至回應的每個評分標準的通過或失敗判定結果與推理說明。

```python
eval_result = client.evals.evaluate(
    dataset=eval_dataset,
    metrics=[types.PrebuiltMetric.GENERAL_QUALITY],
)

eval_result.show()
```

視覺化呈現會顯示每個評分標準、其判定結果（Pass 或 Fail）與推理說明，巢狀置於每個案例的指標結果中。對於每個具體的評分標準判定結果，您可以展開卡片來查看原始 JSON 負載。這個 JSON 負載包含額外詳細資訊，例如完整的評分標準說明、評分標準類型、重要性，以及判定結果背後的詳細推理。

![含判定結果的自適應評分標準評估報告](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/verdict-report.png)

## 多候選比較報告

報告格式會依您評估的是單一候選還是比較多個候選而調整。對於多候選評估，報告會提供並列檢視，並在摘要表格中納入獲勝率或平手率計算。

```python
# Example of comparing two models
inference_result_1 = client.evals.run_inference(
    model="gemini-2.0-flash",
    src=prompts_df,
)
inference_result_2 = client.evals.run_inference(
   model="gemini-2.5-flash",
    src=prompts_df,
)

comparison_result = client.evals.evaluate(
    dataset=[inference_result_1, inference_result_2],
    metrics=[types.PrebuiltMetric.TEXT_QUALITY]
)

comparison_result.show()
```

![多候選比較報告](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/eval-comparison.png)
