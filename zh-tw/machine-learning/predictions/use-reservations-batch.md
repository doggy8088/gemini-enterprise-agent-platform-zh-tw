---
title: "使用預留執行批次推論"
original_title: "Use Reservations Batch"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/use-reservations-batch"
lastmod: "2026-11-20T00:25:24+00:00"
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


本文件說明如何使用
[Compute Engine 預留](https://docs.cloud.google.com/compute/docs/instances/reservations-overview.md.txt)
來確保您的批次推論工作有必要的虛擬機器 (VM) 資源可供執行。


預留是 Compute Engine 的一項功能。它們可協助確保您在需要時，能取得具有相同硬體（記憶體與 vCPU）及選用資源（CPU、GPU、TPU 和本機 SSD 磁碟）的 VM 資源。


建立預留時，Compute Engine 會驗證指定區域中是否有所要求的容量。如果有，Compute Engine 便會保留這些資源、建立預留，接著會發生以下情況：

- 您可以立即使用預留的資源，這些資源會一直保留，直到您刪除預留為止。
- 在預留刪除之前，您需按與執行中 VM 相同的隨需費率支付預留資源的費用，包含任何適用的折扣。使用預留的 VM 不會另外收費。您只需支付預留以外的資源費用，例如磁碟或 IP 位址。詳情請參閱[預留計費方式](https://docs.cloud.google.com/compute/docs/instances/reservations-overview#reservation-billing)。

## 限制與需求


將 Compute Engine 預留搭配 Agent Platform 使用時，請考量下列限制與需求：

- Agent Platform 只能將預留用於 [CPU](https://docs.cloud.google.com/compute/docs/cpu-platforms.md.txt)、[GPU VM](https://docs.cloud.google.com/compute/docs/gpus.md.txt) 或 [TPU](https://docs.cloud.google.com/tpu/docs/intro-to-tpu.md.txt)（[預覽版](https://cloud.google.com/products#product-launch-stages)）。
- Agent Platform 無法使用已[手動附加本機 SSD 磁碟](https://docs.cloud.google.com/compute/docs/disks/local-ssd.md.txt#lssd_disk_options)的 VM 預留。
- 將 Compute Engine 預留搭配 Agent Platform 使用時，僅支援 Gemini Enterprise Agent Platform 無伺服器訓練、推論，以及 [Gemini Enterprise Agent Platform Workbench](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/reservations.md.txt)（預覽版）。
- 預留的 VM 屬性必須與您的 Agent Platform 工作負載完全相符，才能使用該預留。例如，如果預留指定了 `a2-ultragpu-8g` 機器類型，則只有在 Agent Platform 工作負載也使用 `a2-ultragpu-8g` 機器類型時，才能使用該預留。請參閱[需求](https://docs.cloud.google.com/compute/docs/instances/reservations-overview.md.txt#requirements)。
- 如要使用 GPU VM 或 TPU 的共用預留，您必須使用擁有該預留的專案，或是已與其共用該預留的使用專案來使用它。請參閱[共用預留的運作方式](https://docs.cloud.google.com/compute/docs/instances/reservations-overview.md.txt#how-shared-reservations-work)。
- 如要使用 `SPECIFIC_RESERVATION` 預留，請將 [Compute Viewer](https://docs.cloud.google.com/iam/docs/roles-permissions/compute.md.txt#compute.viewer) IAM 角色授予擁有預留的專案中的 Agent Platform 服務帳戶 (`service-${PROJECT_NUMBER}@gcp-sa-aiplatform.iam.gserviceaccount.com`，其中 <var translate="no">PROJECT_NUMBER</var> 是使用該預留的專案的專案編號）。
- 搭配 Agent Platform 批次推論使用 Compute Engine 預留時，不支援下列服務與功能：

  - Federal Risk and Authorization Management Program (FedRAMP) 合規性

## 計費

使用 Compute Engine 預留時，系統會向您收取下列費用：

- Compute Engine 資源的 Compute Engine 定價，包含任何適用的承諾使用折扣 (CUD)。請參閱 [Compute Engine 定價](https://cloud.google.com/compute/all-pricing)。
- 除了基礎架構使用量之外，還需支付 Agent Platform 批次推論管理費用。請參閱[推論定價](https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing#prediction-prices)。

## 開始之前

- 參閱預留的[需求](https://docs.cloud.google.com/compute/docs/instances/reservations-overview.md.txt#requirements)與[限制](https://docs.cloud.google.com/compute/docs/instances/reservations-overview.md.txt#restrictions)。
- 參閱共用預留的[配額需求](https://docs.cloud.google.com/compute/docs/instances/reservations-overview#requirements-shared-reservations)與[限制](https://docs.cloud.google.com/compute/docs/instances/reservations-overview.md.txt#restrictions-shared-reservations)。

## 允許使用預留


在使用 CPU、GPU VM 或 TPU 的預留之前，您必須將其
[共用政策](https://docs.cloud.google.com/compute/docs/instances/reservations-overview.md.txt#sharing-policy)設定為允許
Agent Platform 使用該預留。您可以透過下列其中一種方法進行設定：

- [建立預留時允許使用](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/use-reservations-batch.md.txt#allow-new-reservation)
- [在現有預留中允許使用](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/use-reservations-batch.md.txt#allow-existing-reservation)

<br />

### 建立預留時允許使用


建立 GPU VM 的
[單一專案](https://docs.cloud.google.com/compute/docs/instances/reservations-single-project.md.txt)或
[共用預留](https://docs.cloud.google.com/compute/docs/instances/reservations-shared.md.txt)時，您可以
允許 Agent Platform 使用該預留，方式如下：

- 如果您使用 Google Cloud 控制台，請在 **Google Cloud services** 區段中選取 **Share reservation**。
- 如果您使用 Google Cloud CLI，請加入設為 `ALLOW_ALL` 的 `--reservation-sharing-policy` 旗標。
- 如果您使用 REST API，請在請求主體中加入設為 `ALLOW_ALL` 的 `serviceShareType` 欄位。

<br />

### 允許使用現有預留

只有在預留的開始時間之後，您才能修改 GPU VM 或 TPU 的自動建立預留，以供未來的預留使用。

如要允許 Agent Platform 使用現有預留，請使用下列其中一種方法：

- [修改 GPU VM 的
  預留](https://docs.cloud.google.com/compute/docs/instances/reservations-modify#modify-sharing-policy)
- [修改 TPU 的預留](https://docs.cloud.google.com/tpu/docs/share-reservation.md.txt#share-with-vertex)

<br />

## 驗證預留已使用

如要驗證預留正在使用中，請參閱 Compute Engine 說明文件中的[驗證預留使用情形](https://docs.cloud.google.com/compute/docs/instances/reservations-consume.md.txt#verify-consumption)。

## 使用預留取得批次推論

如要建立使用 GPU VM 的 Compute Engine 預留的批次推論請求，您可以使用 REST API，並
選擇 Cloud Storage 或 BigQuery 做為來源與目的地。

### Cloud Storage


使用任何請求資料之前，
請先進行下列替換：

- <var translate="no">LOCATION_ID</var>：模型儲存位置及批次預測工作執行的區域。例如 `us-central1`。

- <var translate="no">PROJECT_ID</var>：建立預留的專案。如要使用其他專案的共用預留，您必須將該預留共用給該專案。詳情請參閱
  [修改共用預留中的使用專案](https://docs.cloud.google.com/compute/docs/instances/reservations-modify.md.txt#modifying-consumer-projects-shared-reservation)。

- <var translate="no">BATCH_JOB_NAME</var>：批次預測工作的顯示名稱。

- <var translate="no">MODEL_ID</var>：用於進行預測的模型的 ID。

- <var translate="no">INPUT_FORMAT</var>：[輸入資料的格式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/use-reservations-batch#input_data_requirements)：`jsonl`、`csv`、`tf-record`、`tf-record-gzip` 或 `file-list`。

- <var translate="no">INPUT_URI</var>：輸入資料的 Cloud Storage URI。可包含萬用字元。

- <var translate="no">OUTPUT_DIRECTORY</var>：您希望 Agent Platform 儲存輸出的目錄的 Cloud Storage URI。

- <var translate="no">MACHINE_TYPE</var>：要用於此批次預測工作的[機器資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/configure-compute.md.txt)。

- <var translate="no">ACCELERATOR_TYPE</var>：要附加至機器的加速器類型。如需瞭解各機器類型支援的 GPU 類型，請參閱
  [用於運算工作負載的 GPU](https://docs.cloud.google.com/compute/docs/gpus.md.txt#gpus_for_compute_workloads)。

- <var translate="no">ACCELERATOR_COUNT</var>：要附加至機器的加速器數量。

-
  <var translate="no">RESERVATION_AFFINITY_TYPE</var>：必須是 `ANY`、`SPECIFIC_RESERVATION` 或 `NONE`。

  - `ANY` 表示您的 `customJob` 的 VM 可以自動使用任何屬性相符的預留。
  - `SPECIFIC_RESERVATION` 表示您的 `customJob` 的 VM 只能使用 VM 依名稱特別指定的預留。
  - `NONE` 表示您的 `customJob` 的 VM 無法使用任何預留。指定 `NONE` 與省略預留親和性規格的效果相同。
- <var translate="no">BATCH_SIZE</var>：要在每個預測請求中傳送的執行個體數量；預設值為 64。增加批次大小可以提高輸送量，但也可能導致請求逾時。

- <var translate="no">STARTING_REPLICA_COUNT</var>：此批次預測工作使用的節點數量。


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
      "machineType": MACHINE_TYPE,
      "acceleratorType": "ACCELERATOR_TYPE",
      "acceleratorCount": ACCELERATOR_COUNT,
      "reservationAffinity": {
        "reservationAffinityType": "RESERVATION_AFFINITY_TYPE",
        "key": "compute.googleapis.com/reservation-name",
        "values": [
          "projects/PROJECT_ID/zones/ZONE/reservations/RESERVATION_NAME"
        ]
      }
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
> **注意：**下列指令假設您已使用使用者帳戶執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) ，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)，系統會自動將您登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，
並執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/batchPredictionJobs"
```

#### PowerShell

> [!NOTE]
> **注意：**下列指令假設您已使用使用者帳戶執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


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
    -Uri "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/batchPredictionJobs" | Select-Object -Expand Content
```

您應該會收到類似下列的 JSON 回應：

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

<br />

### BigQuery


使用任何請求資料之前，
請先進行下列替換：

- <var translate="no">LOCATION_ID</var>：模型儲存位置及批次預測工作執行的區域。例如 `us-central1`。

- <var translate="no">PROJECT_ID</var>：建立預留的專案。如要使用其他專案的共用預留，您必須將該預留共用給該專案。詳情請參閱
  [修改共用預留中的使用專案](https://docs.cloud.google.com/compute/docs/instances/reservations-modify.md.txt#modifying-consumer-projects-shared-reservation)。

- <var translate="no">BATCH_JOB_NAME</var>：批次預測工作的顯示名稱。

- <var translate="no">MODEL_ID</var>：用於進行預測的模型的 ID。

- <var translate="no">INPUT_PROJECT_ID</var>：您要取得資料的 Google Cloud 專案的 ID。

- <var translate="no">INPUT_DATASET_NAME</var>：您要取得資料的 BigQuery 資料集名稱。

- <var translate="no">INPUT_TABLE_NAME</var>：您要取得資料的 BigQuery 資料表名稱。

- <var translate="no">OUTPUT_PROJECT_ID</var>：您要儲存輸出的 Google Cloud 專案的 ID。

- <var translate="no">OUTPUT_DATASET_NAME</var>：您要儲存輸出的目的地 BigQuery 資料集名稱。

- <var translate="no">OUTPUT_TABLE_NAME</var>：您要儲存輸出的目的地 BigQuery 資料表名稱。

- <var translate="no">MACHINE_TYPE</var>：要用於此批次預測工作的[機器資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/configure-compute.md.txt)。

- <var translate="no">ACCELERATOR_TYPE</var>：要附加至機器的加速器類型。如需瞭解各機器類型支援的 GPU 類型，請參閱
  [用於運算工作負載的 GPU](https://docs.cloud.google.com/compute/docs/gpus.md.txt#gpus_for_compute_workloads)。

- <var translate="no">ACCELERATOR_COUNT</var>：要附加至機器的加速器數量。

-
  <var translate="no">RESERVATION_AFFINITY_TYPE</var>：必須是 `ANY`、`SPECIFIC_RESERVATION` 或 `NONE`。

  - `ANY` 表示您的 `customJob` 的 VM 可以自動使用任何屬性相符的預留。
  - `SPECIFIC_RESERVATION` 表示您的 `customJob` 的 VM 只能使用 VM 依名稱特別指定的預留。
  - `NONE` 表示您的 `customJob` 的 VM 無法使用任何預留。指定 `NONE` 與省略預留親和性規格的效果相同。
- <var translate="no">BATCH_SIZE</var>：要在每個預測請求中傳送的執行個體數量；預設值為 64。增加批次大小可以提高輸送量，但也可能導致請求逾時。

- <var translate="no">STARTING_REPLICA_COUNT</var>：此批次預測工作使用的節點數量。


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
    "instancesFormat": "bigquery",
    "bigquerySource": {
      "inputUri": "bq://INPUT_PROJECT_ID.INPUT_DATASET_NAME.INPUT_TABLE_NAME"
    },
  },
  "outputConfig": {
    "predictionsFormat":"bigquery",
    "bigqueryDestination":{
      "outputUri": "bq://OUTPUT_PROJECT_ID.OUTPUT_DATASET_NAME.OUTPUT_TABLE_NAME"
    }
  },
  "dedicatedResources" : {
    "machineSpec" : {
      "machineType": MACHINE_TYPE,
      "acceleratorType": "ACCELERATOR_TYPE",
      "acceleratorCount": ACCELERATOR_COUNT,
      "reservationAffinity": {
        "reservationAffinityType": "RESERVATION_AFFINITY_TYPE",
        "key": "compute.googleapis.com/reservation-name",
        "values": [
          "projects/PROJECT_ID/zones/ZONE/reservations/RESERVATION_NAME"
        ]
      }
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
> **注意：**下列指令假設您已使用使用者帳戶執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) ，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)，系統會自動將您登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，
並執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/batchPredictionJobs"
```

#### PowerShell

> [!NOTE]
> **注意：**下列指令假設您已使用使用者帳戶執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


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
    -Uri "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/batchPredictionJobs" | Select-Object -Expand Content
```

您應該會收到類似下列的 JSON 回應：

```
{
  "name": "projects/PROJECT_NUMBER/locations/LOCATION_ID/batchPredictionJobs/BATCH_JOB_ID",
  "displayName": "BATCH_JOB_NAME 202005291958",
  "model": "projects/PROJECT_ID/locations/LOCATION_ID/models/MODEL_ID",
  "inputConfig": {
    "instancesFormat": "jsonl",
    "bigquerySource": {
      "uris": [
        "INPUT_URI"
      ]
    }
  },
  "outputConfig": {
    "predictionsFormat": "jsonl",
    "bigqueryDestination": {
      "outputUri": "OUTPUT_URI"
    }
  },
  "state": "JOB_STATE_PENDING",
  "createTime": "2020-05-30T02:58:44.341643Z",
  "updateTime": "2020-05-30T02:58:44.341643Z",
}
```

<br />

### 擷取批次推論結果

批次推論工作完成後，推論輸出會儲存在您在請求中指定的
Cloud Storage 值區或 BigQuery 位置。

## 後續步驟

- 進一步瞭解 [Compute Engine 區域資源的預留](https://docs.cloud.google.com/compute/docs/instances/reservations-overview)。
- 瞭解如何[搭配 Agent Platform 線上推論使用預留](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/use-reservations)。
- 瞭解如何[搭配 Agent Platform 訓練使用預留](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/use-reservations)。
- 瞭解如何[查看預留](https://docs.cloud.google.com/compute/docs/instances/reservations-view.md.txt)。
- 瞭解如何[監控預留使用情形](https://docs.cloud.google.com/compute/docs/instances/reservations-monitor).
