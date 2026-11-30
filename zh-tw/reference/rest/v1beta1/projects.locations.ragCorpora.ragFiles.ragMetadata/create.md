---
title: "方法：projects.locations.ragCorpora.ragFiles.ragMetadata.create"
original_title: "Method: projects.locations.ragCorpora.ragFiles.ragMetadata.create"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora.ragFiles.ragMetadata/create"
lastmod: "2026-11-07T05:27:57+00:00"
---

**完整名稱**：projects.locations.ragCorpora.ragFiles.ragMetadata.create

建立 RagMetadata。

### 端點

post `https://{service-endpoint}/v1beta1/{parent}/ragMetadata`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`parent` `string` 必填。 要建立此中繼資料的父層資源。格式：`projects/{projectNumber}/locations/{locationId}/ragCorpora/{ragCorpus}/ragFiles/{ragFile}`

### 查詢參數

`ragMetadataId` `string` 選填。 要用於中繼資料的 ID，若使用者選擇指定，該 ID 將成為中繼資料資源名稱的最後一個組成部分。否則，中繼資料 ID 將由系統產生。

此值長度上限為 63 個字元，有效字元為 /\[a-z\]\[0-9\]-/。第一個字元必須是字母，最後一個字元可以是字母或數字。

### 請求主體

請求主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora.ragFiles.ragMetadata#RagMetadata` 的執行個體。

### 回應主體

若成功，回應主體包含新建立的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora.ragFiles.ragMetadata#RagMetadata` 執行個體。

### IAM 權限

在 `parent` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.ragFiles.upload`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。