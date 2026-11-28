---
title: "以運算為基礎的評估管線"
original_title: "Computation-based Eval Pipeline"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/computation-based-eval-pipeline"
lastmod: "2026-11-20T00:25:16+00:00"
---

> [!NOTE]
> **注意：** 如需最新的以運算為基礎的評估功能，請參閱[定義您的指標](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/determine-eval.md.txt#computation-metrics)。

您可以在 Gemini Enterprise Agent Platform 上評估基礎模型與您微調後的生成式
AI 模型的效能。系統會使用一組指標，針對您提供的評估資料集來
評估模型。本頁說明透過評估管線服務進行的
以運算為基礎的模型評估如何運作、如何建立與格式化評估資料集，以及如何使用
Google Cloud 主控台、Agent Platform API 或
Agent Platform SDK for Python 執行評估。

## 以運算為基礎的模型評估如何運作

如要評估模型的效能，您首先要建立一個包含提示詞與基準真值配對的評估資料集。
在每個配對中，提示詞是您想評估的輸入，基準真值則是該
提示詞的理想回應。評估期間，評估
資料集每個配對中的提示詞會傳遞給模型以產生輸出。模型生成的
輸出與評估資料集中的基準真值，會用來計算
評估指標。

評估所用的指標類型，取決於您要評估的
工作。下表列出支援的工作，以及用來評估每項工作的指標：

| 工作 | 指標 |
|---|---|
| Classification | Micro-F1, Macro-F1, Per class F1 |
| Summarization | ROUGE-L |
| Question answering | Exact Match |
| Text generation | BLEU, ROUGE-L |

## 支援的模型

下列模型支援模型評估：

- **`text-bison`**：基礎版本與微調版本。

- **Gemini**：分類以外的所有工作。

## 準備評估資料集

用於模型評估的評估資料集，包含與您想評估的工作相符的提示詞與
基準真值配對。您的資料集至少必須包含 1 組提示詞與基準真值配對，
且至少要有 10 組配對，指標才有意義。您提供的範例
越多，結果就越有意義。

### 資料集格式

您的評估資料集必須採用 [JSON Lines](https://jsonlines.org/) (JSONL)
格式，每一行包含一組提示詞與基準真值配對，分別在
`input_text` 與 `output_text` 欄位中指定。`input_text`
欄位包含您想評估的提示詞，`output_text` 欄位
則包含該提示詞的理想回應。

`input_text` 的 token 長度上限為 8,192，`output_text` 的 token 長度上限
為 1,024。

## 將評估資料集上傳至 Cloud Storage

您可以
[建立新的 Cloud Storage 值區](https://docs.cloud.google.com/storage/docs/creating-buckets.md.txt#create_a_new_bucket)，
或使用現有的值區來儲存資料集檔案。值區必須與
模型位於同一個區域。

值區準備就緒後，將您的資料集檔案
[上傳](https://docs.cloud.google.com/storage/docs/creating-buckets.md.txt#create_a_new_bucket)
至該值區。

## 執行模型評估

您可以使用 REST API 或 Google Cloud 主控台來評估模型。

#### 執行這項工作所需的權限

如要執行這項工作，您必須將 [Identity and Access Management (IAM)](https://docs.cloud.google.com/iam/docs.md.txt) 角色授予下列每個服務帳戶：

| 服務帳戶 | 預設主體 | 說明 | 角色 |
|---|---|---|---|
| Agent Platform Service Agent | `service-PROJECT_NUMBER@gcp-sa-aiplatform.iam.gserviceaccount.com` | Agent Platform Service Agent 會自動為您的專案佈建，並獲授預先定義的角色。不過，如果機構政策修改了 Agent Platform Service Agent 的預設權限，您必須手動將角色授予該服務代理程式。 | [Vertex AI Service Agent (`roles/aiplatform.serviceAgent`)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/access-control.md.txt#aiplatform.serviceAgent) |
| Agent Platform Pipelines Service Account | `PROJECT_NUMBER-compute@developer.gserviceaccount.com` | 執行管線的服務帳戶。預設使用的服務帳戶是 [Compute Engine 預設服務帳戶](https://docs.cloud.google.com/compute/docs/access/service-accounts.md.txt#default_service_account)。您可以選擇使用自訂服務帳戶，取代預設服務帳戶。 | - [Agent Platform User (`roles/aiplatform.user`)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/access-control.md.txt#aiplatform.user) - [Storage Object User (`roles/storage.objectUser`)](https://docs.cloud.google.com/storage/docs/access-control/iam-roles.md.txt#standard-roles) |

視您的輸入與輸出資料來源而定，您可能還需要授予 Agent Platform Pipelines
服務帳戶額外的角色：

| 資料來源 | 角色 | 授予角色的位置 |
|---|---|---|
| [標準 BigQuery 資料表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#standard_tables) | [BigQuery Data Editor](https://docs.cloud.google.com/bigquery/docs/access-control.md.txt#bigquery.dataEditor) | 執行管線的專案 |
| [標準 BigQuery 資料表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#standard_tables) | [BigQuery Data Viewer](https://docs.cloud.google.com/bigquery/docs/access-control.md.txt#bigquery.dataViewer) | 資料表所屬的專案 |
| [標準 BigQuery 資料表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#standard_tables)的 [BigQuery 檢視表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#views) | [BigQuery Data Editor](https://docs.cloud.google.com/bigquery/docs/access-control.md.txt#bigquery.dataEditor) | 執行管線的專案 |
| [標準 BigQuery 資料表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#standard_tables)的 [BigQuery 檢視表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#views) | [BigQuery Data Viewer](https://docs.cloud.google.com/bigquery/docs/access-control.md.txt#bigquery.dataViewer) | 檢視表所屬的專案 |
| [標準 BigQuery 資料表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#standard_tables)的 [BigQuery 檢視表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#views) | [BigQuery Data Viewer](https://docs.cloud.google.com/bigquery/docs/access-control.md.txt#bigquery.dataViewer) | 資料表所屬的專案 |
| 來源為 Cloud Storage 檔案的 [BigQuery 外部資料表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#external_tables) | [BigQuery Data Editor](https://docs.cloud.google.com/bigquery/docs/access-control.md.txt#bigquery.dataEditor) | 執行管線的專案 |
| 來源為 Cloud Storage 檔案的 [BigQuery 外部資料表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#external_tables) | [BigQuery Data Viewer](https://docs.cloud.google.com/bigquery/docs/access-control.md.txt#bigquery.dataViewer) | 外部資料表所屬的專案 |
| 來源為 Cloud Storage 檔案的 [BigQuery 外部資料表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#external_tables) | [Storage Object Viewer](https://docs.cloud.google.com/storage/docs/access-control/iam-roles.md.txt) | 來源檔案所屬的專案 |
| 來源為 Cloud Storage 檔案之 [BigQuery 外部資料表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#external_tables)的 [BigQuery 檢視表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#views) | [BigQuery Data Editor](https://docs.cloud.google.com/bigquery/docs/access-control.md.txt#bigquery.dataEditor) | 執行管線的專案 |
| 來源為 Cloud Storage 檔案之 [BigQuery 外部資料表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#external_tables)的 [BigQuery 檢視表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#views) | [BigQuery Data Viewer](https://docs.cloud.google.com/bigquery/docs/access-control.md.txt#bigquery.dataViewer) | 檢視表所屬的專案 |
| 來源為 Cloud Storage 檔案之 [BigQuery 外部資料表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#external_tables)的 [BigQuery 檢視表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#views) | [BigQuery Data Viewer](https://docs.cloud.google.com/bigquery/docs/access-control.md.txt#bigquery.dataViewer) | 外部資料表所屬的專案 |
| 來源為 Cloud Storage 檔案之 [BigQuery 外部資料表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#external_tables)的 [BigQuery 檢視表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#views) | [Storage Object Viewer](https://docs.cloud.google.com/storage/docs/access-control/iam-roles.md.txt) | 來源檔案所屬的專案 |
| Cloud Storage 檔案 | [BigQuery Data Viewer](https://docs.cloud.google.com/bigquery/docs/access-control.md.txt#bigquery.dataViewer) | 執行管線的專案 |

### REST


如要建立模型評估工作，請使用
[pipelineJobs](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.pipelineJobs/create.md.txt) 方法傳送 `POST` 請求。


使用任何請求資料之前，
請先進行下列替換：

- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：執行管線元件的 Google Cloud 專案。
- <var class="edit" scope="PIPELINEJOB_DISPLAYNAME" translate="no">PIPELINEJOB_DISPLAYNAME</var>：pipelineJob 的顯示名稱。
- <var class="edit" scope="LOCATION" translate="no">LOCATION</var>：執行管線元件的區域。目前僅支援 `us-central1`。
- <var class="edit" scope="DATASET_URI" translate="no">DATASET_URI</var>：參考資料集的 Cloud Storage URI。您可以指定一個或多個 URI。這個參數支援[萬用字元](https://docs.cloud.google.com/storage/docs/wildcards.md.txt)。如要瞭解這個參數的詳情，請參閱 [InputConfig](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.batchPredictionJobs.md.txt#InputConfig)。
- <var class="edit" scope="OUTPUT_DIR" translate="no">OUTPUT_DIR</var>：用來儲存評估輸出的 Cloud Storage URI。
- <var class="edit" scope="MODEL_NAME" translate="no">MODEL_NAME</var>：依下列方式指定發布者模型或微調模型資源：
  - **發布者模型：** `publishers/google/models/MODEL@MODEL_VERSION`

    範例：`publishers/google/models/text-bison@002`
  - **微調模型：** `projects/PROJECT_NUMBER/locations/LOCATION/models/ENDPOINT_ID`

    範例：`projects/123456789012/locations/us-central1/models/1234567890123456789`

  評估工作不會影響模型的任何現有部署或其資源。
- <var class="edit" scope="EVALUATION_TASK" translate="no">EVALUATION_TASK</var>：您想評估模型的工作。評估工作會計算與該特定工作相關的一組指標。可接受的值包括下列項目：
  - `summarization`
  - `question-answering`
  - `text-generation`
  - `classification`
- <var class="edit" scope="INSTANCES_FORMAT" translate="no">INSTANCES_FORMAT</var>：資料集的格式。目前僅支援 `jsonl`。如要瞭解這個參數的詳情，請參閱 [InputConfig](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.batchPredictionJobs.md.txt#InputConfig)。
- <var class="edit" scope="PREDICTIONS_FORMAT" translate="no">PREDICTIONS_FORMAT</var>：評估輸出的格式。目前僅支援 `jsonl`。如要瞭解這個參數的詳情，請參閱 [InputConfig](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.batchPredictionJobs.md.txt#InputConfig)。
- <var class="edit" scope="MACHINE_TYPE" translate="no">MACHINE_TYPE</var>：（選填）執行評估工作的機器類型。預設值為 `e2-highmem-16`。如需支援的機器類型清單，請參閱[機器類型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/configure-compute.md.txt#machine-types)。
- <var class="edit" scope="SERVICE_ACCOUNT" translate="no">SERVICE_ACCOUNT</var>：（選填）用來執行評估工作的服務帳戶。如要瞭解如何建立自訂服務帳戶，請參閱[設定具有精細權限的服務帳戶](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/configure-project.md.txt#service-account)。如果未指定，將使用 [Gemini Enterprise Agent Platform Custom Code Service Agent](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/access-control.md.txt#service-agents)。
- <var class="edit" scope="NETWORK" translate="no">NETWORK</var>：（選填）要與評估工作對等互連的 Compute Engine 網路完整名稱。網路名稱的格式為 `projects/PROJECT_NUMBER/global/networks/NETWORK_NAME`。如果您指定這個欄位，您需要具備 [Gemini Enterprise Agent Platform 的 VPC
  網路對等互連](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/vpc-peering)。如果未指定，評估工作不會與任何網路對等互連。
- <var class="edit" scope="KEY_NAME" translate="no">KEY_NAME</var>：（選填）客戶代管加密金鑰 (CMEK) 的名稱。如果已設定，評估工作建立的資源會使用提供的加密金鑰進行加密。金鑰名稱的格式為 `projects/PROJECT_ID/locations/REGION/keyRings/KEY_RING/cryptoKeys/KEY`。金鑰必須與評估工作位於同一個區域。


HTTP 方法與 URL：

```
POST https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/pipelineJobs
```


請求 JSON 主體：

```
{
  "displayName": "PIPELINEJOB_DISPLAYNAME",
  "runtimeConfig": {
    "gcsOutputDirectory": "gs://OUTPUT_DIR",
    "parameterValues": {
      "project": "PROJECT_ID",
      "location": "LOCATION",
      "batch_predict_gcs_source_uris": ["gs://DATASET_URI"],
      "batch_predict_gcs_destination_output_uri": "gs://OUTPUT_DIR",
      "model_name": "MODEL_NAME",
      "evaluation_task": "EVALUATION_TASK",
      "batch_predict_instances_format": "INSTANCES_FORMAT",
      "batch_predict_predictions_format: "PREDICTIONS_FORMAT",
      "machine_type": "MACHINE_TYPE",
      "service_account": "SERVICE_ACCOUNT",
      "network": "NETWORK",
      "encryption_spec_key_name": "KEY_NAME"
    }
  },
  "templateUri": "https://us-kfp.pkg.dev/vertex-evaluation/pipeline-templates/evaluation-llm-text-generation-pipeline/1.0.1"
}
```

如要傳送請求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，或使用會自動為您登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)，以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來查看目前有效的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，
然後執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/pipelineJobs"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來查看目前有效的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，
然後執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/pipelineJobs" | Select-Object -Expand Content
```

您應該會收到類似下列內容的 JSON 回應。請注意，為節省空間，`pipelineSpec`
已經過截斷。

#### Response

```
......
.....
 "state": "PIPELINE_STATE_PENDING",
  "labels": {
    "vertex-ai-pipelines-run-billing-id": "1234567890123456789"
  },
  "runtimeConfig": {
    "gcsOutputDirectory": "gs://my-evaluation-bucket/output",
    "parameterValues": {
      "project": "my-project",
      "location": "us-central1",
      "batch_predict_gcs_source_uris": [
        "gs://my-evaluation-bucket/reference-datasets/eval_data.jsonl"
      ],
      "batch_predict_gcs_destination_output_uri": "gs://my-evaluation-bucket/output",
      "model_name": "publishers/google/models/text-bison@002"
    }
  },
  "serviceAccount": "123456789012-compute@developer.gserviceaccount.com",
  "templateUri": "https://us-kfp.pkg.dev/vertex-evaluation/pipeline-templates/evaluation-llm-text-generation-pipeline/1.0.1",
  "templateMetadata": {
    "version": "sha256:d4c0d665533f6b360eb474111aa5e00f000fb8eac298d367e831f3520b21cb1a"
  }
}
```

#### Example curl command

```json
PROJECT_ID=myproject
REGION=us-central1
MODEL_NAME=publishers/google/models/text-bison@002
TEST_DATASET_URI=gs://my-gcs-bucket-uri/dataset.jsonl
OUTPUT_DIR=gs://my-gcs-bucket-uri/output

curl \
-X POST \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json; charset=utf-8" \
"https://${REGION}-aiplatform.googleapis.com/v1/projects/${PROJECT_ID}/locations/${REGION}/pipelineJobs" -d \
$'{
  "displayName": "evaluation-llm-text-generation-pipeline",
  "runtimeConfig": {
    "gcsOutputDirectory": "'${OUTPUT_DIR}'",
    "parameterValues": {
      "project": "'${PROJECT_ID}'",
      "location": "'${REGION}'",
      "batch_predict_gcs_source_uris": ["'${TEST_DATASET_URI}'"],
      "batch_predict_gcs_destination_output_uri": "'${OUTPUT_DIR}'",
      "model_name": "'${MODEL_NAME}'",
    }
  },
  "templateUri": "https://us-kfp.pkg.dev/vertex-evaluation/pipeline-templates/evaluation-llm-text-generation-pipeline/1.0.1"
}'
```

### Python


嘗試這個範例之前，請先按照
[使用用戶端程式庫的 Agent Platform 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries)中的 Python 設定說明操作。


如要向 Agent Platform 進行驗證，請設定應用程式預設憑證。
如需瞭解詳情，請參閱

[為本機開發環境設定驗證](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt)。

```python
import os

import vertexai
from vertexai.evaluation import EvalResult, EvalTask

# TODO (Developer) Set environment variables
PROJECT_ID = os.getenv("GOOGLE_CLOUD_PROJECT")
LOCATION_ID = os.getenv("LOCATION_ID", "us-central1")
MODEL_NAME = os.getenv("MODEL_NAME", "gemini-2.5-flash")


def evaluate_model() -> EvalResult:
    """Evaluate the performance of a generative AI model."""

    vertexai.init(project=PROJECT_ID, location=LOCATION_ID)

    # Dataset URI containing input prompts and ground truth labels
    dataset_uri = "gs://cloud-samples-data/ai-platform/generative_ai/llm_classification_bp_input_prompts_with_ground_truth.jsonl"

    metric_column_mapping = {"reference": "ground_truth"}

    # Define evaluation task
    eval_task = EvalTask(
        dataset=dataset_uri,
        metrics=["exact_match"],
        experiment="gemini-classification-eval",
        metric_column_mapping=metric_column_mapping,
    )

    # Define a prompt template so the generative Gemini model produces formatted labels
    prompt_template = (
        "Classify the following text into exactly one category from "
        "[nature, news, sports, health, startups]. Return only the category name:\n\n{prompt}"
    )

    # Evaluate using a modern Gemini model
    eval_result = eval_task.evaluate(
        model=MODEL_NAME,
        prompt_template=prompt_template,
    )

    print("=== SUMMARY METRICS ===")
    print(eval_result.summary_metrics)

    print("\n=== METRICS TABLE SAMPLE ===")
    print(eval_result.metrics_table.head())

    return eval_result

```

### Console

如要使用 Google Cloud 主控台建立模型評估工作，請執行
下列步驟：

1. 在 Google Cloud 主控台中，前往 **Gemini Enterprise Agent Platform Model Registry** 頁面。

   [前往
   Gemini Enterprise Agent Platform Model Registry](https://console.cloud.google.com/agent-platform/models)
2. 按一下您想評估的模型名稱。
3. 在 **Evaluate** 分頁中，按一下 **Create evaluation**，並依下列方式設定：
   - **Objective**：選取您想評估的工作。
   - **Target column or field**：（僅限分類）輸入預測的目標欄位。範例：`ground_truth`。
   - **Source path**：輸入或選取評估資料集的 URI。
   - **Output format**：輸入評估輸出的格式。僅支援 `jsonl`。
   - **Cloud Storage path**：輸入或選取用來儲存評估輸出的 URI。
   - **Class names**：（僅限分類）輸入可能的類別名稱清單。
   - **Number of compute nodes**：輸入執行評估工作的運算節點數量。
   - **Machine type**：選取執行評估工作要使用的機器類型。
4. 按一下 **Start evaluation**

<br />

## 查看評估結果

您可以在建立評估工作時指定的 Cloud Storage 輸出目錄中，
找到評估結果。檔案名稱為
`evaluation_metrics.json`。

對於微調模型，您也可以在 Google Cloud 主控台中查看評估結果：

1. 在 Google Cloud 主控台的 Agent Platform 區段中，前往
   **Gemini Enterprise Agent Platform Model Registry** 頁面。

   [前往 Gemini Enterprise Agent Platform Model Registry](https://console.cloud.google.com/agent-platform/models)
2. 按一下模型名稱，查看其評估指標。

3. 在 **Evaluate** 分頁中，按一下您想查看的評估執行作業名稱。

## 後續步驟

- 瞭解[生成式 AI
  評估](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/evaluation-overview)。
- 瞭解如何[微調基礎
  模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning)。
