---
title: "方法：projects.locations.featureGroups.delete"
original_title: "Method: projects.locations.featureGroups.delete"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureGroups/delete"
lastmod: "2026-10-22T16:02:37+00:00"
---

**完整名稱**：projects.locations.featureGroups.delete

刪除單一 FeatureGroup。

### 端點

delete `https://{service-endpoint}/v1beta1/{name}`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`name` `string` 必填。要刪除的 FeatureGroup 的名稱。格式：`projects/{project}/locations/{location}/featureGroups/{featureGroup}`

### 查詢參數

`force` `boolean` 若設為 true，這個 FeatureGroup 下的所有特徵也會一併刪除。（否則，只有在 FeatureGroup 沒有任何特徵時，請求才會生效。）

### 請求主體

請求主體必須為空。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Operation` 的執行個體。

### IAM 權限

在 `name` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.featureGroups.delete`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。
