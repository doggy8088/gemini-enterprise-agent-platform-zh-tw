---
title: "方法：projects.locations.metadataStores.artifacts.create"
original_title: "Method: projects.locations.metadataStores.artifacts.create"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.metadataStores.artifacts/create"
lastmod: "2026-10-22T16:02:32+00:00"
---

**完整名稱**：projects.locations.metadataStores.artifacts.create

建立與 MetadataStore 相關聯的 Artifact。

### 端點

post `https://{service-endpoint}/v1beta1/{parent}/artifacts`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`parent` `string` 必填。要在其中建立 Artifact 的 MetadataStore 資源名稱。格式：`projects/{project}/locations/{location}/metadataStores/{metadatastore}`

### 查詢參數

`artifactId` `string` 資源名稱中 {artifact} 的部分，格式為：`projects/{project}/locations/{location}/metadataStores/{metadatastore}/artifacts/{artifact}`。若未提供，Artifact 的 ID 將為服務產生的 UUID。長度必須為 4 至 128 個字元。有效字元為 `/[a-z][0-9]-/`。在父項 MetadataStore 的所有 Artifacts 中必須是唯一的。（否則請求將失敗並傳回 ALREADY_EXISTS；若呼叫者無法查看既有的 Artifact，則傳回 PERMISSION_DENIED。）

### 請求主體

請求主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.metadataStores.artifacts#Artifact` 的執行個體。

### 回應主體

若成功，回應主體包含新建立的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.metadataStores.artifacts#Artifact` 執行個體。

### IAM 權限

在 `parent` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.artifacts.create`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。
