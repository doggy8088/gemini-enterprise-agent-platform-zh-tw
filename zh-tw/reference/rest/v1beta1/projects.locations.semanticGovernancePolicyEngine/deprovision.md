---
title: "方法：projects.locations.semanticGovernancePolicyEngine.deprovision"
original_title: "Method: projects.locations.semanticGovernancePolicyEngine.deprovision"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.semanticGovernancePolicyEngine/deprovision"
lastmod: "2026-07-15T04:32:36+00:00"
---

**完整名稱**：projects.locations.semanticGovernancePolicyEngine.deprovision

取消佈建 SemanticGovernancePolicyEngine，並拆除相關的租戶專案、GKE 叢集和 PSC 服務連接。此作業無法復原。

傳回長時間執行的作業；請輪詢以確認完成。回應包含處於 DEPROVISIONING 狀態的 SemanticGovernancePolicyEngine。

### 端點

post `https://{service-endpoint}/v1beta1/{name}:deprovision`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`name` `string` 必填。要取消佈建的 SemanticGovernancePolicyEngine 資源名稱。格式：projects/{project}/locations/{location}/semanticGovernancePolicyEngine

### 要求主體

要求主體必須為空。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Operation` 的執行個體。