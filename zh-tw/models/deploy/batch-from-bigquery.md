---
title: "使用 BigQuery 進行批次推論"
original_title: "Batch from BigQuery"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deploy/batch-from-bigquery"
lastmod: "2026-09-16T08:03:42+00:00"
---

本頁說明如何使用 BigQuery 取得批次推論。

## 1. 準備輸入資料

### BigQuery 儲存空間輸入

您的服務帳戶必須具備適當的 BigQuery
權限。若要授予服務帳戶 **BigQuery User** 角色，
請使用 [`gcloud iam service-accounts add-iam-policy-binding`](https://cloud.google.com/sdk/gcloud/reference/iam/service-accounts/add-iam-policy-binding)
指令，如下所示：

        gcloud projects add-iam-policy-binding PROJECT_ID \
            --member="serviceAccount:SERVICE_ACCOUNT_ID@PROJECT_ID.iam.gserviceaccount.com" \
            --role="roles/bigquery.user"

請替換下列值：

- <var translate="no">PROJECT_ID</var>：建立服務帳戶所在的專案 ID。
- <var translate="no">SERVICE_ACCOUNT_ID</var>：服務帳戶的 ID。

`request` 資料欄為必填，且必須是[有效的 JSON](https://docs.cloud.google.com/bigquery/docs/reference/standard-sql/data-types#json_type)。這份
JSON 資料代表您要提供給模型的輸入。

`request` 資料欄中的內容必須符合
[`GenerateContentRequest`](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/reference/rest/v1/projects.locations.publishers.models/generateContent#request-body) 的結構。

您的輸入資料表可以有 `request` 以外的
資料欄。這些資料欄可以使用 [BigQuery 資料類型](https://docs.cloud.google.com/bigquery/docs/reference/standard-sql/data-types)，但下列除外：array、struct、range、datetime 與
geography。這些資料欄在內容生成時會被忽略，但
會包含在輸出資料表中。

> [!IMPORTANT]
> **Important:** 不要使用 `response` 或 `status` 作為資料欄名稱。這些關鍵字由系統保留，用來提供批次推論工作的結果資訊。

| 範例輸入 (JSON) |
|---|
| { "contents": [ { "role": "user", "parts": [ { "text": "Give me a recipe for banana bread." } ] } ], "system_instruction": { "parts": [ { "text": "You are a chef." } ] } } |

## 2. 提交批次工作

您可以透過 Google Cloud 控制台、Google Gen AI SDK
或 REST API 建立批次工作。

工作與您的資料表必須位於相同區域。

> [!NOTE]
> 如需查看使用批次推論的範例，
> 請在下列其中一個環境中執行 "Intro to Batch Predictions with the Gemini API" 筆記本
> ：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)在 Colab 中開啟](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/gemini/batch-prediction/intro_batch_prediction.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)在 Colab Enterprise 中開啟](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Fbatch-prediction%2Fintro_batch_prediction.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)在
> Agent Platform Workbench 中開啟](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/generative-ai/main/gemini/batch-prediction/intro_batch_prediction.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)在 GitHub 上查看](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/batch-prediction/intro_batch_prediction.ipynb)

### Console

