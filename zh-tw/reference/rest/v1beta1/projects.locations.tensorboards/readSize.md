---
title: "方法：tensorboards.readSize"
original_title: "Method: tensorboards.readSize"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards/readSize"
lastmod: "2026-06-09T17:56:26+00:00"
---

# 方法：tensorboards.readSize

**完整名稱**：projects.locations.tensorboards.readSize

傳回指定 TensorBoard 執行個體的儲存空間大小。

### 端點

get `https://{service-endpoint}/v1beta1/{tensorboard}:readSize`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`tensorboard` `string` 必填。Tensorboard 資源的名稱。格式：`projects/{project}/locations/{location}/tensorboards/{tensorboard}`

### 請求主體

請求主體必須為空。

### 回應主體

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards/readSize#google.cloud.aiplatform.v1beta1.TensorboardService.ReadTensorboardSize` 的回應訊息。

若成功，回應主體包含下列結構的資料：
欄位 `storageSizeByte` `string (https://developers.google.com/discovery/v1/type-format format)` TensorBoard 的負載儲存空間大小。

| JSON 表示法 |
|---|
| ``` { "storageSizeByte": string } ``` |
