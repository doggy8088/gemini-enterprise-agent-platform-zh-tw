---
title: "擷取記憶"
original_title: "Fetch memories"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/fetch-memories"
lastmod: "2026-11-20T00:25:09+00:00"
---

Agent Platform Memory Bank 讓您依需求使用不同的作業來擷取已儲存的記憶。您可以擷取單一記憶、列出並篩選記憶，或執行以範圍為基礎的擷取並搭配相似度搜尋。

<br />

本文件說明如何在 Google Cloud 控制台
或使用 Agent Platform SDK 擷取與檢視記憶。

如果您使用 Agent Development Kit (ADK)，您的代理程式可以自動為您協調編排這些呼叫。請參閱[使用 ADK 的快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/adk-quickstart.md.txt)。

## 事前準備

如要完成本頁的步驟，您必須先完成[為 Memory Bank 進行設定](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/setup)中的步驟。

## 擷取作業

您可以透過下列方式擷取產生的記憶：

- [取得記憶](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/fetch-memories.md.txt#get-memory)：使用
  Agent Platform SDK 取得單一記憶的完整內容。

- [擷取記憶](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/fetch-memories.md.txt#scope-based)：使用 Agent Platform SDK，透過以範圍為基礎的記憶擷取來
  擷取記憶。您可以使用
  相似度搜尋擷取記憶，或擷取範圍內的所有記憶。

- [列出記憶](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/fetch-memories.md.txt#list-memories)：在
  Google Cloud 控制台中或使用 Agent Platform SDK 列出並篩選記憶。

### 取得記憶

使用 `GetMemories` 取得單一記憶的完整內容：

```python
memory = client.memory_banks.memories.get(
    name="MEMORY_NAME")
```

請替換下列項目：

- `MEMORY_NAME`：格式為 "projects/.../locations/.../reasoningEngines/.../memories..." 的完整記憶名稱。

### 使用以範圍為基礎的擷取來擷取記憶

您可以使用 `RetrieveMemories` 為特定範圍擷取記憶。只有
範圍與擷取
請求完全相同（與順序無關）的記憶才會被傳回。例如，您可以使用 `{"user_id": "123"}` 擷取限定於特定使用者的所有記憶。如果沒有傳回任何記憶，
表示 Memory Bank 沒有所提供範圍的任何記憶。

記憶的範圍在記憶產生或建立時定義，且
不可變更。

您可以使用 `RetrieveMemories` 為
特定範圍執行下列作業：

- [使用相似度搜尋擷取記憶](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/fetch-memories.md.txt#similarity-search)
- [擷取所有記憶](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/fetch-memories.md.txt#retrieve-all)

#### 使用相似度搜尋擷取記憶

對於某個特定範圍有許多記憶的情況，您可以透過提供
相似度搜尋參數，使用相似度搜尋只擷取最相似的記憶。Memory Bank 在執行相似度
搜尋時，只會考量範圍與請求完全相同的記憶。相似度搜尋會比較記憶事實的嵌入向量與
請求搜尋查詢之間的相似程度。

傳回的記憶會依最相似（歐幾里得距離最短）到
最不相似（歐幾里得距離最長）排序：

```python
results = client.memory_banks.memories.retrieve(
    name=memory_bank.name,
    scope=SCOPE,
    similarity_search_params={
        "search_query": "QUERY",
        # Optional. Defaults to 3.
        "top_k": 3
    }
)
# RetrieveMemories returns a pager. You can use `page` to retrieve memories.

results.page

"""
Returns:

[
    RetrieveMemoriesResponseRetrievedMemory(
      memory=Memory(
        name="projects/.../locations/.../reasoningEngines/.../memories/...",
        ...
        fact="This is a fact."
      },
      distance=0.5
    ),
    RetrieveMemoriesResponseRetrievedMemory(
      memory=Memory(
        name="projects/.../locations/.../reasoningEngines/.../memories/...",
        ...
        fact="This is another fact."
      ),
      distance=0.7
    ),
]
"""
```

請替換下列項目：

- `QUERY`：要執行相似度搜尋的查詢。例如，您
  可以使用對話中最後一個使用者回合做為查詢。

- `SCOPE`：代表相似度搜尋範圍的字典。例如
  `{"user_id": "123"}`。只有範圍與
  請求相同的記憶才會被考量。

#### 擷取所有記憶

如果未提供相似度搜尋參數，`RetrieveMemories` 會傳回所有
具有所提供範圍的記憶，無論它們與
目前對話的相似程度為何。

> [!WARNING]
> **警告：** 在沒有相似度搜尋的情況下擷取所有記憶，可能會傳回多個分頁。對 `RetrieveMemories` 回應呼叫 `list()` 會觸發跨所有分頁的自動分頁。對於大型集合，請直接使用 `response.page` 一次擷取一頁的項目，避免非預期的呼叫。

```python
results = client.memory_banks.memories.retrieve(
    name=memory_bank.name,
    scope=SCOPE
)
# RetrieveMemories returns a pager. You can use `page` to retrieve up to 100 memories per page.

results.page

"""
Returns:

[
    RetrieveMemoriesResponseRetrievedMemory(
      memory=Memory(
        name="projects/.../locations/.../reasoningEngines/.../memories/...",
        ...
        fact="This is a fact."
      }
    ),
    RetrieveMemoriesResponseRetrievedMemory(
      memory=Memory(
        name="projects/.../locations/.../reasoningEngines/.../memories/...",
        ...
        fact="This is another fact."
      }
    ),
]
"""
```

請替換下列項目：

- `SCOPE`：代表擷取範圍的字典。例如 `{"user_id": "123"}`。只有範圍與請求相同的記憶才會被傳回。

### 列出記憶

您可以在 Google Cloud 控制台中或使用
Agent Platform SDK 列出並檢視記憶。

### 控制台

如要在 Google Cloud 控制台中查看與篩選記憶（需要
`aiplatform.memories.list`，包含於 `roles/aiplatform.memoryViewer` 與
`roles/aiplatform.memoryUser` 中）：

1. 在 Google Cloud 控制台中開啟您的執行個體：

   - **獨立的 Memory Bank 執行個體**：前往
     Agent Platform **Memory Bank** 頁面並點按您的執行個體。

     [前往 Memory Bank](https://console.cloud.google.com/agent-platform/memory-bank)
   - **部署在 Agent Runtime 上的代理程式**：前往
     Agent Platform **Deployments** 頁面並點按您的代理程式。

     [前往 Deployments](https://console.cloud.google.com/agent-platform/runtimes)
2. 開啟 **Memories** 分頁。依預設，**Unstructured** 檢視
   會顯示記憶表格（**Scope**、**Resource Name**、**Fact**、
   **Created** 與 **Updated**）。

3. 選用：篩選或管理記憶：

   - **依範圍篩選**：在篩選列中輸入 `key:value` 鍵值對（例如 `user_id:123`），或點按任一列中的範圍標籤。
   - **查看結構化設定檔**：切換至 **Structured** 並選取完整的範圍，或在 **Unstructured** 中套用範圍篩選並點按 **Search structured memories**。如需詳細資訊，請參閱[記憶
     設定檔](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/profiles#inspect-profiles)。
   - **編輯、檢視修訂版本或刪除**：點按記憶列上的**更多動作**選單 ()，並選取 **Edit**、**View revisions** 或 **Delete**。

### Agent Platform SDK

> [!WARNING]
> **警告：** 對 `ListMemories` 回應呼叫 `list()` 會觸發跨所有分頁的自動分頁。對於大型集合，請直接使用 `response.page` 一次擷取一頁的項目，避免非預期的呼叫。

使用 `ListMemories` 從您的 Memory Bank 列出記憶，
不進行以範圍為基礎的篩選。如需以範圍為基礎的擷取，請改用
[`RetrieveMemories`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/fetch-memories.md.txt#scope-based)。不建議將 `ListMemories`
用於低延遲擷取。

```python
pager = client.memory_banks.memories.list(name=memory_bank.name)
for page in pager:
  print(page)
```

## 篩選記憶

本節說明如何使用篩選條件限制要
擷取哪些記憶。您可以依下列項目篩選：

- 使用 `filter_groups` 屬性，依中繼資料篩選，適用於[以範圍為基礎的
  擷取](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/fetch-memories#scope-based)。

- 使用 `filter` 依系統欄位篩選。系統欄位包括記憶的 `topics`、
  `create_time`、`update_time` 與 `fact`。

同一個請求中可以同時使用中繼資料與系統欄位篩選。

### 依中繼資料篩選

> [!NOTE]
> **注意：** 依中繼資料篩選僅支援[以範圍為基礎的
> 擷取](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/fetch-memories#scope-based)與[清除
> 記憶](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/api-quickstart#purge-memories)。

在建立、更新或產生記憶時，您可以將結構化
中繼資料套用至已儲存的記憶：

```python
import datetime

from agentplatform import types

metadata = {
    "my_string_key": types.MemoryMetadataValue(string_value="my_string_value"),
    "my_double_key": types.MemoryMetadataValue(double_value=123.456),
    "my_boolean_key": types.MemoryMetadataValue(bool_value=True),
    "my_timestamp_key": types.MemoryMetadataValue(
        timestamp_value=datetime.datetime(
            2027, 1, 1, 12, 30, 00, tzinfo=datetime.timezone.utc
        )
    ),
}

client.memory_banks.memories.create(
  ...,
  config={"metadata": metadata}
)

client.memory_banks.memories.update(
  ...,
  config={"metadata": metadata}
)

client.memory_banks.memories.generate(
  ...,
  config={"metadata": metadata}
)
```

擷取記憶時，您可以使用
`filter_groups` 屬性依這類中繼資料篩選。中繼資料篩選條件以[析取範式
(DNF)](https://en.wikipedia.org/wiki/Disjunctive_normal_form) 定義，這是一種
由 AND 的 OR 組成的邏輯運算式。

例如，下列請求會擷取包含
中繼資料（`{"my_string_key": {"string_value": "my_value"}}` AND
`{"my_double_key": {"double": 1.23}}`）OR `{"my_string_key": {"string_value":
"other"}}` 的記憶。

### 字典

```python
results = client.memory_banks.memories.retrieve(
  ...,
  config={
    # Each element of `filter_groups` is combined using OR logic.
    "filter_groups": [
      {
        # Each element of `filters` is combined using AND logic.
        "filters": [
          {
            "key": "my_string_key",
            "value": {"string_value": "my_value"}
          },
          {
            "key": "my_double_key",
            "value": {"double_value": 1.23}
          }
        ]
      },
      {
        "filters": [
          {
            "key": "my_string_key",
            "value": {"string_value": "other"}
          }
        ]
      }
    ]
  }
)
```

### 以類別為基礎

```python
from agentplatform import types

results = client.memory_banks.memories.retrieve(
  ...,
  config=types.RetrieveMemoriesConfig(
    # Each element of `filter_groups` is combined using OR logic.
    filter_groups=[
      types.MemoryConjunctionFilter(
        # Each element of `filters` is combined using AND logic.
        filters=[
          types.MemoryFilter(
            key="my_string_key",
            value=types.MemoryMetadataValue(string_value="my_value")
          ),
          types.MemoryFilter(
            key="my_double_key",
            value=types.MemoryMetadataValue(double_value=1.23)
          )
        ]
      ),
      types.MemoryConjunctionFilter(
        filters=[
          types.MemoryFilter(
            key="my_string_key",
            value=types.MemoryMetadataValue(string_value="other")
          )
        ]
      )
    ]
  )
)

```

### 依系統欄位篩選

您可以使用 `filter` 屬性依系統欄位篩選，該屬性預期
使用 [EBNF](https://google.aip.dev/assets/misc/ebnf-filtering.txt)
語法的字串值。系統欄位包括 `create_time`、`update_time`、`fact` 與
[`topics`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/fetch-memories.md.txt#topic-filter)。

建構篩選字串時，EBNF 語法有下列要求：

- 如要合併篩選條件，請使用 `AND` 與 `OR`。
- 字串應使用雙引號 `"`。
- 日期時間欄位（如 `create_time`）可使用雙引號括住、代表 ISO 8601 日期時間的字串，或代表自 Unix 紀元起微秒數的數值欄位。

例如，下列篩選條件可用於擷取 `fact`
包含子字串 "allergies"，且 `update_time` 在 2026 年 1 月 1 日之後的記憶。

```python
filter_string = 'fact=~".*allergies.*" AND update_time>="2026-01-01T00:00:00Z"'

client.memory_banks.memories.retrieve(
  ...,
  config={"filter": filter_string}
)

client.memory_banks.memories.list(
  ...,
  config={"filter": filter_string}
)
```

#### 依主題篩選

產生的記憶會自動標記相關的[記憶
主題](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/generate-memories#memory-topics)。

如要依受管理的主題篩選，請使用 `topics.managed_memory_topic` 做為欄位名稱，
並以預期的 `ManagedTopicEnum` 做為值，例如
`topics.managed_memory_topic: USER_PREFERENCES`。

如要依自訂主題篩選，請使用 `topics.custom_memory_topic_label` 做為欄位
名稱，並以預期主題的標籤做為值，例如
`topics.custom_memory_topic_label: custom-label`。

```python
filter_string = "topics.managed_memory_topic: USER_PREFERENCES " + \
"OR topics.custom_memory_topic_label: custom-label"

client.memory_banks.memories.retrieve(
  ...,
  config={"filter": filter_string}
)

client.memory_banks.memories.list(
  ...,
  config={"filter": filter_string}
)
```
