---
title: "使用監督式微調調整 Gemini 模型"
original_title: "Use"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/supervised-tuning/use"
lastmod: "2026-12-04T22:17:35+00:00"
---

本文件說明如何使用監督式微調調整 Gemini 模型。

## 開始之前

開始之前，您必須先準備監督式微調資料集。視您的使用案例而定，準備資料集有不同的需求：

- [文字調整](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/text.md.txt)
- [圖片調整](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/image.md.txt)
- [文件調整](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/document.md.txt)
- [音訊調整](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/audio.md.txt)
- [影片調整](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/video.md.txt)
- [調整函式呼叫](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/function-calling.md.txt)

> [!NOTE]
> 如要查看使用 Google Gen AI SDK for Python 調整文字生成基礎模型的範例，
> 請在下列其中一個環境中執行「Supervised fine-tuning with Gemini for article summarization」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)Open in Colab](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/gemini/tuning/sft_gemini_summarization.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)Open in Colab Enterprise](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Ftuning%2Fsft_gemini_summarization.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)Open
> in Agent Platform Workbench](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/generative-ai/main/gemini/tuning/sft_gemini_summarization.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)View on GitHub](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/tuning/sft_gemini_summarization.ipynb)

> [!NOTE]
> 如要查看整合 Gen AI 評估服務的監督式微調範例，
> 請在下列其中一個環境中執行「Supervised Fine-Tuning with integrated Gen AI Evaluation」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)Open in Colab](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/gemini/tuning/sft_gemini_automatic_evaluation.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)Open in Colab Enterprise](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Ftuning%2Fsft_gemini_automatic_evaluation.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)Open
> in Agent Platform Workbench](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/generative-ai/main/gemini/tuning/sft_gemini_automatic_evaluation.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)View on GitHub](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/tuning/sft_gemini_automatic_evaluation.ipynb)

## 支援的模型

下列 Gemini 模型支援監督式調整：

#### 點按展開支援的模型

- [Gemini 3.8 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash.md.txt)
- [Gemini 3.5 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-flash-lite.md.txt)
- [Gemini 3.5 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-flash.md.txt)
- [Gemini 3.1 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-lite.md.txt)
- [Gemini 2.5 Pro](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-pro.md.txt)
- [Gemini 2.5 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-lite.md.txt)
- [Gemini 2.5 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash.md.txt)

## 建立調整工作

您可以使用 Google Cloud 控制台、Google Gen AI SDK、REST API 或
Colab Enterprise 建立監督式微調工作。

選用：（預先發布）對於 Gemini 2.5 與更早的模型，加入
`evaluationConfig`，即可在調整工作完成後，使用 Gen AI 評估服務自動[執行評估](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/run-evaluation)。此評估設定適用於
`us-central1` 區域。

### Console

> [!NOTE]
> **注意：** 使用控制台建立監督式微調工作僅適用於 Gemini 2.5 與更早的模型。

如要使用 Google Cloud 控制台以監督式微調調整文字模型，請執行下列步驟：

