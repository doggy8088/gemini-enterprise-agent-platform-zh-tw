---
title: "從自訂訓練模型取得批次推論"
original_title: "Get batch inferences from a custom trained model"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/get-batch-predictions"
lastmod: "2026-11-20T00:25:38+00:00"
---

本頁說明如何從自訂訓練模型取得批次推論，您可以使用 Google Cloud 控制台或 Agent Platform API 進行操作。

如要發出批次推論請求，您需要指定 [輸入來源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/get-batch-predictions#input_data_requirements)與輸出位置（[Cloud Storage](https://docs.cloud.google.com/storage/docs/introduction.md.txt) 或 [BigQuery](https://docs.cloud.google.com/bigquery/docs/introduction.md.txt)），Gemini Enterprise Agent Platform 會將批次推論結果儲存在該位置。

## 限制與需求

取得批次推論時，請留意下列限制與需求：

- 為將處理時間降至最低，您的輸入與輸出位置必須位於同一區域或多區域。舉例來說，如果您的輸入位於 `us-central1`，輸出可以位於 `us-central1` 或 `US`，但不能位於 `europe-west4`。詳情請參閱 [Cloud Storage 位置](https://docs.cloud.google.com/storage/docs/locations.md.txt)與 [BigQuery 位置](https://docs.cloud.google.com/bigquery/docs/locations.md.txt)。
- 您的輸入與輸出也必須與模型位於同一區域或多區域。
- 與線上推論不同，批次推論工作不會 [自動擴縮](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/deployment.md.txt#scaling)。由於所有輸入資料在工作開始時就已確定，系統會在工作開始時將資料分區給每個副本。系統會使用 `starting_replica_count` 參數，`max_replica_count` 參數則會被忽略。
- BigQuery ML 模型並非自訂訓練模型。不過，在下列條件下，本頁資訊可用於從 BigQuery ML 模型取得批次推論：
  - BigQuery ML 模型必須已向 Gemini Enterprise Agent Platform Model Registry 註冊。
  - 若要使用 BigQuery 資料表做為輸入，您必須使用 Agent Platform API 將 [`InstanceConfig.instanceType`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.batchPredictionJobs.md.txt#instanceconfig) 設為 `"object"`。
- 載入批次推論模型約 40 分鐘後會逾時。如果您看到下列錯誤訊息，請改用較小的模型進行批次推論：`Error: model server never became ready. Please validate that your model file or container configuration are valid.`
- 自訂服務帳戶僅支援模型伺服器，不支援執行 Cloud Storage 與 BigQuery 資料讀寫作業的批次推論用戶端。

## 輸入資料需求

批次請求的輸入會指定要傳送至模型進行推論的項目。我們支援下列輸入格式：

> [!NOTE]
> **注意：** Gemini Enterprise Agent Platform 會在將您的輸入傳送至推論容器之前，先將其轉換為 JSON 執行個體。請確認您的容器接受如 [自訂容器需求](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/custom-container-requirements#inference) 中所述的執行個體。

> [!NOTE]
> **注意：** 對於 [PyTorch 預先建置容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/pre-built-containers#pytorch)，Gemini Enterprise Agent Platform 會在將每個執行個體傳送至容器之前，先將其包裝在 `data` 欄位中。這是因為 TorchServe 的預設處理常式預期每個執行個體都包裝在 `data` 欄位中。

### JSON Lines

使用 [JSON Lines](https://jsonlines.org/) 檔案指定要進行推論的輸入執行個體清單。請將檔案儲存在 Cloud Storage 儲存桶中。

**範例 1**

下列範例顯示一個 JSON Lines 檔案，其中每一行包含一個陣列：

```json
[1, 2, 3, 4]
[5, 6, 7, 8]
```

以下是傳送至容器的 HTTP 請求主體內容：

### 所有其他容器

```
{"instances": [ [1, 2, 3, 4], [5, 6, 7, 8] ]}
```

### PyTorch 容器

```
{"instances": [
{ "data": [1, 2, 3, 4] },
{ "data": [5, 6, 7, 8] } ]}
```

**範例 2**

下列範例顯示一個 JSON Lines 檔案，其中每一行包含一個物件。

```json
{ "values": [1, 2, 3, 4], "key": 1 }
{ "values": [5, 6, 7, 8], "key": 2 }
```

以下是傳送至容器的 HTTP 請求主體內容。請注意，所有容器收到的請求主體都相同。

```json
{"instances": [
  { "values": [1, 2, 3, 4], "key": 1 },
  { "values": [5, 6, 7, 8], "key": 2 }
]}
```

**範例 3**

對於 PyTorch 預先建置容器，請務必依照 TorchServe 預設處理常式的要求，將每個執行個體包裝在 `data` 欄位中；Gemini Enterprise Agent Platform 不會代您包裝執行個體。例如：

```json
{ "data": { "values": [1, 2, 3, 4], "key": 1 } }
{ "data": { "values": [5, 6, 7, 8], "key": 2 } }
```

以下是傳送至推論容器的 HTTP 請求主體內容：

```json
{"instances": [
  { "data": { "values": [1, 2, 3, 4], "key": 1 } },
  { "data": { "values": [5, 6, 7, 8], "key": 2 } }
]}
```

### TFRecord

將輸入執行個體儲存在 [TFRecord 格式](https://www.tensorflow.org/guide/data#consuming_tfrecord_data)中。您可以選擇使用 Gzip 壓縮 TFRecord 檔案。請將 TFRecord 檔案儲存在 Cloud Storage 儲存桶中。

Agent Platform 會將 TFRecord 檔案中的每個執行個體讀取為二進位資料，然後將執行個體 base64 編碼為只有一個名為 `b64` 的索引鍵的 JSON 物件。

以下是傳送至容器的 HTTP 請求主體內容：

### 所有其他容器

```
{"instances": [
{ "b64": "b64EncodedASCIIString" },
{ "b64": "b64EncodedASCIIString" } ]}
```

### PyTorch 容器

```
{"instances": [ { "data": {"b64": "b64EncodedASCIIString" } }, { "data": {"b64": "b64EncodedASCIIString" } }
]}
```

請確認您的容器知道如何解碼執行個體。

### CSV

在 CSV 檔案中，每一列指定一個輸入執行個體。第一列必須是標頭列。所有字串都必須以雙引號（"）括住。Agent Platform 不接受含有換行字元的儲存格值。未加引號的值會被讀取為浮點數。

下列範例顯示一個包含兩個輸入執行個體的 CSV 檔案：

```c#
"input1","input2","input3"
0.1,1.2,"cat1"
4.0,5.0,"cat2"
```

以下是傳送至容器的 HTTP 請求主體內容：

### 所有其他容器

```
{"instances": [ [0.1,1.2,"cat1"], [4.0,5.0,"cat2"] ]}
```

### PyTorch 容器

```
{"instances": [
{ "data": [0.1,1.2,"cat1"] },
{ "data": [4.0,5.0,"cat2"] } ]}
```

### 檔案清單

建立一個文字檔案，其中每一列都是檔案的 Cloud Storage URI。Agent Platform 會將每個檔案的內容讀取為二進位資料，然後將執行個體 base64 編碼為只有一個名為 `b64` 的索引鍵的 JSON 物件。

如果您打算使用 Google Cloud 控制台取得批次推論，請直接將檔案清單貼入 Google Cloud 控制台。否則，請將清單儲存在 Cloud Storage 儲存桶中。

下列範例顯示一個包含兩個輸入執行個體的檔案清單：

```text
gs://path/to/image/image1.jpg
gs://path/to/image/image2.jpg
```

以下是傳送至容器的 HTTP 請求主體內容：

### 所有其他容器

```
{ "instances": [
{ "b64": "b64EncodedASCIIString" },
{ "b64": "b64EncodedASCIIString" } ]}
```

### PyTorch 容器

```
{ "instances": [ { "data": { "b64": "b64EncodedASCIIString" } }, { "data": { "b64": "b64EncodedASCIIString" } }
]}
```

請確認您的容器知道如何解碼執行個體。

### BigQuery

請將 BigQuery 資料表指定為 `projectId.datasetId.tableId`。Agent Platform 會將資料表中的每一列轉換為 JSON 執行個體。

例如，如果您的資料表包含下列內容：

| 資料欄 1 | 資料欄 2 | 資料欄 3 |
|---|---|---|
| 1.0 | 3.0 | "Cat1" |
| 2.0 | 4.0 | "Cat2" |

以下是傳送至容器的 HTTP 請求主體內容：

### 所有其他容器

```
{"instances": [ [1.0,3.0,"cat1"], [2.0,4.0,"cat2"] ]}
```

### PyTorch 容器

```
{"instances": [
{ "data": [1.0,3.0,"cat1"] },
{ "data": [2.0,4.0,"cat2"] } ]}
```

以下是 BigQuery 資料類型轉換為 JSON 的方式：

| BigQuery 類型 | JSON 類型 | 範例值 |
|---|---|---|
| 字串 | 字串 | "abc" |
| 整數 | 整數 | 1 |
| 浮點數 | 浮點數 | 1.2 |
| 數值 | 浮點數 | 4925.000000000 |
| 布林值 | 布林值 | true |
| 時間戳記 | 字串 | "2019-01-01 23:59:59.999999+00:00" |
| 日期 | 字串 | "2018-12-31" |
| 時間 | 字串 | "23:59:59.999999" |
| 日期時間 | 字串 | "2019-01-01T00:00:00" |
| 記錄 | 物件 | { "A": 1,"B": 2} |
| 重複類型 | 陣列\[類型\] | \[1, 2\] |
| 巢狀記錄 | 物件 | {"A": {"a": 0}, "B": 1} |

## 分割資料

批次推論使用 MapReduce 將輸入分片給每個副本。為利用 MapReduce 功能，輸入應可分割。

Gemini Enterprise Agent Platform 會自動分割 **BigQuery**、**檔案清單**與 **JSON Lines** 輸入。

Gemini Enterprise Agent Platform 不會自動分割 **CSV** 檔案，因為它們本質上不適合分割。CSV 檔案中的資料列沒有自我描述性、沒有類型，且可能含有換行字元。對於講求輸送量的應用程式，我們建議不要使用 CSV 輸入。

對於 **TFRecord** 輸入，請務必將執行個體分割為較小的檔案，手動分割資料，並使用萬用字元將檔案傳遞給工作（例如 `gs://my-bucket/*.tfrecord`）。檔案數量至少應等於指定的副本數量。

## 篩選與轉換輸入資料

您可以透過在 [`BatchPredictionJob`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.batchPredictionJobs.md.txt) 請求中指定 [`instanceConfig`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.batchPredictionJobs.md.txt#instanceconfig)，篩選與轉換批次輸入。

**篩選**可讓您從推論請求中排除輸入資料中的特定欄位，或僅納入輸入資料中的欄位子集，而無需在推論容器中進行任何自訂前置處理或後置處理。當輸入資料檔案含有模型不需要的額外資料欄（例如索引鍵或其他資料）時，這項功能特別實用。

**轉換**可讓您以 JSON `array` 或 `object` 格式將執行個體傳送至容器。詳情請參閱 [`instanceType`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.batchPredictionJobs.md.txt#instanceconfig)。

例如，如果您的輸入資料表包含下列內容：

| customerId | col1 | col2 |
|---|---|---|
| 1001 | 1 | 2 |
| 1002 | 5 | 6 |

而您指定下列 `instanceConfig`：

```json
{
  "name": "batchJob1",
  ...
  "instanceConfig": {
    "excludedFields":["customerId"]
    "instanceType":"object"
  }
}
```

接著，推論請求中的執行個體會以 JSON 物件形式傳送，且 `customerId` 資料欄會被排除：

```json
{"col1":1,"col2":2}
{"col1":5,"col2":6}
```

請注意，指定下列 `instanceConfig` 也會產生相同的結果：

```json
{
  "name": "batchJob1",
  ...
  "instanceConfig": {
    "includedFields": ["col1","col2"]
    "instanceType":"object"
  }
}
```

如需瞭解如何使用特徵篩選器的示範，請參閱 [使用特徵篩選的自訂模型批次推論](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/prediction/custom_batch_prediction_feature_filter.ipynb) 筆記本。

## 請求批次推論

對於批次推論請求，您可以使用 Google Cloud 控制台或 Agent Platform API。視您提交的輸入項目數量而定，批次推論工作可能需要一些時間才能完成。

當您請求批次推論時，推論容器會以使用者提供的 [自訂服務帳戶](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/custom-service-account) 身分執行。讀寫作業（例如從資料來源讀取推論執行個體或寫入推論結果）則是使用 [Gemini Enterprise Agent Platform 服務代理](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/access-control#service-agents) 執行，該服務代理預設可存取 BigQuery 與 Cloud Storage。

### Google Cloud 控制台

使用 Google Cloud 控制台請求批次推論。

1. 在 Google Cloud 控制台的 Agent Platform 區段中，前往 **Batch predictions** 頁面。

[前往 Batch predictions 頁面](https://console.cloud.google.com/agent-platform/batch-predictions)

1. 按一下 **Create**，開啟 **New batch prediction** 視窗。

2. 在 **Define your batch prediction** 中，請完成下列步驟：

   1. 輸入批次推論的名稱。

   2. 在 **Model name** 中，選取要在此批次推論中使用的模型名稱。

   3. 在 **Select source** 中，選取適用於您的 [輸入資料](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/get-batch-predictions.md.txt#input_data_requirements) 的來源：

      - 如果您的輸入已格式化為 JSON Lines、CSV 或 TFRecord，請選取 **File on Cloud Storage (JSON Lines, CSV, TFRecord, TFRecord Gzip)**，然後在 **Source path** 欄位中指定您的輸入檔案。
      - 如果您使用檔案清單做為輸入，請選取 **Files on Cloud Storage (other)**，並將檔案清單貼入下列欄位。
      - 對於 BigQuery 輸入，請選取 **BigQuery path**。如果您選取 BigQuery 做為輸入，也必須選取 BigQuery 做為輸出，並使用 Google 管理的加密金鑰。客戶管理的加密金鑰 (CMEK) 不支援與 BigQuery 搭配做為輸入／輸出。
   4. 在 **Destination path** 欄位中，指定您希望 Agent Platform 儲存批次推論輸出的 Cloud Storage 目錄。

   5. 您可以選擇勾選 **Enable feature attributions for this model**，在批次推論回應中取得 [特徵歸因](https://docs.cloud.google.com/vertex-ai/docs/explainable-ai/overview.md.txt)。接著按一下 **Edit**，[設定解說設定](https://docs.cloud.google.com/vertex-ai/docs/explainable-ai/configuring-explanations)。（如果您先前已為模型設定解說設定，編輯解說設定為選用，否則為必要。）

   6. 指定批次推論工作的運算選項：**Number of compute nodes**、[**Machine type**](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/configure-compute.md.txt)，以及（選用）[**Accelerator type**](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/configure-compute.md.txt#gpus) 與 **Accelerator count**。

3. 選用：
   [**Model Monitoring**](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-monitoring/overview.md.txt) 批次推論分析功能目前處於 [預覽版](https://cloud.google.com/products/#product-launch-stages) 階段。請參閱 [先決條件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-monitoring/model-monitoring-batch-predictions.md.txt#prerequisites)，瞭解如何為批次推論工作新增偏斜偵測設定。

   1. 按一下切換按鈕，開啟 **Enable model monitoring for this batch prediction**。

   2. 選取 **Training data source**，輸入您選取的訓練資料來源的資料路徑或位置。

   3. 選用：在 **Alert thresholds** 下方，指定觸發快訊的臨界值。

   4. 在 **Notification emails** 中，輸入一或多個以逗號分隔的電子郵件地址，以便在模型超過快訊臨界值時接收快訊。

   5. 選用：在 **Notification channels** 中，新增 [Cloud Monitoring](https://docs.cloud.google.com/monitoring/support/notification-options.md.txt) 頻道，以便在模型超過快訊臨界值時接收快訊。您可以選取現有的 Cloud Monitoring 頻道，或按一下 **Manage notification channels** 建立新的頻道。Google Cloud 控制台支援 PagerDuty、Slack 與 Pub/Sub 通知頻道。

4. 按一下 **Create**。

### API


使用 Agent Platform API 傳送批次推論請求。請根據您用來取得批次推論的工具選取分頁。


<br />

### REST


在使用下列任何請求資料之前，請先進行以下替換：

- <var translate="no">LOCATION_ID</var>：儲存模型並執行批次預測工作的區域。例如 `us-central1`。

- <var translate="no">PROJECT_ID</var>:
  您的 [專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers).
  .

- <var translate="no">BATCH_JOB_NAME</var>：批次預測工作的顯示名稱。

- <var translate="no">MODEL_ID</var>：要用於進行預測的模型的 ID。

- <var translate="no">INPUT_FORMAT</var>：您的 [輸入資料格式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/get-batch-predictions#input_data_requirements)：`jsonl`、`csv`、`tf-record`、`tf-record-gzip` 或 `file-list`。

- <var translate="no">INPUT_URI</var>：輸入資料的 Cloud Storage URI，可以包含萬用字元。

- <var translate="no">OUTPUT_DIRECTORY</var>：您希望 Agent Platform 儲存輸出的目錄的 Cloud Storage URI。

- <var translate="no">MACHINE_TYPE</var>：此批次預測工作要使用的 [機器資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/configure-compute.md.txt)。

  您可以選擇性地 [設定 `machineSpec` 欄位](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/MachineSpec) 以 [使用加速器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/configure-compute#gpus)，但下列範例並未示範此做法。
- <var translate="no">BATCH_SIZE</var>：每個預測請求要傳送的執行個體數量；預設值為 64。增加批次大小可以提升輸送量，但也可能導致請求逾時。

- <var translate="no">STARTING_REPLICA_COUNT</var>：此批次預測工作的節點數量。


HTTP 方法與網址：

```
POST https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/batchPredictionJobs
```


請求 JSON 主體：

```
{
  "displayName": "BATCH_JOB_NAME",
  "model": "projects/PROJECT_ID/locations/LOCATION_ID/models/MODEL_ID",
  "inputConfig": {
    "instancesFormat": "INPUT_FORMAT",
    "gcsSource": {
      "uris": ["INPUT_URI"],
    },
  },
  "outputConfig": {
    "predictionsFormat": "jsonl",
    "gcsDestination": {
      "outputUriPrefix": "OUTPUT_DIRECTORY",
    },
  },
  "dedicatedResources" : {
    "machineSpec" : {
      "machineType": MACHINE_TYPE
    },
    "startingReplicaCount": STARTING_REPLICA_COUNT
  },
  "manualBatchTuningParameters": {
    "batch_size": BATCH_SIZE,
  }
}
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
     "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/batchPredictionJobs"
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
    -Uri "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/batchPredictionJobs" | Select-Object -Expand Content
```

您應該會收到類似以下的 JSON 回應：

```
{
  "name": "projects/PROJECT_NUMBER/locations/LOCATION_ID/batchPredictionJobs/BATCH_JOB_ID",
  "displayName": "BATCH_JOB_NAME 202005291958",
  "model": "projects/PROJECT_ID/locations/LOCATION_ID/models/MODEL_ID",
  "inputConfig": {
    "instancesFormat": "jsonl",
    "gcsSource": {
      "uris": [
        "INPUT_URI"
      ]
    }
  },
  "outputConfig": {
    "predictionsFormat": "jsonl",
    "gcsDestination": {
      "outputUriPrefix": "OUTPUT_DIRECTORY"
    }
  },
  "state": "JOB_STATE_PENDING",
  "createTime": "2020-05-30T02:58:44.341643Z",
  "updateTime": "2020-05-30T02:58:44.341643Z",
}
```

### Java


在試用此範例之前，請依照 [使用用戶端程式庫的 Agent Platform 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries) 中的 Java 設定指示操作。


詳情請參閱 [Agent Platform Java API 參考文件](https://docs.cloud.google.com/java/docs/reference/google-cloud-aiplatform/latest/com.google.cloud.aiplatform.v1)。


如要向 Agent Platform 進行驗證，請設定應用程式預設憑證。詳情請參閱

[為本機開發環境設定驗證](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt).

在下列範例中，請將 <var translate="no">PREDICTIONS_FORMAT</var> 替換為 `jsonl`。如要瞭解如何替換其他預留位置，請參閱本節的 `REST & CMD LINE` 分頁。

```java
import com.google.cloud.aiplatform.util.ValueConverter;
import com.google.cloud.aiplatform.v1.AcceleratorType;
import com.google.cloud.aiplatform.v1.BatchDedicatedResources;
import com.google.cloud.aiplatform.v1.BatchPredictionJob;
import com.google.cloud.aiplatform.v1.GcsDestination;
import com.google.cloud.aiplatform.v1.GcsSource;
import com.google.cloud.aiplatform.v1.JobServiceClient;
import com.google.cloud.aiplatform.v1.JobServiceSettings;
import com.google.cloud.aiplatform.v1.LocationName;
import com.google.cloud.aiplatform.v1.MachineSpec;
import com.google.cloud.aiplatform.v1.ModelName;
import com.google.protobuf.Value;
import java.io.IOException;

public class CreateBatchPredictionJobSample {

  public static void main(String[] args) throws IOException {
    // TODO(developer): Replace these variables before running the sample.
    String project = "PROJECT";
    String displayName = "DISPLAY_NAME";
    String modelName = "MODEL_NAME";
    String instancesFormat = "INSTANCES_FORMAT";
    String gcsSourceUri = "GCS_SOURCE_URI";
    String predictionsFormat = "PREDICTIONS_FORMAT";
    String gcsDestinationOutputUriPrefix = "GCS_DESTINATION_OUTPUT_URI_PREFIX";
    createBatchPredictionJobSample(
        project,
        displayName,
        modelName,
        instancesFormat,
        gcsSourceUri,
        predictionsFormat,
        gcsDestinationOutputUriPrefix);
  }

  static void createBatchPredictionJobSample(
      String project,
      String displayName,
      String model,
      String instancesFormat,
      String gcsSourceUri,
      String predictionsFormat,
      String gcsDestinationOutputUriPrefix)
      throws IOException {
    JobServiceSettings settings =
        JobServiceSettings.newBuilder()
            .setEndpoint("us-central1-aiplatform.googleapis.com:443")
            .build();
    String location = "us-central1";

    // Initialize client that will be used to send requests. This client only needs to be created
    // once, and can be reused for multiple requests. After completing all of your requests, call
    // the "close" method on the client to safely clean up any remaining background resources.
    try (JobServiceClient client = JobServiceClient.create(settings)) {

      // Passing in an empty Value object for model parameters
      Value modelParameters = ValueConverter.EMPTY_VALUE;

      GcsSource gcsSource = GcsSource.newBuilder().addUris(gcsSourceUri).build();
      BatchPredictionJob.InputConfig inputConfig =
          BatchPredictionJob.InputConfig.newBuilder()
              .setInstancesFormat(instancesFormat)
              .setGcsSource(gcsSource)
              .build();
      GcsDestination gcsDestination =
          GcsDestination.newBuilder().setOutputUriPrefix(gcsDestinationOutputUriPrefix).build();
      BatchPredictionJob.OutputConfig outputConfig =
          BatchPredictionJob.OutputConfig.newBuilder()
              .setPredictionsFormat(predictionsFormat)
              .setGcsDestination(gcsDestination)
              .build();
      MachineSpec machineSpec =
          MachineSpec.newBuilder()
              .setMachineType("n1-standard-2")
              .setAcceleratorType(AcceleratorType.NVIDIA_TESLA_T4)
              .setAcceleratorCount(1)
              .build();
      BatchDedicatedResources dedicatedResources =
          BatchDedicatedResources.newBuilder()
              .setMachineSpec(machineSpec)
              .setStartingReplicaCount(1)
              .setMaxReplicaCount(1)
              .build();
      String modelName = ModelName.of(project, location, model).toString();
      BatchPredictionJob batchPredictionJob =
          BatchPredictionJob.newBuilder()
              .setDisplayName(displayName)
              .setModel(modelName)
              .setModelParameters(modelParameters)
              .setInputConfig(inputConfig)
              .setOutputConfig(outputConfig)
              .setDedicatedResources(dedicatedResources)
              .build();
      LocationName parent = LocationName.of(project, location);
      BatchPredictionJob response = client.createBatchPredictionJob(parent, batchPredictionJob);
      System.out.format("response: %s\n", response);
      System.out.format("\tName: %s\n", response.getName());
    }
  }
}
```

### Python

如要瞭解如何安裝或更新 Vertex AI SDK for Python，請參閱 [安裝 Vertex AI SDK for Python](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk)。

詳情請參閱 [Python API 參考文件](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest.md.txt).

    def create_batch_prediction_job_dedicated_resources_sample(
        project: str,
        location: str,
        model_resource_name: str,
        job_display_name: str,
        gcs_source: Union[str, Sequence[str]],
        gcs_destination: str,
        instances_format: str = "jsonl",
        machine_type: str = "n1-standard-2",
        accelerator_count: int = 1,
        accelerator_type: Union[str, aiplatform_v1.AcceleratorType] = "NVIDIA_TESLA_K80",
        starting_replica_count: int = 1,
        sync: bool = True,
    ):
        aiplatform.init(project=project, location=location)

        my_model = aiplatform.Model(model_resource_name)

        batch_prediction_job = my_model.batch_predict(
            job_display_name=job_display_name,
            gcs_source=gcs_source,
            gcs_destination_prefix=gcs_destination,
            instances_format=instances_format,
            machine_type=machine_type,
            accelerator_count=accelerator_count,
            accelerator_type=accelerator_type,
            starting_replica_count=starting_replica_count,
            sync=sync,
        )

        batch_prediction_job.wait()

        print(batch_prediction_job.display_name)
        print(batch_prediction_job.resource_name)
        print(batch_prediction_job.state)
        return batch_prediction_job

<br />

#### BigQuery

上述 REST 範例使用 Cloud Storage 做為來源與目的地。若要改用 BigQuery，請進行下列變更：

- 請將 `inputConfig` 欄位變更為下列內容：

  ```json
  "inputConfig": {
     "instancesFormat": "bigquery",
     "bigquerySource": {
        "inputUri": "bq://SOURCE_PROJECT_ID.SOURCE_DATASET_NAME.SOURCE_TABLE_NAME"
     }
  }
  ```
- 請將 `outputConfig` 欄位變更為下列內容：

  ```json
  "outputConfig": {
     "predictionsFormat":"bigquery",
     "bigqueryDestination":{
        "outputUri": "bq://DESTINATION_PROJECT_ID.DESTINATION_DATASET_NAME.DESTINATION_TABLE_NAME"
     }
   }
  ```
- 請替換以下項目：

  - <var translate="no">`SOURCE_PROJECT_ID`</var>：來源 Google Cloud 專案的 ID
  - <var translate="no">`SOURCE_DATASET_NAME`</var>：來源 BigQuery 資料集的名稱
  - <var translate="no">`SOURCE_TABLE_NAME`</var>：BigQuery 來源資料表的名稱
  - <var translate="no">`DESTINATION_PROJECT_ID`</var>：目的地 Google Cloud 專案的 ID
  - <var translate="no">`DESTINATION_DATASET_NAME`</var>：目的地 BigQuery 資料集的名稱
  - <var translate="no">`DESTINATION_TABLE_NAME`</var>：BigQuery 目的地資料表的名稱

#### 特徵重要性

如果您希望推論傳回特徵重要性值，請將 `generateExplanation` 屬性設為 `true`。請注意，*預測*模型不支援特徵重要性，因此您無法將其納入批次推論請求。

特徵重要性（有時稱為 *特徵歸因*）是 [Vertex Explainable AI](https://docs.cloud.google.com/vertex-ai/docs/explainable-ai/overview.md.txt) 的一部分。

<br />

只有在您已 [為 `Model` 設定解說功能](https://docs.cloud.google.com/vertex-ai/docs/explainable-ai/configuring-explanations)，或在 `BatchPredictionJob` 中指定 [`explanationSpec` 欄位](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.batchPredictionJobs.md.txt#BatchPredictionJob.FIELDS.explanation_spec) 的情況下，才能將 `generateExplanation` 設為 `true`。

### 選擇機器類型與副本數量

增加副本數量進行水平擴充，比使用較大的機器類型更能線性且可預測地提升輸送量。

一般來說，我們建議您為工作指定盡可能小的機器類型，並增加副本數量。

基於成本效益考量，我們建議您選擇副本數量，讓批次推論工作至少執行 10 分鐘。這是因為計費方式為每個副本節點每小時計費，其中包含每個副本啟動約需 5 分鐘的時間。只處理幾秒鐘就關閉並不符合成本效益。

一般而言，對於數千個執行個體，我們建議 `starting_replica_count` 為數十個；對於數百萬個執行個體，我們建議 `starting_replica_count` 為數百個。您也可以使用下列公式估算副本數量：

`N / (T * (60 / Tb))`

其中：

- **N：** 工作中的批次數量。例如，100 萬個執行個體 / 100 批次大小 = 10,000 個批次。
- **T**：批次推論工作的預期時間。例如 10 分鐘。
- **Tb**：副本處理單一批次所需的時間（以秒為單位）。例如，在 2 核心機器類型上，每批次 1 秒。

在我們的範例中，10,000 個批次 /（10 分鐘 \*（60 / 1 秒））無條件進位為 17 個副本。

這些建議都只是約略的指引，不一定能為每個模型帶來最佳輸送量，也不一定能精確估算處理時間與費用，也不一定能為每個情境兼顧成本與輸送量的最佳取捨。請將其視為合理的起點，並視需要進行調整。如要衡量模型的輸送量等特性，請執行 [尋找理想的機器類型](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/community/vertex_endpoints/find_ideal_machine_type/find_ideal_machine_type.ipynb) 筆記本。

#### GPU 或 TPU 加速機器

請遵循上述指引（同樣適用於僅使用 CPU 的模型），並留意下列額外考量事項：

- 您可能需要更多 CPU 與 GPU（例如用於資料前置處理）。
- GPU 機器類型需要較長的啟動時間（10 分鐘），因此您可能希望將批次推論工作的目標時間拉長（例如至少 20 分鐘而非 10 分鐘），讓產生推論所花的時間與費用占合理比例。

### 擷取批次推論結果

批次推論工作完成後，推論輸出會儲存在您在請求中指定的 Cloud Storage 儲存桶或 BigQuery 位置。

### 批次推論結果範例

輸出資料夾包含一組 JSON Lines 檔案。

檔案名稱為 `{gcs_path}/prediction.results-{file_number}-of-{number_of_files_generated}`。由於批次推論的分散式特性，檔案數量並不固定。

檔案中的每一行對應輸入的一個執行個體，並包含下列索引鍵-值組合：

- `prediction`：包含容器傳回的值。
- `instance`：對於檔案清單，包含 Cloud Storage URI。對於所有其他輸入格式，包含在 HTTP 請求主體中傳送至容器的值。

#### 範例 1

如果 HTTP 請求包含：

```json
{
  "instances": [
    [1, 2, 3, 4],
    [5, 6, 7, 8]
]}
```

而容器傳回：

```json
{
  "predictions": [
    [0.1,0.9],
    [0.7,0.3]
  ],
}
```

則 JSON Lines 輸出檔案為：

```json
{ "instance": [1, 2, 3, 4], "prediction": [0.1,0.9]}
{ "instance": [5, 6, 7, 8], "prediction": [0.7,0.3]}
```

#### 範例 2

如果 HTTP 請求包含：

```json
{
  "instances": [
    {"values": [1, 2, 3, 4], "key": 1},
    {"values": [5, 6, 7, 8], "key": 2}
]}
```

而容器傳回：

```json
{
  "predictions": [
    {"result":1},
    {"result":0}
  ],
}
```

則 JSON Lines 輸出檔案為：

```json
{ "instance": {"values": [1, 2, 3, 4], "key": 1}, "prediction": {"result":1}}
{ "instance": {"values": [5, 6, 7, 8], "key": 2}, "prediction": {"result":0}}
```

### 使用者導向端點

> [!WARNING]
>
> **Preview
> --- User-facing endpoints for batch inference**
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

為提升可觀測性並減少需要管理的配額數量，模型伺服器以使用者導向的 Agent Platform 端點形式提供。設定下列任一功能會導致模型部署至使用者導向的端點：

- 共用預留資源
- Spot VM
- Flex-start VM

## 使用 Explainable AI

我們不建議對大量資料執行 [特徵式解說](https://docs.cloud.google.com/vertex-ai/docs/explainable-ai/overview.md.txt#feature-based)。這是因為根據可能的特徵值組合，每個輸入都可能擴散為數千個請求，導致處理時間與費用大幅增加。一般而言，少量資料集就足以瞭解特徵重要性。

批次推論不支援 [範例式解說](https://docs.cloud.google.com/vertex-ai/docs/explainable-ai/overview.md.txt#example-based)。

## 筆記本

> [!NOTE]
> 如需瞭解詳情，請在下列其中一個環境中執行「Custom model batch prediction with feature filtering」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)在 Colab 中開啟](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/prediction/custom_batch_prediction_feature_filter.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)在 Colab Enterprise 中開啟](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fprediction%2Fcustom_batch_prediction_feature_filter.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)在 Agent Platform Workbench 中開啟](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/vertex-ai-samples/main/notebooks/official/prediction/custom_batch_prediction_feature_filter.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/prediction/custom_batch_prediction_feature_filter.ipynb)

## 後續步驟

- 瞭解 [推論的運算資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/configure-compute)。
- 瞭解如何 [搭配 Agent Platform 批次推論使用預留資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/use-reservations-batch)。
