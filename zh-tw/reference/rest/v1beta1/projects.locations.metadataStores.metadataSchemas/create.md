---
title: "方法：projects.locations.metadataStores.metadataSchemas.create"
original_title: "Method: projects.locations.metadataStores.metadataSchemas.create"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.metadataStores.metadataSchemas/create"
lastmod: "2026-10-22T16:02:42+00:00"
---

**完整名稱**：projects.locations.metadataStores.metadataSchemas.create

建立 MetadataSchema。

### 端點

post `https://{service-endpoint}/v1beta1/{parent}/metadataSchemas`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`parent` `string` 必填。要在其中建立 MetadataSchema 的 MetadataStore 資源名稱。格式：`projects/{project}/locations/{location}/metadataStores/{metadatastore}`

### 查詢參數

`metadataSchemaId` `string` 資源名稱中 {metadataSchema} 的部分，格式為：`projects/{project}/locations/{location}/metadataStores/{metadatastore}/metadataSchemas/{metadataschema}`。若未提供，MetadataStore 的 ID 將為服務產生的 UUID。長度必須為 4 至 128 個字元。有效字元為 `/[a-z][0-9]-/`。在父項 Location 的所有 MetadataSchema 中必須是唯一的。（否則請求將失敗並傳回 ALREADY_EXISTS；若呼叫者無法查看既有的 MetadataSchema，則傳回 PERMISSION_DENIED。）

### 請求主體

請求主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.metadataStores.metadataSchemas#MetadataSchema` 的執行個體。

### 回應主體

若成功，回應主體包含新建立的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.metadataStores.metadataSchemas#MetadataSchema` 執行個體。

### IAM 權限

在 `parent` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.metadataSchemas.create`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。
