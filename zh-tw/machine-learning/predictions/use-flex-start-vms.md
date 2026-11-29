---
title: "使用 Flex-start VM"
original_title: "Use Flex-start VMs"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/use-flex-start-vms"
lastmod: "2026-11-20T00:25:16+00:00"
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

本指南說明使用 Flex-start VM 搭配 Gemini Enterprise Agent Platform 推論的優點與限制。本指南也說明如何部署使用 Flex-start VM 的模型。

## 總覽

您可以透過使用 Flex-start VM 來降低執行推論工作的成本，Flex-start VM 由 [Dynamic Workload Scheduler](https://cloud.google.com/blog/products/compute/introducing-dynamic-workload-scheduler) 提供支援。Flex-start VM 提供大幅折扣，非常適合短時間的工作負載。

您可以指定需要 Flex-start VM 的時間長度，最長為七天。請求的時間到期後，您部署的模型會自動取消部署。您也可以在時間到期前手動取消部署模型。

## 自動取消部署

如果您為特定時間長度請求 Flex-start VM，模型會在該時間過後自動取消部署。例如，如果您請求五小時的 Flex-start VM，模型會在提交後五小時自動取消部署。系統只會針對工作負載實際執行的時間向您收費。

## 限制與需求

使用 Flex-start VM 時，請考量下列限制與需求：

- **最長期間**：Flex-start VM 的最長使用期間為七天。任何超過此期間的部署請求都會遭到拒絕。
- **TPU 支援**：不支援將 Flex-start VM 與 TPU Pod 搭配使用。
- **配額** : 啟動工作前，請確認您有足夠的 Agent Platform 可搶佔配額。詳情請參閱 [費率配額](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/quotas.md.txt#serving)。
- **佇列佈建**：不支援將 Flex-start VM 與佇列佈建搭配使用。
- **節點回收**：不支援節點回收。

## 計費

如果工作負載的執行時間少於七天，使用 Flex-start VM 可以降低成本。

使用 Flex-start VM 時，計費依據工作的持續時間與您選取的機器類型。系統只會針對工作負載實際執行的時間向您收費。工作在佇列中等待的時間，或請求期間到期後的任何時間，都不會收費。

計費會分散在兩個 SKU 上：

- Compute Engine SKU，標籤為 `vertex-ai-online-prediction`。請參閱 [Dynamic Workload Scheduler 定價](https://cloud.google.com/products/dws/pricing)。

- Agent Platform 管理費 SKU。請參閱 [Agent Platform 定價](https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing#prediction)。

## 使用 Flex-start VM 取得推論

如要在部署模型以取得推論時使用 Flex-start VM，您可以使用 REST API。


使用任何請求資料前，請先進行下列替換：

- <var translate="no">LOCATION_ID</var>：您使用 Agent Platform 的區域。
- <var translate="no">PROJECT_ID</var>：您的 [專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)。 .
- <var translate="no">ENDPOINT_ID</var>：端點的 ID。
- <var translate="no">MODEL_ID</var>：要部署的模型 ID。
- <var translate="no">DEPLOYED_MODEL_NAME</var>：`DeployedModel` 的名稱。您也可以使用 `Model` 的顯示名稱作為 `DeployedModel` 的名稱。
- <var translate="no">MACHINE_TYPE</var>：選用。此部署中每個節點使用的機器資源。預設設定為 `n1-standard-2`。[進一步了解機器類型。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/configure-compute.md.txt)
- <var translate="no">ACCELERATOR_TYPE</var>：選用。要附加至機器的加速器類型。[進一步了解](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/configure-compute.md.txt#gpus)。
- <var translate="no">ACCELERATOR_COUNT</var>：選用。每個副本要使用的加速器數量。
- <var translate="no">MAX_RUNTIME_DURATION</var>：Flex-start 部署的最長期間。部署的模型會在此期間過後自動取消部署。請以秒為單位指定期間，並以 `s` 結尾。例如，`3600s` 代表一小時。最大值為 `604800s`（7 天）。
- <var translate="no">PROJECT_NUMBER</var>：您的專案自動產生的 [專案編號](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)。


HTTP 方法與 URL：

```
POST https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/endpoints/ENDPOINT_ID:deployModel
```


請求 JSON 主體：

```
{
  "deployedModel": {
    "model": "projects/PROJECT/locations/LOCATION/models/MODEL_ID",
    "displayName": "DEPLOYED_MODEL_NAME",
    "enableContainerLogging": true,
    "dedicatedResources": {
      "machineSpec": {
        "machineType": "MACHINE_TYPE",
        "acceleratorType": "ACCELERATOR_TYPE",
        "acceleratorCount": ACCELERATOR_COUNT
      },
      "flexStart": {
        "maxRuntimeDuration": "MAX_RUNTIME_DURATION"
      },
      "minReplicaCount": 2,
      "maxReplicaCount": 2
    },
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
     "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/endpoints/ENDPOINT_ID:deployModel"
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
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/endpoints/ENDPOINT_ID:deployModel" | Select-Object -Expand Content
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

## 後續步驟

- [使用 Spot VM 搭配 Agent Platform 推論](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/use-spot-vms).

- [使用預留資源搭配 Agent Platform 推論](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/use-reservations).
