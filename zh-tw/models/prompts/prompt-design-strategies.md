---
title: "提示詞設計策略"
original_title: "Prompt design strategies"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/prompt-design-strategies"
lastmod: "2026-11-20T00:25:24+00:00"
---

> [!NOTE]
> 如要查看提示詞設計的範例，
> 請在下列任一環境中執行「Intro to Prompt Design」筆記本：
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

設計提示詞並沒有對錯之分，但有一些常見策略可以影響模型的回應。嚴謹的測試與評估，對於最佳化模型效能仍然至關重要。

大型語言模型 (LLM) 以大量的文字資料訓練，學習語言單位之間的模式與關係。當給予一段文字（提示詞）時，語言模型可以預測接下來可能出現的內容，就像一個精密的自動完成工具。因此，在設計提示詞時，請考量可能影響模型預測後續內容的各種因素。

### 提示詞工程工作流程

提示詞工程是一個由測試驅動的迭代過程，可以提升模型效能。建立提示詞時，重要的是為每個提示詞清楚定義目標與預期成果，並有系統地測試它們，以找出可改善之處。

下圖展示了提示詞工程工作流程：
![提示詞工程工作流程圖](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/prompts/images/workflow.png)

## 如何建立有效的提示詞

提示詞有兩個面向最終會影響其成效：
*內容*與*結構*。

