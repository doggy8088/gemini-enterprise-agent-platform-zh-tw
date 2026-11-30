---
title: "資源：SandboxEnvironment"
original_title: "Resource: SandboxEnvironment"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sandboxEnvironments"
lastmod: "2026-09-02T20:34:10+00:00"
---

## 資源：SandboxEnvironment

SandboxEnvironment 是一種容器化環境，可為 AI 代理提供可自訂的安全執行階段。
欄位 `name` `string` 識別碼。SandboxEnvironment 的名稱。
`displayName` `string` 必填。SandboxEnvironment 的顯示名稱。
`createTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。建立此 SandboxEnvironment 的時間戳記。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的偏移量也可以接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`updateTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 SandboxEnvironment 最近一次更新的時間戳記。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的偏移量也可以接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`state` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sandboxEnvironments#State`)`` 僅供輸出。SandboxEnvironment 的執行階段狀態。
`spec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sandboxEnvironments#SandboxEnvironmentSpec`)`` 選填。SandboxEnvironment 的設定。
`sandboxEnvironmentTemplate` `string` 選填。父層 Agent Engine 資源中指定的 SandboxEnvironmentTemplate 名稱，此 SandboxEnvironment 即由此建立。
`connectionInfo` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sandboxEnvironments#ConnectionInfo`)`` 僅供輸出。SandboxEnvironment 的連線資訊。
`latestSandboxEnvironmentSnapshot` `string` 僅供輸出。為此 SandboxEnvironment 拍攝的最新快照的資源名稱。
`owner` `string` 選填。此沙箱環境的擁有者資訊。沙箱只能從屬於同一擁有者的快照還原。若未設定，沙箱將建立為預設擁有者。
`sandboxEnvironmentSnapshot` `string` 選填。要用於建立此 SandboxEnvironment 的 SandboxEnvironmentSnapshot 的資源名稱。格式：`projects/{project}/locations/{location}/reasoningEngines/{reasoningEngine}/sandboxEnvironmentSnapshots/{sandboxEnvironmentSnapshot}`
`expiration` `Union type` SandboxEnvironment 的到期設定。若未設定，SandboxEnvironment 不會自動刪除。以下為互斥欄位清單。在回應中，最多只會設定其中一個欄位：`expireTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 選填。以 UTC 表示的此 SandboxEnvironment 視為到期的時間戳記。無論輸入時傳送的 `expiration` 為何，輸出時一定會提供此欄位。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的偏移量也可以接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`ttl` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#duration` format)`` 選填。僅供輸入。沙箱環境的 TTL。到期時間的計算方式為：現在時間 + TTL。

