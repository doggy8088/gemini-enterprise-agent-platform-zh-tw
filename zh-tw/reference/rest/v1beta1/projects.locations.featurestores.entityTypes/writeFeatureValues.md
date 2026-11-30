---
title: "方法：projects.locations.featurestores.entityTypes.writeFeatureValues"
original_title: "Method: projects.locations.featurestores.entityTypes.writeFeatureValues"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featurestores.entityTypes/writeFeatureValues"
lastmod: "2026-10-22T16:02:32+00:00"
---

**完整名稱**：projects.locations.featurestores.entityTypes.writeFeatureValues

寫入 EntityType 中一個或多個實體的特徵值。

特徵值會合併至現有實體（若有的話）。要寫入的特徵值，其時間戳記必須在線上儲存保留期限內。

### 端點

post `https://{service-endpoint}/v1beta1/{entityType}:writeFeatureValues`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`entityType` `string` 必填。要寫入之實體所屬 EntityType 的資源名稱。值格式：`projects/{project}/locations/{location}/featurestores/
{featurestore}/entityTypes/{entityType}`。例如，對於預測使用者點擊網站的機器學習模型，EntityType ID 可能是 `user`。

### 請求主體

請求主體包含下列結構的資料：
欄位 `payloads[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featurestores.entityTypes/writeFeatureValues#WriteFeatureValuesPayload`)`` 必填。要寫入的實體。所有 `payloads` 合計最多可寫入 100,000 個特徵值。

### 回應主體

若成功，回應主體為空。

### IAM 權限

在 `entityType` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.entityTypes.writeFeatureValues`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。

## WriteFeatureValuesPayload

包含要為特定實體寫入的特徵值。
欄位 `entityId` `string` 必填。該實體的 ID。
`featureValues` ``map (key: string, value: object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FeatureValue`))`` 必填。要寫入的特徵值，從特徵 ID 對應至值。所有 payload 合計最多可寫入 100,000 個 `featureValues` 項目。特徵產生時間（以日為單位對齊）不得早於五年前（1825 天），也不得晚於一年後（366 天）。

| JSON representation |
|---|
| ``` { "entityId": string, "featureValues": { string: { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FeatureValue`) }, ... } } ``` |
