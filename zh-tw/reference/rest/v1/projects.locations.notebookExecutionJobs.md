---
title: "NotebookExecutionJob"
original_title: "NotebookExecutionJob"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.notebookExecutionJobs"
lastmod: "2026-09-02T20:34:10+00:00"
---

## 資源：NotebookExecutionJob

NotebookExecutionJob 代表一次筆記本執行的執行個體。
欄位 `name` `string` 僅供輸出。此 NotebookExecutionJob 的資源名稱。格式：`projects/{projectId}/locations/{location}/notebookExecutionJobs/{job_id}`
`displayName` `string` NotebookExecutionJob 的顯示名稱。名稱長度上限為 128 個字元，可由任何 UTF-8 字元組成。
`executionTimeout` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#duration` format)`` 執行作業的最長執行時間（以秒為單位，預設為 86400 秒／24 小時）。

以秒為單位的持續時間，最多九位小數位數，以 '`s`' 結尾。範例：`"3.5s"`。
`scheduleResourceName` `string` 若此作業由 Schedule 觸發，則為該 Schedule 的資源名稱。格式：`projects/{projectId}/locations/{location}/schedules/{scheduleId}`
`jobState` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/JobState`)`` 僅供輸出。NotebookExecutionJob 的狀態。
`status` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Status`)`` 僅供輸出。NotebookExecutionJob 完成時會填入此欄位。筆記本執行期間發生錯誤時，會填入錯誤詳細資訊。
`createTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 NotebookExecutionJob 建立時的時間戳記。

使用 RFC 3339，產生的輸出一定會以 Z 為準進行正規化，並使用 0、3、6 或 9 位小數位數。除了 "Z" 以外的偏移量也可以接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`updateTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 NotebookExecutionJob 最近一次更新時的時間戳記。

使用 RFC 3339，產生的輸出一定會以 Z 為準進行正規化，並使用 0、3、6 或 9 位小數位數。除了 "Z" 以外的偏移量也可以接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`labels` `map (key: string, value: string)` 用來整理 NotebookExecutionJobs 的使用者定義中繼資料標籤。

標籤鍵與值的長度不得超過 64 個字元（Unicode 碼位），只能包含小寫字母、數字字元、底線與破折號。允許使用國際字元。

如需更多關於標籤的資訊與範例，請參閱 <https://goo.gl/xmQnxf>。系統保留的標籤鍵以 "aiplatform.googleapis.com/" 為前綴，且不可變更。
`kernelName` `string` 筆記本執行期間要使用的核心名稱。若未設定，會使用預設核心。
`encryptionSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/EncryptionSpec`)`` 筆記本執行作業的客戶自控加密金鑰規格。若 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.notebookRuntimeTemplates#NotebookRuntimeTemplate` 設有加密規格，系統會自動填入此欄位。
`notebook_source` `Union type` 輸入筆記本。以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `dataformRepositorySource` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.notebookExecutionJobs#NotebookExecutionJob.DataformRepositorySource`)`` 指向單一檔案筆記本存放庫的 Dataform Repository。
`gcsNotebookSource` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.notebookExecutionJobs#NotebookExecutionJob.GcsNotebookSource`)`` 指向 ipynb 檔案的 Cloud Storage 網址。格式：`gs://bucket/notebookFile.ipynb`
`directNotebookSource` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.notebookExecutionJobs#NotebookExecutionJob.DirectNotebookSource`)`` 輸入筆記本檔案的內容。
互斥欄位結束。 `environment_spec` `Union type` 執行作業要使用的運算設定。以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `notebookRuntimeTemplateResourceName` `string` 用來取得運算設定的 NotebookRuntimeTemplate。
`customEnvironmentSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.notebookExecutionJobs#NotebookExecutionJob.CustomEnvironmentSpec`)`` 執行作業的自訂運算設定。
互斥欄位結束。 `execution_sink` `Union type` 儲存筆記本執行結果的位置。以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `gcsOutputUri` `string` 要上傳結果的 Cloud Storage 位置。格式：`gs://bucket-name`
互斥欄位結束。 `execution_identity` `Union type` 執行作業時使用的身分。以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `executionUser` `string` 執行作業時使用的使用者電子郵件。僅 Colab 執行階段支援。
`serviceAccount` `string` 執行作業時使用的服務帳戶。
互斥欄位結束。 `runtime_environment` `Union type` 筆記本執行作業的執行階段環境。若未指定，會使用 Colab 的預設執行階段。以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `workbenchRuntime` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.notebookExecutionJobs#NotebookExecutionJob.WorkbenchRuntime`)`` 筆記本執行要使用的 Workbench 執行階段設定。
互斥欄位結束。

