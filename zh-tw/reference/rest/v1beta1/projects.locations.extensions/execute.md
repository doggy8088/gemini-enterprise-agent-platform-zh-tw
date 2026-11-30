---
title: "方法：projects.locations.extensions.execute"
original_title: "Method: projects.locations.extensions.execute"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.extensions/execute"
lastmod: "2026-10-22T16:02:32+00:00"
---

**完整名稱**：projects.locations.extensions.execute

針對指定 Extension 執行請求。

### 端點

post `https://{service-endpoint}/v1beta1/{name}:execute`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`name` `string` 必填。此 Extension 的名稱（識別碼）；格式：`projects/{project}/locations/{location}/extensions/{extension}`

### 請求主體

請求主體包含下列結構的資料：
欄位 `operationId` `string` 必填。要在此 Extension 中執行的作業所需 ID，如 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.extensions#ExtensionOperation.FIELDS.operation_id` 中所定義。
`operationParams` ``object (`https://protobuf.dev/reference/protobuf/google.protobuf#struct` format)`` 選填。執行此作業時將使用的請求參數。

結構應為對應表的形式，以參數名稱為鍵、實際參數值為值。例如，若此作業要求將參數 "name" 設為 "abc"，您可以將其設為類似 {"name": "abc"} 的值。
`runtimeAuthConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.extensions#AuthConfig`)`` 選填。執行階段提供的驗證設定，用於覆寫 \[Extension.manifest.auth_config\]\[\] 中的預設值。AuthConfig.auth_type 應與 \[Extension.manifest.auth_config\]\[\] 中的值相符。

### 回應主體

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.extensions/execute#google.cloud.aiplatform.v1beta1.ExtensionExecutionService.ExecuteExtension` 的回應訊息。

若成功，回應主體包含下列結構的資料：
欄位 `content` `string` 來自此 Extension 的回應內容。內容應符合此 Extension 資訊清單／OpenAPI 規格中的 response.content 結構描述。

| JSON 表示法 |
|---|
| ``` { "content": string } ``` |

### IAM 權限

在 `name` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.extensions.execute`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。
