---
title: "從 Cloud Storage 進行批次推論"
original_title: "Batch From Cloud Storage"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deploy/batch-from-cloud-storage"
lastmod: "2026-09-16T08:00:37+00:00"
---

本頁說明如何使用 Cloud Storage 取得批次推論結果。

## 1. 準備您的輸入

Gemini 模型的批次推論接受存放在 Cloud Storage 中的單一 JSON Lines（JSONL）檔案作為輸入資料。批次輸入資料中的每一行，都是對模型的一個請求，遵循 [Gemini API 的相同格式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.publishers.models/generateContent#request-body)。

例如：

    {"request":{"contents": [{"role": "user", "parts": [{"text": "What is the relation between the following video and image samples?"}, {"fileData": {"fileUri": "gs://cloud-samples-data/generative-ai/video/animals.mp4", "mimeType": "video/mp4"}}, {"fileData": {"fileUri": "gs://cloud-samples-data/generative-ai/image/cricket.jpeg", "mimeType": "image/jpeg"}}]}], "generationConfig": {"temperature": 0.9, "topP": 1, "maxOutputTokens": 256}}}

下載[範例批次請求檔案](https://storage.googleapis.com/cloud-samples-data/generative-ai/batch/batch_requests_for_multimodal_input_2.jsonl)

準備好輸入資料並將其上傳至 Cloud Storage 後，請確認 [AI Platform Service Agent](https://docs.cloud.google.com/iam/docs/service-agents#ai-platform-service-agent) 有權存取該 Cloud Storage 檔案。

## 2. 提交批次工作

您可以使用 Google Cloud 主控台、REST API 或 Google Gen AI SDK 建立批次工作。

> [!NOTE]
> 如要查看批次推論的使用範例，
> 請在下列任一環境中執行「Intro to Batch Predictions with the Gemini API」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)Open in Colab](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/gemini/batch-prediction/intro_batch_prediction.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)Open in Colab Enterprise](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Fbatch-prediction%2Fintro_batch_prediction.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)Open
> in Agent Platform Workbench](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/generative-ai/main/gemini/batch-prediction/intro_batch_prediction.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)View on GitHub](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/batch-prediction/intro_batch_prediction.ipynb)

### 主控台

