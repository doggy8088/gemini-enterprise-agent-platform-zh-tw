---
title: "執行評估"
original_title: "Run evaluation"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/run-evaluation"
lastmod: "2026-11-20T00:25:09+00:00"
---

本頁說明如何使用 Gen AI 評估服務，為您的生成式語言模型與應用程式執行評估。

## 事前準備

執行評估之前，請先完成下列先決條件：

### 安裝 Agent Platform SDK

如要從 Agent Platform SDK for Python 安裝 Gen AI Evaluation 模組，請執行下列指令：

```bash
!pip install -q google-cloud-aiplatform[evaluation]
```

如需更多資訊，請參閱
[安裝 Agent Platform SDK for Python](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/install-sdk.md.txt)。

### 驗證 Agent Platform SDK

安裝 Agent Platform SDK for Python 之後，您需要進行驗證。下列主題說明在本機工作與在 Colaboratory 中工作時，如何向 Agent Platform SDK 進行驗證：

- 若您在本機開發，請在您的本機環境中設定
  [Application Default Credentials (ADC)](https://docs.cloud.google.com/docs/authentication/application-default-credentials.md.txt)：

  1. [安裝](https://docs.cloud.google.com/sdk/docs/install) Google Cloud CLI，然後執行下列指令
     [初始化](https://docs.cloud.google.com/sdk/docs/initialize.md.txt)：

     ```bash
     gcloud init
     ```
  2. 為您的 Google 帳戶建立本機驗證憑證：

     ```bash
     gcloud auth application-default login
     ```

     系統會顯示登入畫面。登入後，您的憑證會儲存在 ADC 使用的本機憑證檔案中。如需更多資訊，請參閱
     [為本機開發環境設定 ADC](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt)。
- 若您在 Colaboratory 中工作，請在 Colab 儲存格中執行下列指令進行驗證：

  ```python
  from google.colab import auth
  auth.authenticate_user()
  ```

  此指令會開啟一個視窗，讓您完成驗證。

### 瞭解服務帳戶

Gen AI 評估服務會使用[服務帳戶](https://docs.cloud.google.com/iam/docs/principals-overview.md.txt#service-account)，從 [Gemini Enterprise Agent Platform 中的 Gemini API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start) 取得預測結果，用於以模型為基礎的評估指標。此服務帳戶會在第一次向 Gen AI 評估服務發出請求時自動佈建。

| Name | Description | Email address | Role |
|---|---|---|---|
| Agent Platform Rapid Eval Service Agent | 用於取得以模型為基礎之評估預測結果的服務帳戶。 | `service-PROJECT_NUMBER@gcp-sa-vertex-eval.iam.gserviceaccount.com` | `roles/aiplatform.rapidevalServiceAgent` |

與快速評估服務代理程式相關聯的權限如下：

| Role | Permissions |
|---|---|
| Vertex AI Rapid Eval Service Agent (`roles/aiplatform.rapidevalServiceAgent`) | `aiplatform.endpoints.predict` |

## 執行評估

Gen AI 評估服務使用下列以用戶端為基礎的流程執行評估：

1. `run_inference()`：針對一組給定的提示詞，從您的模型產生回應。

2. `evaluate()`：針對產生的回應計算指標。

```python
eval_dataset = client.evals.run_inference(
    model="gemini-2.5-flash",
src="gs://vertex-evaluation-llm-dataset-us-central1/genai_eval_sdk/test_prompts.jsonl",
)
eval_dataset.show()

eval_result = client.evals.evaluate(
    dataset=eval_dataset,
    metrics=[
        types.RubricMetric.TEXT_QUALITY,
        types.RubricMetric.QUESTION_ANSWERING_QUALITY,
        types.Metric(name='bleu'),
        types.Metric(name='rouge_1'),
    ]
)
eval_result.show()
```

如要在單一評估中分析多個 AI 模型或系統的效能，請為每個候選模型各產生一份回應，並以清單形式傳入 `evaluate()` 方法：

```python
inference_result_1 = client.evals.run_inference(
    model="gemini-2.0-flash",
    src=prompts_df,
)
inference_result_2 = client.evals.run_inference(
    model="gemini-2.5-flash",
    src=prompts_df,
)

# Compare the responses against each other
comparison_result = client.evals.evaluate(
    dataset=[inference_result_1, inference_result_2],
    metrics=[
        types.RubricMetric.TEXT_QUALITY,
        types.RubricMetric.INSTRUCTION_FOLLOWING,
    ]
)

comparison_result.show()
```

### 檢視或重複使用產生的評分標準以進行評估

如要預先產生調適型評分標準（adaptive rubrics）並在評估前檢視，或重複使用先前產生的評分標準，請使用下列程式碼：

```python
# Step 1. Generate rubrics
# Rubrics would be saved in a group named "general_quality_rubrics".
data_with_rubrics = client.evals.generate_rubrics(
    src=prompts_df,
    rubric_group_name="general_quality_rubrics",
    predefined_spec_name=types.RubricMetric.GENERAL_QUALITY,
)

# Step 2. Run Inference
eval_dataset = client.evals.run_inference(
    model=inference_model,
    src=data_with_rubrics,
)

# Step 3. Evaluate with provided rubrics
# The group of rubric named "general_quality_rubrics" will be used for evaluation.
eval_result = client.evals.evaluate(
    dataset=eval_dataset,
    metrics=[types.RubricMetric.GENERAL_QUALITY(
      rubric_group_name="general_quality_rubrics",
    )],
)
```

- `generate_rubrics()`：以與指標搭配的預先定義工作流程產生評分標準。

- `run_inference()`：針對一組給定的提示詞，從您的模型產生回應。

- `evaluate()`：依據提供的評分標準驗證回應。

### 非同步與大規模評估

對於大型資料集，Gen AI 評估服務提供非同步、長時間執行的批次評估方法。這非常適合不需要立即取得結果、希望卸載運算工作的情境。

`batch_evaluate()` 方法會傳回一個作業物件，您可以輪詢該物件來追蹤進度。其參數與 `evaluate()` 方法相容。

```python
GCS_DEST_BUCKET = "gs://your-gcs-bucket/batch_eval_results/"

inference_result_saved = client.evals.run_inference(
    model="gemini-2.5-flash",
    src=prompts_df,
    config={'dest': GCS_DEST_BUCKET}
)
print(f"Eval dataset uploaded to: {inference_result_saved.gcs_source}")

batch_eval_job  = client.evals.batch_evaluate(
   dataset = inference_result_saved,
   metrics = [
        types.RubricMetric.FLUENCY,
        types.RubricMetric.COHERENCE,
        types.Metric(name='rouge_1'),
        types.Metric(name='bleu'),
    ],
   dest=GCS_DEST_BUCKET
)
```

### 評估第三方模型

您可以將模型名稱字串傳入 `run_inference` 方法，使用 Gen AI 評估服務評估並比較 OpenAI 等供應商的模型。Gen AI 評估服務會使用 `litellm` 程式庫呼叫模型 API。

請務必將所需的 API 金鑰設定為環境變數（例如 `OPENAI_API_KEY`）：

```python
import os

# Set your third-party model API key
os.environ['OPENAI_API_KEY'] = 'YOUR_OPENAI_API_KEY'

# Run inference on an OpenAI model
gpt_response = client.evals.run_inference(
    model='gpt-4o',
    src=prompt_df
)

# You can now evaluate the responses
eval_result = client.evals.evaluate(
    dataset=gpt_response,
    metrics=[types.RubricMetric.TEXT_QUALITY]
)

eval_result.show()
```

## 後續步驟

- [查看您的評估結果](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/view-evaluation.md.txt)。
