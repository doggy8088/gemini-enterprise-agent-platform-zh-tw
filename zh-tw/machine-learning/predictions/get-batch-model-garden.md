---
title: "從自行部署的 Model Garden 模型取得批次預測"
original_title: "Get batch predictions from a self-deployed Model Garden model"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/get-batch-model-garden"
lastmod: "2026-11-20T00:25:09+00:00"
---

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

[Model Garden](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-garden/explore-models.md.txt) 中的部分模型可以在您自己的 Google Cloud 專案中自行部署，並用於提供批次預測。批次預測可讓您有效率地使用模型處理多個純文字提示，這些提示對延遲不敏感。

## 準備輸入

開始之前，請在 BigQuery 資料表中或以 Cloud Storage 中的 JSONL 檔案形式準備輸入。兩種來源的輸入都必須遵循 [OpenAI API 結構描述](https://platform.openai.com/docs/api-reference/fine-tuning/chat-input) JSON 格式，如下列範例所示：

```json
{"body": {"messages": [{"role": "user", "content": "Give me a recipe for banana bread"}], "max_tokens": 1000}}
```

> [!NOTE]
> **注意：** Gemini Enterprise Agent Platform 不會使用 `custom_id`、`method`、`url` 與 `model` 欄位。您可以納入這些欄位，但批次預測工作會忽略它們。

### BigQuery

您的 BigQuery 輸入資料表必須符合下列結構描述：

| 資料欄名稱 | 說明 |
|---|---|
| custom_id | 每個請求的 ID，用於將輸入與輸出對應。 |
| method | 請求方法。 |
| url | 請求端點。 |
| body(JSON) | 您的輸入提示。 |

- 您的輸入資料表可以有其他資料欄，批次工作會忽略這些資料欄，並直接將其傳遞至輸出資料表。
- 批次預測工作會保留兩個資料欄名稱供批次預測輸出使用：**response(JSON)** 與 **id**。請勿在輸入資料表中使用這些資料欄。
- **method** 與 **url** 資料欄會被捨棄，不會納入輸出資料表。

### Cloud Storage

對於 Cloud Storage，輸入檔案必須是位於 Cloud Storage 儲存桶中的 JSONL 檔案。

## 取得模型的必要資源

選擇一個模型並查詢其資源需求。必要資源會顯示在回應的 `dedicatedResources` 欄位中，您可以在批次預測工作的設定中指定這些資源。

### REST


在使用下列任何請求資料之前，請先進行以下替換：

- <var class="edit" scope="PUBLISHER" translate="no">PUBLISHER</var>：模型發布者，例如 `meta`、`google`、`mistral-ai` 或 `deepseek-ai`。
- <var class="edit" scope="PUBLISHER_MODEL_ID" translate="no">PUBLISHER_MODEL_ID</var>：發布者的模型 ID，例如 `llama3_1`。
- <var class="edit" scope="VERSION_ID" translate="no">VERSION_ID</var>：發布者的模型版本 ID，例如 `llama-3.1-8b-instruct`。


HTTP 方法與網址：

```
GET "https://us-central1-aiplatform.googleapis.com/ui/publishers/PUBLISHER/models/PUBLISHER_MODEL_ID@VERSION_ID" | jq '.supportedActions.multiDeployVertex'
```

如要傳送請求，請選擇下列其中一個選項：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶登入 `gcloud` CLI，方法是執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)（會自動為您登入 `gcloud` CLI）。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來檢查目前使用中的帳戶。


請執行下列指令：

```
curl -X GET \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "x-goog-user-project: PROJECT_ID" \
     ""https://us-central1-aiplatform.googleapis.com/ui/publishers/PUBLISHER/models/PUBLISHER_MODEL_ID@VERSION_ID" | jq '.supportedActions.multiDeployVertex'"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶登入 `gcloud` CLI，方法是執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來檢查目前使用中的帳戶。


請執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred"; "x-goog-user-project" = "PROJECT_ID" }

Invoke-WebRequest `
    -Method GET `
    -Headers $headers `
    -Uri ""https://us-central1-aiplatform.googleapis.com/ui/publishers/PUBLISHER/models/PUBLISHER_MODEL_ID@VERSION_ID" | jq '.supportedActions.multiDeployVertex'" | Select-Object -Expand Content
