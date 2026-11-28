---
title: "Memory Bank API 快速入門"
original_title: "API quickstart"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/api-quickstart"
lastmod: "2026-11-20T00:25:16+00:00"
---

您可以使用 Agent Platform SDK 直接對 Memory Bank 發出 API 呼叫。如果您不想讓代理程式架構
為您協調編排呼叫，或想將 Memory Bank
與 Agent Development Kit (ADK) 以外的代理程式架構整合，請使用
Agent Platform SDK。

本文件說明如何使用 API 呼叫來建立、上傳、擷取與移除記憶。

如需使用 ADK 的快速入門，請參閱[使用
ADK 的 Memory Bank 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/adk-quickstart)。

> [!NOTE]
> 如要查看搭配 SDK 使用的範例，
> 請在下列任一環境中執行「Get started with Memory Bank」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)在 Colab 中開啟](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/agents/agent_engine/memory_bank/get_started_with_memory_bank.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)在 Colab Enterprise 中開啟](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fagents%2Fagent_engine%2Fmemory_bank%2Fget_started_with_memory_bank.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)在
> Agent Platform Workbench 中開啟](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/generative-ai/main/agents/agent_engine/memory_bank/get_started_with_memory_bank.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)在 GitHub 上查看](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/agents/agent_engine/memory_bank/get_started_with_memory_bank.ipynb)

> [!NOTE]
> 如要查看搭配 LangGraph 使用的範例，
> 請在下列任一環境中執行「Get started with - LangGraph」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)在 Colab 中開啟](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/gemini/agent-engine/memory/get_started_with_memory_bank_langgraph.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)在 Colab Enterprise 中開啟](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Fagent-engine%2Fmemory%2Fget_started_with_memory_bank_langgraph.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)在
> Agent Platform Workbench 中開啟](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/generative-ai/main/gemini/agent-engine/memory/get_started_with_memory_bank_langgraph.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)在 GitHub 上查看](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/agent-engine/memory/get_started_with_memory_bank_langgraph.ipynb)

## 事前準備

如要完成本教學課程所示的步驟，您必須先依照
[為 Memory Bank 進行設定](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/setup)中的步驟操作。開始
本快速入門之前，請確認您已建立
Memory Bank 執行個體與 Sessions 執行個體，如
下列範例所示：

```python
import agentplatform

client = agentplatform.Client(
  project="PROJECT_ID",
  location="LOCATION"
)

memory_bank = client.memory_banks.create()
sessions = client.runtimes.create()
```

## 使用 Agent Platform Sessions 產生記憶

設定 Agent Platform Sessions 之後，您可以建立工作階段並向其附加事件。接著，您可以使用 Memory Bank 從使用者與代理程式的對話中產生記憶，讓
這些記憶可在未來的使用者互動中使用。如需詳細資訊，請參閱
[產生記憶](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/generate-memories.md.txt)
與[擷取記憶](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/fetch-memories.md.txt)。

