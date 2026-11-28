---
title: "SDK 遷移"
original_title: "Sdk Migration"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/sdk-migration"
lastmod: "2026-11-20T00:25:30+00:00"
---

在 Agent Platform SDK 2.0.1 版中，SDK 內的 `agent_engines` 模組經過重構，並更名為獨立 `agentplatform` 套件下的 `runtimes`。本頁說明該模組的[主要變更](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/sdk-migration.md.txt#changes)，以及如何[將現有程式碼遷移](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/sdk-migration.md.txt#migration)到新的 SDK 結構。如需 Agent Runtime 的一般資訊，請參閱[總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime.md.txt)。

<br />

## 主要變更

從整體來看，服務用戶端參數改為依每個用戶端分別初始化，用戶端則包含與服務互動的相關模組。具體而言，

```python
import vertexai
from vertexai import agent_engines
vertexai.init(project=GCP_PROJECT, location=GCP_REGION)
agent_engines.create(...)
```

將由下列寫法取代：

```python
import agentplatform
# Mandatory for cross-project deployment and for use of the framework-specific templates.
client = agentplatform.Client(project=GCP_PROJECT, location=GCP_REGION)
client.runtimes.create(...)
```

SDK 中的下列命名空間已進入淘汰階段。請改用以用戶端為基礎的 Agent Platform SDK 中的對等命名空間，其功能與已淘汰的模組及套件完全對等。

| 舊版命名空間 | 受影響的程式碼 | 替代方案（`agentplatform`） |
|---|---|---|
| `vertexai.agent_engines` | 受影響的方法： - `vertexai.agent_engines.create` - `vertexai.agent_engines.get` - `vertexai.agent_engines.list` - `vertexai.agent_engines.update` - `vertexai.agent_engines.delete` | 替代方案： - `client.runtimes.create` - `client.runtimes.get` - `client.runtimes.list` - `client.runtimes.update` - `client.runtimes.delete` |
| `client.agent_engines` | 受影響的方法： - `client.agent_engines.create_memory` - `client.agent_engines.delete_memory` - `client.agent_engines.generate_memories` - `client.agent_engines.get_memory` - `client.agent_engines.list_memories` - `client.agent_engines.retrieve_memories` - `client.agent_engines.create_session` - `client.agent_engines.delete_session` - `client.agent_engines.get_session` - `client.agent_engines.list_sessions` - `client.agent_engines.append_session_event` - `client.agent_engines.list_session_events` | 替代方案： - `client.memory_banks.memories.create` - `client.memory_banks.memories.delete` - `client.memory_banks.memories.generate` - `client.memory_banks.memories.get` - `client.memory_banks.memories.list` - `client.memory_banks.memories.retrieve` - `client.sessions.create` - `client.sessions.delete` - `client.sessions.get` - `client.sessions.list` - `client.sessions.events.append` - `client.sessions.events.list` |

## 遷移到以用戶端為基礎的設計

本節包含程式碼片段，示範如何將現有的
Agent Runtime 程式碼遷移到 `agentplatform` SDK 設計。
注意：為提升可讀性，範例可能省略 import、相依項目及其他樣板程式碼。

### 建立 Agent Runtime 執行個體

### 變更前

```python
import vertexai
from vertexai import agent_engines
vertexai.init(
  project=PROJECT,
  location=LOCATION,
  staging_bucket=STAGING_BUCKET,
)
agent_engines.create(
    local_agent,
    requirements=REQUIREMENTS,
    extra_packages=EXTRA_PACKAGES,
    # ...
)
```

### 變更後

```python
import agentplatform
client = agentplatform.Client(
  project=PROJECT,
  location=LOCATION,
)
client.runtimes.create(
    agent=local_agent,
    config={
        "staging_bucket": STAGING_BUCKET,
        "requirements": REQUIREMENTS,
        "extra_packages": EXTRA_PACKAGES,
        # ...
    },
)
```

### 更新 Agent Runtime 執行個體

### 變更前

```python
import vertexai
from vertexai import agent_engines
vertexai.init(
  project=PROJECT,
  location=LOCATION,
  staging_bucket=STAGING_BUCKET,
)
agent_engines.update(
    resource_name,
    agent_engine=local_agent,
    requirements=REQUIREMENTS,
    extra_packages=EXTRA_PACKAGES,
    # ...
)
```

### 變更後

```python
import agentplatform
client = agentplatform.Client(
  project=PROJECT,
  location=LOCATION,
)
client.runtimes.update(
    name=resource_name,
    agent=local_agent,
    config={
        "staging_bucket": STAGING_BUCKET,
        "requirements": REQUIREMENTS,
        "extra_packages": EXTRA_PACKAGES,
        # ...
    },
)
```

### 取得 Agent Runtime 執行個體

### 變更前

```python
import vertexai
from vertexai import agent_engines
vertexai.init(
  project=PROJECT,
  location=LOCATION,
)
agent_engine = agent_engines.get(resource_name)
```

### 變更後

```python
import agentplatform
client = agentplatform.Client(
  project=PROJECT,
  location=LOCATION,
)
remote_agent = client.runtimes.get(name=resource_name)
```

### 列出 Agent Runtime 執行個體

### 變更前

```python
import vertexai
from vertexai import agent_engines
vertexai.init(
  project=PROJECT,
  location=LOCATION,
)
agent_engine = agent_engines.list()
```

### 變更後

```python
import agentplatform
client = agentplatform.Client(
  project=PROJECT,
  location=LOCATION,
)
runtimes = client.runtimes.list()
```

### 刪除 Agent Runtime 執行個體

### 變更前

```python
agent_engine.delete(
    force=True,  # Optional
)
```

或者，

```python
import vertexai
from vertexai import agent_engines
vertexai.init(
  project=PROJECT,
  location=LOCATION,
)
agent_engine = agent_engines.delete(
    resource_name,  # Required.
    force=True,  # Optional
)
```

### 變更後

```python
remote_agent.delete(
    force=True,     # Optional.
)
```

或者，

```python
import agentplatform
client = agentplatform.Client(
  project=PROJECT,
  location=LOCATION,
)
remote_agent = client.runtimes.delete(
    name=resource_name,  # Required.
    force=True,          # Optional.
)
```
