---
title: "URL 上下文"
original_title: "URL Context"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/url-context"
lastmod: "2026-12-04T22:43:59+00:00"
---

> [!NOTE]
> 如要查看 URL 上下文的範例，請在下列其中一個環境中執行「Intro to URL Context」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)在 Colab 中開啟](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/gemini/url-context/intro_url_context.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)在 Colab Enterprise 中開啟](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Furl-context%2Fintro_url_context.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)在 Agent Platform Workbench 中開啟](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/generative-ai/main/gemini/url-context/intro_url_context.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)在 GitHub 上查看](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/url-context/intro_url_context.ipynb)

你可以使用 URL 上下文工具，將 URL 提供給 Gemini，作為提示詞的額外上下文。模型接著可以擷取這些 URL 的內容，並運用這些內容來形成與調整回應。

這個工具適用於下列工作：

- 從文章中擷取關鍵數據或談話要點
- 比較多個連結中的資訊
- 綜合多個來源的資料
- 根據特定一頁或多頁的內容回答問題
- 為特定目的分析內容（例如撰寫職缺說明或建立測驗問題）

請注意，用來擷取資料的索引不一定是最新版本，因此部分資訊可能已過時。

本指南說明如何在 Gemini API 中使用 URL 上下文工具。

## 支援的模型

下列模型支援 URL Context：

#### 點擊展開支援的模型