| JSON 表示法 |
|---|
| ``` { "name": string, "displayName": string, "executionTimeout": string, "scheduleResourceName": string, "jobState": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/JobState`), "status": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Status`) }, "createTime": string, "updateTime": string, "labels": { string: string, ... }, "kernelName": string, "encryptionSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/EncryptionSpec`) }, // notebook_source "dataformRepositorySource": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.notebookExecutionJobs#NotebookExecutionJob.DataformRepositorySource`) }, "gcsNotebookSource": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.notebookExecutionJobs#NotebookExecutionJob.GcsNotebookSource`) }, "directNotebookSource": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.notebookExecutionJobs#NotebookExecutionJob.DirectNotebookSource`) } // Union type // environment_spec "notebookRuntimeTemplateResourceName": string, "customEnvironmentSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.notebookExecutionJobs#NotebookExecutionJob.CustomEnvironmentSpec`) } // Union type // execution_sink "gcsOutputUri": string // Union type // execution_identity "executionUser": string, "serviceAccount": string // Union type // runtime_environment "workbenchRuntime": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.notebookExecutionJobs#NotebookExecutionJob.WorkbenchRuntime`) } // Union type } ``` |

### DataformRepositorySource

包含輸入筆記本的 Dataform Repository。
欄位 `dataformRepositoryResourceName` `string` Dataform Repository 的資源名稱。格式：`projects/{projectId}/locations/{location}/repositories/{repository_id}`
`commitSha` `string` 讀取存放庫時使用的 commit SHA。若未設定，會讀取 HEAD 的檔案。

| JSON 表示法 |
|---|
| ``` { "dataformRepositoryResourceName": string, "commitSha": string } ``` |

### GcsNotebookSource

輸入筆記本的 Cloud Storage URI。
欄位 `uri` `string` 指向 ipynb 檔案的 Cloud Storage URI。格式：`gs://bucket/notebookFile.ipynb`
`generation` `string` 要讀取的 Cloud Storage 物件版本。若未設定，會讀取物件的目前版本。請參閱 <https://cloud.google.com/storage/docs/metadata#generation-number>。

| JSON 表示法 |
|---|
| ``` { "uri": string, "generation": string } ``` |

### DirectNotebookSource

ipynb 格式的輸入筆記本內容。
欄位 `content` `string (https://developers.google.com/discovery/v1/type-format format)` 輸入筆記本檔案的 base64 編碼內容。

base64 編碼的字串。

| JSON 表示法 |
|---|
| ``` { "content": string } ``` |

### CustomEnvironmentSpec

執行作業要使用的運算設定。
欄位 `machineSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/CustomJobSpec#MachineSpec`)`` 執行作業的單一機器規格。
`persistentDiskSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/PersistentDiskSpec`)`` 要附加至執行作業的持續性磁碟規格。
`networkSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/NetworkSpec`)`` 執行作業要使用的網路設定。

| JSON 表示法 |
|---|
| ``` { "machineSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/CustomJobSpec#MachineSpec`) }, "persistentDiskSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/PersistentDiskSpec`) }, "networkSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/NetworkSpec`) } } ``` |

### WorkbenchRuntime

此類型沒有欄位。
以 Workbench Instances 為基礎的環境設定。

| ## 方法 ||
|---|---|
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.notebookExecutionJobs/create` | 建立 NotebookExecutionJob。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.notebookExecutionJobs/delete` | 刪除 NotebookExecutionJob。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.notebookExecutionJobs/get` | 取得 NotebookExecutionJob。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.notebookExecutionJobs/list` | 列出某個位置中的 NotebookExecutionJobs。 |