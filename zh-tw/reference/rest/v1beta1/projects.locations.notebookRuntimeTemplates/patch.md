---
title: "方法：projects.locations.notebookRuntimeTemplates.patch"
original_title: "Method: projects.locations.notebookRuntimeTemplates.patch"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.notebookRuntimeTemplates/patch"
lastmod: "2026-10-22T16:02:42+00:00"
---

**完整名稱**：projects.locations.notebookRuntimeTemplates.patch

更新 NotebookRuntimeTemplate。

### 端點

patch `https://{service-endpoint}/v1beta1/{notebookRuntimeTemplate.name}`   
`PATCH https://{service-endpoint}/v1beta1/{notebookRuntimeTemplate.name}`

其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`notebookRuntimeTemplate.name` `string` NotebookRuntimeTemplate 的資源名稱。

### 查詢參數

`updateMask` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#field-mask` format)`` 必填。更新遮罩適用於此資源。如需 `FieldMask` 定義，請參閱 `https://protobuf.dev/reference/protobuf/google.protobuf#field-mask`。輸入格式：`{paths: "${updated_field}"}` 可更新的欄位：

- `encryptionSpec.kms_key_name`
- `displayName`
- `softwareConfig.post_startup_script_config.post_startup_script`
- `softwareConfig.post_startup_script_config.post_startup_script_url`
- `softwareConfig.post_startup_script_config.post_startup_script_behavior`
- `softwareConfig.env`
- `softwareConfig.colab_image.release_name`
- `softwareConfig.custom_container_config.image_uri`

這是以逗號分隔的欄位完整名稱清單。範例：`"user.displayName,photo"`。

### 請求主體

請求主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.notebookRuntimeTemplates#NotebookRuntimeTemplate` 的執行個體。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.notebookRuntimeTemplates#NotebookRuntimeTemplate` 的執行個體。

### IAM 權限

在 `name` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.notebookRuntimeTemplates.update`

如需更多資訊，請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。