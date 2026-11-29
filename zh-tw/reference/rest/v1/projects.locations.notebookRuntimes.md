---
title: "REST 資源：projects.locations.notebookRuntimes"
original_title: "REST Resource: projects.locations.notebookRuntimes"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.notebookRuntimes"
lastmod: "2026-06-09T17:56:36+00:00"
---

# REST 資源：projects.locations.notebookRuntimes

## 資源：NotebookRuntime

執行階段是為特定使用者、針對特定 Notebook 檔案臨時配置的虛擬機器，並設有生命週期。預設執行階段的生命週期為 18 小時，自訂執行階段則自建立或上次升級起可使用 6 個月。
欄位 `name` `string` 僅供輸出。NotebookRuntime 的資源名稱。
`runtimeUser` `string` 必填。NotebookRuntime 的使用者電子郵件。
`notebookRuntimeTemplateRef` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.notebookRuntimes#NotebookRuntimeTemplateRef`)`` 僅供輸出。指向建立此 NotebookRuntime 所依據的 NotebookRuntimeTemplate 的參照。
`proxyUri` `string` 僅供輸出。用於存取 NotebookRuntime 的 Proxy 端點。
`createTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 NotebookRuntime 建立的時間戳記。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的位移也接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`updateTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 NotebookRuntime 最近一次更新的時間戳記。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的位移也接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`healthState` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.notebookRuntimes#HealthState`)`` 僅供輸出。NotebookRuntime 的健康狀態。
`displayName` `string` 必填。NotebookRuntime 的顯示名稱。名稱長度上限為 128 個字元，可包含任何 UTF-8 字元。
`description` `string` NotebookRuntime 的說明。
`serviceAccount` `string` 僅供輸出。已淘汰：此欄位已不再使用，執行階段工作負載身分改用「Agent Platform Notebook service Account」（[service-PROJECT_NUMBER@gcp-sa-aiplatform-vm.iam.gserviceaccount.com](mailto:service-PROJECT_NUMBER@gcp-sa-aiplatform-vm.iam.gserviceaccount.com)）。詳情請參閱 <https://cloud.google.com/iam/docs/service-agents#vertex-ai-notebook-service-account>。

NotebookRuntime 工作負載執行時所用的服務帳戶。
`runtimeState` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.notebookRuntimes#RuntimeState`)`` 僅供輸出。NotebookRuntime 的執行階段（執行個體）狀態。
`isUpgradable` `boolean` 僅供輸出。NotebookRuntime 是否可升級。
`labels` `map (key: string, value: string)` 含有使用者定義中繼資料的標籤，用於整理您的 NotebookRuntime。

標籤鍵與值的長度不得超過 64 個字元（Unicode 碼位），只能包含小寫字母、數字字元、底線與連字號。允許使用國際字元。一個 NotebookRuntime 最多可關聯 64 個使用者標籤（不含系統標籤）。

如需更多有關標籤的資訊與範例，請參閱 <https://goo.gl/xmQnxf>。系統保留的標籤鍵以 "aiplatform.googleapis.com/" 為前綴，且不可變更。NotebookRuntime 存在以下系統標籤：

- "aiplatform.googleapis.com/notebook_runtime_gce_instance_id"：僅供輸出，其值為 Compute Engine 執行個體識別碼。
- "aiplatform.googleapis.com/colab_enterprise_entry_service"：其值為 "bigquery" 或 "vertex"；若未設定，應為 "vertex"。此標籤用於描述進入服務，可能是 BigQuery 或 Vertex。
`expirationTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 NotebookRuntime 到期的時間戳記：1. 系統預先定義的 NotebookRuntime：建立後 24 小時。到期後，系統預先定義的執行階段將會刪除。2. 使用者建立的 NotebookRuntime：上次升級後 6 個月。到期後，使用者建立的執行階段將會停止，並允許升級。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的位移也接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`version` `string` 僅供輸出。NotebookRuntime 的 VM 作業系統映像檔版本。
`notebookRuntimeType` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/NotebookRuntimeType`)`` 僅供輸出。Notebook 執行階段的類型。
`machineSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/CustomJobSpec#MachineSpec`)`` 僅供輸出。Notebook 執行階段所用單一機器的規格。
`dataPersistentDiskSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/PersistentDiskSpec`)`` 僅供輸出。附加至 Notebook 執行階段、作為資料磁碟儲存空間的 \[persistent disk\]\[https://cloud.google.com/compute/docs/disks/persistent-disks\] 規格。
`networkSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/NetworkSpec`)`` 僅供輸出。Notebook 執行階段的網路規格。
`idleShutdownConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/NotebookIdleShutdownConfig`)`` 僅供輸出。Notebook 執行階段的閒置關機設定。
`eucConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/NotebookEucConfig`)`` 僅供輸出。Notebook 執行階段的 EUC 設定。
`shieldedVmConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/ShieldedVmConfig`)`` 僅供輸出。執行階段 Shielded VM 規格。
`networkTags[]` `string` 選填。要新增至執行階段的 Compute Engine 標記（請參閱[標記執行個體](https://cloud.google.com/vpc/docs/add-remove-network-tags)）。
`softwareConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/NotebookSoftwareConfig`)`` 僅供輸出。Notebook 執行階段的軟體設定。
`encryptionSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/EncryptionSpec`)`` 僅供輸出。Notebook 執行階段的客戶自管加密金鑰規格。
`satisfiesPzs` `boolean` 僅供輸出。保留供日後使用。
`satisfiesPzi` `boolean` 僅供輸出。保留供日後使用。

