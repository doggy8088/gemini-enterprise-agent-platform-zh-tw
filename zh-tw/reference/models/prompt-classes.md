---
title: "提示詞類別"
original_title: "Prompt classes"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/prompt-classes"
lastmod: "2026-11-20T00:25:30+00:00"
---

本頁介紹一套統一的功能，讓您使用 Agent Platform SDK 提示詞管理模組，在 Google Cloud 專案中定義、儲存、擷取及管理提示詞。

## 總覽

Gemini Enterprise Agent Platform 提供工具，協助管理提示詞範本和提示詞資料。提示詞範本可以建立版本，並在 Agent Platform 上搭配生成式模型使用。每個提示詞都可以在 Gemini Enterprise Agent Platform 的 Agent Studio 或 Agent Platform SDK 中組裝及建立版本。

Agent Platform SDK 中的提示詞管理包含完整的企業支援，包括支援客戶自行管理的加密金鑰 (CMEK) 和 VPC Service Controls (VPCSC)。

## 提示詞管理功能

如要使用 Agent Platform SDK 的任何生成式 AI 功能，請執行下列操作：

1. 安裝最新版本的 Agent Platform SDK。

   ```bash
   pip install --upgrade google-cloud-aiplatform
   ```
2. 使用下列 Python 程式碼範例建立生成式 AI 用戶端：

   ```python
       import vertexai
       from vertexai import types

       # Instantiate GenAI client from Agent Platform
       # Replace with your project ID and location
       client = vertexai.Client(project='my-project', location='my-location')
   ```

建立生成式 AI 用戶端後，您可以在 Agent Platform SDK 中使用下列任一項提示詞管理功能：

