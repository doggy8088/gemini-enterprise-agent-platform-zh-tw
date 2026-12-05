---
title: "持續微調"
original_title: "Continuous tuning"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/continuous-tuning"
lastmod: "2026-12-04T22:23:25+00:00"
---

持續微調讓你透過增加更多訓練週期或訓練範例，繼續微調已微調的模型或[模型檢查點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/checkpoints.md.txt)。使用已微調的模型或檢查點作為基礎模型，能讓微調實驗更有效率。

> [!NOTE]
> **注意：** 本頁說明以監督式微調進行的持續微調（`SFT -> SFT`）。如要在監督式微調檢查點之上套用強化學習微調（`SFT -> RLFT`），或在先前的強化學習檢查點之上套用（`RLFT -> RLFT`），請參閱[以強化學習微調進行持續微調](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/reinforcement-tuning/continuous-tuning.md.txt)。

你可以將持續微調用於以下目的：

- 當現有的已微調模型[欠配適](https://developers.google.com/machine-learning/glossary#underfitting)時，使用更多資料進行微調。
- 提升效能，或讓模型隨新資料保持最新狀態。
- 進一步客製化現有的已微調模型。

以下 Gemini 模型支援持續微調：

#### 點按展開支援的模型

- [Gemini 3.8 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash.md.txt)
- [Gemini 3.5 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-flash-lite.md.txt)
- [Gemini 3.5 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-flash.md.txt)
- [Gemini 3.1 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-lite.md.txt)
- [Gemini 2.5 Pro](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-pro.md.txt)
- [Gemini 2.5 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-lite.md.txt)
- [Gemini 2.5 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash.md.txt)

如需 Gemini 模型版本的詳細資訊，請參閱
[Google 模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/google-models.md.txt)與
[模型版本與生命週期](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-versions.md.txt)。

## 設定持續微調

建立持續微調工作時，請注意以下事項：

- Google Gen AI SDK 支援持續微調，Agent Platform SDK for Python 不支援。
- 你必須提供模型資源名稱：

  - 在 Google Cloud 主控台中，模型資源名稱會出現在 **Gemini Enterprise Agent Platform Tuning** 頁面的 **Tuning details \> Model Name** 欄位。
  - 模型資源名稱使用以下格式：

      projects/{project}/locations/{location}/models/{modelId}@{version_id}

  - `{version_id}` 為選填，可以是產生的版本 ID 或使用者提供的版本別名。若省略，則使用預設版本。
- 若你未指定模型版本，則使用預設版本。

- 若你使用檢查點作為基礎模型且未指定檢查點
  ID，則使用預設檢查點。如需詳細資訊，請參閱
  [在 Gemini 模型的監督式微調中使用檢查點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/checkpoints.md.txt)。
  在 Google Cloud 主控台中，預設檢查點的查找方式如下：

  1. 前往 Model Registry 頁面。
  2. 點按模型的 **Model Name**。
  3. 點按 **View all versions**。
  4. 點按目標版本，查看檢查點清單。預設檢查點會在檢查點 ID 旁以 `default` 字樣標示。
- 依預設，新的模型版本會建立在與預先微調模型相同的父模型之下。若你提供新的已微調模型顯示名稱，則會建立新模型。

- 只有在 2025 年 7 月 11 日當天或之後微調的監督式微調基礎模型，才能作為持續微調的基礎模型。

- 若你使用
  [客戶管理的加密金鑰 (CMEK)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/cmek.md.txt)，
  你的持續微調工作必須使用與預先微調模型的微調工作相同的 CMEK。

### 主控台

如要使用 Google Cloud 主控台為預先微調的模型設定持續微調，請執行以下步驟：

1. 在 Google Cloud 主控台的 Agent Platform 區段中，前往
   **Tuning** 頁面。

   [前往 **Tuning**](https://console.cloud.google.com/agent-platform/generative/language/tuning)
2. 點按 **Create tuned model**。

3. 在 **Model details** 下，設定以下項目：

   1. 選擇 **Tune a pre-tuned model**。
   2. 在 **Pre-tuned model** 欄位中，選擇你的預先微調模型名稱。
   3. 若模型至少有一個檢查點，畫面會出現 **Checkpoint** 下拉式欄位。選擇目標檢查點。
4. 點按 **Continue**。

### REST

如要設定持續微調，請使用
[`tuningJobs.create`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.tuningJobs/create.md.txt)
方法傳送 POST 請求。部分參數並非所有模型都支援。請確保只加入你正在微調的模型適用的參數。


在使用任何請求資料之前，請先進行以下替換：

- 持續微調的參數：
  - <var class="edit" scope="TUNED_MODEL_NAME" translate="no">TUNED_MODEL_NAME</var>：要使用的已微調模型名稱。
  - <var class="edit" scope="CHECKPOINT_ID" translate="no">CHECKPOINT_ID</var>選填：要使用的檢查點 ID。
- 其餘參數與[監督式微調](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini-use-supervised-tuning#rest)或[偏好微調](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini-use-preference-tuning#rest)相同。


HTTP 方法與 URL：

```
POST https://TUNING_JOB_REGION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/TUNING_JOB_REGION/tuningJobs
```


請求 JSON 主體：

```
{
  "preTunedModel": {
      "tunedModelName": "TUNED_MODEL_NAME",
      "checkpointId": "CHECKPOINT_ID",
  },
  "supervisedTuningSpec" : {
      "trainingDatasetUri": "TRAINING_DATASET_URI",
      "validationDatasetUri": "VALIDATION_DATASET_URI",
      "hyperParameters": {
          "epochCount": EPOCH_COUNT,
          "adapterSize": "ADAPTER_SIZE",
          "learningRateMultiplier": "LEARNING_RATE_MULTIPLIER"
      },
      "exportLastCheckpointOnly": EXPORT_LAST_CHECKPOINT_ONLY,
      "evaluationConfig": {
          "metrics": [
              {
                  "aggregation_metrics": ["AVERAGE", "STANDARD_DEVIATION"],
                  "METRIC_SPEC": {
                      "METRIC_SPEC_FIELD_NAME":
                          METRIC_SPEC_FIELD_CONTENT
                  }
              },
          ],
          "outputConfig": {
              "gcs_destination": {
                  "output_uri_prefix": "CLOUD_STORAGE_BUCKET"
              }
          },
      },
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
> **注意：** 以下指令假設你已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，以使用者帳戶登入 `gcloud` CLI，或使用會自動將你登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)。你可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，然後執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://TUNING_JOB_REGION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/TUNING_JOB_REGION/tuningJobs"
```

#### PowerShell

> [!NOTE]
> **注意：** 以下指令假設你已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，以使用者帳戶登入 `gcloud` CLI。你可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，然後執行下列指令：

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

你應該會收到類似以下的 JSON 回應。

#### 回應

```
{
  "name": "projects/PROJECT_ID/locations/TUNING_JOB_REGION/tuningJobs/TUNING_JOB_ID",
  "createTime": CREATE_TIME,
  "updateTime": UPDATE_TIME,
  "status": "STATUS",
  "supervisedTuningSpec": {
        "trainingDatasetUri": "TRAINING_DATASET_URI",
        "validationDatasetUri": "VALIDATION_DATASET_URI",
        "hyperParameters": {
            "epochCount": EPOCH_COUNT,
            "adapterSize": "ADAPTER_SIZE",
            "learningRateMultiplier": LEARNING_RATE_MULTIPLIER
        },
    },
  "tunedModelDisplayName": "TUNED_MODEL_DISPLAYNAME",
  "encryptionSpec": {
    "kmsKeyName": "KMS_KEY_NAME"
  },
  "serviceAccount": "SERVICE_ACCOUNT"
}
```

<br />

#### curl 指令範例

```bash
PROJECT_ID=myproject
LOCATION=global
curl \
-X POST \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json; charset=utf-8" \
"https://${LOCATION}-aiplatform.googleapis.com/v1/projects/${PROJECT_ID}/locations/${LOCATION}/tuningJobs" \
-d \
$'{
   "preTunedModel": "gemini-3.5-flash",
   "supervisedTuningSpec" : {
      "trainingDatasetUri": "gs://cloud-samples-data/ai-platform/generative_ai/gemini/text/sft_train_data.jsonl",
      "validationDatasetUri": "gs://cloud-samples-data/ai-platform/generative_ai/gemini/text/sft_validation_data.jsonl"
   },
   "tunedModelDisplayName": "tuned_gemini"
}'
```

### Google Gen AI SDK

以下範例示範如何使用 Google Gen AI SDK 設定持續微調。

    import time

    from google import genai
    from google.genai.types import (
        HttpOptions,
        TuningDataset,
        TuningValidationDataset,
        CreateTuningJobConfig,
    )

    # TODO(developer): Update and un-comment below line
    # tuned_model_name = "projects/123456789012/locations/us-central1/models/1234567890@1"
    # checkpoint_id = "1"

    client = genai.Client(http_options=HttpOptions(api_version="v1beta1"))

    training_dataset = TuningDataset(
        gcs_uri="gs://cloud-samples-data/ai-platform/generative_ai/gemini/text/sft_train_data.jsonl",
    )
    validation_dataset = TuningValidationDataset(
        gcs_uri="gs://cloud-samples-data/ai-platform/generative_ai/gemini/text/sft_validation_data.jsonl",
    )

    tuning_job = client.tunings.tune(
        base_model=tuned_model_name,  # Note: Using a Tuned Model
        training_dataset=training_dataset,
        config=CreateTuningJobConfig(
            tuned_model_display_name="Example tuning job",
            validation_dataset=validation_dataset,
            pre_tuned_model_checkpoint_id=checkpoint_id,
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
    # projects/123456789012/locations/us-central1/models/1234567890@2
    # projects/123456789012/locations/us-central1/endpoints/123456789012345
    # projects/123456789012/locations/us-central1/metadataStores/default/contexts/tuning-experiment-2025010112345678

    if tuning_job.tuned_model.checkpoints:
        for i, checkpoint in enumerate(tuning_job.tuned_model.checkpoints):
            print(f"Checkpoint {i + 1}: ", checkpoint)
        # Example response:
        # Checkpoint 1:  checkpoint_id='1' epoch=1 step=10 endpoint='projects/123456789012/locations/us-central1/endpoints/123456789000000'
        # Checkpoint 2:  checkpoint_id='2' epoch=2 step=20 endpoint='projects/123456789012/locations/us-central1/endpoints/123456789012345'
