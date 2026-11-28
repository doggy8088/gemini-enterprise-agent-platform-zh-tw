---
title: "記憶設定檔"
original_title: "Profiles"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/profiles"
lastmod: "2026-11-20T00:25:16+00:00"
---

您可以使用 Memory Bank 產生結構化設定檔，這是一種具有靜態架構 (schema) 的資料結構，由 LLM 填入並更新。透過定義固定的架構，您能確保代理程式可以立即以低延遲存取不斷演進的資訊，不必在工作階段期間執行昂貴的搜尋作業。

若要完成本指南示範的步驟，您必須先依照[設定 Memory Bank](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/setup)的步驟操作。

## 總覽

搭配代理程式使用結構化設定檔，能確保擷取出的資訊（例如使用者的技術堆疊或偏好）可快速、精簡且以一致的格式取得。舉例來說，您可以擷取包含如下內容的設定檔：

```python
MemoryProfile(
    profile={
        "technical_stacks": "ADK, Python",
        "preferred_language": "Python",
        "tone_preference": "Succinct"
    },
    schema_id="user-profile"
)
```

結構化設定檔針對低延遲擷取進行了最佳化，因為彙整資訊的繁重工作是在產生階段完成的。它們非常適合用來初始化代理程式與使用者之間的互動。

### 瞭解結構化記憶設定檔

