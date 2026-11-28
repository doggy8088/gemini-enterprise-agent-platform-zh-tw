---
title: "管理快照"
original_title: "Manage snapshots"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sandbox/manage-snapshots"
lastmod: "2026-11-20T00:24:58+00:00"
---

Gemini Enterprise Agent Platform 中的沙箱快照可讓您儲存沙箱目前的狀態，並在日後還原。這對於還原已知的良好狀態，或探索變化分支等生命週期管理工作非常有用。

快照為管理代理程式工作流程帶來多項好處：

- **狀態持續保存**：儲存沙箱的確切狀態，包括已安裝的程式庫、檔案系統變更與記憶體狀態。
- **效率**：您可以在數秒內從快照還原複雜環境，不必從頭重新建立。
- **檢查點**：在長時間執行的代理程式工作期間建立檢查點，以便在發生問題時復原。
- **分支**：從同一個快照建立多個沙箱，以探索不同的路徑或測試各種變化。

### 限制

若有下列任一情況，您無法將沙箱快照還原至新的沙箱環境：

- 新沙箱使用不同的伺服器架構（例如 `amd64` 與 `arm64`）。
- 新沙箱使用不同的沙箱執行階段版本（例如在 GKE 叢集升級之後）。
- 新沙箱使用不同的容器映像檔 URI。

### 保留期限

當您建立快照時，它會依 `ttl` 屬性指定的期限保留。如要在 TTL 到期前刪除快照，請參閱[刪除快照](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sandbox/manage-snapshots.md.txt#delete-snapshot)。

## 建立快照

如要建立沙箱的快照，請使用 Python SDK：

```python
import agentplatform

client = agentplatform.Client(project='PROJECT_ID', location='LOCATION')
sandbox_name = 'projects/PROJECT_ID/locations/LOCATION/reasoningEngines/INSTANCE_ID/sandboxEnvironments/SANDBOX_ID'

snapshot_operation = client.sandboxes.snapshots.create(
    source_sandbox_environment_name=sandbox_name,
    config={
        "display_name": "DISPLAY_NAME",
        "ttl": "3600s",
    }
)
print(f"Snapshot creation initiated: {snapshot_operation.name}")
```

請替換下列項目：

- `PROJECT_ID`：您的 Google Cloud 專案 ID。
- `LOCATION`：您的資源所在的 Google Cloud 區域。請參閱[支援的區域](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/agent-locations.md.txt)。
- `INSTANCE_ID`：Agent Platform 執行個體 ID。
- `SANDBOX_ID`：要為其建立快照的現有沙箱 ID。
- `DISPLAY_NAME`：您的快照的描述性顯示名稱。

## 從快照還原

您可以在建立新的沙箱環境時，參照已儲存的快照來還原沙箱狀態：

```python
agent_instance_name = 'projects/PROJECT_ID/locations/LOCATION/reasoningEngines/INSTANCE_ID
snapshot_name = 'projects/PROJECT_ID/locations/LOCATION/reasoningEngines/INSTANCE_ID/sandboxEnvironments/SANDBOX_ID'

# Restore from a snapshot
new_sandbox_operation = client.sandboxes.create(
    name=agent_instance_name,
    config={
        "display_name": "restored-sandbox",
        "sandbox_environment_snapshot": snapshot_name,
    }
)
```

## 列出快照

如要列出與 Agent Platform 執行個體相關聯的所有沙箱快照：

```python
snapshots_response = client.sandboxes.snapshots.list(name=agent_instance_name)

for snapshot in snapshots_response.sandbox_environment_snapshots:
    print(snapshot.name)
```

## 查看快照詳細資訊

如要查看特定沙箱快照的設定：

```python
snapshot = client.sandboxes.snapshots.get(name=snapshot_name)
print(snapshot)
```

## 刪除快照

如要在不再需要時明確刪除沙箱快照：

```python
client.sandboxes.snapshots.delete(name=snapshot_name)
print("Snapshot deleted.")
```
