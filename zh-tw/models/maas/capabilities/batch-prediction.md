---
title: "批次預測"
original_title: "Batch prediction"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/capabilities/batch-prediction"
lastmod: "2026-11-20T00:25:09+00:00"
---

批次預測可讓你有效率地將多個對延遲不敏感的純文字提示詞傳送至模型。相較於每個請求只傳送一個輸入提示詞的線上預測，你可以在單一請求中批次處理大量的輸入提示詞。

## 支援的模型

Gemini Enterprise Agent Platform 支援下列模型的批次預測。

**Llama：**

- [Llama 4 Maverick 17B-128E](https://console.cloud.google.com/agent-platform/publishers/meta/model-garden/llama-4-maverick-17b-128e-instruct-maas)
- [Llama 4 Scout 17B-16E](https://console.cloud.google.com/agent-platform/publishers/meta/model-garden/llama-4-maverick-17b-128e-instruct-maas)

<br />

**OpenAI gpt-oss：**

- [gpt-oss 120B](https://console.cloud.google.com/agent-platform/publishers/openai/model-garden/gpt-oss-120b-maas)

<br />

## 準備輸入資料

開始之前，請先將輸入資料準備成 BigQuery 資料表，或 Cloud Storage 中的 JSONL 檔案。兩種來源的輸入資料都必須遵循 [OpenAI API 結構定義](https://platform.openai.com/docs/api-reference/fine-tuning/chat-input) 的 JSONL 格式，如下列範例所示。

```
{"custom_id": "test-request-0", "method": "POST", "url": "/v1/chat/completions", "body": {"model": "MODEL_ID", "messages": [{"role": "user", "content": "Give me a recipe for banana bread"}], "max_tokens": 1000}}
```

> [!NOTE]
> **注意：** Gemini Enterprise Agent Platform 不會使用 `custom_id`、`method`、`url` 和 `model` 欄位。你可以包含這些欄位，但批次預測工作會忽略它們。

### BigQuery

你的 BigQuery 輸入資料表必須遵循下列結構定義：

| 資料欄名稱 | 說明 |
|---|---|
| custom_id | 每個請求的 ID，用來將輸入與輸出對應起來。 |
| method | 請求方法。 |
| url | 請求端點。 |
| body(JSON) | 你的輸入提示詞。 |

- 你的輸入資料表可以有其他資料欄，批次工作會忽略這些資料欄，並直接將其傳遞至輸出資料表。
- 批次預測工作保留了兩個資料欄名稱供批次預測輸出使用：**response(JSON)** 和 **id**。請勿在輸入資料表中使用這些資料欄。
- **method** 和 **url** 資料欄會被捨棄，不會包含在輸出資料表中。

### Cloud Storage

使用 Cloud Storage 時，輸入檔案必須是位於 Cloud Storage 值區中的 JSONL 檔案。

> [!NOTE]
> 不支援開放模型的全球端點。

## 請求批次預測

使用來自 [BigQuery](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/capabilities/batch-prediction.md.txt#bigquery) 或 [Cloud Storage](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/capabilities/batch-prediction.md.txt#cloudstorage) 的輸入資料，對模型進行批次預測。你可以分別選擇將預測結果輸出至 BigQuery 資料表，或 Cloud Storage 值區中的 JSONL 檔案。

### BigQuery

指定你的 BigQuery 輸入資料表、模型和輸出位置。批次預測工作與你的資料表必須位於同一個區域。

### REST


使用任何請求資料之前，請先進行下列替換：

- <var class="edit" scope="LOCATION" translate="no">LOCATION</var>：支援該模型的區域。
- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：你的[專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)。.
- <var class="edit" scope="MODEL" translate="no">MODEL</var>：要微調的[模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/capabilities/batch-prediction.md.txt#models)名稱。
- <var class="edit" scope="INPUT_URI" translate="no">INPUT_URI</var>：你的批次預測輸入資料所在的 BigQuery 資料表，例如 `myproject.mydataset.input_table`。
- <var class="edit" scope="OUTPUT_FORMAT" translate="no">OUTPUT_FORMAT</var>：如要輸出至 BigQuery 資料表，請指定 `bigquery`。如要輸出至 Cloud Storage 值區，請指定 `jsonl`。
- <var class="edit" scope="DESTINATION" translate="no">DESTINATION</var>：使用 BigQuery 時，請指定 `bigqueryDestination`。使用 Cloud Storage 時，請指定 `gcsDestination`。
- <var class="edit" scope="OUTPUT_URI_FIELD_NAME" translate="no">OUTPUT_URI_FIELD_NAME</var>：使用 BigQuery 時，請指定 `outputUri`。使用 Cloud Storage 時，請指定 `outputUriPrefix`。
- <var class="edit" scope="OUTPUT_URI" translate="no">OUTPUT_URI</var>：使用 BigQuery 時，請指定資料表位置，例如 `myproject.mydataset.output_result`。使用 Cloud Storage 時，請指定值區和資料夾位置，例如 `gs://mybucket/path/to/outputfile`。


HTTP 方法和網址：

```
POST https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/batchPredictionJobs
```


JSON 請求主體：

```
'{
  "displayName": "JOB_NAME",
  "model": "publishers/PUBLISHER/models/MODEL_ID",
  "inputConfig": {
    "instancesFormat":"bigquery",
    "bigquerySource":{
      "inputUri" : "INPUT_URI"
    }
  },
  "outputConfig": {
    "predictionsFormat":"OUTPUT_FORMAT",
    "DESTINATION":{
      "OUTPUT_URI_FIELD_NAME": "OUTPUT_URI"
    }
  }
}'
```

如要傳送請求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **注意：** 下列指令假設你已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以你的使用者帳戶登入 `gcloud` CLI，或使用會自動登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)。你可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，然後執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/batchPredictionJobs"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設你已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以你的使用者帳戶登入 `gcloud` CLI。你可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，然後執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/batchPredictionJobs" | Select-Object -Expand Content
```

你應該會收到類似下列內容的 JSON 回應。

#### 回應

```
{
"name":
  "projects/PROJECT_ID/locations/LOCATION/batchPredictionJobs/BATCH_JOB_ID",
  "displayName": "JOB_NAME",
  "model": "publishers/PUBLISHER/models/MODEL_ID",
  "inputConfig": {
    "instancesFormat":"bigquery",
    "bigquerySource":{
      "inputUri" : "INPUT_URI"
    }
  },
  "outputConfig": {
    "predictionsFormat":"OUTPUT_FORMAT",
    "DESTINATION":{
      "OUTPUT_URI_FIELD_NAME": "OUTPUT_URI"
    }
  },
  "state": "JOB_STATE_PENDING",
  "createTime": "2024-10-16T19:33:59.153782Z", 
  "updateTime": "2024-10-16T19:33:59.153782Z", 
  "labels": {
    "purpose": "testing"
  },
  "modelVersionId": "1"
}
```

<br />

### Cloud Storage

指定你的 JSONL 檔案的 Cloud Storage 位置、模型和輸出位置。

### REST


使用任何請求資料之前，請先進行下列替換：

- <var class="edit" scope="LOCATION" translate="no">LOCATION</var>：支援該模型的區域。
- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：你的[專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)。.
- <var class="edit" scope="MODEL" translate="no">MODEL</var>：要微調的[模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/capabilities/batch-prediction.md.txt#models)名稱。
- <var class="edit" scope="INPUT_URI" translate="no">INPUT_URI</var>：你的 JSONL 批次預測輸入資料的 Cloud Storage 位置，例如 `gs://bucketname/path/to/jsonl`。
- <var class="edit" scope="OUTPUT_FORMAT" translate="no">OUTPUT_FORMAT</var>：如要輸出至 BigQuery 資料表，請指定 `bigquery`。如要輸出至 Cloud Storage 值區，請指定 `jsonl`。
- <var class="edit" scope="DESTINATION" translate="no">DESTINATION</var>：使用 BigQuery 時，請指定 `bigqueryDestination`。使用 Cloud Storage 時，請指定 `gcsDestination`。
- <var class="edit" scope="OUTPUT_URI_FIELD_NAME" translate="no">OUTPUT_URI_FIELD_NAME</var>：使用 BigQuery 時，請指定 `outputUri`。使用 Cloud Storage 時，請指定 `outputUriPrefix`。
- <var class="edit" scope="OUTPUT_URI" translate="no">OUTPUT_URI</var>：使用 BigQuery 時，請指定資料表位置，例如 `myproject.mydataset.output_result`。使用 Cloud Storage 時，請指定值區和資料夾位置，例如 `gs://mybucket/path/to/outputfile`。


HTTP 方法和網址：

```
POST https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/batchPredictionJobs
```


JSON 請求主體：

```
'{
  "displayName": "JOB_NAME",
  "model": "publishers/PUBLISHER/models/MODEL_ID",
  "inputConfig": {
    "instancesFormat":"jsonl",
    "gcsSource":{
      "uris" : "INPUT_URI"
    }
  },
  "outputConfig": {
    "predictionsFormat":"OUTPUT_FORMAT",
    "DESTINATION":{
      "OUTPUT_URI_FIELD_NAME": "OUTPUT_URI"
    }
  }
}'
```

如要傳送請求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **注意：** 下列指令假設你已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以你的使用者帳戶登入 `gcloud` CLI，或使用會自動登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)。你可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，然後執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/batchPredictionJobs"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設你已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以你的使用者帳戶登入 `gcloud` CLI。你可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，然後執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/batchPredictionJobs" | Select-Object -Expand Content
```

你應該會收到類似下列內容的 JSON 回應。

#### 回應

```
{
"name":
  "projects/PROJECT_ID/locations/LOCATION/batchPredictionJobs/BATCH_JOB_ID",
  "displayName": "JOB_NAME",
  "model": "publishers/PUBLISHER/models/MODEL_ID",
  "inputConfig": {
    "instancesFormat": "jsonl",
    "gcsSource": {
      "uris": [
        "INPUT_URI"
      ]
    }
  },
  "outputConfig": {
    "predictionsFormat":"OUTPUT_FORMAT",
    "DESTINATION":{
      "OUTPUT_URI_FIELD_NAME": "OUTPUT_URI"
    }
  },
  "state": "JOB_STATE_PENDING",
  "createTime": "2024-10-16T19:33:59.153782Z", 
  "updateTime": "2024-10-16T19:33:59.153782Z", 
  "labels": {
    "purpose": "testing"
  },
  "modelVersionId": "1"
}
```

<br />

## 取得批次預測工作的狀態

取得批次預測工作的狀態，檢查工作是否已成功完成。工作的長度取決於你提交的輸入項目數量。

### REST


使用任何請求資料之前，請先進行下列替換：

- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：你的[專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)。.
- <var class="edit" scope="LOCATION" translate="no">LOCATION</var>：你的批次工作所在的區域。
- <var class="edit" scope="JOB_ID" translate="no">JOB_ID</var>：建立工作時傳回的批次工作 ID。


HTTP 方法和網址：

```
GET https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/batchPredictionJobs/JOB_ID
```

如要傳送請求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **注意：** 下列指令假設你已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以你的使用者帳戶登入 `gcloud` CLI，或使用會自動登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)。你可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


執行下列指令：

```
curl -X GET \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/batchPredictionJobs/JOB_ID"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設你已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以你的使用者帳戶登入 `gcloud` CLI。你可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method GET `
    -Headers $headers `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/batchPredictionJobs/JOB_ID" | Select-Object -Expand Content
```

你應該會收到類似下列內容的 JSON 回應。

#### 回應

```
{
"name":
  "projects/PROJECT_ID/locations/LOCATION/batchPredictionJobs/BATCH_JOB_ID",
  "displayName": "JOB_NAME",
  "model": "publishers/PUBLISHER/models/MODEL_ID",
  "inputConfig": {
    "instancesFormat":"bigquery",
    "bigquerySource":{
      "inputUri" : "INPUT_URI"
    }
  },
  "outputConfig": {
    "predictionsFormat":"OUTPUT_FORMAT",
    "DESTINATION":{
      "OUTPUT_URI_FIELD_NAME": "OUTPUT_URI"
    }
  },
  "state": "JOB_STATE_SUCCEEDED",
  "createTime": "2024-10-16T19:33:59.153782Z", 
  "updateTime": "2024-10-16T19:33:59.153782Z", 
  "labels": {
    "purpose": "testing"
  },
  "modelVersionId": "1"
}
```

<br />

## 擷取輸出結果

批次預測工作完成後，請從你指定的位置擷取輸出結果。使用 BigQuery 時，輸出結果位於目標 BigQuery 資料表的 **response(JSON)** 資料欄中。使用 Cloud Storage 時，輸出結果會以 JSONL 檔案的形式儲存在輸出的 Cloud Storage 位置。

## 後續步驟

- 瞭解如何針對串流與非串流用途[呼叫開放模型的 MaaS API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/call-open-model-apis.md.txt)。
