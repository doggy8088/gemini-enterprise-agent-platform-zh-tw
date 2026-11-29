---
title: "使用預留項目"
original_title: "Use reservations"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/use-reservations"
lastmod: "2026-11-20T00:25:09+00:00"
---

本文件說明如何使用
[Compute Engine 預留項目](https://docs.cloud.google.com/compute/docs/instances/reservations-overview.md.txt)，高度確保您的無伺服器訓練工作具備執行所需的虛擬機器 (VM) 資源。


預留項目是 Compute Engine 的一項功能。它們有助於確保您隨時都有可用的資源，可以使用相同的硬體（記憶體和 vCPU）和選用資源（CPU、GPU、TPU 和本機 SSD 磁碟）建立 VM。


建立預留項目時，Compute Engine 會驗證指定區域中是否有可用的請求容量。如果有的話，Compute Engine 會預留資源、建立預留項目，並發生下列情況：

- 您可以立即使用預留的資源，而且這些資源會持續可用，直到您刪除預留項目為止。
- 在刪除預留項目之前，您需要按照與執行中 VM 相同的隨需費率支付預留資源的費用，包括任何適用的折扣。使用預留項目的 VM 不會產生額外費用。您只需支付預留項目以外的資源費用，例如磁碟或 IP 位址。詳情請參閱[預留項目的定價](https://docs.cloud.google.com/compute/docs/instances/reservations-overview#reservation-billing)。

## 限制與需求


在 Agent Platform 中使用 Compute Engine 預留項目時，請考量下列限制與需求：

- Agent Platform 只能將預留項目用於 [CPU](https://docs.cloud.google.com/compute/docs/cpu-platforms.md.txt)、[GPU VM](https://docs.cloud.google.com/compute/docs/gpus.md.txt) 或 [TPU](https://docs.cloud.google.com/tpu/docs/intro-to-tpu.md.txt)（[Preview](https://cloud.google.com/products#product-launch-stages)）。
- Agent Platform 無法使用已[手動附加本機 SSD 磁碟](https://docs.cloud.google.com/compute/docs/disks/local-ssd.md.txt#lssd_disk_options)的 VM 的預留項目。
- 在 Agent Platform 中使用 Compute Engine 預留項目時，僅支援無伺服器訓練、推論和 [Gemini Enterprise Agent Platform Workbench](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/reservations.md.txt)（Preview）。
- 預留項目的 VM 屬性必須與您的 Agent Platform 工作負載完全相符，才能使用預留項目。例如，如果預留項目指定 `a2-ultragpu-8g` 機器類型，那麼只有在 Agent Platform 工作負載也使用 `a2-ultragpu-8g` 機器類型的情況下，才能使用該預留項目。請參閱[需求](https://docs.cloud.google.com/compute/docs/instances/reservations-overview.md.txt#requirements)。
- 如要使用 GPU VM 或 TPU 的共用預留項目，您必須使用擁有者專案或與其共用預留項目的取用者專案來使用該預留項目。請參閱[共用預留項目的運作方式](https://docs.cloud.google.com/compute/docs/instances/reservations-overview.md.txt#how-shared-reservations-work)。
- 為支援 Agent Platform 部署的定期更新，建議您為每個並行部署至少再增加 1 部 VM。
- 動態工作負載排程器的 Flex Start 和[在持續性資源上執行訓練工作](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/persistent-resource-train)都受支援，除非在 Agent Platform 訓練中使用 Compute Engine 預留項目。

## 計費

使用 Compute Engine 預留項目時，系統會向您收取下列費用：

- Compute Engine 資源的 Compute Engine 定價，包括任何適用的承諾使用折扣 (CUD)。請參閱 [Compute Engine 定價](https://cloud.google.com/compute/all-pricing)。
- 除了基礎架構用量之外，還有 Agent Platform 無伺服器訓練管理費。請參閱[自訂訓練模型定價](https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing#custom-trained_models)。

## 開始之前

- 請查看預留項目的[需求](https://docs.cloud.google.com/compute/docs/instances/reservations-overview.md.txt#requirements)和[限制](https://docs.cloud.google.com/compute/docs/instances/reservations-overview.md.txt#restrictions)。
- 請查看共用預留項目的[配額需求](https://docs.cloud.google.com/compute/docs/instances/reservations-overview#requirements-shared-reservations)和[限制](https://docs.cloud.google.com/compute/docs/instances/reservations-overview.md.txt#restrictions-shared-reservations)。

## 允許使用預留項目


在使用 CPU、GPU VM 或 TPU 的預留項目之前，您必須將其[共用政策](https://docs.cloud.google.com/compute/docs/instances/reservations-overview.md.txt#sharing-policy)設為允許 Agent Platform 使用預留項目。如要這麼做，請使用下列其中一種方法：

- [在建立預留項目時允許使用](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/use-reservations.md.txt#allow-new-reservation)
- [在現有預留項目中允許使用](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/use-reservations.md.txt#allow-existing-reservation)

<br />

### 在建立預留項目時允許使用


建立 GPU VM 的[單一專案](https://docs.cloud.google.com/compute/docs/instances/reservations-single-project.md.txt)或[共用預留項目](https://docs.cloud.google.com/compute/docs/instances/reservations-shared.md.txt)時，您可以按照下列方式允許 Agent Platform 使用預留項目：

- 如果您使用 Google Cloud 控制台，請在「Google Cloud 服務」部分中選取「共用預留項目」。
- 如果您使用 Google Cloud CLI，請加入設為 `ALLOW_ALL` 的 `--reservation-sharing-policy` 旗標。
- 如果您使用 REST API，請在請求主體中加入設為 `ALLOW_ALL` 的 `serviceShareType` 欄位。

<br />

### 允許使用現有預留項目

您可以在預留項目開始時間之後，修改 GPU VM 或 TPU 的自動建立預留項目，以供日後預留使用。

如要允許 Agent Platform 使用現有預留項目，請使用下列其中一種方法：

- [修改 GPU VM 的預留項目](https://docs.cloud.google.com/compute/docs/instances/reservations-modify#modify-sharing-policy)
- [修改 TPU 的預留項目](https://docs.cloud.google.com/tpu/docs/share-reservation.md.txt#share-with-vertex)

<br />

## 驗證預留項目是否已使用

如要驗證預留項目是否正在使用，請參閱 Compute Engine 文件中的[驗證預留項目使用情形](https://docs.cloud.google.com/compute/docs/instances/reservations-consume.md.txt#verify-consumption)。

## 使用預留項目建立無伺服器訓練工作

請使用 REST API 建立無伺服器訓練工作，以使用 Compute Engine GPU VM 預留項目。

### 預留項目親和性與驗證的運作方式

當您提交指定 `reservationAffinity` 設定的自訂訓練工作時，Agent Platform 會在將工作排入佇列之前驗證您的預留項目設定：

- **對於 `ANY_RESERVATION`**：

  - 至少必須有一個可自動使用的預留項目存在於工作的區域中，並與 Agent Platform 共用（如果預留項目位於不同的宿主專案中，也必須與您的專案共用）。

  - `reservationAffinity` 中的 `key` 和 `values` 欄位必須省略或留空。

  使用 `ANY_RESERVATION` 時，區域排程器可能會選取預留項目以外的區域。如果發生這種情況，即使您在另一個區域有未使用的容量，工作也可能因「資源不足」錯誤而失敗。如要確保 Agent Platform 以確定性的方式使用您特定的預留項目，請套用嚴格的交握方式。使用 `--require-specific-reservation` 旗標（以及適用的 `--reservation-sharing-policy=ALLOW_ALL`）重新建立 Compute Engine 預留項目，並將 Agent Platform 管道的 `reservationAffinityType` 設為 `SPECIFIC_RESERVATION`。
- **對於 `SPECIFIC_RESERVATION`**：

  - `key` 欄位必須設為 `compute.googleapis.com/reservation-name`，且 `values` 欄位必須指定工作區域內某個區域中現有的單一預留項目。

  - 指定的預留項目必須設定為特定目標（而非自動使用），且必須與 Agent Platform 共用（如果預留項目位於不同的宿主專案中，也必須與您的專案共用）。

如果上述任何驗證檢查失敗，API 會立即以 `INVALID_ARGUMENT` 錯誤拒絕請求。預先驗證不會在提交工作時驗證機器類型相容性或可用的預留項目容量。

下表摘要說明 Agent Platform 如何根據預留項目狀態和 `reservationAffinityType` 處理訓練工作：

| 情境 | 使用 `ANY_RESERVATION` 時的行為 | 使用 `SPECIFIC_RESERVATION` 時的行為 |
|---|---|---|
| **預留項目存在、符合機器屬性且有可用容量** | 工作已獲接受，會路由至預留項目所在的區域，並使用預留項目。 | 工作已獲接受，並使用指定的預留項目。 |
| **預留項目存在且符合機器屬性，但已滿** | 工作已獲接受，並路由至相符預留項目所在的區域。由於預留容量已耗盡，Agent Platform 會嘗試佈建隨需容量。 | 工作已獲接受，但如果目標預留項目中的容量一直無法使用，Agent Platform。它不會改用隨需容量。 |
| **預留項目存在，但未與 Agent Platform 或取用者專案共用** | 工作會在提交時立即失敗，並顯示 `INVALID_ARGUMENT` 錯誤（除非該區域中存在另一個可存取的可自動使用預留項目）。 | 工作會在提交時立即失敗，並顯示 `INVALID_ARGUMENT` 錯誤。 |
| **工作的區域中不存在可存取的預留項目** | 工作會在提交時立即失敗，並顯示 `INVALID_ARGUMENT` 錯誤。它不會改用隨需容量。 | 工作會在提交時立即失敗，並顯示 `INVALID_ARGUMENT` 錯誤。 |

### REST


在使用任何請求資料之前，請先進行下列替換：

- <var translate="no">LOCATION</var>：容器或 Python 套件將執行的區域。
- <var translate="no">PROJECT_ID</var>：建立預留項目所在的專案。如要使用來自其他專案的共用預留項目，您必須與該專案共用預留項目。詳情請參閱[修改共用預留項目中的取用者專案](https://docs.cloud.google.com/compute/docs/instances/reservations-modify.md.txt#modifying-consumer-projects-shared-reservation)。
- <var translate="no">JOB_NAME</var>：必要。`CustomJob` 的顯示名稱。
- <var translate="no">MACHINE_TYPE</var>：工作要使用的機器類型。預設設定為 `n1-standard-2`。如需瞭解支援的機器類型，請參閱[設定自訂訓練的運算資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/configure-compute)。
- <var translate="no">ACCELERATOR_TYPE</var>：要附加至機器的加速器類型。如需瞭解每種機器類型支援的 GPU 類型，請參閱[用於運算工作負載的 GPU](https://docs.cloud.google.com/compute/docs/gpus.md.txt#gpus_for_compute_workloads)。
- <var translate="no">ACCELERATOR_COUNT</var>：要附加至機器的加速器數量。
- 定義自訂訓練工作：
  - <var translate="no">RESERVATION_AFFINITY_TYPE</var>：必須為 `ANY_RESERVATION`、`SPECIFIC_RESERVATION` 或 `NO_RESERVATION`。

    - `ANY_RESERVATION` 表示 `customJob` 的 VM 可以自動使用任何屬性相符的預留項目。

      > [!NOTE]
      > **注意：** 如要優先使用您的預留項目，Agent Platform 會將您的工作路由至相符預留項目所在的特定區域。如果該區域的預留容量已耗盡，Agent Platform 會嘗試僅在同一個區域內佈建隨需資源。如果該區域的隨需容量不足，您的工作可能會因容量不足（缺貨）錯誤而失敗。詳情請參閱[處理常見錯誤](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/understanding-training-service#common-errors)。
      >
      > 為了降低單一區域發生缺貨的風險，建議您將預留項目分散至區域內的多個區域。例如，您可以在區域 `a`、`b` 和 `c` 中建立三個 10 GPU 預留項目，而不是在一個區域中建立一個 30 GPU 預留項目。這種方法可讓 Agent Platform 評估多個區域的可用容量。

    - `SPECIFIC_RESERVATION` 表示 `customJob` 的 VM 只能使用 VM 依名稱特別指定的預留項目。
    - `NO_RESERVATION` 表示 `customJob` 的 VM 無法使用任何預留項目。指定 `NO_RESERVATION` 的效果與省略預留項目親和性指定相同。
  - <var translate="no">ZONE</var>：建立預留項目所在的區域。
  - <var translate="no">RESERVATION_NAME</var>：預留項目的名稱。
  - <var translate="no">DISK_TYPE</var>：選用。工作要使用的開機磁碟類型，可以是 `pd-standard`（預設值）或 `pd-ssd`。[進一步瞭解磁碟類型。](https://docs.cloud.google.com/compute/docs/disks.md.txt#disk-types)
  - <var translate="no">DISK_SIZE</var>：選用。工作要使用的開機磁碟大小（以 GB 為單位）。預設值為 100。
  - <var translate="no">REPLICA_COUNT</var>：要使用的工作站副本數量。在大多數情況下，請為您的[第一個工作站集區](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-custom-job#configure_distributed_training)將此值設為 `1`。
  - 如果您的訓練應用程式在自訂容器中執行，請指定下列項目：
    - <var translate="no">CUSTOM_CONTAINER_IMAGE_URI</var>：要在每個工作站副本上執行的容器映像檔的 URI，該映像檔位於 Artifact Registry 或 Docker Hub 中。
    - <var translate="no">CUSTOM_CONTAINER_COMMAND</var>：選用。容器啟動時要叫用的指令。這個指令會覆寫容器的預設進入點。
    - <var translate="no">CUSTOM_CONTAINER_ARGS</var>：選用。啟動容器時要傳遞的引數。
  - 如果您的訓練應用程式是 Python 套件，並在預先建置容器中執行，請指定下列項目：
    - <var translate="no">EXECUTOR_IMAGE_URI</var>：執行所提供程式碼的容器映像檔的 URI。請參閱[可用的預先建置訓練容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/pre-built-containers)。
    - <var translate="no">PYTHON_PACKAGE_URIS</var>：以半形逗號分隔的 Cloud Storage URI 清單，指定做為訓練程式及其相依套件的 Python 套件檔案。套件 URI 的數量上限為 100。
    - <var translate="no">PYTHON_MODULE</var>：安裝套件後要執行的 Python 模組名稱。
    - <var translate="no">PYTHON_PACKAGE_ARGS</var>：選用。要傳遞給 Python 模組的命令列引數。
  - <var translate="no">TIMEOUT</var>：選用。工作的最長執行時間。
- 指定您要套用至這個自訂工作的任何標籤的 <var translate="no">LABEL_NAME</var> 和 <var translate="no">LABEL_VALUE</var>。


HTTP 方法和網址：

```
POST https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/customJobs
```


請求 JSON 主體：

```
{
  "displayName": "JOB_NAME",
  "jobSpec": {
    "workerPoolSpecs": [
      {
        "machineSpec": {
          "machineType": "MACHINE_TYPE",
          "acceleratorType": "ACCELERATOR_TYPE",
          "acceleratorCount": ACCELERATOR_COUNT,
          "reservationAffinity": {
            "reservationAffinityType": "RESERVATION_AFFINITY_TYPE",
            // Use the following key and values only if
            // the reservationAffinityType is SPECIFIC_RESERVATION.
            "key": "compute.googleapis.com/reservation-name",
            "values": [
              "projects/PROJECT_ID/zones/ZONE/reservations/RESERVATION_NAME"
            ]
          },
        },
        "replicaCount": REPLICA_COUNT,
        "diskSpec": {
          "bootDiskType": DISK_TYPE,
          "bootDiskSizeGb": DISK_SIZE
        },

        // Union field task can be only one of the following:
        "containerSpec": {
          "imageUri": CUSTOM_CONTAINER_IMAGE_URI,
          "command": [
            CUSTOM_CONTAINER_COMMAND
          ],
          "args": [
            CUSTOM_CONTAINER_ARGS
          ]
        },
        "pythonPackageSpec": {
          "executorImageUri": EXECUTOR_IMAGE_URI,
          "packageUris": [
            PYTHON_PACKAGE_URIS
          ],
          "pythonModule": PYTHON_MODULE,
          "args": [
            PYTHON_PACKAGE_ARGS
          ]
        }
        // End of list of possible types for union field task.
      }
      // Specify one workerPoolSpec for single replica training, or multiple workerPoolSpecs
      // for distributed training.
    ],
    "scheduling": {
      "timeout": TIMEOUT
    }
  },
  "labels": {
    LABEL_NAME_1": LABEL_VALUE_1,
    LABEL_NAME_2": LABEL_VALUE_2
  }
}
```

如要傳送請求，請選擇下列其中一個選項：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 登入 `gcloud` CLI，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)（會自動為您登入 `gcloud` CLI）。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來查看目前生效的帳戶。


將請求主體儲存至名為 `request.json` 的檔案，並執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/customJobs"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來查看目前生效的帳戶。


將請求主體儲存至名為 `request.json` 的檔案，並執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/customJobs" | Select-Object -Expand Content
```

回應包含規格相關資訊，以及
<var translate="no">TRAININGPIPELINE_ID</var>。

#### Response

```
{
  "name": "projects/PROJECT_ID/locations/LOCATION/customJobs/JOB_ID",
  "displayName": "JOB_NAME",
  "trainingTaskInputs": {
    "workerPoolSpecs": [
      {
        "machineSpec": {
          "machineType": "MACHINE_TYPE",
          "acceleratorType": "ACCELERATOR_TYPE",
          "acceleratorCount": ACCELERATOR_COUNT
        },
        "replicaCount": "1",
        "pythonPackageSpec": {
          "executorImageUri": "us-docker.pkg.dev/vertex-ai/training/training-tf-cpu.2-1:latest",
          "packageUris": [
            "gs://BUCKET_NAME/training/hello-custom-training-1.0.tar.gz"
          ],
          "pythonModule": "trainer.task",
          "args": [
            "--model-dir=gs://BUCKET_NAME/output/"
          ]
        }
      }
    ]
  },
  "state": "JOB_STATE_PENDING",
  "createTime": "2020-09-15T19:09:54.342080Z",
  "startTime": "2020-09-15T19:13:42.991045Z",
}
```

## 後續步驟

- 進一步瞭解 [Compute Engine 區域資源的預留項目](https://docs.cloud.google.com/compute/docs/instances/reservations-overview)。
- 瞭解如何[將預留項目用於 Agent Platform 線上推論](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/use-reservations)。
- 瞭解如何[將預留項目用於 Agent Platform 批次推論](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/use-reservations-batch)。
- 瞭解如何[查看預留項目](https://docs.cloud.google.com/compute/docs/instances/reservations-view.md.txt)。
- 瞭解如何[監控預留項目使用情形](https://docs.cloud.google.com/compute/docs/instances/reservations-monitor)。