- [建立本機提示詞](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/prompt-classes.md.txt#create-local-prompt).
- [將提示詞儲存至 Google Cloud 專案](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/prompt-classes.md.txt#create-prompt).
- [取得已儲存的提示詞](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/prompt-classes.md.txt#get-saved-prompt).
- [列出提示詞與版本](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/prompt-classes.md.txt#list-prompts-versions).
- [刪除提示詞](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/prompt-classes.md.txt#delete-prompt).
- [還原提示詞版本](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/prompt-classes.md.txt#restore-prompt-version).

### 建立本機提示詞

本節提供範例，說明如何定義 `types.Prompt` 變數，供本頁面後續使用。

`Prompt` 類別用於定義、組合及使用提示詞。 `prompt_data` 屬性定義於 `Prompt` 類別，並包含下列項目：

| 屬性 ||
|---|---|
| `` `model` `` | 必填：模型名稱。 |
| `` `contents` `` | 必填：與模型對話的內容。僅支援單輪提示詞。 |
| `` `generation_config` `` | 選填：生成設定 |
| `` `tool_config` `` | 選填：此設定會共用於請求中提供的所有工具。 |
| `` `tools` `` | 選填：一份 `Tools` 模型可能用來產生下一個回應。一個 `Tool` 是一段程式碼，可讓系統與外部系統互動，以執行模型知識與範圍之外的一項動作或一組動作。 |
| `` `safety_settings` `` | 選填：用於封鎖不安全內容的請求設定，這些設定會強制套用於 `GenerateContentResponse.candidates`. |
| `` `system_instruction` `` | 選填：使用者為模型提供的系統指示。 |
| `` `variables` `` | 選填：如果您的提示詞包含範本變數，請提供該變數要使用的值。例如，如果您的提示詞文字內容是 "Hello, {name}"。您的變數清單應包含 "{name}" 變數所有可能值的字典。範例： ``` "variables": [ {"name": {"text": "Alice"}}, {"name": {"text": "Bob"}}, ], ``` |

此程式碼範例示範如何定義 `types.Prompt` 變數。

```python
  import vertexai
  from vertexai import generative_models
  from vertexai import types

  prompt = types.Prompt(
      prompt_data=types.PromptData(
        contents=[generative_models.Content(parts=[generative_models.Part(text="Hello, {name}! How are you?")])],
        variables=[
          {"name": generative_models.Part(text="Alice")},
          {"name": generative_models.Part(text="Bob")},
        ],
        model="your-model",
      ),
  )

```

### 將提示詞儲存至 Google Cloud 專案

本節說明將提示詞儲存至 Google Cloud 專案的參數與範例。

#### 參數

下表說明 `create` 方法使用的參數：

| 參數 ||
|---|---|
| `prompt` | 特定提示詞的資料。 |
| `config` | 選填：一個 `types.CreatePromptConfig` 物件，代表建立提示詞的設定。 |

下表說明 `create_version` 方法使用的參數：

| 參數 ||
|---|---|
| `prompt` | 必填：特定提示詞的資料。 |
| `config` | 選填：一個 `types.CreatePromptConfig` 物件，代表建立提示詞版本的設定。 |

`Prompt` 由 `create_version` 方法傳回。

#### 範例

如要將提示詞儲存至 Google Cloud 專案，請使用 `client.prompts.create` 和 `client.prompts.create_version` 方法。

`client.prompts.create` 方法會在 Google Cloud 專案中建立提示詞資源。 `client.prompts.create_version` 方法會在該資源中建立提示詞版本，且您可以在 Google Cloud 控制台中存取該資源。

`client.prompts.create` 方法會接收 `Prompt` 物件作為輸入，並在 Google Cloud 專案中建立提示詞。 `client.prompts.create_version` 方法也需要傳入 `prompt_id`，這是要在其下建立版本的提示詞資源 ID。新的 `Prompt` 物件會傳回，且該物件與 Google Cloud 專案相關聯。任何對 `Prompt` 物件在本機，直到 `create` 或 `create_version` 即在其上呼叫。

下列程式碼範例說明如何儲存提示詞和提示詞版本：

```python
  # Save `Prompt` to a Google Cloud project.
  # Returns a new `Prompt` object associated with the saved prompt resource.
  prompt_resource = client.prompts.create(prompt=prompt)
  prompt_version_resource = client.prompts.create_version(prompt=prompt, prompt_id=prompt_resource.prompt_id)
```

### 取得已儲存的提示詞

本節說明取得提示詞與提示詞版本的參數與範例。

有兩種方法： `client.prompts.get` 和 `client.prompts.get_version`.

#### 參數

下表說明 `client.prompts.get` 方法使用的參數：

| 參數 ||
|---|---|
| `prompt_id` | 必填：要擷取的提示詞 ID。 |
| `config` | 選填：一個 `types.GetPromptConfig` 代表取得提示詞之設定的物件。 |

下表說明 `client.prompts.get_version` 方法使用的參數：

| 參數 ||
|---|---|
| `prompt_id` | 必填：要擷取的提示詞 ID。 |
| `version_id` | 必填：您要擷取的提示詞版本 ID。 |
| `config` | 選填：一個 `types.GetPromptConfig` 代表取得提示詞之設定的物件。 |

`Prompt` 由 `get` 和 `get_version` 方法傳回。

#### 範例

如要取得（載入）已儲存至 Google Cloud 專案的提示詞，請使用 `client.prompts.get` 方法。此方法會接收提示詞 ID 作為輸入，並傳回對應的 `Prompt` 物件。此程式碼範例顯示如何載入已儲存的提示詞：

```python
  # Get prompt
  retrieved_prompt = client.prompts.get(prompt_id=prompt_resource.prompt_id)
```

下列程式碼範例說明如何取得提示詞的版本。

```python
  retrieved_prompt_version = client.prompts.get_version(prompt_id='your-prompt-id', version_id='your-prompt-version-id')
```

下列程式碼示範如何使用擷取到的提示詞來產生內容：

```python
  import vertexai
  from vertexai import generative_models

  model = generative_models.GenerativeModel(retrieved_prompt.prompt_data.model)

  response = model.generate_content(
      contents=retrieved_prompt.assemble_contents(),
  )
```

### 列出提示詞與版本

本節說明列出提示詞與提示詞版本的參數與範例。

有兩種方法： `client.prompts.list` 和 `client.prompts.list_versions`.

#### 參數

下表說明 `list` 方法使用的參數：

| 參數 ||
|---|---|
| `config` | 選填：一個 `types.ListPromptsConfig` 物件，代表列出提示詞的設定。 |

下表說明 `list_versions` 方法使用的參數：

| 參數 ||
|---|---|
| `prompt_id` | 必填：要列出其版本的提示詞 ID。 |
| `config` | 選填：一個 `types.ListPromptsConfig` 物件，代表列出提示詞版本的設定。 |

`list` 與 `list_versions` 方法都會傳回 `types.PromptRef` 物件的 `Iterator`。`PromptRef` 包含對提示詞的參照。

#### 範例

如要查看 Google Cloud 專案中所有已儲存提示詞的提示詞 ID 和模型，請使用 `list` 方法。

下列程式碼範例示範如何擷取 `PromptRef` 針對目前專案中所有已儲存的提示詞：

```python
  prompt_refs = list(client.prompts.list())

  # Get a prompt from the list
  prompt1 = client.prompts.get(prompt_id=prompt_refs[0].prompt_id)
```

下列程式碼範例示範如何列出提示詞內所儲存之所有提示詞版本的提示詞和版本 ID：

```python
  prompt_versions_metadata = client.prompts.list_versions(prompt_id="123456789")

  # Get a specific prompt version from the versions metadata list
  prompt1 = client.prompts.get_version(
      prompt_id=prompt_versions_metadata[0].prompt_id,
      version_id=prompt_versions_metadata[0].version_id
  )
```

### 刪除提示詞

本節說明刪除提示詞的參數與範例。

有兩種方法： `delete` 和 `delete_version`.

#### 參數

下表說明 `delete` 方法使用的參數：

> [!IMPORTANT]
> **重要：**  `delete` 方法會刪除提示詞及與該提示詞相關聯的所有版本。提示詞刪除後即無法還原。

| 參數 ||
|---|---|
| `prompt_id` | 要刪除的提示詞 ID。 |
| `config` | 選填：一個 `types.DeletePromptConfig` 物件，代表刪除提示詞的設定。 |

下表說明 `delete_version` 方法使用的參數：

| 參數 ||
|---|---|
| `prompt_id` | 要從中刪除版本的提示詞 ID。 |
| `version_id` | 要刪除的提示詞版本。 |
| `config` | 選填：一個 `types.DeletePromptConfig` 物件，代表刪除提示詞版本的設定。 |

#### 範例

如要刪除提示詞及其所有版本，請使用 `delete` 方法。

```python
  client.prompts.delete(prompt_id=retrieved_prompt.prompt_id)
```

如要從提示詞資源中刪除特定版本，請使用 `delete_version` 方法。

```python
  client.prompts.delete_version(prompt_id=retrieved_prompt.prompt_id, version_id='your-version-id')
```

### 還原提示詞版本

本節說明還原提示詞版本的參數與範例。

#### 參數

下表說明 `restore_version` 方法使用的參數：

| 參數 ||
|---|---|
| `prompt_id` | 特定提示詞的 ID。 |
| `version_id` | 要還原的提示詞版本。 |
| `config` | 還原提示詞版本的設定。 |

`Prompt` 物件會由 `restore_version` 方法傳回。

#### 範例

提示詞資源也包含版本歷程，會儲存提示詞先前儲存的版本。您可以使用 `restore_version()` 方法將較舊版本還原為提示詞的最新版本。這會傳回 `Prompt` 物件。

```python
  # Restore to prompt version id 1
  restored_prompt = client.prompts.restore_version(prompt_id=retrieved_prompt.prompt_id, version_id='1')
```

## 後續步驟

- 如要進一步瞭解支援函式呼叫的提示詞，請參閱 [函式呼叫簡介](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/function-calling).