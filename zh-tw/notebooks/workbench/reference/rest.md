---
title: "Notebooks API"
original_title: "Notebooks API"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest"
lastmod: "2026-06-09T17:56:40+00:00"
---

# Notebooks API

Notebooks API 可讓您管理 Google Cloud 中的 Agent Platform Workbench 資源。

## 服務：notebooks.googleapis.com

如要呼叫此服務，建議您使用 Google 提供的[用戶端程式庫](https://cloud.google.com/apis/docs/client-libraries-explained)。如果您的應用程式需要使用自己的程式庫來呼叫此服務，請在發出 API 請求時使用下列資訊。

### 探索文件

「[探索文件](https://developers.google.com/discovery/v1/reference/apis)」是可用於描述與取用 REST API 的機器可讀規格，用於建構用戶端程式庫、IDE 外掛程式，以及其他與 Google API 互動的工具。一項服務可能會提供多份探索文件。本服務提供下列探索文件：

- <https://notebooks.googleapis.com/$discovery/rest?version=v2>
- <https://notebooks.googleapis.com/$discovery/rest?version=v1>

### 服務端點

[服務端點](https://cloud.google.com/apis/design/glossary#api_service_endpoint)是指明 API 服務網路位址的基礎網址。一項服務可能有多個服務端點。本服務具有下列服務端點，且下方所有 URI 皆相對於此服務端點：

- `https://notebooks.googleapis.com`

## REST 資源：[v2.projects.locations](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations)

| 方法 ||
|---|---|
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations/get` | `GET /v2/{name}` 取得位置的相關資訊。 |
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations/list` | `GET /v2/{name}/locations` 列出此服務支援的位置相關資訊。 |

## REST 資源：[v2.projects.locations.instances](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances)

| 方法 ||
|---|---|
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances/checkUpgradability` | `GET /v2/{notebookInstance}:checkUpgradability` 檢查筆記本執行個體是否可升級。 |
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances/create` | `POST /v2/{parent}/instances` 在指定專案與位置中建立新的執行個體。 |
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances/delete` | `DELETE /v2/{name}` 刪除單一執行個體。 |
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances/diagnose` | `POST /v2/{name}:diagnose` 針對指定執行個體建立診斷檔案並執行診斷工具。 |
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances/get` | `GET /v2/{name}` 取得單一執行個體的詳細資訊。 |
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances/getConfig` | `GET /v2/{name}/instances:getConfig` 傳回各種設定參數。 |
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances/getIamPolicy` | `GET /v2/{resource}:getIamPolicy` 取得資源的存取控制政策。 |
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances/list` | `GET /v2/{parent}/instances` 列出指定專案與位置中的執行個體。 |
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances/patch` | `PATCH /v2/{instance.name}` UpdateInstance 會更新執行個體。 |
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances/reset` | `POST /v2/{name}:reset` 重設筆記本執行個體。 |
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances/resizeDisk` | `POST /v2/{notebookInstance}:resizeDisk` 將筆記本執行個體磁碟擴充至更高容量。 |
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances/restore` | `POST /v2/{name}:restore` RestoreInstance 會從 BackupSource 還原執行個體。 |
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances/rollback` | `POST /v2/{name}:rollback` 將筆記本執行個體回復至先前版本。 |
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances/setIamPolicy` | `POST /v2/{resource}:setIamPolicy` 設定指定資源的存取控制政策。 |
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances/start` | `POST /v2/{name}:start` 啟動筆記本執行個體。 |
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances/stop` | `POST /v2/{name}:stop` 停止筆記本執行個體。 |
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances/testIamPermissions` | `POST /v2/{resource}:testIamPermissions` 傳回呼叫者在指定資源上擁有的權限。 |
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances/upgrade` | `POST /v2/{name}:upgrade` 將筆記本執行個體升級至最新版本。 |

## REST 資源：[v2.projects.locations.operations](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.operations)

| 方法 ||
|---|---|
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.operations/cancel` | `POST /v2/{name}:cancel` 開始對長時間執行的作業進行非同步取消。 |
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.operations/delete` | `DELETE /v2/{name}` 刪除長時間執行的作業。 |
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.operations/get` | `GET /v2/{name}` 取得長時間執行作業的最新狀態。 |
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.operations/list` | `GET /v2/{name}/operations` 列出符合請求中指定篩選條件的作業。 |

## REST 資源：[v1.projects.locations](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations)

| 方法 ||
|---|---|
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations/get` | `GET /v1/{name}` 取得位置的相關資訊。 |
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations/list` | `GET /v1/{name}/locations` 列出此服務支援的位置相關資訊。 |

## REST 資源：[v1.projects.locations.environments](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.environments)

| 方法 ||
|---|---|
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.environments/create` | `POST /v1/{parent}/environments` 建立新的環境。 |
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.environments/delete` | `DELETE /v1/{name}` 刪除單一環境。 |
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.environments/get` | `GET /v1/{name}` 取得單一環境的詳細資訊。 |
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.environments/list` | `GET /v1/{parent}/environments` 列出專案中的環境。 |

## REST 資源：[v1.projects.locations.executions](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.executions)

| 方法 ||
|---|---|
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.executions/create` | `POST /v1/{parent}/executions` 在指定專案與位置中建立新的執行作業。 |
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.executions/delete` | `DELETE /v1/{name}` 刪除執行作業 |
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.executions/get` | `GET /v1/{name}` 取得執行作業的詳細資訊 |
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.executions/list` | `GET /v1/{parent}/executions` 列出指定專案與位置中的執行作業 |

## REST 資源：[v1.projects.locations.instances](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances)

| 方法 ||
|---|---|
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances/create` | `POST /v1/{parent}/instances` 在指定專案與位置中建立新的執行個體。 |
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances/delete` | `DELETE /v1/{name}` 刪除單一執行個體。 |
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances/diagnose` | `POST /v1/{name}:diagnose` 針對指定執行個體建立診斷檔案並執行診斷工具。 |
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances/get` | `GET /v1/{name}` 取得單一執行個體的詳細資訊。 |
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances/getIamPolicy` | `GET /v1/{resource}:getIamPolicy` 取得資源的存取控制政策。 |
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances/getInstanceHealth` | `GET /v1/{name}:getInstanceHealth` 檢查筆記本執行個體是否狀況良好。 |
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances/isUpgradeable` | `GET /v1/{notebookInstance}:isUpgradeable` 檢查筆記本執行個體是否可升級。 |
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances/list` | `GET /v1/{parent}/instances` 列出指定專案與位置中的執行個體。 |
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances/migrate` | `POST /v1/{name}:migrate` 將現有的使用者代管筆記本遷移至 Workbench 執行個體。 |
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances/register` | `POST /v1/{parent}/instances:register` 將現有的舊版筆記本執行個體註冊至 Notebooks API 伺服器。 |
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances/report` | `POST /v1/{name}:report` 允許筆記本執行個體將最新的執行個體資訊回報至 Notebooks API 伺服器。 |
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances/reset` | `POST /v1/{name}:reset` 重設筆記本執行個體。 |
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances/rollback` | `POST /v1/{name}:rollback` 將筆記本執行個體回復至先前版本。 |
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances/setAccelerator` | `PATCH /v1/{name}:setAccelerator` 更新單一執行個體的客體加速器。 |
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances/setIamPolicy` | `POST /v1/{resource}:setIamPolicy` 設定指定資源的存取控制政策。 |
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances/setLabels` | `PATCH /v1/{name}:setLabels` 取代執行個體的所有標籤。 |
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances/setMachineType` | `PATCH /v1/{name}:setMachineType` 更新單一執行個體的機器類型。 |
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances/start` | `POST /v1/{name}:start` 啟動筆記本執行個體。 |
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances/stop` | `POST /v1/{name}:stop` 停止筆記本執行個體。 |
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances/testIamPermissions` | `POST /v1/{resource}:testIamPermissions` 傳回呼叫者在指定資源上擁有的權限。 |
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances/updateConfig` | `PATCH /v1/{name}:updateConfig` 更新筆記本執行個體設定。 |
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances/updateMetadataItems` | `PATCH /v1/{name}:updateMetadataItems` 新增／更新執行個體的中繼資料項目。 |
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances/updateShieldedInstanceConfig` | `PATCH /v1/{name}:updateShieldedInstanceConfig` 更新單一執行個體的 Shielded 執行個體設定。 |
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances/upgrade` | `POST /v1/{name}:upgrade` 將筆記本執行個體升級至最新版本。 |

## REST 資源：[v1.projects.locations.operations](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.operations)

| 方法 ||
|---|---|
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.operations/cancel` | `POST /v1/{name}:cancel` 開始對長時間執行的作業進行非同步取消。 |
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.operations/delete` | `DELETE /v1/{name}` 刪除長時間執行的作業。 |
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.operations/get` | `GET /v1/{name}` 取得長時間執行作業的最新狀態。 |
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.operations/list` | `GET /v1/{name}/operations` 列出符合請求中指定篩選條件的作業。 |

## REST 資源：[v1.projects.locations.runtimes](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.runtimes)

| 方法 ||
|---|---|
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.runtimes/create` | `POST /v1/{parent}/runtimes` 在指定專案與位置中建立新的執行階段。 |
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.runtimes/delete` | `DELETE /v1/{name}` 刪除單一執行階段。 |
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.runtimes/get` | `GET /v1/{name}` 取得單一執行階段的詳細資訊。 |
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.runtimes/getIamPolicy` | `GET /v1/{resource}:getIamPolicy` 取得資源的存取控制政策。 |
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.runtimes/list` | `GET /v1/{parent}/runtimes` 列出指定專案與位置中的執行階段。 |
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.runtimes/migrate` | `POST /v1/{name}:migrate` 將現有的執行階段遷移至新的 Workbench 執行個體。 |
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.runtimes/patch` | `PATCH /v1/{runtime.name}` 更新筆記本執行階段設定。 |
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.runtimes/reportEvent` | `POST /v1/{name}:reportEvent` 回報並處理執行階段事件。 |
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.runtimes/reset` | `POST /v1/{name}:reset` 重設代管筆記本執行階段。 |
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.runtimes/setIamPolicy` | `POST /v1/{resource}:setIamPolicy` 設定指定資源的存取控制政策。 |
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.runtimes/start` | `POST /v1/{name}:start` 啟動代管筆記本執行階段。 |
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.runtimes/stop` | `POST /v1/{name}:stop` 停止代管筆記本執行階段。 |
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.runtimes/switch` | `POST /v1/{name}:switch` 切換代管筆記本執行階段。 |
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.runtimes/testIamPermissions` | `POST /v1/{resource}:testIamPermissions` 傳回呼叫者在指定資源上擁有的權限。 |

## REST 資源：[v1.projects.locations.schedules](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.schedules)

| 方法 ||
|---|---|
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.schedules/create` | `POST /v1/{parent}/schedules` 在指定專案與位置中建立新的排程筆記本。 |
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.schedules/delete` | `DELETE /v1/{name}` 刪除排程及其所有底層工作 |
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.schedules/get` | `GET /v1/{name}` 取得排程的詳細資訊 |
| `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.schedules/list` | `GET /v1/{parent}/schedules` 列出指定專案與位置中的排程。 |