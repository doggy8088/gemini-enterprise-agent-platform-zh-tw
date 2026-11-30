---
title: "方法：tensorboards.readUsage"
original_title: "Method: tensorboards.readUsage"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards/readUsage"
lastmod: "2026-06-09T17:56:54+00:00"
---

# 方法：tensorboards.readUsage

**完整名稱**：projects.locations.tensorboards.readUsage

傳回指定 TensorBoard 執行個體的每月活躍使用者清單。

### 端點

get `https://{service-endpoint}/v1beta1/{tensorboard}:readUsage`   
其中 `{service-endpoint}` 是[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints) 之一。

### 路徑參數

`tensorboard` `string` 必填。Tensorboard 資源的名稱。格式： `projects/{project}/locations/{location}/tensorboards/{tensorboard}`

### 請求主體

請求主體必須為空。

### 回應主體

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards/readUsage#google.cloud.aiplatform.v1beta1.TensorboardService.ReadTensorboardUsage` 的回應訊息。

若成功，回應主體包含下列結構的資料：
欄位 `monthlyUsageData` ``map (key: string, value: object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards/readUsage#PerMonthUsageData`))`` 將年-月（YYYYMM）字串對應至每月的用量資料。

| JSON 表示法 |
|---|
| ``` { "monthlyUsageData": { string: { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards/readUsage#PerMonthUsageData`) }, ... } } ``` |

## PerMonthUsageData

每月用量資料
欄位 `userUsageData[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards/readUsage#PerUserUsageData`)`` 指定月份中每位使用者的用量資料。

| JSON 表示法 |
|---|
| ``` { "userUsageData": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards/readUsage#PerUserUsageData`) } ] } ``` |

## PerUserUsageData

每位使用者的用量資料。
欄位 `username` `string` 使用者的使用者名稱
`viewCount` `string (https://developers.google.com/discovery/v1/type-format format)` 使用者於 Tensorboard 內讀取資料的次數。

| JSON 表示法 |
|---|
| ``` { "username": string, "viewCount": string } ``` |