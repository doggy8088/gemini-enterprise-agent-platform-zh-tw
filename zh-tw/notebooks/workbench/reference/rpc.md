---
title: "Notebooks API"
original_title: "Notebooks API"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc"
lastmod: "2026-06-09T17:56:58+00:00"
---

# Notebooks API

Notebooks API 可讓您管理 Google Cloud 中的 Agent Platform Workbench 資源。

## 服務：notebooks.googleapis.com

建立 RPC 用戶端 Stub 需要服務名稱 `notebooks.googleapis.com`。

## `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.cloud.location#google.cloud.location.Locations`

| Methods ||
|---|---|
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.cloud.location#google.cloud.location.Locations.GetLocation` `` | 取得位置的相關資訊。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.cloud.location#google.cloud.location.Locations.ListLocations` `` | 列出此服務支援的位置相關資訊。 |

## `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.cloud.notebooks.v1#google.cloud.notebooks.v1.ManagedNotebookService`

| Methods ||
|---|---|
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.cloud.notebooks.v1#google.cloud.notebooks.v1.ManagedNotebookService.CreateRuntime` `` | 在指定的專案與位置建立新的 Runtime。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.cloud.notebooks.v1#google.cloud.notebooks.v1.ManagedNotebookService.DeleteRuntime` `` | 刪除單一 Runtime。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.cloud.notebooks.v1#google.cloud.notebooks.v1.ManagedNotebookService.GetRuntime` `` | 取得單一 Runtime 的詳細資料。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.cloud.notebooks.v1#google.cloud.notebooks.v1.ManagedNotebookService.ListRuntimes` `` | 列出指定專案與位置中的 Runtimes。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.cloud.notebooks.v1#google.cloud.notebooks.v1.ManagedNotebookService.MigrateRuntime` `` | 將現有的 Runtime 移轉至新的 Workbench Instance。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.cloud.notebooks.v1#google.cloud.notebooks.v1.ManagedNotebookService.ReportRuntimeEvent` `` | 回報並處理執行階段事件。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.cloud.notebooks.v1#google.cloud.notebooks.v1.ManagedNotebookService.ResetRuntime` `` | 重設受管理筆記本 Runtime。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.cloud.notebooks.v1#google.cloud.notebooks.v1.ManagedNotebookService.StartRuntime` `` | 啟動受管理筆記本 Runtime。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.cloud.notebooks.v1#google.cloud.notebooks.v1.ManagedNotebookService.StopRuntime` `` | 停止受管理筆記本 Runtime。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.cloud.notebooks.v1#google.cloud.notebooks.v1.ManagedNotebookService.SwitchRuntime` `` | 切換受管理筆記本 Runtime。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.cloud.notebooks.v1#google.cloud.notebooks.v1.ManagedNotebookService.UpdateRuntime` `` | 更新筆記本 Runtime 設定。 |

## `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.cloud.notebooks.v1#google.cloud.notebooks.v1.NotebookService`