1. 在 Google Cloud 主控台的 Agent Platform 區段中，前往 **Batch Inference** 頁面。

   <br />

   <br />

   [前往 Batch Inference](https://console.cloud.google.com/agent-platform/batch-predictions)
2. 點按 **Create**。

### Python

#### 安裝

```
pip install --upgrade google-genai
```


如需更多資訊，請參閱 [SDK 參考文件](https://googleapis.github.io/python-genai/)。


設定環境變數，以便將 Google Gen AI SDK 與 Vertex AI 搭配使用：

```bash
# Replace the `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` values
# with appropriate values for your project.
export GOOGLE_CLOUD_PROJECT=GOOGLE_CLOUD_PROJECT
export GOOGLE_CLOUD_LOCATION=global
export GOOGLE_GENAI_USE_ENTERPRISE=True
```

<br />

    import time

    from google import genai
    from google.genai.types import CreateBatchJobConfig, HttpOptions, JobState

    client = genai.Client(http_options=HttpOptions(api_version="v1"))
    # TODO(developer): Update and un-comment below line
    # output_uri = "gs://your-bucket/your-prefix"

    # See the documentation: https://googleapis.github.io/python-genai/genai.html#genai.batches.Batches.create
    job = client.batches.create(
        # To use a tuned model, set the model param to your tuned model using the following format:
        # model="projects/{PROJECT_ID}/locations/{LOCATION}/models/{MODEL_ID}
        model="gemini-3.5-flash",
        # Source link: https://storage.cloud.google.com/cloud-samples-data/batch/prompt_for_batch_gemini_predict.jsonl
        src="gs://cloud-samples-data/batch/prompt_for_batch_gemini_predict.jsonl",
        config=CreateBatchJobConfig(dest=output_uri),
    )
    print(f"Job name: {job.name}")
    print(f"Job state: {job.state}")
    # Example response:
    # Job name: projects/.../locations/.../batchPredictionJobs/9876453210000000000
    # Job state: JOB_STATE_PENDING

    # See the documentation: https://googleapis.github.io/python-genai/genai.html#genai.types.BatchJob
    completed_states = {
        JobState.JOB_STATE_SUCCEEDED,
        JobState.JOB_STATE_FAILED,
        JobState.JOB_STATE_CANCELLED,
        JobState.JOB_STATE_PAUSED,
    }

    while job.state not in completed_states:
        time.sleep(30)
        job = client.batches.get(name=job.name)
        print(f"Job state: {job.state}")
    # Example response:
    # Job state: JOB_STATE_PENDING
    # Job state: JOB_STATE_RUNNING
    # Job state: JOB_STATE_RUNNING
    # ...
    # Job state: JOB_STATE_SUCCEEDED

### REST

如要建立批次推論工作，請使用 [`projects.locations.batchPredictionJobs.create`](https://docs.cloud.google.com/vertex-ai/docs/reference/rest/v1/projects.locations.batchPredictionJobs/create) 方法。


使用任何請求資料之前，請先進行下列替換：

- <var class="edit" scope="ENDPOINT_PREFIX" translate="no">ENDPOINT_PREFIX</var>：模型資源所在的區域，後面加上 `-`。例如 `us-central1-`。如果使用全域端點，請留空。**注意：**使用微調模型進行批次推論時，不支援全域端點。
- <var class="edit" scope="LOCATION" translate="no">LOCATION</var>：支援 Gemini 模型的區域。如果使用全域端點，請輸入 `global`。
- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：您的專案 ID。
- <var class="edit" scope="MODEL_PATH" translate="no">MODEL_PATH</var>：發布者模型名稱，例如 `publishers/google/models/gemini-2.5-flash`；或微調端點名稱，例如 `projects/PROJECT_ID/locations/LOCATION/models/MODEL_ID`，其中 <var translate="no">MODEL_ID</var> 是微調模型的模型 ID。
- <var class="edit" scope="INPUT_URI" translate="no">INPUT_URI</var>：您的 JSONL 批次推論輸入所在的 Cloud Storage 位置，例如 `gs://bucketname/path/to/file.jsonl`。
- <var class="edit" scope="OUTPUT_FORMAT" translate="no">OUTPUT_FORMAT</var>：如要輸出至 Cloud Storage 值區，請指定 `jsonl`。
- <var class="edit" scope="DESTINATION" translate="no">DESTINATION</var>：對於 BigQuery，請指定 `bigqueryDestination`。對於 Cloud Storage，請指定 `gcsDestination`。
- <var class="edit" scope="OUTPUT_URI_FIELD_NAME" translate="no">OUTPUT_URI_FIELD_NAME</var>：對於 BigQuery，請指定 `outputUri`。對於 Cloud Storage，請指定 `outputUriPrefix`。
- <var class="edit" scope="OUTPUT_URI" translate="no">OUTPUT_URI</var>：對於 BigQuery，請指定資料表位置，例如 `bq://myproject.mydataset.output_result`。輸出 BigQuery 資料集的區域必須與 Vertex AI 批次推論工作相同。對於 Cloud Storage，請指定值區與目錄位置，例如 `gs://mybucket/path/to/output`。


HTTP 方法與 URL：

```
POST https://ENDPOINT_PREFIXaiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/batchPredictionJobs
```


請求 JSON 主體：

```
{
  "displayName": "my-cloud-storage-batch-inference-job",
  "model": "MODEL_PATH",
  "inputConfig": {
    "instancesFormat": "jsonl",
    "gcsSource": {
      "uris" : "INPUT_URI"
    }
  },
  "outputConfig": {
    "predictionsFormat": "OUTPUT_FORMAT",
    "DESTINATION": {
      "OUTPUT_URI_FIELD_NAME": "OUTPUT_URI"
    }
  }
}
```

如要傳送您的請求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login) ，以您的使用者帳戶登入 `gcloud` CLI，或使用會自動為您登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list) 檢查目前作用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，並執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://ENDPOINT_PREFIXaiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/batchPredictionJobs"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login) ，以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list) 檢查目前作用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，並執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://ENDPOINT_PREFIXaiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/batchPredictionJobs" | Select-Object -Expand Content
```

您應該會收到類似下列的 JSON 回應。

#### 回應

```
{
  "name": "projects/PROJECT_ID/locations/LOCATION/batchPredictionJobs/BATCH_JOB_ID",
  "displayName": "my-cloud-storage-batch-inference-job",
  "model": "publishers/google/models/gemini-3.5-flash",
  "inputConfig": {
    "instancesFormat": "jsonl",
    "gcsSource": {
      "uris": [
        "INPUT_URI"
      ]
    }
  },
  "outputConfig": {
    "predictionsFormat": "OUTPUT_FORMAT",
    "DESTINATION": {
      "OUTPUT_URI_FIELD_NAME": "OUTPUT_URI"
    }
  },
  "state": "JOB_STATE_PENDING",
  "createTime": "2024-10-16T19:33:59.153782Z",
  "updateTime": "2024-10-16T19:33:59.153782Z",
  "modelVersionId": "1"
}
```
回應中包含批次工作的唯一識別碼。您可以使用 <var translate="no">BATCH_JOB_ID</var> 輪詢批次工作的狀態。如需更多資訊，請參閱[監控工作狀態](https://docs.cloud.google.com/vertex-ai/generative-ai#monitor)。注意：不支援自訂服務帳戶與 CMEK。

## 3. 監控工作狀態與進度

提交工作後，您可以使用 Google Cloud 主控台、REST API 或 Google Gen AI SDK 檢查批次工作的狀態。

### 主控台

1. 前往 **Batch Inference** 頁面。

   <br />

   <br />

   [前往 Batch Inference](https://console.cloud.google.com/agent-platform/batch-predictions)
2. 選取您的批次工作以監控其進度。

### REST

如要監控批次推論工作，請使用 [`projects.locations.batchPredictionJobs.get`](https://docs.cloud.google.com/vertex-ai/docs/reference/rest/v1/projects.locations.batchPredictionJobs/get) 方法，並查看回應中的 [`CompletionStats`](https://docs.cloud.google.com/vertex-ai/docs/reference/rest/v1/projects.locations.batchPredictionJobs#CompletionStats) 欄位。


使用任何請求資料之前，請先進行下列替換：

- <var class="edit" scope="ENDPOINT_PREFIX" translate="no">ENDPOINT_PREFIX</var>：模型資源所在的區域，後面加上 `-`。例如 `us-central1-`。如果使用全域端點，請留空。
- <var class="edit" scope="LOCATION" translate="no">LOCATION</var>：支援 Gemini 模型的區域。如果使用全域端點，請輸入 `global`。
- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：您的專案 ID。
- <var class="edit" scope="BATCH_JOB_ID" translate="no">BATCH_JOB_ID</var>：您的批次工作 ID。


HTTP 方法與 URL：

```
GET https://ENDPOINT_PREFIXaiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/batchPredictionJobs/BATCH_JOB_ID
```

如要傳送您的請求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login) ，以您的使用者帳戶登入 `gcloud` CLI，或使用會自動為您登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list) 檢查目前作用中的帳戶。


執行下列指令：

```
curl -X GET \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://ENDPOINT_PREFIXaiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/batchPredictionJobs/BATCH_JOB_ID"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login) ，以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list) 檢查目前作用中的帳戶。


執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method GET `
    -Headers $headers `
    -Uri "https://ENDPOINT_PREFIXaiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/batchPredictionJobs/BATCH_JOB_ID" | Select-Object -Expand Content
```

您應該會收到類似下列的 JSON 回應。

#### 回應

```
{
  "name": "projects/PROJECT_ID/locations/LOCATION/batchPredictionJobs/BATCH_JOB_ID",
  "displayName": "my-cloud-storage-batch-prediction-job",
  "model": "publishers/google/models/gemini-3.5-flash",
  ...
  "state": "JOB_STATE_PENDING",
  "completionStats": {
    "successfulCount": "10",
    "failedCount": "1"
  },
  "createTime": "2024-10-16T19:33:59.153782Z",
  "updateTime": "2024-10-16T19:33:59.153782Z",
  "modelVersionId": "1"
}
```

### Python

#### 安裝

```
pip install --upgrade google-genai
```


如需更多資訊，請參閱 [SDK 參考文件](https://googleapis.github.io/python-genai/)。


設定環境變數，以便將 Google Gen AI SDK 與 Vertex AI 搭配使用：

```bash
# Replace the `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` values
# with appropriate values for your project.
export GOOGLE_CLOUD_PROJECT=GOOGLE_CLOUD_PROJECT
export GOOGLE_CLOUD_LOCATION=global
export GOOGLE_GENAI_USE_ENTERPRISE=True
```

<br />

        from google import genai
        from google.genai.types import HttpOptions

        client = genai.Client(http_options=HttpOptions(api_version="v1"))

        # Get the batch job
    # Eg. batch_job_name = "projects/123456789012/locations/.../batchPredictionJobs/1234567890123456789"
        batch_job = client.batches.get(name=batch_job_name)

        print(f"Job state: {batch_job.state}")
        # Example response:
        # Job state: JOB_STATE_PENDING
        # Job state: JOB_STATE_RUNNING
        # Job state: JOB_STATE_SUCCEEDED

如需工作狀態的說明，請參閱 [JobState](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/JobState)。

## 4. 擷取批次輸出

批次推論工作完成時，輸出會儲存在您建立工作時指定的 Cloud Storage 值區中。對於成功的列，模型回應會儲存在 `response` 欄位中。否則，錯誤詳細資訊會儲存在 `status` 欄位中，供進一步檢查。

在長時間執行的工作期間，已完成的推論會持續匯出至指定的輸出目的地。如果批次推論工作遭到終止，所有已完成的列都會匯出。您只需為已完成的推論付費。

> [!CAUTION]
> **注意：** Cloud Storage 值區已啟用[軟刪除](https://docs.cloud.google.com/storage/docs/soft-delete)，會將內容保留在已刪除狀態，可能導致可觀的儲存成本。我們強烈建議您[停用軟刪除](https://docs.cloud.google.com/storage/docs/disable-soft-delete)，以避免意外費用。

### 輸出範例

> [!NOTE]
> **注意：** 下列範例代表輸出 JSONL 檔案中的一行。這些範例已為了可讀性而格式化。

**成功範例**

    {
      "status": "",
      "processed_time": "2024-11-01T18:13:16.826+00:00",
      "request": {
        "contents": [
          {
            "parts": [
              {
                "fileData": null,
                "text": "What is the relation between the following video and image samples?"
              },
              {
                "fileData": {
                  "fileUri": "gs://cloud-samples-data/generative-ai/video/animals.mp4",
                  "mimeType": "video/mp4"
                },
                "text": null
              },
              {
                "fileData": {
                  "fileUri": "gs://cloud-samples-data/generative-ai/image/cricket.jpeg",
                  "mimeType": "image/jpeg"
                },
                "text": null
              }
            ],
            "role": "user"
          }
        ]
      },
      "response": {
        "candidates": [
          {
            "avgLogprobs": -0.5782725546095107,
            "content": {
              "parts": [
                {
                  "text": "This video shows a Google Photos marketing campaign where animals at the Los Angeles Zoo take self-portraits using a modified Google phone housed in a protective case. The image is unrelated."
                }
              ],
              "role": "model"
            },
            "finishReason": "STOP"
          }
        ],
        "modelVersion": "gemini-3.5-flash@default",
        "usageMetadata": {
          "candidatesTokenCount": 36,
          "promptTokenCount": 29180,
          "totalTokenCount": 29216
        }
      }
    }

**失敗範例**

    {
      "status": "Bad Request: {\"error\": {\"code\": 400, \"message\": \"Please use a valid role: user, model.\", \"status\": \"INVALID_ARGUMENT\"}}",
      "processed_time": "2025-07-09T19:57:43.558+00:00",
      "request": {
        "contents": [
          {
            "parts": [
              {
                "text": "Explain how AI works in a few words"
              }
            ],
            "role": "tester"
          }
        ]
      },
      "response": {}
    }

## 繼續未完成的批次工作

如果批次推論工作失敗、被取消或過期，您可以建立新的批次工作來繼續它。新工作只會處理前一個工作中未完成或失敗的請求，並將新結果與先前已完成的請求結果合併。例如，如果未完成的批次工作已完成 90%，新工作會處理其餘 10% 的請求。

如要繼續批次工作，請建立新的批次工作，將該 Cloud Storage 檔案作為新工作的輸入提供。

> [!NOTE]
> **注意：** 在少數情況下，使用者在繼續之前修改了工作的輸出檔案，系統會從修改後的輸出檔案繼續。系統不會驗證輸出檔案是否曾被修改。
