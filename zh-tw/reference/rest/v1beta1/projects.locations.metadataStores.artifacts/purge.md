---
title: "方法：projects.locations.metadataStores.artifacts.purge"
original_title: "Method: projects.locations.metadataStores.artifacts.purge"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.metadataStores.artifacts/purge"
lastmod: "2026-10-22T16:02:42+00:00"
---

**完整名稱**：projects.locations.metadataStores.artifacts.purge

清除 Artifacts。

### 端點

post `https://{service-endpoint}/v1beta1/{parent}/artifacts:purge`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`parent` `string` 必填。要從中清除 Artifacts 的 MetadataStore。格式：`projects/{project}/locations/{location}/metadataStores/{metadatastore}`

### 請求主體

請求主體包含下列結構的資料：
欄位 `filter` `string` 必填。用於比對要清除的 Artifacts 的必填篩選器。例如：`updateTime <= 2020-11-19T11:30:00-04:00`。
`force` `boolean` 選填。指出是否實際執行清除的旗標。若 `force` 設為 false，此方法會傳回將被刪除的 Artifact 名稱範例。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Operation` 的執行個體。

### IAM 權限

在 `parent` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.artifacts.delete`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。
