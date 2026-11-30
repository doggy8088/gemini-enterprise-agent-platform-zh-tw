---
title: "方法：projects.locations.metadataStores.contexts.purge"
original_title: "Method: projects.locations.metadataStores.contexts.purge"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.metadataStores.contexts/purge"
lastmod: "2026-10-22T16:02:47+00:00"
---

**完整名稱**：projects.locations.metadataStores.contexts.purge

清除 Contexts。

### 端點

post `https://{service-endpoint}/v1beta1/{parent}/contexts:purge`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`parent` `string` 必填。要從中清除 Context 的中繼資料存放區。格式：`projects/{project}/locations/{location}/metadataStores/{metadatastore}`

### 請求主體

請求主體包含的資料結構如下：
欄位 `filter` `string` 必填。比對要清除之 Context 的必要篩選器。例如：`update_time <= 2020-11-19T11:30:00-04:00`。
`force` `boolean` 選填。表示實際執行清除的旗標。若將 `force` 設為 false，此方法會傳回即將刪除的 Context 名稱範例。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Operation` 的執行個體。

### IAM 權限

在 `parent` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.contexts.delete`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。
