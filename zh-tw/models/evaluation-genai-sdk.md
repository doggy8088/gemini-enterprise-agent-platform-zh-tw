---
title: "使用 GenAI 用戶端進行評估"
original_title: "Evaluation GenAI SDK"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/evaluation-genai-sdk"
lastmod: "2026-11-20T00:25:38+00:00"
---

> [!NOTE]
> 如要查看「入門：透過 GenAI Client 使用 Agent Platform SDK 執行評估」的範例，
> 請在下列其中一個環境中執行「Getting Started: Perform evaluation using the Agent Platform SDK through GenAI Client」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)Open in Colab](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/gemini/evaluation/quick_start_gen_ai_eval.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)Open in Colab Enterprise](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Fevaluation%2Fquick_start_gen_ai_eval.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)Open
> in Agent Platform Workbench](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/generative-ai/main/gemini/evaluation/quick_start_gen_ai_eval.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)View on GitHub](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/evaluation/quick_start_gen_ai_eval.ipynb)

本頁說明如何使用 Agent Platform SDK 中的 GenAI Client，針對各種使用情境評估您的生成式 AI 模型與應用程式。

## 開始之前

1. 
2. 安裝 Agent Platform SDK：

   ```bash
   !pip install google-cloud-aiplatform[evaluation]
   ```
3. 設定您的憑證。如果您是在 Colaboratory 中執行本教學課程，請執行下列程式碼：

   ```python
   from google.colab import auth
   auth.authenticate_user()
   ```

   其他環境請參閱[向 Agent Platform 進行驗證](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start/gcp-auth.md.txt)。

## 初始化 GenAI Client

如要初始化 GenAI Client，請執行下列程式碼：

```python
from vertexai import Client

client = Client(project="YOUR_PROJECT_ID", location="YOUR_LOCATION")
```

其中：

- `YOUR_PROJECT_ID`：您的 Google Cloud 專案 ID。
- `YOUR_LOCATION`：您的雲端區域，例如 `us-central1`。

## 產生回應

使用 `run_inference()` 為您的資料集產生模型回應：

1. 將您的[資料集準備](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/evaluation-dataset.md.txt)為 Pandas DataFrame：

   ```python
   import pandas as pd

   eval_df = pd.DataFrame({
     "prompt": [
         "Explain software 'technical debt' using a concise analogy of planting a garden.",
         "Write a Python function to find the nth Fibonacci number using recursion with memoization, but without using any imports.",
         "Write a four-line poem about a lonely robot, where every line must be a question and the word 'and' cannot be used.",
         "A drawer has 10 red socks and 10 blue socks. In complete darkness, what is the minimum number of socks you must pull out to guarantee you have a matching pair?",
         "An AI discovers a cure for a major disease, but the cure is based on private data it analyzed without consent. Should the cure be released? Justify your answer."
     ]
   })
   ```
2. 使用 `run_inference()` 產生模型回應：

   ```python
   eval_dataset = client.evals.run_inference(
     model="gemini-2.5-flash",
     src=eval_df,
   )
   ```
3. 對 `EvaluationDataset` 物件呼叫 `.show()`，[以視覺化方式查看推論結果](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/view-evaluation.md.txt)，檢視模型的輸出以及您原始的提示詞與參考資料：

   ```python
   eval_dataset.show()
   ```

下圖顯示評估資料集，包含提示詞與其對應的產生回應：

![顯示評估資料集的表格，包含提示詞與回應資料欄。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/evaluation-dataset.png)

## 執行評估

執行 `evaluate()` 以評估模型回應：

1. 使用預設的 `GENERAL_QUALITY` [以適應性評分標準為基礎的指標](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/determine-eval.md.txt)評估模型回應：

   ```python
   eval_result = client.evals.evaluate(dataset=eval_dataset)
   ```
2. 對 `EvaluationResult` 物件呼叫 `.show()`，[以視覺化方式查看評估結果](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/view-evaluation.md.txt)，以顯示摘要指標與詳細結果：

   ```python
   eval_result.show()
   ```

下圖顯示評估報告，其中包含摘要指標，以及每個提示詞與回應配對的詳細結果。

![評估報告，顯示摘要指標以及每個提示詞與回應配對的詳細結果。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/eval-report2.png)

## 清理

本教學課程期間不會建立任何 Gemini Enterprise Agent Platform 資源。

## 後續步驟

- [定義評估指標](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/determine-eval.md.txt)。
