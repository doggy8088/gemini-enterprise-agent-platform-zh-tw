---
title: "資料集"
original_title: "Datasets"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/datasets"
lastmod: "2026-11-20T00:25:16+00:00"
---

> [!NOTE]
> 如要查看多模態資料集的範例，
> 請在下列其中一個環境中執行「Multimodal Dataset Preview」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)在 Colab 中開啟](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/gemini/multimodal-dataset/intro_vertex_ai_multimodal_dataset.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)在 Colab Enterprise 中開啟](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Fmultimodal-dataset%2Fintro_vertex_ai_multimodal_dataset.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)在 Agent Platform Workbench 中開啟](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/generative-ai/main/gemini/multimodal-dataset/intro_vertex_ai_multimodal_dataset.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)在 GitHub 上查看](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/multimodal-dataset/intro_vertex_ai_multimodal_dataset.ipynb)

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

Agent Platform 上的多模態資料集可讓您為生成式 AI 建立、管理、共用及使用多模態資料集。多模態資料集提供以下主要功能：

- 您可以從 BigQuery、DataFrame 或 Cloud Storage 中的 JSONL 檔案載入資料集。

- 只需建立一次資料集，即可在不同作業類型間重複使用，例如[監督式微調](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/supervised-tuning.md.txt)與批次預測，避免資料重複與格式問題。

- 將所有生成式 AI 資料集集中存放在單一受管理的位置。

- 驗證結構定義與結構，並量化下游工作所需的資源，協助您在開始工作前發現錯誤並估算成本。

您可以透過 [Agent Platform SDK](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/python-sdk/use-sdk.md.txt) 或 [REST API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.datasets.md.txt) 使用多模態資料集。

多模態資料集是 [Agent Platform 受管理資料集](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/datasets/overview.md.txt)的一種。它與其他類型的受管理資料集有以下差異：

- 多模態資料集可包含任何模態的資料（文字、圖片、音訊、影片）。其他類型的受管理資料集僅適用於單一模態。
- 多模態資料集僅能用於 Agent Platform 上的生成式 AI 服務，例如使用生成模型的微調與批次預測。其他受管理資料集類型僅能用於 Agent Platform 預測模型。
- 多模態資料集支援額外的方法，例如 `assemble` 與 `assess`，用於預覽資料、驗證請求及估算成本。
- 多模態資料集儲存在 BigQuery 中，針對大型資料集進行了最佳化。

## 事前準備

1. [安裝並初始化 Agent Platform SDK for Python](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/install-sdk.md.txt)
2. 匯入下列程式庫並建立用戶端：

   ```python
   import agentplatform
   from agentplatform.types import (
       GeminiExample,
       GeminiRequestReadConfig,
       GeminiTemplateConfig,
   )

   # To use related features, such as tuning and batch prediction, you may also
   # need to import the Google Gen AI SDK:
   from google import genai
   from google.genai.types import Content, Part

   # Create a client for multimodal dataset operations.
   client = agentplatform.Client(project="PROJECT_ID", location="LOCATION")
   ```

## 建立資料集

您可以從不同來源建立多模態 [`dataset`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.datasets.md.txt)：

- 從 Pandas DataFrame

  ```python
  my_dataset = client.datasets.create_from_pandas(
      dataframe=my_dataframe,
      target_table_id=table_id    # optional
  )
  ```
