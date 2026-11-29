---
title: "自動擴縮"
original_title: "Autoscaling"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/autoscaling"
lastmod: "2026-11-20T00:24:58+00:00"
---

當您將模型部署為 [`DeployedModel`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints.md.txt#deployedmodel) 以進行線上推論時，您可以將推論節點設定為自動擴縮。如要這麼做，請將 [`dedicatedResources.maxReplicaCount`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/DedicatedResources.md.txt) 設為大於 `dedicatedResources.minReplicaCount` 的值。

設定 `DeployedModel` 時，您必須將 `dedicatedResources.minReplicaCount` 設為至少 1。換句話說，您無法將 `DeployedModel` 設定為在未使用時擴縮為 0 個推論節點。

或者，如果您接受使用 Scale To Zero 功能（[預覽版](https://cloud.google.com/products#product-launch-stages)），則可將 `dedicatedResources.minReplicaCount` 欄位設為 0，當端點沒有流量時，工作負載便會擴縮為零個副本。詳情請參閱 [Scale To Zero](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/autoscaling.md.txt#scale-to-zero)。

根據預設，只有在推論節點數量於部署請求逾時值之前達到 `dedicatedResources.minReplicaCount` 時，部署作業才會視為成功。否則，部署會標示為失敗，且基礎資源會隨之釋放。

### 部分成功的部署與異動

您可以修改預設的部署行為，方法是將 `dedicatedResources.requiredReplicaCount` 設為小於 `dedicatedResources.minReplicaCount` 的值。在這種情況下，當推論節點數量達到 `dedicatedResources.requiredReplicaCount` 時，即使部署尚未完成，部署作業也會標示為成功。部署會繼續進行，直到達到 `dedicatedResources.minReplicaCount`。如果在部署請求時間之前未達到 `dedicatedResources.minReplicaCount`，作業仍會成功，但 `DeployedModel.status.message` 會傳回失敗副本的錯誤訊息。

*自訂模型服務*的配額是根據專案與區域中每個 [已部署模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/deployment.md.txt#scaling) 的 `dedicatedResources.maxReplicaCount` 值保留，而非依據作用中副本的數量。計費則依據正在執行的作用中副本。如果專案與區域中所有部署的 `maxReplicaCount` 總和超出專案的服務配額，部署新模型或提高 `maxReplicaCount` 時，就會因配額錯誤而失敗。

端點會依每部機器進行擴縮，而服務配額則按 CPU 與 GPU 計算。舉例來說，如果您使用 `a2-highgpu-2g` 機器類型（每個副本 24 個 vCPU 與 2 個 GPU）部署模型，並將 `maxReplicaCount` 設為 `5`，即使作用中副本較少，部署仍會保留 120 個 CPU 與 10 個 GPU 的專案配額。如要在不取消部署模型的情況下釋放已保留的配額，請呼叫 [`mutateDeployedModel`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints/mutateDeployedModel.md.txt) 來降低 `maxReplicaCount`。詳情請參閱 [配額與限制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/quotas#serving)。

批次推論的推論節點不會自動擴縮。Agent Platform 會使用 [`BatchDedicatedResources.startingReplicaCount`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.batchPredictionJobs.md.txt#BatchDedicatedResources)，並忽略 `BatchDedicatedResources.maxReplicaCount`。

### 目標使用率與設定

根據預設，如果您在未使用專用 GPU 資源的情況下部署模型，Gemini Enterprise Agent Platform 會自動調整副本數量，使 CPU 使用率符合預設的 60% 目標值。

根據預設，如果您在部署模型時使用專用 GPU 資源（如果 [`machineSpec.accelerator_count`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/CustomJobSpec.md.txt#MachineSpec.FIELDS.accelerator_count) 大於 0），Gemini Enterprise Agent Platform 會自動調整副本數量，使 CPU 或 GPU 使用率（以較高者為準）符合預設的 60% 目標值。因此，如果您的推論輸送量導致 GPU 使用率偏高，但 CPU 使用率不高，Agent Platform 會擴增規模，而 CPU 使用率會變得非常低，這會顯示在監控中。反之，如果您的自訂容器未充分使用 GPU，但有不相關的處理程序將 CPU 使用率提高到 60% 以上，Agent Platform 會擴增規模，即使這可能並非達成 QPS 與延遲目標所必需。

您可以指定 [`autoscalingMetricSpecs`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/DedicatedResources.md.txt#autoscalingmetricspec) 來覆寫預設的門檻指標與目標。請注意，如果您的部署設定為僅根據 CPU 使用率擴縮，即使 GPU 使用率偏高，也不會擴增規模。

支援下列自動擴縮指標：

- **CPU 使用率** (`aiplatform.googleapis.com/prediction/online/cpu/utilization`)：根據 CPU 使用率擴縮。其單位是每個副本的 CPU 使用率。目標值為百分比 (0-100)。預設目標值為 60%。
- **GPU 使用率** (`aiplatform.googleapis.com/prediction/online/accelerator/duty_cycle`)：根據 GPU 使用率擴縮。其單位是每個副本的 GPU 使用率。目標值為百分比 (0-100)。預設目標值為 60%。
- **DCGM GPU 使用率** ([預覽版](https://cloud.google.com/products#product-launch-stages))(`prometheus.googleapis.com/vertex_dcgm_fi_dev_gpu_util`)：根據 DCGM 指標擴縮 GPU 使用率。其單位是每個副本的 GPU 使用率。目標值為百分比 (0-100)。此指標預設為停用。
- **vLLM GPU KV 快取使用率百分比** ([預覽版](https://cloud.google.com/products#product-launch-stages))(`prometheus.googleapis.com/vertex_vllm_gpu_cache_usage_perc`)：根據 vLLM 指標擴縮 GPU KV 快取使用率百分比。其單位是每個副本的 GPU KV 快取使用率百分比。目標值為百分比 (0-100)。此指標預設為停用。
- **vLLM 等待中的請求數** ([預覽版](https://cloud.google.com/products#product-launch-stages))(`prometheus.googleapis.com/vertex_vllm_num_requests_waiting`)：根據 vLLM 指標擴縮等待中的請求數。其單位是每個副本等待中的請求數。目標值為整數。此指標預設為停用。
- **請求數** (`aiplatform.googleapis.com/prediction/online/request_count`)：根據請求數擴縮。其單位是每個副本每分鐘的請求數。目標值為整數。此指標預設為停用。
- **Pub/Sub 佇列大小** ([預覽版](https://cloud.google.com/products#product-launch-stages)，僅限 `v1beta1` API；不支援 Google Cloud CLI)(`pubsub.googleapis.com/subscription/num_undelivered_messages`)：根據 Pub/Sub 訂閱項目的未傳遞訊息數量擴縮。其單位是每個副本的未傳遞訊息數。目標值為整數。此指標預設為停用。

設定自動擴縮時，請使用 <var translate="no">METRIC_NAME</var> 做為指標識別碼，並使用 <var translate="no">TARGET_THRESHOLD</var> 做為目標值。請指定上方清單中顯示的確切指標識別碼；匯出至 Cloud Monitoring 的其他指標不支援做為自動擴縮目標。對於 `prometheus.googleapis.com/*` 指標，請省略 Monitoring 中顯示的 `/gauge` 指標類型後綴（例如，請指定 `prometheus.googleapis.com/vertex_vllm_num_requests_waiting`，而非 `prometheus.googleapis.com/vertex_vllm_num_requests_waiting/gauge`）。

#### 在部署期間設定自動擴縮

如要在部署模型時設定自動擴縮，請使用下列其中一個介面：

### gcloud

如要使用 gcloud CLI 部署模型時設定自動擴縮，請使用 [`gcloud ai endpoints deploy-model`](https://docs.cloud.google.com/sdk/gcloud/reference/ai/endpoints/deploy-model.md.txt) 指令。

請注意，對於 Google Cloud CLI，指標關鍵字的寫法略有不同。請使用下列關鍵字：

- cpu-usage
- gpu-duty-cycle
- dcgm-fi-dev-gpu-util
- vllm-gpu-cache-usage-perc
- vllm-num-requests-waiting
- request-counts-per-minute

使用任何指令資料之前，請先進行下列替換：

- **<var translate="no">ENDPOINT_ID</var>**：端點的 ID。
- **<var translate="no">PROJECT_ID</var>**：您的專案 ID。
- **<var translate="no">LOCATION</var>**：端點所在的區域。
- **<var translate="no">MODEL_ID</var>**：要部署的模型 ID。
- **<var translate="no">MACHINE_TYPE</var>**：已部署模型的機器類型（例如 `n1-standard-4`）。
- **<var translate="no">ACCELERATOR_TYPE</var>**：選用。要附加的 GPU 加速器類型（例如 `NVIDIA_L4`）。
- **<var translate="no">ACCELERATOR_COUNT</var>**：選用。要附加至每部機器的加速器數量。
- **<var translate="no">MIN_REPLICA_COUNT</var>**：自動擴縮的副本數量下限。
- **<var translate="no">MAX_REPLICA_COUNT</var>**：自動擴縮的副本數量上限。
- **<var translate="no">METRIC_NAME</var>**：自動擴縮指標的識別碼。
- **<var translate="no">TARGET_THRESHOLD</var>**：指定指標的目標值。

```bash
gcloud ai endpoints deploy-model ENDPOINT_ID \
    --project=PROJECT_ID \
    --region=LOCATION \
    --model=MODEL_ID \
    --display-name=DEPLOYED_MODEL_DISPLAY_NAME \
    --machine-type=MACHINE_TYPE \
    --accelerator-type=ACCELERATOR_TYPE \
    --accelerator-count=ACCELERATOR_COUNT \
    --min-replica-count=MIN_REPLICA_COUNT \
    --max-replica-count=MAX_REPLICA_COUNT \
    --autoscaling-metric-specs=METRIC_NAME=TARGET_THRESHOLD
```

### REST

如要使用 REST API 部署模型時設定自動擴縮，請使用 [`projects.locations.endpoints.deployModel`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints/deployModel.md.txt) 方法。

使用任何請求資料之前，請先進行下列替換：

- **<var translate="no">ENDPOINT_ID</var>**：端點的 ID。
- **<var translate="no">PROJECT_ID</var>**：您的專案 ID。
- **<var translate="no">LOCATION</var>**：端點所在的區域。
- **<var translate="no">MODEL_ID</var>**：要部署的模型 ID。
- **<var translate="no">DEPLOYED_MODEL_DISPLAY_NAME</var>**：已部署模型的顯示名稱。
- **<var translate="no">MACHINE_TYPE</var>**：已部署模型的機器類型（例如 `n1-standard-4`）。
- **<var translate="no">ACCELERATOR_TYPE</var>**：選用。要附加的 GPU 加速器類型（例如 `NVIDIA_L4`）。
- **<var translate="no">ACCELERATOR_COUNT</var>**：選用。要附加至每部機器的加速器數量。
- **<var translate="no">MIN_REPLICA_COUNT</var>**：自動擴縮的副本數量下限。
- **<var translate="no">MAX_REPLICA_COUNT</var>**：自動擴縮的副本數量上限。
- **<var translate="no">METRIC_NAME</var>**：自動擴縮指標的識別碼。
- **<var translate="no">TARGET_THRESHOLD</var>**：指定指標的目標值。

HTTP 方法與網址：

```bash
POST https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/endpoints/ENDPOINT_ID:deployModel
```

請求 JSON 主體：

```json
{
  "deployedModel": {
    "model": "projects/PROJECT_ID/locations/LOCATION/models/MODEL_ID",
    "displayName": "DEPLOYED_MODEL_DISPLAY_NAME",
    "dedicatedResources": {
      "machineSpec": {
        "machineType": "MACHINE_TYPE",
        "acceleratorType": "ACCELERATOR_TYPE",
        "acceleratorCount": ACCELERATOR_COUNT
      },
      "minReplicaCount": MIN_REPLICA_COUNT,
      "maxReplicaCount": MAX_REPLICA_COUNT,
      "autoscalingMetricSpecs": [
        {
          "metricName": "METRIC_NAME",
          "target": TARGET_THRESHOLD
        }
      ]
    }
  }
}
```

對於 Pub/Sub 佇列大小自動擴縮 ([預覽版](https://cloud.google.com/products#product-launch-stages))，請使用 [`v1beta1` `projects.locations.endpoints.deployModel`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints/deployModel.md.txt) 方法，因為 [`monitoredResourceLabels`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/DedicatedResources.md.txt#AutoscalingMetricSpec) 僅支援於 `v1beta1` API。請進行下列額外替換：

- **<var translate="no">PUBSUB_SUBSCRIPTION_PROJECT_ID</var>**：Pub/Sub 訂閱項目的專案 ID。
- **<var translate="no">PUBSUB_SUBSCRIPTION_ID</var>**：Pub/Sub 訂閱項目的 ID。此欄位的長度上限為 63 個字元。

HTTP 方法與網址：

```bash
POST https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/endpoints/ENDPOINT_ID:deployModel
```

在請求 JSON 主體中，請按下列方式設定 `autoscalingMetricSpecs`：

```json
      "autoscalingMetricSpecs": [
        {
          "metricName": "pubsub.googleapis.com/subscription/num_undelivered_messages",
          "target": TARGET_THRESHOLD,
          "monitoredResourceLabels": {
            "project_id": "PUBSUB_SUBSCRIPTION_PROJECT_ID",
            "subscription_id": "PUBSUB_SUBSCRIPTION_ID"
          }
        }
      ]
```

### Python

Python SDK 的自動擴縮是透過 `deploy()` 函式呼叫中的參數名稱進行設定。範例指令使用以並行處理為基礎的自動擴縮做為範例。可設定的自動擴縮參數如下：

- autoscaling_target_cpu_utilization
- autoscaling_target_accelerator_duty_cycle
- autoscaling_target_dcgm_fi_dev_gpu_util
- autoscaling_target_vllm_gpu_cache_usage_perc
- autoscaling_target_vllm_num_requests_waiting
- autoscaling_target_request_count_per_minute

如要使用 Agent Platform SDK for Python 部署模型時設定自動擴縮：

執行程式碼之前，請先進行下列替換：

- **<var translate="no">PROJECT_ID</var>**：您的專案 ID。
- **<var translate="no">LOCATION</var>**：端點所在的區域。
- **<var translate="no">ENDPOINT_ID</var>**：端點的 ID。
- **<var translate="no">MODEL_ID</var>**：要部署的模型 ID。
- **<var translate="no">DEPLOYED_MODEL_DISPLAY_NAME</var>**：已部署模型的顯示名稱。
- **<var translate="no">MACHINE_TYPE</var>**：已部署模型的機器類型（例如 `n1-standard-4`）。
- **<var translate="no">ACCELERATOR_TYPE</var>**：選用。要附加的 GPU 加速器類型（例如 `NVIDIA_L4`）。
- **<var translate="no">ACCELERATOR_COUNT</var>**：選用。要附加至每部機器的加速器數量。
- **<var translate="no">MIN_REPLICA_COUNT</var>**：自動擴縮的副本數量下限。
- **<var translate="no">MAX_REPLICA_COUNT</var>**：自動擴縮的副本數量上限。
- **<var translate="no">METRIC_NAME</var>**：自動擴縮指標的識別碼。
- **<var translate="no">TARGET_THRESHOLD</var>**：指定指標的目標值。

```python
from google.cloud import aiplatform

# Initialize Agent Platform
aiplatform.init(project="PROJECT_ID", location="LOCATION")

# Get the model from Model Registry
model = aiplatform.Model("MODEL_ID")

# Get the endpoint
endpoint = aiplatform.Endpoint("ENDPOINT_ID")

# Deploy the model to the endpoint
model.deploy(
  endpoint=endpoint,
  machine_type="MACHINE_TYPE",
  accelerator_type="ACCELERATOR_TYPE",
  accelerator_count=ACCELERATOR_COUNT,
  min_replica_count=MIN_REPLICA_COUNT,
  max_replica_count=MAX_REPLICA_COUNT,
  autoscaling_target_request_count_per_minute=TARGET_THRESHOLD,
)
```

對於以 Pub/Sub 佇列大小指標為基礎的自動擴縮 ([預覽版](https://cloud.google.com/products#product-launch-stages)，僅支援 aiplatform_v1beta1)，需要額外的 Pub/Sub 訂閱資訊：

- **<var translate="no">PUBSUB_SUBSCRIPTION_PROJECT_ID</var>**：Pub/Sub 訂閱項目的專案 ID。
- **<var translate="no">PUBSUB_SUBSCRIPTION_ID</var>**：Pub/Sub 訂閱項目的 ID。

```python
from google.cloud import aiplatform_v1beta1 as aiplatform
from google.api_core.client_options import ClientOptions

# Initialize the EndpointServiceClient
client_options = ClientOptions(api_endpoint="LOCATION-aiplatform.googleapis.com")
client = aiplatform.EndpointServiceClient(client_options=client_options)

# Specify the location
location = "projects/PROJECT_NUMBER/locations/LOCATION"

model_name = "projects/PROJECT_NUMBER/locations/LOCATION/models/MODEL_ID"
autoscaling_metric_specs = [
    {"metric_name": "pubsub.googleapis.com/subscription/num_undelivered_messages", "target": TARGET_THRESHOLD, "monitored_resource_labels":{"project_id": "PUBSUB_SUBSCRIPTION_PROJECT_ID","subscription_id": "PUBSUB_SUBSCRIPTION_ID"}}
]

deployed_model = aiplatform.DeployedModel(
    model=model_name,
    display_name="DEPLOYED_MODEL_DISPLAY_NAME",
    dedicated_resources=aiplatform.DedicatedResources(
        machine_spec=aiplatform.MachineSpec(
            machine_type="MACHINE_TYPE"
        ),
        min_replica_count=MIN_REPLICA_COUNT,
        max_replica_count=MAX_REPLICA_COUNT,
        autoscaling_metric_specs=autoscaling_metric_specs
    )
)

deploy_request = aiplatform.DeployModelRequest(
    deployed_model=deployed_model,
    endpoint="projects/PROJECT_NUMBER/locations/LOCATION/endpoints/ENDPOINT_ID",
    traffic_split={"0": 100}
)

deploy_operation = client.deploy_model(deploy_request)
print("Long-running operation initiated to deploy model.")
deploy_operation.result()

print("Model deployed to endpoint.")
```

#### 更新自動擴縮設定

如要更新現有的自動擴縮設定，請使用下列其中一個介面：

### REST

如要使用 REST API 更新已部署模型的自動擴縮設定，請使用 [`projects.locations.endpoints.mutateDeployedModel`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints/mutateDeployedModel.md.txt) 方法。

使用任何請求資料之前，請先進行下列替換：

- **<var translate="no">ENDPOINT_ID</var>**：端點的 ID。
- **<var translate="no">PROJECT_ID</var>**：您的專案 ID。
- **<var translate="no">LOCATION</var>**：端點所在的區域。
- **<var translate="no">DEPLOYED_MODEL_ID</var>**：要更新的已部署模型 ID。
- **<var translate="no">MIN_REPLICA_COUNT</var>**：自動擴縮的副本數量新下限。
- **<var translate="no">MAX_REPLICA_COUNT</var>**：自動擴縮的副本數量新上限。
- **<var translate="no">METRIC_NAME</var>**：自動擴縮指標的識別碼。
- **<var translate="no">TARGET_THRESHOLD</var>**：指定指標的目標值。

HTTP 方法與網址：

```bash
POST https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/endpoints/ENDPOINT_ID:mutateDeployedModel
```

請求 JSON 主體：

```json
{
  "deployedModel": {
    "id": "DEPLOYED_MODEL_ID",
    "dedicatedResources": {
      "minReplicaCount": MIN_REPLICA_COUNT,
      "maxReplicaCount": MAX_REPLICA_COUNT,
      "autoscalingMetricSpecs": [
        {
          "metricName": "METRIC_NAME",
          "target": TARGET_THRESHOLD
        }
      ]
    }
  },
  "updateMask": {
    "paths": [
      "dedicated_resources.min_replica_count",
      "dedicated_resources.max_replica_count",
      "dedicated_resources.autoscaling_metric_specs"
    ]
  }
}
```

對於 Pub/Sub 佇列大小自動擴縮 ([預覽版](https://cloud.google.com/products#product-launch-stages))，請使用 [`v1beta1` `projects.locations.endpoints.mutateDeployedModel`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints/mutateDeployedModel.md.txt) 方法，因為 [`monitoredResourceLabels`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/DedicatedResources.md.txt#AutoscalingMetricSpec) 僅支援於 `v1beta1` API。請進行下列額外替換：

- **<var translate="no">PUBSUB_SUBSCRIPTION_PROJECT_ID</var>**：Pub/Sub 訂閱項目的專案 ID。
- **<var translate="no">PUBSUB_SUBSCRIPTION_ID</var>**：Pub/Sub 訂閱項目的 ID。此欄位的長度上限為 63 個字元。

HTTP 方法與網址：

```bash
POST https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/endpoints/ENDPOINT_ID:mutateDeployedModel
```

在請求 JSON 主體中，請按下列方式設定 `autoscalingMetricSpecs`：

```json
      "autoscalingMetricSpecs": [
        {
          "metricName": "pubsub.googleapis.com/subscription/num_undelivered_messages",
          "target": TARGET_THRESHOLD,
          "monitoredResourceLabels": {
            "project_id": "PUBSUB_SUBSCRIPTION_PROJECT_ID",
            "subscription_id": "PUBSUB_SUBSCRIPTION_ID"
          }
        }
      ]
```

### Scale To Zero ([預覽版](https://cloud.google.com/products#product-launch-stages))

Scale To Zero 功能可讓您在沒有流量時，自動將模型伺服器部署擴縮為零個副本，在此期間不會產生費用。

當流量抵達已縮減的目標端點時，系統會收到 `429 - Model is not yet ready for inference. Please wait while model completes scale-up from zero, then try your request again` 回應，請求會遭到捨棄，並向目標模型伺服器傳送擴增訊號。

如此一來，模型伺服器會從零擴增至 `DedicatedResources.initial_replica_count` 欄位中指定的值。預設值為 1。

此功能適用於下列使用情境：

- 定期長時間沒有流量的部署。
- 通常在營業時間內接收流量，其他時間處於閒置狀態的端點。

#### 啟用與使用方式

Scale To Zero 功能**無法**在共用公開端點上啟用。所有其他端點類型皆相容。

如要啟用 Scale To Zero，請在部署模型請求的 `DedicatedResources` 區段中指定 `min_replica_count=0`（以 Vertex Prediction API 的 v1beta1 版本為目標）。

**選用參數**

在 `DedicatedResources` 中，您可以指定 `initial_replica_count` 值，範圍介於 1 到 `max_replica_count` 之間（包含兩端）。

`DedicatedResources` 還新增了一個 `ScaleToZeroSpec` 區段，可讓您設定兩個與 Scale to Zero 相關的參數：

- `min_scaleup_period`：模型伺服器納入 Scale to Zero 評估之前的持續時間（以秒為單位）。即使沒有流量，在此持續時間過去之前，部署也不會嘗試縮減回零個副本。這可在初始部署與後續擴增事件期間提供緩衝值，之後再根據目標端點檢查流量（這可能導致部署縮減規模）。
  - 預設值：1 小時 (3600s)
  - 最小值：5 分鐘 (300s)
  - 最大值：8 小時 (28800s)。
- `idle_scaledown_period`：在將目標模型伺服器縮減為零個副本之前，沒有流量的持續時間（以秒為單位）。
  - 預設值：1 小時 (3600s)
  - 最小值：5 分鐘 (300s)
  - 最大值：8 小時 (28800s)。

**預期行為**

傳送至已縮減模型的請求會傳回 429 回應，並顯示 `Model is not yet ready for inference. Please wait and then try your request again`。

請稍候，然後再試一次請求。請注意，在此階段傳送的任何請求都會遭到捨棄。

**限制**

- Scale To Zero 僅相容於單一模型部署，且每個端點僅限一個模型。
- Scale To Zero 不支援多主機 GPU 或多主機 TPU 部署。不過，單一主機 GPU 或 TPU 部署相容。
- Scale To Zero 無法在共用公開端點上啟用，所有其他端點類型皆相容。
- 若沒有預留資源，從縮減狀態擴增回來時可能會遇到庫存不足的情況（視機器類型而定）。
- 擴縮為零超過 30 天的 DeployedModel（因未收到流量）會自動取消部署。

### gcloud

如要使用 gcloud CLI 部署模型時設定擴縮為零，請使用 [`gcloud beta ai endpoints deploy-model`](https://docs.cloud.google.com/sdk/gcloud/reference/ai/endpoints/deploy-model.md.txt) 指令。

使用任何指令資料之前，請先進行下列替換：

- **<var translate="no">ENDPOINT_ID</var>**：端點的 ID。
- **<var translate="no">PROJECT_ID</var>**：您的專案 ID。
- **<var translate="no">LOCATION</var>**：端點所在的區域。
- **<var translate="no">MODEL_ID</var>**：要部署的模型 ID。
- **<var translate="no">MACHINE_TYPE</var>**：已部署模型的機器類型（例如 `n1-standard-4`）。
- **<var translate="no">ACCELERATOR_TYPE</var>**：選用。要附加的 GPU 加速器類型（例如 `NVIDIA_L4`）。
- **<var translate="no">ACCELERATOR_COUNT</var>**：選用。要附加至每部機器的加速器數量。
- **<var translate="no">MIN_REPLICA_COUNT</var>**：自動擴縮的副本數量下限。
- **<var translate="no">MAX_REPLICA_COUNT</var>**：自動擴縮的副本數量上限。

```bash
gcloud beta ai endpoints deploy-model ENDPOINT_ID \
    --project=PROJECT_ID \
    --region=LOCATION \
    --model=MODEL_ID \
    --display-name=DEPLOYED_MODEL_DISPLAY_NAME \
    --machine-type=MACHINE_TYPE \
    --accelerator-type=ACCELERATOR_TYPE \
    --accelerator-count=ACCELERATOR_COUNT \
    --min-replica-count=MIN_REPLICA_COUNT \
    --max-replica-count=MAX_REPLICA_COUNT \
    --min-scaleup-period=300s \
    --idle-scaledown-period=300s
```

### REST

如要使用 REST API 部署模型時設定擴縮為零，請使用 [`projects.locations.endpoints.deployModel`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints/deployModel.md.txt) 方法。

使用任何請求資料之前，請先進行下列替換：

- **<var translate="no">ENDPOINT_ID</var>**：端點的 ID。
- **<var translate="no">PROJECT_ID</var>**：您的專案 ID。
- **<var translate="no">LOCATION</var>**：端點所在的區域。
- **<var translate="no">MODEL_ID</var>**：要部署的模型 ID。
- **<var translate="no">DEPLOYED_MODEL_DISPLAY_NAME</var>**：已部署模型的顯示名稱。
- **<var translate="no">MACHINE_TYPE</var>**：已部署模型的機器類型（例如 `n1-standard-4`）。
- **<var translate="no">ACCELERATOR_TYPE</var>**：選用。要附加的 GPU 加速器類型（例如 `NVIDIA_L4`）。
- **<var translate="no">ACCELERATOR_COUNT</var>**：選用。要附加至每部機器的加速器數量。
- **<var translate="no">MIN_REPLICA_COUNT</var>**：自動擴縮的副本數量下限。
- **<var translate="no">MAX_REPLICA_COUNT</var>**：自動擴縮的副本數量上限。

HTTP 方法與網址：

```bash
POST https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/endpoints/ENDPOINT_ID:deployModel
```

請求 JSON 主體：

```json
{
  "deployedModel": {
    "model": "projects/PROJECT_ID/locations/LOCATION/models/MODEL_ID",
    "displayName": "DEPLOYED_MODEL_DISPLAY_NAME",
    "dedicatedResources": {
      "machineSpec": {
        "machineType": "MACHINE_TYPE",
        "acceleratorType": "ACCELERATOR_TYPE",
        "acceleratorCount": ACCELERATOR_COUNT
      },
      "minReplicaCount": MIN_REPLICA_COUNT,
      "maxReplicaCount": MAX_REPLICA_COUNT,
      "scale_to_zero_spec": {
          "min_scaleup_period": "300s",
          "idle_scaledown_period": "300s",
      },
    }
  }
}
```

### Python

Python SDK 的擴縮為零是透過 v1beta1 API 用戶端進行設定。

執行程式碼之前，請先進行下列替換：

- **<var translate="no">PROJECT_ID</var>**：您的專案 ID。
- **<var translate="no">LOCATION</var>**：端點所在的區域。
- **<var translate="no">ENDPOINT_ID</var>**：端點的 ID。
- **<var translate="no">MODEL_ID</var>**：要部署的模型 ID。
- **<var translate="no">DEPLOYED_MODEL_DISPLAY_NAME</var>**：已部署模型的顯示名稱。
- **<var translate="no">MACHINE_TYPE</var>**：已部署模型的機器類型（例如 `n1-standard-4`）。
- **<var translate="no">ACCELERATOR_TYPE</var>**：選用。要附加的 GPU 加速器類型（例如 `NVIDIA_L4`）。
- **<var translate="no">ACCELERATOR_COUNT</var>**：選用。要附加至每部機器的加速器數量。
- **<var translate="no">MIN_REPLICA_COUNT</var>**：自動擴縮的副本數量下限。
- **<var translate="no">MAX_REPLICA_COUNT</var>**：自動擴縮的副本數量上限。
- **<var translate="no">METRIC_NAME</var>**：自動擴縮指標的識別碼。
- **<var translate="no">TARGET_THRESHOLD</var>**：指定指標的目標值。

```python
from google.cloud import aiplatform

# Initialize Agent Platform
aiplatform.init(project="PROJECT_ID", location="LOCATION")

# Get the model from Model Registry
model = aiplatform.Model("MODEL_ID")

# Get the endpoint
endpoint = aiplatform.Endpoint("ENDPOINT_ID")

# Deploy the model to the endpoint
model.deploy(
  endpoint=endpoint,
  machine_type="MACHINE_TYPE",
  accelerator_type="ACCELERATOR_TYPE",
  accelerator_count=ACCELERATOR_COUNT
  min_replica_count=MIN_REPLICA_COUNT,
  max_replica_count=MAX_REPLICA_COUNT,
  autoscaling_target_request_count_per_minute=TARGET_THRESHOLD,
)

import google.auth.transport.requests
import urllib3

# pip install google-cloud-aiplatform for this dependency
from google.cloud import aiplatform
from google.cloud.aiplatform_v1beta1.services import endpoint_service # For EndpointServiceClient
from google.cloud.aiplatform_v1beta1 import types as aiplatform_v1beta1_types # For message types

PROJECT_NUMBER = "PROJECT_ID"
LOCATION = "LOCATION"
ENDPOINT_DISPLAY_NAME = "stz-sdk-test"
MODEL_ID="MODEL_ID"

# Full resource name of your existing model in Model Registry
# e.g., "projects/your-gcp-project-id/locations/us-central1/models/your-model-id"
MODEL_RESOURCE_NAME = f"projects/{PROJECT_NUMBER}/locations/{LOCATION}/models/{MODEL_ID}"

# Deployment settings
MACHINE_TYPE = "MACHINE_TYPE"
ACCELERATOR_TYPE ="ACCELERATOR_TYPE",
ACCELERATOR_COUNT =ACCELERATOR_COUNT

# Disable InsecureRequestWarning for the requests part as in your snippet
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

# The AI Platform services require regional API endpoints.
client_options = {"api_endpoint": f"{LOCATION}-aiplatform.googleapis.com"}
endpoint_service_client = endpoint_service.EndpointServiceClient(client_options=client_options)

def main():
    aiplatform.init(project=PROJECT_NUMBER, location=LOCATION)
    model_to_deploy = aiplatform.Model(model_name=MODEL_RESOURCE_NAME) # Initialize model object

    try:
        # # --- 1. Create an Endpoint ---
        print(f"\nCreating endpoint '{ENDPOINT_DISPLAY_NAME}'...")
        endpoint = aiplatform.Endpoint.create(
            display_name=ENDPOINT_DISPLAY_NAME,
            project=PROJECT_NUMBER,
            location=LOCATION,
            sync=True, # Wait for creation to complete
            dedicated_endpoint_enabled=True,
        )
        print(f"Endpoint created: {endpoint.resource_name}")
        endpoint_numeric_id = endpoint.name # This is the numeric ID
        print(f"Numeric Endpoint ID for URL: {endpoint_numeric_id}")

        print(f"\nFetching model details for: {MODEL_RESOURCE_NAME}")
        model_to_deploy = aiplatform.Model(model_name=MODEL_RESOURCE_NAME)

        # --- 2. Deploy the Model ---
        print(f"\nDeploying model '{model_to_deploy.resource_name}' to endpoint '{endpoint.display_name}'...")
        deployed_model_config = aiplatform_v1beta1_types.DeployedModel(
            model=model_to_deploy.resource_name,
            dedicated_resources=aiplatform_v1beta1_types.DedicatedResources(
                machine_spec=aiplatform_v1beta1_types.MachineSpec(
                    machine_type=MACHINE_TYPE,
                    accelerator_type=ACCELERATOR_TYPE,
                    accelerator_count=ACCELERATOR_COUNT,
                ),
                initial_replica_count=1,
                min_replica_count=0,
                max_replica_count=1,
                scale_to_zero_spec=aiplatform_v1beta1_types.DedicatedResources.ScaleToZeroSpec(
                    min_scaleup_period=300,
                    idle_scaledown_period=300,
                )
            ),
        )

        deploy_model_request = aiplatform_v1beta1_types.DeployModelRequest(
            endpoint=endpoint.resource_name,
            deployed_model=deployed_model_config,
        )

        # Alternatively, if you've got an existing endpoint, use:
        # endpoint_path = endpoint_service_client.endpoint_path(
        #     project=PROJECT_NUMBER, location=LOCATION, endpoint={ENDPOINT_ID}
        # )

        # deploy_model_request = aiplatform_v1beta1_types.DeployModelRequest(
        #     endpoint=endpoint_path,
        #     deployed_model=deployed_model_config,
        # )

        print("\nSending v1beta1 DeployModelRequest...")
        operation = endpoint_service_client.deploy_model(request=deploy_model_request)

        print("Waiting for v1beta1 update deploy model operation to complete (this can take several minutes)...")
        operation.result()
        print("Model deployed successfully.")

    except Exception as e:
        print(f"\nAn error occurred: {e}")

if __name__ == "__main__":
    main()
```

### 管理資源用量

您可以 [監控端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/monitoring-metrics#endpoint_monitoring_metrics)，追蹤 CPU 與加速器使用率、請求數、延遲，以及目前與目標副本數等指標。這些資訊有助於您瞭解端點的資源用量與擴縮行為。

請注意，每個副本僅執行一個容器。也就是說，如果推論容器無法充分使用所選的運算資源，例如多核心機器的單執行緒程式碼，或是在進行推論時呼叫其他服務的自訂模型，您的節點可能不會擴增規模。

舉例來說，如果您使用 [FastAPI](https://fastapi.tiangolo.com/) 或任何可設定工作程序或執行緒數量的模型伺服器，在許多情況下，使用多個工作程序可以提高資源使用率，進而改善服務自動擴增副本數量的能力。

我們一般建議從每個核心一個工作程序或執行緒開始。如果您發現 CPU 使用率偏低，尤其是在高負載的情況下，或是因為 CPU 使用率偏低而導致模型無法擴增規模，請增加工作程序數量。另一方面，如果您發現使用率過高，且延遲比預期增加得更多，請嘗試減少工作程序數量。如果您已經只使用一個工作程序，請嘗試使用較小的機器類型。

### 擴縮行為與延遲

Gemini Enterprise Agent Platform 會使用前 5 分鐘的資料，每 15 秒調整一次副本數量。在每個 15 秒的週期中，系統會測量伺服器使用率，並根據下列公式產生目標副本數：

`target # of replicas = Ceil(current # of replicas * (current utilization / target utilization))`

舉例來說，如果您有兩個副本，使用率為 100%，目標為 4：

`4 = Ceil(3.33) = Ceil(2 * (100% / 60%))`

另一個範例，如果您有 10 個副本，使用率降至 1%，目標為 1：

`1 = Ceil(.167) = Ceil(10 * (1% / 60%))`

在每個 15 秒週期結束時，系統會將副本數量調整為前 5 分鐘內最高的目標值。請注意，由於系統選擇的是最高目標值，因此即使整體使用率非常低，在這 5 分鐘內使用率突然增加時，端點也不會縮減規模。另一方面，如果系統需要擴增規模，由於選擇的是最高目標值而非平均值，因此會在 15 秒內完成。

請注意，即使 Gemini Enterprise Agent Platform 調整了副本數量，啟動或關閉副本仍需要時間。因此，端點需要額外的延遲時間才能適應流量。造成這段時間的主要因素包括：

- 佈建及啟動 Compute Engine VM 所需的時間
- 從登錄檔下載容器所需的時間
- 從儲存空間載入模型所需的時間

瞭解模型在實際環境中的擴縮行為的最佳方式，就是執行負載測試，並針對模型與使用情境中重要的特性進行最佳化。如果自動擴縮器無法為您的應用程式快速擴增規模，請佈建足夠的 `min_replicas`，以處理預期的基準流量。

### 更新擴縮設定

如果您在部署模型時指定了 [`DedicatedResources`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/DedicatedResources.md.txt) 或 [`AutomaticResources`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/AutomaticResources.md.txt)，可以在不重新部署模型的情況下，呼叫 [`mutateDeployedModel`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints/mutateDeployedModel.md.txt) 來更新擴縮設定。

舉例來說，下列請求會更新 `max_replica`、`autoscaling_metric_specs`，並停用容器記錄。

    {
      "deployedModel": {
        "id": "2464520679043629056",
        "dedicatedResources": {
          "maxReplicaCount": 9,
          "autoscalingMetricSpecs": [
            {
              "metricName": "aiplatform.googleapis.com/prediction/online/cpu/utilization",
              "target": 50
            }
          ]
        },
        "disableContainerLogging": true
      },
      "update_mask": {
        "paths": [
          "dedicated_resources.max_replica_count",
          "dedicated_resources.autoscaling_metric_specs",
          "disable_container_logging"
        ]
      }
    }

使用注意事項：

- 您無法變更機器類型，也無法從 `DedicatedResources` 切換為 `AutomaticResources`（反之亦然）。唯一可以變更的擴縮設定欄位是：`min_replica`、`max_replica`、`required_replica` 與 `AutoscalingMetricSpec`（僅限 `DedicatedResources`）。
- 您必須在 `updateMask` 中列出每一個需要更新的欄位。未列出的欄位會遭到忽略。
- [DeployedModel](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints.md.txt#DeployedModel) 必須處於 `DEPLOYED` 狀態。每個已部署模型最多只能有一個作用中的異動作業。
- [`mutateDeployedModel`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints/mutateDeployedModel.md.txt) 也可讓您啟用或停用容器記錄。詳情請參閱 [線上推論記錄](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/online-prediction-logging)。
