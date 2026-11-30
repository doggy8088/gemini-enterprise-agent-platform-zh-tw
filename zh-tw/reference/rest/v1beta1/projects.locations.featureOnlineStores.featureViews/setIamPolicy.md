---
title: "方法：featureViews.setIamPolicy"
original_title: "Method: featureViews.setIamPolicy"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews/setIamPolicy"
lastmod: "2026-06-09T17:56:22+00:00"
---

# 方法：featureViews.setIamPolicy

**完整名稱**：projects.locations.featureOnlineStores.featureViews.setIamPolicy

在指定資源上設定存取控管政策。會取代任何現有政策。

可能會傳回 `NOT_FOUND`、`INVALID_ARGUMENT` 與 `PERMISSION_DENIED` 錯誤。

### 端點

post `https://{service-endpoint}/v1beta1/{resource}:setIamPolicy`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`resource` `string` 必填：要為其指定政策的資源。如需此欄位的適當值，請參閱[資源名稱](https://cloud.google.com/apis/design/resource_names)。

### 請求主體

請求主體包含下列結構的資料：
欄位 `policy` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/Policy`)`` 必填：要套用至 `resource` 的完整政策。政策大小上限為數十 KB。空白政策是有效的政策，但某些 Google Cloud 服務（例如 Projects）可能會拒絕。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/Policy` 的執行個體。
