---
title: "總覽"
original_title: "Overview"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/migrate/openai/overview"
lastmod: "2026-12-04T00:47:20+00:00"
---

> [!NOTE]
> 若要查看使用 Chat Completions API 的範例，請在下列其中一個環境中執行「Call Gemini with the OpenAI Library」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)在 Colab 中開啟](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/gemini/chat-completions/intro_chat_completions_api.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)在 Colab Enterprise 中開啟](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Fchat-completions%2Fintro_chat_completions_api.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)在 Agent Platform Workbench 中開啟](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/generative-ai/main/gemini/chat-completions/intro_chat_completions_api.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)在 GitHub 上查看](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/chat-completions/intro_chat_completions_api.ipynb)

Chat Completions API 是一個與 OpenAI 相容的端點，旨在讓您透過 OpenAI 的 Python 與 REST 程式庫，更輕鬆地在 Gemini Enterprise Agent Platform 上與 Gemini 互動。如果您已經在使用 OpenAI 程式庫，便能以這個 API 作為低成本的切換方式，在呼叫 OpenAI 模型與 Agent Platform 託管模型之間切換，比較輸出、成本與可擴展性，而無需變更現有程式碼。如果您尚未使用 OpenAI 程式庫，我們建議您[使用 Google Gen AI SDK](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start.md.txt)。若要將現有的 OpenAI SDK 程式碼遷移至 Google Gen AI SDK，請參閱[從 OpenAI SDK 遷移至 Google Gen AI SDK](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/migrate/openai/migrate-code.md.txt)。

## 支援的模型

Chat Completions API 同時支援 Gemini 模型與 Model Garden 中精選的自行部署模型。

### Gemini 模型

下列模型支援 Chat Completions API：

#### 點按展開支援的模型

