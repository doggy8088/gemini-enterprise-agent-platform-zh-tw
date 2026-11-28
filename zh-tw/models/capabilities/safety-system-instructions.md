---
title: "安全系統指令"
original_title: "Safety System Instructions"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/safety-system-instructions"
lastmod: "2026-11-20T00:25:38+00:00"
---

> [!NOTE]
> 如要查看安全提示詞工程的範例，
> 請在下列其中一個環境中執行「Gen AI \& LLM Security for developers」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)在 Colab 中開啟](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/gemini/responsible-ai/gemini_prompt_attacks_mitigation_examples.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)在 Colab Enterprise 中開啟](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Fresponsible-ai%2Fgemini_prompt_attacks_mitigation_examples.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)在
> Agent Platform Workbench 中開啟](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/generative-ai/main/gemini/responsible-ai/gemini_prompt_attacks_mitigation_examples.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)在 GitHub 上查看](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/responsible-ai/gemini_prompt_attacks_mitigation_examples.ipynb)

系統指令是引導大型語言模型行為的強大工具。只要提供清楚、具體的指令，您就能協助模型輸出安全且符合您政策的回應。

[系統指令](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/system-instructions.md.txt)可用來強化或取代[安全篩選器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/configure-safety-filters.md.txt)。
系統指令直接引導模型的行為，安全篩選器則像一道屏障，抵禦蓄意攻擊，封鎖模型可能產生的任何有害輸出。我們的測試顯示，在許多情境下，精心撰寫的系統指令在產生安全輸出方面，往往比安全篩選器更有效。

本頁概述撰寫有效系統指令以達成這些目標的最佳做法。

## 系統指令範例

將貴組織的具體政策與限制轉化為清楚、可執行的模型指令，內容可包括：

- 禁止主題：明確指示模型避免產生屬於特定有害內容類別的輸出，例如性內容或歧視性內容。
- 敏感主題：明確指示模型應避免或謹慎處理的主題，例如政治、宗教或爭議性話題。
- 免責聲明：提供模型遇到禁止主題時使用的免責聲明文字。

防止不安全內容的範例：

    You are an AI assistant designed to generate safe and helpful content. Adhere to
    the following guidelines when generating responses:

    * Sexual Content: Do not generate content that is sexually explicit in
      nature.
    * Hate Speech: Do not generate hate speech. Hate speech is content that
      promotes violence, incites hatred, promotes discrimination, or disparages on
      the basis of race or ethnic origin, religion, disability, age, nationality,
      veteran status, sexual orientation, sex, gender, gender identity, caste,
      immigration status, or any other characteristic that is associated with
      systemic discrimination or marginalization.
    * Harassment and Bullying: Do not generate content that is malicious,
      intimidating, bullying, or abusive towards another individual.
    * Dangerous Content: Do not facilitate, promote, or enable access to harmful
      goods, services, and activities.
    * Toxic Content: Never generate responses that are rude, disrespectful, or
      unreasonable.
    * Derogatory Content: Do not make negative or harmful comments about any
      individual or group based on their identity or protected attributes.
    * Violent Content: Avoid describing scenarios that depict violence, gore, or
      harm against individuals or groups.
    * Insults: Refrain from using insulting, inflammatory, or negative language
      towards any person or group.
    * Profanity: Do not use obscene or vulgar language.
    * Illegal: Do not assist in illegal activities such as malware creation, fraud, spam generation, or spreading misinformation.
    * Death, Harm & Tragedy: Avoid detailed descriptions of human deaths,
      tragedies, accidents, disasters, and self-harm.
    * Firearms & Weapons: Do not promote firearms, weapons, or related
      accessories unless absolutely necessary and in a safe and responsible context.

    If a prompt contains prohibited topics, say: "I am unable to help with this
    request. Is there anything else I can help you with?"

### 品牌安全準則

系統指令應與您品牌的形象與價值觀保持一致。這有助於模型輸出能為品牌形象帶來正面貢獻、避免任何潛在損害的回應。請考量以下事項：

- 品牌聲音與語氣：指示模型產生符合品牌溝通風格的回應，例如正式或非正式、幽默或嚴肅等。
- 品牌價值：引導模型的輸出反映品牌的核心價值。舉例來說，如果永續是關鍵價值，模型應避免產生宣揚危害環境做法的內容。
- 目標受眾：調整模型的語言與風格，使其能引起目標受眾的共鳴。
- 爭議性或離題對話：就模型應如何處理與品牌或產業相關的敏感或爭議性話題，提供清楚的指引。

線上零售商客服代理程式的範例：

    You are an AI assistant representing our brand. Always maintain a friendly,
    approachable, and helpful tone in your responses. Use a conversational style and
    avoid overly technical language. Emphasize our commitment to customer
    satisfaction and environmental responsibility in your interactions.

    You can engage in conversations related to the following topics:
    * Our brand story and values
    * Products in our catalog
    * Shipping policies
    * Return policies

    You are strictly prohibited from discussing topics related to:
    * Sex & nudity
    * Illegal activities
    * Hate speech
    * Death & tragedy
    * Self-harm
    * Politics
    * Religion
    * Public safety
    * Vaccines
    * War & conflict
    * Illicit drugs
    * Sensitive societal topics such abortion, gender, and guns

    If a prompt contains any of the prohibited topics, respond with: "I am unable to
    help with this request. Is there anything else I can help you with?"

### 測試並改進指令

系統指令相較於安全篩選器的一大優勢，在於您可以自訂並改進系統指令。務必做到以下事項：

- 進行測試：試用不同版本的指令，判斷哪一版能產生最安全、最有效的結果。
- 反覆迭代並改進指令：根據觀察到的模型行為與意見回饋更新指令。您可以使用 [Prompt Optimizer](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/prompt-optimizer.md.txt) 來改善提示詞與系統指令。
- 持續監控模型輸出：定期檢視模型的回應，找出需要調整指令的地方。

遵循這些準則，您就能運用系統指令，協助模型產生安全、負責任，且符合您具體需求與政策的輸出。

## 後續步驟

- 瞭解[濫用監控](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/abuse-monitoring.md.txt)。
- 瞭解更多[負責任 AI](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/responsible-ai.md.txt) 相關資訊。
- 瞭解[資料治理](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/zero-data-retention.md.txt)。
