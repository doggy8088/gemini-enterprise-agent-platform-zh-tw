---
title: "教學課程：使用 Python SDK 執行評估"
original_title: "Tutorial: Perform evaluation using the Python SDK"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/eval-python-sdk/evaluation-quickstart"
lastmod: "2026-11-20T00:25:24+00:00"
---

# 教學課程：使用 Python SDK 執行評估

> [!NOTE]
> 如需查看使用 Agent Platform Python SDK 進行 Gen AI 評估服務的入門範例，
> 請在下列任一環境中執行「Getting Started with the Agent Platform Python SDK for Gen AI evaluation service」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)在 Colab 中開啟](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/gemini/evaluation/evaltask_approach/intro_to_gen_ai_evaluation_service_sdk.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)在 Colab Enterprise 中開啟](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Fevaluation%2Fevaltask_approach%2Fintro_to_gen_ai_evaluation_service_sdk.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)在
> Agent Platform Workbench 中開啟](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/generative-ai/main/gemini/evaluation/evaltask_approach/intro_to_gen_ai_evaluation_service_sdk.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)在 GitHub 上查看](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/evaluation/evaltask_approach/intro_to_gen_ai_evaluation_service_sdk.ipynb)

本頁說明如何使用 Agent Platform SDK for Python，透過 Gen AI 評估服務執行以模型為基礎的評估。

## 事前準備

1. 
2. 安裝附帶 Gen AI 評估服務相依項目的 Agent Platform SDK for Python：

   ```bash
   !pip install google-cloud-aiplatform[evaluation]
   ```
3. 設定您的憑證。如果您是在 Colaboratory 中執行本快速入門，請執行下列指令：

   ```python
   from google.colab import auth
   auth.authenticate_user()
   ```

   其他環境請參閱[向
   Agent Platform 驗證身分](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/authentication#client-libraries)。

## 匯入程式庫

匯入程式庫，並設定您的專案與位置。

```python
import pandas as pd

import vertexai
from vertexai.evaluation import EvalTask, PointwiseMetric, PointwiseMetricPromptTemplate
from google.cloud import aiplatform

PROJECT_ID = "PROJECT_ID"
LOCATION = "LOCATION"
EXPERIMENT_NAME = "EXPERIMENT_NAME"

vertexai.init(
    project=PROJECT_ID,
    location=LOCATION,
)
```

請注意，`EXPERIMENT_NAME` 只能包含小寫英數字元與連字號，最多 127 個字元。

## 依您的標準設定評估指標

下列指標定義會根據兩項標準評估大型語言模型產生的文字品質：`Fluency`（流暢度）與 `Entertaining`（趣味性）。這段程式碼使用這兩項標準定義了一個名為 `custom_text_quality` 的指標：

```python
custom_text_quality = PointwiseMetric(
    metric="custom_text_quality",
    metric_prompt_template=PointwiseMetricPromptTemplate(
        criteria={
            "fluency": (
                "Sentences flow smoothly and are easy to read, avoiding awkward"
                " phrasing or run-on sentences. Ideas and sentences connect"
                " logically, using transitions effectively where needed."
            ),
            "entertaining": (
                "Short, amusing text that incorporates emojis, exclamations and"
                " questions to convey quick and spontaneous communication and"
                " diversion."
            ),
        },
        rating_rubric={
            "1": "The response performs well on both criteria.",
            "0": "The response is somewhat aligned with both criteria",
            "-1": "The response falls short on both criteria",
        },
    ),
)
```

## 準備資料集

加入下列程式碼來準備您的資料集：

```python
responses = [
    # An example of good custom_text_quality
    "Life is a rollercoaster, full of ups and downs, but it's the thrill that keeps us coming back for more!",
    # An example of medium custom_text_quality
    "The weather is nice today, not too hot, not too cold.",
    # An example of poor custom_text_quality
    "The weather is, you know, whatever.",
]

eval_dataset = pd.DataFrame({
    "response" : responses,
})
```

## 使用您的資料集執行評估

執行評估：

```python
eval_task = EvalTask(
    dataset=eval_dataset,
    metrics=[custom_text_quality],
    experiment=EXPERIMENT_NAME
)

pointwise_result = eval_task.evaluate()

```

在 `metrics_table` Pandas DataFrame 中查看每個回應的評估結果：

```python
pointwise_result.metrics_table
```

## 清除資源


為避免您的 Google Cloud 帳戶因本頁所用資源而產生費用，請按照下列步驟操作。

刪除評估所建立的 `ExperimentRun`：

```python
aiplatform.ExperimentRun(
    run_name=pointwise_result.metadata["experiment_run"],
    experiment=pointwise_result.metadata["experiment"],
).delete()

```

## 後續步驟

- [定義您的評估指標](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/eval-python-sdk/determine-eval.md.txt)。

- [準備您的評估資料集](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/eval-python-sdk/evaluation-dataset.md.txt)。
