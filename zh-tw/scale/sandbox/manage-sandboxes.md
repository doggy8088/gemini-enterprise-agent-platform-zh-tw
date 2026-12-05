---
title: "管理沙箱"
original_title: "Manage sandboxes"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sandbox/manage-sandboxes"
lastmod: "2026-12-04T00:47:36+00:00"
---

本頁說明如何使用 Python SDK 管理沙箱環境的生命週期。您可以列出現有的沙箱、查看其詳細資訊、暫停與恢復沙箱，或在不再需要時將其刪除。

## 事前準備

如要管理沙箱，您的專案必須具備下列角色：

- Agent Platform User (`roles/aiplatform.user`)

## 管理沙箱

您可以列出與 Agent Platform 執行個體相關聯的沙箱環境、查看其詳細資訊，以及暫停、恢復與刪除沙箱環境。暫停與恢復可讓您為閒置的沙箱取消排程運算資源，之後再讓它們重新上線，且不會遺失檔案系統狀態或連線身分。如要變更現有沙箱的設定，您必須先將其刪除，再建立新的沙箱。

### 列出沙箱

如要列出與 Agent Platform 執行個體相關聯的所有沙箱：

```python
import agentplatform

client = agentplatform.Client(project='PROJECT_ID', location='LOCATION')
instance_name = 'projects/PROJECT_ID/locations/LOCATION/reasoningEngines/INSTANCE_ID'

sandboxes = client.sandboxes.list(name=instance_name)

for sandbox in sandboxes:
    print(sandbox.name)
```

請替換下列項目：

- `PROJECT_ID`：您的 Google Cloud 專案 ID。
- `LOCATION`：您的 Agent Platform 執行個體所在的 Google Cloud 區域。請參閱[支援的區域](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/agent-locations.md.txt)。
- `INSTANCE_ID`：Agent Platform 執行個體 ID。

### 查看沙箱詳細資訊

如要查看特定沙箱的設定與狀態：

```python
sandbox_name = 'projects/PROJECT_ID/locations/LOCATION/reasoningEngines/INSTANCE_ID/sandboxEnvironments/SANDBOX_ID'

sandbox = client.sandboxes.get(name=sandbox_name)
print(sandbox)
```

請替換下列項目：

- `PROJECT_ID`：您的 Google Cloud 專案 ID。
- `LOCATION`：您的 Agent Platform 執行個體所在的 Google Cloud 區域。請參閱[支援的區域](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/agent-locations.md.txt)。
- `INSTANCE_ID`：包含您的沙箱的 Agent Platform 執行個體 ID。
- `SANDBOX_ID`：現有的沙箱 ID。

輸出內容包含建立時間、狀態（例如 `STATE_RUNNING`）以及沙箱規格等詳細資訊。

### 暫停沙箱

暫停沙箱會釋放其運算資源，同時保留磁碟狀態與連線中繼資料。已暫停沙箱的費用遠低於執行中的沙箱，且可在數秒內恢復。當沙箱長時間閒置，但您想保留工作階段狀態與連線身分以供日後使用時，請使用暫停功能。

已暫停的沙箱具有下列特性：

- 保留其沙箱 ID、連線中繼資料，以及任何 Private Service Connect 端點。
- 保留暫停當下容器內的所有檔案系統狀態。
- 轉換為 `STATE_PAUSED`。在您恢復之前，對其資料平面端點發出的請求會傳回錯誤。

如要暫停執行中的沙箱，請執行下列程式碼：

```python
import agentplatform

client = agentplatform.Client(project='PROJECT_ID', location='LOCATION')
sandbox_name = 'projects/PROJECT_ID/locations/LOCATION/reasoningEngines/INSTANCE_ID/sandboxEnvironments/SANDBOX_ID'

pause_operation = client.sandboxes.pause(
    name=sandbox_name,
    config={
        "wait_for_completion": True,  # Optional. Blocks until the sandbox reaches STATE_PAUSED.
    },
)
paused_sandbox = pause_operation.response
print(f"Sandbox {paused_sandbox.name} state: {paused_sandbox.state}")  # STATE_PAUSED
```

請替換下列項目：

- `PROJECT_ID`：您的 Google Cloud 專案 ID。
- `LOCATION`：您的 Agent Platform 執行個體所在的 Google Cloud 區域。請參閱[支援的區域](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/agent-locations.md.txt)。
- `INSTANCE_ID`：包含您的沙箱的 Agent Platform 執行個體 ID。
- `SANDBOX_ID`：現有的沙箱 ID。

### 恢復沙箱

恢復已暫停的沙箱會讓其運算資源重新上線。沙箱會保留暫停當下的相同 ID、連線端點（包括任何 Private Service Connect 服務附件）與檔案系統狀態。恢復作業一完成，即可再次對沙箱發出資料平面請求。

