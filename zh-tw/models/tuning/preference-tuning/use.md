---
title: "使用偏好微調"
original_title: "Use"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/preference-tuning/use"
lastmod: "2026-11-20T00:25:16+00:00"
---

本文件說明如何對 Gemini 模型執行偏好微調。

## 事前準備

開始之前，你必須按照[為 Gemini 模型準備偏好微調資料](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/preference-tuning/prepare-data.md.txt)中的說明準備資料集。

## 建立微調工作

### 控制台

如要使用 Google Cloud 控制台設定偏好微調，請執行下列步驟：

1. 在 Google Cloud 控制台的 Gemini Enterprise Agent Platform 區段中，前往 **Tuning** 頁面。

   [前往 **Tuning**](https://console.cloud.google.com/agent-platform/generative/language/tuning)
2. 按一下 **Create tuned model**。

3. 選取 **Preference tuning**。

4. 在 **Model details** 下，設定下列項目：

   1. 在 **Tuned model name** 欄位中，輸入新微調模型的名稱，最多 128 個字元。
   2. 在 **Base model** 欄位中，選取要微調的基礎模型。
   3. 在 **Region** 下拉式欄位中，選取管線微調工作執行的區域，以及微調模型部署的區域。
5. 在 **Tuning setting** 下，設定下列項目：

   1. 在 **Number of epochs** 欄位中，輸入模型微調要執行的步數。
   2. 在 **Adapter Size** 欄位中，輸入模型微調要使用的轉接器大小。
   3. 選用：在 **Beta** 欄位中，輸入所需的 beta 值。Beta 是控制微調模型與其基準對齊程度的係數。
   4. 在 **Learning rate multiplier** 欄位中，輸入每次迭代的步長。預設值為 1. .
6. 選用：如要停用中繼檢查點、只使用最新檢查點，請按一下 **Export last checkpoint only** 切換開關。

7. 按一下 **Continue**。

   **Tuning dataset** 頁面隨即開啟。
8. 如要上傳資料集檔案，請選取下列其中一項：

   1. 如果你尚未上傳資料集，請選取 **Upload file to Cloud Storage** 的選項按鈕。
   2. 在 **Select JSONL file** 欄位中，按一下 **Browse** 並選取你的資料集檔案。
   3. 在 **Dataset location** 欄位中，按一下 **Browse** 並選取要存放資料集檔案的 Cloud Storage 值區。
   4. 如果你的資料集檔案已在 Cloud Storage 值區中，請選取 **Existing file on Cloud Storage** 的選項按鈕。
   5. 在 **Cloud Storage file path** 欄位中，按一下 **Browse** 並選取資料集檔案所在的 Cloud Storage 值區。
9. （選用）如要在訓練期間取得驗證指標，請按一下 **Enable model validation** 切換開關。

   1. 在 **Validation dataset** 檔案中，輸入驗證資料集的 Cloud Storage 路徑。
10. 按一下 **Start Tuning**。

    你的新模型會出現在 **Tune and Distill page** 的 **Managed tuning** 區段下。模型完成微調後，**Status** 會顯示 **Succeeded**。

### REST

如要建立模型微調工作，請使用 [`tuningJobs.create`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.tuningJobs/create.md.txt) 方法傳送 POST 請求。部分參數並非所有模型都支援。請務必只包含適用於你所微調模型的參數。


使用任何請求資料之前，請先進行下列替換：

- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>: 你的專案 ID。
- <var class="edit" scope="TUNING_JOB_REGION" translate="no">TUNING_JOB_REGION</var>: 微調工作執行的[區域](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations.md.txt)。這也是微調模型上傳的預設區域。
- <var class="edit" scope="BASE_MODEL" translate="no">BASE_MODEL</var>: 要微調的基礎模型名稱。
- <var class="edit" scope="TRAINING_DATASET_URI" translate="no">TRAINING_DATASET_URI</var>: 訓練資料集的 Cloud Storage URI。資料集必須格式化為 JSONL 檔案。為獲得最佳結果，請提供至少 100 到 500 個範例。如需更多資訊，請參閱[關於監督式微調資料集](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini-supervised-tuning-prepare)。
- <var class="edit" scope="VALIDATION_DATASET_URI" translate="no">VALIDATION_DATASET_URI</var>選用：驗證資料集檔案的 Cloud Storage URI。
- <var class="edit" scope="EPOCH_COUNT" translate="no">EPOCH_COUNT</var>選用：訓練期間模型對整個訓練資料集進行的完整遍歷次數。若未設定，將使用[預先填入的建議值。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/tuning.md.txt#supervisedtuningspec)
- <var class="edit" scope="BETA" translate="no">BETA</var>選用：控制微調模型與其基準對齊程度的係數。
- <var class="edit" scope="ADAPTER_SIZE" translate="no">ADAPTER_SIZE</var>選用：微調工作要使用的[轉接器大小](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/tuning.md.txt#adaptersize)。轉接器大小會影響微調工作的可訓練參數數量。轉接器越大，代表模型能學習更複雜的任務，但需要更大的訓練資料集與更長的訓練時間。
- <var class="edit" scope="LEARNING_RATE_MULTIPLIER" translate="no">LEARNING_RATE_MULTIPLIER</var>: 選用：套用到建議學習率的乘數。若未設定，將使用[建議值。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/tuning.md.txt#supervisedtuningspec)
- <var class="edit" scope="EXPORT_LAST_CHECKPOINT_ONLY" translate="no">EXPORT_LAST_CHECKPOINT_ONLY</var>選用：設為 `true` 可只使用最新檢查點。
- <var class="edit" scope="TUNED_MODEL_DISPLAYNAME" translate="no">TUNED_MODEL_DISPLAYNAME</var>選用：微調模型的顯示名稱。若未設定，系統會產生隨機名稱。
- <var class="edit" scope="KMS_KEY_NAME" translate="no">KMS_KEY_NAME</var>選用：用來保護資源的客戶自行管理加密金鑰的 Cloud Key Management Service 資源識別字。金鑰格式為：`projects/my-project/locations/my-region/keyRings/my-kr/cryptoKeys/my-key`。金鑰必須與運算資源建立時所在的區域相同。如需更多資訊，請參閱[客戶自行管理的加密金鑰（CMEK）](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/cmek.md.txt)。
- <var class="edit" scope="SERVICE_ACCOUNT" translate="no">SERVICE_ACCOUNT</var>選用：tuningJob 工作負載執行時所使用的服務帳戶。若未指定，將使用專案中的 Agent Platform Secure Fine-Tuning Service Agent。請參閱[微調服務代理程式](https://cloud.google.com/iam/docs/service-agents#vertex-ai-secure-fine-tuning-service-account)。如果你打算使用客戶自行管理的服務帳戶，必須將 `roles/aiplatform.tuningServiceAgent` 角色授予該服務帳戶。同時也要將[微調服務代理程式](https://cloud.google.com/iam/docs/service-agents#vertex-ai-secure-fine-tuning-service-account)的 `roles/iam.serviceAccountTokenCreator` 角色授予客戶自行管理的服務帳戶。


HTTP 方法與 URL：

```
POST https://TUNING_JOB_REGION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/TUNING_JOB_REGION/tuningJobs
```


請求 JSON 主體：

```
{
  "baseModel": "BASE_MODEL",
  "preferenceOptimizationSpec" : {
      "trainingDatasetUri": "TRAINING_DATASET_URI",
      "validationDatasetUri": "VALIDATION_DATASET_URI",
      "hyperParameters": {
          "epochCount": "EPOCH_COUNT",
          "beta": "BETA",
          "adapterSize": "ADAPTER_SIZE",
          "learningRateMultiplier": "LEARNING_RATE_MULTIPLIER"
      },
      "exportLastCheckpointOnly": EXPORT_LAST_CHECKPOINT_ONLY,
  },
  "tunedModelDisplayName": "TUNED_MODEL_DISPLAYNAME",
  "encryptionSpec": {
    "kmsKeyName": "KMS_KEY_NAME"
  },
  "serviceAccount": "SERVICE_ACCOUNT"
}
```

如要傳送請求，請展開下列其中一個選項：

#### curl（Linux、macOS 或 Cloud Shell）

> [!NOTE]
> **注意：** 下列指令假設你已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 登入 `gcloud` CLI 的使用者帳戶，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)（會自動讓你登入 `gcloud` CLI）。你可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，並執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://TUNING_JOB_REGION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/TUNING_JOB_REGION/tuningJobs"
```

#### PowerShell（Windows）

> [!NOTE]
> **注意：** 下列指令假設你已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 登入 `gcloud` CLI 的使用者帳戶。你可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，並執行下列指令：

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
   "baseModel": "${BASE_MODEL}",
   "preferenceOptimizationSpec" : {
      "trainingDatasetUri": "gs://mybucket/preference_tuning/data/train_data.jsonl",
      "validationDatasetUri": "gs://mybucket/preference_tuning/data/validation_data.jsonl"
   },
   "tunedModelDisplayName": "tuned_gemini"
}'
```

### Google Gen AI SDK

    import time

    from google import genai
    from google.genai.types import (
        CreateTuningJobConfig,
        HttpOptions,
        TuningDataset,
        TuningValidationDataset,
    )

    client = genai.Client(http_options=HttpOptions(api_version="v1"))

    training_dataset = TuningDataset(
        gcs_uri="gs://mybucket/preference_tuning/data/train_data.jsonl",
    )
    validation_dataset = TuningValidationDataset(
        gcs_uri="gs://mybucket/preference_tuning/data/validation_data.jsonl",
    )

    # Refer to https://docs.cloud.google.com/vertex-ai/generative-ai/docs/models/gemini-use-continuous-tuning#google-gen-ai-sdk
    # for example to continuous tune from SFT tuned model.
    tuning_job = client.tunings.tune(
        base_model="gemini-3.5-flash",
        training_dataset=training_dataset,
        config=CreateTuningJobConfig(
            tuned_model_display_name="Example tuning job",
            method="PREFERENCE_TUNING",
            validation_dataset=validation_dataset,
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

### 微調超參數

建議你第一次提交微調工作時不要變更超參數。預設值是根據我們的基準測試結果得出的建議值，能產出最佳的模型輸出品質。

- Epochs：訓練期間模型對整個訓練資料集進行的完整遍歷次數。Gemini Enterprise Agent Platform 會自動依你的訓練資料集大小調整預設值。此值是根據基準測試結果得出，旨在最佳化模型輸出品質。
- Beta：控制微調模型與其基準對齊程度的係數。Beta 越低，代表朝偏好回應的更新越積極。建議範圍為 0.01 到 0.5（包含兩端）。Beta 值為 0 會讓模型停止學習。
- Adapter size：微調工作要使用的轉接器大小。轉接器大小會影響微調工作的可訓練參數數量。轉接器越大，代表模型能學習更複雜的任務，但需要更大的訓練資料集與更長的訓練時間。
- Learning Rate Multiplier：套用到建議學習率的乘數。你可以提高此值以加快收斂，或降低此值以避免過度配適。

## 查看或取消微調工作

如要列出微調工作、查看微調工作詳情、取消微調工作或刪除微調模型，請參閱監督式微調文件中的下列各節：

- [查看微調工作清單](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/supervised-tuning/use.md.txt#view_a_list_of_tuning_jobs)
- [取得微調工作的詳情](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/supervised-tuning/use.md.txt#get_details_of_a_tuning_job)
- [取消微調工作](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/supervised-tuning/use.md.txt#cancel_a_tuning_job)
- [刪除微調模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/supervised-tuning/use.md.txt#delete_a_tuned_model)

## 模型微調指標

模型微調工作會自動收集下列微調指標：

- `/preference_optimization_train_loss`：訓練步驟中微調資料集的偏好損失。

## 模型驗證指標

提供驗證資料時，模型微調工作會自動收集下列驗證指標：

- `/eval_total_loss`：驗證步驟中驗證資料集的偏好損失。

指標視覺化會在微調工作開始執行後提供。它們會隨著微調進度即時更新。如果你在建立微調工作時未指定驗證資料集，則只會提供微調指標的視覺化。

## 後續步驟

- 瞭解[部署微調後的 Gemini 模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deploy/overview.md.txt#deploy-a-tuned-model)。
