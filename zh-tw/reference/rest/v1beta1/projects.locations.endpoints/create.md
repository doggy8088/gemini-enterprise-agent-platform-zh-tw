---
title: "方法：projects.locations.endpoints.create"
original_title: "Method: projects.locations.endpoints.create"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints/create"
lastmod: "2026-10-22T16:02:37+00:00"
---

**完整名稱**：projects.locations.endpoints.create

建立 Endpoint。

### 端點

post `https://{service-endpoint}/v1beta1/{parent}/endpoints`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`parent` `string` 必填。要在其中建立 Endpoint 的 Location 資源名稱。格式：`projects/{project}/locations/{location}`

### 查詢參數

`endpointId` `string` 不可變更。要用於 endpoint 的 ID，此 ID 將成為 endpoint 資源名稱的最後一個元件。若未提供，Agent Platform 會為此 ID 產生一個值。

若第一個字元是字母，此值最多可為 63 個字元，有效字元為 `[a-z0-9-]`。最後一個字元必須是字母或數字。

若第一個字元是數字，此值最多可為 9 個字元，有效字元為 `[0-9]`，且不得以零開頭。

使用 HTTP/JSON 時，此欄位會根據查詢字串引數填入，例如 `?endpointId=12345`。這是未包含在 URI 或主體中的欄位的備援機制。

### 請求主體

請求主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints#Endpoint` 的執行個體。

### 回應主體

若成功，回應主體包含新建立的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Operation` 執行個體。

### IAM 權限

在 `parent` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.endpoints.create`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs).