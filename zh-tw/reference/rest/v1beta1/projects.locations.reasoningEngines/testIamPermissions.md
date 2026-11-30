---
title: "方法：projects.locations.reasoningEngines.testIamPermissions"
original_title: "Method: projects.locations.reasoningEngines.testIamPermissions"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines/testIamPermissions"
lastmod: "2026-09-02T20:34:10+00:00"
---

**完整名稱**：projects.locations.reasoningEngines.testIamPermissions

傳回呼叫者在指定資源上擁有的權限。若資源不存在，將傳回一組空的權限，而非 `NOT_FOUND` 錯誤。

注意：此作業旨在用於建置可感知權限的使用者介面和命令列工具，而非用於授權檢查。此作業可能會在未發出警告的情況下失效開放。

### 端點

post `https://{service-endpoint}/v1beta1/{resource}:testIamPermissions`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`resource` `string` 必填：要為其請求政策詳細資訊的資源。請參閱[資源名稱](https://cloud.google.com/apis/design/resource_names)以瞭解此欄位的適當值。

### 查詢參數

`permissions[]` `string` 要為 `resource` 檢查的權限集合。不允許使用含萬用字元的權限（例如 `*` 或 `storage.*`）。詳情請參閱 [IAM 總覽](https://cloud.google.com/iam/docs/overview#permissions)。

### 請求主體

請求主體必須為空。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/TestIamPermissionsResponse` 的執行個體。