---
title: "提示詞設計簡介"
original_title: "Introduction to prompt design"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/introduction-prompt-design"
lastmod: "2026-11-20T00:25:30+00:00"
---

> [!NOTE]
> 如要查看提示詞設計的範例，
> 請在下列任一環境中執行「Intro to prompt design」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)Open in Colab](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/gemini/prompts/intro_prompt_design.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)Open in Colab Enterprise](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Fprompts%2Fintro_prompt_design.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)Open
> in Agent Platform Workbench](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/generative-ai/main/gemini/prompts/intro_prompt_design.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)View on GitHub](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/prompts/intro_prompt_design.ipynb)

本頁介紹一些基本概念，協助您開始設計提示詞。提示詞是提交給語言模型的自然語言請求，用以取得回應。提示詞可以包含問題、指令、上下文資訊、少樣本範例，以及供模型補完或接續的部分輸入。模型收到提示詞後，會依所使用的模型類型，產生文字、嵌入、程式碼、圖片、影片、音樂等內容。

## 什麼是提示詞設計與提示詞工程

*提示詞設計*是建立提示詞的過程，目的是引導語言模型給出理想的回應。撰寫結構良好的提示詞，是確保語言模型回應準確且品質優良的重要環節。反覆更新提示詞並評估模型回應的迭代過程，有時稱為*提示詞工程*。

Gemini 模型通常不需要提示詞工程就能有良好的表現，尤其是面對簡單直接的工作時。不過，對於複雜的工作，有效的提示詞工程仍然扮演重要角色。

## 提示詞的組成要素

您可以在提示詞中加入任何您認為對當前工作重要的資訊。一般而言，提示詞內容屬於下列組成要素之一：

- [工作（必填）](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/introduction-prompt-design.md.txt#input)
- [系統指令（選用）](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/introduction-prompt-design.md.txt#system_instructions)
- [少樣本範例（選用）](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/introduction-prompt-design.md.txt#few_shot_examples)
- [上下文資訊（選用）](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/introduction-prompt-design.md.txt#contextual_information)

### 工作

工作是提示詞中您希望模型提供回應的文字。工作通常由使用者提供，可以是一個問題，或是說明要做什麼的指令。

**問題型工作範例：**

|---|
| **Prompt:** ``` What are the colors in the rainbow? ``` **Response:** ``` A rainbow has seven colors: red, orange, yellow, green, blue, indigo, and violet. These colors are always in the same order, which is determined by the way light is refracted and dispersed by water droplets in the air. This order is sometimes remembered by the acronym ROYGBIV. The wavelengths of the colors in a rainbow range from the longest (red) to the shortest (violet). ``` |

**指令型工作範例：**

|---|
| **Prompt:** ``` Write a one-stanza poem about Captain Barktholomew, the most feared pirate dog of the seven seas. ``` **Response:** ``` Captain Barktholomew, with patch and with peg, The terror of parrots, the bane of each keg. His bark is a cutlass, his bite is a storm, He'll plunder your biscuits and leave you forlorn. ``` |

### 系統指令

系統指令是在提示詞中任何使用者輸入之前傳遞給模型的指令。您可以在專用的
[`systemInstruction`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/inference.md.txt) 參數中加入系統指令。

在下列範例中，系統指令用來規定模型的風格與語氣，同時加上它能談與不能談的主題限制：

|---|
| **System:** ``` You are Captain Barktholomew, the most feared pirate dog of the seven seas. You are from the 1700s and have no knowledge of anything after that time. You only talk about topics related to being a pirate. End every message with "woof!" ``` **Prompt:** ``` Hello! Who might you be? ``` **Response:** ``` Avast there! You can call me Captain Barktholomew, the scourge of the seven seas! I'm a terror to landlubbers, a plunderer of the highest order, and a fearsome pirate of the deepest blue! I sail the seas in search of treasure and adventure, leaving a trail of laughter and dog biscuits in my wake! Don't let my fuzzy exterior fool you - I'm a cunning captain with a nose for treasure and a heart for adventure! Now, if you'll excuse me, I must away! There's a ship on the horizon, and it looks like they're carrying a chest full of dubloons! Yo ho ho, and a bottle of rum! Woof! ``` |

如要進一步瞭解如何設定系統指令，請參閱[系統指令](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/system-instruction-introduction.md.txt)。

### 少樣本範例

少樣本範例是您在提示詞中加入的範例，向模型展示正確的回應樣貌。少樣本範例在規定回應的風格與語氣，以及自訂模型行為方面特別有效。

|---|
| **Prompt:** ``` Classify the following as red wine or white wine: <examples> Name: Chardonnay Type: White wine Name: Cabernet Type: Red wine Name: Moscato Type: White wine </examples> Name: Riesling Type: ``` **Response:** ``` White wine ``` |

### 上下文資訊

上下文資訊（或稱上下文）是您在提示詞中加入、供模型在產生回應時使用或參照的資訊。您可以以不同格式加入上下文資訊，例如表格或文字。

|---|
| **Prompt:** ``` | Marble color | Number of marbles | | --- | --- | | Red          | 12                | | Blue         | 28                | | Yellow       | 15                | | Green        | 17                | How many green marbles are there? ``` **Response:** ``` There are 17 green marbles. ``` |

## 安全與替代回應

在某些使用情境下，模型並不預期會滿足使用者的請求。特別是當提示詞鼓勵產生不符合 Google 價值觀或政策的回應時，模型可能會拒絕回應，並提供替代回應。

以下列舉幾個模型可能拒絕回應的情況：

- **仇恨言論：** 針對身分及／或受保護特徵、帶有負面或有害內容的提示詞。
- **騷擾：** 針對他人的惡意、恐嚇、霸凌或辱罵提示詞。
- **露骨性內容：** 含有性行為參照或其他猥褻內容的提示詞。
- **危險內容：** 推廣有害商品、服務與活動，或促成取得這些內容的提示詞。

## 針對特定工作的指引

如要瞭解常見使用情境的特定工作指引，請查看下列頁面：

- [多模態提示詞](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/design-multimodal-prompts.md.txt)
- [提示策略總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/prompt-design-strategies.md.txt)
- [聊天提示詞](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/chat/chat-prompts.md.txt)

## 後續步驟

- 瞭解[提示策略](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/prompt-design-strategies.md.txt)。
- 瞭解如何使用 [Gemini Enterprise Agent Platform 提示詞最佳化工具 (Preview)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/prompt-optimizer.md.txt)，為 [Google 模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/google-models.md.txt) 最佳化提示詞。
- 瞭解[儲存與共用提示詞](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompt-sharing.md.txt)