- [Gemini Robotics ER 2](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/robotics-er-2.md.txt) preview
- [Gemini 4 Neon for cyber](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-neon.md.txt#cyber)
- [Gemini 4 Neon](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-neon.md.txt)
- [Gemini 4 Hydrogen](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-hydrogen.md.txt)
- [Gemini 4 Carbon for cyber](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-carbon.md.txt#cyber)
- [Gemini 4 Carbon](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-carbon.md.txt)
- [Gemini 4 Argon Cyber Permissive](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-argon.md.txt#cyber)
- [Gemini 4 Argon](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-argon.md.txt)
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

## 使用 URL 上下文

使用 URL 上下文工具主要有兩種方式：單獨使用，或與 [Grounding with Google Search](https://ai.google.dev/gemini-api/docs/google-search) 搭配使用。

### 僅使用 URL 上下文

你可以直接在提示詞中提供希望模型分析的特定 URL：

    Summarize this document: YOUR_URLs

    Extract the key features from the product description on this page: YOUR_URLs

### Python

#### GenerateContent API

```python
from google import genai
from google.genai.types import Tool, GenerateContentConfig, HttpOptions, UrlContext

client = genai.Client(http_options=HttpOptions(api_version="v1"))
model_id = "gemini-3.5-flash"

url_context_tool = Tool(
    url_context = UrlContext
)

response = client.models.generate_content(
    model=model_id,
    contents="Compare recipes from YOUR_URL1 and YOUR_URL2",
    config=GenerateContentConfig(
        tools=[url_context_tool],
        response_modalities=["TEXT"],
    )
)

for each in response.candidates[0].content.parts:
    print(each.text)
# get URLs retrieved for context
print(response.candidates[0].url_context_metadata)
```

#### Interactions API

```python
from google import genai

client = genai.Client(
    enterprise=True,
    project="GOOGLE_CLOUD_PROJECT",
    location="global",
)

interaction = client.interactions.create(
    model="gemini-3.8-flash",
    input="Compare recipes from YOUR_URL1 and YOUR_URL2",
    tools=[{"type": "url_context"}],
)

print(interaction.output_text)

# Get URLs retrieved for context
for step in interaction.steps:
    if step.type == "url_context_result":
        for res in step.result:
            print(f"URL: {res.url} (Status: {res.status})")
```

### JavaScript

#### GenerateContent API

```bash
# Replace the `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` values
# with appropriate values for your project.
export GOOGLE_CLOUD_PROJECT=GOOGLE_CLOUD_PROJECT
export GOOGLE_CLOUD_LOCATION=global
export GOOGLE_GENAI_USE_ENTERPRISE=True
```

```javascript
import { GoogleGenAI } from "@google/genai";

const ai = new GoogleGenAI({
  vertexai: true,
  project: process.env.GOOGLE_CLOUD_PROJECT,
  location: process.env.GOOGLE_CLOUD_LOCATION,
  apiVersion: 'v1',
});

async function main() {
  const response = await ai.models.generateContent({
    model: "gemini-3.5-flash",
    contents: [
        "Compare recipes from YOUR_URL1 and YOUR_URL2",
    ],
    config: {
      tools: [{urlContext: {}}],
    },
  });
  console.log(response.text);
  // To get URLs retrieved for context
  console.log(response.candidates[0].urlContextMetadata)
}

await main();
```

#### Interactions API

```bash
# Replace the `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` values
# with appropriate values for your project.
export GOOGLE_CLOUD_PROJECT=GOOGLE_CLOUD_PROJECT
export GOOGLE_CLOUD_LOCATION=global
export GOOGLE_GENAI_USE_ENTERPRISE=True
```

```javascript
import { GoogleGenAI } from "@google/genai";

const ai = new GoogleGenAI({
  enterprise: true,
  project: process.env.GOOGLE_CLOUD_PROJECT,
  location: process.env.GOOGLE_CLOUD_LOCATION,
});

async function main() {
  const interaction = await ai.interactions.create({
    model: "gemini-3.8-flash",
    input: "Compare recipes from YOUR_URL1 and YOUR_URL2",
    tools: [{ type: "url_context" }],
  });

  console.log(interaction.output_text);

  for (const step of interaction.steps) {
    if (step.type === "url_context_result") {
      console.log(step.result);
    }
  }
}

await main();
```

### REST

#### GenerateContent API


在使用任何請求資料之前，請先進行以下替換：

- <var class="edit" scope="GOOGLE_CLOUD_PROJECT" translate="no">GOOGLE_CLOUD_PROJECT</var>: 你的 [專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers).
- <var class="edit" scope="YOUR_URL1" translate="no">YOUR_URL1</var>: 要擷取上下文的第一個 URL。
- <var class="edit" scope="YOUR_URL2" translate="no">YOUR_URL2</var>: 要擷取上下文的第二個 URL。


HTTP 方法與 URL：

```
POST https://aiplatform.googleapis.com/v1beta1/projects/GOOGLE_CLOUD_PROJECT/locations/global/publishers/google/models/gemini-3.5-flash:generateContent
```


請求 JSON 主體：

```
{
  "contents": [
    {
      "role": "user",
      "parts": [
        {
          "text": "Compare recipes from YOUR_URL1 and YOUR_URL2"
        }
      ]
    }
  ],
  "tools": [
    {
      "url_context": {}
    }
  ]
}
```

如要傳送你的請求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **注意：** 下列指令假設你已使用使用者帳號登入 `gcloud` CLI，方式是執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，或使用會自動為你登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)。你可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來查看目前使用中的帳號。


將請求主體儲存在名為 `request.json` 的檔案中，並執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://aiplatform.googleapis.com/v1beta1/projects/GOOGLE_CLOUD_PROJECT/locations/global/publishers/google/models/gemini-3.5-flash:generateContent"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設你已使用使用者帳號登入 `gcloud` CLI，方式是執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)。你可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來查看目前使用中的帳號。


將請求主體儲存在名為 `request.json` 的檔案中，並執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://aiplatform.googleapis.com/v1beta1/projects/GOOGLE_CLOUD_PROJECT/locations/global/publishers/google/models/gemini-3.5-flash:generateContent" | Select-Object -Expand Content
```

#### Interactions API


在使用任何請求資料之前，請先進行以下替換：

- <var class="edit" scope="GOOGLE_CLOUD_PROJECT" translate="no">GOOGLE_CLOUD_PROJECT</var>: 你的 [專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers).
- <var class="edit" scope="YOUR_URL1" translate="no">YOUR_URL1</var>: 要擷取上下文的第一個 URL。
- <var class="edit" scope="YOUR_URL2" translate="no">YOUR_URL2</var>: 要擷取上下文的第二個 URL。


HTTP 方法與 URL：

```
POST https://aiplatform.googleapis.com/v1beta1/projects/GOOGLE_CLOUD_PROJECT/locations/global/interactions
```


請求 JSON 主體：

```
{
  "model": "gemini-3.8-flash",
  "input": [
    {
      "type": "user_input",
      "content": [
        {
          "type": "text",
          "text": "Compare recipes from YOUR_URL1 and YOUR_URL2"
        }
      ]
    }
  ],
  "tools": [
    {
      "type": "url_context"
    }
  ]
}
```

如要傳送你的請求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **注意：** 下列指令假設你已使用使用者帳號登入 `gcloud` CLI，方式是執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，或使用會自動為你登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)。你可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來查看目前使用中的帳號。


將請求主體儲存在名為 `request.json` 的檔案中，並執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://aiplatform.googleapis.com/v1beta1/projects/GOOGLE_CLOUD_PROJECT/locations/global/interactions"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設你已使用使用者帳號登入 `gcloud` CLI，方式是執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)。你可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來查看目前使用中的帳號。


將請求主體儲存在名為 `request.json` 的檔案中，並執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://aiplatform.googleapis.com/v1beta1/projects/GOOGLE_CLOUD_PROJECT/locations/global/interactions" | Select-Object -Expand Content
```

### 搭配 URL 上下文使用 Grounding with Google Search

你也可以同時啟用 URL 上下文與 Grounding with Google Search，使用附帶或不附帶 URL 的提示詞。模型會先搜尋相關資訊，再使用 URL 上下文工具讀取搜尋結果的內容，以獲得更深入的理解。

這項功能為實驗性質，適用於 API 版本 `v1beta1`。

提示詞範例：

    Give me a three day event schedule based on YOUR_URL. Also let me know what needs to taken care of considering weather and commute.

    Recommend 3 books for beginners to read to learn more about the latest YOUR_SUBJECT.

### Python

#### GenerateContent API

```python
from google import genai
from google.genai.types import Tool, GenerateContentConfig, HttpOptions, UrlContext, GoogleSearch

client = genai.Client(http_options=HttpOptions(api_version="v1beta1"))
model_id = "gemini-3.5-flash"

tools = []
tools.append(Tool(url_context=UrlContext))
tools.append(Tool(google_search=GoogleSearch))

response = client.models.generate_content(
    model=model_id,
    contents="Give me three day events schedule based on YOUR_URL. Also let me know what needs to taken care of considering weather and commute.",
    config=GenerateContentConfig(
        tools=tools,
        response_modalities=["TEXT"],
    )
)

for each in response.candidates[0].content.parts:
    print(each.text)
# get URLs retrieved for context
print(response.candidates[0].url_context_metadata)
```

#### Interactions API

```python
from google import genai

client = genai.Client(
    enterprise=True,
    project="GOOGLE_CLOUD_PROJECT",
    location="global",
)

interaction = client.interactions.create(
    model="gemini-3.8-flash",
    input="Give me a three day event schedule based on YOUR_URL. Also let me know what needs to be taken care of considering weather and commute.",
    tools=[
        {"type": "url_context"},
        {"type": "google_search"},
    ],
)

print(interaction.output_text)

# Get URLs retrieved for context
for step in interaction.steps:
    if step.type == "url_context_result":
        for res in step.result:
            print(f"URL: {res.url} (Status: {res.status})")
```

### JavaScript

#### GenerateContent API

```bash
# Replace the `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` values
# with appropriate values for your project.
export GOOGLE_CLOUD_PROJECT=GOOGLE_CLOUD_PROJECT
export GOOGLE_CLOUD_LOCATION=global
export GOOGLE_GENAI_USE_ENTERPRISE=True
```

```javascript
import { GoogleGenAI } from "@google/genai";

const ai = new GoogleGenAI({
  vertexai: true,
  project: process.env.GOOGLE_CLOUD_PROJECT,
  location: process.env.GOOGLE_CLOUD_LOCATION,
  apiVersion: 'v1beta1',
});

async function main() {
  const response = await ai.models.generateContent({
    model: "gemini-3.5-flash",
    contents: [
        "Give me a three day event schedule based on YOUR_URL. Also let me know what needs to taken care of considering weather and commute.",
    ],
    config: {
      tools: [{urlContext: {}}, {googleSearch: {}}],
    },
  });
  console.log(response.text);
  // To get URLs retrieved for context
  console.log(response.candidates[0].urlContextMetadata)
}

await main();
```

#### Interactions API

```bash
# Replace the `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` values
# with appropriate values for your project.
export GOOGLE_CLOUD_PROJECT=GOOGLE_CLOUD_PROJECT
export GOOGLE_CLOUD_LOCATION=global
export GOOGLE_GENAI_USE_ENTERPRISE=True
```

```javascript
import { GoogleGenAI } from "@google/genai";

const ai = new GoogleGenAI({
  enterprise: true,
  project: process.env.GOOGLE_CLOUD_PROJECT,
  location: process.env.GOOGLE_CLOUD_LOCATION,
});

async function main() {
  const interaction = await ai.interactions.create({
    model: "gemini-3.8-flash",
    input: "Give me a three day event schedule based on YOUR_URL. Also let me know what needs to be taken care of considering weather and commute.",
    tools: [
      { type: "url_context" },
      { type: "google_search" },
    ],
  });

  console.log(interaction.output_text);

  for (const step of interaction.steps) {
    if (step.type === "url_context_result") {
      console.log(step.result);
    }
  }
}

await main();
```

### REST

#### GenerateContent API


在使用任何請求資料之前，請先進行以下替換：

- <var class="edit" scope="GOOGLE_CLOUD_PROJECT" translate="no">GOOGLE_CLOUD_PROJECT</var>: 你的 [專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers).
- <var class="edit" scope="YOUR_URL" translate="no">YOUR_URL</var>: 要擷取上下文的 URL。


HTTP 方法與 URL：

```
POST https://aiplatform.googleapis.com/v1beta1/projects/GOOGLE_CLOUD_PROJECT/locations/global/publishers/google/models/gemini-3.5-flash:generateContent
```


請求 JSON 主體：

```
{
  "contents": [
    {
      "role": "user",
      "parts": [
        {
          "text": "Give me a three day event schedule based on YOUR_URL. Also let me know what needs to taken care of considering weather and commute."
        }
      ]
    }
  ],
  "tools": [
    {
      "url_context": {}
    },
    {
      "google_search": {}
    }
  ]
}
```

如要傳送你的請求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **注意：** 下列指令假設你已使用使用者帳號登入 `gcloud` CLI，方式是執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，或使用會自動為你登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)。你可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來查看目前使用中的帳號。


將請求主體儲存在名為 `request.json` 的檔案中，並執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://aiplatform.googleapis.com/v1beta1/projects/GOOGLE_CLOUD_PROJECT/locations/global/publishers/google/models/gemini-3.5-flash:generateContent"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設你已使用使用者帳號登入 `gcloud` CLI，方式是執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)。你可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來查看目前使用中的帳號。


將請求主體儲存在名為 `request.json` 的檔案中，並執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://aiplatform.googleapis.com/v1beta1/projects/GOOGLE_CLOUD_PROJECT/locations/global/publishers/google/models/gemini-3.5-flash:generateContent" | Select-Object -Expand Content
```

#### Interactions API


在使用任何請求資料之前，請先進行以下替換：

- <var class="edit" scope="GOOGLE_CLOUD_PROJECT" translate="no">GOOGLE_CLOUD_PROJECT</var>: 你的 [專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers).
- <var class="edit" scope="YOUR_URL" translate="no">YOUR_URL</var>: 要擷取上下文的 URL。


HTTP 方法與 URL：

```
POST https://aiplatform.googleapis.com/v1beta1/projects/GOOGLE_CLOUD_PROJECT/locations/global/interactions
```


請求 JSON 主體：

```
{
  "model": "gemini-3.8-flash",
  "input": [
    {
      "type": "user_input",
      "content": [
        {
          "type": "text",
          "text": "Give me a three day event schedule based on YOUR_URL. Also let me know what needs to taken care of considering weather and commute."
        }
      ]
    }
  ],
  "tools": [
    {
      "type": "url_context"
    },
    {
      "type": "google_search"
    }
  ]
}
```

如要傳送你的請求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **注意：** 下列指令假設你已使用使用者帳號登入 `gcloud` CLI，方式是執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，或使用會自動為你登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)。你可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來查看目前使用中的帳號。


將請求主體儲存在名為 `request.json` 的檔案中，並執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://aiplatform.googleapis.com/v1beta1/projects/GOOGLE_CLOUD_PROJECT/locations/global/interactions"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設你已使用使用者帳號登入 `gcloud` CLI，方式是執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)。你可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來查看目前使用中的帳號。


將請求主體儲存在名為 `request.json` 的檔案中，並執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://aiplatform.googleapis.com/v1beta1/projects/GOOGLE_CLOUD_PROJECT/locations/global/interactions" | Select-Object -Expand Content
```

如要進一步瞭解 Grounding with Google Search，請參閱
[總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/overview.md.txt) 頁面。

### 搭配 URL 上下文使用 Web Grounding for Enterprise

如果你有特定的法規遵循需求，或所處產業受到監管（例如醫療、金融或公共部門），可以同時啟用 URL 上下文與 Web Grounding for Enterprise。Web Grounding for Enterprise 使用的網路索引比標準的 Grounding with Google Search 索引更受限，因為它只使用 Google Search 可用內容的子集。

如要進一步瞭解 Web Grounding for Enterprise，請參閱
[Web Grounding for Enterprise](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/web-grounding-enterprise.md.txt) 頁面。

### 依上下文產生的回應

模型的回應是根據它從 URL 擷取的內容產生的。如果模型從 URL 擷取了內容，回應中會包含
`url_context_metadata`。這樣的回應大致如下（為求簡潔，已省略部分回應內容）：

```json
{
  "candidates": [
    {
      "content": {
        "parts": [
          {
            "text": "... \n"
          }
        ],
        "role": "model"
      },
      ...
      "url_context_metadata":
      {
          "url_metadata":
          [
            {
              "retrieved_url": "https://cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/code-execution",
              "url_retrieval_status": <UrlRetrievalStatus.URL_RETRIEVAL_STATUS_SUCCESS: "URL_RETRIEVAL_STATUS_SUCCESS">
            },
            {
              "retrieved_url": "https://cloud.google.com/gemini-enterprise-agent-platform/models/grounding/grounding-with-google-search",
              "url_retrieval_status": <UrlRetrievalStatus.URL_RETRIEVAL_STATUS_SUCCESS: "URL_RETRIEVAL_STATUS_SUCCESS">
            },
          ]
        }
    }
  ]
}
```

如要進一步瞭解這個物件，請參閱
[`UrlContextMetadata`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/GenerateContentResponse.md.txt#UrlContextMetadata) API 參考文件。

### 即時擷取

URL 上下文工具會擷取網頁的即時版本，讓你的資訊保持最新。

> [!NOTE]
> **注意：** 不要在 URL 中放入任何敏感或機密資訊。URL 本身，以及 URL 所指向的頁面、檔案等其中的資料，都會視為 Service Data 處理。URL 上下文工具在擷取資料時會遵守 `robots.txt` 政策。

為了有效率地擷取網頁內容，URL 上下文工具採用兩階段流程，在速度、成本與取得最新資訊之間取得平衡：

1. **索引內容擷取**：這是第一階段。當你提供 URL 時，工具會先嘗試從 Google 龐大且高度最佳化的網路索引中擷取內容。這種方式可以快速存取大量已檢索的網頁。

2. **即時擷取備援**：這是第二階段。如果某個 URL 的內容不在索引中（例如頁面很新、尚未建立索引），工具會自動執行即時擷取。這個備援機制可以直接存取 URL，即時擷取最新版本的內容。

### 安全檢查

系統會對 URL 執行內容審核檢查，確認 URL 符合安全標準。如果你提供的 URL 未通過這項檢查，你會得到 `URL_RETRIEVAL_STATUS_UNSAFE` 的 `url_retrieval_status`。

### Token 數量

輸入 token 數量包括從你在提示詞中指定的 URL 擷取的內容。在模型輸出中，你可以在 `usage_metadata` 物件裡看到你的提示詞與工具使用量的 token 數量。以下為輸出範例：

```python
'usage_metadata': {
  'candidates_token_count': 45,
  'prompt_token_count': 27,
  'prompt_tokens_details': [{'modality': <MediaModality.TEXT: 'TEXT'>,
    'token_count': 27}],
  'thoughts_token_count': 31,
  'tool_use_prompt_token_count': 10309,
  'tool_use_prompt_tokens_details': [{'modality': <MediaModality.TEXT: 'TEXT'>,
    'token_count': 10309}],
  'total_token_count': 10412
  }
```

每個 token 的價格取決於你使用的模型。詳情請參閱
[在 Gemini Enterprise Agent Platform 中建置與部署 AI 模型的成本](https://cloud.google.com/gemini-enterprise-agent-platform/generative-ai/pricing)。

## 支援與不支援的內容類型

URL 上下文工具可以從具有下列內容類型的 URL 中擷取內容：

| **內容** | **類型** |
|---|---|
| 文字 | `text/html` `application/json` `text/plain` `text/xml` `text/css` `text/javascript` `text/csv` `text/rtf` |
| 圖片 | `image/png` `image/jpeg` `image/bmp` `image/webp` |
| PDF | `application/pdf` |

URL 上下文工具不支援下列內容類型：

- 付費牆內容
- YouTube 影片（詳情請參閱 [影片理解](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/video-understanding)。）
- Google Docs 或 Google Sheets 等 Google Workspace 檔案
- 影片與音訊檔案

## 限制

- URL 上下文工具每個請求最多使用 20 個 URL 進行分析。
- 在實驗階段，為獲得最佳結果，請將工具用於標準網頁，而非 YouTube 影片等多媒體內容。