- 從 [BigQuery DataFrame](https://docs.cloud.google.com/bigquery/docs/bigquery-dataframes-introduction.md.txt)：

  ```python
  my_dataset = client.datasets.create_from_bigframes(
      dataframe=my_dataframe,
      target_table_id=table_id    # optional
  )
  ```
- 從 BigQuery 資料表

  ```python
  my_dataset_from_bigquery = client.datasets.create_from_bigquery(
      bigquery_uri="bq://projectId.datasetId.tableId"
  )
  ```
- 從 BigQuery 資料表，使用 REST API

  ```bash
  curl -X POST \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT/locations/LOCATION/datasets" \
  -d '{
    "display_name": "TestDataset",
    "metadataSchemaUri": "gs://google-cloud-aiplatform/schema/dataset/metadata/multimodal_1.0.0.yaml",
    "metadata": {
      "inputConfig": {
        "bigquery_source": {
          "uri": "bq://projectId.datasetId.tableId"
        }
      }
    }
  }'
  ```
- 從 Cloud Storage 中的 JSONL 檔案。在下列範例中，JSONL 檔案包含已為 Gemini 格式化好的請求，因此不需要組裝。

  ```python
  my_dataset = client.datasets.create_from_gemini_request_jsonl(
    gcs_uri = gcs_uri_of_jsonl_file,
  )
  ```
- 從現有的多模態資料集

  ```python
  # Load dataset based on its name. This accepts a full resource name or a
  # dataset ID.
  same_dataset = client.datasets.get_multimodal_dataset(name=dataset_name)
  ```

## 建構並附加讀取設定

讀取設定（`GeminiRequestReadConfig`）定義如何將多模態資料集轉換為可傳遞給模型的格式。它包含一個範本，其中有預留位置，會在組裝期間以對應資料集欄位的值取代。執行微調或批次預測作業時必須提供讀取設定。

### Agent Platform SDK

1. 建構讀取設定。建構方式有兩種：

   - 使用 `GeminiRequestReadConfig.single_turn_template` 輔助方法：

   ```python
   read_config = GeminiRequestReadConfig.single_turn_template(
           prompt="This is the image: {image_uris}",
           response="{labels}",
           system_instruction='You are a botanical image classifier. Analyze the provided image '
                   'and determine the most accurate classification of the flower.'
                   'These are the only flower categories: [\'daisy\', \'dandelion\', \'roses\', \'sunflowers\', \'tulips\'].'
                   'Return only one category per image.'
   )
   ```
   - 從 `GeminiExample` 手動建構讀取設定，可實現更細緻的控制，例如多輪對話。下列程式碼範例還包含選用的註解程式碼，用於指定 `field_mapping`，讓您使用與資料集欄位名稱不同的預留位置名稱。例如：

   ```python
   # Define a GeminiExample
   gemini_example = GeminiExample(
     contents=[
         Content(role="user", parts=[Part.from_text(text="This is the image: {image_uris}")]),
         Content(role="model", parts=[Part.from_text(text="This is the flower class: {label}.")]),
         Content(role="user", parts=[Part.from_text(text="Your response should only contain the class label.")]),
         Content(role="model", parts=[Part.from_text(text="{label}")]),

         # Optional: If you specify a field_mapping, you can use different placeholder values. For example:
         # Content(role="user", parts=[Part.from_text(text="This is the image: {uri_placeholder}")]),
         # Content(role="model", parts=[Part.from_text(text="This is the flower class: {flower_placeholder}.")]),
         # Content(role="user", parts=[Part.from_text(text="Your response should only contain the class label.")]),
         # Content(role="model", parts=[Part.from_text(text="{flower_placeholder}")]),
     ],
     system_instruction=Content(
         parts=[
             Part.from_text(
                 text='You are a botanical image classifier. Analyze the provided image '
                 'and determine the most accurate classification of the flower.'
                 'These are the only flower categories: [\'daisy\', \'dandelion\', \'roses\', \'sunflowers\', \'tulips\'].'
                 'Return only one category per image.'
             )
         ]
     ),
   )

   # Construct the read config, specifying a map for the placeholders.
   read_config = GeminiRequestReadConfig(
       template_config=GeminiTemplateConfig(
           gemini_example=gemini_example,

           # Optional: Map the template placeholders to the column names of your dataset.
           # Not required if the template placeholders are column names of the dataset.
           # field_mapping={"uri_placeholder": "image_uris", "flower_placeholder": "labels"},
       ),
   )
   ```
2. 將讀取設定附加至資料集並保存變更：

   ```python
   my_dataset.set_read_config(read_config=read_config)
   my_dataset = client.datasets.update_multimodal_dataset(multimodal_dataset=my_dataset)
   ```

### REST

呼叫 [`patch`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.datasets/patch.md.txt) 方法，並以下列內容更新 `metadata` 欄位：

- BigQuery 資料表的 URI。對於從 BigQuery 資料表建立的資料集，這是您的來源 `bigquery_uri`。對於從其他來源（例如 JSONL 或 DataFrame）建立的資料集，這是資料複製目的地的 BigQuery 資料表。
- [`gemini_template_config`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/GeminiRequestReadConfig.md.txt#GeminiTemplateConfig)。

```bash
curl -X PATCH \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json" \
-d $'{
  "metadata": {
    "input_config": {
      "bigquery_source": {
        "uri": "bq://projectId.datasetId.tableId"
      }
    },
    "gemini_template_config_source": {
      "gemini_template_config": {
        "gemini_example": {
          "contents": [
            {
              "role": "user",
              "parts": [
                {
                  "text": "This is the image: {image_uris}"

                }
              ]
            },
            {
              "role": "model",
              "parts": [
                {
                  "text": "response"
                }
              ]
            }
          ]
        "systemInstruction": {
            "parts": [
                {
                    "text": "You are a botanical image classifier."
                }
            ]
          }
        }
      }
    }
  }
}' \
"https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/datasets/DATASET_ID?updateMask=metadata"
```

## （選用）組裝資料集

[`assemble`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.datasets/assemble.md.txt) 方法會套用讀取設定來轉換您的資料集，並將輸出儲存在新的 BigQuery 資料表中。這可讓您在資料傳遞給模型之前先預覽資料。

根據預設，系統會使用資料集附加的讀取設定，但您可以傳入 `gemini_request_read_config` 來覆寫預設行為。

### Agent Platform SDK

`assemble` 方法會回傳 `(table_id, dataframe)` 元組。傳入 `load_dataframe=True` 可同時將組裝後的資料表載入為 DataFrame 以供檢查。

```python
table_id, assembly = client.datasets.assemble(
    name=my_dataset.name,
    gemini_request_read_config=read_config,    # optional if attached to the dataset
    load_dataframe=True,
)

# Inspect the results
assembly.head()
```

### REST

```bash
curl -X POST \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json" \
"https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/datasets/DATASET_ID:assemble" \
-d '{}'
```

例如，假設您的多模態資料集包含下列資料：

| Row | image_uris | labels |
|---|---|---|
| 1 | gs://cloud-samples-data/ai-platform/flowers/daisy/1396526833_fb867165be_n.jpg | daisy |

接著，`assemble` 方法會建立一個名為 `table_id` 的新 BigQuery 資料表，其中每一列都包含[請求主體](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.publishers.models/streamGenerateContent.md.txt#request-body)。例如：

```json
{
  "contents": [
    {
      "parts": [
        {
          "text": "This is the image: "
        },
        {
          "fileData": {
            "fileUri": "gs://cloud-samples-data/ai-platform/flowers/daisy/1396526833_fb867165be_n.jpg",
            "mimeType": "image/jpeg"
          }
        }
      ],
      "role": "user"
    },
    {
      "parts": [
        {
          "text": "daisy"
        }
      ],
      "role": "model"
    }
  ],
  "systemInstruction": {
    "parts": [
      {
        "text": "You are a botanical image classifier. Analyze the provided image and determine the most accurate classification of the flower.These are the only flower categories: ['daisy', 'dandelion', 'roses', 'sunflowers', 'tulips'].Return only one category per image."
      }
    ]
  }
}
```

## 微調您的模型

您可以使用多模態資料集[微調 Gemini 模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/supervised-tuning/use.md.txt)。

### （選用）驗證資料集

評估資料集，檢查其中是否包含錯誤，例如資料集格式錯誤或模型錯誤。

### Agent Platform SDK

呼叫 `assess_tuning_validity()`。根據預設，系統會使用資料集附加的讀取設定，但您可以傳入 `gemini_request_read_config` 來覆寫預設行為。

```python
# Attach the read configuration to the dataset.
my_dataset.set_read_config(read_config=read_config)
my_dataset = client.datasets.update_multimodal_dataset(multimodal_dataset=my_dataset)

# Validation for tuning
validation = client.datasets.assess_tuning_validity(
    dataset_name=my_dataset.name,
    model_name="gemini-3.5-flash",
    dataset_usage="SFT_TRAINING"
)

# Inspect validation result
validation.errors
```

### REST

呼叫 `assess` 方法，並提供 [`TuningValidationAssessmentConfig`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.datasets/assess.md.txt#TuningValidationAssessmentConfig)。

```bash
curl -X POST \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json" \
"https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/datasets/DATASET_ID:assess" \
-d '{
  "tuningValidationAssessmentConfig": {
    "modelName": "projects/PROJECT_ID/locations/LOCATION/models/gemini-3.5-flash",
    "datasetUsage": "SFT_TRAINING"
  }
}'
```

### （選用）估算資源用量

評估資料集，取得微調作業的 token 數量與可計費字元數。

### Agent Platform SDK

呼叫 `assess_tuning_resources()`。

```python
# Resource estimation for tuning.
tuning_resources = client.datasets.assess_tuning_resources(
    dataset_name=my_dataset.name,
    model_name="gemini-3.5-flash"
)

print(tuning_resources)
# For example, TuningResourceUsageAssessmentResult(token_count=362688, billable_character_count=122000)
```

### REST

呼叫 `assess` 方法，並提供 [`TuningResourceUsageAssessmentConfig`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.datasets/assess.md.txt#TuningResourceUsageAssessmentConfig)。

```bash
curl -X POST \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json" \
"https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/datasets/DATASET_ID:assess" \
-d '{
  "tuningResourceUsageAssessmentConfig": {
    "modelName": "projects/PROJECT_ID/locations/LOCATION/models/gemini-3.5-flash"
  }
}'
```

### 執行微調作業

使用 Google Gen AI SDK 啟動微調作業，並傳入多模態資料集的資源名稱。資料集必須附加讀取設定。

### Google Gen AI SDK

```python
from google import genai
from google.genai.types import HttpOptions, CreateTuningJobConfig

genai_client = genai.Client(http_options=HttpOptions(api_version="v1"))

tuning_job = genai_client.tunings.tune(
  base_model="gemini-3.5-flash",
  # Pass the resource name of the Multimodal Dataset, not the dataset object
  training_dataset={
      "vertex_dataset_resource": my_multimodal_dataset.name
  },
  # Optional
  config=CreateTuningJobConfig(
      validation_dataset={
          "vertex_dataset_resource": my_multimodal_validation_dataset.name
      },
      tuned_model_display_name="Example tuning job"),
)
```

詳情請參閱[建立微調作業](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/supervised-tuning/use.md.txt#create_a_text_model_supervised_tuning_job)。

## 批次預測

您可以使用多模態資料集取得[批次預測](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/batch-inference.md.txt)。

### （選用）驗證資料集

評估資料集，檢查其中是否包含錯誤，例如資料集格式錯誤或模型錯誤。

### Agent Platform SDK

呼叫 `assess_batch_prediction_validity()`。根據預設，系統會使用資料集附加的讀取設定，但您可以傳入 `gemini_request_read_config` 來覆寫預設行為。

```python
# Attach the read configuration to the dataset.
my_dataset.set_read_config(read_config=read_config)
my_dataset = client.datasets.update_multimodal_dataset(multimodal_dataset=my_dataset)

# Validation for batch prediction
validation = client.datasets.assess_batch_prediction_validity(
    dataset_name=my_dataset.name,
    model_name="gemini-3.5-flash"
)

# Inspect validation result
validation.errors
```

### REST

呼叫 `assess` 方法，並提供 [`batchPredictionValidationAssessmentConfig`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.datasets/assess.md.txt#BatchPredictionValidationAssessmentConfig)。

```bash
curl -X POST \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json" \
"https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/datasets/DATASET_ID:assess" \
-d '{
  "batchPredictionValidationAssessmentConfig": {
    "modelName": "projects/PROJECT_ID/locations/LOCATION/models/gemini-3.5-flash",
  }
}'
```

### （選用）估算資源用量

評估資料集，取得作業的 token 數量。

### Agent Platform SDK

呼叫 `assess_batch_prediction_resources()`。

```python
batch_prediction_resources = client.datasets.assess_batch_prediction_resources(
    dataset_name=my_dataset.name,
    model_name="gemini-3.5-flash"
)

print(batch_prediction_resources)
# For example, BatchPredictionResourceUsageAssessmentResult(token_count=362688, audio_token_count=122000)
```

### REST

呼叫 `assess` 方法，並提供 [`batchPredictionResourceUsageAssessmentConfig`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.datasets/assess.md.txt#BatchPredictionResourceUsageAssessmentConfig)。

```bash
curl -X POST \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json" \
"https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/datasets/DATASET_ID:assess" \
-d '{
  "batchPredictionResourceUsageAssessmentConfig": {
    "modelName": "projects/PROJECT_ID/locations/LOCATION/models/gemini-3.5-flash"
  }
}'
```

### 執行批次預測作業

您可以傳入組裝輸出的 BigQuery`table_id`，使用多模態資料集進行批次預測：

### Google Gen AI SDK

```python
from google import genai
from google.genai.types import HttpOptions

# Attach the read configuration to the dataset.
my_dataset.set_read_config(read_config=read_config)
my_dataset = client.datasets.update_multimodal_dataset(multimodal_dataset=my_dataset)

# Assemble the dataset to get the assembled BigQuery table.
table_id, _ = client.datasets.assemble(name=my_dataset.name)

genai_client = genai.Client(http_options=HttpOptions(api_version="v1"))

job = genai_client.batches.create(
    model="gemini-3.5-flash",
    src=f"bq://{table_id}",
)
```

詳情請參閱[請求批次預測作業](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/batch-inference/new-job-from-bigquery.md.txt#submit)。

## 限制

- 多模態資料集僅能搭配生成式 AI 功能使用。它們無法搭配非生成式 AI 功能使用，例如 [AutoML 訓練](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/automl-training-overview.md.txt)與[自訂訓練](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/overview.md.txt)。

- 多模態資料集僅能搭配 Gemini 等 Google 模型使用。它們無法搭配第三方模型使用。

## 定價

當您微調模型或執行批次預測作業時，系統會就[生成式 AI 用量](https://cloud.google.com/gemini-enterprise-agent-platform/generative-ai/pricing)以及在 [BigQuery](https://cloud.google.com/bigquery/pricing) 中查詢資料集向您收費。

當您建立、組裝或評估多模態資料集時，系統會就在 [BigQuery](https://cloud.google.com/bigquery/pricing) 中儲存及查詢多模態資料集向您收費。具體而言，下列作業會使用這些基礎服務：

- `Create` 資料集

  - 從現有 BigQuery 資料表或 DataFrame 建立的資料集不會產生額外的儲存費用。這是因為我們使用[邏輯檢視表](https://docs.cloud.google.com/bigquery/docs/views-intro.md.txt)，而不是再儲存一份資料副本。
  - 從其他來源建立的資料集會將資料複製到新的 BigQuery 資料表，因而在 BigQuery 中產生儲存費用。例如，作用中邏輯儲存空間每月每 GiB $0.02。
- `Assemble` 資料集

  - 此方法會建立一個新的 BigQuery 資料表，其中包含模型請求格式的完整資料集，因而在 BigQuery 中產生儲存費用。例如，作用中邏輯儲存空間每月每 GiB $0.02。

  - 此方法也會讀取資料集一次，因而在 BigQuery 中產生查詢費用。例如，定價中的隨需運算，每 TiB $6.25。

- `Assess` 會讀取資料集一次，因而在 BigQuery 中產生查詢費用。例如，定價中的隨需運算，每 TiB $6.25。

使用[定價計算機](https://cloud.google.com/products/calculator)，根據您預估的用量產生費用估算。