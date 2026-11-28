---
title: "執行評估"
original_title: "Run evaluation"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/eval-python-sdk/run-evaluation"
lastmod: "2026-11-20T00:25:38+00:00"
---

您可以使用
[Agent Platform SDK for Python](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/python-sdk/use-python-sdk.md.txt)
的 [Gen AI Evaluation 模組](https://docs.cloud.google.com/python/docs/reference/vertexai/latest/vertexai.evaluation.md.txt)，
透過 Gen AI 評估服務 API 以程式化方式評估您的生成式語言模型與應用程式
。本頁說明如何使用 Agent Platform SDK 執行評估。請注意，大規模評估僅能
透過 REST API 進行。

## 事前準備

如要開始執行評估，請先完成下列先決條件。

### 安裝 Agent Platform SDK

如要從 Agent Platform SDK for Python 安裝 Gen AI Evaluation 模組，請執行下列指令：

```bash
!pip install -q google-cloud-aiplatform[evaluation]
```

詳情請參閱
[安裝 Agent Platform SDK for Python](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/install-sdk.md.txt)。

### 驗證 Agent Platform SDK

安裝 Agent Platform SDK for Python 後，您需要進行驗證。下列
主題說明在本機工作與在 Colaboratory 中工作時，如何向 Agent Platform SDK 驗證身分：

- 如果您在本機開發，請在您的本機環境中設定
  [應用程式預設憑證（ADC）](https://docs.cloud.google.com/docs/authentication/application-default-credentials.md.txt)：

  1. [安裝](https://docs.cloud.google.com/sdk/docs/install) Google Cloud CLI，然後
     執行下列指令將其[初始化](https://docs.cloud.google.com/sdk/docs/initialize.md.txt)：

     ```bash
     gcloud init
     ```
  2. 為您的 Google 帳戶建立本機驗證憑證：

     ```bash
     gcloud auth application-default login
     ```

     系統會顯示登入畫面。登入後，您的憑證會儲存在
     ADC 使用的本機憑證檔案中。詳情請參閱
     [為本機開發環境設定 ADC](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt)。
- 如果您在 Colaboratory 中工作，請在
  Colab 儲存格中執行下列指令進行驗證：

  ```python
  from google.colab import auth
  auth.authenticate_user()
  ```

  此指令會開啟一個視窗，讓您完成驗證。

### 瞭解服務帳戶

Gen AI 評估服務會使用[服務帳戶](https://docs.cloud.google.com/iam/docs/principals-overview.md.txt#service-account)
，向 [Gemini Enterprise Agent Platform 中的 Gemini API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start) 取得預測結果，
用於以模型為基礎的評估指標。此服務帳戶會在首次向 Gen AI 評估服務發出請求時
自動佈建。

| 名稱 | 說明 | 電子郵件地址 | 角色 |
|---|---|---|---|
| Agent Platform Rapid Eval Service Agent | 用於取得以模型為基礎之評估預測結果的服務帳戶。 | `service-PROJECT_NUMBER@gcp-sa-vertex-eval.iam.gserviceaccount.com` | `roles/aiplatform.rapidevalServiceAgent` |

與快速評估服務代理程式相關聯的權限如下：

| 角色 | 權限 |
|---|---|
| Vertex AI Rapid Eval Service Agent (`roles/aiplatform.rapidevalServiceAgent`) | `aiplatform.endpoints.predict` |

## 執行您的評估

使用 `EvalTask` 類別，針對下列用途執行評估：

- [以模型為基礎的指標](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/eval-python-sdk/run-evaluation.md.txt#metrics-model-based)

  - [使用現有範例](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/eval-python-sdk/run-evaluation.md.txt#metrics-examples)

  - [使用範本化介面](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/eval-python-sdk/run-evaluation.md.txt#metrics-template)

  - [從零定義指標](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/eval-python-sdk/run-evaluation.md.txt#metrics-freeform)

  - [評估翻譯模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/eval-python-sdk/run-evaluation.md.txt#translation)

- [以運算為基礎的指標](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/eval-python-sdk/run-evaluation.md.txt#metrics-computation)

- [大規模執行評估](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/eval-python-sdk/run-evaluation.md.txt#batch-eval)

- [其他指標自訂](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/eval-python-sdk/run-evaluation.md.txt#metrics-custom)

- [提高速率限制與配額](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/eval-python-sdk/run-evaluation.md.txt#increase-quota)

### `EvalTask` 類別

`EvalTask` 類別可協助您根據特定工作評估模型與應用程式。為了在生成式模型之間進行公平比較，您通常需要使用特定指標，針對固定的評估資料集反覆評估各種模型與提示詞範本。在單次評估執行中同時評估多項指標也很重要。

`EvalTask` 也與 [Gemini Enterprise Agent Platform 上的 Experiments](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/intro-vertex-ai-experiments.md.txt) 整合，協助您追蹤每次評估執行的設定與結果。Gemini Enterprise Agent Platform 上的 Experiments 有助於管理與解讀評估結果，讓您能做出明智的決策。

下列範例示範如何建立 `EvalTask` 類別的執行個體並執行評估：

```python
from vertexai.evaluation import (
    EvalTask,
    PairwiseMetric,
    PairwiseMetricPromptTemplate,
    PointwiseMetric,
    PointwiseMetricPromptTemplate,
    MetricPromptTemplateExamples,
)

eval_task = EvalTask(
    dataset=DATASET,
    metrics=[METRIC_1, METRIC_2, METRIC_3],
    experiment=EXPERIMENT_NAME,
)

eval_result = eval_task.evaluate(
    model=MODEL,
    prompt_template=PROMPT_TEMPLATE,
    experiment_run=EXPERIMENT_RUN,
)
```

## 使用以模型為基礎的指標執行評估

對於[以模型為基礎的指標](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/determine-eval.md.txt)，請使用 `PointwiseMetric` 與 `PairwiseMetric` 類別，定義符合您特定標準的指標。使用下列選項執行評估：

- [使用現有範例](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/eval-python-sdk/run-evaluation.md.txt#metrics-examples)

- [使用範本化介面](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/eval-python-sdk/run-evaluation.md.txt#metrics-template)

- [從零定義指標](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/eval-python-sdk/run-evaluation.md.txt#metrics-freeform)

### 使用以模型為基礎的指標範例

您可以直接使用 Agent Platform SDK 內建的常數 `Metric Prompt Template Examples`。或者，也可以修改這些範例，並納入自由格式的指標定義介面中。

涵蓋大多數主要用途的 Metric Prompt Template Examples 完整清單，請參閱[指標提示詞範本](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/eval-python-sdk/metrics-templates.md.txt)。

### 主控台

在 Colab Enterprise 筆記本中執行評估時，您可以直接從 Google Cloud 主控台存取指標提示詞範本。

1. 按一下您偏好的 [Gen AI 評估服務筆記本](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/evaluation-overview.md.txt#notebooks_for_evaluation_use_cases)連結。

2. 筆記本會在 GitHub 中開啟。按一下 **Open in Colab Enterprise**。如果對話框要求您啟用 API，請按一下 **Enable**。

3. 按一下側欄中的 **Gen AI Evaluation** 圖示。**Pre-built metric templates** 面板隨即開啟。

4. 選取 **Pointwise** 或 **Pairwise** 指標。

5. 按一下您要使用的指標，例如 **Fluency**。該指標的程式碼範例隨即出現。

6. 按一下 **Copy** 複製程式碼範例。您也可以視需要按一下 **Customize**，變更該指標的預設欄位。

7. 將程式碼範例貼到您的筆記本中。

### Agent Platform SDK

下列 Agent Platform SDK 範例示範如何使用 `MetricPromptTemplateExamples` 類別來定義您的指標：

```python
# View all the available examples of model-based metrics
MetricPromptTemplateExamples.list_example_metric_names()

# Display the metric prompt template of a specific example metric
print(MetricPromptTemplateExamples.get_prompt_template('fluency'))

# Use the pre-defined model-based metrics directly
eval_task = EvalTask(
    dataset=EVAL_DATASET,
    metrics=[MetricPromptTemplateExamples.Pointwise.FLUENCY],
)

eval_result = eval_task.evaluate(
    model=MODEL,
)

```

### 使用以模型為基礎的指標範本化介面

在 Agent Platform SDK 中使用 `PointwiseMetricPromptTemplate` 與 `PairwiseMetricPromptTemplate` 類別，填入 `Criteria` 與 `Rating Rubrics` 等欄位來自訂您的指標。某些欄位（例如 `Instruction`）在您未提供輸入時會被指派預設值。

您可以選擇性地指定 `input_variables`，這是供指標提示詞範本產生以模型為基礎之評估結果的輸入欄位清單。依預設，逐點指標會包含模型的 `response` 欄位，成對指標則會同時包含候選模型的 `response` 與 `baseline_model_response` 欄位。

如需其他資訊，請參閱[指標提示詞範本](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/eval-python-sdk/metrics-templates.md.txt#structure-template)中的「建構指標提示詞範本」一節。

```python
# Define a pointwise metric with two custom criteria
custom_text_quality = PointwiseMetric(
    metric="custom_text_quality",
    metric_prompt_template=PointwiseMetricPromptTemplate(
        criteria={
          "fluency": "Sentences flow smoothly and are easy to read, avoiding awkward phrasing or run-on sentences. Ideas and sentences connect logically, using transitions effectively where needed.",
          "entertaining": "Short, amusing text that incorporates emojis, exclamations and questions to convey quick and spontaneous communication and diversion.",
        },
        rating_rubric={
          "1": "The response performs well on both criteria.",
          "0": "The response is somewhat aligned with both criteria",
          "-1": "The response falls short on both criteria",
        },
        input_variables=["prompt"],
    ),
)

# Display the serialized metric prompt template
print(custom_text_quality.metric_prompt_template)

# Run evaluation using the custom_text_quality metric
eval_task = EvalTask(
    dataset=EVAL_DATASET,
    metrics=[custom_text_quality],
)
eval_result = eval_task.evaluate(
    model=MODEL,
)
```

### 使用以模型為基礎的指標自由格式 SDK 介面

如需更靈活地自訂指標提示詞範本，您可以使用接受直接字串輸入的自由格式介面，直接定義指標。

```python
# Define a pointwise multi-turn chat quality metric
pointwise_chat_quality_metric_prompt = """Evaluate the AI's contribution to a meaningful conversation, considering coherence, fluency, groundedness, and conciseness.
 Review the chat history for context. Rate the response on a 1-5 scale, with explanations for each criterion and its overall impact.

# Conversation History
{history}

# Current User Prompt
{prompt}

# AI-generated Response
{response}
"""

freeform_multi_turn_chat_quality_metric = PointwiseMetric(
    metric="multi_turn_chat_quality_metric",
    metric_prompt_template=pointwise_chat_quality_metric_prompt,
)

# Run evaluation using the freeform_multi_turn_chat_quality_metric metric
eval_task = EvalTask(
    dataset=EVAL_DATASET,
    metrics=[freeform_multi_turn_chat_quality_metric],
)
eval_result = eval_task.evaluate(
    model=MODEL,
)

```

## 評估翻譯模型

如要評估您的翻譯模型，在使用 Agent Platform SDK 時，您可以指定 [BLEU](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/determine-eval.md.txt#computation-metrics)、[MetricX](https://github.com/google-research/metricx) 或 [COMET](https://huggingface.co/Unbabel/wmt22-comet-da) 作為評估指標。

```python
#Prepare the dataset for evaluation.
sources = [
    "Dem Feuer konnte Einhalt geboten werden",
    "Schulen und Kindergärten wurden eröffnet.",
]

responses = [
    "The fire could be stopped",
    "Schools and kindergartens were open",
]

references = [
    "They were able to control the fire.",
    "Schools and kindergartens opened",
]

eval_dataset = pd.DataFrame({
    "source": sources,
    "response": responses,
    "reference": references,
})

# Set the metrics.

metrics = [
    "bleu",
    pointwise_metric.Comet(),
    pointwise_metric.MetricX(),
]

eval_task = evaluation.EvalTask(
    dataset=eval_dataset,
    metrics=metrics,
)
eval_result = eval_task.evaluate()

```

## 使用以運算為基礎的指標執行評估

您可以單獨使用[以運算為基礎的指標](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/determine-eval.md.txt#computation-metrics)，也可以與以模型為基礎的指標搭配使用。

```python
# Combine computation-based metrics "ROUGE" and "BLEU" with model-based metrics
eval_task = EvalTask(
    dataset=EVAL_DATASET,
    metrics=["rouge_l_sum", "bleu", custom_text_quality],
)
eval_result = eval_task.evaluate(
    model=MODEL,
)
```

## 大規模執行評估

如果您有大型評估資料集，或需要在正式環境中定期執行評估，可以使用 Gen AI 評估服務中的 `EvaluateDataset` API 來大規模執行評估。


在使用任何請求資料之前，
請先進行下列替換：

- <var class="edit" scope="PROJECT_NUMBER" translate="no">PROJECT_NUMBER</var>：您的[專案編號](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)。
- <var class="edit" scope="DATASET_URI" translate="no">DATASET_URI</var>：包含評估執行個體的 JSONL 檔案的 Cloud Storage 路徑。檔案中的每一行應代表一個執行個體，其鍵對應至 `metric_prompt_template` 中使用者定義的輸入欄位（適用於以模型為基礎的指標），或必要的輸入參數（適用於以運算為基礎的指標）。您只能指定一個 JSONL 檔案。下列範例是一行逐點評估執行個體：

      {"response": "The Roman Senate was filled with exuberance due to Pompey's defeat in Asia."}

- <var class="edit" scope="METRIC_SPEC" translate="no">METRIC_SPEC</var>：您用於評估的一個或多個[指標規格](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/evaluation.md.txt)。大規模執行評估時，您可以使用下列指標規格：`"pointwise_metric_spec"`、`"pairwise_metric_spec"`、`"exact_match_spec"`、`"bleu_spec"` 與 `"rouge_spec"`。
- <var class="edit" scope="METRIC_SPEC_FIELD_NAME" translate="no">METRIC_SPEC_FIELD_NAME</var>：您所選指標規格的必要欄位。例如 `"metric_prompt_template"`
- <var class="edit" scope="METRIC_SPEC_FIELD_CONTENT" translate="no">METRIC_SPEC_FIELD_CONTENT</var>：您所選指標規格的欄位內容。例如，您可以將下列欄位內容用於逐點評估：`"Evaluate the fluency of this sentence: {response}. Give score from 0 to
  1. 0 - not fluent at all. 1 - very fluent."`
- <var class="edit" scope="OUTPUT_BUCKET" translate="no">OUTPUT_BUCKET</var>：您要儲存評估結果的 Cloud Storage 值區名稱。


HTTP 方法與 URL：

```
POST https://us-central1-aiplatform.googleapis.com/v1beta1/projects/PROJECT_NUMBER/locations/us-central1/evaluateDataset
```


請求 JSON 主體：

```
{
  "dataset": {
    "gcs_source": {
      "uris": "DATASET_URI"
    }
  },
  "metrics": [
    {
      METRIC_SPEC: {
        METRIC_SPEC_FIELD_NAME: METRIC_SPEC_FIELD_CONTENT
      }
    }
  ],
  "output_config": {
    "gcs_destination": {
      "output_uri_prefix": "OUTPUT_BUCKET"
    }
  }
}
```

如要傳送您的請求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以您的使用者帳戶登入 `gcloud` CLI，或使用會自動為您登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來檢查目前的有效帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，
並執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://us-central1-aiplatform.googleapis.com/v1beta1/projects/PROJECT_NUMBER/locations/us-central1/evaluateDataset"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來檢查目前的有效帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，
並執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://us-central1-aiplatform.googleapis.com/v1beta1/projects/PROJECT_NUMBER/locations/us-central1/evaluateDataset" | Select-Object -Expand Content
```

您應該會收到類似下列的 JSON 回應。

#### 回應

```
{
  "name": "projects/PROJECT_NUMBER/locations/us-central1/operations/OPERATION_ID",
  "metadata": {
    "@type": "type.googleapis.com/google.cloud.aiplatform.v1beta1.EvaluateDatasetOperationMetadata",
    "genericMetadata": {
      "createTime": CREATE_TIME,
      "updateTime": UPDATE_TIME
    }
  },
  "done": true,
  "response": {
    "@type": "type.googleapis.com/google.cloud.aiplatform.v1beta1.EvaluateDatasetResponse",
    "outputInfo": {
      "gcsOutputDirectory": "gs://OUTPUT_BUCKET/evaluation_GENERATION_TIME"
    }
  }
}

```

您可以使用回應中收到的 <var translate="no">OPERATION_ID</var> 來查詢評估狀態：

```
curl -X GET \
  -H "Authorization: Bearer "$(gcloud auth application-default print-access-token) \
  -H "Content-Type: application/json; charset=utf-8" \
  "https://us-central1-aiplatform.googleapis.com/v1beta1/projects/PROJECT_NUMBER/locations/us-central1/operations/OPERATION_ID"
```

## 其他指標自訂

如果您需要進一步自訂指標，例如為以模型為基礎的指標選擇不同的評審模型，或定義新的以運算為基礎的指標，可以使用 Agent Platform SDK 中的 `CustomMetric` 類別。詳情請參閱下列筆記本：

> [!NOTE]
> 如需查看使用 Custom Metric 自備評審模型的範例，
> 請在下列任一環境中執行「Bring your own judge model using Custom Metric」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)在 Colab 中開啟](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/gemini/evaluation/evaltask_approach/bring_your_own_autorater_with_custom_metric.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)在 Colab Enterprise 中開啟](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Fevaluation%2Fevaltask_approach%2Fbring_your_own_autorater_with_custom_metric.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)在
> Agent Platform Workbench 中開啟](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/generative-ai/main/gemini/evaluation/evaltask_approach/bring_your_own_autorater_with_custom_metric.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)在 GitHub 上查看](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/evaluation/evaltask_approach/bring_your_own_autorater_with_custom_metric.ipynb)

> [!NOTE]
> 如需查看自備以運算為基礎的 Custom Metric 範例，
> 請在下列任一環境中執行「Bring your own computation-based Custom Metric」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)在 Colab 中開啟](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/gemini/evaluation/evaltask_approach/bring_your_own_computation_based_metric.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)在 Colab Enterprise 中開啟](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Fevaluation%2Fevaltask_approach%2Fbring_your_own_computation_based_metric.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)在
> Agent Platform Workbench 中開啟](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/generative-ai/main/gemini/evaluation/evaltask_approach/bring_your_own_computation_based_metric.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)在 GitHub 上查看](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/evaluation/evaltask_approach/bring_your_own_computation_based_metric.ipynb)

## 以更高的速率限制與配額執行以模型為基礎的評估

針對以模型為基礎的指標所發出的單一評估請求，會產生多個對 Agent Platform 中 Gemini API 的底層請求，並消耗評審模型的配額。在下列用途中，您應設定更高的評估服務速率限制：

- **資料量增加：** 如果您使用以模型為基礎的指標處理的資料量明顯增加，可能會達到每分鐘請求數（RPM）配額的預設值。提高配額可讓您處理更大的資料量，而不會發生效能下降或中斷。

- **更快的評估：** 如果您的應用程式需要更快的評估周轉時間，您可能需要更高的 RPM 配額。這對時間敏感的應用程式，或具有即時互動、評估延遲會影響使用者體驗的應用程式尤其重要。

- **複雜的評估工作：** 更高的 RPM 配額可確保您有足夠的容量，處理複雜工作或大量文字等需要大量資源的評估。

- **高使用者並行量：** 如果您預期專案中會有大量使用者同時請求以模型為基礎的評估與模型推論，較高的模型 RPM 限制對於避免瓶頸並維持回應速度至關重要。

如果您使用預設評審模型 `Gemini 2.5 Flash` 或更新的模型，建議您使用 [Provisioned Throughput](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput.md.txt) 來管理您的配額。

如要使用新的配額執行評估，請如下設定 `evaluation_service_qps` 參數：

```python
from vertexai.evaluation import EvalTask

# GEMINI_RPM is the requests per minute (RPM) quota for gemini-2.0-flash-001 in your region
# Evaluation Service QPS limit is equal to (gemini-2.0-flash-001 RPM / 60 sec / default number of samples)
CUSTOM_EVAL_SERVICE_QPS_LIMIT = GEMINI_RPM / 60 / 4

eval_task = EvalTask(
    dataset=DATASET,
    metrics=[METRIC_1, METRIC_2, METRIC_3],
)

eval_result = eval_task.evaluate(
    evaluation_service_qps=CUSTOM_EVAL_SERVICE_QPS_LIMIT,
    # Specify a retry_timeout limit for a more responsive evaluation run
    # the default value is 600 (in seconds, or 10 minutes)
    retry_timeout=RETRY_TIMEOUT,
)
```

如需配額與限制的詳細資訊，請參閱 [Gen AI 評估服務配額](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/quotas.md.txt#eval-quotas) 與 [Gen AI 評估服務 API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/evaluation.md.txt)。

## 後續步驟

- [查看您的評估結果](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/view-evaluation.md.txt)。

- 尋找[以模型為基礎的指標範本](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/metrics-templates.md.txt)。

- 試用
  [評估範例筆記本](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/evaluation-overview.md.txt#use_cases)。
