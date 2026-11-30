---
title: "方法：notebookRuntimeTemplates.testIamPermissions"
original_title: "Method: notebookRuntimeTemplates.testIamPermissions"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.notebookRuntimeTemplates/testIamPermissions"
lastmod: "2026-06-09T17:57:15+00:00"
---

# 方法：notebookRuntimeTemplates.testIamPermissions

**完整名稱**：projects.locations.notebookRuntimeTemplates.testIamPermissions

傳回呼叫者在指定資源上擁有的權限。若資源不存在，此方法會傳回空的權限集合，而非 `NOT_FOUND` 錯誤。

注意：此作業的設計用途是建立可感知權限的使用者介面與命令列工具，而非用於授權檢查。此作業可能會在未發出警告的情況下「開放式失敗」。

### 端點

post `https://{service-endpoint}/v1beta1/{resource}:testIamPermissions`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`resource` `string` 必填：要請求其政策詳細資料的資源。如需此欄位的適當值，請參閱[資源名稱](https://cloud.google.com/apis/design/resource_names)。

### 查詢參數

`permissions[]` `string` 要為 `resource` 檢查的權限集合。不允許使用含有萬用字元的權限（例如 `*` 或 `storage.*`）。詳情請參閱 [IAM 總覽](https://cloud.google.com/iam/docs/overview#permissions)。

### 請求主體

請求主體必須為空。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/TestIamPermissionsResponse` 的執行個體。