```

您應該會收到成功的狀態碼 (2xx) 與空白回應。

<br />

## 請求批次預測

使用 BigQuery 或 Cloud Storage 的輸入，針對自行部署的 Model Garden 模型發出批次預測。您可以分別選擇將預測輸出至 BigQuery 資料表或 Cloud Storage 儲存桶中的 JSONL 檔案。

### BigQuery

請指定您的 BigQuery 輸入資料表、模型與輸出位置。批次預測工作與您的資料表必須位於同一區域。


### REST


在使用下列任何請求資料之前，請先進行以下替換：

- <var class="edit" scope="LOCATION" translate="no">LOCATION</var>：支援 Model Garden 自行部署模型的區域。
- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：您的 [專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)。 .
- <var class="edit" scope="MODEL" translate="no">MODEL</var>：要微調的 [模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/get-batch-model-garden.md.txt#models)名稱，例如 `llama-3.1-8b-instruct`。
- <var class="edit" scope="PUBLISHER" translate="no">PUBLISHER</var>：模型發布者，例如 `meta`、`google`、`mistral-ai` 或 `deepseek-ai`。
- <var class="edit" scope="INPUT_URI" translate="no">INPUT_URI</var>：批次預測輸入所在的 BigQuery 資料表，例如 `myproject.mydataset.input_table`。
- <var class="edit" scope="OUTPUT_FORMAT" translate="no">OUTPUT_FORMAT</var>：若要輸出至 BigQuery 資料表，請指定 `bigquery`。若要輸出至 Cloud Storage 儲存桶，請指定 `jsonl`。
- <var class="edit" scope="DESTINATION" translate="no">DESTINATION</var>：對於 BigQuery，請指定 `bigqueryDestination`。對於 Cloud Storage，請指定 `gcsDestination`。
- <var class="edit" scope="OUTPUT_URI_FIELD_NAME" translate="no">OUTPUT_URI_FIELD_NAME</var>：對於 BigQuery，請指定 `outputUri`。對於 Cloud Storage，請指定 `outputUriPrefix`。
- <var class="edit" scope="OUTPUT_URI" translate="no">OUTPUT_URI</var>：對於 BigQuery，請指定資料表位置，例如 `myproject.mydataset.output_result`。對於 Cloud Storage，請指定儲存桶與資料夾位置，例如 `gs://mybucket/path/to/outputfile`。
- <var class="edit" scope="MACHINE_TYPE" translate="no">MACHINE_TYPE</var>：定義要為模型部署的資源組合，例如 `g2-standard-4`。
- <var class="edit" scope="ACC_TYPE" translate="no">ACC_TYPE</var>：指定要新增至批次預測工作的加速器，以協助提升處理密集工作負載時的效能，例如 `NVIDIA_L4`。
- <var class="edit" scope="ACC_COUNT" translate="no">ACC_COUNT</var>：要在批次預測工作中使用的加速器數量。


HTTP 方法與網址：

```
POST https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/batchPredictionJobs
```


請求 JSON 主體：

```
'{
  "displayName": "JOB_NAME",
  "model": "publishers/PUBLISHER/models/MODEL",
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
  "dedicated_resources": {
    "machine_spec": {
      "machine_type": "MACHINE_TYPE",
      "accelerator_type": "ACC_TYPE",
      "accelerator_count": ACC_COUNT,
    },
    "starting_replica_count": 1,
  },
}'
```

如要傳送請求，請選擇下列其中一個選項：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶登入 `gcloud` CLI，方法是執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)（會自動為您登入 `gcloud` CLI）。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來檢查目前使用中的帳戶。


請將請求主體儲存在名為 `request.json` 的檔案中，並執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/batchPredictionJobs"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶登入 `gcloud` CLI，方法是執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來檢查目前使用中的帳戶。


