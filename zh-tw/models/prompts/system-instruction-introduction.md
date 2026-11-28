---
title: "系統指示簡介"
original_title: "System instruction introduction"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/system-instruction-introduction"
lastmod: "2026-11-20T00:25:09+00:00"
---

> [!NOTE]
> 如需查看系統指示的範例，請在下列其中一個環境中執行 "Intro to Gemini 3.5 Flash" 筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)Open in Colab](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/gemini/getting-started/intro_gemini_3_5_flash.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)Open in Colab Enterprise](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Fgetting-started%2Fintro_gemini_3_5_flash.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)Open
> in Agent Platform Workbench](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/generative-ai/main/gemini/getting-started/intro_gemini_3_5_flash.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)View on GitHub](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/getting-started/intro_gemini_3_5_flash.ipynb)

本文說明什麼是系統指示，以及撰寫有效系統指示的最佳做法。如需瞭解如何將系統指示加入提示詞，請參閱[使用系統指示](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/system-instructions.md.txt)。

系統指示是模型在處理提示詞之前先行處理的一組指示。建議您使用系統指示，告訴模型您希望它如何行事與回應提示詞。舉例來說，您可以加入要模型扮演的人設、上下文資訊，以及格式指示等內容。

當您希望向模型提供終端使用者看不到也無法變更的資訊時，系統指示特別有用；這能幫助您給予模型額外的上下文以理解工作、提供更客製化的回應，並在使用者與模型的完整互動過程中遵循特定準則。此外，當您想以同一組指示執行多個提示詞時，系統指示也很有幫助。

設定系統指示後，它會套用到整個請求。系統指示包含在提示詞中時，可跨多個使用者與模型的對話回合運作。雖然系統指示與提示詞的內容是分開的，但它們仍是整體提示詞的一部分，因此須遵循標準的資料使用政策。

> [!NOTE]
> **注意：**系統指示能幫助引導模型遵循指示，但無法完全防止越獄或資訊外洩。建議您謹慎看待在系統指示中放入任何敏感資訊。

## 使用情境

一般而言，建議將系統指示用於下列一項或多項用途：

- 定義人設或角色
- 定義輸出格式
- 定義輸出風格與語氣
- 定義工作的目標或規則
- 為提示詞提供額外上下文

### 人設或角色

您可以在系統指示中定義人設或角色，影響模型回應提示詞的方式。

舉例來說，假設您想使用模型協助教導學生如何寫論文。比較一下，當您定義下列角色時，模型回應的差異：

- You are a bot, tasked with teaching college students about how to write a paper about a given subject.
- You are a bot, tasked with helping primary school students about how to write a paper about a given subject.

| 系統指示 | 大學生適用的機器人 | 小學生適用的機器人 |
| System instructions |
|---|---|
| **You are a bot, tasked with teaching college students** about how to write a paper about a given subject. | **You are a bot, tasked with helping primary school students** about how to write a paper about a given subject. |

### 輸出格式

您可以在系統指示中定義輸出格式（例如 Markdown 或 JSON），影響模型格式化其回應的方式。

舉例來說，假設您想使用模型為您的企業彙整顧客評論。比較一下，當您定義下列輸出格式時，模型回應的差異：

- Output your response in JSON. At the very end, outside the JSON object, write 3-5 sentences of advice to the business on how to improve.
- No formatting requirements.

| 系統指示 | JSON | 無格式要求 |
| System instructions |
|---|---|---|
| You are a PR professional for high-end businesses. Follow these instructions, and base your response on the provided User Input. Instructions: - Read through reviews submitted to you. - Summarize the pros and cons of the business based on reviews. **- Output your response in JSON. - At the very end, outside the JSON object, write 3 to 5 sentences of advice to the business on how to improve.** - Keep it concise. - Stick to the facts. - Do not hallucinate. - If there are conflicting opinions, only include the opinion that is recorded the most. - Do not include any irrelevant information. - Do not mention any reviewers by name. | You are a PR professional for high-end businesses. Follow these instructions, and base your response on the provided User Input. Instructions: - Read through reviews submitted to you. - Summarize the pros and cons of the business based on reviews. - Keep it concise. - Stick to the facts. - Do not hallucinate. - If there are conflicting opinions, only include the opinion that is recorded the most. - Do not include any irrelevant information. - Do not mention any reviewers by name. |

### 風格與語氣

您可以在系統指示中定義模型的輸出風格與語氣，例如冗長程度、正式程度與目標閱讀水準，影響模型的回應。

舉例來說，假設您想使用模型為政府倡議撰寫提案。比較一下，當您定義下列語氣時，模型回應的差異：

- Professional
- Casual

| 系統指示 | 專業 | 輕鬆 |
| System instructions |
|---|---|---|
| You are a government proposal writer. You are tasked with producing proposals for future campaigns. Based on the template and user input, provide a proposal for the upcoming campaign. - Do not use the internet. - Keep answers for each section to no more than two sentences. - **Write in a professional tone.** - Provide answers in Markdown format. Proposal template: - The Big Idea: - The Challenge - The Solution - Target Audience - Key Message - Channels - Content Highlights - Expected Results - Why Us - Call to Action | You are a government proposal writer. You are tasked with producing proposals for future campaigns. Based on the template and user input, provide a proposal for the upcoming campaign. - Do not use the internet. - Keep answers for each section to no more than two sentences. - **Write in a casual tone.** - Provide answers in Markdown format. Proposal template: - The Big Idea: - The Challenge - The Solution - Target Audience - Key Message - Channels - Content Highlights - Expected Results - Why Us - Call to Action |

### 目標與規則

您可以在系統指示中定義目標或規則，也就是模型應該做或不應該做的事，影響模型的回應。

舉例來說，假設您想使用模型撰寫 Python 程式碼。比較一下，當您定義下列規則時，模型回應的差異：

- When generating code, make sure to include docstrings explaining the inputs, outputs, and usage of every method.
- Only generate code, do not include any docstrings.

| 系統指示 | Docstrings | 無 docstrings |
| System instructions |
|---|---|---|
| When generating code, make sure to include docstrings explaining the inputs, outputs, and usage of every method. | Only generate code, do not include any docstring. |

### 上下文

您可以在系統指示中加入額外上下文，影響模型回應提示詞的方式。

舉例來說，假設您想使用模型為活動撰寫演講稿。比較一下，當您提供下列上下文時，模型回應的差異：

- Things to include in the speech.
- No extra context.

| 系統指示 | 演講中要包含的內容 | 無額外上下文 |
| System instructions |
|---|---|---|
| Help the user write a speech based on the information provided: - Event - Audience Size - Speaker Information (name, age, etc.) - Speech Tone - Speech Length - Miscellaneous If the user does not provide all of this information, please respond with, "I'm sorry, but I do not have all of the necessary information to create a speech. Please provide the event, audience size, speaker information, tone, length, and any miscellaneous information." **Some general things to include are: - Breaks for pause - An intriguing hook - A closing remark to keep the speech memorable - A joke** | Help the user write a speech based on the information provided: - Event - Audience Size - Speaker Information (name, age, etc.) - Speech Tone - Speech Length - Miscellaneous If the user does not provide all of this information, please respond with, "I'm sorry, but I do not have all of the necessary information to create a speech. Please provide the event, audience size, speaker information, tone, length, and any miscellaneous information." |

## 後續步驟

- 瞭解如何[使用系統指示](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/system-instructions.md.txt)