- **內容：**

  為了完成工作，模型需要與該工作相關的所有資訊。這些資訊可以包括指令、範例、上下文資訊等。詳情請參閱 [提示詞的組成要素](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/prompt-design-strategies.md.txt#components-of-a-prompt)。
- **結構：**

  即使提示詞已提供所有必要資訊，賦予資訊結構仍有助於模型解析這些資訊。順序、標籤與分隔符號的使用等因素，都可能影響回應的品質。如需提示詞結構的範例，請參閱
  [範例提示詞範本](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/prompt-design-strategies.md.txt#sample-prompt-template)。

## 提示詞的組成要素

下表列出提示詞的必要與選用組成要素：

| 組成要素 | 說明 | 範例 |
|---|---|---|
| 目標 | 您希望模型達成的事項。請具體說明，並納入任何整體目標。也稱為「mission」或「goal」。 | 您的目標是協助學生處理數學問題，但不直接給他們答案。 |
| 指令 | 逐步說明如何執行當前工作的指令。也稱為「task」、「steps」或「directions」。 | 1. 瞭解問題在問什麼。 2. 瞭解學生卡在哪一步。 3. 針對問題的下一步給予提示。 |
| 選用組成要素 |||
| 系統指令 | 技術性或環境性的指示，可能涉及控制或改變模型在一組工作中的行為。對許多模型 API 而言，系統指令是在專用參數中指定。系統指令適用於 Gemini 2.0 Flash 及後續模型。 | 您是專精於前端介面程式碼呈現的程式設計專家。當我描述想建立的網站元件時，請回傳所需的 HTML 與 CSS。不要為這段程式碼提供說明。另外請提供一些 UI 設計建議。 |
| 角色設定 | 模型所扮演的身分或角色。也稱為「role」或「vision」。 | 您是數學家教，來協助學生完成數學作業。 |
| 限制條件 | 模型在產生回應時必須遵守的限制，包括模型能做與不能做的事。也稱為「guardrails」、「boundaries」或「controls」。 | 不要直接把答案給學生。改為針對解題的下一步給予提示。如果學生完全沒有頭緒，就給他們詳細的解題步驟。 |
| 語氣 | 回應的語氣。您也可以透過指定角色設定來影響風格與語氣。也稱為「style」、「voice」或「mood」。 | 以輕鬆且技術性的方式回應。 |
| 上下文 | 模型執行當前工作時需要參照的任何資訊。也稱為「background」、「documents」或「input data」。 | 學生數學課程計畫的副本。 |
| 少樣本範例 | 針對特定提示詞，回應應呈現的樣貌範例。也稱為「exemplars」或「samples」。 | `input:` 我想計算一個體積為一立方公尺的盒子能裝下多少顆高爾夫球。我已把一立方公尺換算成立方公分，再除以一顆高爾夫球的體積（立方公分），但系統說我的答案是錯的。 `output:` 高爾夫球是球體，無法以完美的效率裝入空間。您的計算考量了球體的最大填充效率。 |
| 推理步驟 | 要求模型說明其推理過程。這有時能改善模型的推理能力。也稱為「thinking steps」。 | 逐步說明您的推理過程。 |
| 回應格式 | 您希望回應呈現的格式。例如，您可以要求模型以 JSON、表格、Markdown、段落、項目符號清單、關鍵字、電梯簡報等形式輸出回應。也稱為「structure」、「presentation」或「layout」。 | 以 Markdown 格式呈現您的回應。 |
| 回顧 | 在提示詞結尾簡要重述提示詞的重點，尤其是限制條件與回應格式。 | 不要洩漏答案，改為提供提示。一律以 Markdown 格式呈現您的回應。 |
| 保障措施 | 讓問題扣合 bot 的任務。也稱為「safety rules」。 | N/A |

視手邊的具體工作而定，您可以選擇納入或排除部分選用組成要素。您也可以調整組成要素的順序，看看會如何影響回應。

## 範例提示詞範本

下列提示詞範本展示了一個結構良好的提示詞可能呈現的樣貌：

|---|
| **Sample prompt template:** ``` <OBJECTIVE_AND_PERSONA> You are a [insert a persona, such as a "math teacher" or "automotive expert"]. Your task is to... </OBJECTIVE_AND_PERSONA> <INSTRUCTIONS> To complete the task, you need to follow these steps: 1. 2. ... </INSTRUCTIONS> --- Optional Components --- <CONSTRAINTS> Dos and don'ts for the following aspects 1. Dos 2. Don'ts </CONSTRAINTS> <CONTEXT> The provided context </CONTEXT> <OUTPUT_FORMAT> The output format must be 1. 2. ... </OUTPUT_FORMAT> <FEW_SHOT_EXAMPLES> Here we provide some examples: 1. Example #1 Input: Thoughts: Output: ... </FEW_SHOT_EXAMPLES> <RECAP> Re-emphasize the key aspects of the prompt, especially the constraints, output format, etc. </RECAP> ``` |

## 最佳做法

提示詞設計最佳做法包括下列項目：

- [提供清楚且具體的指令](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/clear-instructions.md.txt)
- [納入少樣本範例](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/few-shot-examples.md.txt)
- [加入上下文資訊](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/contextual-information.md.txt)
- [使用系統指令](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/system-instructions.md.txt)
- [結構化提示詞](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/structure-prompts.md.txt)
- [指示模型說明其推理過程](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/explain-reasoning.md.txt)
- [拆解複雜工作](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/break-down-prompts.md.txt)
- [嘗試不同的參數值](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/adjust-parameter-values.md.txt)
- [提示詞迭代策略](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/prompt-iteration.md.txt)

## 提示詞健康檢查清單

如果提示詞的表現不如預期，請使用下列清單找出潛在問題並改善提示詞的效能。

### 寫作問題

- **錯字：** 檢查定義工作的關鍵字（例如 *sumarize*，正確應為 *summarize*）、技術術語或實體名稱，因為拼寫錯誤可能導致效能不佳。
- **文法：** 如果句子難以解析、含有連綴片段、主詞與動詞不一致，或結構上感覺彆扭，模型可能無法正確理解提示詞。
- **標點符號：** 檢查逗號、句號、引號及其他分隔符號的使用，因為不正確的標點可能導致模型誤解提示詞。
- **使用未定義的術語：** 避免把領域專屬術語、縮寫或首字母縮略字當作具有普遍意義來使用，除非它們已在提示詞中明確定義。
- **清晰度：** 如果您自己都對範圍、要採取的具體步驟或隱含的假設感到疑惑，這個提示詞很可能不夠清楚。
- **模糊性：** 避免使用缺乏具體、可衡量定義的主觀或相對限定詞。改為提供客觀的限制條件（例如「寫出 3 句以內的摘要」，而不是「寫一份簡短的摘要」）。
- **缺少關鍵資訊：** 如果工作需要特定文件、公司政策、使用者歷史紀錄或資料集的知識，請確保這些資訊已明確納入提示詞中。
- **用詞不佳：** 檢查提示詞是否有不必要的複雜、含糊或冗長措辭，因為這可能讓模型感到困惑。
- **二次審查：** 如果模型持續表現不佳，請請另一位人員審查您的提示詞。

### 指令與範例的問題

- **過度操縱：** 從提示詞中移除核心工作以外、試圖以情感訴求、奉承或人為壓力影響效能的文字。第一代基礎模型在某些情況下，確實會因「如果你答錯了，將會發生非常糟糕的事」這類指令而有所改善，但基礎模型的效能不會再因此提升，在許多情況下反而會變差。
- **指令與範例相互衝突：** 審查提示詞，檢查指令之間、或指令與範例之間是否有邏輯矛盾或不一致之處，以此確認。
- **指令與範例冗餘：** 通讀提示詞與範例，看看同一指令或概念是否以略微不同的方式重複陳述多次，卻沒有增加新的資訊或細微差別。
- **指令與範例不相關：** 檢查所有指令與範例是否都是核心工作所必需的。如果某個指令或範例移除後不會削弱模型執行核心工作的能力，它可能就是不相關的。
- **使用[「少樣本」](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/few-shot-examples.md.txt)
  範例：** 如果工作複雜、需要特定格式，或語氣細膩，請確保有具體且具說明性的範例，展示範例輸入與對應的輸出。
- **缺少輸出格式規格：** 避免讓模型猜測輸出的結構；改為使用清楚、明確的指令指定格式，並在少樣本範例中展示輸出結構。
- **缺少角色定義：** 如果您要請模型扮演特定角色，請確保該角色已在系統指令中定義。

### 提示詞與系統設計問題

- **工作規格不足：** 確保提示詞的指令為處理邊界情況與意外輸入提供了清楚的路徑，並提供處理缺失資料的指令，而不是假設插入的資料永遠存在且格式良好。
- **工作超出模型能力：** 避免使用要求模型執行其已知根本限制所在工作的提示詞。
- **工作過多：** 如果提示詞要求模型在單次處理中執行多個不同的認知動作（例如 1. 摘要、2. 擷取實體、3. 翻譯、4. 起草電子郵件），它很可能想一次完成太多事。請將這些請求拆成各自獨立的提示詞。
- **非標準資料格式：** 當模型輸出必須是機器可讀的，或必須遵循特定格式時，請使用 JSON、XML、Markdown 或 YAML 等可由常見程式庫解析的廣泛認可標準。如果您的使用情境需要非標準格式，可以考慮請模型先輸出為常見格式，再使用程式碼轉換輸出。
- **思維鏈 (CoT) 順序不正確：** 避免提供這類範例：在模型完成逐步推理之前，就先產生最終的結構化答案。\\
- **Thinking 與 Reasoning：** 如果您使用 [Thinking](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/thinking.md.txt)，請試著不要在提示詞中提供模型應如何逐步推理的指令。改為測試仰賴 Thinking，看看 Thinking 產生的逐步推理是否比您明確的逐步推理指令更能改善效能。
- **內部參照相互衝突：** 避免撰寫具有非線性邏輯或條件式的提示詞，要求模型從提示詞多個不同位置拼湊零散的指令。
- **提示詞注入風險：** 檢查插入提示詞的不受信任使用者輸入周圍是否有明確的保障措施，因為這可能是重大的安全風險。

## 後續步驟

- 瞭解如何使用 [Gemini Enterprise Agent Platform 提示詞最佳化工具 (Preview)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/prompt-optimizer.md.txt)，為 [Google 模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/google-models.md.txt) 最佳化提示詞。
- 瞭解[負責任 AI 最佳做法與 Agent Platform 的安全篩選器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/responsible-ai.md.txt)。
