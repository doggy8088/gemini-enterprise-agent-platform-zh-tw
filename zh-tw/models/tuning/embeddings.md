---
title: "嵌入"
original_title: "Embeddings"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/embeddings"
lastmod: "2026-11-20T00:25:38+00:00"
---

本頁說明如何微調[文字嵌入模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/get-text-embeddings.md.txt)。

基礎嵌入模型已在龐大的文字資料集上預先訓練，能為許多任務提供強大的基準成效。對於需要專業知識或高度客製化成效的情境，模型微調讓您能使用自己的相關資料，微調模型的表徵。下列文字嵌入模型支援微調：

#### 點按展開支援的模型

- `text-embedding-004`
- `text-embedding-005`
- `text-multilingual-embedding-002`

文字嵌入模型支援[監督式微調](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/supervised-tuning)。監督式微調使用已標記的範例，示範您希望文字嵌入模型在推論時產生的輸出類型。

如要進一步瞭解模型微調，請參閱[模型微調的運作方式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning#how_model_tuning_works)。

### 預期的品質提升

Gemini Enterprise Agent Platform 使用參數高效的微調方法進行客製化。在公開檢索基準資料集上進行的實驗顯示，這種方法能帶來顯著的品質提升，最高達 41%（平均 12%）。

> [!NOTE]
> 如需查看取得微調後文字嵌入的範例，
> 請在下列任一環境中執行「Getting Tuned Text-Embeddings on Agent Platform」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)Open in Colab](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/generative_ai/tuned_text-embeddings.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)Open in Colab Enterprise](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fgenerative_ai%2Ftuned_text-embeddings.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)Open
> in Agent Platform Workbench](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/vertex-ai-samples/main/notebooks/official/generative_ai/tuned_text-embeddings.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)View on GitHub](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/generative_ai/tuned_text-embeddings.ipynb)

## 微調嵌入模型的使用案例

微調文字嵌入模型，能讓您的模型將嵌入調整為適用於特定領域或任務。如果預先訓練的嵌入模型不完全符合您的特定需求，這會很有幫助。例如，您可以針對貴公司的顧客支援工單特定資料集微調嵌入模型。這能幫助聊天機器人瞭解顧客通常遇到的不同類型顧客支援問題，並更有效地回答他們的問題。若未經微調，模型就不會知道您顧客支援工單的具體內容，也不知道您產品特定問題的解決方案。

## 微調工作流程

Gemini Enterprise Agent Platform 上的模型微調工作流程如下：

- 準備您的模型微調資料集。
- 將模型微調資料集上傳至 Cloud Storage 值區。
- 為 Gemini Enterprise Agent Platform Pipelines 設定您的專案。
- 建立模型微調工作。
- 將微調後的模型部署至同名的 Gemini Enterprise Agent Platform 端點。與文字模型微調工作不同，文字嵌入微調工作不會將微調後的模型部署至 Gemini Enterprise Agent Platform 端點。

## 準備您的嵌入資料集

用於微調嵌入模型的資料集，包含與您希望模型執行的任務相符的資料。

### 微調嵌入模型的資料集格式

訓練資料集由下列檔案組成，這些檔案必須位於 Cloud Storage 中。啟動微調管線時，檔案路徑由參數定義。三種檔案類型為**語料庫檔案**、**查詢檔案**與**標籤**。只有訓練標籤是必要的，但您也可以提供驗證與測試標籤，以獲得更精細的控制。

- **語料庫檔案**：路徑由參數 `corpus_path` 定義。這是一個 JSONL 檔案，每一行都有 `_id`、`title` 與 `text` 欄位，值為字串。`_id` 與 `text` 為必填，`title` 為選用。以下是一個 `corpus.jsonl` 檔案範例：

