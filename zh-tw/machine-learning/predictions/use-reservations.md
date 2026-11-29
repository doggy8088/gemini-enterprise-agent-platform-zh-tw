---
title: "使用預留資源"
original_title: "Use reservations"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/use-reservations"
lastmod: "2026-11-20T00:25:09+00:00"
---

本文件說明如何使用 [Compute Engine 預留資源](https://docs.cloud.google.com/compute/docs/instances/reservations-overview.md.txt)，高度確保您的線上推論工作有必要的虛擬機器 (VM) 資源可供執行。


預留資源是 Compute Engine 的功能。它們有助於確保您隨時都有資源可用，可建立具有相同硬體（記憶體與 vCPU）與選用資源（CPU、GPU、TPU 與本機 SSD 磁碟）的 VM。


建立預留資源時，Compute Engine 會驗證請求的容量在指定區域中是否可用。如果可用，Compute Engine 會預留資源、建立預留資源，接著會發生下列情況：

- 您可以立即取用預留的資源，這些資源會保持可用狀態，直到您刪除預留資源為止。
- 系統會以與執行中 VM 相同的隨需費率向您收取預留資源的費用，包括任何適用的折扣，直到預留資源刪除為止。取用預留資源的 VM 不會另外收費。系統只會針對預留資源以外的資源（例如磁碟或 IP 位址）向您收費。詳情請參閱 [預留資源的定價](https://docs.cloud.google.com/compute/docs/instances/reservations-overview#reservation-billing)。

## 限制與需求


使用 Compute Engine 預留資源搭配 Agent Platform 時，請考量下列限制與需求：

- Agent Platform 只能將預留資源用於 [CPU](https://docs.cloud.google.com/compute/docs/cpu-platforms.md.txt)、[GPU VM](https://docs.cloud.google.com/compute/docs/gpus.md.txt) 或 [TPU](https://docs.cloud.google.com/tpu/docs/intro-to-tpu.md.txt)（[預覽版](https://cloud.google.com/products#product-launch-stages)）。
- Agent Platform 無法取用已 [手動附加本機 SSD 磁碟](https://docs.cloud.google.com/compute/docs/disks/local-ssd.md.txt#lssd_disk_options) 的 VM 的預留資源。
- 將 Compute Engine 預留資源搭配 Agent Platform 使用時，僅支援 Gemini Enterprise Agent Platform 無伺服器訓練、推論與 [Gemini Enterprise Agent Platform Workbench](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/reservations.md.txt)（預覽版）。
- 預留資源的 VM 屬性必須與您的 Agent Platform 工作負載完全相符，才能取用預留資源。例如，如果預留資源指定 `a2-ultragpu-8g` 機器類型，Agent Platform 工作負載只有在使用相同的 `a2-ultragpu-8g` 機器類型時，才能取用該預留資源。請參閱 [需求](https://docs.cloud.google.com/compute/docs/instances/reservations-overview.md.txt#requirements)。
- 如要取用 GPU VM 或 TPU 的共用預留資源，您必須使用擁有者專案，或是已與其共用預留資源的取用者專案來取用。請參閱 [共用預留資源的運作方式](https://docs.cloud.google.com/compute/docs/instances/reservations-overview.md.txt#how-shared-reservations-work)。
- 為支援 Agent Platform 部署的定期更新，建議您依照 [`DeployedModel`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints.md.txt#DeployedModel) 使用的預留資源類型，將 VM 數量增加到超過副本總數，方式如下：
  - `SPECIFIC_RESERVATION`：必須至少指定 1 台額外的 VM；建議增加 10%（但至少 1 台）。使用 `SPECIFIC_RESERVATION` 的已部署模型保證只會取用預留資源中的 VM。如果沒有額外的 VM，Agent Platform 將無法執行更新。
  - `ANY`：
    - 不需要額外的 VM，因為使用 `ANY` 預留資源的已部署模型會在預留容量不足時使用隨需 VM。不過，如果沒有額外的 VM，升級後您的預留資源可能無法完全利用。例如，假設您有一個包含 40 台 VM 的預留資源，並使用該預留資源部署具有 40 個副本的模型。首次部署時，`DeployedModel` 會使用預留資源中的全部 40 台 VM。升級後，只有 36 台 VM 來自預留資源，另外 4 台 VM 為隨需 VM。
    - 如果您希望用量維持在預留資源內，建議為每個使用該預留資源的 `DeployedModel` 或 `DeploymentResourcePool` 準備至少 1 台額外的 VM。如果您 `ANY` 預留資源中相同類型的 VM 總數少於 50 台，建議增加 10%（但至少 1 台）。如果超過 50 台，建議增加 25%。例如：
      - 如果您打算使用 40 台 A3 VM 部署模型，可以建立 1 個包含 44 台 VM 的 A3 預留資源，或 2 個 A3 預留資源：預留資源 X 有 30 台 VM，預留資源 Y 有 14 台 VM（總計 44 台）。只要這些預留資源都已與 Agent Platform 共用，且這些預留資源中的 VM 總數至少為 44 台，相同的規則也適用於其他數量的預留資源。
      - 如果您打算使用 100 台 A3 VM 部署模型，所有與 Agent Platform 共用的 A3 預留資源中的 VM 總數應至少為 125 台。
      - 如果您打算使用 10 台 VM 部署 2 個模型，所有與 Agent Platform 共用的 A3 預留資源中的 VM 總數應至少為 12 台。VM 數量少於 50 台，但額外 VM 的數量為 2 台（每個 `DeployedModel` 1 台）。
- 如要取用 `SPECIFIC_RESERVATION` 預留資源，請將 [Compute Viewer](https://docs.cloud.google.com/iam/docs/roles-permissions/compute.md.txt#compute.viewer) IAM 角色授予擁有預留資源的專案中的 Agent Platform 服務帳戶（`service-${PROJECT_NUMBER}@gcp-sa-aiplatform.iam.gserviceaccount.com`，其中 <var translate="no">PROJECT_NUMBER</var> 是取用預留資源的專案的專案編號）。

## 計費

使用 Compute Engine 預留資源時，系統會針對下列項目向您收費：

- Compute Engine 資源的 Compute Engine 定價，包括任何適用的承諾使用折扣 (CUD)。請參閱 [Compute Engine 定價](https://cloud.google.com/compute/all-pricing)。
- 除了基礎設施用量之外，還有 Agent Platform 線上推論管理費。請參閱 [預測定價](https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing#prediction-prices)。


> [!NOTE]
> **注意：**從預留資源或 Spot 容量取用時，計費會分散在兩個 SKU 上：標籤為 `goog-vertex-ai-product:vertex-ai-online-prediction` 的 Compute Engine SKU，以及 Agent Platform 管理費 SKU。這可讓您在 Agent Platform 中使用承諾使用折扣 (CUD)。

<br />

## 開始之前

- 檢閱預留資源的 [需求](https://docs.cloud.google.com/compute/docs/instances/reservations-overview.md.txt#requirements) 與 [限制](https://docs.cloud.google.com/compute/docs/instances/reservations-overview.md.txt#restrictions)。
- 檢閱共用預留資源的 [配額需求](https://docs.cloud.google.com/compute/docs/instances/reservations-overview#requirements-shared-reservations) 與 [限制](https://docs.cloud.google.com/compute/docs/instances/reservations-overview.md.txt#restrictions-shared-reservations)。

## 允許取用預留資源


在取用 CPU、GPU VM 或 TPU 的預留資源之前，您必須將其 [共用政策](https://docs.cloud.google.com/compute/docs/instances/reservations-overview.md.txt#sharing-policy) 設定為允許 Agent Platform 取用該預留資源。如要這麼做，請使用下列其中一種方法：

- [建立預留資源時允許取用](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/use-reservations.md.txt#allow-new-reservation)
- [在現有預留資源中允許取用](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/use-reservations.md.txt#allow-existing-reservation)

<br />

### 建立預留資源時允許取用


建立 GPU VM 的 [單一專案](https://docs.cloud.google.com/compute/docs/instances/reservations-single-project.md.txt) 或 [共用預留資源](https://docs.cloud.google.com/compute/docs/instances/reservations-shared.md.txt) 時，您可以允許 Agent Platform 取用該預留資源，方式如下：

- 如果您使用 Google Cloud 控制台，請在 **Google Cloud 服務** 區段中，選取 **共用預留資源**。
- 如果您使用 Google Cloud CLI，請加入設為 `ALLOW_ALL` 的 `--reservation-sharing-policy` 旗標。
- 如果您使用 REST API，請在請求主體中加入設為 `ALLOW_ALL` 的 `serviceShareType` 欄位。

<br />

### 允許取用現有預留資源

只有在預留資源的開始時間之後，您才能修改 GPU VM 或 TPU 的自動建立預留資源，以供未來的預留使用。

如要允許 Agent Platform 取用現有預留資源，請使用下列其中一種方法：

- [修改 GPU VM 的預留資源](https://docs.cloud.google.com/compute/docs/instances/reservations-modify#modify-sharing-policy)
- [修改 TPU 的預留資源](https://docs.cloud.google.com/tpu/docs/share-reservation.md.txt#share-with-vertex)

<br />

### 允許多個特定預留資源的取用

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

您可以指定兩個以上的預留資源，並依照優先順序，在預留資源親和性規格的 `values` 欄位中的預留資源名稱清單中列出，以允許取用多個特定預留資源。您應依照優先順序列出這些預留資源。

每個預留資源都必須已與 Vertex 共用，且預留資源的區域必須位於端點的區域內。除此之外，您可以混合使用不同來源專案與多個區域的預留資源。

## 確認已取用預留資源

如要確認預留資源正在被取用，請參閱 Compute Engine 文件中的 [確認預留資源取用情形](https://docs.cloud.google.com/compute/docs/instances/reservations-consume.md.txt#verify-consumption)。

## 使用預留資源取得線上推論

如要建立取用 GPU VM 的 Compute Engine 預留資源的模型部署，請使用 REST API 或 Agent Platform SDK for Python。

### REST


使用任何請求資料前，請先進行下列替換：

- <var translate="no">LOCATION_ID</var>：您使用 Agent Platform 的區域。
- <var translate="no">PROJECT_ID</var>：建立預留資源的專案。如要取用來自另一個專案的共用預留資源，您必須將該預留資源與該專案共用。詳情請參閱 [修改共用預留資源中的取用者專案](https://docs.cloud.google.com/compute/docs/instances/reservations-modify.md.txt#modifying-consumer-projects-shared-reservation)。
- <var translate="no">ENDPOINT_ID</var>：端點的 ID。
- <var translate="no">MODEL_ID</var>：要部署的模型 ID。
- <var translate="no">DEPLOYED_MODEL_NAME</var>：`DeployedModel` 的名稱。您也可以使用 `Model` 的顯示名稱作為 `DeployedModel` 的名稱。
- <var translate="no">MACHINE_TYPE</var>：此部署中每個節點要使用的機器類型。預設設定為 `n1-standard-2`。如要進一步了解支援的機器類型，請參閱 [設定預測的運算資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/configure-compute)。
- <var translate="no">ACCELERATOR_TYPE</var>：要附加至機器的加速器類型。如要進一步了解每種機器類型支援的 GPU 類型，請參閱 [適用於運算工作負載的 GPU](https://docs.cloud.google.com/compute/docs/gpus.md.txt#gpus_for_compute_workloads)。
- <var translate="no">ACCELERATOR_COUNT</var>：要附加至機器的加速器數量。
- <var translate="no">RESERVATION_AFFINITY_TYPE</var>：必須為 `ANY`、`SPECIFIC_RESERVATION` 或 `NONE`。
  - `ANY` 表示您的 `customJob` 的 VM 可以自動取用任何屬性相符的預留資源。
  - `SPECIFIC_RESERVATION` 表示您的 `customJob` 的 VM 只能取用 VM 依名稱特別指定要取用的預留資源。
  - `NONE` 表示您的 `customJob` 的 VM 無法取用任何預留資源。指定 `NONE` 的效果與省略預留資源親和性規格相同。
- <var translate="no">ZONE</var>：建立預留資源的區域。
- <var translate="no">RESERVATION_NAME_N</var>：您的預留資源名稱，依優先順序排列。每個名稱都必須是預留資源或預留資源區塊的完整資源名稱。
- <var translate="no">MIN_REPLICA_COUNT</var>：此部署的節點數量下限。節點數量可視推論負載需求增加或減少，最多不超過節點數量上限，且絕不少於此節點數量。此值必須大於或等於 1。
- <var translate="no">MAX_REPLICA_COUNT</var>：此部署的節點數量上限。節點數量可視推論負載需求增加或減少，最多不超過此節點數量，且絕不少於節點數量下限。
- <var translate="no">TRAFFIC_SPLIT_THIS_MODEL</var>：在此作業中，要路由至正在部署的模型的端點預測流量百分比。預設為 100。所有流量百分比的總和必須為 100。[進一步了解流量分配](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/deployment.md.txt#models-endpoint)。
- <var translate="no">DEPLOYED_MODEL_ID_N</var>：選用。如果有其他模型部署至此端點，您必須更新其流量分配百分比，讓所有百分比的總和為 100。
- <var translate="no">TRAFFIC_SPLIT_MODEL_N</var>：已部署模型 ID 索引鍵的流量分配百分比值。
- <var translate="no">PROJECT_NUMBER</var>：您的專案自動產生的 [專案編號](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)。


HTTP 方法與 URL：

```
POST https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/endpoints/ENDPOINT_ID:deployModel
```


請求 JSON 主體：

```
{
  "deployedModel": {
    "model": "projects/PROJECT/locations/LOCATION_ID/models/MODEL_ID",
    "displayName": "DEPLOYED_MODEL_NAME",
    "dedicatedResources": {
      "machineSpec": {
        "machineType": "MACHINE_TYPE",
        "acceleratorType": "ACCELERATOR_TYPE",
        "acceleratorCount": ACCELERATOR_COUNT,
        "reservationAffinity": {
          "reservationAffinityType": "RESERVATION_AFFINITY_TYPE",
          "key": "compute.googleapis.com/reservation-name",
          "values": [
            "projects/PROJECT_ID/zones/ZONE/reservations/RESERVATION_NAME_1",
            "projects/PROJECT_ID/zones/ZONE/reservations/RESERVATION_NAME_2"
          ]
        }
      },
      "minReplicaCount": MIN_REPLICA_COUNT,
      "maxReplicaCount": MAX_REPLICA_COUNT
    },
  },
  "trafficSplit": {
    "0": TRAFFIC_SPLIT_THIS_MODEL,
    "DEPLOYED_MODEL_ID_1": TRAFFIC_SPLIT_MODEL_1,
    "DEPLOYED_MODEL_ID_2": TRAFFIC_SPLIT_MODEL_2
  },
}
```

如要傳送請求，請展開下列其中一個選項：

#### curl (Linux, macOS, or Cloud Shell)

> [!NOTE]
> **注意：**下列指令假設您已使用使用者帳戶登入 `gcloud` CLI，方法是執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，或是使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)，Cloud Shell 會自動將您登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt)，檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，並執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/endpoints/ENDPOINT_ID:deployModel"
```

#### PowerShell (Windows)

> [!NOTE]
> **注意：**下列指令假設您已使用使用者帳戶登入 `gcloud` CLI，方法是執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt)，檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，並執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/endpoints/ENDPOINT_ID:deployModel" | Select-Object -Expand Content
```

您應該會收到類似下列的 JSON 回應：

```
{
  "name": "projects/PROJECT_ID/locations/LOCATION_ID/endpoints/ENDPOINT_ID/operations/OPERATION_ID",
  "metadata": {
    "@type": "type.googleapis.com/google.cloud.aiplatform.v1beta1.DeployModelOperationMetadata",
    "genericMetadata": {
      "createTime": "2020-10-19T17:53:16.502088Z",
      "updateTime": "2020-10-19T17:53:16.502088Z"
    }
  }
}
```

### Python


如要了解如何安裝或更新 Agent Platform SDK for Python，請參閱 [安裝 Agent Platform SDK for Python](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/install-sdk.md.txt)。詳情請參閱 [Agent Platform SDK for Python API 參考文件](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest)。

<br />

執行下列任一指令碼前，請先進行下列替換：

- <var translate="no">DEPLOYED_NAME</var>：已部署模型的名稱。
- <var translate="no">TRAFFIC_SPLIT</var>：已部署模型 ID 索引鍵的流量分配百分比值。
- <var translate="no">MACHINE_TYPE</var>：此部署中每個節點使用的機器。預設設定為 `n1-standard-2`。進一步了解 [機器類型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/configure-compute.md.txt)。
- <var translate="no">ACCELERATOR_TYPE</var>：要附加至機器的加速器類型。如要進一步了解每種機器類型支援的 GPU 類型，請參閱 [適用於運算工作負載的 GPU](https://docs.cloud.google.com/compute/docs/gpus.md.txt#gpu-models)。
- <var translate="no">ACCELERATOR_COUNT</var>：要附加至機器的加速器數量。
- <var translate="no">PROJECT_ID</var>：建立預留資源的專案。如要取用來自另一個專案的共用預留資源，您必須將該預留資源與該專案共用。詳情請參閱 [修改共用預留資源中的取用者專案](https://docs.cloud.google.com/compute/docs/instances/reservations-modify.md.txt#modifying-consumer-projects-shared-reservation)。
- <var translate="no">ZONE</var>：預留資源所在的區域。
- <var translate="no">RESERVATION_NAME_N</var>：您的預留資源名稱，依優先順序排列。每個名稱都必須是預留資源或預留資源區塊的完整資源名稱。
- <var translate="no">MIN_REPLICA_COUNT</var>：此部署的節點數量下限。節點數量可視推論負載需求增加或減少，最多不超過節點數量上限，且絕不少於此節點數量。此值必須大於或等於 1。
- <var translate="no">MAX_REPLICA_COUNT</var>：此部署的節點數量上限。節點數量可視推論負載需求增加或減少，最多不超過此節點數量，且絕不少於節點數量下限。

視您想取用的預留資源類型而定，請執行下列其中一項操作：

- 如要取用一或多個特定預留資源：

  ```python
  endpoint5.deploy(
      model = model,
      deployed_model_display_name=DEPLOYED_NAME,
      traffic_split=TRAFFIC_SPLIT,
      machine_type="MACHINE_TYPE",
      accelerator_type="ACCELERATOR_TYPE",
      accelerator_count=ACCELERATOR_COUNT,
      reservation_affinity_type="SPECIFIC_RESERVATION",
      reservation_affinity_key="compute.googleapis.com/reservation-name",
      reservation_affinity_values=[
          "projects/PROJECT_ID/zones/ZONE/reservations/RESERVATION_NAME_1",
          "projects/PROJECT_ID/zones/ZONE/reservations/RESERVATION_NAME_2"
          ],
      min_replica_count=MIN_REPLICA_COUNT,
      max_replica_count=MAX_REPLICA_COUNT,
      sync=True
  )
  ```
- 如要取用可自動取用的預留資源：

  ```python
  endpoint5.deploy(
      model = model,
      deployed_model_display_name=DEPLOYED_NAME,
      traffic_split=TRAFFIC_SPLIT,
      machine_type="MACHINE_TYPE",
      accelerator_type="ACCELERATOR_TYPE",
      accelerator_count=ACCELERATOR_COUNT,
      reservation_affinity_type="ANY_RESERVATION",
      min_replica_count=MIN_REPLICA_COUNT,
      max_replica_count=MAX_REPLICA_COUNT,
      sync=True
  )
  ```

## 後續步驟

- 進一步了解 [Compute Engine 區域資源的預留資源](https://docs.cloud.google.com/compute/docs/instances/reservations-overview)。
- 了解如何 [搭配 Agent Platform 批次推論使用預留資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/use-reservations-batch)。
- 了解如何 [搭配 Agent Platform 訓練使用預留資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/use-reservations)。
- 了解如何 [查看預留資源](https://docs.cloud.google.com/compute/docs/instances/reservations-view.md.txt)。
- 了解如何 [監控預留資源取用情形](https://docs.cloud.google.com/compute/docs/instances/reservations-monitor)。
