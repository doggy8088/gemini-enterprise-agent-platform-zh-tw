---
title: "DedicatedResources"
original_title: "DedicatedResources"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/DedicatedResources"
lastmod: "2026-06-09T17:57:07+00:00"
---

# DedicatedResources

專屬於 DeployedModel 或 DeployedIndex 的資源說明，這類資源需要較高程度的手動設定。
欄位 `machineSpec` ``object (`MachineSpec`)`` 必填。不可變更。所使用單一機器的規格。
`minReplicaCount` `integer` 必填。不可變更。將一律部署的機器副本數量下限。這個值必須大於或等於 1。

如果流量增加，可能會動態部署到更多副本上；流量減少時，部分額外的副本可能會被釋放。
`maxReplicaCount` `integer` 不可變更。流量增加時可能部署的副本數量上限。如果要求的值太大，部署會發生錯誤，但如果部署成功，就能保證可以擴充到該數量的副本（服務中斷的情況除外）。如果流量增加到超過最大副本數量所能處理的程度，部分流量將會被捨棄。如果未提供這個值，將使用 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/DedicatedResources#FIELDS.min_replica_count` 做為預設值。

這個欄位的值會影響 Agent Platform CPU 與 GPU 配額的計費。具體來說，系統會依據 (maxReplicaCount \* 所選機器類型的核心數) 以及 (maxReplicaCount \* 每個副本的 GPU 數量) 向您收費。
`requiredReplicaCount` `integer` 選填。部署成功所需的可用副本數量。只有在需要部分部署／變更時才需要這個欄位。如果已設定，部署／變更作業會在 availableReplicaCount 達到 requiredReplicaCount 時成功，其餘副本將會重試。如果未設定，預設的 requiredReplicaCount 將為 minReplicaCount。
`initialReplicaCount` `integer` 不可變更。工作負載從零開始擴充時，或在 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/DedicatedResources#FIELDS.min_replica_count` = 0 的情況下建立工作負載時，所部署的初始副本數量。當 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/DedicatedResources#FIELDS.min_replica_count` \> 0（表示未啟用縮減至零功能）時，不應設定 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/DedicatedResources#FIELDS.initial_replica_count`。當 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/DedicatedResources#FIELDS.min_replica_count` = 0（表示已啟用縮減至零功能）時，`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/DedicatedResources#FIELDS.initial_replica_count` 應大於零，但不得大於 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/DedicatedResources#FIELDS.max_replica_count`。
`autoscalingMetricSpecs[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/DedicatedResources#AutoscalingMetricSpec`)`` 不可變更。覆寫資源使用率指標（CPU 使用率、加速器的工作週期等）目標值（若未設定，預設為 60）的指標規格。每個指標最多只允許一個項目。

如果 `machineSpec.accelerator_count` 大於 0，自動擴縮會同時依據 CPU 使用率與加速器的工作週期指標，在任一指標超過目標值時擴充，在兩個指標都低於目標值時縮減。兩個指標的預設目標值都是 60。

如果 `machineSpec.accelerator_count` 為 0，自動擴縮將只依據 CPU 使用率指標，預設目標值為 60（若未明確設定）。

例如，在 Online Prediction 的情況下，如果您想將目標 CPU 使用率覆寫為 80，應該將 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/DedicatedResources#AutoscalingMetricSpec.FIELDS.metric_name` 設定為 `aiplatform.googleapis.com/prediction/online/cpu/utilization`，並將 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/DedicatedResources#AutoscalingMetricSpec.FIELDS.target` 設定為 `80`。
`spot` `boolean` 選填。如果為 true，請將部署工作負載排程到 [spot VMs](https://cloud.google.com/kubernetes-engine/docs/concepts/spot-vms) 上。
`flexStart` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FlexStart`)`` 選填。不可變更。如果已設定，請使用 DWS 資源來排程部署工作負載。參考資料：(<https://cloud.google.com/blog/products/compute/introducing-dynamic-workload-scheduler>)
`scaleToZeroSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/DedicatedResources#ScaleToZeroSpec`)`` 選填。縮減至零功能的規格。

| JSON 表示法 |
|---|
| ``` { "machineSpec": { object (`MachineSpec`) }, "minReplicaCount": integer, "maxReplicaCount": integer, "requiredReplicaCount": integer, "initialReplicaCount": integer, "autoscalingMetricSpecs": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/DedicatedResources#AutoscalingMetricSpec`) } ], "spot": boolean, "flexStart": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FlexStart`) }, "scaleToZeroSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/DedicatedResources#ScaleToZeroSpec`) } } ``` |

## AutoscalingMetricSpec

定義目標資源使用率（CPU 使用率、加速器的工作週期等）的指標規格，用於計算所需的副本數量。
欄位 `metricName` `string` 必填。資源指標名稱。支援的指標：

- 針對 Online Prediction：
- `aiplatform.googleapis.com/prediction/online/accelerator/duty_cycle`
- `aiplatform.googleapis.com/prediction/online/cpu/utilization`
- `aiplatform.googleapis.com/prediction/online/request_count`
- `pubsub.googleapis.com/subscription/num_undelivered_messages`
- `prometheus.googleapis.com/vertex_dcgm_fi_dev_gpu_util`
- `prometheus.googleapis.com/vertex_vllm_gpu_cache_usage_perc`
- `prometheus.googleapis.com/vertex_vllm_num_requests_waiting`
`target` `integer` 給定指標的目標資源使用率百分比（1% - 100%）；一旦實際使用量與目標值偏離一定百分比，機器副本數量就會改變。如果未提供，預設值為 60（代表 60%）。
`monitoredResourceLabels` `map (key: string, value: string)` 選填。Cloud Monitoring 受監控資源標籤，以鍵值對的形式提供，用於指標篩選。請參閱 Cloud Monitoring 標籤 <https://cloud.google.com/monitoring/api/v3/metric-model#generic-label-info>

| JSON 表示法 |
|---|
| ``` { "metricName": string, "target": integer, "monitoredResourceLabels": { string: string, ... } } ``` |

## ScaleToZeroSpec

縮減至零功能的規格。
欄位 `minScaleupPeriod` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#duration` format)`` 選填。部署擴充後，在評估流量以決定是否可能縮減之前的最短持續時間。\[MinValue=300\] (5 分鐘) \[MaxValue=28800\] (8 小時)

以秒為單位的持續時間，最多可有九位小數位數，結尾為 '`s`'。範例：`"3.5s"`。
`idleScaledownPeriod` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#duration` format)`` 選填。無流量後再縮減至零之前的持續時間。\[MinValue=300\] (5 分鐘) \[MaxValue=28800\] (8 小時)

以秒為單位的持續時間，最多可有九位小數位數，結尾為 '`s`'。範例：`"3.5s"`。

| JSON 表示法 |
|---|
| ``` { "minScaleupPeriod": string, "idleScaledownPeriod": string } ``` |
