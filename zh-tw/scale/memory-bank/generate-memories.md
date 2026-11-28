---
title: "產生記憶"
original_title: "Generate memories"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/generate-memories"
lastmod: "2026-11-20T00:25:16+00:00"
---

Agent Platform Memory Bank 讓您從使用者與代理程式之間的對話建構長期記憶。這個程序在觸發時會自動進行，從中擷取對未來互動有價值的資訊。

<br />

本文件說明記憶產生的運作方式、如何使用主題自訂記憶擷取，以及如何觸發記憶產生請求。

如需設定環境的資訊，請參閱[為 Memory Bank 進行設定](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/setup.md.txt)。

## 瞭解記憶產生

> [!IMPORTANT]
> **重要：** 並非所有使用者與代理程式的互動都會產生記憶的建立或更新。Memory Bank 只會保存經判斷對未來互動有價值的資訊。

> [!CAUTION]
> **警告：** 雖然 Memory Bank 已被指示排除敏感或個人資料，但系統並非萬無一失。因此，您應假設部分敏感或個人資訊仍可能被儲存，不應僅依賴這項功能來篩除這類資料。

Memory Bank 會從來源資料中擷取記憶，並為特定的記憶集合（由 `scope` 定義）自行策管
記憶，隨著時間新增、
更新與移除記憶。

當您觸發記憶產生時，Memory Bank 會執行
下列作業：