| Methods ||
|---|---|
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.cloud.notebooks.v1#google.cloud.notebooks.v1.NotebookService.CreateEnvironment` `` | 建立新的 Environment。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.cloud.notebooks.v1#google.cloud.notebooks.v1.NotebookService.CreateExecution` `` | 在指定的專案與位置建立新的 Execution。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.cloud.notebooks.v1#google.cloud.notebooks.v1.NotebookService.CreateInstance` `` | 在指定的專案與位置建立新的 Instance。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.cloud.notebooks.v1#google.cloud.notebooks.v1.NotebookService.CreateSchedule` `` | 在指定的專案與位置建立新的排程筆記本。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.cloud.notebooks.v1#google.cloud.notebooks.v1.NotebookService.DeleteEnvironment` `` | 刪除單一 Environment。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.cloud.notebooks.v1#google.cloud.notebooks.v1.NotebookService.DeleteExecution` `` | 刪除執行作業 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.cloud.notebooks.v1#google.cloud.notebooks.v1.NotebookService.DeleteInstance` `` | 刪除單一 Instance。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.cloud.notebooks.v1#google.cloud.notebooks.v1.NotebookService.DeleteSchedule` `` | 刪除排程及所有相關工作 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.cloud.notebooks.v1#google.cloud.notebooks.v1.NotebookService.DiagnoseInstance` `` | 為指定的 Instance 建立診斷檔案並執行診斷工具。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.cloud.notebooks.v1#google.cloud.notebooks.v1.NotebookService.GetEnvironment` `` | 取得單一 Environment 的詳細資料。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.cloud.notebooks.v1#google.cloud.notebooks.v1.NotebookService.GetExecution` `` | 取得執行作業的詳細資料 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.cloud.notebooks.v1#google.cloud.notebooks.v1.NotebookService.GetInstance` `` | 取得單一 Instance 的詳細資料。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.cloud.notebooks.v1#google.cloud.notebooks.v1.NotebookService.GetInstanceHealth` `` | 檢查筆記本執行個體是否健康。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.cloud.notebooks.v1#google.cloud.notebooks.v1.NotebookService.GetSchedule` `` | 取得排程的詳細資料 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.cloud.notebooks.v1#google.cloud.notebooks.v1.NotebookService.IsInstanceUpgradeable` `` | 檢查筆記本執行個體是否可升級。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.cloud.notebooks.v1#google.cloud.notebooks.v1.NotebookService.ListEnvironments` `` | 列出專案中的環境。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.cloud.notebooks.v1#google.cloud.notebooks.v1.NotebookService.ListExecutions` `` | 列出指定專案與位置中的執行作業 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.cloud.notebooks.v1#google.cloud.notebooks.v1.NotebookService.ListInstances` `` | 列出指定專案與位置中的執行個體。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.cloud.notebooks.v1#google.cloud.notebooks.v1.NotebookService.ListSchedules` `` | 列出指定專案與位置中的排程。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.cloud.notebooks.v1#google.cloud.notebooks.v1.NotebookService.MigrateInstance` `` | 將現有的使用者代管筆記本移轉至 Workbench 執行個體。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.cloud.notebooks.v1#google.cloud.notebooks.v1.NotebookService.RegisterInstance` `` | 將現有的舊版筆記本執行個體註冊至 Notebooks API 伺服器。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.cloud.notebooks.v1#google.cloud.notebooks.v1.NotebookService.ReportInstanceInfo` `` | 允許筆記本執行個體向 Notebooks API 伺服器回報最新的執行個體資訊。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.cloud.notebooks.v1#google.cloud.notebooks.v1.NotebookService.ResetInstance` `` | 重設筆記本執行個體。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.cloud.notebooks.v1#google.cloud.notebooks.v1.NotebookService.RollbackInstance` `` | 將筆記本執行個體回復至先前版本。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.cloud.notebooks.v1#google.cloud.notebooks.v1.NotebookService.SetInstanceAccelerator` `` | 更新單一 Instance 的客體加速器。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.cloud.notebooks.v1#google.cloud.notebooks.v1.NotebookService.SetInstanceLabels` `` | 取代 Instance 的所有標籤。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.cloud.notebooks.v1#google.cloud.notebooks.v1.NotebookService.SetInstanceMachineType` `` | 更新單一 Instance 的機器類型。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.cloud.notebooks.v1#google.cloud.notebooks.v1.NotebookService.StartInstance` `` | 啟動筆記本執行個體。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.cloud.notebooks.v1#google.cloud.notebooks.v1.NotebookService.StopInstance` `` | 停止筆記本執行個體。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.cloud.notebooks.v1#google.cloud.notebooks.v1.NotebookService.UpdateInstanceConfig` `` | 更新筆記本執行個體設定。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.cloud.notebooks.v1#google.cloud.notebooks.v1.NotebookService.UpdateInstanceMetadataItems` `` | 新增／更新執行個體的中繼資料項目。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.cloud.notebooks.v1#google.cloud.notebooks.v1.NotebookService.UpdateShieldedInstanceConfig` `` | 更新單一 Instance 的 Shielded 執行個體設定。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.cloud.notebooks.v1#google.cloud.notebooks.v1.NotebookService.UpgradeInstance` `` | 將筆記本執行個體升級至最新版本。 |

