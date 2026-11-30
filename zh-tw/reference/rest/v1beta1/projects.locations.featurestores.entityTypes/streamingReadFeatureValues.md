---
title: "方法：projects.locations.featurestores.entityTypes.streamingReadFeatureValues"
original_title: "Method: projects.locations.featurestores.entityTypes.streamingReadFeatureValues"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featurestores.entityTypes/streamingReadFeatureValues"
lastmod: "2026-10-22T16:02:32+00:00"
---

**完整名稱**：projects.locations.featurestores.entityTypes.streamingReadFeatureValues

讀取多個實體的特徵值。視資料大小而定，不同實體的資料可能會拆分到多個回應中。

### 端點

post `https://{service-endpoint}/v1beta1/{entityType}:streamingReadFeatureValues`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`entityType` `string` 必填。實體類型的資源名稱。值格式：`projects/{project}/locations/{location}/featurestores/{featurestore}/entityTypes/{entityType}`。例如，對於預測使用者點擊網站的機器學習模型，EntityType ID 可能是 `user`。

### 請求主體

請求主體包含下列結構的資料：
欄位 `entityIds[]` `string` 必填。要讀取特徵值的實體 ID。ID 數量上限為 100 個。例如，對於預測使用者點擊網站的機器學習模型，實體 ID 可能是 `user_123`。
`featureSelector` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FeatureSelector`)`` 必填。選擇目標 EntityType 之特徵的選取器。特徵 ID 會去重複。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ReadFeatureValuesResponse` 執行個體的串流。

### IAM 權限

在 `entityType` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.entityTypes.streamingReadFeatureValues`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。
