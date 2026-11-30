---
title: "資源：SandboxEnvironmentTemplate"
original_title: "Resource: SandboxEnvironmentTemplate"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sandboxEnvironmentTemplates"
lastmod: "2026-09-02T20:34:10+00:00"
---

## 資源：SandboxEnvironmentTemplate

SandboxEnvironmentTemplate 的規格。SandboxEnvironmentTemplate 定義了建立 SandboxEnvironments 的範本。
欄位 `name` `string` 識別碼。 SandboxEnvironmentTemplate 的資源名稱。格式： `projects/{project}/locations/{location}/reasoningEngines/{reasoningEngine}/sandboxEnvironmentTemplates/{sandboxEnvironmentTemplate}`
`displayName` `string` 必填。 SandboxEnvironmentTemplate 的顯示名稱。
`createTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。 建立此 SandboxEnvironmentTemplate 的時間戳記。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的偏移量也可以接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`updateTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。 此 SandboxEnvironmentTemplate 最近一次更新的時間戳記。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的偏移量也可以接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`state` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sandboxEnvironmentTemplates#State`)`` 僅供輸出。 沙箱環境範本的狀態。
`egressControlConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sandboxEnvironmentTemplates#EgressControlConfig`)`` 選填。 此範本的輸出控制設定。
`ingressControlConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/PrivateServiceConnectConfig`)`` 選填。 此範本的私人輸入（PSC-E）設定。設定後，沙箱路由器會透過 PSC 服務附件以私人方式公開，讓 VPC-SC 客戶可以從自己的 VPC 透過私人端點（而非公開網際網路）連線。產生的服務附件會顯示於 `SandboxEnvironment.connection_info.service_attachment`。

此處僅適用 `PrivateServiceConnectConfig` 的 PSC-E（服務附件／輸入）部分：`enablePrivateServiceConnect` 與 `projectAllowlist`（允許連線的使用者專案）。巢狀的 `pscInterfaceConfig`（PSC-I／輸出）不適用於沙箱輸入；沙箱輸出改由 `egressControlConfig` 設定。
`useGkeTd` `boolean` 選填。 不可變更。 是否要透過 GKE TD 集區佈建 SandboxEnvironmentTemplate。
`sandbox_environment_category` `Union type` 支援的沙箱環境範本類別。以下是互斥欄位的清單。在回應中，最多只會設定其中一個欄位： `customContainerEnvironment` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sandboxEnvironmentTemplates#CustomContainerEnvironment`)`` 自訂容器工作負載的沙箱環境。
`defaultContainerEnvironment` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sandboxEnvironmentTemplates#DefaultContainerEnvironment`)`` 預設容器工作負載的沙箱環境。
互斥欄位到此結束。

| JSON 表示法 |
|---|
| ``` { "name": string, "displayName": string, "createTime": string, "updateTime": string, "state": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sandboxEnvironmentTemplates#State`), "egressControlConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sandboxEnvironmentTemplates#EgressControlConfig`) }, "ingressControlConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/PrivateServiceConnectConfig`) }, "useGkeTd": boolean, // sandbox_environment_category "customContainerEnvironment": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sandboxEnvironmentTemplates#CustomContainerEnvironment`) }, "defaultContainerEnvironment": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sandboxEnvironmentTemplates#DefaultContainerEnvironment`) } // Union type } ``` |

## CustomContainerEnvironment

為 BYOC 提供的自訂沙箱執行階段環境。
欄位 `customContainerSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sandboxEnvironmentTemplates#CustomContainerSpec`)`` 自訂容器環境的規格。
`ports[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sandboxEnvironmentTemplates#NetworkPort`)`` 要從容器公開的通訊埠。
`resources` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sandboxEnvironmentTemplates#ResourceRequirements`)`` 容器的資源請求與上限。

| JSON 表示法 |
|---|
| ``` { "customContainerSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sandboxEnvironmentTemplates#CustomContainerSpec`) }, "ports": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sandboxEnvironmentTemplates#NetworkPort`) } ], "resources": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sandboxEnvironmentTemplates#ResourceRequirements`) } } ``` |

## CustomContainerSpec

從自訂容器映像部署的規格。
欄位 `imageUri` `string` 必填。 要在每個工作站複本上執行的容器映像的 Artifact Registry Docker 映像 URI（例如 us-central1-docker.pkg.dev/my-project/my-repo/my-image:tag）。

| JSON 表示法 |
|---|
| ``` { "imageUri": string } ``` |

## NetworkPort

代表容器中的一個網路通訊埠。
欄位 `port` `integer` 選填。 要公開的通訊埠號碼。必須是有效的通訊埠號碼，介於 1 到 65535 之間。
`protocol` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sandboxEnvironmentTemplates#Protocol`)`` 選填。 通訊埠的通訊協定。若未指定，預設為 TCP。

