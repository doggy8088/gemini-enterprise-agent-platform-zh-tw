---
title: "使用 Gemini 監督式微調"
original_title: "Gemini Use Supervised Tuning"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini-use-supervised-tuning"
lastmod: "2026-06-02T17:23:34+00:00"
---

本文件說明如何使用監督式
微調來微調 Gemini 模型。

## 開始之前

開始之前，您必須先準備監督式微調資料集。視您的使用案例而定，準備資料集的需求各有不同：

- [文字微調](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tune_gemini/text_tune)
- [圖片微調](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tune_gemini/image_tune)
- [文件微調](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tune_gemini/doc_tune)
- [音訊微調](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tune_gemini/audio_tune)
- [影片微調](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tune_gemini/video_tune)
- [微調函式呼叫](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tune-function-calling)

> [!NOTE]
> 如需查看使用 Google Gen AI SDK for Python 微調文字生成基礎模型的範例，
> 請在下列任一環境中執行「Supervised fine-tuning with Gemini for article summarization」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)在 Colab 中開啟](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/gemini/tuning/sft_gemini_summarization.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)在 Colab Enterprise 中開啟](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Ftuning%2Fsft_gemini_summarization.ipynb)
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
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)在 GitHub 上查看](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/tuning/sft_gemini_summarization.ipynb)

> [!NOTE]
> 如需查看結合 Gen AI 評估服務的監督式微調範例，
> 請在下列任一環境中執行「Supervised Fine-Tuning with integrated Gen AI Evaluation」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)在 Colab 中開啟](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/gemini/tuning/sft_gemini_automatic_evaluation.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)在 Colab Enterprise 中開啟](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Ftuning%2Fsft_gemini_automatic_evaluation.ipynb)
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
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)在 GitHub 上查看](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/tuning/sft_gemini_automatic_evaluation.ipynb)

## 支援的模型

下列 Gemini 模型支援監督式微調：

#### 點按展開支援的模型

- [Gemini 3.1 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-lite)
- [Gemini 2.5 Pro](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-pro)
- [Gemini 2.5 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash)
- [Gemini 2.5 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-lite)

## 建立微調工作

您可以使用 Google Cloud 主控台、
Google Gen AI SDK、Agent Platform SDK for Python、REST API 或
Colab Enterprise 建立監督式微調工作。

選用：（Preview）加入 `evaluationConfig`，即可在微調工作完成後，自動使用 Gen AI 評估服務[執行評估](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/run-evaluation)。這項評估設定可在
`us-central1` 區域使用。

### 主控台

如要使用 Google Cloud 主控台，透過監督式微調來微調文字模型，請執行下列步驟：

