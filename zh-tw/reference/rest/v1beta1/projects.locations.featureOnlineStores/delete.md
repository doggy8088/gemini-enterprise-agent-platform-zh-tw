---
title: "方法：projects.locations.featureOnlineStores.delete"
original_title: "Method: projects.locations.featureOnlineStores.delete"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores/delete"
lastmod: "2026-10-22T16:02:47+00:00"
---

**完整名稱**：projects.locations.featureOnlineStores.delete

刪除單一 FeatureOnlineStore。FeatureOnlineStore 不得包含任何 FeatureView。

### 端點

delete `https://{service-endpoint}/v1beta1/{name}`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`name` `string` 必填。要刪除的 FeatureOnlineStore 名稱。格式：`projects/{project}/locations/{location}/featureOnlineStores/{featureOnlineStore}`

### 查詢參數

`force` `boolean` 如果設為 true，此 FeatureOnlineStore 的所有 FeatureView 與 Feature 也會一併刪除。（否則，只有在 FeatureOnlineStore 沒有 FeatureView 的情況下，請求才會生效。）

### 請求主體

請求主體必須為空。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Operation` 的執行個體。

### IAM 權限

需要 `name` 資源具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.featureOnlineStores.delete`

詳情請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。