持續時間以秒為單位，最多九位小數，以 '`s`' 結尾。範例：`"3.5s"`。
互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { "name": string, "displayName": string, "createTime": string, "updateTime": string, "state": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sandboxEnvironments#State`), "spec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sandboxEnvironments#SandboxEnvironmentSpec`) }, "sandboxEnvironmentTemplate": string, "connectionInfo": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sandboxEnvironments#ConnectionInfo`) }, "latestSandboxEnvironmentSnapshot": string, "owner": string, "sandboxEnvironmentSnapshot": string, // expiration "expireTime": string, "ttl": string // Union type } ``` |

## 狀態

SandboxEnvironment 的狀態。

| Enums ||
|---|---|
| `STATE_UNSPECIFIED` | 預設值。此值未使用。 |
| `STATE_PROVISIONING` | 正在為沙箱環境配置執行階段資源。 |
| `STATE_RUNNING` | 沙箱執行階段已就緒，可提供服務。 |
| `STATE_DEPROVISIONING` | 沙箱執行階段已停止，正在執行拆除工作。 |
| `STATE_TERMINATED` | 沙箱因底層執行階段故障而終止。 |
| `STATE_DELETED` | 沙箱執行階段已刪除。 |
| `STATE_PAUSED` | 沙箱執行階段已暫停。 |
| `STATE_PAUSING` | 沙箱執行階段正在暫停。 |
| `STATE_RESUMING` | 沙箱執行階段正在恢復。 |
| `STATE_STOPPING` | 沙箱執行階段正在停止。 |

## SandboxEnvironmentSpec

SandboxEnvironment 的規格。
`useGkeTd` `boolean` 選填。不可變更。是否透過 GKE TD 集區佈建 SandboxEnvironment。不可變更。
欄位 `sandbox_environment_category` `Union type` 支援的沙箱執行階段環境類別。以下為互斥欄位清單。在回應中，最多只會設定其中一個欄位：`computerUseEnvironment` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sandboxEnvironments#ComputerUseEnvironment`)`` 選填。電腦使用環境。
`codeExecutionEnvironment` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sandboxEnvironments#CodeExecutionEnvironment`)`` 選填。程式碼執行環境。
`shellEnvironment` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sandboxEnvironments#ShellEnvironment`)`` 選填。用於執行殼層指令與指令碼的殼層環境。
互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { "useGkeTd": boolean, // sandbox_environment_category "computerUseEnvironment": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sandboxEnvironments#ComputerUseEnvironment`) }, "codeExecutionEnvironment": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sandboxEnvironments#CodeExecutionEnvironment`) }, "shellEnvironment": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sandboxEnvironments#ShellEnvironment`) } // Union type } ``` |

## ComputerUseEnvironment

此類型沒有欄位。
具有自訂設定的電腦使用環境。

## CodeExecutionEnvironment

具有自訂設定的程式碼執行環境。
欄位 `machineConfig` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sandboxEnvironments#MachineConfig`)`` 程式碼執行環境的機器設定。
`codeLanguage` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sandboxEnvironments#Language`)`` 此環境支援的程式設計語言。

| JSON 表示法 |
|---|
| ``` { "machineConfig": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sandboxEnvironments#MachineConfig`), "codeLanguage": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sandboxEnvironments#Language`) } ``` |

## MachineConfig

程式碼執行環境的機器設定。

| Enums ||
|---|---|
| `MACHINE_CONFIG_UNSPECIFIED` | 預設值：milligcu 2000、memory 1.5Gib |
| `MACHINE_CONFIG_VCPU4_RAM4GIB` | 預設值：milligcu 4000、memory 4 Gib |

## Language

程式碼執行環境支援的程式設計語言。

| Enums ||
|---|---|
| `LANGUAGE_UNSPECIFIED` | 預設值。此值未使用。 |
| `LANGUAGE_PYTHON` | 程式設計語言為 Python。 |
| `LANGUAGE_JAVASCRIPT` | 程式設計語言為 JavaScript。 |

## ShellEnvironment

此類型沒有欄位。
殼層環境。

## ConnectionInfo

SandboxEnvironment 的連線資訊。
欄位 `loadBalancerIp` `string` 僅供輸出。負載平衡器的 IP 位址。
`loadBalancerHostname` `string` 僅供輸出。負載平衡器的主機名稱。
`sandboxInternalIp` `string` 僅供輸出。SandboxEnvironment 的內部 IP 位址。
`routingToken` `string` 僅供輸出。SandboxEnvironment 的路由 token。
`serviceAttachment` `string` 僅供輸出。為此 SandboxEnvironment 的私人輸入而建立的 PSC-E 服務附件名稱。僅在範本啟用私人輸入時才會填入（請參閱 SandboxEnvironmentTemplate.ingress_control_config）。VPC-SC 客戶可使用此附件在其 VPC 中建立 PSC 端點。

| JSON 表示法 |
|---|
| ``` { "loadBalancerIp": string, "loadBalancerHostname": string, "sandboxInternalIp": string, "routingToken": string, "serviceAttachment": string } ``` |

| ## 方法 ||
|---|---|
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sandboxEnvironments/authorizeAccess` | 檢查呼叫者是否有權存取沙箱環境。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sandboxEnvironments/bidiExecute` | 使用沙箱環境以雙向串流執行。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sandboxEnvironments/create` | 在指定的推理引擎中建立 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sandboxEnvironments#SandboxEnvironment`。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sandboxEnvironments/delete` | 刪除指定的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sandboxEnvironments#SandboxEnvironment`。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sandboxEnvironments/execute` | 使用沙箱環境執行。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sandboxEnvironments/get` | 取得指定的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sandboxEnvironments#SandboxEnvironment` 的詳細資訊。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sandboxEnvironments/list` | 列出指定推理引擎中的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sandboxEnvironments#SandboxEnvironment`。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sandboxEnvironments/pause` | 暫停指定的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sandboxEnvironments#SandboxEnvironment`。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sandboxEnvironments/resume` | 恢復指定的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sandboxEnvironments#SandboxEnvironment`。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sandboxEnvironments/snapshot` | 拍攝指定的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sandboxEnvironments#SandboxEnvironment` 資源的快照，並建立 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sandboxEnvironmentSnapshots#SandboxEnvironmentSnapshot` 資源。 |