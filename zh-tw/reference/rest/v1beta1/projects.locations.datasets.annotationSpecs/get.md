---
title: "方法：projects.locations.datasets.annotationSpecs.get"
original_title: "Method: projects.locations.datasets.annotationSpecs.get"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.datasets.annotationSpecs/get"
lastmod: "2026-10-22T16:02:37+00:00"
---

**完整名稱**：projects.locations.datasets.annotationSpecs.get

取得 AnnotationSpec

### 端點

get `https://{service-endpoint}/v1beta1/{name}`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`name` `string` 必填。AnnotationSpec 資源的名稱。格式：`projects/{project}/locations/{location}/datasets/{dataset}/annotationSpecs/{annotationSpec}`

### 查詢參數

`readMask` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#field-mask` format)`` 指定要讀取哪些欄位的遮罩。

這是以逗號分隔的欄位完整名稱清單。範例：`"user.displayName,photo"`。

### 請求主體

請求主體必須為空。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.datasets.annotationSpecs#AnnotationSpec` 的執行個體。

### IAM 權限

在 `name` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.annotationSpecs.get`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。
