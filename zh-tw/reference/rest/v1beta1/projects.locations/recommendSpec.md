---
title: "方法：locations.recommendSpec"
original_title: "Method: locations.recommendSpec"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/recommendSpec"
lastmod: "2026-06-09T17:56:50+00:00"
---

# 方法：locations.recommendSpec

**完整名稱**： projects.locations.recommendSpec

取得 Model 的規格建議。此 API 由 UI、SDK 及內部系統呼叫。

### 端點

post `https://{service-endpoint}/v1beta1/{parent}:recommendSpec`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`parent` `string` 必填。要據以推薦規格的 Location 資源名稱。使用者必須具備在專案中進行呼叫的權限。格式：`projects/{project}/locations/{location}`。

### 請求主體

請求主體包含下列結構的資料：
欄位 `gcsUri` `string` 必填。自訂模型的 Google Cloud Storage URI，儲存權重與設定檔（可用於推斷基礎模型）。
`checkMachineAvailability` `boolean` 選填。若為 true，檢查建議區域的機器可用性。僅在機器可用的區域回傳機器規格。
`checkUserQuota` `boolean` 選填。若為 true，檢查建議區域的使用者配額。回傳機器可用的所有區域中的機器規格，以及每個區域中每種機器型別的使用者配額狀態。

### 回應主體

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/recommendSpec#google.cloud.aiplatform.v1beta1.ModelService.RecommendSpec` 的回應訊息。

若成功，回應主體包含下列結構的資料：
欄位 `baseModel` `string` 僅供輸出。用於微調自訂模型的基礎模型。
`recommendations[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/recommendSpec#Recommendation`)`` 僅供輸出。針對給定自訂權重模型的部署選項建議。
`specs[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/recommendSpec#MachineAndModelContainerSpec`)`` 僅供輸出。機器與模型容器規格。

| JSON 表示法 |
|---|
| ``` { "baseModel": string, "recommendations": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/recommendSpec#Recommendation`) } ], "specs": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/recommendSpec#MachineAndModelContainerSpec`) } ] } ``` |

## Recommendation

針對給定自訂權重模型，在一個區域中的一個部署選項的建議。包含機器與容器規格，以及使用者加速器配額狀態。
欄位 `region` `string` 部署規格（機器）的區域。
`spec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/recommendSpec#MachineAndModelContainerSpec`)`` 僅供輸出。機器與模型容器規格。
`userQuotaState` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/recommendSpec#QuotaState`)`` 僅供輸出。使用者加速器配額狀態。

| JSON 表示法 |
|---|
| ``` { "region": string, "spec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/recommendSpec#MachineAndModelContainerSpec`) }, "userQuotaState": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/recommendSpec#QuotaState`) } ``` |

## MachineAndModelContainerSpec

機器與模型容器規格。
欄位 `machineSpec` ``object (`MachineSpec`)`` 僅供輸出。機器規格。
`containerSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelContainerSpec`)`` 僅供輸出。模型容器規格。

| JSON 表示法 |
|---|
| ``` { "machineSpec": { object (`MachineSpec`) }, "containerSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelContainerSpec`) } } ``` |

## QuotaState

使用者加速器配額狀態。

| 列舉 ||
|---|---|
| `QUOTA_STATE_UNSPECIFIED` | 未指定配額狀態。無法取得配額資訊。 |
| `QUOTA_STATE_USER_HAS_QUOTA` | 使用者具備足夠的機器型別加速器配額。 |
| `QUOTA_STATE_NO_USER_QUOTA` | 使用者不具備足夠的機器型別加速器配額。 |