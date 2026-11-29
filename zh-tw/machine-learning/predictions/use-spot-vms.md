---
title: "使用 Spot VM"
original_title: "Use Spot VMs"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/use-spot-vms"
lastmod: "2026-11-20T00:25:38+00:00"
---

## 總覽


您可以透過使用 Spot VM 降低執行預測工作的成本。Spot VM 是使用 Compute Engine 剩餘容量的虛擬機器 (VM) 執行個體。Spot VM 有大幅折扣，但 Compute Engine 可能會隨時搶先停止或刪除（搶占）Spot VM 以收回容量。

詳情請參閱 [Spot VM](https://docs.cloud.google.com/compute/docs/instances/spot.md.txt)。

## 限制與需求


使用 Spot VM 搭配 Agent Platform 時，請考量下列限制與需求：

- 使用 Spot VM 搭配 Agent Platform 時，所有 [Spot VM 限制](https://docs.cloud.google.com/compute/docs/instances/spot#limitations)皆適用。
- 將 Spot VM 搭配 Agent Platform 使用時，僅支援無伺服器訓練與推論。
- 不支援將 Spot VM 搭配 TPU Pod 使用。
- 不支援透過 Google Cloud 控制台提交工作。

## 計費


如果您的工作負載具備容錯能力，能夠承受 VM 可能遭到搶占，Spot VM 可以大幅降低您的運算成本。如果處理期間有部分 VM 停止，工作會變慢，但不會完全停止。Spot VM 能完成您的批次處理工作，不會對現有 VM 造成額外負載，也不需要您為額外的標準 VM 支付全額費用。請參閱[搶占處理方式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/use-spot-vms.md.txt#preemption-handling)。


使用 Spot VM 時，系統會依工作持續時間與機器類型向您收費。工作處於佇列中或遭到搶占的時間不收費。


> [!NOTE]
> **注意：**使用預留或 Spot 容量時，計費會分散到兩個 SKU：標示為 `vertex-ai-online-prediction` 的 Compute Engine SKU，以及 Agent Platform 管理費用 SKU。這樣您便可以在 Agent Platform 中使用承諾使用折扣 (CUD)。

<br />

## 搶占處理方式


Compute Engine 可能隨時收回 Spot VM。

如要瞭解如何充分運用 Spot VM，請參閱
[Spot VM 最佳做法](https://docs.cloud.google.com/compute/docs/instances/create-use-spot#best-practices)。

## 使用 Spot VM 取得推論

部署模型以取得推論時如要使用 Spot VM，您可以使用 REST API 或 Agent Platform SDK for Python。

### REST


使用任何請求資料之前，
請先進行下列替換：

- <var translate="no">LOCATION_ID</var>：您使用 Agent Platform 的區域。
- <var translate="no">PROJECT_ID</var>：您的[專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)。 。
- <var translate="no">ENDPOINT_ID</var>：端點的 ID。
- <var translate="no">MODEL_ID</var>：要部署的模型的 ID。
- <var translate="no">DEPLOYED_MODEL_NAME</var>：`DeployedModel` 的名稱。您也可以使用 `Model` 的顯示名稱做為 `DeployedModel` 的名稱。
- <var translate="no">MACHINE_TYPE</var>：選用。每次部署節點使用的機器資源。預設設定為 `n1-standard-2`。[進一步瞭解機器類型。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/configure-compute.md.txt)
- <var translate="no">ACCELERATOR_TYPE</var>：選用。要附加至機器的加速器類型。[進一步瞭解](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/configure-compute.md.txt#gpus)。
- <var translate="no">ACCELERATOR_COUNT</var>：選用。每個複本要使用的加速器數量。
- <var translate="no">MIN_REPLICA_COUNT</var>：此次部署的節點數量下限。節點數量可以視推論負載需求增加或減少，最多不超過節點數量上限，且絕不少於此節點數量。此值必須大於或等於 1。
- <var translate="no">MAX_REPLICA_COUNT</var>：此次部署的節點數量上限。節點數量可以視推論負載需求增加或減少，最多不超過此節點數量，且絕不少於節點數量下限。
- <var translate="no">TRAFFIC_SPLIT_THIS_MODEL</var>：要將傳送至此端點的預測流量中，路由至此作業部署的模型的百分比。預設值為 100。所有流量百分比的總和必須為 100。[進一步瞭解流量分配](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/deployment.md.txt#models-endpoint)。
- <var translate="no">DEPLOYED_MODEL_ID_N</var>：選用。如果此端點已部署其他模型，您必須更新其流量分配百分比，讓所有百分比的總和為 100。
- <var translate="no">TRAFFIC_SPLIT_MODEL_N</var>：已部署模型 ID 金鑰的流量分配百分比值。
- <var translate="no">PROJECT_NUMBER</var>：您的專案自動產生的[專案編號](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)。


HTTP 方法與網址：

```
POST https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/endpoints/ENDPOINT_ID:deployModel
```


請求 JSON 主體：

```
{


"acceleratorCount": 1}, "spot": true, "minReplicaCount": 1, "maxReplicaCount": 1}}, "trafficSplit": {"0": 100}}' \
  "https://LOCATION_ID-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION_ID/endpoints/ENDPOINT_ID:deployModel"

  "deployedModel": {
    "model": "projects/PROJECT/locations/us-central1/models/MODEL_ID",
    "displayName": "DEPLOYED_MODEL_NAME",
    "enableContainerLogging": true,
    "dedicatedResources": {
      "machineSpec": {
        "machineType": "MACHINE_TYPE",
        "acceleratorType": "ACCELERATOR_TYPE",
        "acceleratorCount": ACCELERATOR_COUNT
      },
      "spot": true,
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

#### curl (Linux、macOS 或 Cloud Shell)

> [!NOTE]
> **注意：**下列指令假設您已使用使用者帳戶執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) ，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)，系統會自動將您登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，
並執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/endpoints/ENDPOINT_ID:deployModel"
```

#### PowerShell (Windows)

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
    -Uri "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/endpoints/ENDPOINT_ID:deployModel" | Select-Object -Expand Content
```

您應該會收到類似下列的 JSON 回應：

```
{
  "name": "projects/PROJECT_ID/locations/LOCATION/endpoints/ENDPOINT_ID/operations/OPERATION_ID",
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


如要瞭解如何安裝或更新 Agent Platform SDK for Python，請參閱
[安裝 Agent Platform SDK for Python](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/install-sdk.md.txt)。
詳情請參閱
[Agent Platform SDK for Python API 參考說明文件](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest)。

```python
endpoint5.deploy(
    model = model,
    deployed_model_display_name=DEPLOYED_NAME,
    traffic_split=TRAFFIC_SPLIT,
    machine_type="MACHINE_TYPE",
    accelerator_type="ACCELERATOR_TYPE",
    accelerator_count=ACCELERATOR_COUNT,
    min_replica_count=MIN_REPLICA_COUNT,
    max_replica_count=MAX_REPLICA_COUNT,
    spot=True,
    sync=True
)
```

## 後續步驟

- 進一步瞭解 [Spot VM](https://docs.cloud.google.com/compute/docs/instances/spot.md.txt)。
- 如要進一步瞭解一般的 Compute Engine VM，請參閱 [虛擬機器執行個體](https://docs.cloud.google.com/compute/docs/instances.md.txt)說明文件。
- 如要瞭解如何建立 Spot VM，請參閱[建立及使用 Spot VM](https://docs.cloud.google.com/compute/docs/instances/create-use-spot)。
- [搭配 Agent Platform 訓練使用 Spot VM](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/use-spot-vms)。
- [搭配 Agent Platform 推論使用 Flex-start VM](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/use-flex-start-vms).