| JSON 表示法 |
|---|
| ``` { "name": string, "runtimeUser": string, "notebookRuntimeTemplateRef": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.notebookRuntimes#NotebookRuntimeTemplateRef`) }, "proxyUri": string, "createTime": string, "updateTime": string, "healthState": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.notebookRuntimes#HealthState`), "displayName": string, "description": string, "serviceAccount": string, "runtimeState": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.notebookRuntimes#RuntimeState`), "isUpgradable": boolean, "labels": { string: string, ... }, "expirationTime": string, "version": string, "notebookRuntimeType": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/NotebookRuntimeType`), "machineSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/CustomJobSpec#MachineSpec`) }, "dataPersistentDiskSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/PersistentDiskSpec`) }, "networkSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/NetworkSpec`) }, "idleShutdownConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/NotebookIdleShutdownConfig`) }, "eucConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/NotebookEucConfig`) }, "shieldedVmConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/ShieldedVmConfig`) }, "networkTags": [ string ], "softwareConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/NotebookSoftwareConfig`) }, "encryptionSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/EncryptionSpec`) }, "satisfiesPzs": boolean, "satisfiesPzi": boolean } ``` |

## NotebookRuntimeTemplateRef

指向 NotebookRuntimeTemplateRef。
欄位 `notebookRuntimeTemplate` `string` 不可變更。NotebookRuntimeTemplate 的資源名稱。

| JSON 表示法 |
|---|
| ``` { "notebookRuntimeTemplate": string } ``` |

## HealthState

NotebookRuntime 的子狀態，用於顯示健康狀態資訊。

| 列舉 ||
|---|---|
| `HEALTH_STATE_UNSPECIFIED` | 未指定健康狀態。 |
| `HEALTHY` | NotebookRuntime 處於健康狀態。適用於 ACTIVE 狀態。 |
| `UNHEALTHY` | NotebookRuntime 處於不健康狀態。適用於 ACTIVE 狀態。 |

## RuntimeState

NotebookRuntime 的子狀態，用於顯示執行階段狀態。NotebookRuntime 資源在這些子狀態下處於 ACTIVE 狀態。

| 列舉 ||
|---|---|
| `RUNTIME_STATE_UNSPECIFIED` | 未指定執行階段狀態。 |
| `RUNNING` | NotebookRuntime 處於執行中狀態。 |
| `BEING_STARTED` | NotebookRuntime 處於啟動中狀態。執行階段正從已停止狀態啟動時會處於此狀態。 |
| `BEING_STOPPED` | NotebookRuntime 處於停止中狀態。 |
| `STOPPED` | NotebookRuntime 處於已停止狀態。 |
| `BEING_UPGRADED` | NotebookRuntime 處於升級中狀態。正在升級過程中。 |
| `ERROR` | NotebookRuntime 無法正常啟動／停止。 |
| `INVALID` | NotebookRuntime 處於無效狀態。無法復原。 |

| ## 方法 ||
|---|---|
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.notebookRuntimes/assign` | 將 NotebookRuntime 指派給特定 Notebook 檔案的使用者。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.notebookRuntimes/delete` | 刪除 NotebookRuntime。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.notebookRuntimes/get` | 取得 NotebookRuntime。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.notebookRuntimes/list` | 列出指定位置中的 NotebookRuntime。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.notebookRuntimes/start` | 啟動 NotebookRuntime。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.notebookRuntimes/stop` | 停止 NotebookRuntime。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.notebookRuntimes/upgrade` | 升級 NotebookRuntime。 |