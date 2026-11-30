---
title: "BatchDedicatedResources"
original_title: "BatchDedicatedResources"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/BatchDedicatedResources"
lastmod: "2026-06-09T17:57:02+00:00"
---

# BatchDedicatedResources

說明用於執行批次作業、專屬於某個模型且需要手動設定的資源。
欄位 `machineSpec` ``object (`MachineSpec`)`` 必要。不可變更。單一機器的規格。
`startingReplicaCount` `integer` 不可變更。批次作業開始時使用的機器副本數量。如果未設定，Agent Platform 會決定起始數量，不超過 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/BatchDedicatedResources#FIELDS.max_replica_count`
`maxReplicaCount` `integer` 不可變更。批次作業可擴充至的機器副本數量上限。預設值為 10。
`flexStart` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FlexStart`)`` 選填。不可變更。如果設定此值，請使用 DWS 資源來排程部署工作負載。參考資料：(<https://cloud.google.com/blog/products/compute/introducing-dynamic-workload-scheduler>)
`spot` `boolean` 選填。如果為 true，請在 [spot VMs](https://cloud.google.com/kubernetes-engine/docs/concepts/spot-vms) 上排程部署工作負載。

| JSON 表示法 |
|---|
| ``` { "machineSpec": { object (`MachineSpec`) }, "startingReplicaCount": integer, "maxReplicaCount": integer, "flexStart": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FlexStart`) }, "spot": boolean } ``` |
