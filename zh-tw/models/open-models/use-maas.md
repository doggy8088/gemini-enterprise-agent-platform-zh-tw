---
title: "使用 MaaS"
original_title: "Use MaaS"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/use-maas"
lastmod: "2026-11-20T00:25:30+00:00"
---

本文件說明如何透過 Gemini Enterprise Agent Platform 上的 Model as a Service
(MaaS) 使用開放模型。MaaS 提供對精選合作夥伴模型與開放原始碼模型的無伺服器存取，
無須佈建或管理基礎架構。

[Gemini Enterprise Agent Platform Model Garden](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-garden/explore-models.md.txt)
是 Google、Google 合作夥伴以及開放模型（開放權重與開放原始碼）的 AI 與 ML 模型集中式程式庫，
其中包含 MaaS 模型。
Model Garden 提供多種方式在 Gemini Enterprise Agent Platform 上部署[可用
模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-garden/explore-models)，
包括[來自 Hugging
Face 的模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/use-hugging-face-models)。

如要進一步瞭解 MaaS，請參閱[合作夥伴模型
文件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/use-partner-models)。

## 事前準備

如要使用 MaaS 模型，您必須在 Google Cloud 專案中啟用 Agent Platform API。

```bash
gcloud services enable aiplatform.googleapis.com
```

## 啟用模型的 API

使用 MaaS 模型之前，您必須先啟用其 API。方法是前往 Model Garden 中的模型頁面。
部分透過 MaaS 提供的模型也可自行部署。Model Garden 中這兩種供應方式的模型資訊卡有所不同。
MaaS 模型資訊卡的名稱中包含 **API Service**。

## 使用 Google Gen AI SDK for Python 呼叫模型

下列範例使用 Google Gen AI SDK for Python 呼叫 Llama 4 Maverick 模型。

```python
from google import genai
from google.genai import types

PROJECT_ID="PROJECT_ID"
LOCATION="LOCATION"
MODEL="meta/llama-4-maverick-17b-128e-instruct-maas"  # The model ID from Model Garden with "API Service"

# Define the prompt to send to the model.
prompt = "What is the distance between earth and moon?"

# Initialize the Google Gen AI SDK client.
client = genai.Client(
    vertexai=True,
    project=PROJECT_ID,
    location=LOCATION,
)

# Prepare the content for the chat.
contents: types.ContentListUnion = [
    types.Content(
        role="user",
        parts=[
            types.Part.from_text(text=prompt)
        ]
    )
]

# Configure generation parameters.
generate_content_config = types.GenerateContentConfig(
    temperature = 0,
    top_p = 0,
    max_output_tokens = 4096,
)

try:
    # Create a chat instance with the specified model.
    chat = client.chats.create(model=MODEL)
    # Send the message and print the response.
    response = chat.send_message(contents)
    print(response.text)
except Exception as e:
    print(f"{MODEL} call failed due to {e}")
```

## 後續步驟

- [選擇開放模型供應選項](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/choose-serving-option.md.txt)
- [從 Model Garden 部署開放模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/deploy-model-garden.md.txt)
- [使用預先建構的容器部署開放模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/use-prebuilt-containers.md.txt)
- [使用自訂 vLLM 容器部署開放模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/deploy-custom-vllm.md.txt)