## `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.cloud.notebooks.v2#google.cloud.notebooks.v2.NotebookService`

| Methods ||
|---|---|
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.cloud.notebooks.v2#google.cloud.notebooks.v2.NotebookService.CheckInstanceUpgradability` `` | 檢查筆記本執行個體是否可升級。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.cloud.notebooks.v2#google.cloud.notebooks.v2.NotebookService.CreateInstance` `` | 在指定的專案與位置建立新的 Instance。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.cloud.notebooks.v2#google.cloud.notebooks.v2.NotebookService.DeleteInstance` `` | 刪除單一 Instance。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.cloud.notebooks.v2#google.cloud.notebooks.v2.NotebookService.DiagnoseInstance` `` | 為指定的 Instance 建立診斷檔案並執行診斷工具。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.cloud.notebooks.v2#google.cloud.notebooks.v2.NotebookService.GetConfig` `` | 傳回各種設定參數。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.cloud.notebooks.v2#google.cloud.notebooks.v2.NotebookService.GetInstance` `` | 取得單一 Instance 的詳細資料。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.cloud.notebooks.v2#google.cloud.notebooks.v2.NotebookService.ListInstances` `` | 列出指定專案與位置中的執行個體。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.cloud.notebooks.v2#google.cloud.notebooks.v2.NotebookService.ResetInstance` `` | 重設筆記本執行個體。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.cloud.notebooks.v2#google.cloud.notebooks.v2.NotebookService.ResizeDisk` `` | 將筆記本執行個體磁碟調整為更大的容量。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.cloud.notebooks.v2#google.cloud.notebooks.v2.NotebookService.RestoreInstance` `` | RestoreInstance 會從 BackupSource 還原 Instance。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.cloud.notebooks.v2#google.cloud.notebooks.v2.NotebookService.RollbackInstance` `` | 將筆記本執行個體回復至先前版本。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.cloud.notebooks.v2#google.cloud.notebooks.v2.NotebookService.StartInstance` `` | 啟動筆記本執行個體。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.cloud.notebooks.v2#google.cloud.notebooks.v2.NotebookService.StopInstance` `` | 停止筆記本執行個體。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.cloud.notebooks.v2#google.cloud.notebooks.v2.NotebookService.UpdateInstance` `` | UpdateInstance 會更新 Instance。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.cloud.notebooks.v2#google.cloud.notebooks.v2.NotebookService.UpgradeInstance` `` | 將筆記本執行個體升級至最新版本。 |

## `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.iam.v1#google.iam.v1.IAMPolicy`

| Methods ||
|---|---|
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.iam.v1#google.iam.v1.IAMPolicy.GetIamPolicy` `` | 取得資源的存取控制政策。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.iam.v1#google.iam.v1.IAMPolicy.SetIamPolicy` `` | 在指定資源上設定存取控制政策。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.iam.v1#google.iam.v1.IAMPolicy.TestIamPermissions` `` | 傳回呼叫者在指定資源上擁有的權限。 |

## `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.longrunning#google.longrunning.Operations`

| Methods ||
|---|---|
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.longrunning#google.longrunning.Operations.CancelOperation` `` | 開始對長時間執行作業進行非同步取消。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.longrunning#google.longrunning.Operations.DeleteOperation` `` | 刪除長時間執行作業。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.longrunning#google.longrunning.Operations.GetOperation` `` | 取得長時間執行作業的最新狀態。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.longrunning#google.longrunning.Operations.ListOperations` `` | 列出符合請求中指定篩選器的作業。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.longrunning#google.longrunning.Operations.WaitOperation` `` | 等待指定的長時間執行作業完成，或達到指定的逾時上限，並傳回最新狀態。 |