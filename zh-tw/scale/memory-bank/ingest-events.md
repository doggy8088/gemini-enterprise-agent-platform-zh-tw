---
title: "匯入事件"
original_title: "Ingest Events"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/ingest-events"
lastmod: "2026-11-20T00:25:09+00:00"
---

`IngestEvents` API 將事件匯入與 Memory Bank 的記憶產生解耦。您可以持續將內容串流至 Memory Bank，當您的觸發條件滿足時，系統便會自動執行記憶產生。

若要完成本指南示範的步驟，您必須先依照[設定 Memory Bank](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/setup.md.txt)的步驟操作。

本頁的範例使用 `agentplatform` SDK，它提供最新的 `IngestEvents` 設定選項。使用 `agentplatform` 初始化用戶端：

```python
import agentplatform

client = agentplatform.Client(
    project="PROJECT_ID",
    location="LOCATION",
)
```

## 瞭解事件匯入

使用 `GenerateMemories` API 時，記憶產生會立即觸發。此方法讓您能直接控制記憶產生的時機。`IngestEvents` 則提供一種串流模式，將事件匯入與記憶產生解耦：

- **持續匯入**：只要有新資料可用，您就能持續將脈絡串流至 Memory Bank。
- **去重複**：Memory Bank 會根據共用的事件 ID，自動偵測並忽略重疊的對話歷史記錄。
- **自動化觸發**：只有在滿足特定條件（例如事件數量門檻或閒置時間）時，才會自動觸發記憶產生。
- **非同步產生**：事件會在背景處理。API 會立即傳回長時間執行的作業 (LRO)，您可以輪詢或監控它，直到觸發條件滿足並產生記憶為止。

### 串流與長時間執行的作業 (LRO)

串流的作用如同隔離的緩衝區，可跨多個請求累積事件。每個串流由其 `scope` 與 `stream_id` 的組合唯一界定。如果您未提供串流 ID，Memory Bank 會使用 `default` 作為 ID。事件只有在共用完全相同的範圍與 ID 時，才會一起暫存並「排清 (flush)」，確保記憶產生期間的嚴格隔離。

對同一個串流的多次匯入呼叫，在記憶產生被觸發並完成之前，都會傳回同一個 LRO。完成後，此 `IngestEvents` LRO 會包含 `GenerateMemories` API 呼叫的下游 LRO。之後對該串流的任何匯入請求都會傳回新的 LRO。

## 觸發記憶產生

如果沒有任何觸發條件滿足，串流中所有待處理的事件會在最後一個事件匯入 24 小時後自動排清。此限制可確保 Memory Bank 處理所有事件，包括已被棄置的事件。

`generation_trigger_config` 決定收集到的事件何時排清並進行記憶產生處理。您可以設定下列觸發條件：

- **事件數量** (`event_count`)：累積的唯一事件數量達到上限時觸發產生。
- **閒置時間** (`idle_duration`，以秒為單位、精細度為分鐘，也就是您必須指定 60 的倍數)：當串流在指定時間內未收到新事件時觸發產生（例如 `"300s"`）。
- **固定間隔** (`fixed_interval`，以秒為單位、精細度為分鐘，也就是您必須指定 60 的倍數)：以固定節奏執行產生，每隔指定時間輪詢增量事件（例如 `"300s"`）。
- **強制排清** (`force_flush`)：立即排清所有待處理的事件。

您可以在同一個 `generation_rule` 中結合事件數量規則與時間型規則。例如，您可以同時設定 `event_count` 與 `idle_duration`。當設定的條件不只一個時，只要其中任何一個滿足，就會觸發產生，以先發生者為準。這兩個時間型條件互斥：單一規則只能指定 `idle_duration` 或 `fixed_interval` 其中之一，不能兩者都指定。`force_flush` 欄位獨立於這些規則之外，永遠會立即排清待處理的事件。

API 會使用 `event_id` 自動去除重複資料。只要為每個事件提供唯一 ID，就只會將新事件加入緩衝區。

### 在產生視窗之間延續脈絡

根據預設，每個產生視窗只處理自上次排清以來累積的事件。若要讓記憶在連續的產生視窗之間保持連貫，您可以在 `generation_rule` 中設定 `overlap_event_count`，將脈絡從一個視窗延續到下一個視窗。這會在下一個視窗的開頭，重新納入最後 *N* 個已處理的事件。