1. 在 Google Cloud 控制台的 Agent Platform 區段中，前往 **Batch Inference** 頁面。

   <br />

   <br />

   [前往 Batch Inference](https://console.cloud.google.com/agent-platform/batch-predictions)
2. 按一下 **Create**。

### Python

#### 安裝

```
pip install --upgrade google-genai
```


如需詳細資訊，請參閱
[SDK 參考文件](https://googleapis.github.io/python-genai/)。


設定環境變數，以便搭配 Vertex AI 使用 Google Gen AI SDK：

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
    # output_uri = f"bq://your-project.your_dataset.your_table"

    job = client.batches.create(
        # To use a tuned model, set the model param to your tuned model using the following format:
        # model="projects/{PROJECT_ID}/locations/{LOCATION}/models/{MODEL_ID}
        model="gemini-3.5-flash",
        src="bq://storage-samples.generative_ai.batch_requests_for_multimodal_input",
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

若要建立批次推論工作，請使用
[`projects.locations.batchPredictionJobs.create`](https://docs.cloud.google.com/vertex-ai/docs/reference/rest/v1/projects.locations.batchPredictionJobs/create) 方法。


使用任何請求資料前，
請先進行下列替換：

- <var class="edit" scope="ENDPOINT_PREFIX" translate="no">ENDPOINT_PREFIX</var>：模型資源的區域，後面接著 `-`。例如 `us-central1-`。如果使用全球端點，請留空。**注意：** 全球端點不支援使用微調模型進行批次推論。
- <var class="edit" scope="LOCATION" translate="no">LOCATION</var>：支援 Gemini 模型的區域。如果使用全球端點，請輸入 `global`。
- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：您的 \[project ID\](/resource-manager/docs/creating-managing-projects#identifiers)。 .
- <var class="edit" scope="MODEL_PATH" translate="no">MODEL_PATH</var>：發布者模型名稱，例如 `publishers/google/models/gemini-2.0-flash-001`；或微調端點名稱，例如 `projects/PROJECT_ID/locations/LOCATION/models/MODEL_ID`，其中 <var translate="no">MODEL_ID</var> 是微調模型的模型 ID。
- <var class="edit" scope="INPUT_URI" translate="no">INPUT_URI</var>：批次推論輸入所在的 BigQuery 資料表，例如 `bq://myproject.mydataset.input_table`。資料集必須位於與批次推論工作相同的區域。不支援多區域資料集。
- <var class="edit" scope="OUTPUT_FORMAT" translate="no">OUTPUT_FORMAT</var>：若要輸出至 BigQuery 資料表，請指定 `bigquery`。若要輸出至 Cloud Storage 值區，請指定 `jsonl`。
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
  "displayName": "my-bigquery-batch-inference-job",
  "model": "MODEL_PATH",
  "inputConfig": {
    "instancesFormat": "bigquery",
    "bigquerySource":{
      "inputUri" : "INPUT_URI"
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

若要傳送請求，請從下列選項中選擇一個：

#### curl

> [!NOTE]
> **Note:** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login) ，以您的使用者帳戶登入 `gcloud` CLI ，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs)（會自動為您登入 `gcloud` CLI）。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list) 查看目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，
並執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://ENDPOINT_PREFIXaiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/batchPredictionJobs"
```

#### PowerShell

> [!NOTE]
> **Note:** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login) ，以您的使用者帳戶登入 `gcloud` CLI 。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list) 查看目前使用中的帳戶。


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
    -Uri "https://ENDPOINT_PREFIXaiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/batchPredictionJobs" | Select-Object -Expand Content
```

您應該會收到類似下列的 JSON 回應。

#### 回應

```
{
  "name": "projects/PROJECT_ID/locations/LOCATION/batchPredictionJobs/BATCH_JOB_ID",
  "displayName": "my-bigquery-batch-inference-job",
  "model": "publishers/google/models/gemini-3.5-flash",
  "inputConfig": {
    "instancesFormat": "bigquery",
    "bigquerySource": {
      "inputUri" : "INPUT_URI"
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
回應包含批次工作的專屬識別碼。您可以使用 <var translate="no">BATCH_JOB_ID</var> 輪詢批次工作的狀態。詳情請參閱 [監控工作狀態](https://docs.cloud.google.com/vertex-ai/generative-ai#monitor)。注意：不支援自訂服務帳戶、即時進度、CMEK 與 VPCSC 報告。

## 3. 監控工作狀態與進度

提交工作後，您可以使用
API、SDK 與 Google Cloud 控制台檢查批次工作的狀態。

### Console

1. 前往 **Batch Inference** 頁面。

   <br />

   <br />

   [前往 Batch Inference](https://console.cloud.google.com/agent-platform/batch-predictions)
2. 選取您的批次工作以監控其進度。

### REST

若要監控批次推論工作，請使用
[`projects.locations.batchPredictionJobs.get`](https://docs.cloud.google.com/vertex-ai/docs/reference/rest/v1/projects.locations.batchPredictionJobs/get) 方法，並查看回應中的 [`CompletionStats`](https://docs.cloud.google.com/vertex-ai/docs/reference/rest/v1/projects.locations.batchPredictionJobs#CompletionStats) 欄位。


使用任何請求資料前，
請先進行下列替換：

- <var class="edit" scope="ENDPOINT_PREFIX" translate="no">ENDPOINT_PREFIX</var>：模型資源的區域，後面接著 `-`。例如 `us-central1-`。如果使用全球端點，請留空。
- <var class="edit" scope="LOCATION" translate="no">LOCATION</var>：支援 Gemini 模型的區域。如果使用全球端點，請輸入 `global`。
- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：您的專案 ID。
- <var class="edit" scope="BATCH_JOB_ID" translate="no">BATCH_JOB_ID</var>：您的批次工作 ID。


HTTP 方法與 URL：

```
GET https://ENDPOINT_PREFIXaiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/batchPredictionJobs/BATCH_JOB_ID
```

若要傳送請求，請從下列選項中選擇一個：

#### curl

> [!NOTE]
> **Note:** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login) ，以您的使用者帳戶登入 `gcloud` CLI ，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs)（會自動為您登入 `gcloud` CLI）。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list) 查看目前使用中的帳戶。


執行下列指令：

```
curl -X GET \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://ENDPOINT_PREFIXaiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/batchPredictionJobs/BATCH_JOB_ID"
```

#### PowerShell

> [!NOTE]
> **Note:** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login) ，以您的使用者帳戶登入 `gcloud` CLI 。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list) 查看目前使用中的帳戶。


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


如需詳細資訊，請參閱
[SDK 參考文件](https://googleapis.github.io/python-genai/)。


設定環境變數，以便搭配 Vertex AI 使用 Google Gen AI SDK：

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

指定批次工作的狀態可以是下列任一項：

- `JOB_STATE_PENDING`：等待容量。工作在進入 `running` 狀態前，最多可在 `queue` 狀態停留 72 小時。
- `JOB_STATE_RUNNING`：輸入檔案已成功通過驗證，批次正在執行。
- `JOB_STATE_SUCCEEDED`：批次已完成，結果已就緒
- `JOB_STATE_FAILED`：輸入檔案未通過驗證程序，或在進入 `RUNNING` 狀態後無法在 24 小時期限內完成。
- `JOB_STATE_CANCELLING`：批次正在取消
- `JOB_STATE_CANCELLED`：批次已取消

## 4. 擷取批次輸出

當批次推論工作完成時，輸出會儲存在
您在請求中指定的 BigQuery 資料表中。

對於成功的資料列，模型回應會儲存在 `response` 資料欄中。
否則，錯誤詳細資訊會儲存在 `status` 資料欄中，供進一步
檢查。

### 輸出範例

**成功範例**

    {
      "candidates": [
        {
          "content": {
            "role": "model",
            "parts": [
              {
                "text": "In a medium bowl, whisk together the flour, baking soda, baking powder."
              }
            ]
          },
          "finishReason": "STOP",
          "safetyRatings": [
            {
              "category": "HARM_CATEGORY_SEXUALLY_EXPLICIT",
              "probability": "NEGLIGIBLE",
              "probabilityScore": 0.14057204,
              "severity": "HARM_SEVERITY_NEGLIGIBLE",
              "severityScore": 0.14270912
            }
          ]
        }
      ],
      "usageMetadata": {
        "promptTokenCount": 8,
        "candidatesTokenCount": 396,
        "totalTokenCount": 404
      }
    }

**失敗範例**

- 請求

      {"contents":[{"parts":{"text":"Explain how AI works in a few words."},"role":"tester"}]}

- 回應

      Bad Request: {"error": {"code": 400, "message": "Please use a valid role: user, model.", "status": "INVALID_ARGUMENT"}}

## 繼續未完成的批次工作

如果批次推論工作失敗、被取消或
過期，您可以建立新的批次工作來繼續。新工作只會
處理前一個工作中未完成或失敗的請求，並將
新結果與先前已完成的請求結果合併。舉例來說，如果
未完成的批次工作已完成 90%，新工作會處理其餘
10% 的請求。

若要繼續批次工作，請建立新的批次工作，將
BigQuery 資料表輸出作為新工作的輸入。

> [!NOTE]
> **Note:** 在極少數情況下，如果使用者在繼續前修改了工作的輸出檔案，系統會從修改後的輸出檔案繼續。系統不會驗證輸出檔案是否曾被修改。