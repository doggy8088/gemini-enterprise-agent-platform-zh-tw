---
title: "方法：projects.locations.interactions.delete"
original_title: "Method: projects.locations.interactions.delete"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.interactions/delete"
lastmod: "2026-10-22T16:02:37+00:00"
---

> [!WARNING]
> This item is deprecated!

**完整名稱**：projects.locations.interactions.delete

刪除互動。

### 端點

delete `https://{service-endpoint}/v1beta1/{name}`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`name` `string` 必填。要刪除的互動名稱。格式：interactions/{interaction}

### 請求主體

請求主體必須為空。

### 回應主體

若成功，回應主體為空。

### IAM 權限

在 `name` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.interactions.delete`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。