延續的事件不計入觸發條件。`overlap_event_count` 的值必須是小於 `event_count` 的正整數，且需要同時設定 `event_count` 或時間型規則（`idle_duration` 或 `fixed_interval`）。

## 資料來源

使用 `IngestEvents` 時，您可以在應用程式請求中直接提交事件，透過直接酬載中的 [direct_contents_source](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/generate-memories.md.txt#direct-contents-source) 提供內容。

下列範例展示不同的觸發方式。

#### 範例：事件數量觸發

此範例使用自訂串流，並在串流中累積 10 個唯一事件時觸發產生。

### Dictionary

```python
client.memory_banks.ingest_events(
    name=memory_bank.name,
    stream_id="my-custom-stream",
    direct_contents_source={
        "events": [
            {
                "content": {
                    "role": "user",
                    "parts": [{"text": "My favorite color is blue."}]
                },
                "event_id": "event-1" # Optional, used for deduplication.
            }
        ]
    },
    generation_trigger_config={
        "generation_rule": {
            "event_count": 10
        }
    },
    scope={"user_id": "123"}
)
```

### Class-based

```python
from google import genai
from agentplatform import types

client.memory_banks.ingest_events(
    name=memory_bank.name,
    stream_id="my-custom-stream",
    direct_contents_source=types.IngestionDirectContentsSource(
        events=[
            types.IngestionDirectContentsSourceEvent(
                content=genai.types.Content(
                    role="user",
                    parts=[genai.types.Part.from_text(text="My favorite color is blue.")]
                ),
                event_id="event-1" # Optional, used for deduplication.
            )
        ]
    ),
    generation_trigger_config=types.MemoryGenerationTriggerConfig(
        generation_rule=types.MemoryGenerationTriggerConfigGenerationTriggerRule(
            event_count=10
        )
    ),
    scope={"user_id": "123"}
)
```

#### 範例：時間型閒置時間觸發

此範例在串流 5 分鐘（`300s`）未收到新事件時觸發產生，同時也設定了自訂的 `stream_id`。

### Dictionary

```python
client.memory_banks.ingest_events(
    name=memory_bank.name,
    stream_id="my-custom-stream",
    direct_contents_source={
        "events": [
            {
                "content": {
                    "role": "user",
                    "parts": [{"text": "I will be back in a bit."}]
                },
                "event_id": "event-2" # Optional, used for deduplication.
            }
        ]
    },
    generation_trigger_config={
        "generation_rule": {
            "idle_duration": "300s"
        }
    },
    scope={"user_id": "123"}
)
```

### Class-based

```python
from google import genai
from agentplatform import types

client.memory_banks.ingest_events(
    name=memory_bank.name,
    stream_id="my-custom-stream",
    direct_contents_source=types.IngestionDirectContentsSource(
        events=[
            types.IngestionDirectContentsSourceEvent(
                content=genai.types.Content(
                    role="user",
                    parts=[genai.types.Part.from_text(text="I will be back in a bit.")]
                ),
                event_id="event-2" # Optional, used for deduplication.
            )
        ]
    ),
    generation_trigger_config=types.MemoryGenerationTriggerConfig(
        generation_rule=types.MemoryGenerationTriggerConfigGenerationTriggerRule(
            idle_duration="300s"
        )
    ),
    scope={"user_id": "123"}
)
```

#### 範例：結合事件型與時間型觸發

此範例在同一個請求中設定兩個觸發條件。當累積 10 個唯一事件，或串流閒置 5 分鐘（`300s`）時，就會執行產生，以先發生者為準。

### Dictionary

```python
client.memory_banks.ingest_events(
    name=memory_bank.name,
    stream_id="my-custom-stream",
    direct_contents_source={
        "events": [
            {
                "content": {
                    "role": "user",
                    "parts": [{"text": "Let's keep this conversation going."}]
                },
                "event_id": "event-3" # Optional, used for deduplication.
            }
        ]
    },
    generation_trigger_config={
        "generation_rule": {
            "event_count": 10,
            "idle_duration": "300s"
        }
    },
    scope={"user_id": "123"}
)
```

### Class-based

```python
from google import genai
from agentplatform import types

client.memory_banks.ingest_events(
    name=memory_bank.name,
    stream_id="my-custom-stream",
    direct_contents_source=types.IngestionDirectContentsSource(
        events=[
            types.IngestionDirectContentsSourceEvent(
                content=genai.types.Content(
                    role="user",
                    parts=[genai.types.Part.from_text(text="Let's keep this conversation going.")]
                ),
                event_id="event-3" # Optional, used for deduplication.
            )
        ]
    ),
    generation_trigger_config=types.MemoryGenerationTriggerConfig(
        generation_rule=types.MemoryGenerationTriggerConfigGenerationTriggerRule(
            event_count=10,
            idle_duration="300s"
        )
    ),
    scope={"user_id": "123"}
)
```

#### 範例：強制排清事件

此範例無條件略過任何觸發條件，立即強制排清串流中所有待處理的事件並進行處理。

### Dictionary

```python
client.memory_banks.ingest_events(
    name=memory_bank.name,
    stream_id="my-custom-stream",
    direct_contents_source={
        "events": [
            {
                "content": {
                    "role": "user",
                    "parts": [{"text": "That's all for today!"}]
                },
            }
        ]
    },
    config={
        "force_flush": True
    },
    scope={"user_id": "123"}
)
```

### Class-based

```python
from google import genai
from agentplatform import types

client.memory_banks.ingest_events(
    name=memory_bank.name,
    stream_id="my-custom-stream",
    direct_contents_source=types.IngestionDirectContentsSource(
        events=[
            types.IngestionDirectContentsSourceEvent(
                content=genai.types.Content(
                    role="user",
                    parts=[genai.types.Part.from_text(text="That's all for today!")]
                ),
            )
        ]
    ),
    config=types.IngestEventsConfig(
        force_flush=True
    ),
    scope={"user_id": "123"}
)
```

#### 範例：在視窗之間延續脈絡

此範例每累積 10 個唯一事件就觸發一次產生，並在下一個視窗中重新納入最後 2 個已處理的事件，讓記憶在視窗之間保持連貫。

### Dictionary

```python
client.memory_banks.ingest_events(
    name=memory_bank.name,
    stream_id="my-custom-stream",
    direct_contents_source={
        "events": [
            {
                "content": {
                    "role": "user",
                    "parts": [{"text": "Let's continue where we left off."}]
                },
            }
        ]
    },
    generation_trigger_config={
        "generation_rule": {
            "event_count": 10,
            "overlap_event_count": 2
        }
    },
    scope={"user_id": "123"}
)
```

### Class-based

```python
from google import genai
from agentplatform import types

client.memory_banks.ingest_events(
    name=memory_bank.name,
    stream_id="my-custom-stream",
    direct_contents_source=types.IngestionDirectContentsSource(
        events=[
            types.IngestionDirectContentsSourceEvent(
                content=genai.types.Content(
                    role="user",
                    parts=[genai.types.Part.from_text(text="Let's continue where we left off.")]
                ),
            )
        ]
    ),
    generation_trigger_config=types.MemoryGenerationTriggerConfig(
        generation_rule=types.MemoryGenerationTriggerConfigGenerationTriggerRule(
            event_count=10,
            overlap_event_count=2
        )
    ),
    scope={"user_id": "123"}
)
```

## 設定記憶修訂版本

與 `GenerateMemories` 相同，`IngestEvents` 會為其產生的記憶建立[記憶修訂版本](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/revisions.md.txt)。您可以在 `config` 中設定下列欄位，來設定匯入請求所產生的修訂版本：

- **修訂版本標籤** (`revision_labels`)：套用至所產生記憶修訂版本的鍵值組合。例如，您可以用資料來源標記修訂版本，之後再依該標籤[篩選修訂版本](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/revisions.md.txt#list-memory-revisions)。
- **修訂版本到期** (`revision_expire_time` 或 `revision_ttl`)：控制所產生記憶修訂版本的[到期](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/revisions.md.txt#revision-expiration)時間。如果您未設定到期時間，Memory Bank 會使用執行個體設定，或預設的存留時間 (TTL) 365 天。
- **停用修訂版本** (`disable_memory_revisions`)：如果為 `True`，Memory Bank 就[不會為此請求產生的記憶建立修訂版本](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/revisions.md.txt#disable-memory-revisions)。

下列範例以資料來源標記所產生的修訂版本，並將其保留 30 天：

### Dictionary

```python
client.memory_banks.ingest_events(
    name=memory_bank.name,
    stream_id="my-custom-stream",
    direct_contents_source={
        "events": [
            {
                "content": {
                    "role": "user",
                    "parts": [{"text": "My favorite color is blue."}]
                },
            }
        ]
    },
    generation_trigger_config={
        "generation_rule": {
            "event_count": 10
        }
    },
    config={
        "revision_labels": {"data_source": "321"},
        # Persist memory revisions for 30 days after they're created.
        "revision_ttl": f"{30 * 60 * 60 * 24}s"
    },
    scope={"user_id": "123"}
)
```

### Class-based

```python
from google import genai
from agentplatform import types

client.memory_banks.ingest_events(
    name=memory_bank.name,
    stream_id="my-custom-stream",
    direct_contents_source=types.IngestionDirectContentsSource(
        events=[
            types.IngestionDirectContentsSourceEvent(
                content=genai.types.Content(
                    role="user",
                    parts=[genai.types.Part.from_text(text="My favorite color is blue.")]
                ),
            )
        ]
    ),
    generation_trigger_config=types.MemoryGenerationTriggerConfig(
        generation_rule=types.MemoryGenerationTriggerConfigGenerationTriggerRule(
            event_count=10
        )
    ),
    config=types.IngestEventsConfig(
        revision_labels={"data_source": "321"},
        # Persist memory revisions for 30 days after they're created.
        revision_ttl=f"{30 * 60 * 60 * 24}s"
    ),
    scope={"user_id": "123"}
)
```

## 為產生的記憶附加中繼資料

您可以為從匯入事件產生的記憶附加[中繼資料](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/generate-memories.md.txt#metadata)。中繼資料讓您能在記憶事實旁邊儲存結構化資訊（字串、雙精度浮點數、布林值或時間戳記），有助於[篩選](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/fetch-memories.md.txt#metadata-filter)或管理記憶的生命週期。

使用 `metadata_merge_strategy` 控制中繼資料在整合期間如何與既有記憶互動。您可以將其設為 `OVERWRITE`（未設定時的預設值）、`MERGE` 或 `REQUIRE_EXACT_MATCH`。如需更多資訊，請參閱[在整合期間使用中繼資料](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/generate-memories.md.txt#metadata)。

### Dictionary

```python
client.memory_banks.ingest_events(
    name=memory_bank.name,
    stream_id="my-custom-stream",
    direct_contents_source={
        "events": [
            {
                "content": {
                    "role": "user",
                    "parts": [{"text": "My favorite color is blue."}]
                },
            }
        ]
    },
    generation_trigger_config={
        "generation_rule": {
            "event_count": 10
        }
    },
    config={
        "metadata": {
            "my_string_key": {"string_value": "my_string_value"},
            "my_boolean_key": {"bool_value": True}
        },
        "metadata_merge_strategy": "MERGE"
    },
    scope={"user_id": "123"}
)
```

### Class-based

```python
from google import genai
from agentplatform import types

client.memory_banks.ingest_events(
    name=memory_bank.name,
    stream_id="my-custom-stream",
    direct_contents_source=types.IngestionDirectContentsSource(
        events=[
            types.IngestionDirectContentsSourceEvent(
                content=genai.types.Content(
                    role="user",
                    parts=[genai.types.Part.from_text(text="My favorite color is blue.")]
                ),
            )
        ]
    ),
    generation_trigger_config=types.MemoryGenerationTriggerConfig(
        generation_rule=types.MemoryGenerationTriggerConfigGenerationTriggerRule(
            event_count=10
        )
    ),
    config=types.IngestEventsConfig(
        metadata={
            "my_string_key": types.MemoryMetadataValue(string_value="my_string_value"),
            "my_boolean_key": types.MemoryMetadataValue(bool_value=True)
        },
        metadata_merge_strategy=types.MemoryMetadataMergeStrategy.MERGE
    ),
    scope={"user_id": "123"}
)
```

## 後續步驟

- [擷取產生的記憶](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/fetch-memories.md.txt)
- [檢查記憶修訂版本](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/revisions.md.txt)
