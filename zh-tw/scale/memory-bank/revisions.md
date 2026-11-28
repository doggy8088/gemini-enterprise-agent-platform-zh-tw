---
title: "記憶修訂版本"
original_title: "Revisions"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/revisions"
lastmod: "2026-11-20T00:25:30+00:00"
---

Agent Platform Memory Bank 會透過記憶修訂版本資源，自動維護您記憶的版本記錄。每當記憶被建立或修改時，系統就會儲存一個新的不可變修訂版本，讓您能清楚瞭解資訊如何演進，以及每個步驟擷取了什麼。

本文件說明記憶及其修訂版本的生命週期，並描述列出、取得與回復修訂版本等作業。

如需產生記憶的更多資訊，請參閱[產生記憶](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/generate-memories.md.txt)。

## 記憶及其修訂版本的生命週期

![資料來源與記憶修訂版本](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/images/memory-revisions.png)

記憶可以直接建立、更新或刪除（分別使用 `CreateMemory`、`UpdateMemory` 或 `DeleteMemory`），也可以動態進行（使用 `GenerateMemories`）。記憶修訂版本資源提供記憶資源在所有變更作業中的完整版本記錄。每當記憶被建立或修改時，系統就會自動儲存一個新的不可變修訂版本。這讓您能清楚瞭解記憶如何演進，並且（對於記憶產生而言）瞭解每個步驟擷取並整合了哪些特定資訊。

每個記憶資源都有一或多個相關聯的子記憶修訂版本資源：

- `Memory` 資源永遠反映資訊目前的整合後狀態。單一記憶可以反映來自多個請求與資料來源的衍生資料。

  ```python
  Memory(
      create_time=datetime.datetime(...),
      fact='This is my current memory content after consolidation',
      name='projects/.../locations/.../reasoningEngines/../memories/...',
      scope={
        'my_scope_key': 'my_scope_value'
      },
      topics=[
        MemoryTopicId(
          managed_memory_topic=<ManagedTopicEnum.USER_PERSONAL_INFO: 'USER_PERSONAL_INFO'>
        ),
      ],
      update_time=datetime.datetime(...)
  )
  ```