```json
  {"_id": "doc1", "title": "Get an introduction to Agent Platform", "text": "Agent Studio offers a Google Cloud console tool for rapidly prototyping and testing generative AI models. Learn how you can use Agent Studio to test models using prompt samples, design and save prompts, tune a foundation model, and convert between speech and text."}
  {"_id": "doc2", "title": "Use gen AI for summarization, classification, and extraction", "text": "Learn how to create text prompts for handling any number of tasks with Agent Platform's generative AI support. Some of the most common tasks are classification, summarization, and extraction. Agent Platform's PaLM API for text lets you design prompts with flexibility in terms of their structure and format."}
  {"_id": "doc3", "title": "Custom ML training overview and documentation", "text": "Get an overview of the custom training workflow in Agent Platform, the benefits of custom training, and the various training options that are available. This page also details every step involved in the ML training workflow from preparing data to inferences."}
  {"_id": "doc4", "text": "Text embeddings are useful for clustering, information retrieval, retrieval-augmented generation (RAG), and more."}
  {"_id": "doc5", "title": "Text embedding tuning", "text": "Google's text embedding models can be tuned on Agent Platform."}
  ```
- **查詢檔案**：查詢檔案包含您的範例查詢。路徑由參數 `queries_path` 定義。查詢檔案採用 JSONL 格式，欄位與語料庫檔案相同。以下是一個 `queries.jsonl` 檔案範例：

```json
  {"_id": "query1", "text": "Does Vertex support generative AI?"}
  {"_id": "query2", "text": "What can I do with Vertex GenAI offerings?"}
  {"_id": "query3", "text": "How do I train my models using Vertex?"}
  {"_id": "query4", "text": "What is a text embedding?"}
  {"_id": "query5", "text": "Can text embedding models be tuned on Vertex?"}
  {"_id": "query6", "text": "embeddings"}
  {"_id": "query7", "text": "embeddings for rag"}
  {"_id": "query8", "text": "custom model training"}
  {"_id": "query9", "text": "Google Cloud PaLM API"}
  ```
- **訓練標籤**：路徑由參數 `train_label_path` 定義。train_label_path 是訓練標籤資料位置的 Cloud Storage URI，在您建立微調工作時指定。標籤必須是帶有標頭的 TSV 檔案。您的訓練標籤檔案需要包含查詢與語料庫的子集。檔案必須有 `query-id`、`corpus-id` 與 `score` 欄。`query-id` 是與查詢檔案中 `_id` 鍵相符的字串，`corpus-id` 是與語料庫檔案中 `_id` 相符的字串。`Score` 是非負整數值。如果一組查詢與文件互不相關，您可以將其排除在訓練標籤檔案之外，或以分數零納入。任何大於零的分數都表示該文件與查詢相關；數字越大表示相關程度越高。如果省略分數，預設值為 1。以下是一個 `train_labels.tsv` 檔案範例：

      query-id  corpus-id   score
      query1    doc1    1
      query2    doc2    1
      query3    doc3    2
      query3    doc5  1
      query4    doc4  1
      query4    doc5  1
      query5    doc5  2
      query6    doc4  1
      query6    doc5  1
      query7    doc4  1
      query8    doc3  1
      query9    doc2  1

- **測試標籤**：選用。測試標籤的格式與訓練標籤相同，由 `test_label_path` 參數指定。如果未提供 `test_label_path`，測試標籤會從訓練標籤自動分割產生。

- **驗證標籤**：選用。驗證標籤的格式與訓練標籤相同，由 `validation_label_path` 參數指定。如果未提供 `validation_label_path`，驗證標籤會從訓練標籤自動分割產生。

### 資料集大小需求

提供的資料集檔案必須符合下列限制：

- 查詢數量必須介於 9 到 10,000 之間。
- 語料庫中的文件數量必須介於 9 到 500,000 之間。
- 每個資料集標籤檔案必須至少包含 3 個查詢 ID，且所有資料集分割合計必須至少有 9 個查詢 ID。
- 標籤總數必須少於 500,000。

### 為 Gemini Enterprise Agent Platform Pipelines 設定您的專案

微調是在您的專案內，使用 [Gemini Enterprise Agent Platform Pipelines](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/introduction.md.txt) 平台執行。

#### 設定權限

管線會在兩個服務代理程式下執行訓練程式碼。這些服務代理程式必須被授予特定角色，才能開始使用您的專案與資料集進行訓練。