結構化設定檔是透過與自然語言記憶相同的方法（[`GenerateMemories` 與 `IngestEvents`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/generate-memories.md.txt#triggering-memory-generation)）產生的。只要您定義了[架構](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/profiles.md.txt#schema)，Memory Bank 就會自動嘗試使用提供的資料來源，產生符合您架構的設定檔。

使用結構化設定檔時，Memory Bank 會在記憶產生期間執行下列作業：

- **擷取**：從資料來源中擷取符合架構的資訊與脈絡。只有符合架構的資訊會被擷取。您可以使用[記憶修訂版本](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/revisions.md.txt)檢查擷取了哪些資訊與脈絡。
- **整合**：更新（若有必要）設定檔中的既有欄位。[LLM](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/setup.md.txt#generation-config) 會根據新擷取的資訊與脈絡，判斷如何更新既有內容。如果該欄位在設定檔中尚不存在，就會略過整合，直接以擷取的資訊更新該欄位。

設定檔會根據您將資料匯入 Memory Bank 時提供的 `scope`（例如 `{"user_id": "123"}`）進行隔離。對於每個架構與範圍，Memory Bank 都會維護單一設定檔作為真實來源。產生的設定檔由一或多個 `Memory` 執行個體組成。每個 `Memory` 執行個體代表設定檔中的單一欄位，您可以用它來檢查該欄位的中繼資料與修訂記錄，例如：

```python
Memory(
     create_time=datetime.datetime(...),
     memory_type=<MemoryType.STRUCTURED_PROFILE: 'STRUCTURED_PROFILE'>,
     name='projects/.../locations/.../reasoningEngines/.../memories/...',
     scope={
       'user_id': '123'
     },
     structured_content=MemoryStructuredContent(
       data={
         'language_preference': 'Java'
       },
       schema_id='user-profile'
     ),
     update_time=datetime.datetime(...),
     expire_time=datetime.datetime(...),
     metadata={...}
)
```

## 架構定義

Memory Bank 產生的設定檔，會符合在您的 [Memory Bank 執行個體](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/setup#create-update)上定義的架構。您可以定義多個獨立的設定檔架構；每個架構都必須有唯一的 ID。請注意，新增或更新架構並不會從先前的記憶回填設定檔。

### Console

若要在 Google Cloud 主控台中，為獨立的 Memory Bank 執行個體新增或編輯設定檔架構（儲存變更需要 `aiplatform.reasoningEngines.update`）：

1. 在 Google Cloud 主控台中，前往 Agent Platform 的 **Memory Bank** 頁面，並點按您的 Memory Bank 執行個體。

   [前往 Memory Bank](https://console.cloud.google.com/agent-platform/memory-bank)
2. 點按動作列中的 **Schemas**（或 **Configuration** 分頁中 **Generation** 區段內的 **Schemas**）。

3. 點按 **Add schema**，以唯一 ID 建立架構；或點按既有架構卡片的標頭將其展開。

4. 使用 **Simple** 或 **JSON** 檢視定義或編輯架構欄位，然後點按 **Save**。

### Agent Platform SDK

您可以使用 `pydantic` 模型，定義希望 Memory Bank 擷取並維護的欄位。例如：

```python
from pydantic import BaseModel, Field
from typing import Literal

class UserProfile(BaseModel):
    name: str = Field(
      description="Name of the user.")
    technical_stack: str = Field(
      description="Comma-separated list tools or languages used by the user.")
    primary_goal: str = Field(
      description="The main objective the user is pursuing.")
    expertise_level: str = Field(
      description="Current skill level (e.g., Junior, Senior).")
    job_status: Literal['unemployed', 'part_time', 'full_time', 'student'] = Field(
      description="The job status of the individual")
```

在建立或更新 Memory Bank 執行個體時，將架構上傳至 Memory Bank：

```python
schema_config = {
  "id": "user-profile",
  "memory_schema": UserProfile.model_json_schema()
}

memory_bank = client.memory_banks.create(
    managed_semantic_memory_config={
        "structured_memory_configs": [
            {
                "schema_configs": [schema_config]
            }
        ]
    }
)
```

根據預設，Memory Bank 會擷取自然語言記憶。如果您只希望 Memory Bank 產生設定檔，可以關閉自然語言記憶產生：

```python
memory_bank = client.memory_banks.create(
    managed_semantic_memory_config={
        "structured_memory_configs": [
            {
                "schema_configs": [schema_config]
            }
        ],
        # Optional: Turn off natural language memories.
        "unstructured_memory_configs": [
            {"disable_natural_language_memories": True}
        ]
    }
)
```

## 設定檔產生

您可以透過向 `GenerateMemories` 或 `IngestEvents` 方法提供對話歷史記錄（事件），來[觸發](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/generate-memories.md.txt#triggering-memory-generation)結構化記憶的產生。與自然語言記憶相同，Memory Bank 會使用 LLM 從資料來源中擷取有意義的資訊，並將其與既有記憶整合。

**範例**

下列範例使用[先前定義的架構](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/profiles.md.txt#schema)，逐步說明記憶設定檔的產生過程。

在第一組傳送至 Memory Bank、範圍為 `{"user_id": "123"}` 的事件中，使用者表示他們使用 ADK 代理程式：

```python
client.memory_banks.memories.generate(
  name=memory_bank.name,
  scope={"user_id": "123"},
  direct_contents_source={
    "events": [
      {"content": {
        "parts": [{
          "text": "Can you help me build an ADK agent that organizes my daily tasks?"}]}}]
  }
)
```

Memory Bank 為架構中的 `technical_stack` 欄位擷取出 "ADK"。其他欄位未被填入，因為匯入的事件不包含與架構其餘部分相關的資訊。由於這是此範圍的第一次互動，因此會略過整合，設定檔會以此初始值初始化。

```python
result = client.memory_banks.memories.retrieve_profiles(
    name=memory_bank.name,
    scope={"user_id": "123"},
)

"""
Returns:

RetrieveProfilesResponse(
  profiles={
    'user-profile': MemoryProfile(
      profile={
        'technical_stack': 'ADK'
      },
      schema_id='user-profile'
    )
  }
)
"""
```

在下一組傳送至 Memory Bank 的事件中，使用者表示他們是學生，且主要以 Python 撰寫程式：

```python
client.memory_banks.memories.generate(
  name=memory_bank.name,
  scope={"user_id": "123"},
  direct_contents_source={
    "events": [
      {"content": {
        "parts": [
          {"text": "Do you have any career recommendations for students that specialize in Python?"}]}}]
  }
)
```

Memory Bank 從互動中同時擷取出 "Python" 與 "student" 身分。`technical_stack` 片段經過整合，將 "Python" 附加到既有的 "ADK" 項目之後。系統以 "student" 列舉值填入先前空白的 `job_status` 欄位，並略過整合步驟。

```python
result = client.memory_banks.memories.retrieve_profiles(
    name=memory_bank.name,
    scope=scope
)

"""
Returns:

RetrieveProfilesResponse(
  profiles={
    'user-profile': MemoryProfile(
      profile={
        'technical_stack': 'ADK, Python',
        'job_status': 'student'
      },
      schema_id='user-profile'
    )
  }
)
"""
```

## 設定檔擷取

產生後，您可以使用 `RetrieveProfiles` 方法，擷取特定範圍的整合後設定檔。這會傳回對應至您架構的最新資料。

```python
result = client.memory_banks.memories.retrieve_profiles(
  name=memory_bank.name,
  scope={"user_id": "123"},
)

# Accessing the data
for profile in result.profiles.values():
  print(profile)
  # Output: {'technical_stack': 'ADK, Python', 'job_status': 'student', ...}
```

## 設定檔檢查

在底層，設定檔由類型為 `STRUCTURED_PROFILE` 的個別記憶組成。您架構中的每個欄位，在每個範圍下都對應至單一記憶，提供細緻的可觀測性。

雖然 [`RetrieveProfiles`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/profiles.md.txt#retrieve-profiles) 是生產環境擷取設定檔的主要方法，您仍可以在 Google Cloud 主控台或使用 Agent Platform SDK 檢查個別記憶，以稽核設定檔的演進：

- **欄位層級中繼資料**：檢視並更新設定檔中個別欄位的特定存留時間 (TTL) 與 `Memory.metadata`。
- **修訂記錄**：追溯欄位的沿革，查看歷史值，以及觸發每次變更的特定對話脈絡。

### Console

1. 在 Google Cloud 主控台中，在 **Memory Bank** 頁面開啟您的獨立執行個體，或在 **Deployments** 頁面開啟您已部署的代理程式，然後選取 **Memories** 分頁。

   [前往 Memory Bank](https://console.cloud.google.com/agent-platform/memory-bank)
2. 選取 **Structured**，然後為目標範圍的所有鍵選擇值（或在 **Unstructured** 中套用範圍篩選器並點按 **Search structured memories**）。符合的設定檔列會顯示 **Schema**、**Type**、**Content**、**Created** 與 **Updated**。

3. 點按設定檔列上的 **View**，開啟 **Memory details** 面板，其中會顯示範圍標籤、指向架構的連結、個別的 **Memory facts**（每個事實都有 **View revisions**），以及整合後的設定檔 JSON。

### Agent Platform SDK

使用 `RetrieveMemories` 擷取包含使用者設定檔片段的記憶。根據預設，`RetrieveMemories` 只擷取自然語言記憶，因此請明確要求 `STRUCTURED_PROFILE` 記憶：

```python
client.memory_banks.memories.retrieve(
  name="...",
  scope={"user_id": "123"},
  config={
    "memory_types": ["STRUCTURED_PROFILE"]
  }
)

"""
Returns:

[RetrieveMemoriesResponseRetrievedMemory(
   memory=Memory(
     create_time=datetime.datetime(...),
     memory_type=<MemoryType.STRUCTURED_PROFILE: 'STRUCTURED_PROFILE'>,
     name='projects/.../locations/.../reasoningEngines/.../memories/...',
     scope={
       'user_id': '123'
     },
     structured_content=MemoryStructuredContent(
       data={
         'technical_stack': 'ADK, Python'
       },
       schema_id='user'
     ),
     update_time=datetime.datetime(...)
   )
 )]
"""
```

接著，擷取結構化設定檔片段的修訂記錄，以檢查設定檔欄位如何隨時間變化，以及每次變更前後的脈絡：

```python
for retrieved_memory in list(results):
    list(client.memory_banks.memories.revisions.list(
        name=retrieved_memory.memory.name
    ))

"""
Returns:

[MemoryRevision(
   create_time=datetime.datetime(...),
   expire_time=datetime.datetime(...),
   extracted_memories=[
     IntermediateExtractedMemory(
       context='The user indicated that they have expertise in Python when asking about career options.',
       structured_data={
         'technical_stack': 'Python'
       }
     ),
   ],
   name='projects/.../locations/.../reasoningEngines/.../memories/.../revisions/...',
   structured_data={
     'technical_stack': 'ADK, Python'
   }
 ),
 MemoryRevision(
   create_time=datetime.datetime(...),
   expire_time=datetime.datetime(...),
   extracted_memories=[
     IntermediateExtractedMemory(
       context='The user indicated that they need help building an ADK agent',
       structured_data={
         'technical_stack': 'ADK'
       }
     ),
   ],
   name='projects/.../locations/.../reasoningEngines/.../memories/.../revisions/...',
   structured_data={
     'technical_stack': 'ADK'
   }
 )]
"""
```