| JSON 表示法 |
|---|
| ``` { "port": integer, "protocol": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sandboxEnvironmentTemplates#Protocol`) } ``` |

## Protocol

通訊埠的通訊協定。

| 列舉 ||
|---|---|
| `PROTOCOL_UNSPECIFIED` | 未指定的通訊協定。預設為 TCP。 |
| `TCP` | TCP 通訊協定。 |
| `UDP` | UDP 通訊協定。 |

## ResourceRequirements

定義每個由此範本建立的沙箱執行個體的資源請求與上限的訊息（參照 Kubernetes）。
欄位 `requests` `map (key: string, value: string)` 選填。 要求的運算資源量。鍵為資源名稱（例如 "cpu"、"memory"）。值為數量（例如 "250m"、"512Mi"）。
`limits` `map (key: string, value: string)` 選填。 允許的運算資源量上限。鍵為資源名稱（例如 "cpu"、"memory"）。值為數量（例如 "500m"、"1Gi"）。

| JSON 表示法 |
|---|
| ``` { "requests": { string: string, ... }, "limits": { string: string, ... } } ``` |

## DefaultContainerEnvironment

預設容器工作負載的預設沙箱執行階段環境。
欄位 `defaultContainerCategory` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sandboxEnvironmentTemplates#DefaultContainerCategory`)`` 必填。 預設容器映像的類別。
`resources` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sandboxEnvironmentTemplates#ResourceRequirements`)`` 選填。 預設容器的資源請求與上限。

| JSON 表示法 |
|---|
| ``` { "defaultContainerCategory": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sandboxEnvironmentTemplates#DefaultContainerCategory`), "resources": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sandboxEnvironmentTemplates#ResourceRequirements`) } } ``` |

## DefaultContainerCategory

預設容器映像的類別。

| 列舉 ||
|---|---|
| `DEFAULT_CONTAINER_CATEGORY_UNSPECIFIED` | 預設值。此值未使用。 |
| `DEFAULT_CONTAINER_CATEGORY_COMPUTER_USE` | Computer Use 的預設容器映像。 |
| `DEFAULT_CONTAINER_CATEGORY_SHELL_SANDBOX` | Shell Sandbox 的預設容器映像。 |

## State

代表沙箱環境範本的狀態。

| 列舉 ||
|---|---|
| `UNSPECIFIED` | 預設值。此值未使用。 |
| `PROVISIONING` | 正在為沙箱環境配置執行階段資源。 |
| `ACTIVE` | 沙箱執行階段已就緒，可提供服務。 |
| `DEPROVISIONING` | 沙箱執行階段已停止，正在執行拆除工作。 |
| `DELETED` | 沙箱已因底層執行階段失敗而終止。 |
| `FAILED` | 沙箱佈建失敗。 |

## EgressControlConfig

沙箱執行個體的輸出控制設定。
欄位 `internetAccess` `boolean` 選填。 是否允許網際網路存取。
`networkAttachment` `string` 選填。 客戶 VPC `NetworkAttachment` 的名稱，用於將 PSC 介面 IP 引入客戶 VPC 以供沙箱輸出使用。
`dnsPeeringConfigs[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sandboxEnvironmentTemplates#DnsPeeringConfig`)`` 選填。 DNS 對接設定，可讓沙箱輸出透過客戶 VPC 解析客戶內部網域。

| JSON 表示法 |
|---|
| ``` { "internetAccess": boolean, "networkAttachment": string, "dnsPeeringConfigs": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sandboxEnvironmentTemplates#DnsPeeringConfig`) } ] } ``` |

## DnsPeeringConfig

對接客戶私人 DNS 區域的設定，讓沙箱輸出可以透過客戶 VPC 解析客戶內部網域。
欄位 `domain` `string` 必填。 所對接區域的 DNS 名稱後綴，例如 "my-internal-domain.corp."。必須以點結尾。
`targetProject` `string` 必填。 代管包含 `domain` 的 Cloud DNS 代管區域的專案 ID。Agent Platform 服務代理需要在這個專案上具備 dns.peer 角色。
`targetNetwork` `string` 必填。 targetProject 中可看見 `domain` 所指定 DNS 區域的 VPC 網路名稱。

| JSON 表示法 |
|---|
| ``` { "domain": string, "targetProject": string, "targetNetwork": string } ``` |

| ## 方法 ||
|---|---|
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sandboxEnvironmentTemplates/create` | 在指定的推理引擎中建立 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sandboxEnvironmentTemplates#SandboxEnvironmentTemplate`。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sandboxEnvironmentTemplates/delete` | 刪除指定的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sandboxEnvironmentTemplates#SandboxEnvironmentTemplate`。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sandboxEnvironmentTemplates/get` | 取得指定的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sandboxEnvironmentTemplates#SandboxEnvironmentTemplate` 的詳細資訊。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sandboxEnvironmentTemplates/list` | 列出指定推理引擎中的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sandboxEnvironmentTemplates#SandboxEnvironmentTemplate`。 |