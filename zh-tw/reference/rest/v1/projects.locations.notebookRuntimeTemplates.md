---
title: "REST 資源：projects.locations.notebookRuntimeTemplates"
original_title: "REST Resource: projects.locations.notebookRuntimeTemplates"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.notebookRuntimeTemplates"
lastmod: "2026-06-09T17:56:36+00:00"
---

# REST 資源：projects.locations.notebookRuntimeTemplates

## 資源：NotebookRuntimeTemplate

範本會指定機器類型、執行階段版本、網路設定等執行階段設定。可從一個執行階段範本建立多個執行階段。
欄位 `name` `string` NotebookRuntimeTemplate 的資源名稱。
`displayName` `string` 必填。NotebookRuntimeTemplate 的顯示名稱。名稱長度最多可為 128 個字元，可由任何 UTF-8 字元組成。
`description` `string` NotebookRuntimeTemplate 的說明。
`isDefault
(deprecated)` `boolean`

> [!WARNING]
> This item is deprecated!

僅供輸出。已淘汰：此欄位沒有任何行為。請改用 notebookRuntimeType = 'ONE_CLICK'。

未指定時要使用的預設範本。
`machineSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/CustomJobSpec#MachineSpec`)`` 選填。不可變更。範本的單一機器規格。
`dataPersistentDiskSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/PersistentDiskSpec`)`` 選填。附加至執行階段做為資料磁碟儲存空間的 \[persistent disk\]\[https://cloud.google.com/compute/docs/disks/persistent-disks\] 規格。
`networkSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/NetworkSpec`)`` 選填。網路規格。
`serviceAccount
(deprecated)` `string`

> [!WARNING]
> This item is deprecated!

已淘汰：系統會忽略此欄位，改用「Agent Platform Notebook service Account」（[service-PROJECT_NUMBER@gcp-sa-aiplatform-vm.iam.gserviceaccount.com](mailto:service-PROJECT_NUMBER@gcp-sa-aiplatform-vm.iam.gserviceaccount.com)）做為執行階段工作負載的身分。詳情請參閱 <https://cloud.google.com/iam/docs/service-agents#vertex-ai-notebook-service-account>。如為 NotebookExecutionJob，請改用 NotebookExecutionJob.service_account。

執行階段工作負載執行時所用的服務帳戶。您可以在同一專案中使用任何服務帳戶，但必須具備服務帳戶使用者權限才能使用執行個體。

若未指定，則使用 [Compute Engine 預設服務帳戶](https://cloud.google.com/compute/docs/access/service-accounts#default_service_account)。
`etag` `string` 用於執行一致的讀取-修改-寫入更新。若未設定，則會執行盲目「overwrite」更新。
`labels` `map (key: string, value: string)` 用於整理 NotebookRuntimeTemplate 的使用者定義中繼資料標籤。

標籤鍵與值的長度不得超過 64 個字元（Unicode 碼位），只能包含小寫字母、數字字元、底線與連字號。允許使用國際字元。

如需更多標籤資訊與範例，請參閱 <https://goo.gl/xmQnxf>。
`idleShutdownConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/NotebookIdleShutdownConfig`)`` NotebookRuntimeTemplate 的閒置關機設定。只有在啟用閒置關機時，才會設定此設定。
`eucConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/NotebookEucConfig`)`` NotebookRuntimeTemplate 的 EUC 設定。
`createTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。建立此 NotebookRuntimeTemplate 的時間戳記。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的位移也接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`updateTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 NotebookRuntimeTemplate 最近一次更新的時間戳記。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的位移也接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`notebookRuntimeType` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/NotebookRuntimeType`)`` 選填。不可變更。筆記本執行階段範本的類型。
`shieldedVmConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/ShieldedVmConfig`)`` 選填。不可變更。執行階段 Shielded VM 規格。
`networkTags[]` `string` 選填。要新增至執行階段的 Compute Engine 標記（請參閱[為執行個體加上標記](https://cloud.google.com/vpc/docs/add-remove-network-tags)）。
`encryptionSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/EncryptionSpec`)`` 筆記本執行階段的客戶代管加密金鑰規格。
`softwareConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/NotebookSoftwareConfig`)`` 選填。筆記本執行階段的筆記本軟體設定。

| JSON 表示法 |
|---|
| ``` { "name": string, "displayName": string, "description": string, "isDefault": boolean, "machineSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/CustomJobSpec#MachineSpec`) }, "dataPersistentDiskSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/PersistentDiskSpec`) }, "networkSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/NetworkSpec`) }, "serviceAccount": string, "etag": string, "labels": { string: string, ... }, "idleShutdownConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/NotebookIdleShutdownConfig`) }, "eucConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/NotebookEucConfig`) }, "createTime": string, "updateTime": string, "notebookRuntimeType": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/NotebookRuntimeType`), "shieldedVmConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/ShieldedVmConfig`) }, "networkTags": [ string ], "encryptionSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/EncryptionSpec`) }, "softwareConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/NotebookSoftwareConfig`) } } ``` |

| ## 方法 ||
|---|---|
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.notebookRuntimeTemplates/create` | 建立 NotebookRuntimeTemplate。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.notebookRuntimeTemplates/delete` | 刪除 NotebookRuntimeTemplate。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.notebookRuntimeTemplates/get` | 取得 NotebookRuntimeTemplate。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.notebookRuntimeTemplates/getIamPolicy` | 取得資源的存取控制政策。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.notebookRuntimeTemplates/list` | 列出某個 Location 中的 NotebookRuntimeTemplate。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.notebookRuntimeTemplates/patch` | 更新 NotebookRuntimeTemplate。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.notebookRuntimeTemplates/setIamPolicy` | 在指定資源上設定存取控制政策。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.notebookRuntimeTemplates/testIamPermissions` | 傳回呼叫者在指定資源上擁有的權限。 |