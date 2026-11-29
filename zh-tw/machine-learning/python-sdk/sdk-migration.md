---
title: "SDK 遷移"
original_title: "SDK migration"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/python-sdk/sdk-migration"
lastmod: "2026-11-20T00:25:16+00:00"
---

`google-cloud-aiplatform` 套件同時包含 Agent Platform SDK for Python 與 Agent Platform Python 用戶端程式庫。本頁說明 `google-cloud-aiplatform` 套件中下列幾類變更：

> [!CAUTION]
> **注意：**請勿安裝 `google-cloud-aiplatform==2.0.0`。請改將 2.0.1 視為第 2 版的界線。如果您繼續使用 `google-cloud-aiplatform` 套件，請將版本固定為 `google-cloud-aiplatform < 2.0.0`，直到完成遷移至 2.0.1 版為止。

- **生成式 AI 模組移至 Google Gen AI SDK**：`vertexai` 套件中的下列生成式 AI 模組已淘汰，並遷移至 Google Gen AI SDK (`google-genai`)：

  - `vertexai.generative_models`
  - `vertexai.language_models`
  - `vertexai.vision_models`
  - `vertexai.caching`
  - `vertexai.tuning`

  如要瞭解如何將已淘汰的模組遷移至 Google Gen AI SDK，請參閱[將生成式 AI 模組移至 Google Gen AI SDK](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/python-sdk/sdk-migration.md.txt#moving-generative-ai-modules-to-the-google-gen-ai-sdk)。
- **Agent 介面重組：**已對 `google-cloud-aiplatform` 的 `agentplatform` 模組進行下列變更：

  - 重新命名
  - 提升至頂層
  - 移除全域初始設定式

  如要瞭解如何遷移至新的 SDK 結構，請參閱 [Agent Platform SDK 重組](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/python-sdk/sdk-migration.md.txt#agent-platform-sdk-restructure)。
- **`agentplatform` 解耦**：`google-cloud-agentplatform` 現在是獨立的輕量發行版本，也是 Agent 工作負載的建議安裝選項。如果您只建立 Agent，請安裝 `google-cloud-agentplatform`，其中不包含生成式 AI 模組。`agentplatform` 模組涵蓋常見的整合項目，例如 `[adk]`、`[a2a]`、`[agent_engines]`、`[langchain]`、`[ag2]`、`[llama_index]`、`[evaluation]`、`[bigquery]`、`[live]` 與 `[all]`。

### 不受影響的部分

傳統機器學習介面（資料集、訓練、模型、預測、追蹤、管道）仍受到完整支援，不受 2.0.1 版變更影響，且在 Google Gen AI SDK 中沒有對應項目。安裝 `google-cloud-aiplatform` 後，您仍可存取評估、Agent Runtime、提示與技能。`google-cloud-aiplatform` 與 `google-genai` 可以共存於同一個環境中，且 `google-genai` 現在是 `google-cloud-aiplatform` 的硬性相依性：

```python
import agentplatform

client = agentplatform.Client(project="my-project", location="global")
# client.evals                  client.prompts
# client.prompt_optimizer client.datasets           client.skills
```

`vertexai.batch_prediction` 並未淘汰，但 Google Gen AI SDK 中已有對應項目，且為建議使用的工具。

## 將生成式 AI 模組移至 Google Gen AI SDK

如果您使用 `google-cloud-aiplatform` 套件中的生成式 AI 模組，請依照下列建議遷移至 Google Gen AI SDK (`google-genai`)：

1. 將版本設為 `google-cloud-aiplatform < 2.0.0`，以免不相關的相依性升級在您不知情的情況下移除這些模組。

2. 在您的程式碼中搜尋已淘汰的模組：

   - `vertexai.generative_models`
   - `vertexai.language_models`
   - `vertexai.vision_models`
   - `vertexai.caching`
   - `vertexai.tuning`

   如果您匯入任何受影響的 Python 模組，會收到下列淘汰警告：

       UserWarning: This feature is deprecated as of June 24, 2025 and will be removed on
       June 24, 2026. For details, see
       https://cloud.google.com/vertex-ai/generative-ai/docs/deprecations/genai-vertexai-sdk.

   請使用 `-W error::UserWarning` 執行測試套件，找出您遺漏的匯入項目。
3. 將 `vertexai.init(...)` 替換為明確的 `genai.Client(enterprise=True, project=..., location=...)`。如果您同時使用傳統機器學習介面，請保留 `vertexai.init()`。

   ### 遷移前

   ```python
   # pip install google-cloud-aiplatform

   import vertexai
   from vertexai.generative_models import GenerativeModel

   vertexai.init(project="my-project", location="us-central1")

   # Model identity and config are bound at construction time.
   model = GenerativeModel("gemini-2.5-flash")
   ```

   ### 遷移後

   ```python
   # pip install google-genai

   from google import genai
   from google.genai import types

   client = genai.Client(
       enterprise=True,
       project="my-project",
       location="global",
   )
   ```

   或者透過環境進行設定：

   ```bash
   export GOOGLE_GENAI_USE_ENTERPRISE=true
   export GOOGLE_CLOUD_PROJECT=my-project
   export GOOGLE_CLOUD_LOCATION=global
   ```

   ```python
   from google import genai

   client = genai.Client()
   ```

   主要考量事項：
   - 全域狀態變成明確的用戶端物件。`vertexai.init()` 會設定整個程序；`genai.Client()` 是您四處傳遞的物件。使用 `genai.Client()` 時，您可以在同一個程序中使用兩個專案或區域。
   - 必須指定 `enterprise=True`。如果省略此參數，用戶端會以無訊息方式改為指向 Gemini Developer API，接著會因應用程式預設憑證而失敗，或要求提供 API 金鑰。
   - 模型名稱從建構時移至每次呼叫。不再有繫結一次的模型物件。`model=` 是每次 `client.models.*` 呼叫的必要關鍵字引數。
   - 驗證方式不變。應用程式預設憑證仍然適用，且在兩個 SDK 中，`credentials=` 都接受 `google.auth.credentials.Credentials`。
   - `vertexai.init()` 還會攜帶非生成式設定，例如 `staging_bucket`、`experiment`、`encryption_spec_key_name`、`service_account`、`network`。`genai.Client` 沒有這些設定的對應項目。
   - 較新的 `enterprise=True` 寫法自 `google-genai` 2.20.0 起受到支援，但較舊的 `vertexai=True` 寫法適用於每個版本，是較安全的選擇。
4. 檢查程式碼中行為無訊息改變之處，這些變更不會產生錯誤。這類程式碼可以編譯及執行，但意義已經改變。

   | 行為 | 遷移前 | 遷移後 |
   |---|---|---|
   | 在遭到封鎖或空白的回應上使用 `response.text` | 引發 `ValueError` | 傳回 `None` |
   | 具有多個候選項的 `response.text` | 引發 `ValueError` | 記錄警告，傳回第一個候選項 |
   | 用戶端指向的目標 | `vertexai.init()` 隱含指向 Agent Platform | 省略 `vertexai=True` 會以無訊息方式改為指向 Gemini Developer API |
   | 嵌入的 `auto_truncate` | 預設為 `True` | 未設定；套用伺服器預設值 |
   | 將 Python 函式做為工具傳入 | 不支援 | 由 SDK 自動執行 |
   | `system_instruction` | 在模型上繫結一次 | 必須在每次呼叫時傳入 |

   `response.text` 的變更是最優先需要搜尋的項目。每個包覆 `.text` 的 `try`/`except ValueError` 都會變成無效程式碼，而每個未受保護的 `.text` 現在都可能產生 `None`，而先前傳回的是 `str`：

   ```python
   if response.text is None:
       print(
           "blocked or empty:",
           response.prompt_feedback,
           response.candidates[0].finish_reason if response.candidates else None,
       )
   ```
5. 如果您使用評估、Agent Runtime、提示、資料集、技能及整個傳統機器學習介面，請繼續安裝 `google-cloud-aiplatform`。

6. 將[呼叫](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/python-sdk/sdk-migration.md.txt#task-based-call-changes)改為新版本。先進行機械式的重新命名，再繼續進行 `config=` 整併。

### 依工作分類的呼叫變更

請參閱依工作分類的變更後呼叫：

- [文字產生](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/python-sdk/sdk-migration.md.txt#text-generation)
- [串流產生](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/python-sdk/sdk-migration.md.txt#streaming-generation)
- [非同步產生](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/python-sdk/sdk-migration.md.txt#asynchronous-generation)
- [對話工作階段](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/python-sdk/sdk-migration.md.txt#chat-sessions)
- [設定、安全設定與系統指令](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/python-sdk/sdk-migration.md.txt#configuration-safety-settings-and-system-instructions)
- [多模態輸入](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/python-sdk/sdk-migration.md.txt#multimodal-input)
- [函式呼叫與接地](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/python-sdk/sdk-migration.md.txt#function-calling-and-grounding)
- [嵌入](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/python-sdk/sdk-migration.md.txt#embeddings)
- [token 計數](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/python-sdk/sdk-migration.md.txt#token-counting)
- [上下文快取](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/python-sdk/sdk-migration.md.txt#context-caching)
- [批次預測與微調](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/python-sdk/sdk-migration.md.txt#batch-prediction-and-tuning)

#### 文字產生

對於文字產生工作，所有引數皆為僅限關鍵字引數。位置呼叫會引發 `TypeError`。

### 遷移前

```python
model = GenerativeModel("gemini-2.5-flash")

response = model.generate_content("Why is the sky blue?")
print(response.text)
```

### 遷移後

```python
response = client.models.generate_content(
    model="gemini-3.5-flash",
    contents="Why is the sky blue?",
)
print(response.text)
```

#### 串流產生

對於串流產生工作，`stream=True` 旗標已移除。串流現在是獨立的方法，會傳回 `Iterator[types.GenerateContentResponse]`。請先使用 `if chunk.text:` 進行檢查，再存取文字，因為每個區塊都是完整的回應物件，其 `.text` 屬性有時可能是 `None`。

### 遷移前

```python
stream = model.generate_content("Tell me a story in 300 words.", stream=True)
for chunk in stream:
    print(chunk.text, end="")
```

### 遷移後

```python
for chunk in client.models.generate_content_stream(
    model="gemini-3.5-flash",
    contents="Tell me a story in 300 words.",
):
    if chunk.text:
        print(chunk.text, end="")
```

#### 非同步產生

對於非同步產生工作，方法名稱的 `_async` 後綴已移除。每個非同步呼叫都位於 `client.aio.<module>` 之下，方法名稱與其同步對應項目相同。請使用 `await client.aio.aclose()` 關閉用戶端，或使用 `async with genai.Client(...).aio as aclient:`。

### 遷移前

```python
response = await model.generate_content_async("Why is the sky blue?")

async_stream = await model.generate_content_async("Why is the sky blue?", stream=True)
async for chunk in async_stream:
    print(chunk.text, end="")
```

### 遷移後

```python
response = await client.aio.models.generate_content(
    model="gemini-3.5-flash",
    contents="Why is the sky blue?",
)

# Note the `await` in front of the async iterator.
async for chunk in await client.aio.models.generate_content_stream(
    model="gemini-3.5-flash",
    contents="Tell me a story in 300 words.",
):
    print(chunk.text, end="")
```

#### 對話工作階段

請注意對話工作階段工作的下列變更：

- 對話是從用戶端建立，而不是從模型物件建立。
- `chat.history`（屬性）變成 `chat.get_history()`（方法）。新方法接受 `curated: bool = False`。傳入 `True` 時，只會傳回保留的對話回合，舊版沒有對應項目。
- `client.aio.chats.create(...)` 會直接傳回 `AsyncChat`。只有 `send_message` 與 `send_message_stream` 需要 await。
- 每回合的選項會合併為一個引數：`send_message(message, config=types.GenerateContentConfig(...))`。第一個參數也從 `content` 重新命名為 `message`。
- `start_chat(response_validation=False)` 是新方法，舊版沒有對應項目。

### 遷移前

```python
model = GenerativeModel("gemini-2.5-flash")
chat = model.start_chat()

print(chat.send_message("Tell me a story").text)

for content in chat.history:
    print(content.role, content.parts)
```

### 遷移後

```python
chat = client.chats.create(model="gemini-3.5-flash")

print(chat.send_message("Tell me a story").text)

for content in chat.get_history():
    print(content.role, content.parts)
```

#### 設定、安全設定與系統指令

請注意設定、安全設定與系統指令工作的下列變更：

- 下列引數會合併為一個 `config=`，做為 `GenerateContentConfig` 的欄位：

  - `generation_config`
  - `safety_settings`
  - `tools`
  - `tool_config`
  - `labels`
  - `system_instruction`

  一般 `dict` 可用於任何適用設定類型之處。
- `system_instruction` 從模型建構函式移至每次呼叫的設定。在舊版 SDK 中，`system_instruction` 是在建立 `GenerativeModel` 時設定一次。現在，`system_instruction` 必須在每次呼叫時傳入，或包含在 `client.chats.create(config=...)` 中。

- 安全設定從 `dict` 改為 `list`。例如，`[types.SafetySetting(category=c, threshold=t) for c, t in old_dict.items()]`。

- 列舉可接受一般字串，並會進行強制轉型。

- 純量欄位名稱其餘維持不變：`temperature`、`top_p`、`top_k`、`candidate_count`、`max_output_tokens`、`stop_sequences`、`presence_penalty`、`frequency_penalty`、`seed`、`response_mime_type`、`response_schema`、`response_logprobs`、`logprobs`。

- 沒有舊版對應項目的新欄位包括 `thinking_config`、`cached_content`、`automatic_function_calling`、`http_options`、`media_resolution` 與 `speech_config`。

### 遷移前

```python
from vertexai.generative_models import (
    GenerativeModel, GenerationConfig, HarmCategory, HarmBlockThreshold,
)

model = GenerativeModel(
    "gemini-2.5-flash",
    system_instruction=["Talk like a pirate.", "Don't use rude words."],
)

response = model.generate_content(
    contents="Why is the sky blue?",
    generation_config=GenerationConfig(temperature=0, top_p=0.95, max_output_tokens=100),
    safety_settings={
        HarmCategory.HARM_CATEGORY_HATE_SPEECH: HarmBlockThreshold.BLOCK_MEDIUM_AND_ABOVE,
        HarmCategory.HARM_CATEGORY_DANGEROUS_CONTENT: HarmBlockThreshold.BLOCK_ONLY_HIGH,
    },
)
```

### 遷移後

```python
from google.genai import types

response = client.models.generate_content(
    model="gemini-3.5-flash",
    contents="Why is the sky blue?",
    config=types.GenerateContentConfig(
      system_instruction="Talk like a pirate. Don't use rude words.",
      temperature=0,
      top_p=0.95,
      max_output_tokens=100,
      safety_settings=[
          types.SafetySetting(
              category="HARM_CATEGORY_HATE_SPEECH",
              threshold="BLOCK_MEDIUM_AND_ABOVE",
          ),
          types.SafetySetting(
              category=types.HarmCategory.HARM_CATEGORY_DANGEROUS_CONTENT,
              threshold=types.HarmBlockThreshold.BLOCK_ONLY_HIGH,
          ),
      ],
    ),
)
```

#### 多模態輸入

請注意多模態輸入工作的下列變更：

| 舊版 | 新版 |
|---|---|
| `Part.from_uri(uri, mime_type)`，允許位置引數 | `Part.from_uri(file_uri=, mime_type=)`，僅限關鍵字引數，參數已重新命名 |
| `Part.from_data(data, mime_type)` | `Part.from_bytes(data=, mime_type=)`，方法已重新命名 |
| `Part.from_text(text)` | `Part.from_text(text=)`，僅限關鍵字引數 |
| `Image.load_from_file(path)` | 沒有對應項目；請開啟檔案並使用 `Part.from_bytes` |

- `mime_type` 在 `types.Part.from_uri()` 中為選用項目（由伺服器端推斷），但在 `types.Part.from_bytes()` 中仍為必填項目。
- `client.files.upload(...)` 僅支援 Gemini Developer API。對於 Agent Platform 工作負載，請繼續使用 `from_uri` 傳遞 Cloud Storage URI，或使用 `from_bytes` 傳遞內嵌位元組。

### 遷移前

```python
from vertexai.generative_models import GenerativeModel, Part, Image

image = Image.load_from_file("image.jpg")
print(model.generate_content(["What is shown in this image?", image]).text)

image_part = Part.from_uri(
    "gs://cloud-samples-data/generative-ai/image/scones.jpg",
    mime_type="image/jpeg",
)
```

### 遷移後

```python
from google.genai import types

# Image.load_from_file has no equivalent: read the bytes yourself.
with open("image.jpg", "rb") as f:
    image = types.Part.from_bytes(data=f.read(), mime_type="image/jpeg")

response = client.models.generate_content(
    model="gemini-3.5-flash",
    contents=["What is shown in this image?", image],
)

image_part = types.Part.from_uri(
    file_uri="gs://cloud-samples-data/generative-ai/image/scones.jpg",
    mime_type="image/jpeg",
)
```

#### 函式呼叫與接地

請注意函式呼叫與接地工作的下列變更：

- 工具移至 `config=` 內。呼叫或模型物件上沒有 `tools=` 引數。
- `Tool.from_google_search_retrieval(grounding.GoogleSearchRetrieval())` 變成 `types.Tool(google_search=types.GoogleSearch())`。工廠方法變成一般欄位。`types.Tool` 另外還有獨立的 `google_search_retrieval` 欄位。
- `response.function_calls` 是慣用的存取方式，即使第零個部分恰好是文字也不會失敗。舊的走訪方式仍然有效。
- 原始 JSON 結構描述是在 `parameters_json_schema` 中指定。具型別的 `types.Schema` 是在 `parameters` 中指定。
- 您現在可以將 Python 函式做為工具傳入，且在傳入函式時，自動函式呼叫預設為開啟。如果您移植手動工具迴圈並傳入函式物件，SDK 會開始執行您的程式碼。請使用 `automatic_function_calling=types.AutomaticFunctionCallingConfig(disable=True)` 停用預設的自動函式呼叫。
- 下列新的工具類型在舊版中沒有對應項目：`code_execution`、`url_context`、`google_maps`、`computer_use`、`file_search`、`enterprise_web_search`、`mcp_servers`。

### 遷移前

```python
from vertexai.generative_models import GenerativeModel, FunctionDeclaration, Tool, grounding

weather_tool = Tool(function_declarations=[
    FunctionDeclaration(
        name="get_current_weather",
        description="Get the current weather in a given location",
        parameters={
            "type": "object",
            "properties": {"location": {"type": "string"}},
            "required": ["location"],
        },
    )
])

model = GenerativeModel("gemini-2.5-flash", tools=[weather_tool])
response = model.generate_content("What is the weather in Boston?")
call = response.candidates[0].content.parts[0].function_call

# Grounding
search_tool = Tool.from_google_search_retrieval(grounding.GoogleSearchRetrieval())
```

### 遷移後

```python
from google.genai import types

weather_tool = types.Tool(function_declarations=[
    types.FunctionDeclaration(
        name="get_current_weather",
        description="Get the current weather in a given location",
        parameters_json_schema={
            "type": "object",
            "properties": {"location": {"type": "string"}},
            "required": ["location"],
        },
    )
])

response = client.models.generate_content(
    model="gemini-3.5-flash",
    contents="What is the weather in Boston?",
    config=types.GenerateContentConfig(tools=[weather_tool]),
)
call = response.function_calls[0]

# Grounding
search_tool = types.Tool(google_search=types.GoogleSearch())
```

#### 嵌入

請注意嵌入工作的下列變更：

- `TextEmbeddingInput` 已移除。`task_type` 與 `title` 現在是依每次請求設定，因此混合工作的批次必須拆分為多次呼叫。
- 傳回類型從直接的清單改為回應物件。`get_embeddings()` 會直接傳回 `list[TextEmbedding]`，因此呼叫端會直接對清單建立索引（`embeddings[0].values`）。在新版中，`embed_content()` 會傳回包含 `.embeddings` 清單的 `EmbedContentResponse` 物件，因此您需要存取 `response.embeddings[0].values`。個別嵌入欄位（`.values` 與 `.statistics`）保留原始名稱。
- `auto_truncate` 不再預設為 `True`。新欄位預設為未設定。如果您仰賴過長輸入的無訊息截斷，請明確設定 `auto_truncate`。

### 遷移前

```python
from vertexai.language_models import TextEmbeddingModel, TextEmbeddingInput

model = TextEmbeddingModel.from_pretrained("gemini-embedding-001")

text_input = TextEmbeddingInput(
    text="How do I get a driver's license?",
    task_type="RETRIEVAL_DOCUMENT",   # per input
    title="Driver's License",         # per input
)

embeddings = model.get_embeddings([text_input], output_dimensionality=3072, auto_truncate=True)
print(embeddings[0].values)
```

### 遷移後

```python
from google.genai import types

response = client.models.embed_content(
    model="gemini-embedding-2",
    contents="How do I get a driver's license?",
    config=types.EmbedContentConfig(
        task_type="RETRIEVAL_DOCUMENT",   # now per request
        title="Driver's License",         # now per request
        output_dimensionality=3072,
        auto_truncate=True,
    ),
)
print(response.embeddings[0].values)
```

#### token 計數

請注意 token 計數工作的下列變更：

- `total_billable_characters` 已移除，且沒有替代項目。任何以 `total_billable_characters` 為依據的成本估算都必須重新設計（例如改為依據產生呼叫的 `total_tokens` 或 `response.usage_metadata`）。
- 已新增 `client.models.compute_tokens(...)`，可用於 token ID 與字串片段。
- 已透過 `google.genai.local_tokenizer.LocalTokenizer` 新增離線計數功能。

### 遷移前

```python
model = GenerativeModel("gemini-2.5-flash")

response = model.count_tokens(["Why is the sky blue?"])
print(response.total_tokens)
print(response.total_billable_characters)
```

### 遷移後

```python
response = client.models.count_tokens(
    model="gemini-3.5-flash",
    contents=["Why is the sky blue?"],
)
print(response.total_tokens)
print(response.cached_content_token_count)
```

#### 上下文快取

請注意上下文快取工作的下列變更：

- `ttl` 的類型從 `datetime.timedelta` 改為持續時間字串，例如 `"86400s"`。
- 資源物件方法變成用戶端模組呼叫。
- `update` 會傳回新物件，而不是就地修改。

### 遷移前

```python
import datetime
from vertexai.caching import CachedContent

cache = CachedContent.create(
    model_name="gemini-2.5-flash",
    system_instruction="Please answer my question formally",
    contents=contents,
    ttl=datetime.timedelta(days=1),
)
cache.update(ttl=datetime.timedelta(days=2))
cache.delete()
```

### 遷移後

```python
from google.genai import types

cache = client.caches.create(
    model="gemini-3.5-flash",
    config=types.CreateCachedContentConfig(
        contents=contents,
        system_instruction="Please answer my question formally",
        ttl="86400s",
    ),
)
cache = client.caches.update(
    name=cache.name, config=types.UpdateCachedContentConfig(ttl="172800s")
)
client.caches.delete(name=cache.name)
```

#### 批次預測與微調

請注意批次預測與微調工作的下列變更：

- 輪詢是重新繫結式，而非就地更新。沒有 `job.refresh()`，也沒有 `job.has_ended`。請從 `client.batches.get(name=...)` 取得新物件，並將 `job.state` 與 `JOB_STATE_*` 字串進行比較。
- 批次重新命名：`source_model` 改為 `model`、`input_dataset` 改為 `src`、`output_uri_prefix` 改為 `config.dest`、`job_display_name` 改為 `config.display_name`。
- 批次機器規格控制已移除，且在新版 SDK 中沒有對應項目。`machine_type`、`accelerator_type`、`accelerator_count`、`starting_replica_count` 與 `max_replica_count` 不再是 `CreateBatchJobConfig` 的欄位。
- 下列方法已重新命名：
  - `sft.train` 改為 `client.tunings.tune`
  - `source_model` 改為 `base_model`
  - `train_dataset` 改為 `training_dataset`
  - `epochs` 改為 `epoch_count`
- 微調資料集需要包裝。裸 `"gs://..."` 字串變成 `types.TuningDataset(gcs_uri=...)`。
- `adapter_size` 的類型從 `int` 改為列舉字串，例如 `"ADAPTER_SIZE_FOUR"`。

### 遷移前

```python
from vertexai.batch_prediction import BatchPredictionJob
from vertexai.tuning import sft

job = BatchPredictionJob.submit(
    source_model="gemini-2.5-flash",
    input_dataset="bq://my-project.my-dataset.my-table",
    output_uri_prefix="bq://my-project.my-dataset.output",
)
while not job.has_ended:
    job.refresh()

tuning_job = sft.train(
    source_model="gemini-2.5-flash",
    train_dataset="gs://bucket/train.jsonl",
    epochs=1,
    adapter_size=4,
)
```

### 遷移後

```python
from google.genai import types

job = client.batches.create(
    model="gemini-3.5-flash",
    src="bq://my-project.my-dataset.my-table",
    config=types.CreateBatchJobConfig(dest="bq://my-project.my-dataset.output"),
)
completed = {"JOB_STATE_SUCCEEDED", "JOB_STATE_FAILED", "JOB_STATE_CANCELLED", "JOB_STATE_PAUSED"}
while job.state not in completed:
    job = client.batches.get(name=job.name)

tuning_job = client.tunings.tune(
    base_model="gemini-3.5-flash",
    training_dataset=types.TuningDataset(gcs_uri="gs://bucket/train.jsonl"),
    config=types.CreateTuningJobConfig(
        epoch_count=1,
        adapter_size="ADAPTER_SIZE_FOUR",
    ),
)
```

## Agent Platform SDK 重組

如果您使用 `google-cloud-aiplatform` 的 `agentplatform` 模組，請依照下列建議遷移至新的 SDK 結構：

1. `google-cloud-agentplatform` 現在是獨立的輕量發行版本，也是 Agent 工作負載的建議安裝選項。如果您不需要傳統機器學習介面，請將安裝指令從 `pip install google-cloud-aiplatform` 改為 `pip install google-cloud-agentplatform`。

2. 請使用下表更新匯入項目與屬性路徑：

   | 舊版 | 新版 |
   |---|---|
   | `client.agent_engines.create` | `client.runtimes.create`（在 Gemini Enterprise Agent Platform 執行個體上部署 Agent Runtime，該執行個體提供內建的 Agent Platform 工作階段、沙箱程式碼執行與上下文記憶體設定）`client.memory_banks.create`（建立獨立的 Agent Platform Memory Bank 資源，用於跨互動保存、管理及擷取記憶） |
   | `client.agent_engines.sandboxes` | `client.sandboxes` |
   | `client.agent_engines.sandboxes.snapshots` | `client.sandboxes.snapshots` |
   | `client.agent_engines.sandboxes.templates` | `client.sandboxes.templates` |
   | `client.agent_engines.sessions` | `client.sessions` |
   | `client.agent_engines.sessions.events` | `client.sessions.events` |
   | `client.agent_engines.runtimes.revisions` | `client.runtimes.revisions` |
   | `client.agent_engines.memories` | `client.memory_banks.memories` |
   | `agentplatform.agent_engines.templates` | `agentplatform.frameworks` |

3. 全域初始設定式已移除，且 Agent 架構不再從 `aiplatform.init()` 或 `vertexai.init()` 狀態讀取專案與位置。對於在 Agent 架構內執行的任何項目，請改用環境變數取代源自初始設定式的設定。仰賴初始設定式來設定已部署 Agent 的程式碼會以無訊息方式損壞，而不會引發錯誤。

4. 請更新 `evals.run_inference(agent=...)` 呼叫位置，改為傳入 `types.Runtime`，因為 SDK 不再接受 `types.AgentEngine`。

5. 請進行下列變更：

   - `vertexai.Client` 改為 `agentplatform.Client`
   - `vertexai.rag` 改為 `agentplatform.Client().rag`

   `vertexai.Client` 會在首次建立執行個體時發出 `FutureWarning`：

       The vertexai.Client class is deprecated. Please use agentplatform.Client instead.

   `vertexai.rag` 會在模組匯入時（而非呼叫時）發出 `UserWarning`。請遷移至下列寫法：

   ```python
   import agentplatform

   client = agentplatform.Client(project="your-project", location="global")
   client.rag.create_corpus(...)
   ```
6. 請更新 `AdkApp` 與工作階段呼叫周圍的錯誤處理。同步工作階段方法與串流 Agent 執行現在會顯示底層 API 錯誤。攔截一般包裝錯誤的呼叫端將不再相符。請將攔截一般程式庫包裝例外狀況的寫法，替換為 `google.api_core.exceptions.GoogleAPICallError`（或 `ResourceExhausted` 與 `NotFound` 等特定狀態錯誤）。

7. 請更新用戶端呼叫端或中介軟體，在每個請求中加入使用者的 OAuth 存取 token，因為 token 現在是暫時性的，不會隨工作階段狀態保存。請確保 token 重新整理是在用戶端進行管理。

8. 請注意，`a2a.tasks` 模組已移除，且沒有替代項目。
