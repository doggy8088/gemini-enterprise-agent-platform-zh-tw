---
title: "評估評審模型"
original_title: "Evaluate judge model"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/evaluate-judge-model"
lastmod: "2026-11-20T00:25:16+00:00"
---

對於以模型為基礎的指標，Gemini Enterprise Agent Platform Evals 會使用已設定並以提示詞引導為評審模型的基礎模型（例如 Gemini）來評估您的模型。如果您想進一步瞭解評審模型，*進階評審模型自訂系列*介紹了可用來評估與設定評審模型的其他工具。

基本評估工作流程請參閱 [Gen AI 評估快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/evaluation-quickstart.md.txt)。*進階評審模型自訂系列*包含下列頁面：

1. 評估評審模型（本頁）
2. [設定評審模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/configure-judge-model.md.txt)

## 總覽

使用人類評審來評估大型語言模型（LLM）既昂貴又耗時。使用評審模型是評估 LLM 更具擴充性的方式。Gen AI
評估會使用經過設定的 Gemini
模型作為評審模型，並搭配可自訂的提示詞，針對各種用途評估您的
模型。

下列各節說明如何針對您的理想用途評估自訂的評審模型。

## 準備資料集

如要評估以模型為基礎的指標，請準備一份以人類評分為真實基準（ground truth）的評估資料集。目標是將以模型為基礎的指標所產生的分數與人類評分相互比較，確認以模型為基礎的指標是否具備符合您用途的理想品質。

- 對於 `PointwiseMetric`，請在資料集中準備 `{metric_name}/human_rating` 欄位，作為以模型為基礎的指標所產生之 `{metric_name}/score` 結果的真實基準。

- 對於 `PairwiseMetric`，請在資料集中準備 `{metric_name}/human_pairwise_choice` 欄位，作為以模型為基礎的指標所產生之 `{metric_name}/pairwise_choice` 結果的真實基準。

請使用下列資料集結構描述：

| 以模型為基礎的指標 | 人類評分欄位 |
|---|---|
| `PointwiseMetric` | {metric_name}/human_rating |
| `PairwiseMetric` | {metric_name}/human_pairwise_choice |

## 可用指標

對於只傳回 2 種分數（例如 0 與 1）的 `PointwiseMetric`，以及只有 2 種偏好類型（Model A 或 Model B）的 `PairwiseMetric`，可使用下列指標：

| 指標 | 計算方式 |
|---|---|
| 2 類別平衡準確率 | \\( (1/2)\*(True Positive Rate + True Negative Rate) \\) |
| 2 類別平衡 f1 分數 | \\( ∑_{i=0,1} (cnt_i/sum) \* f1(class_i) \\) |
| 混淆矩陣 | 使用 `confusion_matrix` 與 `confusion_matrix_labels` 欄位來計算真陽性率（TPR）、真陰性率（TNR）、假陽性率（FPR）與假陰性率（FNR）等指標。例如，下列結果： ``` confusion_matrix = [[20, 31, 15], [10, 11,  3], [ 3,  2,  2]] confusion_matrix_labels = ['BASELINE', 'CANDIDATE', 'TIE'] ``` 可轉換為下列混淆矩陣： ``` BASELINE |  CANDIDATE | TIE BASELINE.    20         31        15 CANDIDATE.   10         11         3 TIE.         3           2         2 | ``` |

對於傳回超過 2 種分數（例如 1 到 5）的 `PointwiseMetric`，以及具有超過 2 種偏好類型（Model A、Model B 或 Tie）的 `PairwiseMetric`，可使用下列指標：

| 指標 | 計算方式 |
|---|---|
| 多類別平衡準確率 | \\( (1/n) \*∑_{i=1...n}(recall(class_i)) \\) |
| 多類別平衡 f1 分數 | \\( ∑_{i=1...n} (cnt_i/sum) \* f1(class_i) \\) |

其中：

- \\( f1 = 2 \* precision \* recall / (precision + recall) \\)

  - \\( precision = True Positives / (True Positives + False Positives) \\)

  - \\( recall = True Positives / (True Positives + False Negatives) \\)

- \\( n \\)：類別數量

- \\( cnt_i \\)：真實基準資料中 \\( class_i \\) 的數量

- \\( sum \\)：真實基準資料中的元素數量

如要計算其他指標，您可以使用開放原始碼程式庫。

## 評估以模型為基礎的指標

下列範例會先以自訂的流暢度定義更新以模型為基礎的指標，再評估該指標的品質。

```python
from vertexai.preview.evaluation import {
   AutoraterConfig,
   PairwiseMetric,
}
from vertexai.preview.evaluation.autorater_utils import evaluate_autorater


# Step 1: Prepare the evaluation dataset with the human rating data column.
human_rated_dataset = pd.DataFrame({
  "prompt": [PROMPT_1, PROMPT_2],
    "response": [RESPONSE_1, RESPONSE_2],
  "baseline_model_response": [BASELINE_MODEL_RESPONSE_1, BASELINE_MODEL_RESPONSE_2],
    "pairwise_fluency/human_pairwise_choice": ["model_A", "model_B"]
})

# Step 2: Get the results from model-based metric
pairwise_fluency = PairwiseMetric(
    metric="pairwise_fluency",
    metric_prompt_template="please evaluate pairwise fluency..."
)

eval_result = EvalTask(
    dataset=human_rated_dataset,
    metrics=[pairwise_fluency],
).evaluate()

# Step 3: Calibrate model-based metric result and human preferences.
# eval_result contains human evaluation result from human_rated_dataset.
evaluate_autorater_result = evaluate_autorater(
  evaluate_autorater_input=eval_result.metrics_table,
  eval_metrics=[pairwise_fluency]
)
```

## 後續步驟

- [設定您的評審模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/configure-judge-model.md.txt)
