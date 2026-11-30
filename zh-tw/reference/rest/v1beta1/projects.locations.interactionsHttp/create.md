---
title: "方法：projects.locations.interactionsHttp.create"
original_title: "Method: projects.locations.interactionsHttp.create"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.interactionsHttp/create"
lastmod: "2026-10-22T16:02:47+00:00"
---

**完整名稱**：projects.locations.interactionsHttp.create

建立新的互動。

### 端點

post `https://{service-endpoint}/v1beta1/{parent}/interactionsHttp`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`parent` `string` 必填。此互動將建立於其中的上層資源。格式：`projects/{project}/locations/{location}`

僅支援 Vertex API 而已。

### 請求主體

請求主體包含下列結構的資料：
欄位 `httpBody` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/HttpBody`)`` 必填。要建立的互動。

### 回應主體

若成功，回應是一般 HTTP 回應，其格式由方法定義。

### IAM 權限

在 `parent` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.interactions.create`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。
