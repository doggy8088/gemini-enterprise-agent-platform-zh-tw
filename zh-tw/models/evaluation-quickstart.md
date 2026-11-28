---
title: "教學課程：使用 Python SDK 執行評估"
original_title: "Tutorial: Perform evaluation using the Python SDK"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/evaluation-quickstart"
lastmod: "2026-11-20T00:24:58+00:00"
---

# 教學課程：使用 Python SDK 執行評估

> [!NOTE]
> 如要查看 Getting started with the Agent Platform Python SDK for Gen AI evaluation service 的範例，
> 請在下列任一環境中執行「Getting Started with the Agent Platform Python SDK for Gen AI evaluation service」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)Open in Colab](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/gemini/evaluation/evaltask_approach/intro_to_gen_ai_evaluation_service_sdk.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)Open in Colab Enterprise](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Fevaluation%2Fevaltask_approach%2Fintro_to_gen_ai_evaluation_service_sdk.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)Open
> in Agent Platform Workbench](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/generative-ai/main/gemini/evaluation/evaltask_approach/intro_to_gen_ai_evaluation_service_sdk.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)View on GitHub](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/evaluation/evaltask_approach/intro_to_gen_ai_evaluation_service_sdk.ipynb)

本頁說明如何使用 Agent Platform SDK for Python，透過 Gen AI 評估服務執行以模型為基礎的評估。

## 事前準備

1. 
2. 安裝附 Gen AI 評估服務相依項的 Agent Platform SDK for Python：

   ```bash
   !pip install google-cloud-aiplatform[evaluation]
   ```
3. 設定你的憑證。如果你是在 Colaboratory 中執行本快速入門，請執行下列程式碼：

   ```python
   from google.colab import auth
   auth.authenticate_user()
   ```

   其他環境請參閱[向 Agent Platform 進行驗證](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/authentication#client-libraries)。

## 匯入程式庫

匯入你的程式庫，並設定專案與位置。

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

## 依你的標準設定評估指標

下列指標定義會依兩個標準評估大型語言模型產生的文字品質：`Fluency` 與 `Entertaining`。程式碼使用這兩個標準定義了一個名為 `custom_text_quality` 的指標：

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

加入下列程式碼來準備你的資料集：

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

## 以你的資料集執行評估

執行評估：

```python
eval_task = EvalTask(
    dataset=eval_dataset,
    metrics=[custom_text_quality],
    experiment=EXPERIMENT_NAME
)

pointwise_result = eval_task.evaluate()

```

在 `metrics_table` Pandas DataFrame 中查看每個回覆的評估結果：

```python
pointwise_result.metrics_table
```

## 清理


如要避免本頁使用的資源向你的 Google Cloud 帳戶收費，請按照下列步驟操作。

刪除評估所建立的 `ExperimentRun`：

```python
aiplatform.ExperimentRun(
    run_name=pointwise_result.metadata["experiment_run"],
    experiment=pointwise_result.metadata["experiment"],
).delete()

```

## 後續步驟

- [定義你的評估指標](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/determine-eval.md.txt)。

- [準備你的評估資料集](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/evaluation-dataset.md.txt)。