- [Gemini 4 Neon for cyber](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-neon.md.txt#cyber)
- [Gemini 4 Neon](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-neon.md.txt)
- [Gemini 4 Hydrogen](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-hydrogen.md.txt)
- [Gemini 4 Carbon for cyber](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-carbon.md.txt#cyber)
- [Gemini 4 Carbon](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-carbon.md.txt)
- [Gemini 4 Argon Cyber Permissive](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-argon.md.txt#cyber)
- [Gemini 4 Argon](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-argon.md.txt)
- [Gemini 3.8 Flash Cyber](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash-cyber.md.txt)
- [Gemini 3.8 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash.md.txt)
- [Gemini 3.7 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-7-flash.md.txt)
- [Gemini 3.6 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-6-flash.md.txt)
- [Gemini 3.5 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-flash-lite.md.txt)
- [Gemini 3.5 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-flash.md.txt)
- [Gemini 3.1 Pro](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-pro.md.txt) preview
- [Gemini 3.1 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-lite.md.txt)
- [Gemini 3 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-flash.md.txt) preview
- [Gemini 2.5 Pro](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-pro.md.txt)
- [Gemini 2.5 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-lite.md.txt)
- [Gemini 2.5 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash.md.txt)

### Model Garden 中自行部署的模型

[Hugging Face Text Generation Interface (HF TGI)](https://huggingface.co/docs/text-generation-inference/en/index) 與 [Agent Platform Model Garden 預建 vLLM](http://us-docker.pkg.dev/vertex-ai/vertex-vision-model-garden-dockers/pytorch-vllm-serve) 容器支援 Chat Completions API。不過，並非部署到這些容器的每個模型都支援 Chat Completions API。下表依容器列出最熱門的受支援模型：

| HF TGI | vLLM |
|---|---|
| - [`gemma-2-9b-it`](https://huggingface.co/google/gemma-2-9b-it) - [`gemma-2-27b-it`](https://huggingface.co/google/gemma-2-27b-it) - [`Meta-Llama-3.1-8B-Instruct`](https://huggingface.co/meta-llama/Meta-Llama-3.1-8B-Instruct) - [`Meta-Llama-3-8B-Instruct`](https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct) - [`Mistral-7B-Instruct-v0.3`](https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3) - [`Mistral-Nemo-Instruct-2407`](https://huggingface.co/mistralai/Mistral-Nemo-Instruct-2407) | - [Gemma](https://console.cloud.google.com/agent-platform/publishers/google/model-garden/335) - [Llama 2](https://console.cloud.google.com/agent-platform/publishers/meta/model-garden/llama2) - [Llama 3](https://console.cloud.google.com/agent-platform/publishers/meta/model-garden/llama3) - [Mistral-7B](https://console.cloud.google.com/agent-platform/publishers/mistral-ai/model-garden/mistral-7b) - [Mistral Nemo](https://console.cloud.google.com/agent-platform/publishers/mistralai/model-garden/mistral-nemo) |

## 支援的參數

對於 Google 模型，Chat Completions API 支援下列 OpenAI 參數。如需各參數的說明，請參閱 OpenAI 關於[建立聊天完成](https://platform.openai.com/docs/api-reference/chat/create)的文件。第三方模型的參數支援情形因模型而異。若要查看支援哪些參數，請參閱該模型的文件。

|---|---|
| `messages` | - `System message` - `User message`：支援 `text` 與 `image_url` 類型。`image_url` 類型支援儲存在 Cloud Storage URI 中的圖片，或是格式為 `"data:<MIME-TYPE>;base64,<BASE64-ENCODED-BYTES>"` 的 base64 編碼。若要瞭解如何建立 Cloud Storage 值區並將檔案上傳至其中，請參閱[探索物件儲存空間](https://docs.cloud.google.com/storage/docs/discover-object-storage-console.md.txt)。 - `Assistant message` - `Tool message` - `Function message`：此欄位已淘汰，但為了向後相容仍受支援。 |
| `model` ||
| `detail` | 對於 Gemini 3 之前的模型，`detail` 欄位在所有訊息與內容中必須保持一致（屬於請求層級）。對於 Gemini 3 及後續版本，此欄位對應到部分層級的 \`media_resolution\`。如需更多資訊，請參閱 [Media Resolution](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/Content.md.txt#MediaResolution)。 |
| `max_completion_tokens` | `max_tokens` 的別名。 |
| `modalities` | 支援 `audio`、`image` 與 `text`。 |
| `max_tokens` ||
| `n` ||
| `frequency_penalty` ||
| `presence_penalty` ||
| `reasoning_effort` | 設定回應所使用的時間與 token 數量。 - `low`：1024 - `medium`：8192 - `high`：24576 由於回應中不包含思考內容，因此只能指定 `reasoning_effort` 或 `extra_body.google.thinking_config` 其中之一。 |
| `response_format` | - `json_object`：解讀為將 "application/json" 傳遞給 Gemini API。 - `json_schema`。[完全遞迴的結構定義](https://platform.openai.com/docs/guides/structured-outputs#recursive-schemas-are-supported)不受支援。支援 `additional_properties`。 - `text`：解讀為將 "text/plain" 傳遞給 Gemini API。 - 任何其他 MIME 類型都會原樣傳遞給模型，例如直接傳遞 "application/json"。 |
| `seed` | 對應到 `GenerationConfig.seed`。 |
| `stop` ||
| `stream` ||
| `temperature` ||
| `top_p` ||
| `tools` | - `type` - `function` - `name` - `description` - `parameters`：使用 [OpenAPI 規格](https://spec.openapis.org/oas/v3.0.3#openapi-specification)指定參數。這與 OpenAI 的 parameters 欄位不同，後者是以 JSON Schema 物件描述。若要瞭解 OpenAPI 與 JSON Schema 之間的關鍵字差異，請參閱 [OpenAPI 指南](https://swagger.io/docs/specification/data-models/keywords/)。 |
| `tool_choice` | - `none` - `auto` - `required`：對應到 `FunctionCallingConfig` 中的 `ANY` 模式。 - `validated`：對應到 `FunctionCallingConfig` 中的 `VALIDATED` 模式。此為 Google 專屬。 |
| `web_search_options` | 對應到 `GoogleSearch` 工具。不支援任何子選項。 |
| `function_call` | 此欄位已淘汰，但為了向後相容仍受支援。 |
| `functions` | 此欄位已淘汰，但為了向後相容仍受支援。 |

如果您傳入任何不受支援的參數，該參數會被忽略。

### 多模態輸入參數

Chat Completions API 支援精選的多模態輸入。

|---|---|
| `input_audio` | - `data:` 任何 URI 或有效的 blob 格式。我們支援所有 blob 類型，包括圖片、音訊與影片。`GenerateContent` 支援的任何內容皆受支援（HTTP、Cloud Storage 等）。 - `format:` OpenAI 同時支援 `wav`（audio/wav）與 `mp3`（audio/mp3）。使用 Gemini 時，所有有效的 MIME 類型皆受支援。 |
| `image_url` | - `data:` 與 `input_audio` 相同，支援任何 URI 或有效的 blob 格式。請注意，`image_url` 若為 URL，將預設為 image/\* MIME 類型；若為 blob 資料，則可用作任何多模態輸入。 - `detail:` 與[媒體解析度](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/image-understanding.md.txt#supported_models)類似，此欄位決定請求中每張圖片的最大 token 數。請注意，OpenAI 的欄位是逐圖片設定，而 Gemini 會在整個請求中強制使用相同的 detail，在單一請求中傳入多種 detail 類型將會引發錯誤。 |

一般而言，`data` 參數可以是 URI，或是格式為 `"data:<MIME-TYPE>;base64,<BASE64-ENCODED-BYTES>"` 的 MIME 類型與 base64 編碼位元組組合。如需 MIME 類型的完整清單，請參閱 [`GenerateContent`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints/generateContent.md.txt)。如需 OpenAI base64 編碼的更多資訊，請參閱[其文件](https://platform.openai.com/docs/guides/images-vision#giving-a-model-images-as-input)。

如需使用方式，請參閱我們的[多模態輸入範例](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/migrate/openai/examples.md.txt#multimodal-requests)。

### Gemini 專屬參數

Gemini 支援數項 OpenAI 模型所沒有的功能。這些功能仍可作為參數傳入，但必須包含在 `extra_content` 或 `extra_body` 之中，否則會被忽略。

### `extra_body` 功能

加入一個 `google` 欄位，以容納任何 Gemini 專屬的 `extra_body` 功能。

```json
{
  ...,
  "extra_body": {
     "google": {
       ...,
       // Add extra_body features here.
     }
   }
}
```

|---|---|
| `safety_settings` | 此欄位對應到 Gemini 的 `SafetySetting`。 |
| `cached_content` | 此欄位對應到 Gemini 的 `generateContent.cached_content` 欄位。 |
| `thinking_config` | 此欄位對應到 Gemini 的 `GenerationConfig.ThinkingConfig`。 |
| `thought_tag_marker` | 用於將模型的思考內容與其回應區隔開來，適用於具備 Thinking 功能的模型。若未指定，模型的思考內容周圍不會傳回任何標籤。若有指定，後續查詢將會去除思考標籤，並適當標記思考內容以利上下文銜接。這有助於為後續查詢保留適當的上下文。 |
| `stream_function_call_arguments` | 以 JSON 片段的形式串流傳回函式呼叫引數。如需更多資訊，請參閱[串流函式呼叫引數](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/function-calling.md.txt#streaming-fc)。 |
| `tools` | 以類似 \`GenerateContent\` 的方式指定工具。如需更多資訊，請參閱 [`Tool`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/GeminiExample.md.txt#Tool)。 |
| `media_resolution` | 以類似 \`GenerateContent\` 的方式指定請求層級的媒體解析度。如需更多資訊，請參閱 [`MediaResolution`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/Content.md.txt#MediaResolution)。 |

### `extra_content` 功能

`extra_content` 可讓您指定不應被忽略的 Gemini 專屬內容。

加入一個 `google` 欄位，以容納任何 Gemini 專屬的 `extra_content` 功能。

```json
{
  ...,
  "extra_content": {
     "google": {
       ...,
       // Add extra_content features here.
     }
   }
}
```

|---|---|
| `thought` | 此欄位明確標記某個欄位是否為思考內容，且優先於 `thought_tag_marker`。它有助於區分思考過程中的不同步驟，尤其是在工具使用情境中，中間步驟可能被誤認為最終答案。透過將輸入的特定部分標記為思考內容，您可以引導模型將其視為內部推理，而非面向使用者的回應。 |
| `thought_signature` | 一個 bytes 欄位，提供思考簽章，用於驗證模型傳回的思考內容。此欄位與 `thought` 不同，後者是布林欄位。如需更多資訊，請參閱[思考簽章](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/thinking/thought-signatures.md.txt)。 |
| `parts` | 專用於 Tool 訊息，將多模態函式回應部分傳回給模型。如需更多資訊，請參閱 [`FunctionResponsePart`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/Content.md.txt#FunctionResponsePart) 與[多模態函式回應](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/function-calling.md.txt#mm-fr)。 |

## 後續步驟

- 進一步瞭解使用 OpenAI 相容語法的[驗證與憑證](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/migrate/openai/auth-and-credentials.md.txt)。
- 查看使用 OpenAI 相容語法呼叫 [Chat Completions API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/migrate/openai/examples.md.txt) 的範例。
- 查看使用 OpenAI 相容語法呼叫 [Inference API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints/generateContent.md.txt) 的範例。
- 查看使用 OpenAI 相容語法呼叫 [Function Calling API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/function-calling.md.txt#examples) 的範例。
- 進一步瞭解 [Gemini API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models.md.txt)。
- 進一步瞭解[遷移至最新 Gemini 模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/migrate.md.txt)。
- 若要將現有的 OpenAI SDK 程式碼遷移至 Google Gen AI SDK，請參閱[從 OpenAI SDK 遷移至 Google Gen AI SDK](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/migrate/openai/migrate-code.md.txt)。