- **擷取**：從使用者與代理程式的對話中擷取關於使用者的資訊。只有符合您
  執行個體至少一個[記憶主題](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/generate-memories.md.txt#memory-topics)的資訊才會被保存。

- **整合**：根據擷取的資訊，判斷範圍相同的現有記憶
  是否應刪除或更新。
  Memory Bank 會檢查新記憶是否重複或
  矛盾，再將其與現有記憶合併。如果現有
  記憶與新資訊不重疊，則會建立
  新的記憶。

  - 依預設，Memory Bank 在整合時會考量範圍相同的
    所有現有記憶。如果您想使用中繼資料更精細地限制哪些
    記憶符合整合資格，請使用
    [`REQUIRE_EXACT_MATCH` 中繼資料合併策略](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/generate-memories.md.txt#metadata)。

  - 依預設，比對時只會使用記憶的最新[修訂版本](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/revisions.md.txt)。
    為了更有效地辨識長期趨勢
    並佐證資料，您可以在[建立 Agent Platform 執行個體時](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/setup#consolidation-customization)提高 `revisions_per_candidate_count`，
    在整合邏輯中納入更多歷史修訂版本。

![記憶產生
演算法](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/images/memory-bank-generation.png)

您可以使用[記憶
修訂版本](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/revisions)檢視記憶產生的中間步驟，並查看記憶在多個請求之間如何變化。每個
修訂版本都包含每個記憶
產生請求中擷取步驟的中間輸出
（`extracted_memories`）與最終整合步驟的輸出（`fact`）。

```python
list(client.memory_banks.memories.revisions.list(
  name="projects/.../locations/.../reasoningEngines/.../memories/.../revisions/..."))

"""
[
  MemoryRevision(
    name="projects/123/locations/us-central1/reasoningEngines/456/memories/789/revision/456",
    fact="This is my updated fact",
    extracted_memories=[
      IntermediateExtractedMemory(
        fact='This is the output of extraction for a single request.'
      ),
    ],
    ...
  ),
  MemoryRevision(
    name="projects/123/locations/us-central1/reasoningEngines/456/memories/789/revision/123",
    fact="This is my original fact",
    extracted_memories=[
      IntermediateExtractedMemory(
        fact='This is my original fact.'
      ),
    ],
    ...
  )
]
"""
```

### 記憶主題

「記憶主題」定義了 Memory Bank 認為
有意義、因此應保存為產生記憶的資訊。
Memory Bank 支援兩種類型的記憶主題：

- **受管理的主題**：標籤與指示由
  Memory Bank 定義。您只需要提供受管理
  主題的名稱。例如：

  ### 字典

  ```python
  memory_topic = {
      "managed_memory_topic": {
          "managed_topic_enum": "USER_PERSONAL_INFO"
      }
  }
  ```

  ### 以類別為基礎

  ```python
  from agentplatform.types import ManagedTopicEnum
  from agentplatform.types import MemoryBankCustomizationConfigMemoryTopic as MemoryTopic
  from agentplatform.types import MemoryBankCustomizationConfigMemoryTopicManagedMemoryTopic as ManagedMemoryTopic

  memory_topic = MemoryTopic(
      managed_memory_topic=ManagedMemoryTopic(
          managed_topic_enum=ManagedTopicEnum.USER_PERSONAL_INFO
      )
  )
  ```
- **自訂主題**：標籤與指示由您在設定
  Memory Bank 執行個體時定義。它們會被用於 Memory Bank 擷取步驟的提示詞
  中。例如：

  ### 字典

  ```python
  memory_topic = {
      "custom_memory_topic": {
          "label": "business_feedback",
          "description": """Specific user feedback about their experience
          at the coffee shop. This includes opinions on drinks, food,
          pastries, ambiance, staff friendliness, service speed,
          cleanliness, and any suggestions for improvement."""
      }
  }
  ```

  ### 以類別為基礎

  ```python
  from agentplatform.types import MemoryBankCustomizationConfigMemoryTopic as MemoryTopic
  from agentplatform.types import MemoryBankCustomizationConfigMemoryTopicCustomMemoryTopic as CustomMemoryTopic

  memory_topic = MemoryTopic(
      custom_memory_topic=CustomMemoryTopic(
          label="business_feedback",
          description="""Specific user feedback about their experience at
          the coffee shop. This includes opinions on drinks, food,
          pastries, ambiance, staff friendliness, service speed,
          cleanliness, and any suggestions for improvement."""
      )
  )
  ```

  使用自訂主題時，建議同時提供[少樣本
  範例](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/setup#configure-few-shots)，
  示範應如何從您的對話中擷取記憶。

依預設，Memory Bank 會保存下列所有受管理
主題：

- **使用者資訊** (`USER_PERSONAL_INFO`)：關於使用者的
  重要資訊，例如姓名、關係、嗜好與
  重要日期。例如「I work at Google」或「My wedding anniversary
  is on December 31」。

- **使用者偏好** (`USER_PREFERENCES`)：明示或暗示的喜好、
  不喜好、偏好的風格或模式。例如「I prefer the middle
  seat.」

- **關鍵對話事件與任務結果** (`KEY_CONVERSATION_DETAILS`)：
  對話中的重要里程碑或結論。例如「I
  booked plane tickets for a round trip between JFK and SFO. I leave on June
  1, 2025 and return on June 7, 2025.」

- **明確的記住／忘記指示** (`EXPLICIT_INSTRUCTIONS`)：
  使用者明確要求代理程式記住或忘記的資訊。
  例如，如果使用者說「Remember that I primarily use Python」，
  Memory Bank 會產生類似「I primarily use
  Python」的記憶。

這相當於使用下列這組受管理的記憶主題：

### 字典

```python
  memory_topics = [
      {"managed_memory_topic": {"managed_topic_enum": "USER_PERSONAL_INFO"}},
      {"managed_memory_topic": {"managed_topic_enum": "USER_PREFERENCES"}},
      {"managed_memory_topic": {"managed_topic_enum": "KEY_CONVERSATION_DETAILS"}},
      {"managed_memory_topic": {"managed_topic_enum": "EXPLICIT_INSTRUCTIONS"}},
  ]
```

### 以類別為基礎

```python
from agentplatform.types import ManagedTopicEnum
from agentplatform.types import MemoryBankCustomizationConfigMemoryTopic as MemoryTopic
from agentplatform.types import MemoryBankCustomizationConfigMemoryTopicManagedMemoryTopic as ManagedMemoryTopic

memory_topics = [
  MemoryTopic(
      managed_memory_topic=ManagedMemoryTopic(
          managed_topic_enum=ManagedTopicEnum.USER_PERSONAL_INFO)),
  MemoryTopic(
      managed_memory_topic=ManagedMemoryTopic(
          managed_topic_enum=ManagedTopicEnum.USER_PREFERENCES)),
  MemoryTopic(
      managed_memory_topic=ManagedMemoryTopic(
          managed_topic_enum=ManagedTopicEnum.KEY_CONVERSATION_DETAILS)),
  MemoryTopic(
      managed_memory_topic=ManagedMemoryTopic(
          managed_topic_enum=ManagedTopicEnum.EXPLICIT_INSTRUCTIONS)),
]
```

如果您想自訂 Memory Bank 保存哪些主題，請在設定 Memory Bank 時，
於您的[自訂
設定](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/setup#customization-config)中設定記憶主題。

### 在整合期間使用中繼資料

您可以將中繼資料附加至產生的記憶。中繼資料讓您能將
結構化資訊（字串、雙精度浮點數、布林值或時間戳記）與
記憶事實一併儲存。這對
[篩選](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/fetch-memories.md.txt#metadata-filter)
或管理記憶的生命週期很有用。

### 字典

```python
import datetime

client.memory_banks.memories.generate(
    ...,
    config={
        "metadata": {
            "my_string_key": {"string_value": "my_string_value"},
            "my_double_key": {"double_value": 123.456},
            "my_boolean_key": {"bool_value": True},
            "my_timestamp_key": {
                "timestamp_value": datetime.datetime(
                    2027, 1, 1, 12, 30, 00, tzinfo=datetime.timezone.utc
                )
            }
        },
        "metadata_merge_strategy": "MERGE"
    },
)
```

### 以類別為基礎

```python
import datetime

from agentplatform import types

client.memory_banks.memories.generate(
    ...,
    config=types.GenerateMemoriesConfig(
        metadata={
            "my_string_key": types.MemoryMetadataValue(string_value="my_string_value"),
            "my_double_key": types.MemoryMetadataValue(double_value=123.456),
            "my_boolean_key": types.MemoryMetadataValue(bool_value=True),
            "my_timestamp_key": types.MemoryMetadataValue(
                timestamp_value=datetime.datetime(
                    2027, 1, 1, 12, 30, 00, tzinfo=datetime.timezone.utc
                )
            ),
        },
        metadata_merge_strategy=types.MemoryMetadataMergeStrategy.MERGE,
    )
)
```

透過使用 `metadata_merge_strategy`，您可以控制新中繼資料在整合期間
如何與現有記憶互動：

- **`MERGE`**：（預設）將新中繼資料與現有中繼資料合併。如果某個鍵
  已存在，新值會覆寫舊值。

- **`OVERWRITE`**：以新
  中繼資料取代已更新記憶的中繼資料。

- **`REQUIRE_EXACT_MATCH`**：將整合限制於中繼資料與
  請求完全相同的記憶。如果某則記憶沒有相同的
  中繼資料，它就不符合整合資格，也不會被更新。

### 為主題子集產生記憶

依預設，記憶產生會為您在設定 Memory Bank 執行個體時[設定的所有記憶主題](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/setup#configure-memory-topics)
擷取資料。
對於特定的 `GenerateMemories` 請求，您可以將擷取限制於
已設定主題的子集。如要設定允許的主題，請使用 `allowed_topics` 欄位。

### 字典

```python
client.memory_banks.memories.generate(
    ...,
    config={
        "allowed_topics": [
            {"managed_memory_topic": "USER_PERSONAL_INFO"},
            {"custom_memory_topic_label": "business_feedback"}
        ]
    },
)
```

### 以類別為基礎

```python
from agentplatform import types

client.memory_banks.memories.generate(
    ...,
    config=types.GenerateMemoriesConfig(
        allowed_topics=[
            types.MemoryTopicId(
                managed_memory_topic=types.ManagedTopicEnum.USER_PERSONAL_INFO
            ),
            types.MemoryTopicId(
                custom_memory_topic_label="business_feedback"
            )
        ]
    )
)
```

## 觸發記憶產生

您可以使用下列任一方法觸發記憶產生：

- **`GenerateMemories`**：將資料擷取至 Memory Bank 並立即觸發記憶產生。當您想在特定時間點產生記憶時，這個方法很有用，例如在工作階段結束時，或在工作階段內定期產生。
- **`IngestEvents`**：持續將資料擷取至 Memory Bank，並讓 Memory Bank 在符合您的觸發條件時處理。當您有持續的事件串流，並希望 Memory Bank 自動處理緩衝，依資料量或時間觸發記憶產生時，這個方法很有用。如需詳細資訊，請參閱[擷取
  事件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/ingest-events)。

記憶產生會從來源對話中擷取關鍵脈絡，並將其與
範圍相同的現有記憶結合。例如，您可以使用 `{"user_id": "123",
"session_id": "456"}` 這類範圍來建立工作階段層級的記憶。範圍相同的記憶可以一起整合與
[擷取](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/fetch-memories.md.txt#similarity-search)。

`GenerateMemories` 是[長時間執行的作業](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/generate-memories.md.txt#background-memory-generation)。
作業完成後，`GenerateMemoriesOperation` 會包含
產生的記憶清單（如果有產生任何記憶）：

```python
GenerateMemoriesOperation(
  name="projects/.../locations/.../reasoningEngines/.../operations/...",
  done=True,
  response=GenerateMemoriesResponse(
    generatedMemories=[
      GenerateMemoriesResponseGeneratedMemory(
        memory=Memory(
          "name": "projects/.../locations/.../reasoningEngines/.../memories/..."
        ),
        action="CREATED",
      ),
      GenerateMemoriesResponseGeneratedMemory(
        memory=Memory(
          "name": "projects/.../locations/.../reasoningEngines/.../memories/..."
        ),
        action="UPDATED",
      ),
      GenerateMemoriesResponseGeneratedMemory(
        memory=Memory(
          "name": "projects/.../locations/.../reasoningEngines/.../memories/..."
        ),
        action="DELETED",
      ),
    ]
  )
)
```

每則產生的記憶都包含對該記憶執行的 `action`：

- `CREATED`：表示新增了一則記憶，代表既有記憶未涵蓋的
  新概念。

- `UPDATED`：表示更新了現有記憶；當
  該記憶涵蓋與新擷取資訊相似的概念時會發生這種情況。
  記憶的事實可能會以新資訊更新，也可能維持不變。

- `DELETED`：表示刪除了現有記憶，因為其
  資訊與從
  對話中擷取的新資訊矛盾。

> [!NOTE]
> **注意：** 如果 Memory Bank 在使用者與代理程式的對話中找不到有意義的資訊，就不會產生任何記憶。如果您預期會產生記憶卻沒有，請參閱[疑難排解
> 指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/memory-bank#no-memories-generated)。

對於 `CREATED` 或 `UPDATED` 的記憶，您可以使用 `GetMemories` [擷取
記憶的完整內容](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/fetch-memories#get-memory)。
擷取 `DELETED` 記憶會導致 404 錯誤。

### 在背景產生記憶

`GenerateMemories` 是[長時間執行的
作業](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/long-running-operations)。依預設，
`client.memory_banks.memories.generate` 是阻斷式函式，會輪詢
作業直到作業完成。以阻斷式作業執行記憶產生，
在您想手動檢視產生的
記憶，或通知最終使用者產生了哪些記憶時很有幫助。

然而，對於正式環境的代理程式，您通常會希望在
背景以非同步程序執行記憶產生。在大多數情況下，用戶端
不需要將輸出用於目前的執行，因此沒有必要為了等待回應而增加
額外延遲。如果您想讓記憶產生在
背景執行，請將 `wait_for_completion` 設為 `False`：

```python
client.memory_banks.memories.generate(
    ...,
    config={
        "wait_for_completion": False
    }
)
```

除了非同步呼叫 `GenerateMemories` 之外，您也可以使用
[`IngestEvents`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/ingest-events.md.txt)，
它將事件擷取與記憶產生解耦，並依預設在背景處理事件。

## 資料來源

提供記憶產生來源資料的方式有多種：

- [直接在載荷中提供事件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/generate-memories.md.txt#direct-contents-source)。

- [使用 Agent Platform Sessions 提供事件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/generate-memories.md.txt#sessions-source)。

- [提供預先擷取的事實](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/generate-memories.md.txt#consolidate-pre-extracted-memories)，
  將其與範圍相同的現有記憶整合。

當您直接在載荷中提供事件或使用 Sessions 時，資訊會從
對話中擷取，並與現有記憶整合。如果您只想
從這些資料來源擷取資訊，可以停用整合：

```python
client.memory_banks.memories.generate(
    ...
    config={
        "disable_consolidation": True
    }
)
```

### 使用載荷中的事件做為資料來源

當您想使用直接在載荷中提供的事件產生記憶時，請使用 `direct_contents_source`。系統會從這些
事件中擷取有意義的資訊，並與範圍相同的現有資訊整合。如果您使用的不是 Agent Platform Sessions 的其他工作階段儲存方式，可以採用這個
方法。

### 字典

事件應包含
[`Content`](https://docs.cloud.google.com/python/docs/reference/vertexai/latest/summary_class.md.txt#content)
字典。

```python
events =  [
  {
    "content": {
      "role": "user",
      "parts": [
        {"text": "I work with LLM agents!"}
      ]
    }
  }
]

client.memory_banks.memories.generate(
    name=memory_bank.name,
    direct_contents_source={
      "events": EVENTS
    },
    # For example, `scope={"user_id": "123"}`.
    scope=SCOPE,
    config={
        "wait_for_completion": True
    }
)
```

請替換下列項目：

- `SCOPE`：代表所產生記憶範圍的字典。例如 `{"session_id": "MY_SESSION"}`。只有範圍相同的記憶才會被納入整合考量。

### 以類別為基礎

事件應包含
[`Content`](https://docs.cloud.google.com/python/docs/reference/vertexai/latest/summary_class.md.txt#content)
物件。

```python
from google import genai
from agentplatform import types

events = [
  types.GenerateMemoriesRequestDirectContentsSourceEvent(
    content=genai.types.Content(
      role="user",
      parts=[
        genai.types.Part.from_text(text="I work with LLM agents!")
      ]
    )
  )
]

client.memory_banks.memories.generate(
    name=memory_bank.name,
    direct_contents_source={
      "events": events
    },
    # For example, `scope={"user_id": "123"}`.
    scope=SCOPE,
    config={
        "wait_for_completion": True
    }
)
```

請替換下列項目：

- `SCOPE`：代表所產生記憶範圍的字典。例如 `{"session_id": "MY_SESSION"}`。只有範圍相同的記憶才會被納入整合考量。

### 使用 Agent Platform Sessions 做為資料來源

使用 Sessions 時，Memory Bank 會將工作階段事件做為
記憶產生的來源對話。

為了界定所產生記憶的範圍，Memory Bank 依預設會從工作階段擷取並使用
使用者 ID。例如，如果[工作階段的
`user_id`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sessions)
是 "123"，記憶的範圍會儲存為 `{"user_id": "123"}`。您也可以直接提供 `scope`，這會覆寫以
工作階段的 `user_id` 做為範圍的做法。

### 字典

```python
client.memory_banks.memories.generate(
  name=memory_bank.name,
  vertex_session_source={
      # For example, projects/.../locations/.../reasoningEngines/.../sessions/...
      "session": "SESSION_NAME"
  },
  # Optional when using Sessions. Defaults to {"user_id": session.user_id}.
  scope=SCOPE,
  config={
      "wait_for_completion": True
  }
)
```

請替換下列項目：

- `SESSION_NAME`：完整的[工作階段
  名稱](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sessions#Session)。

- (選用) `SCOPE`：代表所產生
  記憶範圍的字典。例如 `{"session_id": "MY_SESSION"}`。只有
  範圍相同的記憶才會被納入整合考量。如果未提供，
  則使用 `{"user_id": session.user_id}`。

### 以類別為基礎

```python
from agentplatform import types

client.memory_banks.memories.generate(
  name=memory_bank.name,
  vertex_session_source=types.GenerateMemoriesRequestVertexSessionSource(
      # For example, projects/.../locations/.../reasoningEngines/.../sessions/...
      session="SESSION_NAME"
  ),
  # Optional when using Sessions. Defaults to {"user_id": session.user_id}.
  scope=SCOPE,
  config={
      "wait_for_completion": True
  }
)
```

您可以選擇性地提供時間範圍，指出應納入 Session 中的哪些事件。如果未提供，Session 中的所有事件都會被納入。

### 字典

```python
import datetime

client.memory_banks.memories.generate(
  name=memory_bank.name,
  vertex_session_source={
      "session": "SESSION_NAME",
      # Extract memories from the last hour of events.
      "start_time": datetime.datetime.now(tz=datetime.timezone.utc) - datetime.timedelta(seconds=24 * 60),
      "end_time": datetime.datetime.now(tz=datetime.timezone.utc)
  },
  scope=SCOPE
)
```

### 以類別為基礎

```python
import datetime

from agentplatform import types

client.memory_banks.memories.generate(
  name=memory_bank.name,
  vertex_session_source=types.GenerateMemoriesRequestVertexSessionSource(
      session="SESSION_NAME",
      # Extract memories from the last hour of events.
      start_time=datetime.datetime.now(tz=datetime.timezone.utc) - datetime.timedelta(seconds=24 * 60),
      end_time=datetime.datetime.now(tz=datetime.timezone.utc)
  ),
  scope=SCOPE
)
```

### 整合預先擷取的記憶

除了使用 Memory Bank 的自動擷取
程序之外，您也可以直接提供預先擷取的記憶。直接來源記憶
會與範圍相同的現有記憶整合。當您希望由您的代理程式或人工參與流程負責
擷取記憶，但仍想利用
Memory Bank 的整合功能，確保沒有重複或
矛盾的記憶時，這個方法很有用。

```python
client.memory_banks.memories.generate(
    name=memory_bank.name,
    direct_memories_source={"direct_memories": [{"fact": "FACT"}]},
    scope=SCOPE
)
```

請替換下列項目：

- `FACT`：應與現有
  記憶整合的預先擷取事實。您可以在如下的清單中提供最多 5 項預先擷取的事實：

  ```python
  {"direct_memories": [{"fact": "fact 1"}, {"fact": "fact 2"}]}
  ```
- `SCOPE`：代表所產生記憶的範圍的字典。例如
  `{"session_id": "MY_SESSION"}`。只有範圍相同的記憶才會
  被納入整合考量。

## 使用多模態輸入

> [!NOTE]
> 如要查看使用多模態輸入產生記憶的範例，
> 請在下列任一環境中執行「Building a Multimodal Trip Planner with ADK on 」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)在 Colab 中開啟](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/agents/agent_engine/memory_bank/tutorial_get_started_with_multimodal_agents_with_memory_bank.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)在 Colab Enterprise 中開啟](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fagents%2Fagent_engine%2Fmemory_bank%2Ftutorial_get_started_with_multimodal_agents_with_memory_bank.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)在
> Agent Platform Workbench 中開啟](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/generative-ai/main/agents/agent_engine/memory_bank/tutorial_get_started_with_multimodal_agents_with_memory_bank.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)在 GitHub 上查看](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/agents/agent_engine/memory_bank/tutorial_get_started_with_multimodal_agents_with_memory_bank.ipynb)

您可以從多模態輸入擷取記憶。不過，記憶只會
從來源內容中的文字、行內檔案與檔案資料擷取。所有
其他內容，包括函式呼叫與回應，在
產生記憶時都會被忽略。

記憶可以從使用者提供的
[圖片](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/image-understanding.md.txt)、
[影片](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/video-understanding.md.txt)與
[音訊](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/audio-understanding.md.txt)中擷取。如果多模態輸入提供的脈絡經
Memory Bank 判斷對未來互動有意義，則可能會
建立包含從輸入中擷取資訊的文字記憶。
例如，如果使用者提供一張黃金獵犬的圖片，並附上文字
「This is my dog」，Memory Bank 會產生類似「My
dog is a golden retriever」的記憶。

例如，您可以在載荷中提供圖片與圖片的脈絡：

### 字典

```python
with open(file_name, "rb") as f:
    inline_data = f.read()

events =  [
  {
    "content": {
      "role": "user",
      "parts": [
        {"text": "This is my dog"},
        {
          "inline_data": {
            "mime_type": "image/jpeg",
            "data": inline_data
          }
        },
        {
          "file_data": {
            "file_uri": "gs://cloud-samples-data/generative-ai/image/dog.jpg",
            "mime_type": "image/jpeg"
          }
        },
      ]
    }
  }
]
```

### 以類別為基礎

```python
from google import genai
from agentplatform import types

with open(file_name, "rb") as f:
    inline_data = f.read()

events = [
  types.GenerateMemoriesRequestDirectContentsSourceEvent(
    content=genai.types.Content(
      role="user",
      parts=[
        genai.types.Part.from_text(text="This is my dog"),
        genai.types.Part.from_bytes(
          data=inline_data,
          mime_type="image/jpeg",
        ),
        genai.types.Part.from_uri(
          file_uri="gs://cloud-samples-data/generative-ai/image/dog.jpg",
          mime_type="image/jpeg",
        )
      ]
    )
  )
]
```

## 後續步驟

指南

### [擷取記憶](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/fetch-memories.md.txt)


瞭解如何擷取產生的與上傳的記憶。

指南

### [設定 Memory Bank](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/setup.md.txt)


瞭解如何設定 Memory Bank。

指南

### [檢視記憶修訂版本](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/revisions.md.txt)


瞭解如何檢視記憶修訂版本。