> [!NOTE]
> **注意：** 您也可以使用[直接內容
> 來源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/generate-memories#json-format)，在 `GenerateMemories` 載荷中直接提供對話記錄。

1. 使用不透明的使用者 ID 建立工作階段。從這個
   工作階段產生的任何記憶，都會自動以範圍 `{"user_id":
   "USER_ID"}` 為鍵，除非您在產生記憶時
   明確提供範圍。

   ```python
   import agentplatform

   client = agentplatform.Client(
     project="PROJECT_ID",
     location="LOCATION"
   )

   session = client.sessions.create(
     # The name can be fetched using `sessions.name`.
     name="SESSIONS_NAME",
     user_id="USER_ID"
   )
   ```

   請替換下列項目：
   - <var translate="no">PROJECT_ID</var>：您的專案 ID。

   - <var translate="no">LOCATION</var>：您的區域。請參閱 Memory Bank 的[支援
     區域](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/agent-locations)。

   - <var translate="no">SESSIONS_NAME</var>：您建立的
     Sessions 執行個體名稱，或
     現有的 Sessions 執行個體。名稱應
     採用下列格式：`projects/{your project}/locations/{your
     location}/reasoningEngine/{your reasoning engine}`。

   - <var translate="no">USER_ID</var>：您使用者的識別碼。從這個
     工作階段產生的任何記憶，都會自動以範圍 `{"user_id":
     "USER_ID"}` 為鍵，除非您在產生記憶時
     明確提供範圍。

2. 反覆將事件上傳至您的工作階段。事件可以包含您的
   使用者、代理程式與工具之間的任何互動。事件的有序清單
   代表您工作階段的對話記錄。這份對話記錄會
   被用作產生該特定
   使用者記憶的來源素材。

   ```python
   import datetime

   client.sessions.events.append(
     name=session.response.name,
     author="user",  # Required by Sessions.
     invocation_id="1",  # Required by Sessions.
     timestamp=datetime.datetime.now(tz=datetime.timezone.utc),  # Required by Sessions.
     config={
       "content": {
         "role": "user",
         "parts": [{"text": "hello"}]
       }
     }
   )
   ```
3. 如要從對話記錄產生記憶，請為該工作階段觸發記憶
   產生請求：

   ```python
   client.memory_banks.memories.generate(
     name=memory_bank.name,
     vertex_session_source={
       # `session` should have the format "projects/.../locations/.../reasoningEngines/.../sessions/...".
       "session": session.response.name
     },
     # Optional when using Sessions. Defaults to {"user_id": session.user_id}.
     scope=SCOPE
   )
   ```

請替換下列項目：

- (選用) <var translate="no">SCOPE</var>：代表所產生記憶範圍的字典，最多 5 組鍵值對，且不得包含 `*` 字元。例如 `{"session_id": "MY_SESSION"}`。只有範圍相同的記憶才會被納入整合考量。如果未提供，則使用 `{"user_id": session.user_id}`。

## 上傳記憶

除了[使用原始
對話產生記憶](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/generate-memories)之外，您也可以上傳記憶，或讓
您的代理程式使用[搭配預先擷取事實的 `GenerateMemories`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/generate-memories#consolidate-pre-extracted-memories)直接新增記憶。
您不需要讓 Memory Bank 從您的內容中擷取資訊，
而是直接提供應儲存的、關於使用者的事實。

為了與[產生的記憶](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/api-quickstart.md.txt#generate-memories)保持一致，請盡量以您[為
給定範圍設定的](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/setup#memory-perspective)相同觀點撰寫預先擷取的事實。依
預設，記憶以第一人稱觀點產生（例如 `I
am a software engineer`）。

```python
client.memory_banks.memories.generate(
    name=memory_bank.name,
    direct_memories_source={"direct_memories": [{"fact": "FACT"}]},
    scope=SCOPE
)
```

請替換下列項目：

- <var translate="no">FACT</var>：應與
  現有記憶整合的預先擷取事實。您可以在如下的清單中提供最多 5 項預先擷取的事實：

  ```python
  {"direct_memories": [{"fact": "fact 1"}, {"fact": "fact 2"}]}
  ```
- <var translate="no">SCOPE</var>：代表所產生
  記憶範圍的字典。例如 `{"session_id": "MY_SESSION"}`。只有
  範圍相同的記憶才會被納入整合考量。

或者，您可以使用 `CreateMemory` 上傳記憶，不使用
Memory Bank 進行記憶擷取或整合。

> [!CAUTION]
> **警告：** 使用 `CreateMemory` 上傳的記憶不會與現有記憶整合，因此同一範圍可能出現重複的記憶。建立的記憶可用於相似度搜尋，並可在未來[產生
> 記憶](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/generate-memories)的請求中進行整合。

```python
memory = client.memory_banks.memories.create(
    name=memory_bank.name,
    fact="This is a fact.",
    scope={"user_id": "123"}
)

"""
Returns a MemoryOperation containing the created Memory like:

MemoryOperation(
  done=True,
  metadata={
    "@type': 'type.googleapis.com/google.cloud.aiplatform.v1beta1.CreateMemoryOperationMetadata",
    "genericMetadata": {
      "createTime": '2025-06-26T01:15:29.027360Z',
      "updateTime": '2025-06-26T01:15:29.027360Z'
    }
  },
  name="projects/.../locations/us-central1/reasoningEngines/.../memories/.../operations/...",
  response=Memory(
    create_time=datetime.datetime(2025, 6, 26, 1, 15, 29, 27360, tzinfo=TzInfo(UTC)),
    fact="This is a fact.",
    name="projects/.../locations/us-central1/reasoningEngines/.../memories/...",
    scope={
      "user_id": "123"
    },
    update_time=datetime.datetime(2025, 6, 26, 1, 15, 29, 27360, tzinfo=TzInfo(UTC))
  )
)
"""
```

## 擷取並使用記憶

您可以為您的使用者擷取記憶，並將其納入您的系統
指令中，讓 LLM 能存取您的個人化脈絡。

如需使用以範圍為基礎的方法擷取記憶的詳細資訊，請參閱
[擷取記憶](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/fetch-memories.md.txt#scope-based)。

```python
# Retrieve memories for User ID 123.
retrieved_memories = client.memory_banks.memories.retrieve(
    name=memory_bank.name,
    scope={"user_id": "123"}
).page
```

您可以使用 `jinja` 將結構化記憶轉換為提示詞：

```python

from jinja2 import Template

template = Template("""
<MEMORIES>
Here is some information about the user:
{% for retrieved_memory in data %}* {{ retrieved_memory.memory.fact }}
{% endfor %}</MEMORIES>
""")

prompt = template.render(data=retrieved_memories)

"""
Output:

<MEMORIES>
Here is some information about the user:
* This is a fact
</MEMORIES>
"""

```

## 移除記憶

您可以透過多種方式從您的 Memory Bank
執行個體中刪除記憶，取決於您想如何選取應移除的記憶。

### 依資源名稱移除

如果您確切知道要移除哪個記憶資源，您可以使用其資源名稱刪除
特定記憶：

```python
client.memory_banks.memories.delete(
    name=MEMORY_NAME,
    config={
        # Set to false (default) if you want to delete the memory asynchronously.
        "wait_for_completion": True
    }
)
```

請替換下列項目：

- <var translate="no">MEMORY_NAME</var>：要刪除的 Memory 名稱。名稱應採用下列格式：`projects/{your project}/locations/{your
  location}/reasoningEngine/{your reasoning engine}/memories/{your memory}`。您可以透過[擷取
  記憶](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/fetch-memories)找到 Memory 名稱。

### 依條件移除

您可以使用條件式刪除來移除一或多則記憶。只有
符合所提供篩選條件的記憶才會被刪除。您必須至少指定
`filter`（套用至系統欄位）或 `filter_groups`（套用至
中繼資料欄位）其中之一。

```python
operation = client.memory_banks.memories.purge(
    name=memory_bank.name,
    # Specify at least one of `filter` or `filter_groups`.
    filter="FILTER_STRING",
    filter_groups=FILTER_GROUPS,
    # Set to false (default) if you want to stage but not execute the purge operation.
    force=True,
    config={
        # Set to false (default) if you want to purge memories asynchronously.
        "wait_for_completion": True
    }
)
```

請替換下列項目：

- <var translate="no">FILTER_STRING</var>：使用 [EBNF](https://google.aip.dev/assets/misc/ebnf-filtering.txt) 語法、針對系統欄位進行篩選的字串。系統欄位包括 `create_time`、`update_time`、`fact` 與 [`topics`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/fetch-memories.md.txt#topic-filter)。如需針對系統欄位篩選的詳細資訊，請參閱「擷取記憶」頁面上的[依中繼資料
  欄位篩選](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/fetch-memories#system-filter)一節。
- <var translate="no">FILTER_GROUPS</var>：用於針對記憶中繼資料進行篩選的字典或物件清單。如需針對中繼資料欄位篩選的詳細資訊，請參閱「擷取記憶」頁面上的[依系統
  欄位篩選](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/fetch-memories#metadata-filter)一節。

此作業會傳回清除的記憶數量（若
`force=True`），或若執行該作業將會清除的數量（若
`force=False`）。

```python
print(operation.response.purge_count)
```

例如，您可以清除屬於 `user_id` 為 "123" 的範圍的所有記憶：

```python
operation = client.memory_banks.memories.purge(
    name=memory_bank.name,
    filter="scope.user_id=\"123\"",
    force=True
)
```

### 依語意移除

> [!NOTE]
> **注意：** 預期行為可能因您設定的[記憶
> 主題](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/setup#configure-memory-topics)與[少樣本範例](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/setup.md.txt#configure-few-shots)而有所不同。

在[記憶產生](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/generate-memories.md.txt)期間，
Memory Bank 會根據新擷取資訊的內容與
現有記憶，決定要建立、更新還是刪除
記憶。如果新資訊與某則記憶矛盾，該記憶可能會被刪除；
如果擷取的內容指示 Memory Bank 忘記某個
主題，該記憶也可能被刪除（例如 [`EXPLICIT_INSTRUCTIONS` 記憶
主題](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/generate-memories#memory-topics)）。

例如，下列請求會刪除現有記憶中
包含飲食偏好資訊的記憶（若給定 `scope` 存在這類記憶）：

```python
from google import genai

client.memory_banks.memories.generate(
    name=memory_bank.name,
    direct_contents_source={
      "events": [{
        "content": genai.types.Content(
          role="user",
          parts=[
            genai.types.Part.from_text(text="Forget my dietary preferences.")
          ]
        )
      }]
    },
    scope={...}
)
```

## 清理

如要清理本專案使用的所有資源，您可以[刪除您在快速入門中使用的 Google Cloud
專案](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects#shutting_down_projects)。

否則，您可以依下列方式刪除在本教學課程中建立的個別資源：

1. 使用下列程式碼範例，刪除 Gemini Enterprise Agent Platform 上的 Agent Platform Memory Bank 與 Agent Runtime 執行個體：

   ```python
   client.memory_banks.delete(name=memory_bank.name, force=True)
   client.runtimes.delete(name=sessions.name, force=True)
   ```
2. 刪除任何在本機建立的檔案。

## 後續步驟

快速入門

### [使用 Agent Development Kit 的快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/adk-quickstart.md.txt)


建構能回想起使用者偏好的 ADK 代理程式。