> [!NOTE]
> **注意：** 如果您的資料集與管線工作位於同一個專案，這些服務帳戶預設就能存取您的資料集。唯一需要做的準備，是將 Agent Platform User 角色授予 [Compute Engine 預設服務帳戶](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/embeddings#compute-engine-service-account)（或您的自訂服務帳戶）。

##### Compute Engine 預設服務帳戶

```bash
PROJECT_NUMBER-compute@developer.gserviceaccount.com
```

此服務帳戶需要：

- 對您在 Cloud Storage 中建立的每個資料集檔案具有 `Storage Object Viewer` 存取權。
- 對管線的輸出 Cloud Storage 目錄 <var class="edit" scope="PIPELINE_OUTPUT_DIRECTORY" translate="no">PIPELINE_OUTPUT_DIRECTORY</var> 具有 `Storage Object User` 存取權。
- 對您的專案具有 Agent Platform User 存取權。

除了 [Compute Engine 預設服務帳戶](https://docs.cloud.google.com/compute/docs/access/service-accounts#default_service_account)之外，您也可以指定自訂服務帳戶。如要進一步瞭解，請參閱[設定具有精細權限的服務帳戶](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/configure-project#service-account)。

##### Gemini Enterprise Agent Platform Tuning Service Agent

```bash
service-PROJECT_NUMBER@gcp-sa-aiplatform-ft.iam.gserviceaccount.com
```

此服務帳戶需要：

- 對您在 Cloud Storage 中建立的每個資料集檔案具有 `Storage Object Viewer` 存取權。
- 對管線的輸出 Cloud Storage 目錄 <var class="edit" scope="PIPELINE_OUTPUT_DIRECTORY" translate="no">PIPELINE_OUTPUT_DIRECTORY</var> 具有 `Storage Object User` 存取權。

> [!NOTE]
> **注意：** Gemini Enterprise Agent Platform Tuning [Service Agent](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/access-control#service-agents) 執行 Google 的專有程式碼，無法以自訂服務帳戶取代。

如要進一步瞭解如何設定 Cloud Storage 資料集權限，請參閱[為管線構件設定 Cloud Storage 值區](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/configure-project.md.txt#storage)。

#### 使用加速器

微調需要 GPU 加速器。文字嵌入微調管線可以使用下列任一加速器：

- `NVIDIA_L4`
- `NVIDIA_TESLA_A100`
- `NVIDIA_TESLA_T4`
- `NVIDIA_TESLA_V100`
- `NVIDIA_TESLA_P100`

啟動微調工作時，您所選的加速器類型與區域必須有足夠的 `Restricted image training GPUs` 配額，例如 `Restricted image training Nvidia V100 GPUs per region`。如要提高專案的配額，請參閱[申請更高的配額](https://docs.cloud.google.com/docs/quota_detail/view_manage#requesting_higher_quota)。

並非所有加速器在所有區域都可用。如要進一步瞭解，請參閱 [Gemini Enterprise Agent Platform 中使用加速器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations#accelerators)。

## 建立嵌入模型微調工作

您可以使用 Google Cloud 主控台、REST API 或用戶端程式庫，建立嵌入模型微調工作。

> [!TIP]
> **提示：** 您可以為批次大小、學習率乘數與輸出嵌入維度等超參數設定自訂值。每個參數的說明文件可在 [Colab 筆記本](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/2eddf4f/notebooks/official/generative_ai/tuned_text-embeddings.ipynb#scrollTo=G1i__mAHNY9U)中找到。

### REST

如要建立嵌入模型微調工作，請使用 [`projects.locations.pipelineJobs.create` 方法](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.pipelineJobs/create.md.txt)。

使用任何請求資料之前，請先進行下列取代：

- `PROJECT_ID`：您的 Google Cloud 專案 ID。
- `PIPELINE_OUTPUT_DIRECTORY`：管線輸出構件的路徑，以 "gs://" 開頭。

HTTP 方法與網址：

```
POST https://us-central1-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/us-central1/pipelineJobs
```

請求 JSON 主體：

```
{
  "displayName": "tune_text_embeddings_model_sample",
  "runtimeConfig": {
    "gcsOutputDirectory": "PIPELINE_OUTPUT_DIRECTORY",
    "parameterValues": {
      "corpus_path": "gs://cloud-samples-data/ai-platform/embedding/goog-10k-2024/r11/corpus.jsonl",
      "queries_path": "gs://cloud-samples-data/ai-platform/embedding/goog-10k-2024/r11/queries.jsonl",
      "train_label_path": "gs://cloud-samples-data/ai-platform/embedding/goog-10k-2024/r11/train.tsv",
      "test_label_path": "gs://cloud-samples-data/ai-platform/embedding/goog-10k-2024/r11/test.tsv",
      "base_model_version_id":"text-embedding-004",
      "task_type": "DEFAULT",
      "batch_size": "128",
      "train_steps": "1000",
      "output_dimensionality": "768",
      "learning_rate_multiplier": "1.0"
    }
  },
  "templateUri": "https://us-kfp.pkg.dev/ml-pipeline/llm-text-embedding/tune-text-embedding-model/v1.1.3"
}
```

如要傳送請求，請展開下列其中一個選項：

#### curl（Linux、macOS 或 Cloud Shell）

> [!NOTE]
> **注意：** 下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，以您的使用者帳戶登入 `gcloud` CLI，或是使用會自動為您登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來查看目前使用中的帳戶。

將請求主體儲存在名為 `request.json` 的檔案中，並執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://us-central1-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/us-central1/pipelineJobs"
```

#### PowerShell（Windows）

> [!NOTE]
> **注意：** 下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來查看目前使用中的帳戶。

將請求主體儲存在名為 `request.json` 的檔案中，並執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://us-central1-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/us-central1/pipelineJobs" | Select-Object -Expand Content
```

您應該會收到類似下列的 JSON 回應：

#### 回應

```
{
  "name": "projects/123456789012/locations/us-central1/pipelineJobs/tune-text-embedding-20231003231411",
  "displayName": "tune_text_embeddings_model_sample",
  "createTime": "2023-10-03T23:14:11.705749Z",
  "updateTime": "2023-10-03T23:14:11.705749Z",
  "pipelineSpec": { ... },
  "state": "PIPELINE_STATE_PENDING",
  "labels": {
    "vertex-ai-pipelines-run-billing-id": "1234567890123456789"
  },
  "runtimeConfig": {
    "gcsOutputDirectory": "gs://my-bucket/output-dir",
    "parameterValues": {
      "corpus_path": "gs://cloud-samples-data/ai-platform/embedding/goog-10k-2024/r11/corpus.jsonl",
      "queries_path": "gs://cloud-samples-data/ai-platform/embedding/goog-10k-2024/r11/queries.jsonl",
      "train_label_path": "gs://cloud-samples-data/ai-platform/embedding/goog-10k-2024/r11/train.tsv",
      "test_label_path": "gs://cloud-samples-data/ai-platform/embedding/goog-10k-2024/r11/test.tsv",
      "base_model_version_id": "text-embedding-004",
      "task_type": "DEFAULT",
      "batch_size": "128",
      "train_steps": "1000",
      "output_dimensionality": "768",
      "learning_rate_multiplier": "1.0"
    }
  },
  "serviceAccount": "123456789-compute@developer.gserviceaccount.com",
  "templateUri": "https://us-kfp.pkg.dev/ml-pipeline/llm-text-embedding/tune-text-embedding-model/v1.1.3"
}
```

啟動管線後，請透過 **Google Cloud 主控台**追蹤微調工作的進度。

[前往 Google Cloud 主控台](https://console.cloud.google.com/agent-platform/pipelines)

### Python

嘗試此範例之前，請先依照[使用用戶端程式庫的 Agent Platform 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries)中的 Python 設定說明操作。

如要向 Agent Platform 進行驗證，請設定應用程式預設憑證。如要進一步瞭解，請參閱[為本機開發環境設定驗證](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt)。

```python
import os

from google.cloud import aiplatform

# TODO (Developer) set the following environment variables.
PROJECT_ID = os.getenv("PROJECT_ID")
LOCATION_ID = os.getenv("LOCATION_ID", "us-central1")
MODEL_NAME = os.getenv("MODEL_NAME", "text-embedding-004")
# A storage bucket: gs://your-bucket-name/embedding-tuning-output
OUTPUT_URI = os.getenv("OUTPUT_DIR")

TRAIN_LABEL_PATH = (
    "gs://cloud-samples-data/ai-platform/embedding/goog-10k-2024/r11/train.tsv"
)
TEST_LABEL_PATH = (
    "gs://cloud-samples-data/ai-platform/embedding/goog-10k-2024/r11/test.tsv"
)
CORPUS_PATH = (
    "gs://cloud-samples-data/ai-platform/embedding/goog-10k-2024/r11/corpus.jsonl"
)
QUERIES_PATH = (
    "gs://cloud-samples-data/ai-platform/embedding/goog-10k-2024/r11/queries.jsonl"
)

ACCELERATOR_TYPE = "NVIDIA_L4"

# Official Google Cloud KFP pipeline template URI for text embedding model tuning
EMBEDDING_TUNING_PIPELINE_URI = "https://us-kfp.pkg.dev/ml-pipeline/llm-text-embedding/tune-text-embedding-model/v1.1.3"


def tune_embedding_model() -> aiplatform.PipelineJob:
    """Tune an embedding model using the specified parameters."""

    aiplatform.init(project=PROJECT_ID, location=LOCATION_ID)

    # Configure parameters expected by the embedding tuning pipeline template
    pipeline_parameters = {
        "base_model_version_id": MODEL_NAME,
        "corpus_path": CORPUS_PATH,
        "queries_path": QUERIES_PATH,
        "train_label_path": TRAIN_LABEL_PATH,
        "test_label_path": TEST_LABEL_PATH,
        "accelerator_type": ACCELERATOR_TYPE,
    }

    # Instantiate the Vertex AI Pipeline job
    pipeline_job = aiplatform.PipelineJob(
        display_name="tune-text-embedding-model-job",
        template_path=EMBEDDING_TUNING_PIPELINE_URI,
        pipeline_root=OUTPUT_URI,
        parameter_values=pipeline_parameters,
        project=PROJECT_ID,
        location=LOCATION_ID,
    )

    pipeline_job.submit()

    print(f"Pipeline submitted successfully: {pipeline_job.resource_name}")

    return pipeline_job

```

### Java

嘗試此範例之前，請先依照[使用用戶端程式庫的 Agent Platform 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries)中的 Java 設定說明操作。

如要向 Agent Platform 進行驗證，請設定應用程式預設憑證。如要進一步瞭解，請參閱[為本機開發環境設定驗證](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt)。

```java
import com.google.cloud.aiplatform.v1.CreatePipelineJobRequest;
import com.google.cloud.aiplatform.v1.LocationName;
import com.google.cloud.aiplatform.v1.PipelineJob;
import com.google.cloud.aiplatform.v1.PipelineJob.RuntimeConfig;
import com.google.cloud.aiplatform.v1.PipelineServiceClient;
import com.google.cloud.aiplatform.v1.PipelineServiceSettings;
import com.google.protobuf.Value;
import java.io.IOException;
import java.util.Map;
import java.util.regex.Matcher;
import java.util.regex.Pattern;

public class EmbeddingModelTuningSample {
  public static void main(String[] args) throws IOException {
    // TODO(developer): Replace these variables before running this sample.
    String apiEndpoint = "us-central1-aiplatform.googleapis.com:443";
    String project = "PROJECT";
    String baseModelVersionId = "BASE_MODEL_VERSION_ID";
    String taskType = "DEFAULT";
    String pipelineJobDisplayName = "PIPELINE_JOB_DISPLAY_NAME";
    String outputDir = "OUTPUT_DIR";
    String queriesPath = "QUERIES_PATH";
    String corpusPath = "CORPUS_PATH";
    String trainLabelPath = "TRAIN_LABEL_PATH";
    String testLabelPath = "TEST_LABEL_PATH";
    double learningRateMultiplier = 1.0;
    int outputDimensionality = 768;
    int batchSize = 128;
    int trainSteps = 1000;

    createEmbeddingModelTuningPipelineJob(
        apiEndpoint,
        project,
        baseModelVersionId,
        taskType,
        pipelineJobDisplayName,
        outputDir,
        queriesPath,
        corpusPath,
        trainLabelPath,
        testLabelPath,
        learningRateMultiplier,
        outputDimensionality,
        batchSize,
        trainSteps);
  }

  public static PipelineJob createEmbeddingModelTuningPipelineJob(
      String apiEndpoint,
      String project,
      String baseModelVersionId,
      String taskType,
      String pipelineJobDisplayName,
      String outputDir,
      String queriesPath,
      String corpusPath,
      String trainLabelPath,
      String testLabelPath,
      double learningRateMultiplier,
      int outputDimensionality,
      int batchSize,
      int trainSteps)
      throws IOException {
    Matcher matcher = Pattern.compile("^(?<Location>\\w+-\\w+)").matcher(apiEndpoint);
    String location = matcher.matches() ? matcher.group("Location") : "us-central1";
    String templateUri =
        "https://us-kfp.pkg.dev/ml-pipeline/llm-text-embedding/tune-text-embedding-model/v1.1.4";
    PipelineServiceSettings settings =
        PipelineServiceSettings.newBuilder().setEndpoint(apiEndpoint).build();
    try (PipelineServiceClient client = PipelineServiceClient.create(settings)) {
      Map<String, Value> parameterValues =
          Map.of(
              "base_model_version_id", valueOf(baseModelVersionId),
              "task_type", valueOf(taskType),
              "queries_path", valueOf(queriesPath),
              "corpus_path", valueOf(corpusPath),
              "train_label_path", valueOf(trainLabelPath),
              "test_label_path", valueOf(testLabelPath),
              "learning_rate_multiplier", valueOf(learningRateMultiplier),
              "output_dimensionality", valueOf(outputDimensionality),
              "batch_size", valueOf(batchSize),
              "train_steps", valueOf(trainSteps));
      PipelineJob pipelineJob =
          PipelineJob.newBuilder()
              .setTemplateUri(templateUri)
              .setDisplayName(pipelineJobDisplayName)
              .setRuntimeConfig(
                  RuntimeConfig.newBuilder()
                      .setGcsOutputDirectory(outputDir)
                      .putAllParameterValues(parameterValues)
                      .build())
              .build();
      CreatePipelineJobRequest request =
          CreatePipelineJobRequest.newBuilder()
              .setParent(LocationName.of(project, location).toString())
              .setPipelineJob(pipelineJob)
              .build();
      return client.createPipelineJob(request);
    }
  }

  private static Value valueOf(String s) {
    return Value.newBuilder().setStringValue(s).build();
  }

  private static Value valueOf(int n) {
    return Value.newBuilder().setNumberValue(n).build();
  }

  private static Value valueOf(double n) {
    return Value.newBuilder().setNumberValue(n).build();
  }
}
```

### Node.js

嘗試此範例之前，請先依照[使用用戶端程式庫的 Agent Platform 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries)中的 Node.js 設定說明操作。

如要向 Agent Platform 進行驗證，請設定應用程式預設憑證。如要進一步瞭解，請參閱[為本機開發環境設定驗證](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt)。

```javascript
async function main(
  apiEndpoint,
  project,
  outputDir,
  pipelineJobDisplayName = 'embedding-customization-pipeline-sample',
  baseModelVersionId = 'text-embedding-005',
  taskType = 'DEFAULT',
  corpusPath = 'gs://cloud-samples-data/ai-platform/embedding/goog-10k-2024/r11/corpus.jsonl',
  queriesPath = 'gs://cloud-samples-data/ai-platform/embedding/goog-10k-2024/r11/queries.jsonl',
  trainLabelPath = 'gs://cloud-samples-data/ai-platform/embedding/goog-10k-2024/r11/train.tsv',
  testLabelPath = 'gs://cloud-samples-data/ai-platform/embedding/goog-10k-2024/r11/test.tsv',
  outputDimensionality = 768,
  learningRateMultiplier = 1.0,
  batchSize = 128,
  trainSteps = 1000
) {
  const aiplatform = require('@google-cloud/aiplatform');
  const {PipelineServiceClient} = aiplatform.v1;
  const {helpers} = aiplatform; // helps construct protobuf.Value objects.

  const client = new PipelineServiceClient({apiEndpoint});
  const match = apiEndpoint.match(/(?<L>\w+-\w+)/);
  const location = match ? match.groups.L : 'us-central1';
  const parent = `projects/${project}/locations/${location}`;
  const params = {
    base_model_version_id: baseModelVersionId,
    task_type: taskType,
    queries_path: queriesPath,
    corpus_path: corpusPath,
    train_label_path: trainLabelPath,
    test_label_path: testLabelPath,
    batch_size: batchSize,
    train_steps: trainSteps,
    output_dimensionality: outputDimensionality,
    learning_rate_multiplier: learningRateMultiplier,
  };
  const runtimeConfig = {
    gcsOutputDirectory: outputDir,
    parameterValues: Object.fromEntries(
      Object.entries(params).map(([k, v]) => [k, helpers.toValue(v)])
    ),
  };
  const pipelineJob = {
    templateUri:
      'https://us-kfp.pkg.dev/ml-pipeline/llm-text-embedding/tune-text-embedding-model/v1.1.4',
    displayName: pipelineJobDisplayName,
    runtimeConfig,
  };
  async function createTuneJob() {
    const [response] = await client.createPipelineJob({parent, pipelineJob});
    console.log(`job_name: ${response.name}`);
    console.log(`job_state: ${response.state}`);
  }

  await createTuneJob();
}
```

### 主控台

如要使用 Google Cloud 主控台微調文字嵌入模型，您可以依照下列步驟啟動客製化管線：

1. 在 Google Cloud 主控台的 Agent Platform 區段中，前往 **Gemini Enterprise Agent Platform Pipelines** 頁面。

   [前往 Gemini Enterprise Agent Platform Pipelines](https://console.cloud.google.com/agent-platform/pipelines/runs)
2. 按一下 **Create run**，開啟 **Create pipeline run** 窗格。
3. 按一下 **Select from existing pipelines**，並輸入下列詳情：
   1. 從 **select a resource** 下拉式清單中選取 "ml-pipeline"。
   2. 從 **Repository** 下拉式清單中選取 "llm-text-embedding"。
   3. 從 **Pipeline or component** 下拉式清單中選取 "tune-text-embedding-model"。
   4. 從 **Version** 下拉式清單中選取標示為 "v1.1.3" 的版本。
4. 指定 **Run name**，以便唯一識別這次管線執行。
5. 在 **Region** 下拉式清單中，選取要建立管線執行的區域，這會是建立微調後模型所在的同一區域。
6. 按一下 **Continue**。隨即顯示 **Runtime configuration** 窗格。
7. 在 **Cloud storage location** 下，按一下 **Browse**，選取用於儲存管線輸出構件的 Cloud Storage 值區，然後按一下 **Select**。
8. 在 **Pipeline parameters** 下，指定微調管線的參數。三個必填參數為 `corpus_path`、`queries_path` 與 `train_label_path`，其格式說明見[準備您的嵌入資料集](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/embeddings.md.txt#prepare-tuning)。如要進一步瞭解每個參數，請參閱本節的 REST 分頁。
9. 按一下 **Submit**，建立您的管線執行。

<br />

### 其他支援的功能

文字嵌入微調支援 [VPC Service Controls](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/vpc-service-controls.md.txt)，並且在建立 [`PipelineJob`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.pipelineJobs.md.txt) 時傳入 `network` 參數，即可設定為在 Virtual Private Cloud（VPC）內執行。

如要使用[客戶管理的加密金鑰（CMEK）](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/cmek.md.txt)，請在建立 [`PipelineJob`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.pipelineJobs.md.txt) 時，將金鑰傳入 `parameterValues.encryption_spec_key_name` 管線參數，*同時*傳入 `encryptionSpec.kmsKeyName` 參數。

## 使用微調後的模型

### 在 Model Registry 中查看微調後的模型

微調工作完成後，微調後的模型不會自動部署至端點。它會以 Model 資源的形式在 Model Registry 中提供。您可以使用 Google Cloud 主控台，查看目前專案中的模型清單，包括微調後的模型。

如要在 Google Cloud 主控台中查看微調後的模型，請前往 **Gemini Enterprise Agent Platform Model Registry** 頁面。

[前往 Gemini Enterprise Agent Platform Model Registry](https://console.cloud.google.com/agent-platform/models)

### 部署您的模型

微調嵌入模型後，您需要部署該 Model 資源。如要部署微調後的嵌入模型，請參閱[將模型部署至端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/deployment.md.txt)。

與基礎模型不同，微調後的文字嵌入模型由使用者管理。這包括管理服務資源，例如機器類型與加速器。為避免推論時發生記憶體不足錯誤，建議使用 `NVIDIA_TESLA_A100` GPU 類型進行部署，它能支援任何輸入長度下最高 5 的批次大小。

微調後的模型最多支援 3072 tokens，並可截斷更長的輸入。

### 在已部署的模型上取得推論結果

微調後的模型部署完成後，您可以使用下列任一指令，向微調後的模型端點發出請求。

#### 針對微調後的 `textembedding-gecko@001` 模型的 curl 指令範例

如要從 `textembedding-gecko@001` 的微調版本取得推論結果，請使用下列 curl 指令範例。

```json
PROJECT_ID=PROJECT_ID
LOCATION=LOCATION
ENDPOINT_URI=https://${LOCATION}-aiplatform.googleapis.com
MODEL_ENDPOINT=TUNED_MODEL_ENDPOINT_ID

curl -X POST -H "Authorization: Bearer $(gcloud auth print-access-token)" \
    -H "Content-Type: application/json"  \
    ${ENDPOINT_URI}/v1/projects/${PROJECT_ID}/locations/${LOCATION}/endpoints/${MODEL_ENDPOINT}:predict \
    -d '{
  "instances": [
    {
      "content": "Dining in New York City"
    },
    {
      "content": "Best resorts on the east coast"
    }
  ]
}'
```

#### 針對*非* `textembedding-gecko@001` 模型的 curl 指令範例

其他模型的微調版本（例如 `textembedding-gecko@003` 與 `textembedding-gecko-multilingual@001`）需要 2 個額外輸入：`task_type` 與 `title`。這些參數的更多文件可參閱 [curl 指令](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/get-text-embeddings.md.txt#api_changes_to_models_released_in_or_after_august_2023)

> [!NOTE]
> **注意：** 每個請求都必須提供 `task_type` 與 `title`。如需預設行為，請設定 `task_type="DEFAULT"` 與 `title=""`。

```json
PROJECT_ID=PROJECT_ID
LOCATION=LOCATION
ENDPOINT_URI=https://${LOCATION}-aiplatform.googleapis.com
MODEL_ENDPOINT=TUNED_MODEL_ENDPOINT_ID

curl -X POST -H "Authorization: Bearer $(gcloud auth print-access-token)" \
    -H "Content-Type: application/json"  \
    ${ENDPOINT_URI}/v1/projects/${PROJECT_ID}/locations/${LOCATION}/endpoints/${MODEL_ENDPOINT}:predict \
    -d '{
  "instances": [
    {
      "content": "Dining in New York City",
      "task_type": "DEFAULT",
      "title": ""
    },
    {
      "content": "There are many resorts to choose from on the East coast...",
      "task_type": "RETRIEVAL_DOCUMENT",
      "title": "East Coast Resorts"
    }
  ]
}'
```

#### 輸出範例

向已部署之微調模型發出推論請求的輸出格式，與向文字嵌入 API 發出請求的輸出格式不同。

```json
{
 "predictions": [
   [ ... ],
   [ ... ],
   ...
 ],
 "deployedModelId": "...",
 "model": "projects/.../locations/.../models/...",
 "modelDisplayName": "tuned-text-embedding-model",
 "modelVersionId": "1"
}
```

## 後續步驟

- 如要為嵌入取得批次推論結果，請參閱[取得批次文字嵌入推論結果](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/batch-prediction-genai-embeddings.md.txt)
- 如要進一步瞭解多模態嵌入，請參閱[取得多模態嵌入](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/get-multimodal-embeddings.md.txt)
- 如需文字專用使用案例的資訊（以文字為基礎的語意搜尋、叢集、長篇文件分析，以及其他文字檢索或問答使用案例），請閱讀[取得文字嵌入](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/get-text-embeddings.md.txt)。
