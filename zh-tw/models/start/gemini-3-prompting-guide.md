---
title: "Gemini 3 提示詞指南"
original_title: "Gemini 3 Prompting Guide"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start/gemini-3-prompting-guide"
lastmod: "2026-09-16T08:23:38+00:00"
---

> [!NOTE]
> To see an example of Gemini 3.1 Pro,
> run the "Intro to Gemini 3.1 Pro" notebook in one of the following
> environments:
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)Open in Colab](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/gemini/getting-started/intro_gemini_3_1_pro.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)Open in Colab Enterprise](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Fgetting-started%2Fintro_gemini_3_1_pro.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)Open
> in Agent Platform Workbench](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/generative-ai/main/gemini/getting-started/intro_gemini_3_1_pro.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)View on GitHub](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/getting-started/intro_gemini_3_1_pro.ipynb)

提示詞是使用任何 Gemini 模型的重要環節，而 Gemini 3 模型的新功能可以透過提示詞來協助解決複雜問題並完成其他任務，例如解讀大量文字、解決複雜的數學問題，甚至建立圖片和影片。

本指南提供多種提示詞策略，協助您在 Gemini Enterprise Agent Platform 上針對各種使用情境充分發揮 Gemini 3 的能力。

## Temperature 調整

對於 Gemini 3，我們強烈建議將 temperature 參數維持在預設值 `1.0`。

Gemini 3 的推理能力已針對預設的 temperature 設定最佳化，調整 temperature 不一定能帶來好處。變更 temperature（將其設為小於 `1.0`）可能導致非預期行為、迴圈或效能下降，特別是在複雜的數學或推理任務中。

## 提示詞策略

以下各節說明多種可搭配 Gemini 3 模型使用的提示詞策略。

### 降低回應延遲

若要獲得延遲更低的回應，請嘗試將思考層級設為 `LOW`，並使用 `think silently` 之類的系統指令。

### 區分推論與外部資訊

在某些情況下，提供 `do not infer` 或 `do not guess` 之類開放式的系統指令，可能會導致模型過度聚焦於該指令，無法執行基本的邏輯或算術，或無法綜合文件中不同部分所找到的資訊。

與其使用大範圍的全面否定限制，不如明確告訴模型，要使用所提供的額外資訊或上下文進行推論，並避免使用外部知識。

#### 範例

    What was the profit? Do not infer.

這項指令沒有效果，因為 `do not infer` 指令的範圍太廣。

    You are expected to perform calculations and logical deductions based strictly
    on the provided text. Do not introduce external information.

在此，指令清楚表明模型應使用所提供的上下文進行計算與推理。

### 使用分步驗證

當模型遇到它沒有足夠資訊的主題（例如某個冷門地點），或被要求執行它不具備能力的操作（例如存取特定的即時 URL）時，它可能會產生看似合理但不正確的資訊，試圖滿足請求。

為了避免這種情況，請將提示詞拆成兩個步驟：先驗證資訊或預期的能力是否存在，再根據該資訊或能力產生答案。

#### 範例

    Verify with high confidence if you're able to access the New York Times home page.
    If you cannot verify, state 'No Info' and STOP. If verified, proceed to generate
    a response.

    Query: Summarize the headlines from The New York Times today.

### 組織重要資訊與限制

在處理足夠複雜的請求時，如果否定限制（關於不要做什麼的具體指令）或格式或數量限制（例如字數等指令）出現在提示詞太前面，模型可能會忽略它們。

為了減輕這個問題，請將您的核心請求與最關鍵的限制放在指令的最後一行。特別是，否定限制應放在指令的結尾。結構良好的提示詞可能如下所示：

- \[Context and source material\]
- \[Main task instructions\]
- \[Negative, formatting, and quantitative constraints\]

### 使用角色設定

模型在設計上會認真看待被指派的角色設定，有時會為了維持對所描述角色設定的遵循而忽略指令。使用角色設定搭配提示詞時，請檢視指派給模型的角色設定，並避免含糊不清的情境。

#### 範例

    You are a data extractor. You are forbidden from clarifying, explaining, or
    expanding terms. Output text exactly as it appears. Do not explain why.

### 維持接地

模型可能會使用自己的知識來回答您的提示詞，這可能與所提供的任何上下文相衝突。雖然模型在設計上力求提供協助，但如果您提供與現實世界事實相矛盾的假設情境（例如以 `Crabs are fictional and have never existed.` 之類的上下文進行提示），模型可能會回到其訓練資料，而不是您的提示詞，以便讓您的請求與其既有資訊保持一致。

如果您需要在未接地於現實世界資訊的上下文中工作，請明確說明所提供的上下文是目前工作階段唯一的真實來源。

#### 範例

    You are a strictly grounded assistant limited to the information provided in the
    User Context. In your answers, rely **only** on the facts that are directly
    mentioned in that context. You must **not** access or utilize your own knowledge
    or common sense to answer. Do not assume or infer from the provided facts;
    simply report them exactly as they appear. Your answer must be factual and
    fully truthful to the provided text, leaving absolutely no room for speculation
    or interpretation. Treat the provided context as the absolute limit of truth;
    any facts or details that are not directly mentioned in the context must be
    considered **completely untruthful** and **completely unsupported**. If the
    exact answer is not explicitly written in the context, you must state that the
    information is not available.

### 綜合多個資訊來源

當資訊在某個上下文來源的多個地方呈現時，模型有時會在第一次找到相關匹配後，就停止處理其他資訊。

在處理大型資料集時，例如整本書、程式碼集或長影片，請將您的具體指令或問題放在提示詞的結尾、資料上下文之後。您也可以用 `Based on the entire document above...` 之類的措辭作為問題的開頭，將模型的推理錨定在所提供的資料上。

#### 範例指令

    Based on the entire document above, provide a comprehensive answer. Synthesize
    all relevant information from the text that pertains to the question's scenario.

### 引導輸出詳盡程度

Gemini 3 模型預設較不冗長，設計上優先提供直接且有效率的答案。

如果您的使用情境需要更具對話性的角色設定，您必須在提示詞中明確引導模型變得更健談。

#### 範例指令

    Explain this as a friendly, talkative assistant.

## 後續步驟

- 試用 [Intro to Gemini 3.1 Pro](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/getting-started/intro_gemini_3_1_pro.ipynb) 筆記本教學。
- 瞭解 [Function calling](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/function-calling)。
- 瞭解 [Thinking](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/thinking)。