- `MemoryRevisions` 資源代表父項記憶的歷史狀態。每個修訂版本都是記憶在某次變更事件時的快照。如果記憶是使用 `GenerateMemories` 變更的，修訂版本還會包含從資料來源擷取的資訊（`extracted_memories`），即其與記憶既有內容整合之前的資訊。

  ```python
  MemoryRevision(
      create_time=datetime.datetime(...),
      expire_time=datetime.datetime(...),
      extracted_memories=[
        IntermediateExtractedMemory(
          fact='This information was extracted from my data source'
        ),
      ],
      fact='This is my current memory content after consolidation',
      name='projects/.../locations/.../reasoningEngines/.../memories/.../revisions/...'
  )
  ```

  記憶修訂版本根據預設為啟用狀態。若要停用記憶修訂版本，請參閱[停用記憶修訂版本](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/revisions.md.txt#disable-memory-revisions)。

### 記憶建立

記憶可以直接使用 `CreateMemory` 建立，也可以動態使用 `GenerateMemories` 建立。透過記憶產生，如果同一個範圍下沒有涵蓋類似資訊的既有記憶，就會建立記憶：

```python
# Direct creation using CreateMemory
client.memory_banks.memories.create(name=memory_bank_name, ...)

# Dynamic creation using GenerateMemory
client.memory_banks.memories.generate(name=memory_bank_name, ...)
```

當記憶被建立時，系統會建立一個 `Memory` 資源與一個子 `MemoryRevision`：

```python
client.memory_banks.memories.get(name=memory_name)
"""
Memory(
  name="projects/123/locations/us-central1/reasoningEngines/456/memories/789",
  fact="This is my original fact.",
  ...
)
"""

list(client.memory_banks.memories.revisions.list(name=memory_name))
"""
[
  MemoryRevision(
    name="projects/123/locations/us-central1/reasoningEngines/456/memories/789/revision/123",
    fact="This is my original fact",
    ...
  )
]
"""
```

### 記憶更新

記憶可以直接使用 `UpdateMemory` 更新，也可以動態使用 `GenerateMemories` 更新。透過記憶產生，當[整合程序](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/generate-memories.md.txt#understanding-memory-generation)判斷新資訊與同一個範圍的所有既有記憶重複、互補或矛盾時，就會動態更新記憶。

```python
# Direct update using UpdateMemory
client.memory_banks.memories.update(name=memory_name, ...)

# Dynamic update using GenerateMemories
client.memory_banks.memories.generate(name=memory_bank_name, ...)
```

當記憶被更新時，既有的 `Memory` 資源會被更新，並建立一個新的子 `MemoryRevision`。

```python
client.memory_banks.memories.get(name=memory_name)
"""
Memory(
  name="projects/123/locations/us-central1/reasoningEngines/456/memories/789",
  fact="This is my updated fact.",
  ...
)
"""

list(client.memory_banks.memories.revisions.list(name=memory_name))
"""
[
  MemoryRevision(
    name="projects/123/locations/us-central1/reasoningEngines/456/memories/789/revision/456",
    fact="This is my updated fact",
    ...
  ),
  MemoryRevision(
    name="projects/123/locations/us-central1/reasoningEngines/456/memories/789/revision/123",
    fact="This is my original fact",
    ...
  )
]
"""
```

### 記憶刪除

記憶可以直接使用 `DeleteMemory` 刪除，也可以動態使用 `GenerateMemories` 刪除。透過記憶產生，當整合程序判斷新資訊使同一個範圍的既有資訊失效時，就會動態刪除記憶。

```python
# Direct deletion using UpdateMemory
client.memory_banks.memories.delete(name=memory_name, ...)

# Dynamic delete using GenerateMemories
client.memory_banks.memories.generate(name=memory_bank_name, ...)
```

當記憶被刪除時，既有的 `Memory` 資源會被刪除，並建立一個新的子 `MemoryRevision`。最新記憶修訂版本中的 `fact` 為空，因為它反映的是一次刪除變更。

```python
client.memory_banks.memories.get(name=memory_name)
"""
404 Not Found.
"""

list(client.memory_banks.memories.revisions.list(name=memory_name))
"""
[
  MemoryRevision(
    name="projects/123/locations/us-central1/reasoningEngines/456/memories/789/revision/789",
    fact="",
    ...
  ),
  MemoryRevision(
    name="projects/123/locations/us-central1/reasoningEngines/456/memories/789/revision/456",
    fact="This is my updated fact",
    ...
  ),
  MemoryRevision(
    name="projects/123/locations/us-central1/reasoningEngines/456/memories/789/revision/123",
    fact="This is my original fact",
    ...
  )
]
"""
```

子記憶修訂版本在父項記憶刪除後最多可存取 48 小時。在此復原窗口期間，您可以繼續檢查記憶修訂版本，並透過[將記憶回復至先前的修訂版本](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/revisions#rollback-memory)來復原記憶。

## 記憶修訂版本作業

本節說明如何檢查記憶修訂版本，以及如何將記憶回復至先前的修訂版本。

### 列出修訂版本

您可以在 Google Cloud 主控台或使用 Agent Platform SDK 檢查記憶修訂版本。

### Console

在 Google Cloud 主控台中檢視記憶修訂版本，需要 `aiplatform.memoryRevisions.list` 權限（包含於 `roles/aiplatform.memoryViewer` 與 `roles/aiplatform.memoryUser` 中），且在快速模式下無法使用。

1. 在 Google Cloud 主控台中開啟您的執行個體：

   - **獨立的 Memory Bank 執行個體**：前往 Agent Platform 的 **Memory Bank** 頁面，並點按您的執行個體。

     [前往 Memory Bank](https://console.cloud.google.com/agent-platform/memory-bank)
   - **部署在 Agent Runtime 上的代理程式**：前往 Agent Platform 的 **Deployments** 頁面，並點按您的代理程式。

     [前往 Deployments](https://console.cloud.google.com/agent-platform/runtimes)
2. 開啟 **Memories** 分頁：

   - **非結構化記憶**：在記憶列上，點按 **more actions** 選單 () \> **View revisions**。
   - **結構化設定檔**（獨立執行個體）：選取 **Structured**，選擇完整的範圍，點按設定檔列上的 **View** 開啟 **Memory details**，然後點按某個記憶事實的 **View revisions**。

   修訂版本面板會列出每個修訂版本的 **Created**、**Expires**、**Fact** 與 **Context** 欄位。

### Agent Platform SDK

使用 `ListMemoryRevisions` 傳回屬於某個記憶的所有記憶修訂版本。

```python
list(client.memory_banks.memories.revisions.list(name=MEMORY_NAME))
```

請替換下列項目：

- `MEMORY_NAME`：記憶的資源名稱，格式為：`projects/.../locations/.../reasoningEngines/.../memories/...`

在產生記憶時，您可以提供修訂版本標籤，套用至相關聯的修訂版本。標籤是任意的鍵值組合。例如，您可以用產生記憶所用資料來源的 ID 標記修訂版本，然後依此標籤篩選修訂版本：

```python
response = client.memory_banks.memories.generate(
    ...,
    config={
        "revision_labels": {
            "data_source": "321"
        }
    }
)

list(client.memory_banks.memories.revisions.list(
    name=MEMORY_NAME,
    config={
      "filter": "labels.data_source=\"321\""
    }
))
"""
[
  MemoryRevision(
    name="projects/123/locations/us-central1/reasoningEngines/456/memories/789/revision/123",
    labels={
      "data_source": "123"
    }
    ...
  )
]
"""
```

### 取得修訂版本

使用 `GetMemoryRevision` 擷取個別的記憶修訂版本。

```python
client.memory_banks.memories.revisions.get(name=MEMORY_REVISION_NAME)
```

請替換下列項目：

- `MEMORY_REVISION_NAME`：要擷取的記憶修訂版本的資源名稱，格式為：`projects/.../locations/.../reasoningEngines/.../memories/.../revisions/...`

### 回復記憶

使用 `RollbackMemory` 將記憶回復至先前的修訂版本。

```python
client.memory_banks.memories.rollback(
    name="MEMORY_NAME",
    target_revision_id="REVISION_ID"
)
```

請替換下列項目：

- `MEMORY_NAME`：要更新的記憶的資源名稱，格式為：`projects/.../locations/.../reasoningEngines/.../memories/...`

- `REVISION_ID`：應回復至的修訂版本的 ID。這是記憶修訂版本資源名稱的最後一段，例如 `projects/MyProject/locations/us-central1/reasoningEngines/123/memories/456/revisions/789` 中的 `789`。

如果您想復原 `GenerateMemories` 對記憶所做的變更，請將記憶回復至變更前的修訂版本。記憶產生回應中，對於每個已更新或已刪除的記憶，都包含指向先前修訂版本的參照（`previous_revision`）：

```python
operation = client.memory_banks.memories.generate(
  ...
)

# Rollback the first generated memory to the previous revision.
client.memory_banks.memories.rollback(
    name=operation.response.generated_memories[0].memory.name,
    target_revision_id=operation.response.generated_memories[0].previous_revision
)
```

## 停用記憶修訂版本

記憶修訂版本根據預設為啟用狀態。您可以針對 Memory Bank 執行個體的所有請求停用記憶修訂版本，也可以針對個別請求停用。如果記憶修訂版本被停用，記憶變更時就不會建立記憶修訂版本。

您可以在 Google Cloud 主控台（在 **Configuration** \> **Retention** 下，或已部署代理程式的 **Service configuration** \> **Memory bank** 下）或使用 Agent Platform SDK，關閉 Memory Bank 執行個體所有請求的記憶修訂版本：

```python
memory_bank = client.memory_banks.create(
  managed_semantic_memory_config={
    "disable_memory_revisions": True
  }
)
```

您也可以在傳送請求時，在請求層級停用記憶修訂版本：

### Generate

```python
client.memory_banks.memories.generate(
  ...,
  "config": {
    "disable_memory_revisions": True
  }
)
```

### Create

```python
client.memory_banks.memories.create(
  ...,
  "config": {
    "disable_memory_revisions": True
  }
)
```

### Update

```python
client.memory_banks.memories.update(
  ...,
  "config": {
    "disable_memory_revisions": True
  }
)
```

## 修訂版本到期

記憶修訂版本不會永久保存。您必須設定修訂版本的到期時間，或使用預設的到期時間。預設的存留時間 (TTL) 為 365 天。您可以針對 Memory Bank 執行個體的所有請求設定到期時間，也可以針對個別請求設定。記憶修訂版本一旦到期，就無法再供檢查或回復使用。

您可以在 Google Cloud 主控台（在 **Configuration** \> **Retention** 下，或已部署代理程式的 **Service configuration** \> **Memory bank** 下）或使用 Agent Platform SDK，設定 Memory Bank 執行個體所有請求的修訂記錄 TTL：

```python
client.memory_banks.create(
  managed_semantic_memory_config={
    "ttl_config": {
      # Persist memory revisions for 30 days after they're created.
      "revision_ttl": f"{30 * 60 * 60 * 24}s"
    }
  }
)
```

若要在請求層級為每個記憶修訂版本設定 TTL，請在請求中包含 `revision_expire_time` 或 `revision_ttl`：

### TTL

```python
config = {
    # Persist memory revisions for 30 days after they're created.
    "revision_ttl": f"{30 * 60 * 60 * 24}s"
}

client.memory_banks.memories.create(
  ...,
  config=config
)

client.memory_banks.memories.update(
  ...,
  config=config
)

client.memory_banks.memories.generate(
  ...,
  config=config
)
```

### Expiration

```python
import datetime

config = {
    "revision_expire_time": datetime.datetime.now(tz=datetime.timezone.utc) + datetime.timedelta(weeks=3)
}

client.memory_banks.memories.create(
  ...,
  config=config
)

client.memory_banks.memories.update(
  ...,
  config=config
)

client.memory_banks.memories.generate(
  ...,
  config=config
)
```
