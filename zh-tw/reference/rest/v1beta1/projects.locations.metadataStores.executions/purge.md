---
title: "方法：projects.locations.metadataStores.executions.purge"
original_title: "Method: projects.locations.metadataStores.executions.purge"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.metadataStores.executions/purge"
lastmod: "2026-10-22T16:02:32+00:00"
---

**完整名稱**：projects.locations.metadataStores.executions.purge

清除 Executions。

### 端點

post `https://{service-endpoint}/v1beta1/{parent}/executions:purge`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`parent` `string` 必填。要從中清除 Execution 的中繼資料存放區。格式：`projects/{project}/locations/{location}/metadataStores/{metadatastore}`

### 請求主體

請求主體包含具有下列結構的資料：
欄位 `filter` `string` 必填。用於比對要清除的 Execution 的必要篩選條件。例如：`updateTime <= 2020-11-19T11:30:00-04:00`。
`force` `boolean` 選填。用於指示實際執行清除的旗標。若將 `force` 設為 false，此方法會傳回將被刪除的 Execution 名稱範例。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Operation` 的執行個體。

### IAM 權限

在 `parent` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.executions.delete`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。