1. 在 Google Cloud 控制台的 Gemini Enterprise Agent Platform 區段中，前往 **Agent Studio** 頁面。

   [前往
   **Agent Studio**](https://console.cloud.google.com/agent-platform/generative/language/tuning)
2. 按一下 **Create tuned model**。
3. 在 **Model details** 下方，設定下列項目：
   1. 在 **Tuned model name** 欄位中，輸入新調整模型的名稱，最多 128 個字元。
   2. 在 **Base model** 欄位中，選取要調整的基礎模型。
   3. 在 **Region** 下拉欄位中，選取管線調整工作執行的區域，以及調整後模型部署的區域。
4. 在 **Tuning setting** 下方，設定下列項目：
   1. 在 **Number of epochs** 欄位中，輸入模型調整要執行的步驟數。
   2. 在 **Adapter Size** 欄位中，輸入模型調整要使用的轉接器大小。
   3. 在 **Learning rate multiplier** 欄位中，輸入每次疊代的步長。預設值為 1。.
5. 選用：如要停用中間檢查點、僅使用最新檢查點，請按一下 **Export last checkpoint only** 切換開關。
6. 按一下 **Continue**。

   **Tuning dataset** 頁面隨即開啟。
7. 如要上傳資料集檔案，請選取下列其中一項：
   1. 如果您尚未上傳資料集，請選取 **Upload file to Cloud Storage** 的選項按鈕。
      1. 在 **Select JSONL file** 欄位中，按一下 **Browse** 並選取您的資料集檔案。
      2. 在 **Dataset location** 欄位中，按一下 **Browse** 並選取您要儲存資料集檔案的 Cloud Storage 值區。
   2. 如果您的資料集檔案已在 Cloud Storage 值區中，請選取 **Existing file on Cloud Storage** 的選項按鈕。
      1. 在 **Cloud Storage file path** 欄位中，按一下 **Browse** 並選取資料集檔案所在的 Cloud Storage 值區。
8. （選用）如要在訓練期間取得驗證指標，請按一下 **Enable model validation** 切換開關。
   1. 在 **Validation dataset** 檔案中，輸入驗證資料集的 Cloud Storage 路徑。
9. 按一下 **Start Tuning**。

   您的新模型會出現在 **Tune and Distill 頁面**的 **Tuned Models** 區段下方。模型完成調整後，
   **Status** 會顯示 **Succeeded**。

### Python

安裝 Google Gen AI SDK：

```
pip install --upgrade google-genai
```

如需更多資訊，請參閱 [SDK 參考文件](https://googleapis.github.io/python-genai/)。

設定環境變數，以便搭配
Gemini Enterprise Agent Platform 使用 Google Gen AI SDK：

```
# Replace PROJECT_ID with your project ID, and set GOOGLE_CLOUD_LOCATION to
# the region where the tuning job runs.
export GOOGLE_CLOUD_PROJECT=PROJECT_ID
export GOOGLE_CLOUD_LOCATION=us # Use us-central1 for Gemini 2.5 and earlier models
export GOOGLE_GENAI_USE_ENTERPRISE=True
```

建立調整工作：

    import time

    from google import genai
    from google.genai.types import (
        CreateTuningJobConfig,
        EvaluationConfig,
        GcsDestination,
        HttpOptions,
        Metric,
        OutputConfig,
        TuningDataset,
        TuningValidationDataset,
    )

    # TODO(developer): Update and un-comment below line
    # output_gcs_uri = "gs://your-bucket/your-prefix"

    client = genai.Client(http_options=HttpOptions(api_version="v1beta1"))

    training_dataset = TuningDataset(
        gcs_uri="gs://cloud-samples-data/ai-platform/generative_ai/gemini/text/sft_train_data.jsonl",
    )
    validation_dataset = TuningValidationDataset(
        gcs_uri="gs://cloud-samples-data/ai-platform/generative_ai/gemini/text/sft_validation_data.jsonl",
    )

    evaluation_config = EvaluationConfig(
        metrics=[
            Metric(name="FLUENCY", prompt_template="""Evaluate this {prediction}""")
        ],
        output_config=OutputConfig(
            gcs_destination=GcsDestination(
                output_uri_prefix=output_gcs_uri,
            )
        ),
    )

    tuning_job = client.tunings.tune(
        base_model="gemini-3.5-flash",
        training_dataset=training_dataset,
        config=CreateTuningJobConfig(
            tuned_model_display_name="Example tuning job",
            validation_dataset=validation_dataset,
            evaluation_config=evaluation_config,
        ),
    )

    running_states = set(
        [
            "JOB_STATE_PENDING",
            "JOB_STATE_RUNNING",
        ]
    )

    while tuning_job.state in running_states:
        print(tuning_job.state)
        tuning_job = client.tunings.get(name=tuning_job.name)
        time.sleep(60)

    print(tuning_job.tuned_model.model)
    print(tuning_job.tuned_model.endpoint)
    print(tuning_job.experiment)
    # Example response:
    # projects/123456789012/locations/us-central1/models/1234567890@1
    # projects/123456789012/locations/us-central1/endpoints/123456789012345
    # projects/123456789012/locations/us-central1/metadataStores/default/contexts/tuning-experiment-2025010112345678

    if tuning_job.tuned_model.checkpoints:
        for i, checkpoint in enumerate(tuning_job.tuned_model.checkpoints):
            print(f"Checkpoint {i + 1}: ", checkpoint)
        # Example response:
        # Checkpoint 1:  checkpoint_id='1' epoch=1 step=10 endpoint='projects/123456789012/locations/us-central1/endpoints/123456789000000'
        # Checkpoint 2:  checkpoint_id='2' epoch=2 step=20 endpoint='projects/123456789012/locations/us-central1/endpoints/123456789012345'

### REST

如要建立模型調整工作，請使用 [`tuningJobs.create`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.tuningJobs/create.md.txt)
方法傳送 POST 請求。部分參數並非所有模型都支援。請確保只加入您要調整的模型適用的參數。


在使用任何請求資料之前，
請進行下列替換：

- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：您的[專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)。
- <var class="edit" scope="TUNING_JOB_REGION" translate="no">TUNING_JOB_REGION</var>：調整工作執行的[區域](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations.md.txt)。這也是調整後模型上傳的預設區域。對於 Gemini 3 與後續模型，請使用 `us` 或 `eu` 多區域端點。
- <var class="edit" scope="BASE_MODEL" translate="no">BASE_MODEL</var>：要調整的基礎模型名稱。
- <var class="edit" scope="TRAINING_DATASET_URI" translate="no">TRAINING_DATASET_URI</var>：訓練資料集的 Cloud Storage URI。資料集必須格式化為 JSONL 檔案。為獲得最佳結果，請提供至少 100 至 500 個範例。如需更多資訊，請參閱[關於監督式調整資料集](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/supervised-tuning/prepare-data.md.txt)。
- <var class="edit" scope="VALIDATION_DATASET_URI" translate="no">VALIDATION_DATASET_URI</var> 選用：驗證資料集檔案的 Cloud Storage URI。
- <var class="edit" scope="EPOCH_COUNT" translate="no">EPOCH_COUNT</var> 選用：訓練期間模型對整個訓練資料集進行的完整遍歷次數。如未設定，將使用[預先填入的建議值](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/tuning.md.txt#supervisedtuningspec)。
- <var class="edit" scope="ADAPTER_SIZE" translate="no">ADAPTER_SIZE</var> 選用：調整工作要使用的[轉接器大小](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/tuning.md.txt#adaptersize)。轉接器大小會影響調整工作的可訓練參數數量。轉接器越大，表示模型能學習更複雜的任務，但需要更大的訓練資料集與更長的訓練時間。
- <var class="edit" scope="LEARNING_RATE_MULTIPLIER" translate="no">LEARNING_RATE_MULTIPLIER</var> 選用：套用至建議學習率的乘數。如未設定，將使用[建議值](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/tuning.md.txt#supervisedtuningspec)。
- <var class="edit" scope="EXPORT_LAST_CHECKPOINT_ONLY" translate="no">EXPORT_LAST_CHECKPOINT_ONLY</var> 選用：設為 `true` 以僅使用最新檢查點。
- <var class="edit" scope="TUNED_MODEL_DISPLAYNAME" translate="no">TUNED_MODEL_DISPLAYNAME</var> 選用：調整後模型的顯示名稱。如未設定，系統會產生隨機名稱。
- <var class="edit" scope="KMS_KEY_NAME" translate="no">KMS_KEY_NAME</var> 選用：用於保護資源的客戶自行管理加密金鑰的 Cloud Key Management Service 資源識別碼。金鑰格式如下：`projects/my-project/locations/my-region/keyRings/my-kr/cryptoKeys/my-key`。金鑰必須與運算資源建立時所在的區域相同。如需更多資訊，請參閱[客戶自行管理的加密金鑰 (CMEK)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/cmek.md.txt)。
- <var class="edit" scope="SERVICE_ACCOUNT" translate="no">SERVICE_ACCOUNT</var> 選用：tuningJob 工作負載執行時所用的服務帳戶。如未指定，將使用專案中的 Agent Platform Secure Fine-Tuning Service Agent。請參閱 [Tuning Service Agent](https://cloud.google.com/iam/docs/service-agents#vertex-ai-secure-fine-tuning-service-account)。如果您計畫使用客戶自行管理的服務帳戶，必須將 `roles/aiplatform.tuningServiceAgent` 角色授予該服務帳戶。另請將 [Tuning Service Agent](https://cloud.google.com/iam/docs/service-agents#vertex-ai-secure-fine-tuning-service-account) 的 `roles/iam.serviceAccountTokenCreator` 角色授予客戶自行管理的服務帳戶。


HTTP 方法與網址：

```
POST https://aiplatform.TUNING_JOB_REGION.rep.googleapis.com/v1/projects/PROJECT_ID/locations/TUNING_JOB_REGION/tuningJobs
```


請求 JSON 主體：

```
{
  "baseModel": "BASE_MODEL",
  "supervisedTuningSpec" : {
      "trainingDatasetUri": "TRAINING_DATASET_URI",
      "validationDatasetUri": "VALIDATION_DATASET_URI",
      "hyperParameters": {
          "epochCount": EPOCH_COUNT,
          "adapterSize": "ADAPTER_SIZE",
          "learningRateMultiplier": LEARNING_RATE_MULTIPLIER
      },
      "exportLastCheckpointOnly": EXPORT_LAST_CHECKPOINT_ONLY
  },
  "tunedModelDisplayName": "TUNED_MODEL_DISPLAYNAME",
  "encryptionSpec": {
    "kmsKeyName": "KMS_KEY_NAME"
  },
  "serviceAccount": "SERVICE_ACCOUNT"
}
```

如要傳送請求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **注意：** 以下指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以您的使用者帳戶登入 `gcloud` CLI，或使用會自動將您登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，
並執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://aiplatform.TUNING_JOB_REGION.rep.googleapis.com/v1/projects/PROJECT_ID/locations/TUNING_JOB_REGION/tuningJobs"
```

#### PowerShell

> [!NOTE]
> **注意：** 以下指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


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
    -Uri "https://aiplatform.TUNING_JOB_REGION.rep.googleapis.com/v1/projects/PROJECT_ID/locations/TUNING_JOB_REGION/tuningJobs" | Select-Object -Expand Content
```

您應該會收到類似下列內容的 JSON 回應。

#### Response

```
{
  "name": "projects/PROJECT_ID/locations/TUNING_JOB_REGION/tuningJobs/TUNING_JOB_ID",
  "createTime": "CREATE_TIME",
  "updateTime": "UPDATE_TIME",
  "state": "STATE",
  "supervisedTuningSpec": {
        "trainingDatasetUri": "TRAINING_DATASET_URI",
        "validationDatasetUri": "VALIDATION_DATASET_URI",
        "hyperParameters": {
            "epochCount": EPOCH_COUNT,
            "adapterSize": "ADAPTER_SIZE",
            "learningRateMultiplier": LEARNING_RATE_MULTIPLIER
        }
    },
  "tunedModelDisplayName": "TUNED_MODEL_DISPLAYNAME",
  "encryptionSpec": {
    "kmsKeyName": "KMS_KEY_NAME"
  },
  "serviceAccount": "SERVICE_ACCOUNT"
}
```

#### Example curl command

```
PROJECT_ID=PROJECT_ID
LOCATION=us
curl \
-X POST \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json; charset=utf-8" \
"https://aiplatform.${LOCATION}.rep.googleapis.com/v1/projects/${PROJECT_ID}/locations/${LOCATION}/tuningJobs" \
-d \
$'{
   "baseModel": "gemini-3.5-flash",
   "supervisedTuningSpec" : {
      "trainingDatasetUri": "TRAINING_DATASET_URI",
      "validationDatasetUri": "VALIDATION_DATASET_URI"
   },
   "tunedModelDisplayName": "tuned_gemini"
}'
```

### REST

如要建立模型調整工作，請使用 [`tuningJobs.create`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.tuningJobs/create.md.txt)
方法傳送 POST 請求。部分參數並非所有模型都支援。請確保只加入您要調整的模型適用的參數。


在使用任何請求資料之前，
請進行下列替換：

- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：您的[專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)。
- <var class="edit" scope="TUNING_JOB_REGION" translate="no">TUNING_JOB_REGION</var>：調整工作執行的[區域](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations.md.txt)。這也是調整後模型上傳的預設區域。Gemini 2.5 與更早的模型不支援多區域端點。請使用區域端點，例如 `us-central1`。
- <var class="edit" scope="BASE_MODEL" translate="no">BASE_MODEL</var>：要調整的基礎模型名稱。
- <var class="edit" scope="TRAINING_DATASET_URI" translate="no">TRAINING_DATASET_URI</var>：訓練資料集的 Cloud Storage URI。資料集必須格式化為 JSONL 檔案。為獲得最佳結果，請提供至少 100 至 500 個範例。如需更多資訊，請參閱[關於監督式調整資料集](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/supervised-tuning/prepare-data.md.txt)。
- <var class="edit" scope="VALIDATION_DATASET_URI" translate="no">VALIDATION_DATASET_URI</var> 選用：驗證資料集檔案的 Cloud Storage URI。
- <var class="edit" scope="EPOCH_COUNT" translate="no">EPOCH_COUNT</var> 選用：訓練期間模型對整個訓練資料集進行的完整遍歷次數。如未設定，將使用[預先填入的建議值](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/tuning.md.txt#supervisedtuningspec)。
- <var class="edit" scope="ADAPTER_SIZE" translate="no">ADAPTER_SIZE</var> 選用：調整工作要使用的[轉接器大小](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/tuning.md.txt#adaptersize)。轉接器大小會影響調整工作的可訓練參數數量。轉接器越大，表示模型能學習更複雜的任務，但需要更大的訓練資料集與更長的訓練時間。
- <var class="edit" scope="LEARNING_RATE_MULTIPLIER" translate="no">LEARNING_RATE_MULTIPLIER</var> 選用：套用至建議學習率的乘數。如未設定，將使用[建議值](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/tuning.md.txt#supervisedtuningspec)。
- <var class="edit" scope="EXPORT_LAST_CHECKPOINT_ONLY" translate="no">EXPORT_LAST_CHECKPOINT_ONLY</var> 選用：設為 `true` 以僅使用最新檢查點。
- <var class="edit" scope="METRIC_SPEC" translate="no">METRIC_SPEC</var> 選用：您用來透過 Gen AI 評估服務執行評估的一或多個[指標規格](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/evaluation.md.txt)。您可以使用下列指標規格：`pointwiseMetricSpec`、`pairwiseMetricSpec`、`exactMatchSpec`、`bleuSpec` 與 `rougeSpec`。
- <var class="edit" scope="METRIC_SPEC_FIELD_NAME" translate="no">METRIC_SPEC_FIELD_NAME</var> 選用：您所選指標規格的必填欄位。例如 `metricPromptTemplate`
- <var class="edit" scope="METRIC_SPEC_FIELD_CONTENT" translate="no">METRIC_SPEC_FIELD_CONTENT</var> 選用：您所選指標規格的欄位內容。例如，您可以為逐點評估使用下列欄位內容：`"Evaluate the fluency of this sentence: {response}. Give score from 0 to
  1. 0 - not fluent at all. 1 - very fluent."`
- <var class="edit" scope="CLOUD_STORAGE_BUCKET" translate="no">CLOUD_STORAGE_BUCKET</var> 選用：用於儲存 Gen AI 評估服務所執行評估結果的 Cloud Storage 值區。
- <var class="edit" scope="TUNED_MODEL_DISPLAYNAME" translate="no">TUNED_MODEL_DISPLAYNAME</var> 選用：調整後模型的顯示名稱。如未設定，系統會產生隨機名稱。
- <var class="edit" scope="KMS_KEY_NAME" translate="no">KMS_KEY_NAME</var> 選用：用於保護資源的客戶自行管理加密金鑰的 Cloud Key Management Service 資源識別碼。金鑰格式如下：`projects/my-project/locations/my-region/keyRings/my-kr/cryptoKeys/my-key`。金鑰必須與運算資源建立時所在的區域相同。如需更多資訊，請參閱[客戶自行管理的加密金鑰 (CMEK)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/cmek.md.txt)。
- <var class="edit" scope="SERVICE_ACCOUNT" translate="no">SERVICE_ACCOUNT</var> 選用：tuningJob 工作負載執行時所用的服務帳戶。如未指定，將使用專案中的 Agent Platform Secure Fine-Tuning Service Agent。請參閱 [Tuning Service Agent](https://cloud.google.com/iam/docs/service-agents#vertex-ai-secure-fine-tuning-service-account)。如果您計畫使用客戶自行管理的服務帳戶，必須將 `roles/aiplatform.tuningServiceAgent` 角色授予該服務帳戶。另請將 [Tuning Service Agent](https://cloud.google.com/iam/docs/service-agents#vertex-ai-secure-fine-tuning-service-account) 的 `roles/iam.serviceAccountTokenCreator` 角色授予客戶自行管理的服務帳戶。


HTTP 方法與網址：

```
POST https://TUNING_JOB_REGION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/TUNING_JOB_REGION/tuningJobs
```


請求 JSON 主體：

```
{
  "baseModel": "BASE_MODEL",
  "supervisedTuningSpec" : {
      "trainingDatasetUri": "TRAINING_DATASET_URI",
      "validationDatasetUri": "VALIDATION_DATASET_URI",
      "hyperParameters": {
          "epochCount": EPOCH_COUNT,
          "adapterSize": "ADAPTER_SIZE",
          "learningRateMultiplier": LEARNING_RATE_MULTIPLIER
      },
      "exportLastCheckpointOnly": EXPORT_LAST_CHECKPOINT_ONLY,
      "evaluationConfig": {
          "metrics": [
              {
                  "aggregationMetrics": ["AVERAGE", "STANDARD_DEVIATION"],
                  "METRIC_SPEC": {
                      "METRIC_SPEC_FIELD_NAME":
                          METRIC_SPEC_FIELD_CONTENT
                  }
              }
          ],
          "outputConfig": {
              "gcsDestination": {
                  "outputUriPrefix": "CLOUD_STORAGE_BUCKET"
              }
          }
      }
  },
  "tunedModelDisplayName": "TUNED_MODEL_DISPLAYNAME",
  "encryptionSpec": {
    "kmsKeyName": "KMS_KEY_NAME"
  },
  "serviceAccount": "SERVICE_ACCOUNT"
}
```

如要傳送請求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **注意：** 以下指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以您的使用者帳戶登入 `gcloud` CLI，或使用會自動將您登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，
並執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://TUNING_JOB_REGION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/TUNING_JOB_REGION/tuningJobs"
```

#### PowerShell

> [!NOTE]
> **注意：** 以下指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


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
    -Uri "https://TUNING_JOB_REGION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/TUNING_JOB_REGION/tuningJobs" | Select-Object -Expand Content
```

您應該會收到類似下列內容的 JSON 回應。

#### Response

```
{
  "name": "projects/PROJECT_ID/locations/TUNING_JOB_REGION/tuningJobs/TUNING_JOB_ID",
  "createTime": "CREATE_TIME",
  "updateTime": "UPDATE_TIME",
  "state": "STATE",
  "supervisedTuningSpec": {
        "trainingDatasetUri": "TRAINING_DATASET_URI",
        "validationDatasetUri": "VALIDATION_DATASET_URI",
        "hyperParameters": {
            "epochCount": EPOCH_COUNT,
            "adapterSize": "ADAPTER_SIZE",
            "learningRateMultiplier": LEARNING_RATE_MULTIPLIER
        }
    },
  "tunedModelDisplayName": "TUNED_MODEL_DISPLAYNAME",
  "encryptionSpec": {
    "kmsKeyName": "KMS_KEY_NAME"
  },
  "serviceAccount": "SERVICE_ACCOUNT"
}
```

#### Example curl command

```
PROJECT_ID=PROJECT_ID
LOCATION=us-central1
curl \
-X POST \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json; charset=utf-8" \
"https://${LOCATION}-aiplatform.googleapis.com/v1/projects/${PROJECT_ID}/locations/${LOCATION}/tuningJobs" \
-d \
$'{
   "baseModel": "gemini-2.5-flash",
   "supervisedTuningSpec" : {
      "trainingDatasetUri": "TRAINING_DATASET_URI",
      "validationDatasetUri": "VALIDATION_DATASET_URI"
   },
   "tunedModelDisplayName": "tuned_gemini"
}'
```

### Colab Enterprise

您可以使用 Colab Enterprise 中的側邊面板，在 Agent Platform 中建立模型調整工作。側邊面板會將相關程式碼片段加入您的筆記本。接著，您修改這些程式碼片段並執行，即可建立調整工作。如需進一步瞭解如何搭配 Agent Platform 調整工作使用側邊面板，請參閱[與 Agent Platform 互動以調整模型](https://docs.cloud.google.com/colab/docs/tuning)。

1. 在 Google Cloud 控制台中，前往
   Colab Enterprise **My notebooks** 頁面。

   [前往 My notebooks](https://console.cloud.google.com/colab/notebooks)
2. 在 **Region** 選單中，選取包含您筆記本的區域。

3. 按一下您要開啟的筆記本。如果您尚未建立筆記本，
   請[建立筆記本](https://docs.cloud.google.com/colab/docs/create-console-quickstart.md.txt#create)。

4.
   在筆記本右側的側邊面板中，按一下
   ![](https://docs.cloud.google.com/static/colab/images/icon-tuning.png) **Tuning**
   按鈕。

   側邊面板隨即展開 **Tuning** 分頁。
5. 按一下 **Tune a Gemini model** 按鈕。


   Colab Enterprise 會將用於調整 Gemini 模型的程式碼儲存格加入您的筆記本。
6.
   在筆記本中，找到儲存參數值的程式碼儲存格。
   您將使用這些參數與 Agent Platform 互動。

7. 更新下列參數的值：

   - `PROJECT_ID`：您的筆記本所在的專案 ID。
   - `REGION`：您的筆記本所在的區域。
   - `TUNED_MODEL_DISPLAY_NAME`：調整後模型的名稱。
8. 在下一個程式碼儲存格中，更新模型調整參數：

   - `source_model`：您要使用的 Gemini 模型，例如 `gemini-2.0-flash-001`。
   - `train_dataset`：訓練資料集的網址。
   - `validation_dataset`：驗證資料集的網址。
   - 視需要調整其餘參數。
9. 執行側邊面板加入筆記本的程式碼儲存格。

10.
    最後一個程式碼儲存格執行完畢後，按一下隨即出現的
    ![](https://docs.cloud.google.com/static/colab/images/icon-tuning.png) **View
    tuning job** 按鈕。

11. 側邊面板會顯示您模型調整工作的相關資訊。

    - **Monitor** 分頁會在指標就緒時顯示調整指標。
    - **Dataset** 分頁會在資料集處理完畢後，顯示資料集的摘要與指標。
    - **Details** 分頁會顯示調整工作的相關資訊，例如調整方法與您使用的基礎模型（來源模型）。
12.
    調整工作完成後，您可以直接從
    **Tuning details** 分頁前往可測試模型的頁面。
    按一下 **Test**。


    Google Cloud 控制台隨即開啟 Agent Platform
    **Text chat** 頁面，您可以在該頁面測試模型。

### 調整超參數

建議您第一次提交調整工作時，不要變更超參數。預設值是根據我們的基準測試結果得出的建議值，可產生最佳的模型輸出品質。

- Epochs：訓練期間模型對整個訓練資料集進行的完整遍歷次數。Gemini Enterprise Agent Platform 會自動依您的訓練資料集大小調整預設值。此值以基準測試結果為基礎，旨在最佳化模型輸出品質。
- Adapter size：調整工作要使用的轉接器大小。轉接器大小會影響調整工作的可訓練參數數量。轉接器越大，表示模型能學習更複雜的任務，但需要更大的訓練資料集與更長的訓練時間。
- Learning rate multiplier：套用至建議學習率的乘數。您可以提高此值以更快收斂，或降低此值以避免過度配適。

如需瞭解監督式微調最佳做法的討論，請參閱部落格文章
[Supervised Fine Tuning for Gemini: A best practices
guide](https://cloud.google.com/blog/products/ai-machine-learning/master-gemini-sft)。

## 查看調整工作清單

您可以使用 Google Cloud 控制台、Google Gen AI SDK 查看目前專案中的調整工作清單，或使用 [`tuningJobs.list`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.tuningJobs/list.md.txt) 方法傳送 GET 請求。

### Console

> [!NOTE]
> **注意：** 使用控制台查看監督式微調工作僅適用於 Gemini 2.5 與更早的模型。


如要在 Google Cloud 控制台查看您的調整工作，請前往
**Agent Studio** 頁面。


[前往 Agent Studio](https://console.cloud.google.com/agent-platform/generative/language/tuning)


您的 Gemini 調整工作會列在
**Tuned Models** 區段下方的表格中。

### Python

    from google import genai
    from google.genai.types import HttpOptions

    client = genai.Client(http_options=HttpOptions(api_version="v1"))

    responses = client.tunings.list()
    for response in responses:
        print(response.name)
        # Example response:
        # projects/123456789012/locations/us-central1/tuningJobs/123456789012345

### REST


如要查看模型調整工作清單，請使用
[`tuningJobs.list`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.tuningJobs/list.md.txt)
方法傳送 GET 請求。


在使用任何請求資料之前，
請進行下列替換：

- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：您的[專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)。
- <var class="edit" scope="TUNING_JOB_REGION" translate="no">TUNING_JOB_REGION</var>：調整工作執行的[區域](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations.md.txt)。這也是調整後模型上傳的預設區域。


HTTP 方法與網址：

```
GET https://aiplatform.TUNING_JOB_REGION.rep.googleapis.com/v1/projects/PROJECT_ID/locations/TUNING_JOB_REGION/tuningJobs
```

如要傳送請求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **注意：** 以下指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以您的使用者帳戶登入 `gcloud` CLI，或使用會自動將您登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


執行下列指令：

```
curl -X GET \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://aiplatform.TUNING_JOB_REGION.rep.googleapis.com/v1/projects/PROJECT_ID/locations/TUNING_JOB_REGION/tuningJobs"
```

#### PowerShell

> [!NOTE]
> **注意：** 以下指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method GET `
    -Headers $headers `
    -Uri "https://aiplatform.TUNING_JOB_REGION.rep.googleapis.com/v1/projects/PROJECT_ID/locations/TUNING_JOB_REGION/tuningJobs" | Select-Object -Expand Content
```

您應該會收到類似下列內容的 JSON 回應。

#### Response

```
{
  "tuningJobs": [
    TUNING_JOB_1, TUNING_JOB_2, ...
  ]
}
```

### REST


如要查看模型調整工作清單，請使用
[`tuningJobs.list`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.tuningJobs/list.md.txt)
方法傳送 GET 請求。


在使用任何請求資料之前，
請進行下列替換：

- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：您的[專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)。
- <var class="edit" scope="TUNING_JOB_REGION" translate="no">TUNING_JOB_REGION</var>：調整工作執行的[區域](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations.md.txt)。這也是調整後模型上傳的預設區域。


HTTP 方法與網址：

```
GET https://TUNING_JOB_REGION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/TUNING_JOB_REGION/tuningJobs
```

如要傳送請求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **注意：** 以下指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以您的使用者帳戶登入 `gcloud` CLI，或使用會自動將您登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


執行下列指令：

```
curl -X GET \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://TUNING_JOB_REGION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/TUNING_JOB_REGION/tuningJobs"
```

#### PowerShell

> [!NOTE]
> **注意：** 以下指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method GET `
    -Headers $headers `
    -Uri "https://TUNING_JOB_REGION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/TUNING_JOB_REGION/tuningJobs" | Select-Object -Expand Content
```

您應該會收到類似下列內容的 JSON 回應。

#### Response

```
{
  "tuningJobs": [
    TUNING_JOB_1, TUNING_JOB_2, ...
  ]
}
```

## 取得調整工作的詳細資料

您可以使用 Google Cloud 控制台、Google Gen AI SDK 取得目前專案中調整工作的詳細資料，或使用 [`tuningJobs.get`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.tuningJobs/get.md.txt) 方法傳送 GET 請求。

### Console

> [!NOTE]
> **注意：** 使用控制台查看監督式微調工作的詳細資料僅適用於 Gemini 2.5 與更早的模型。

1.
   如要在 Google Cloud 控制台查看您的調整工作，請前往
   **Agent Studio** 頁面。


   [前往 Agent Studio](https://console.cloud.google.com/agent-platform/generative/language/tuning)
2.
   在 **Tuned Models** 表格中，找到您的模型並按一下 **Details**。


   頁面會顯示您模型的詳細資料。

### Python

    from google import genai
    from google.genai.types import HttpOptions

    client = genai.Client(http_options=HttpOptions(api_version="v1"))

    # Get the tuning job and the tuned model.
    # Eg. tuning_job_name = "projects/123456789012/locations/us-central1/tuningJobs/123456789012345"
    tuning_job = client.tunings.get(name=tuning_job_name)

    print(tuning_job.tuned_model.model)
    print(tuning_job.tuned_model.endpoint)
    print(tuning_job.experiment)
    # Example response:
    # projects/123456789012/locations/us-central1/models/1234567890@1
    # projects/123456789012/locations/us-central1/endpoints/123456789012345
    # projects/123456789012/locations/us-central1/metadataStores/default/contexts/tuning-experiment-2025010112345678

### REST


如要查看模型調整工作的詳細資料，請使用
[`tuningJobs.get`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.tuningJobs/get.md.txt)
方法傳送 GET 請求，並指定 `TUNING_JOB_ID`。


在使用任何請求資料之前，
請進行下列替換：

- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：您的[專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)。
- <var class="edit" scope="TUNING_JOB_REGION" translate="no">TUNING_JOB_REGION</var>：調整工作執行的[區域](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations.md.txt)。這也是調整後模型上傳的預設區域。
- <var class="edit" scope="TUNING_JOB_ID" translate="no">TUNING_JOB_ID</var>：調整工作的 ID。


HTTP 方法與網址：

```
GET https://aiplatform.TUNING_JOB_REGION.rep.googleapis.com/v1/projects/PROJECT_ID/locations/TUNING_JOB_REGION/tuningJobs/TUNING_JOB_ID
```

如要傳送請求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **注意：** 以下指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以您的使用者帳戶登入 `gcloud` CLI，或使用會自動將您登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


執行下列指令：

```
curl -X GET \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://aiplatform.TUNING_JOB_REGION.rep.googleapis.com/v1/projects/PROJECT_ID/locations/TUNING_JOB_REGION/tuningJobs/TUNING_JOB_ID"
```

#### PowerShell

> [!NOTE]
> **注意：** 以下指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method GET `
    -Headers $headers `
    -Uri "https://aiplatform.TUNING_JOB_REGION.rep.googleapis.com/v1/projects/PROJECT_ID/locations/TUNING_JOB_REGION/tuningJobs/TUNING_JOB_ID" | Select-Object -Expand Content
```

您應該會收到類似下列內容的 JSON 回應。

#### Response

```
{
  "name": "projects/PROJECT_ID/locations/TUNING_JOB_REGION/tuningJobs/TUNING_JOB_ID",
  "tunedModelDisplayName": "TUNED_MODEL_DISPLAYNAME",
  "createTime": "CREATE_TIME",
  "endTime": "END_TIME",
  "tunedModel": {
      "model": "projects/PROJECT_ID/locations/TUNING_JOB_REGION/models/MODEL_ID",
      "endpoint": "projects/PROJECT_ID/locations/TUNING_JOB_REGION/endpoints/ENDPOINT_ID"
  },
  "experiment": "projects/PROJECT_ID/locations/TUNING_JOB_REGION/metadataStores/default/contexts/EXPERIMENT_ID",
  "tuningDataStats": {
      "supervisedTuningDataStats": {
          "tuningDatasetExampleCount": "TUNING_DATASET_EXAMPLE_COUNT",
          "totalBillableTokenCount": "TOTAL_BILLABLE_TOKEN_COUNT",
          "tuningStepCount": "TUNING_STEP_COUNT"
      }
  },
  "state": "STATE",
  "supervisedTuningSpec" : {
        "trainingDatasetUri": "TRAINING_DATASET_URI",
        "validationDatasetUri": "VALIDATION_DATASET_URI",
        "hyperParameters": {
            "epochCount": EPOCH_COUNT,
            "learningRateMultiplier": LEARNING_RATE_MULTIPLIER
        }
    }
}
```

### REST


如要查看模型調整工作的詳細資料，請使用
[`tuningJobs.get`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.tuningJobs/get.md.txt)
方法傳送 GET 請求，並指定 `TUNING_JOB_ID`。


在使用任何請求資料之前，
請進行下列替換：

- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：您的[專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)。
- <var class="edit" scope="TUNING_JOB_REGION" translate="no">TUNING_JOB_REGION</var>：調整工作執行的[區域](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations.md.txt)。這也是調整後模型上傳的預設區域。
- <var class="edit" scope="TUNING_JOB_ID" translate="no">TUNING_JOB_ID</var>：調整工作的 ID。


HTTP 方法與網址：

```
GET https://TUNING_JOB_REGION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/TUNING_JOB_REGION/tuningJobs/TUNING_JOB_ID
```

如要傳送請求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **注意：** 以下指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以您的使用者帳戶登入 `gcloud` CLI，或使用會自動將您登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


執行下列指令：

```
curl -X GET \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://TUNING_JOB_REGION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/TUNING_JOB_REGION/tuningJobs/TUNING_JOB_ID"
```

#### PowerShell

> [!NOTE]
> **注意：** 以下指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method GET `
    -Headers $headers `
    -Uri "https://TUNING_JOB_REGION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/TUNING_JOB_REGION/tuningJobs/TUNING_JOB_ID" | Select-Object -Expand Content
```

您應該會收到類似下列內容的 JSON 回應。

#### Response

```
{
  "name": "projects/PROJECT_ID/locations/TUNING_JOB_REGION/tuningJobs/TUNING_JOB_ID",
  "tunedModelDisplayName": "TUNED_MODEL_DISPLAYNAME",
  "createTime": "CREATE_TIME",
  "endTime": "END_TIME",
  "tunedModel": {
      "model": "projects/PROJECT_ID/locations/TUNING_JOB_REGION/models/MODEL_ID",
      "endpoint": "projects/PROJECT_ID/locations/TUNING_JOB_REGION/endpoints/ENDPOINT_ID"
  },
  "experiment": "projects/PROJECT_ID/locations/TUNING_JOB_REGION/metadataStores/default/contexts/EXPERIMENT_ID",
  "tuningDataStats": {
      "supervisedTuningDataStats": {
          "tuningDatasetExampleCount": "TUNING_DATASET_EXAMPLE_COUNT",
          "totalBillableTokenCount": "TOTAL_BILLABLE_TOKEN_COUNT",
          "tuningStepCount": "TUNING_STEP_COUNT"
      }
  },
  "state": "STATE",
  "supervisedTuningSpec" : {
        "trainingDatasetUri": "TRAINING_DATASET_URI",
        "validationDatasetUri": "VALIDATION_DATASET_URI",
        "hyperParameters": {
            "epochCount": EPOCH_COUNT,
            "learningRateMultiplier": LEARNING_RATE_MULTIPLIER
        }
    }
}
```

## 取消調整工作

您可以使用 Google Cloud 控制台、Google Gen AI SDK 取消目前專案中的調整工作，或使用 [`tuningJobs.cancel`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.tuningJobs/cancel.md.txt) 方法傳送 POST 請求。

### Console

> [!NOTE]
> **注意：** 使用控制台取消監督式微調工作僅適用於 Gemini 2.5 與更早的模型。

1.
   如要在 Google Cloud 控制台取消調整工作，請前往
   **Agent Studio** 頁面。


   [前往 Agent Studio](https://console.cloud.google.com/agent-platform/generative/language/tuning)
2. 在 **Tuned Models** 表格中，按一下 **Manage run**。
3. 按一下 **Cancel**。

### Python

    from google import genai
    from google.genai.types import HttpOptions


    def cancel_tuning_job(tuning_job_name: str) -> None:
        client = genai.Client(http_options=HttpOptions(api_version="v1"))

        # Cancel the tuning job.
        # Eg. tuning_job_name = "projects/123456789012/locations/us-central1/tuningJobs/123456789012345"
        client.tunings.cancel(name=tuning_job_name)

### REST


如要取消模型調整工作，請使用
[`tuningJobs.cancel`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.tuningJobs/cancel.md.txt)
方法傳送 POST 請求，並指定 `TUNING_JOB_ID`。


在使用任何請求資料之前，
請進行下列替換：

- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：您的[專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)。
- <var class="edit" scope="TUNING_JOB_REGION" translate="no">TUNING_JOB_REGION</var>：調整工作執行的[區域](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations.md.txt)。這也是調整後模型上傳的預設區域。
- <var class="edit" scope="TUNING_JOB_ID" translate="no">TUNING_JOB_ID</var>：調整工作的 ID。


HTTP 方法與網址：

```
POST https://aiplatform.TUNING_JOB_REGION.rep.googleapis.com/v1/projects/PROJECT_ID/locations/TUNING_JOB_REGION/tuningJobs/TUNING_JOB_ID:cancel
```

如要傳送請求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **注意：** 以下指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以您的使用者帳戶登入 `gcloud` CLI，或使用會自動將您登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d "" \
     "https://aiplatform.TUNING_JOB_REGION.rep.googleapis.com/v1/projects/PROJECT_ID/locations/TUNING_JOB_REGION/tuningJobs/TUNING_JOB_ID:cancel"
```

#### PowerShell

> [!NOTE]
> **注意：** 以下指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -Uri "https://aiplatform.TUNING_JOB_REGION.rep.googleapis.com/v1/projects/PROJECT_ID/locations/TUNING_JOB_REGION/tuningJobs/TUNING_JOB_ID:cancel" | Select-Object -Expand Content
```

您應該會收到類似下列內容的 JSON 回應。

#### Response

```
{}
```

### REST


如要取消模型調整工作，請使用
[`tuningJobs.cancel`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.tuningJobs/cancel.md.txt)
方法傳送 POST 請求，並指定 `TUNING_JOB_ID`。


在使用任何請求資料之前，
請進行下列替換：

- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：您的[專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)。
- <var class="edit" scope="TUNING_JOB_REGION" translate="no">TUNING_JOB_REGION</var>：調整工作執行的[區域](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations.md.txt)。這也是調整後模型上傳的預設區域。
- <var class="edit" scope="TUNING_JOB_ID" translate="no">TUNING_JOB_ID</var>：調整工作的 ID。


HTTP 方法與網址：

```
POST https://TUNING_JOB_REGION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/TUNING_JOB_REGION/tuningJobs/TUNING_JOB_ID:cancel
```

如要傳送請求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **注意：** 以下指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以您的使用者帳戶登入 `gcloud` CLI，或使用會自動將您登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d "" \
     "https://TUNING_JOB_REGION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/TUNING_JOB_REGION/tuningJobs/TUNING_JOB_ID:cancel"
```

#### PowerShell

> [!NOTE]
> **注意：** 以下指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -Uri "https://TUNING_JOB_REGION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/TUNING_JOB_REGION/tuningJobs/TUNING_JOB_ID:cancel" | Select-Object -Expand Content
```

您應該會收到類似下列內容的 JSON 回應。

#### Response

```
{}
```

> [!NOTE]
> **注意：** 如果您已設定 Gen AI 評估服務在調整期間自動執行，即使您取消調整工作，任何進行中的評估仍會執行至完成。

## 評估調整後的模型

如果您沒有[設定 Gen AI 評估服務](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/supervised-tuning/use.md.txt#create_a_text_model_supervised_tuning_job)在調整工作後自動執行，您可以透過 Google Gen AI SDK，以與基礎
Gemini 相同的方式與調整後模型端點互動，或使用 `generateContent` 方法傳送 POST 請求。

> [!NOTE]
> **注意：** 對於全域端點供應服務，REST 網址應使用 `aiplatform.googleapis.com`，而非 `.rep.googleapis.com` 多區域端點。請使用下列端點格式：
>
> ```
> https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/endpoints/ENDPOINT_ID:generateContent
> ```

對於思考模型，請在調整後的任務上將思考預算設為 `0`（適用於 Gemini 2.5 與更早的模型）、將思考層級設為 `LOW`（適用於 Gemini 3.8 Flash），或將思考層級設為 `MINIMAL`（適用於其他 Gemini 3 模型），以提升效能並降低成本。在監督式微調期間，模型會適應調整資料集中的基準真值，並省略思考過程。因此，調整後的模型只需極少思考預算或無需思考預算，即可有效處理任務。

下列範例以問題「Why is sky blue?」提示模型。

### Console

> [!NOTE]
> **注意：** 使用控制台測試調整後的模型僅適用於 Gemini 2.5 與更早的模型。

1.
   如要在 Google Cloud 控制台查看調整後模型的詳細資料，請前往
   **Agent Studio** 頁面。


   [前往 Agent Studio](https://console.cloud.google.com/agent-platform/generative/language/tuning)
2.
   在 **Tuned Models** 表格中，選取 **Test**。


   頁面隨即顯示，您可以在該頁面與調整後的模型建立對話。

### Python

    from google import genai
    from google.genai.types import HttpOptions

    client = genai.Client(http_options=HttpOptions(api_version="v1"))

    # Get the tuning job and the tuned model.
    # Eg. tuning_job_name = "projects/123456789012/locations/us-central1/tuningJobs/123456789012345"
    tuning_job = client.tunings.get(name=tuning_job_name)

    contents = "Why is the sky blue?"

    # Predicts with the tuned endpoint.
    response = client.models.generate_content(
        model=tuning_job.tuned_model.endpoint,
        contents=contents,
    )
    print(response.text)
    # Example response:
    # The sky is blue because ...

### REST


如要使用提示詞測試調整後的模型，請傳送 POST 請求並
指定 `MREP_LOCATION` 與 `ENDPOINT_ID`。
對於全域端點供應服務，請使用上方注意事項中所述的 `aiplatform.googleapis.com`
端點格式。


在使用任何請求資料之前，
請進行下列替換：

- <var class="edit" scope="MREP_LOCATION" translate="no">MREP_LOCATION</var>：調整工作執行所在的 Google Cloud 多區域端點位置。
- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：您的[專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)。
- <var class="edit" scope="ENDPOINT_ID" translate="no">ENDPOINT_ID</var>：從 GET API 取得的調整後模型端點 ID。
- <var class="edit" scope="TEMPERATURE" translate="no">TEMPERATURE</var>：溫度用於回應產生期間的取樣，發生於套用 `topP` 與 `topK` 時。溫度控制 token 選取的隨機程度。較低的溫度適合需要較不開放或較不具創意回應的提示詞，較高的溫度則可帶來更多樣或更具創意的結果。溫度為 `0` 表示永遠選取機率最高的 token。在此情況下，給定提示詞的回應大多是確定性的，但仍可能有少量變化。

  如果模型傳回的回應太過通用、太短，或模型給出備援
  回應，請嘗試提高溫度。如果模型進入無限產生，將
  溫度提高至至少 `0.1` 可能改善結果。
  `1.0` 是建議的溫度起始值。
- <var class="edit" scope="TOP_P" translate="no">TOP_P</var>：Top-P 改變模型選取輸出 token 的方式。系統會依機率由高至低選取 token，直到其機率總和等於 top-P 值。例如，若 token A、B、C 的機率分別為 0.3、0.2、0.1，且 top-P 值為 `0.5`，模型會使用溫度選取 A 或 B 作為下一個 token，並將 C 排除為候選。

  指定較低的值可獲得較不隨機的回應，較高的值則可獲得較
  隨機的回應。
- <var class="edit" scope="TOP_K" translate="no">TOP_K</var>：Top-K 改變模型選取輸出 token 的方式。top-K 為 `1` 表示下一個選取的 token 是模型詞彙中機率最高的 token（也稱為貪婪解碼），top-K 為 `3` 則表示下一個 token 會使用溫度從機率最高的三個 token 中選取。

  在每個 token 選取步驟中，系統會對機率
  最高的 top-K 個 token 取樣。接著再依 top-P 進一步篩選 token，
  最終 token 使用溫度取樣選出。

  指定較低的值可獲得較不隨機的回應，較高的值則可獲得較
  隨機的回應。
- <var class="edit" scope="MAX_OUTPUT_TOKENS" translate="no">MAX_OUTPUT_TOKENS</var>：回應中可產生的 token 數量上限。一個 token 約為四個字元。100 個 token 約相當於 60-80 個單字。

  指定較低的值可獲得較短的回應，較高的值則可獲得可能較長的
  回應。


HTTP 方法與網址：

```
POST https://aiplatform.MREP_LOCATION.rep.googleapis.com/v1/projects/PROJECT_ID/locations/MREP_LOCATION/endpoints/ENDPOINT_ID:generateContent
```


請求 JSON 主體：

```
{
    "contents": [
        {
            "role": "USER",
            "parts": [
                {
                    "text": "Why is sky blue?"
                }
            ]
        }
    ],
    "generationConfig": {
        "temperature": TEMPERATURE,
        "topP": TOP_P,
        "topK": TOP_K,
        "maxOutputTokens": MAX_OUTPUT_TOKENS
    }
}
```

如要傳送請求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **注意：** 以下指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以您的使用者帳戶登入 `gcloud` CLI，或使用會自動將您登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，
並執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://aiplatform.MREP_LOCATION.rep.googleapis.com/v1/projects/PROJECT_ID/locations/MREP_LOCATION/endpoints/ENDPOINT_ID:generateContent"
```

#### PowerShell

> [!NOTE]
> **注意：** 以下指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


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
    -Uri "https://aiplatform.MREP_LOCATION.rep.googleapis.com/v1/projects/PROJECT_ID/locations/MREP_LOCATION/endpoints/ENDPOINT_ID:generateContent" | Select-Object -Expand Content
```

您應該會收到類似下列內容的 JSON 回應。

#### Response

```
{
  "candidates": [
    {
      "content": {
        "role": "model",
        "parts": [
          {
            "text": "The sky appears blue due to a phenomenon called Rayleigh
            scattering, where shorter blue wavelengths of sunlight are scattered
            more strongly by the Earth's atmosphere than longer red
            wavelengths."
          }
        ]
      },
      "finishReason": "STOP",
      "safetyRatings": [
        {
          "category": "HARM_CATEGORY_HATE_SPEECH",
          "probability": "NEGLIGIBLE",
          "probabilityScore": 0.06325052,
          "severity": "HARM_SEVERITY_NEGLIGIBLE",
          "severityScore": 0.03179867
        },
        {
          "category": "HARM_CATEGORY_DANGEROUS_CONTENT",
          "probability": "NEGLIGIBLE",
          "probabilityScore": 0.09334688,
          "severity": "HARM_SEVERITY_NEGLIGIBLE",
          "severityScore": 0.027742893
        },
        {
          "category": "HARM_CATEGORY_HARASSMENT",
          "probability": "NEGLIGIBLE",
          "probabilityScore": 0.17356819,
          "severity": "HARM_SEVERITY_NEGLIGIBLE",
          "severityScore": 0.025419652
        },
        {
          "category": "HARM_CATEGORY_SEXUALLY_EXPLICIT",
          "probability": "NEGLIGIBLE",
          "probabilityScore": 0.07864238,
          "severity": "HARM_SEVERITY_NEGLIGIBLE",
          "severityScore": 0.020332353
        }
      ]
    }
  ],
  "usageMetadata": {
    "promptTokenCount": 5,
    "candidatesTokenCount": 33,
    "totalTokenCount": 38
  }
}
```

### REST


如要使用提示詞測試調整後的模型，請傳送 POST 請求並
指定 `ENDPOINT_ID`。


在使用任何請求資料之前，
請進行下列替換：

- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：您的[專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)。
- <var class="edit" scope="TUNING_JOB_REGION" translate="no">TUNING_JOB_REGION</var>：調整工作執行的區域。這也是調整後模型上傳的預設區域。
- <var class="edit" scope="ENDPOINT_ID" translate="no">ENDPOINT_ID</var>：從 GET API 取得的調整後模型端點 ID。
- <var class="edit" scope="TEMPERATURE" translate="no">TEMPERATURE</var>：溫度用於回應產生期間的取樣，發生於套用 `topP` 與 `topK` 時。溫度控制 token 選取的隨機程度。較低的溫度適合需要較不開放或較不具創意回應的提示詞，較高的溫度則可帶來更多樣或更具創意的結果。溫度為 `0` 表示永遠選取機率最高的 token。在此情況下，給定提示詞的回應大多是確定性的，但仍可能有少量變化。

  如果模型傳回的回應太過通用、太短，或模型給出備援回應，請嘗試提高溫度。如果模型進入無限產生，提高溫度至至少 `0.1` 可能改善結果。
  `1.0` 是建議的溫度起始值。
- <var class="edit" scope="TOP_P" translate="no">TOP_P</var>：Top-P 改變模型選取輸出 token 的方式。系統會依機率由高至低選取 token，直到其機率總和等於 top-P 值。例如，若 token A、B、C 的機率分別為 0.3、0.2、0.1，且 top-P 值為 `0.5`，模型會使用溫度選取 A 或 B 作為下一個 token，並將 C 排除為候選。

  指定較低的值可獲得較不隨機的回應，較高的值則可獲得較
  隨機的回應。
- <var class="edit" scope="TOP_K" translate="no">TOP_K</var>：Top-K 改變模型選取輸出 token 的方式。top-K 為 `1` 表示下一個選取的 token 是模型詞彙中機率最高的 token（也稱為貪婪解碼），top-K 為 `3` 則表示下一個 token 會使用溫度從機率最高的三個 token 中選取。

  在每個 token 選取步驟中，系統會對機率最高的
  top-K 個 token 取樣。接著再依 top-P 進一步篩選 token，
  最終 token 使用溫度取樣選出。

  指定較低的值可獲得較不隨機的回應，較高的值則可獲得較
  隨機的回應。
- <var class="edit" scope="MAX_OUTPUT_TOKENS" translate="no">MAX_OUTPUT_TOKENS</var>：回應中可產生的 token 數量上限。一個 token 約為四個字元。100 個 token 約相當於 60-80 個單字。

  指定較低的值可獲得較短的回應，較高的值則可獲得可能較長的
  回應。


HTTP 方法與網址：

```
POST https://TUNING_JOB_REGION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/TUNING_JOB_REGION/endpoints/ENDPOINT_ID:generateContent
```


請求 JSON 主體：

```
{
    "contents": [
        {
            "role": "USER",
            "parts": [
                {
                    "text": "Why is sky blue?"
                }
            ]
        }
    ],
    "generationConfig": {
        "temperature": TEMPERATURE,
        "topP": TOP_P,
        "topK": TOP_K,
        "maxOutputTokens": MAX_OUTPUT_TOKENS
    }
}
```

如要傳送請求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **注意：** 以下指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以您的使用者帳戶登入 `gcloud` CLI，或使用會自動將您登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，
並執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://TUNING_JOB_REGION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/TUNING_JOB_REGION/endpoints/ENDPOINT_ID:generateContent"
```

#### PowerShell

> [!NOTE]
> **注意：** 以下指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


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
    -Uri "https://TUNING_JOB_REGION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/TUNING_JOB_REGION/endpoints/ENDPOINT_ID:generateContent" | Select-Object -Expand Content
```

您應該會收到類似下列內容的 JSON 回應。

#### Response

```
{
  "candidates": [
    {
      "content": {
        "role": "model",
        "parts": [
          {
            "text": "The sky appears blue due to a phenomenon called Rayleigh
            scattering, where shorter blue wavelengths of sunlight are scattered
            more strongly by the Earth's atmosphere than longer red
            wavelengths."
          }
        ]
      },
      "finishReason": "STOP",
      "safetyRatings": [
        {
          "category": "HARM_CATEGORY_HATE_SPEECH",
          "probability": "NEGLIGIBLE",
          "probabilityScore": 0.06325052,
          "severity": "HARM_SEVERITY_NEGLIGIBLE",
          "severityScore": 0.03179867
        },
        {
          "category": "HARM_CATEGORY_DANGEROUS_CONTENT",
          "probability": "NEGLIGIBLE",
          "probabilityScore": 0.09334688,
          "severity": "HARM_SEVERITY_NEGLIGIBLE",
          "severityScore": 0.027742893
        },
        {
          "category": "HARM_CATEGORY_HARASSMENT",
          "probability": "NEGLIGIBLE",
          "probabilityScore": 0.17356819,
          "severity": "HARM_SEVERITY_NEGLIGIBLE",
          "severityScore": 0.025419652
        },
        {
          "category": "HARM_CATEGORY_SEXUALLY_EXPLICIT",
          "probability": "NEGLIGIBLE",
          "probabilityScore": 0.07864238,
          "severity": "HARM_SEVERITY_NEGLIGIBLE",
          "severityScore": 0.020332353
        }
      ]
    }
  ],
  "usageMetadata": {
    "promptTokenCount": 5,
    "candidatesTokenCount": 33,
    "totalTokenCount": 38
  }
}
```

## 複製調整後的模型並在其他區域供應服務

如要在全域端點上供應調整後的模型，請將現有的調整後模型從來源區域（例如 `us` 或 `eu`）複製到 `global` 區域，建立全域端點，並將模型部署至該端點。

如需更多資訊，請參閱
[複製模型文件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-registry/copy-model.md.txt)。

> [!NOTE]
> **注意：** 全域區域不支援客戶自行管理的加密金鑰 (CMEK)，也不支援資料落地性區域 (DRZ)。由於 Cloud Storage 不提供全域值區位置，全域模型的調整後模型構件（轉接器）會儲存在美國區域。

下列 REST 指令範例示範如何將模型複製到
全域區域、建立全域端點，並部署模型：

- Copy Model to Global Region:

  ```bash
  curl -X POST \
       -H "Authorization: Bearer $(gcloud auth print-access-token)" \
       -H "Content-Type: application/json; charset=utf-8" \
       -d '{
          "sourceModel": "projects/SRC_PROJECT_ID/locations/SRC_LOCATION/models/MODEL_ID"
        }' \
       "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/models:copy"
  ```
- Create Global Endpoint:

  ```bash
  curl -X POST \
       -H "Authorization: Bearer $(gcloud auth print-access-token)" \
       -H "Content-Type: application/json" \
       "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/endpoints" \
       -d '{
         "displayName": "tuned_global_endpoint"
       }'
  ```
- Deploy Model to Global Endpoint:

  ```bash
  curl -X POST \
       -H "Authorization: Bearer $(gcloud auth print-access-token)" \
       -H "Content-Type: application/json" \
       "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/endpoints/ENDPOINT_ID:deployModel" \
       -d '{
         "deployedModel": {
           "model": "projects/PROJECT_ID/locations/global/models/MODEL_ID",
           "displayName": "tuned_deploy_model",
           "automaticResources": {"minReplicaCount": 1, "maxReplicaCount": 1}
         }
       }'
  ```

## 刪除調整後的模型

如要刪除調整後的模型：

### REST


呼叫 [`models.delete`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models/delete.md.txt) 方法。


在使用任何請求資料之前，
請進行下列替換：

- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：您的[專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)。
- <var class="edit" scope="REGION" translate="no">REGION</var>：調整後模型所在的區域。
- <var class="edit" scope="MODEL_ID" translate="no">MODEL_ID</var>：要刪除的調整後模型 ID。


HTTP 方法與網址：

```
DELETE https://aiplatform.REGION.rep.googleapis.com/v1/projects/PROJECT_ID/locations/REGION/models/MODEL_ID
```

如要傳送請求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **注意：** 以下指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以您的使用者帳戶登入 `gcloud` CLI，或使用會自動將您登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


執行下列指令：

```
curl -X DELETE \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://aiplatform.REGION.rep.googleapis.com/v1/projects/PROJECT_ID/locations/REGION/models/MODEL_ID"
```

#### PowerShell

> [!NOTE]
> **注意：** 以下指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method DELETE `
    -Headers $headers `
    -Uri "https://aiplatform.REGION.rep.googleapis.com/v1/projects/PROJECT_ID/locations/REGION/models/MODEL_ID" | Select-Object -Expand Content
```

您應該會收到成功狀態碼 (2xx) 與空白回應。

### REST


呼叫 [`models.delete`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models/delete.md.txt) 方法。


在使用任何請求資料之前，
請進行下列替換：

- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：您的[專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)。
- <var class="edit" scope="REGION" translate="no">REGION</var>：調整後模型所在的區域。
- <var class="edit" scope="MODEL_ID" translate="no">MODEL_ID</var>：要刪除的調整後模型 ID。


HTTP 方法與網址：

```
DELETE https://REGION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/REGION/models/MODEL_ID
```

如要傳送請求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **注意：** 以下指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以您的使用者帳戶登入 `gcloud` CLI，或使用會自動將您登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


執行下列指令：

```
curl -X DELETE \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://REGION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/REGION/models/MODEL_ID"
```

#### PowerShell

> [!NOTE]
> **注意：** 以下指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method DELETE `
    -Headers $headers `
    -Uri "https://REGION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/REGION/models/MODEL_ID" | Select-Object -Expand Content
```

您應該會收到成功狀態碼 (2xx) 與空白回應。

## 調整與驗證指標

您可以設定模型調整工作，收集並回報模型調整與
模型評估指標，然後在
**Agent Studio** 中以視覺化方式呈現。

> [!NOTE]
> **注意：** 使用控制台查看調整指標僅適用於 Gemini 2.5 與更早的模型。

1. 如要在 Google Cloud 控制台查看調整後模型的詳細資料，請前往
   **Agent Studio** 頁面。

   [前往 **Agent Studio**](https://console.cloud.google.com/agent-platform/generative/language/tuning)
2. 在 **Tune and Distill** 表格中，按一下您想查看指標的調整後模型名稱。

   調整指標會出現在 **Monitor** 分頁下方。

### 模型調整指標

模型調整工作會自動為模型收集下列調整指標：

- `/train_total_loss`：訓練步驟中調整資料集的損失。
- `/train_fraction_of_correct_next_step_preds`：訓練步驟中的 token 準確率。單次推論由一連串預測的 token 組成。此指標衡量預測 token 與調整資料集中的基準真值相比的準確率。
- `/train_num_predictions`：訓練步驟中預測的 token 數量。

### 模型驗證指標

您可以設定模型調整工作，為模型收集下列驗證指標：

- `/eval_total_loss`：驗證步驟中驗證資料集的損失。
- `/eval_fraction_of_correct_next_step_preds`：驗證步驟中的 token 準確率。單次推論由一連串預測的 token 組成。此指標衡量預測 token 與驗證資料集中的基準真值相比的準確率。
- `/eval_num_predictions`：驗證步驟中預測的 token 數量。

指標視覺化內容會在調整工作開始執行後提供。
系統會在調整進行期間即時更新。
如果您在建立調整工作時未指定驗證資料集，就只會提供
調整指標的視覺化內容。

## 後續步驟

- 瞭解如何[部署調整後的 Gemini 模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deploy/overview.md.txt#deploy-a-tuned-model)。