請將請求主體儲存在名為 `request.json` 的檔案中，並執行下列指令：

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

您應該會收到類似以下的 JSON 回應。

#### 回應

```
{
"name":
  "projects/PROJECT_ID/locations/LOCATION/batchPredictionJobs/BATCH_JOB_ID",
  "displayName": "JOB_NAME",
  "model": "publishers/PUBLISHER/models/MODEL",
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

請指定 JSONL 檔案的 Cloud Storage 位置、模型與輸出位置。


### REST


在使用下列任何請求資料之前，請先進行以下替換：

- <var class="edit" scope="LOCATION" translate="no">LOCATION</var>：支援 Model Garden 自行部署模型的區域。
- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：您的 [專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)。 .
- <var class="edit" scope="MODEL" translate="no">MODEL</var>：要微調的 [模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/get-batch-model-garden.md.txt#models)名稱，例如 `llama-3.1-8b-instruct`。
- <var class="edit" scope="PUBLISHER" translate="no">PUBLISHER</var>：模型發布者，例如 `meta`、`google`、`mistral-ai` 或 `deepseek-ai`。
- <var class="edit" scope="INPUT_URI" translate="no">INPUT_URI</var>：批次預測輸入的 Cloud Storage 位置，JSONL 檔案所在處，例如 `gs://bucketname/path/to/jsonl`。
- <var class="edit" scope="OUTPUT_FORMAT" translate="no">OUTPUT_FORMAT</var>：若要輸出至 BigQuery 資料表，請指定 `bigquery`。若要輸出至 Cloud Storage 儲存桶，請指定 `jsonl`。
- <var class="edit" scope="DESTINATION" translate="no">DESTINATION</var>：對於 BigQuery，請指定 `bigqueryDestination`。對於 Cloud Storage，請指定 `gcsDestination`。
- <var class="edit" scope="OUTPUT_URI_FIELD_NAME" translate="no">OUTPUT_URI_FIELD_NAME</var>：對於 BigQuery，請指定 `outputUri`。對於 Cloud Storage，請指定 `outputUriPrefix`。
- <var class="edit" scope="OUTPUT_URI" translate="no">OUTPUT_URI</var>：對於 BigQuery，請指定資料表位置，例如 `myproject.mydataset.output_result`。對於 Cloud Storage，請指定儲存桶與資料夾位置，例如 `gs://mybucket/path/to/outputfile`。
- <var class="edit" scope="MACHINE_TYPE" translate="no">MACHINE_TYPE</var>：定義要為模型部署的資源組合，例如 `g2-standard-4`。
- <var class="edit" scope="ACC_TYPE" translate="no">ACC_TYPE</var>：指定要新增至批次預測工作的加速器，以協助提升處理密集工作負載時的效能，例如 `NVIDIA_L4`。
- <var class="edit" scope="ACC_COUNT" translate="no">ACC_COUNT</var>：要在批次預測工作中使用的加速器數量。


HTTP 方法與網址：

```
POST https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/batchPredictionJobs
```


請求 JSON 主體：

```
'{
  "displayName": "JOB_NAME",
  "model": "publishers/PUBLISHER/models/MODEL",
  "inputConfig": {
    "instancesFormat":"jsonl",
    "gcsDestination":{
      "uris" : "INPUT_URI"
    }
  },
  "outputConfig": {
    "predictionsFormat":"OUTPUT_FORMAT",
    "DESTINATION":{
      "OUTPUT_URI_FIELD_NAME": "OUTPUT_URI"
    }
  },
  "dedicated_resources": {
    "machine_spec": {
        "machine_type": "MACHINE_TYPE",
        "accelerator_type": "ACC_TYPE",
        "accelerator_count": ACC_COUNT,
    },
    "starting_replica_count": 1,
  },
}'
```

如要傳送請求，請選擇下列其中一個選項：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶登入 `gcloud` CLI，方法是執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)（會自動為您登入 `gcloud` CLI）。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來檢查目前使用中的帳戶。