如要恢復已暫停的沙箱，請執行下列程式碼：

```python
sandbox_name = 'projects/PROJECT_ID/locations/LOCATION/reasoningEngines/INSTANCE_ID/sandboxEnvironments/SANDBOX_ID'

resume_operation = client.sandboxes.resume(
    name=sandbox_name,
    config={
        "wait_for_completion": True,  # Optional. Blocks until the sandbox reaches STATE_RUNNING.
    },
)
resumed_sandbox = resume_operation.response
print(f"Sandbox {resumed_sandbox.name} state: {resumed_sandbox.state}")  # STATE_RUNNING
```

請替換下列項目：

- `PROJECT_ID`：您的 Google Cloud 專案 ID。
- `LOCATION`：您的 Agent Platform 執行個體所在的 Google Cloud 區域。請參閱[支援的區域](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/agent-locations.md.txt)。
- `INSTANCE_ID`：包含您的沙箱的 Agent Platform 執行個體 ID。
- `SANDBOX_ID`：已暫停的沙箱 ID。

> [!NOTE]
> **注意：** 您只能恢復處於 `STATE_PAUSED` 狀態的沙箱。嘗試恢復執行中的沙箱會傳回 `FAILED_PRECONDITION`。

### 刪除沙箱

如要明確刪除沙箱環境並釋放資源：

```python
client.sandboxes.delete(name=sandbox_name)
print("Sandbox deleted.")
```

> [!NOTE]
> **注意：** 沙箱只要存在就會計費。您可以在建立沙箱時設定 `config.ttl`，讓沙箱在 TTL 到期時自動移除，即使您的程序在呼叫 `delete()` 之前就當機也一樣。

## 稽核記錄與監控

當您在沙箱中管理並執行指令時，Agent Platform 會將 API 層級的活動記錄在 [Cloud Audit Logs](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/audit-logging.md.txt) 中，服務名稱為 `aiplatform.googleapis.com`，受監控的資源類型為 `audited_resource`：

- **管理員活動 (`ADMIN_WRITE`) 記錄**：會自動記錄控制平面的生命週期異動，包括 `CreateSandboxEnvironment`、`PauseSandboxEnvironment`、`ResumeSandboxEnvironment`、`SnapshotSandboxEnvironment` 與 `DeleteSandboxEnvironment`（需要 `aiplatform.sandboxEnvironments.*` IAM 權限）。
- **資料存取 (`ADMIN_READ`) 記錄**：啟用後會記錄中繼資料的讀取作業，包括 `GetSandboxEnvironment` 與 `ListSandboxEnvironments`。
- **資料存取 (`DATA_WRITE`) 記錄**：啟用後會記錄資料平面的指令執行與存取授權呼叫，包括 `ExecuteSandboxEnvironment`、`BidiExecuteSandboxEnvironment`、`AuthorizeSandboxEnvironmentAccess` 與 `ExecuteCode`。對於受 VPC Service Controls 保護的資源，稽核記錄會省略請求與回應的酬載。

請留意下列可觀測性與威脅偵測的邊界：

- **容器內的程序與串流活動**：Cloud Audit Logs 會記錄啟動指令執行或授權連線的 API 請求，但不會記錄容器內產生的個別子程序、檔案系統修改，或後續透過已開啟的 WebSocket、Chrome DevTools Protocol (CDP) 或 PTY 工作階段傳送的互動影格。
- **容器 `stdout` 與 `stderr` 記錄**：[Agent Runtime 的 Cloud Logging 自動收集](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/logging.md.txt)（例如 `reasoning_engine_stdout` 與 `reasoning_engine_stderr`）僅適用於父層 `ReasoningEngine` 執行個體，不會自動收集沙箱子資源的記錄。指令輸出（`stdout`、`stderr` 與結束代碼）會在執行回應中傳回給您的父層代理程式，您可以在該處檢查，並將結構化條目寫入 Cloud Logging。
- **威脅偵測與網路檢查**：沙箱透過 gVisor 核心隔離與沙箱內的非特權身分（不具備任何環境 Google Cloud 憑證）來強制執行隔離。如要監控異常行為或未經授權的網路輸出，請將 `DATA_WRITE` 稽核記錄與父層代理程式上的 [Agent 異常偵測](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agent-anomalies-overview.md.txt) 結合，並透過 [Private Service Connect 介面](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sandbox/configure-vpc-sc.md.txt#control-egress) 路由沙箱的輸出流量，搭配 VPC Flow Logs、Cloud Next Generation Firewall (Cloud NGFW) 規則記錄與 Secure Web Proxy 檢查。詳情請參閱[安全性、身分與可觀測性邊界](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sandbox.md.txt#security-boundaries)。
