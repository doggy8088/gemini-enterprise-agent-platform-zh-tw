---
title: "REST 資源：projects.locations.deploymentResourcePools"
original_title: "REST Resource: projects.locations.deploymentResourcePools"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.deploymentResourcePools"
lastmod: "2026-06-09T17:57:20+00:00"
---

# REST 資源：projects.locations.deploymentResourcePools

## 資源：DeploymentResourcePool

說明可由多個 DeployedModels 共用的資源，其底層規格由 DedicatedResources 組成。
欄位 `name` `string` 不可變更。DeploymentResourcePool 的資源名稱。格式：`projects/{project}/locations/{location}/deploymentResourcePools/{deploymentResourcePool}`
`dedicatedResources` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/DedicatedResources`)`` 必填。DeploymentResourcePool 使用的底層 DedicatedResources。
`encryptionSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/EncryptionSpec`)`` DeploymentResourcePool 的客戶自管加密金鑰規格。若設定此項目，此 DeploymentResourcePool 將由這個金鑰保護。端點及其部署所在的 DeploymentResourcePool 必須具有相同的 EncryptionSpec。
`serviceAccount` `string` DeploymentResourcePool 容器執行時所使用的服務帳戶。請指定服務帳戶的電子郵件地址。若未指定此服務帳戶，容器會以無法存取資源專案的服務帳戶執行。

將模型部署至此 DeploymentResourcePool 的使用者，必須在此服務帳戶上具備 `iam.serviceAccounts.actAs` 權限。
`disableContainerLogging` `boolean` 若 DeploymentResourcePool 部署了自訂訓練的模型或 AutoML 表格模型，DeploymentResourcePool 的容器預設會將 `stderr` 與 `stdout` 串流傳送至 Cloud Logging。請注意，記錄會產生費用，適用 [Cloud Logging 定價](https://cloud.google.com/logging/pricing)。

使用者可將此旗標設為 true，以停用容器記錄。
`createTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 DeploymentResourcePool 建立的時間戳記。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的位移也接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`satisfiesPzs` `boolean` 僅供輸出。保留供日後使用。
`satisfiesPzi` `boolean` 僅供輸出。保留供日後使用。

| JSON 表示法 |
|---|
| ``` { "name": string, "dedicatedResources": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/DedicatedResources`) }, "encryptionSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/EncryptionSpec`) }, "serviceAccount": string, "disableContainerLogging": boolean, "createTime": string, "satisfiesPzs": boolean, "satisfiesPzi": boolean } ``` |

| ## 方法 ||
|---|---|
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.deploymentResourcePools/create` | 建立 DeploymentResourcePool。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.deploymentResourcePools/delete` | 刪除 DeploymentResourcePool。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.deploymentResourcePools/get` | 取得 DeploymentResourcePool。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.deploymentResourcePools/list` | 列出 Location 中的 DeploymentResourcePools。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.deploymentResourcePools/patch` | 更新 DeploymentResourcePool。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.deploymentResourcePools/queryDeployedModels` | 列出已部署於此 DeploymentResourcePool 的 DeployedModels。 |