1. 在 Google Cloud 主控台的 Gemini Enterprise Agent Platform 區段中，前往 **Agent Platform Studio** 頁面。

   [前往 **Agent
   Platform Studio**](https://console.cloud.google.com/agent-platform/generative/language/tuning)
2. 按一下**建立微調模型**。
3. 在**模型詳細資料**底下，設定下列項目：
   1. 在**微調模型名稱**欄位中，輸入新微調模型的名稱，最多 128 個字元。
   2. 在**基礎模型**欄位中，選取要微調的基礎模型。
   3. 在**區域**下拉式欄位中，選取執行管線微調工作的區域，以及部署微調模型的區域。
4. 在**微調設定**底下，設定下列項目：
   1. 在**Epoch 數量**欄位中，輸入模型微調要執行的步驟數。
   2. 在**Adapter 大小**欄位中，輸入模型微調要使用的 adapter 大小。
   3. 在**學習率乘數**欄位中，輸入每次迭代的步長。預設值為 1。
5. 選用：如要停用中間檢查點、只使用最新的檢查點，請按一下**僅匯出最後一個檢查點**切換開關。
6. 按一下**繼續**。

   **微調資料集**頁面隨即開啟。
7. 如要上傳資料集檔案，請選取下列其中一項：
   1. 如果您尚未上傳資料集，請選取**將檔案上傳至 Cloud Storage**的選項按鈕。
      1. 在**選取 JSONL 檔案**欄位中，按一下**瀏覽**並選取您的資料集檔案。
      2. 在**資料集位置**欄位中，按一下**瀏覽**並選取要儲存資料集檔案的 Cloud Storage 值區。
   2. 如果您的資料集檔案已在 Cloud Storage 值區中，請選取 **Cloud Storage 上的現有檔案**的選項按鈕。
      1. 在 **Cloud Storage 檔案路徑**欄位中，按一下**瀏覽**並選取資料集檔案所在的 Cloud Storage 值區。
8. （選用）如要在訓練期間取得驗證指標，請按一下**啟用模型驗證**切換開關。
   1. 在**驗證資料集**檔案中，輸入驗證資料集的 Cloud Storage 路徑。
9. 按一下**開始微調**。

   您的新模型會出現在**微調與蒸餾頁面**的**已微調模型**區段底下。模型完成微調後，
   **狀態**會顯示**成功**。

### Gen AI SDK

安裝 Google Gen AI SDK：

```
pip install --upgrade google-genai
```

詳情請參閱 [SDK 參考文件](https://googleapis.github.io/python-genai/)。

設定環境變數，以便搭配
Gemini Enterprise Agent Platform 使用 Gen AI SDK：

```
# Replace the `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` values
# with appropriate values for your project.
export GOOGLE_CLOUD_PROJECT=GOOGLE_CLOUD_PROJECT
export GOOGLE_CLOUD_LOCATION=us-central1
export GOOGLE_GENAI_USE_ENTERPRISE=True
```

建立微調工作：

    import time

    from google import genai
    from google.genai.types import HttpOptions, CreateTuningJobConfig, TuningDataset, EvaluationConfig, OutputConfig, GcsDestination, Metric

    # TODO(developer): Update and un-comment below line
    # output_gcs_uri = "gs://your-bucket/your-prefix"

    client = genai.Client(http_options=HttpOptions(api_version="v1beta1"))

    training_dataset = TuningDataset(
        gcs_uri="gs://cloud-samples-data/ai-platform/generative_ai/gemini/text/sft_train_data.jsonl",
    )
    validation_dataset = TuningDataset(
        gcs_uri="gs://cloud-samples-data/ai-platform/generative_ai/gemini/text/sft_validation_data.jsonl",
    )

    evaluation_config = EvaluationConfig(
        metrics=[
            Metric(
                name="FLUENCY",
                prompt_template="""Evaluate this {prediction}"""
            )
        ],
        output_config=OutputConfig(
            gcs_destination=GcsDestination(
                output_uri_prefix=output_gcs_uri,
            )
        ),
    )

    tuning_job = client.tunings.tune(
        base_model="gemini-2.5-flash",
        training_dataset=training_dataset,
        config=CreateTuningJobConfig(
            tuned_model_display_name="Example tuning job",
            validation_dataset=validation_dataset,
            evaluation_config=evaluation_config,
        ),
    )

    running_states = set([
        "JOB_STATE_PENDING",
        "JOB_STATE_RUNNING",
    ])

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

### Agent Platform SDK


    import time

    import vertexai
    from vertexai.tuning import sft

    # TODO(developer): Update and un-comment below line
    # PROJECT_ID = "your-project-id"
    vertexai.init(project=PROJECT_ID, location="us-central1")

    sft_tuning_job = sft.train(
        source_model="gemini-2.0-flash-001",
        # 1.5 and 2.0 models use the same JSONL format
        train_dataset="gs://cloud-samples-data/ai-platform/generative_ai/gemini-1_5/text/sft_train_data.jsonl",
    )

    # Polling for job completion
    while not sft_tuning_job.has_ended:
        time.sleep(60)
        sft_tuning_job.refresh()

    print(sft_tuning_job.tuned_model_name)
    print(sft_tuning_job.tuned_model_endpoint_name)
    print(sft_tuning_job.experiment)
    # Example response:
    # projects/123456789012/locations/us-central1/models/1234567890@1
    # projects/123456789012/locations/us-central1/endpoints/123456789012345
    # <google.cloud.aiplatform.metadata.experiment_resources.Experiment object at 0x7b5b4ae07af0>

### REST

如要建立模型微調工作，請使用 [`tuningJobs.create`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.tuningJobs/create)
方法傳送 POST 請求。部分參數並非所有模型都支援。請確認
您只加入適用於所微調模型的參數。


在使用任何請求資料之前，
請先進行下列替換：

- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：您的專案 ID。
- <var class="edit" scope="TUNING_JOB_REGION" translate="no">TUNING_JOB_REGION</var>：執行微調工作的[區域](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations)。這也是上傳微調模型時的預設區域。
- <var class="edit" scope="BASE_MODEL" translate="no">BASE_MODEL</var>：要微調的基礎模型名稱。
- <var class="edit" scope="TRAINING_DATASET_URI" translate="no">TRAINING_DATASET_URI</var>：訓練資料集的 Cloud Storage URI。資料集必須格式化為 JSONL 檔案。為獲得最佳結果，請提供至少 100 到 500 個範例。詳情請參閱[關於監督式微調資料集](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini-supervised-tuning-prepare)。
- <var class="edit" scope="VALIDATION_DATASET_URI" translate="no">VALIDATION_DATASET_URI</var>選用：驗證資料集檔案的 Cloud Storage URI。
- <var class="edit" scope="EPOCH_COUNT" translate="no">EPOCH_COUNT</var>選用：模型在訓練期間完整遍歷整個訓練資料集的次數。若未設定，將使用[預先填入的建議值](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/tuning#supervisedtuningspec)。
- <var class="edit" scope="ADAPTER_SIZE" translate="no">ADAPTER_SIZE</var>選用：微調工作要使用的 [Adapter 大小](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/tuning#adaptersize)。adapter 大小會影響微調工作的可訓練參數數量。adapter 越大，表示模型能學習更複雜的工作，但需要更大的訓練資料集與更長的訓練時間。
- <var class="edit" scope="LEARNING_RATE_MULTIPLIER" translate="no">LEARNING_RATE_MULTIPLIER</var>：選用：要套用至建議學習率的乘數。若未設定，將使用[建議值](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/tuning#supervisedtuningspec)。
- <var class="edit" scope="EXPORT_LAST_CHECKPOINT_ONLY" translate="no">EXPORT_LAST_CHECKPOINT_ONLY</var>選用：設為 `true` 表示只使用最新的檢查點。
- <var class="edit" scope="METRIC_SPEC" translate="no">METRIC_SPEC</var>選用：您用來透過 Gen AI 評估服務執行評估的一或多個[指標規格](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/evaluation)。您可以使用下列指標規格：`"pointwise_metric_spec"`、`"pairwise_metric_spec"`、`"exact_match_spec"`、`"bleu_spec"` 與 `"rouge_spec"`。
- <var class="edit" scope="METRIC_SPEC_FIELD_NAME" translate="no">METRIC_SPEC_FIELD_NAME</var>選用：所選指標規格的必填欄位。例如 `"metric_prompt_template"`
- <var class="edit" scope="METRIC_SPEC_FIELD_NAME_CONTENT" translate="no">METRIC_SPEC_FIELD_NAME_CONTENT</var>選用：所選指標規格的欄位內容。例如，您可以為逐點評估使用下列欄位內容：`"Evaluate the fluency of this sentence: {response}. Give score from 0 to
  1. 0 - not fluent at all. 1 - very fluent."`
- <var class="edit" scope="CLOUD_STORAGE_BUCKET" translate="no">CLOUD_STORAGE_BUCKET</var>選用：用來儲存 Gen AI 評估服務所執行評估結果的 Cloud Storage 值區。
- <var class="edit" scope="TUNED_MODEL_DISPLAYNAME" translate="no">TUNED_MODEL_DISPLAYNAME</var>選用：微調模型的顯示名稱。若未設定，系統會產生隨機名稱。
- <var class="edit" scope="KMS_KEY_NAME" translate="no">KMS_KEY_NAME</var>選用：用來保護資源的客戶自行管理加密金鑰的 Cloud KMS 資源識別碼。金鑰的格式為：`projects/my-project/locations/my-region/keyRings/my-kr/cryptoKeys/my-key`。金鑰必須與建立運算資源的區域相同。詳情請參閱[客戶自行管理的加密金鑰 (CMEK)](https://cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/cmek)。
- <var class="edit" scope="SERVICE_ACCOUNT" translate="no">SERVICE_ACCOUNT</var>選用：tuningJob 工作負載執行時所使用的服務帳戶。若未指定，將使用專案中的 Agent Platform Secure Fine-Tuning Service Agent。請參閱[微調服務代理程式](https://cloud.google.com/iam/docs/service-agents#vertex-ai-secure-fine-tuning-service-account)。如果您打算使用客戶自行管理的服務帳戶，必須將 `roles/aiplatform.tuningServiceAgent` 角色授予該服務帳戶。同時也要將[微調服務代理程式](https://cloud.google.com/iam/docs/service-agents#vertex-ai-secure-fine-tuning-service-account) `roles/iam.serviceAccountTokenCreator` 角色授予客戶自行管理的服務帳戶。


HTTP 方法與 URL：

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
          "epochCount": "EPOCH_COUNT",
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
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login) 以使用者帳戶登入 `gcloud` CLI，或使用會自動為您登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list) 檢查目前使用中的帳戶。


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
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login) 以使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list) 檢查目前使用中的帳戶。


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

您應該會收到類似下列的 JSON 回應。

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

#### curl 指令範例

```
PROJECT_ID=myproject
LOCATION=global
curl \
-X POST \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json; charset=utf-8" \
"https://${LOCATION}-aiplatform.googleapis.com/v1/projects/${PROJECT_ID}/locations/${LOCATION}/tuningJobs" \
-d \
$'{
   "baseModel": "gemini-2.5-flash",
   "supervisedTuningSpec" : {
      "training_dataset_uri": "gs://cloud-samples-data/ai-platform/generative_ai/gemini/text/sft_train_data.jsonl",
      "validation_dataset_uri": "gs://cloud-samples-data/ai-platform/generative_ai/gemini/text/sft_validation_data.jsonl"
   },
   "tunedModelDisplayName": "tuned_gemini"
}'
```

### Colab Enterprise

您可以使用 Colab Enterprise 中的側邊面板，在 Agent Platform 中建立模型微調工作。側邊面板
會將相關的程式碼片段加入您的筆記本。接著，您修改
這些程式碼片段並執行，即可建立微調工作。如需進一步瞭解
如何搭配 Agent Platform 微調工作使用側邊面板，
請參閱[與 Agent Platform 互動
以微調模型](https://docs.cloud.google.com/colab/docs/tuning)。

1. 在 Google Cloud 主控台中，前往
   Colab Enterprise **我的筆記本**頁面。

   [前往我的筆記本](https://console.cloud.google.com/vertex-ai/colab/notebooks)
2. 在**區域**選單中，選取包含您筆記本的區域。

3. 按一下您要開啟的筆記本。如果您尚未建立筆記本，
   請[建立筆記本](https://docs.cloud.google.com/colab/docs/create-console-quickstart#create)。

4.
   在筆記本右側的側邊面板中，按一下
   ![](https://docs.cloud.google.com/static/colab/images/icon-tuning.png) **微調**
   按鈕。

   側邊面板隨即展開**微調**分頁。
5. 按一下**微調 Gemini 模型**按鈕。


   Colab Enterprise 會將用於微調 Gemini 模型的程式碼儲存格加入您的筆記本。
6.
   在筆記本中，找到儲存參數值的程式碼儲存格。
   您將使用這些參數與 Vertex AI 互動。

7. 更新下列參數的值：

   - `PROJECT_ID`：您的筆記本所在的專案 ID。
   - `REGION`：您的筆記本所在的區域。
   - `TUNED_MODEL_DISPLAY_NAME`：您的微調模型名稱。
8. 在下一個程式碼儲存格中，更新模型微調參數：

   - `source_model`：您要使用的 Gemini 模型，例如 `gemini-2.0-flash-001`。
   - `train_dataset`：您的訓練資料集 URL。
   - `validation_dataset`：您的驗證資料集 URL。
   - 視需要調整其餘參數。
9. 執行側邊面板加入筆記本的程式碼儲存格。

10.
    最後一個程式碼儲存格執行完畢後，按一下隨即出現的
    ![](https://docs.cloud.google.com/static/colab/images/icon-tuning.png) **查看
    微調工作**按鈕。

11. 側邊面板會顯示您的模型微調工作相關資訊。

    - **監控**分頁會在指標就緒時顯示微調指標。
    - **資料集**分頁會在資料集處理完畢後，顯示資料集的摘要與指標。
    - **詳細資料**分頁會顯示微調工作的相關資訊，例如微調方法與您使用的基礎模型（來源模型）。
12.
    微調工作完成後，您可以直接從
    **微調詳細資料**分頁前往可測試模型的頁面。
    按一下**測試**。


    Google Cloud 主控台隨即開啟 Vertex AI
    **文字聊天**頁面，您可以在該處測試模型。

### 微調超參數

建議您第一次提交微調工作時，不要變更
超參數。預設值是我們根據基準測試結果所建議的值，能產生最佳的模型輸出品質。

- Epochs：模型在訓練期間完整遍歷整個訓練資料集的次數。Gemini Enterprise Agent Platform 會自動依您的訓練資料集大小調整預設值。這個值是根據基準測試結果所設定，以最佳化模型輸出品質。
- Adapter 大小：微調工作要使用的 Adapter 大小。adapter 大小會影響微調工作的可訓練參數數量。adapter 越大，表示模型能學習更複雜的工作，但需要更大的訓練資料集與更長的訓練時間。
- 學習率乘數：要套用至建議學習率的乘數。您可以提高這個值以加快收斂，或降低這個值以避免過度擬合。

如需監督式微調最佳做法的討論，請參閱部落格文章
[Supervised Fine Tuning for Gemini: A best practices
guide](https://cloud.google.com/blog/products/ai-machine-learning/master-gemini-sft)。

## 查看微調工作清單

您可以使用 Google Cloud 主控台、Google Gen AI SDK、Agent Platform SDK for Python，或使用 `tuningJobs` 方法傳送 GET 請求，查看目前專案中的微調工作清單。

### 主控台

如要在 Google Cloud 主控台中查看微調工作，請前往
**Agent Platform Studio** 頁面。

[前往 **Agent Platform Studio**](https://console.cloud.google.com/agent-platform/generative/language/tuning)

您的 Gemini 微調工作會列在**已微調
模型**區段底下的表格中。

### Google Gen AI SDK

    from google import genai
    from google.genai.types import HttpOptions

    client = genai.Client(http_options=HttpOptions(api_version="v1"))

    responses = client.tunings.list()
    for response in responses:
        print(response.name)
        # Example response:
        # projects/123456789012/locations/us-central1/tuningJobs/123456789012345

### Agent Platform SDK for Python

    import vertexai
    from vertexai.tuning import sft

    # TODO(developer): Update and un-comment below line
    # PROJECT_ID = "your-project-id"
    vertexai.init(project=PROJECT_ID, location="us-central1")

    responses = sft.SupervisedTuningJob.list()

    for response in responses:
        print(response)
    # Example response:
    # <vertexai.tuning._supervised_tuning.SupervisedTuningJob object at 0x7c85287b2680>
    # resource name: projects/12345678/locations/us-central1/tuningJobs/123456789012345

### REST

如要查看模型微調工作清單，請使用
[`tuningJobs.list`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.tuningJobs/list)
方法傳送 GET 請求。


在使用任何請求資料之前，
請先進行下列替換：

- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：。
- <var class="edit" scope="TUNING_JOB_REGION" translate="no">TUNING_JOB_REGION</var>：執行微調工作的[區域](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations)。這也是上傳微調模型時的預設區域。


HTTP 方法與 URL：

```
GET https://TUNING_JOB_REGION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/TUNING_JOB_REGION/tuningJobs
```

如要傳送請求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login) 以使用者帳戶登入 `gcloud` CLI，或使用會自動為您登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list) 檢查目前使用中的帳戶。


執行下列指令：

```
curl -X GET \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://TUNING_JOB_REGION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/TUNING_JOB_REGION/tuningJobs"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login) 以使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list) 檢查目前使用中的帳戶。


執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method GET `
    -Headers $headers `
    -Uri "https://TUNING_JOB_REGION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/TUNING_JOB_REGION/tuningJobs" | Select-Object -Expand Content
```

您應該會收到類似下列的 JSON 回應。

#### 回應

```
{
  "tuning_jobs": [
    TUNING_JOB_1, TUNING_JOB_2, ...
  ]
}
```

<br />

## 取得微調工作的詳細資料

您可以使用 Google Cloud 主控台、Google Gen AI SDK、Agent Platform SDK for Python，或使用 `tuningJobs` 方法傳送 GET 請求，取得目前專案中某個微調工作的詳細資料。

### 主控台

1. 如要在 Google Cloud 主控台中查看微調模型的詳細資料，請前往
   **Agent Platform Studio** 頁面。

   [前往 **Agent Platform Studio**](https://console.cloud.google.com/agent-platform/generative/language/tuning)
2. 在**已微調模型**表格中，找到您的模型並按一下**詳細資料**。

   畫面隨即顯示模型的詳細資料。

### Google Gen AI SDK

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

### Agent Platform SDK for Python

    import vertexai
    from vertexai.tuning import sft

    # TODO(developer): Update and un-comment below lines
    # PROJECT_ID = "your-project-id"
    # LOCATION = "us-central1"
    vertexai.init(project=PROJECT_ID, location=LOCATION)

    tuning_job_id = "4982013113894174720"
    response = sft.SupervisedTuningJob(
        f"projects/{PROJECT_ID}/locations/{LOCATION}/tuningJobs/{tuning_job_id}"
    )

    print(response)
    # Example response:
    # <vertexai.tuning._supervised_tuning.SupervisedTuningJob object at 0x7cc4bb20baf0>
    # resource name: projects/1234567890/locations/us-central1/tuningJobs/4982013113894174720

### REST

如要查看模型微調工作清單，請使用
[`tuningJobs.get`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.tuningJobs/get)
方法傳送 GET 請求，並指定 `TuningJob_ID`。


在使用任何請求資料之前，
請先進行下列替換：

- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：。
- <var class="edit" scope="TUNING_JOB_REGION" translate="no">TUNING_JOB_REGION</var>：執行微調工作的[區域](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations)。這也是上傳微調模型時的預設區域。
- <var class="edit" scope="TUNING_JOB_ID" translate="no">TUNING_JOB_ID</var>：微調工作的 ID。


HTTP 方法與 URL：

```
GET https://TUNING_JOB_REGION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/TUNING_JOB_REGION/tuningJobs/TUNING_JOB_ID
```

如要傳送請求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login) 以使用者帳戶登入 `gcloud` CLI，或使用會自動為您登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list) 檢查目前使用中的帳戶。


執行下列指令：

```
curl -X GET \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://TUNING_JOB_REGION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/TUNING_JOB_REGION/tuningJobs/TUNING_JOB_ID"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login) 以使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list) 檢查目前使用中的帳戶。


執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method GET `
    -Headers $headers `
    -Uri "https://TUNING_JOB_REGION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/TUNING_JOB_REGION/tuningJobs/TUNING_JOB_ID" | Select-Object -Expand Content
```

您應該會收到類似下列的 JSON 回應。

#### 回應

```
{
  "name": "projects/PROJECT_ID/locations/TUNING_JOB_REGION/tuningJobs/TUNING_JOB_ID",
  "tunedModelDisplayName": "TUNED_MODEL_DISPLAYNAME",
  "createTime": CREATE_TIME,
  "endTime": END_TIME,
  "tunedModel": {
      "model": "projects/PROJECT_ID/locations/TUNING_JOB_REGION/models/MODEL_ID",
      "endpoint": "projects/PROJECT_ID/locations/TUNING_JOB_REGION/endpoints/ENDPOINT_ID"
  },
  "experiment": "projects/PROJECT_ID/locations/TUNING_JOB_REGION/metadataStores/default/contexts/EXPERIMENT_ID",
  "tuning_data_statistics": {
      "supervisedTuningDataStats": {
          "tuninDatasetExampleCount": "TUNING_DATASET_EXAMPLE_COUNT",
          "totalBillableTokenCount": "TOTAL_BILLABLE_TOKEN_COUNT",
          "tuningStepCount": "TUNING_STEP_COUNT"
      }
  },
  "status": "STATUS",
  "supervisedTuningSpec" : {
        "trainingDatasetUri": "TRAINING_DATASET_URI",
        "validationDataset_uri": "VALIDATION_DATASET_URI",
        "hyperParameters": {
            "epochCount": EPOCH_COUNT,
            "learningRateMultiplier": LEARNING_RATE_MULTIPLIER
        }
    }
}
```

<br />

## 取消微調工作

您可以使用 Google Cloud 主控台或 Agent Platform SDK for Python 取消目前專案中的微調工作，或使用 `tuningJobs` 方法傳送 POST 請求。

### REST

如要查看模型微調工作清單，請使用
[`tuningJobs.cancel`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.tuningJobs/cancel)
方法傳送 GET 請求，並指定 `TuningJob_ID`。


在使用任何請求資料之前，
請先進行下列替換：

- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：。
- <var class="edit" scope="TUNING_JOB_REGION" translate="no">TUNING_JOB_REGION</var>：執行微調工作的[區域](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations)。這也是上傳微調模型時的預設區域。
- <var class="edit" scope="TUNING_JOB_ID" translate="no">TUNING_JOB_ID</var>：微調工作的 ID。


HTTP 方法與 URL：

```
POST https://TUNING_JOB_REGION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/TUNING_JOB_REGION/tuningJobs/TUNING_JOB_ID:cancel
```

如要傳送請求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login) 以使用者帳戶登入 `gcloud` CLI，或使用會自動為您登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list) 檢查目前使用中的帳戶。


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
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login) 以使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list) 檢查目前使用中的帳戶。


執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -Uri "https://TUNING_JOB_REGION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/TUNING_JOB_REGION/tuningJobs/TUNING_JOB_ID:cancel" | Select-Object -Expand Content
```

您應該會收到類似下列的 JSON 回應。

#### 回應

```
{}
```

<br />

### Agent Platform SDK for Python

    import vertexai
    from vertexai.tuning import sft

    # TODO(developer): Update and un-comment below lines
    # PROJECT_ID = "your-project-id"
    # LOCATION = "us-central1"
    vertexai.init(project=PROJECT_ID, location=LOCATION)

    tuning_job_id = "4982013113894174720"
    job = sft.SupervisedTuningJob(
        f"projects/{PROJECT_ID}/locations/{LOCATION}/tuningJobs/{tuning_job_id}"
    )
    job.cancel()

### 主控台

1. 如要在 Google Cloud 主控台中取消微調工作，請前往
   **Agent Platform Studio** 頁面。

   [前往 **Agent Platform Studio**](https://console.cloud.google.com/agent-platform/generative/language/tuning)
2. 在**已微調模型**表格中，按一下**管理執行作業**。

3. 按一下**取消**。

> [!NOTE]
> **注意：** 如果您已設定 Gen AI 評估服務在微調期間自動執行，即使您取消微調工作，任何進行中的評估仍會執行至完成。

## 評估微調後的模型

如果您沒有[設定 Gen AI 評估服務](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini-use-supervised-tuning#create_a_text_model_supervised_tuning_job)在微調工作後自動執行，您可以透過與基礎 Gemini 相同的方式與微調模型端點互動：使用 Agent Platform SDK for Python 或 Google Gen AI SDK，
或使用 `generateContent` 方法傳送 POST 請求。

對於思考模型，我們建議在微調工作上關閉思考功能，或將思考預算設為最低，以獲得最佳效能與成本效益。在監督式微調期間，模型會學習
模仿微調資料集中的 ground truth，省略思考過程。
因此，微調後的模型能在不使用思考預算的情況下有效處理工作。

下列範例以「Why is sky blue?」這個問題向模型提問。

### 主控台

1.
   如要在 Google Cloud 主控台中查看微調模型的詳細資料，請前往
   **Agent Platform Studio** 頁面。


   [前往 **Agent Platform Studio**](https://console.cloud.google.com/agent-platform/generative/language/tuning)
2.
   在**已微調模型**表格中，選取**測試**。


   畫面隨即顯示可與微調模型進行對話的頁面。

### Google Gen AI SDK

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

### Agent Platform SDK for Python

```python
    from vertexai.preview.tuning import sft
    from vertexai.generative_models import GenerativeModel

    sft_tuning_job = sft.SupervisedTuningJob("projects//locations//tuningJobs/")
    tuned_model = GenerativeModel(sft_tuning_job.tuned_model_endpoint_name)
    content = "Why is sky blue?"
    print(tuned_model.generate_content(content))
    
```

### REST

如要以提示詞測試微調模型，請傳送 POST 請求，並指定 \`MREP_LOCATION\` 與 \`ENDPOINT_ID\`。


在使用任何請求資料之前，
請先進行下列替換：

- <var class="edit" scope="MREP_LOCATION" translate="no">MREP_LOCATION</var>：微調工作執行所在的 Google Cloud 多區域端點位置。可接受的值如下：
  - `us`
  - `eu`
- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：您的 \[project ID\](/resource-manager/docs/creating-managing-projects#identifiers)。
- <var class="edit" scope="ENDPOINT_ID" translate="no">ENDPOINT_ID</var>：從 GET API 取得的微調模型端點 ID。
- <var class="edit" scope="TEMPERATURE" translate="no">TEMPERATURE</var>：Temperature 用於回應生成期間的取樣，發生在套用 `topP` 與 `topK` 時。Temperature 控制 token 選取的隨機程度。較低的 temperature 適合需要較不開放或較不具創意回應的提示詞，較高的 temperature 則能帶來更多樣或更具創意的結果。temperature 為 `0` 表示永遠選取機率最高的 token。在這種情況下，給定提示詞的回應大多是確定性的，但仍可能有少量變化。

  如果模型傳回的回應太過籠統、太短，或模型給出備援
  回應，請嘗試提高 temperature。如果模型進入無限生成，將
  temperature 提高至至少 `0.1` 可能會改善結果。
  `1.0` 是 temperature 的建議起始值。
- <var class="edit" scope="TOP_P" translate="no">TOP_P</var>：Top-P 會改變模型選取輸出 token 的方式。系統會依機率由高至低選取 token，直到其機率總和等於 top-P 值為止。例如，如果 token A、B 與 C 的機率分別為 0.3、0.2 與 0.1，且 top-P 值為 `0.5`，模型會使用 temperature 在 A 或 B 之間選出下一個 token，並排除候選 C。

  指定較低的值可獲得較不隨機的回應，指定較高的值則可獲得較
  隨機的回應。
- <var class="edit" scope="TOP_K" translate="no">TOP_K</var>：Top-K 會改變模型選取輸出 token 的方式。top-K 為 `1` 表示下一個選取的 token 是模型詞彙中機率最高者（也稱為貪婪解碼），top-K 為 `3` 則表示下一個 token 會使用 temperature，從機率最高的三個 token 中選出。

  在每個 token 選取步驟中，系統會取樣機率最高的 top-K 個 token。接著再依 top-P 進一步篩選 token，
  最終使用 temperature 取樣選出 token。

  指定較低的值可獲得較不隨機的回應，指定較高的值則可獲得較
  隨機的回應。
- <var class="edit" scope="MAX_OUTPUT_TOKENS" translate="no">MAX_OUTPUT_TOKENS</var>：回應中可生成的 token 數量上限。一個 token 約為四個字元。100 個 token 約相當於 60-80 個單字。

  指定較低的值可獲得較短的回應，指定較高的值則可能獲得較長的
  回應。


HTTP 方法與 URL：

```
POST https://aiplatform.MREP_LOCATION.rep.googleapis.com/v1/projects/PROJECT_ID/locations/MREP_LOCATION/endpoints/ENDPOINT_ID:generateContent
```


請求 JSON 主體：

```
{
    "contents": [
        {
            "role": "USER",
            "parts": {
                "text" : "Why is sky blue?"
            }
        }
    ],
    "generation_config": {
        "temperature":TEMPERATURE,
        "topP": TOP_P,
        "topK": TOP_K,
        "maxOutputTokens": MAX_OUTPUT_TOKENS
    }
}
```

如要傳送請求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login) 以使用者帳戶登入 `gcloud` CLI，或使用會自動為您登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list) 檢查目前使用中的帳戶。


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
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login) 以使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list) 檢查目前使用中的帳戶。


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

您應該會收到類似下列的 JSON 回應。

#### 回應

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

如要以提示詞測試微調模型，請傳送 POST 請求，並指定 \`TUNED_ENDPOINT_ID\`。


在使用任何請求資料之前，
請先進行下列替換：

- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：您的 \[project ID\](/resource-manager/docs/creating-managing-projects#identifiers)。
- <var class="edit" scope="TUNING_JOB_REGION" translate="no">TUNING_JOB_REGION</var>：執行微調工作的區域。這也是上傳微調模型時的預設區域。
- <var class="edit" scope="ENDPOINT_ID" translate="no">ENDPOINT_ID</var>：從 GET API 取得的微調模型端點 ID。
- <var class="edit" scope="TEMPERATURE" translate="no">TEMPERATURE</var>：Temperature 用於回應生成期間的取樣，發生在套用 `topP` 與 `topK` 時。Temperature 控制 token 選取的隨機程度。較低的 temperature 適合需要較不開放或較不具創意回應的提示詞，較高的 temperature 則能帶來更多樣或更具創意的結果。temperature 為 `0` 表示永遠選取機率最高的 token。在這種情況下，給定提示詞的回應大多是確定性的，但仍可能有少量變化。

  如果模型傳回的回應太過籠統、太短，或模型給出備援
  回應，請嘗試提高 temperature。如果模型進入無限生成，將
  temperature 提高至至少 `0.1` 可能會改善結果。
  `1.0` 是 temperature 的建議起始值。
- <var class="edit" scope="TOP_P" translate="no">TOP_P</var>：Top-P 會改變模型選取輸出 token 的方式。系統會依機率由高至低選取 token，直到其機率總和等於 top-P 值為止。例如，如果 token A、B 與 C 的機率分別為 0.3、0.2 與 0.1，且 top-P 值為 `0.5`，模型會使用 temperature 在 A 或 B 之間選出下一個 token，並排除候選 C。

  指定較低的值可獲得較不隨機的回應，指定較高的值則可獲得較
  隨機的回應。
- <var class="edit" scope="TOP_K" translate="no">TOP_K</var>：Top-K 會改變模型選取輸出 token 的方式。top-K 為 `1` 表示下一個選取的 token 是模型詞彙中機率最高者（也稱為貪婪解碼），top-K 為 `3` 則表示下一個 token 會使用 temperature，從機率最高的三個 token 中選出。

  在每個 token 選取步驟中，系統會取樣機率最高的 top-K 個 token。接著再依 top-P 進一步篩選 token，
  最終使用 temperature 取樣選出 token。

  指定較低的值可獲得較不隨機的回應，指定較高的值則可獲得較
  隨機的回應。
- <var class="edit" scope="MAX_OUTPUT_TOKENS" translate="no">MAX_OUTPUT_TOKENS</var>：回應中可生成的 token 數量上限。一個 token 約為四個字元。100 個 token 約相當於 60-80 個單字。

  指定較低的值可獲得較短的回應，指定較高的值則可能獲得較長的
  回應。


HTTP 方法與 URL：

```
POST https://TUNING_JOB_REGION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/TUNING_JOB_REGION/endpoints/ENDPOINT_ID:generateContent
```


請求 JSON 主體：

```
{
    "contents": [
        {
            "role": "USER",
            "parts": {
                "text" : "Why is sky blue?"
            }
        }
    ],
    "generation_config": {
        "temperature":TEMPERATURE,
        "topP": TOP_P,
        "topK": TOP_K,
        "maxOutputTokens": MAX_OUTPUT_TOKENS
    }
}
```

如要傳送請求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login) 以使用者帳戶登入 `gcloud` CLI，或使用會自動為您登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list) 檢查目前使用中的帳戶。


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
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login) 以使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list) 檢查目前使用中的帳戶。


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

您應該會收到類似下列的 JSON 回應。

#### 回應

```
{
  "candidates": [
    {
      "content": {
        "role": "model",
        "parts": [Why is sky blue?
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

## 刪除微調模型

如要刪除微調模型：

### REST

呼叫 [`models.delete`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models/delete) 方法。


在使用任何請求資料之前，
請先進行下列替換：

- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：。
- <var class="edit" scope="REGION" translate="no">REGION</var>：微調模型所在的區域。
- <var class="edit" scope="MODEL_ID" translate="no">MODEL_ID</var>：要刪除的模型。


HTTP 方法與 URL：

```
DELETE https://REGION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/REGION/models/MODEL_ID
```

如要傳送請求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login) 以使用者帳戶登入 `gcloud` CLI，或使用會自動為您登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list) 檢查目前使用中的帳戶。


執行下列指令：

```
curl -X DELETE \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://REGION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/REGION/models/MODEL_ID"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login) 以使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list) 檢查目前使用中的帳戶。


執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method DELETE `
    -Headers $headers `
    -Uri "https://REGION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/REGION/models/MODEL_ID" | Select-Object -Expand Content
```

您應該會收到成功狀態碼 (2xx) 與空白回應。

<br />

### Agent Platform SDK for Python

    from google.cloud import aiplatform

    aiplatform.https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.html(project=PROJECT_ID, location=LOCATION)

    # To find out which models are available in Model Registry
    models = aiplatform.Model.list()

    model = aiplatform.https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform_v1.types.Model.html(MODEL_ID)
    model.delete()

## 微調與驗證指標

您可以設定模型微調工作，收集並回報模型微調與
模型評估指標，接著在
**Agent Platform Studio** 中以視覺化方式查看。

1. 如要在 Google Cloud 主控台中查看微調模型的詳細資料，請前往
   **Agent Platform Studio** 頁面。

   [前往 **Agent Platform Studio**](https://console.cloud.google.com/agent-platform/generative/language/tuning)
2. 在**微調與蒸餾**表格中，按一下您要查看指標的微調模型名稱。

   微調指標會出現在**監控**分頁底下。

### 模型微調指標

模型微調工作會自動為 `Gemini 2.0 Flash` 收集下列微調指標：

- `/train_total_loss`：訓練步驟中微調資料集的損失。
- `/train_fraction_of_correct_next_step_preds`：訓練步驟中的 token 準確率。單次推論由一連串預測的 token 組成。這個指標衡量預測 token 與微調資料集 ground truth 相比的準確率。
- `/train_num_predictions`：訓練步驟中預測的 token 數量。

### 模型驗證指標

您可以設定模型微調工作，為 `Gemini 2.0 Flash` 收集下列驗證指標：

- `/eval_total_loss`：驗證步驟中驗證資料集的損失。
- `/eval_fraction_of_correct_next_step_preds`：驗證步驟中的 token 準確率。單次推論由一連串預測的 token 組成。這個指標衡量預測 token 與驗證資料集 ground truth 相比的準確率。
- `/eval_num_predictions`：驗證步驟中預測的 token 數量。

指標視覺化會在微調工作開始執行後提供。
系統會隨著微調進度即時更新。
如果您在建立微調工作時未指定驗證資料集，
就只能查看微調指標的視覺化結果。

## 後續步驟

- 瞭解
  [部署微調後的 Gemini 模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deploy/overview#deploy_a_tuned_model)。

- 如需瞭解如何將監督式微調運用在建構生成式 AI 知識庫的解決方案中，請參閱
  [Jump Start Solution：Generative AI knowledge base](https://docs.cloud.google.com/architecture/ai-ml/generative-ai-knowledge-base)。