請將請求主體儲存在名為 `request.json` 的檔案中，並執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/batchPredictionJobs"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶登入 `gcloud` CLI，方法是執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來檢查目前使用中的帳戶。


請將請求主體儲存在名為 `request.json` 的檔案中，並執行下列指令：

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

您應該會收到類似以下的 JSON 回應。

#### 回應

```
{
"name":
  "projects/PROJECT_ID/locations/LOCATION/batchPredictionJobs/BATCH_JOB_ID",
  "displayName": "JOB_NAME",
  "model": "publishers/PUBLISHER/models/MODEL",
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

取得批次預測工作的狀態，確認工作是否已順利完成。工作所需時間取決於您提交的輸入項目數量。

### REST


在使用下列任何請求資料之前，請先進行以下替換：

- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：您的 [專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)。 .
- <var class="edit" scope="LOCATION" translate="no">LOCATION</var>：批次工作所在的區域。
- <var class="edit" scope="JOB_ID" translate="no">JOB_ID</var>：建立工作時傳回的批次工作 ID。


HTTP 方法與網址：

```
GET https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/batchPredictionJobs/JOB_ID
```

如要傳送請求，請選擇下列其中一個選項：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶登入 `gcloud` CLI，方法是執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)（會自動為您登入 `gcloud` CLI）。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來檢查目前使用中的帳戶。


請執行下列指令：

```
curl -X GET \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/batchPredictionJobs/JOB_ID"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶登入 `gcloud` CLI，方法是執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來檢查目前使用中的帳戶。


請執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method GET `
    -Headers $headers `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/batchPredictionJobs/JOB_ID" | Select-Object -Expand Content
```

您應該會收到類似以下的 JSON 回應。

#### 回應

```
{
"name":
  "projects/PROJECT_ID/locations/LOCATION/batchPredictionJobs/BATCH_JOB_ID",
  "displayName": "JOB_NAME",
  "model": "publishers/PUBLISHER/models/MODEL",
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

## 擷取輸出

批次預測工作完成後，請從您指定的位置擷取輸出：

- 對於 BigQuery，輸出位於目的地 BigQuery 資料表的 **response(JSON)** 資料欄中。
- 對於 Cloud Storage，輸出會以 JSONL 檔案形式儲存在輸出 Cloud Storage 位置。

## 支援的模型

Gemini Enterprise Agent Platform 支援下列自行部署模型的批次預測：

- Llama
  - `publishers/meta/models/llama3_1@llama-3.1-8b-instruct`
  - `publishers/meta/models/llama3_1@llama-3.1-70b-instruct`
  - `publishers/meta/models/llama3_1@llama-3.1-405b-instruct-fp8`
  - `publishers/meta/models/llama3-2@llama-3.2-1b-instruct`
  - `publishers/meta/models/llama3-2@llama-3.2-3b-instruct`
  - `publishers/meta/models/llama3-2@llama-3.2-90b-vision-instruct`
- Gemma
  - `publishers/google/models/gemma@gemma-1.1-2b-it`
  - `publishers/google/models/gemma@gemma-7b-it`
  - `publishers/google/models/gemma@gemma-1.1-7b-it`
  - `publishers/google/models/gemma@gemma-2b-it`
  - `publishers/google/models/gemma2@gemma-2-2b-it`
  - `publishers/google/models/gemma2@gemma-2-9b-it`
  - `publishers/google/models/gemma2@gemma-2-27b-it`
- Mistral
  - `publishers/mistral-ai/models/mistral@mistral-7b-instruct-v0.2`
  - `publishers/mistral-ai/models/mistral@mistral-7b-instruct-v0.3`
  - `publishers/mistral-ai/models/mistral@mistral-7b-instruct-v0.1`
  - `publishers/mistral-ai/models/mistral@mistral-nemo-instruct-2407`
- Deepseek
  - `publishers/deepseek-ai/models/deepseek-r1@deepseek-r1-distill-llama-8b`
