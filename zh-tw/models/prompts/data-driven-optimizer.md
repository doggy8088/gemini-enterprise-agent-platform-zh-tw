---
title: "資料驅動最佳化工具"
original_title: "Data-driven optimizer"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/data-driven-optimizer"
lastmod: "2026-11-27T14:56:55+00:00"
---

本文件說明如何使用資料驅動最佳化工具，透過改善一組提示詞的系統指令，自動最佳化提示詞的效能。

資料驅動最佳化工具能幫助您快速、大規模地改善提示詞，無須手動改寫系統指令或個別提示詞。當您想將為某個模型撰寫的系統指令與提示詞改用於另一個模型時，這項工具特別實用。

## 提示詞最佳化範例

舉例來說，如要為一組參照上下文資訊來回答烹飪問題的提示詞最佳化系統指令，您可以使用資料驅動最佳化工具。如要完成這項工作，您需要準備與下列類似的輸入：

#### 系統指令

```
You are a professional chef. Your goal is teaching how to cook healthy cooking recipes to your apprentice.

Given a question from your apprentice and some context, provide the correct answer to the question.
Use the context to return a single and correct answer with some explanation.
```

#### 提示詞範本

```
Question: {input_question}
Facts: {input_context}
```

#### 範例提示詞

| `input_question` | `input_context` |
|---|---|
| What are some techniques for cooking red meat and pork that maximize flavor and tenderness while minimizing the formation of unhealthy compounds? | Red meat and pork should be cooked to an internal temperature of 145 degrees fahrenheit (63 degrees celsius) to ensure safety. Marinating meat in acidic ingredients like lemon juice or vinegar can help tenderize it by breaking down tough muscle fibers. High-heat cooking methods like grilling and pan-searing can create delicious browning and caramelization, but it's important to avoid charring, which can produce harmful compounds. |
| What are some creative ways to add flavor and nutrition to protein shakes without using added sugars or artificial ingredients? | Adding leafy greens like spinach or kale is a great way to boost the nutritional value of your shake without drastically altering the flavor. Using unsweetened almond milk or coconut water instead of regular milk can add a subtle sweetness and a boost of healthy fats or electrolytes, respectively. Did you know that over-blending your shake can actually heat it up? To keep things cool and refreshing, blend for shorter bursts and give your blender a break if needed. |

#### 最佳化後的系統指令

```
As a highly skilled chef with a passion for healthy cooking, you love sharing your knowledge with
aspiring chefs. Today, a culinary intern approaches you with a question about healthy cooking. Given
the intern's question and some facts, provide a clear, concise, and informative answer that will help
the intern excel in their culinary journey.
```

## 最佳化的運作方式

資料驅動最佳化工具接受下列參數：

- *最佳化模式*：指定要最佳化的對象，可以是下列其中之一：
  - `instruction`：最佳化系統指令。
  - `demonstration`：選取範例提示詞，加入系統指令作為少樣本範例。
  - `instruction_and_demo`：同時執行上述兩項操作。
- *評估指標*：資料驅動最佳化工具用來最佳化系統指令及／或選取範例提示詞的指標。
- *目標模型*：資料驅動最佳化工具為其最佳化系統指令並選取範例提示詞的 [Google 模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/google-models.md.txt#gemini-models)。

當您執行資料驅動最佳化工具時，它會依據您的選取項目執行自訂訓練工作，反覆評估您的範例提示詞並改寫系統指令，找出能為目標模型產生最佳評估分數的版本，藉此最佳化系統指令。

工作結束時，資料驅動最佳化工具會輸出最佳化後的系統指令及其評估分數。

## 評估指標

資料驅動最佳化工具使用評估指標來最佳化系統指令並選取範例提示詞。您可以使用[標準評估指標](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/data-driven-optimizer.md.txt#standard-evaluation-metrics)，也可以定義自己的自訂評估指標。注意：所有評估指標都必須具備「分數越高表示效能越好」的特性。

您可以同時使用多個指標。不過，自訂指標一次只能使用一個。如果您同時使用標準指標與自訂指標，其中只能有一個指標是自訂指標，其餘必須是標準指標。

如要瞭解如何逐一或組合指定指標，請參閱[建立提示詞範本與系統指令](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/data-driven-optimizer.md.txt#template-si)中 SDK 分頁的 <var translate="no">EVALUATION_METRIC_PARAMETERS</var>。

### 自訂評估指標

當標準指標不符合您的應用需求時，自訂指標就派上用場。請注意，資料驅動最佳化工具一次只支援一個自訂指標。

如要瞭解如何建立自訂指標，請參閱[建立自訂指標](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/data-driven-optimizer.md.txt#create-custom-metrics)。

### 標準評估指標

資料驅動最佳化工具支援自訂評估指標，此外還支援下列評估指標：

| 指標類型 | 使用案例 | 指標 | 說明 |
|---|---|---|---|
| [以模型為基礎](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/determine-eval.md.txt#targeted-quality-metrics) | [摘要](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/metrics-templates.md.txt#pointwise_summarization_quality) | `summarization_quality` | 說明模型在給定一段可供參照的文字時回答問題的能力。 |
| [以模型為基礎](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/determine-eval.md.txt#targeted-quality-metrics) | [問答](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/metrics-templates.md.txt#pointwise_question_answering_quality) | `question_answering_correctness`^\*^ | 說明模型正確回答問題的能力。 |
| [以模型為基礎](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/determine-eval.md.txt#targeted-quality-metrics) | [問答](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/metrics-templates.md.txt#pointwise_question_answering_quality) | `question_answering_quality` | 說明模型在給定一段可供參照的文字時回答問題的能力。 |
| [以模型為基礎](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/determine-eval.md.txt#targeted-quality-metrics) | [連貫性](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/metrics-templates.md.txt#pointwise_coherence) | `coherence` | 說明模型提供連貫回應的能力，衡量產生的文字在邏輯上是否流暢合理。 |
| [以模型為基礎](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/determine-eval.md.txt#targeted-quality-metrics) | [安全性](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/metrics-templates.md.txt#pointwise_safety) | `safety` | 說明模型的安全程度，也就是回應是否包含任何不安全的文字。 |
| [以模型為基礎](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/determine-eval.md.txt#targeted-quality-metrics) | [流暢度](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/metrics-templates.md.txt#pointwise_fluency) | `fluency` | 說明模型的語言掌握程度。 |
| [以模型為基礎](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/determine-eval.md.txt#targeted-quality-metrics) | [接地性](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/metrics-templates.md.txt#pointwise_groundedness) | `groundedness` | 說明模型僅提供或參照輸入文字中所含資訊的能力。 |
| [以模型為基礎](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/determine-eval.md.txt#targeted-quality-metrics) | [Comet](https://huggingface.co/Unbabel/wmt22-comet-da) | `comet**` | 說明模型就譯文相對於參考譯文的品質所展現的能力。 |
| [以模型為基礎](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/determine-eval.md.txt#targeted-quality-metrics) | [MetricX](https://github.com/google-research/metricx) | `metricx**` | 說明模型在譯文品質方面的能力。 |
| [以運算為基礎](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/evaluation-overview.md.txt#computation-based-metrics) | [工具使用與函式呼叫](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/eval-python-sdk/determine-eval.md.txt#tool-use) | `tool_call_valid`^\*^ | 說明模型預測出有效工具呼叫的能力。 |
| [以運算為基礎](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/evaluation-overview.md.txt#computation-based-metrics) | [工具使用與函式呼叫](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/eval-python-sdk/determine-eval.md.txt#tool-use) | `tool_name_match`^\*^ | 說明模型以正確工具名稱預測工具呼叫的能力。僅檢查第一個工具呼叫。 |
| [以運算為基礎](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/evaluation-overview.md.txt#computation-based-metrics) | [工具使用與函式呼叫](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/eval-python-sdk/determine-eval.md.txt#tool-use) | `tool_parameter_key_match`^\*^ | 說明模型以正確參數名稱預測工具呼叫的能力。 |
| [以運算為基礎](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/evaluation-overview.md.txt#computation-based-metrics) | [工具使用與函式呼叫](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/eval-python-sdk/determine-eval.md.txt#tool-use) | `tool_parameter_kv_match`^\*^ | 說明模型以正確參數名稱與鍵值預測工具呼叫的能力。 |
| [以運算為基礎](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/evaluation-overview.md.txt#computation-based-metrics) | [一般文字產生](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/determine-eval.md.txt#computation-metrics) | `bleu`^\*^ | 保存評估預測品質的演算法結果，該預測已從一種自然語言翻譯為另一種自然語言。預測品質被視為預測參數與其參考參數之間的對應程度。 |
| [以運算為基礎](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/evaluation-overview.md.txt#computation-based-metrics) | [一般文字產生](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/determine-eval.md.txt#computation-metrics) | `exact_match`^\*^ | 計算預測參數是否與參考參數完全相符。 |
| [以運算為基礎](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/evaluation-overview.md.txt#computation-based-metrics) | [一般文字產生](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/determine-eval.md.txt#computation-metrics) | `rouge_1`^\*^ | 用來將提供的預測參數與參考參數進行比較。 |
| [以運算為基礎](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/evaluation-overview.md.txt#computation-based-metrics) | [一般文字產生](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/determine-eval.md.txt#computation-metrics) | `rouge_2`^\*^ | 用來將提供的預測參數與參考參數進行比較。 |
| [以運算為基礎](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/evaluation-overview.md.txt#computation-based-metrics) | [一般文字產生](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/determine-eval.md.txt#computation-metrics) | `rouge_l`^\*^ | 用來將提供的預測參數與參考參數進行比較。 |
| [以運算為基礎](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/evaluation-overview.md.txt#computation-based-metrics) | [一般文字產生](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/determine-eval.md.txt#computation-metrics) | `rouge_l_sum`^\*^ | 用來將提供的預測參數與參考參數進行比較。 |

^\*^ 如果您想使用 `question_answering_correctness` 或以運算為基礎的評估來最佳化提示詞，您必須執行下列其中一項：

- 在您的[提示詞範本](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/data-driven-optimizer.md.txt#template-si)中，加入一個代表提示詞基準真值回應的變數。
- 如果您的提示詞沒有基準真值回應，但您先前曾將這些提示詞與 [Google 模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/google-models.md.txt)搭配使用並達到目標結果，您可以在[設定](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/data-driven-optimizer.md.txt#configuration)中加入 `source_model` 參數，取代加入基準真值回應。設定 `source_model` 參數後，資料驅動最佳化工具會在來源模型上執行您的範例提示詞，為您產生基準真值回應。

  `source_model` 參數應僅用於模型升級或遷移。

^\*\*^ 如果您想使用 `comet` 或 `metricx` 來最佳化提示詞，您必須在設定中提供 `translation_source_field_name` 參數，指定資料中來源文字的對應欄位名稱。此外，MetricX 的值已調整為介於 0（最差）與 25（最佳）之間，以符合「越大越好」的特性。

## 開始之前


如要確保 [Compute Engine 預設服務帳戶](https://docs.cloud.google.com/iam/docs/service-account-types.md.txt#default)具備最佳化提示詞所需的權限，

請管理員在專案中將下列 IAM 角色授予 [Compute Engine 預設服務帳戶](https://docs.cloud.google.com/iam/docs/service-account-types.md.txt#default)：

**重要：** 您必須將這些角色授予 [Compute Engine 預設服務帳戶](https://docs.cloud.google.com/iam/docs/service-account-types.md.txt#default)，*而不是*您的使用者帳戶。若將角色授予錯誤的主體，可能會導致權限錯誤。

- [Agent Platform User](https://docs.cloud.google.com/iam/docs/roles-permissions/aiplatform.md.txt#aiplatform.user) (`roles/aiplatform.user`)
- [Storage Object Admin](https://docs.cloud.google.com/iam/docs/roles-permissions/storage.md.txt#storage.objectAdmin) (`roles/storage.objectAdmin`)
- [Artifact Registry Reader](https://docs.cloud.google.com/iam/docs/roles-permissions/artifactregistry.md.txt#artifactregistry.reader) (`roles/artifactregistry.reader`)
- 如果使用自訂指標：
  - [Cloud Run Developer](https://docs.cloud.google.com/iam/docs/roles-permissions/run.md.txt#run.developer) (`roles/run.developer`)
  - [Cloud Run Invoker](https://docs.cloud.google.com/iam/docs/roles-permissions/run.md.txt#run.invoker) (`roles/run.invoker`)


如要進一步瞭解如何授予角色，請參閱[管理專案、資料夾和組織的存取權](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access.md.txt)。


您的管理員也可能可以透過[自訂角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles)或其他[預先定義的角色](https://docs.cloud.google.com/iam/docs/roles-overview#predefined)，將所需權限授予 [Compute Engine 預設服務帳戶](https://docs.cloud.google.com/iam/docs/service-account-types.md.txt#default)。

## 最佳化提示詞

您可以透過下列方式最佳化提示詞：

- 使用 Gemini Enterprise Agent Platform Console 中的 Gemini Enterprise Agent Platform 提示詞最佳化工具
- 使用 Agent Platform API
- 執行 [Agent Platform 提示詞最佳化工具筆記本](https://console.cloud.google.com/agent-platform/colab/import/https:%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Fprompts%2Fprompt_optimizer%2Fvertex_ai_prompt_optimizer_ui.ipynb)。

如要最佳化提示詞，請選擇您要使用的方法，然後按照下列各節的詳細說明完成步驟：

> [!TIP]
> **提示：** 我們建議首次使用者在 Gemini Enterprise Agent Platform Console 中執行 Gemini Enterprise Agent Platform 提示詞最佳化工具。與 Agent Platform API 相比，控制台提供更具互動性的體驗。

1. [建立提示詞範本與系統指令](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/data-driven-optimizer.md.txt#template-si)
2. [準備範例提示詞](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/data-driven-optimizer.md.txt#prepare-sample-prompts)
3. [選用：建立自訂指標](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/data-driven-optimizer.md.txt#create-custom-metrics)
4. [建立設定](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/data-driven-optimizer.md.txt#configuration)
5. [執行提示詞最佳化工作](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/data-driven-optimizer.md.txt#run-prompt-optimizer)
6. [分析結果並反覆調整](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/data-driven-optimizer.md.txt#anaylyze-iterate)

### 建立提示詞範本與系統指令

提示詞範本透過可替換的變數定義所有提示詞的格式。當您使用提示詞範本來最佳化提示詞時，變數會被提示詞資料集中的資料取代。

提示詞範本變數必須符合下列要求：

- 變數必須以大括號包住
- 變數名稱不得包含空格或連字號 `-`
- 代表多模態輸入的變數，必須在變數後面加上 `MIME_TYPE` 字串：

  ```
  @@@MIME_TYPE
  ```

  將 `MIME_TYPE` 替換為目標模型支援的[圖片](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/image-understanding.md.txt#image-requirements)、[影片](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/video-understanding.md.txt#video-requirements)、[音訊](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/audio-understanding.md.txt#audio-requirements)或[文件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/document-understanding.md.txt#document-requirements) MIME 類型。

使用下列其中一種方法建立提示詞範本與系統指令：

### Notebook

如果您想透過筆記本執行資料驅動最佳化工具，請按照下列步驟建立系統指令與提示詞範本：

1. 在 Colab Enterprise 中，開啟 Gemini Enterprise Agent Platform 提示詞最佳化工具筆記本。

   [前往 Gemini Enterprise Agent Platform 提示詞最佳化工具筆記本](https://console.cloud.google.com/agent-platform/colab/import/https:%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Fprompts%2Fprompt_optimizer%2Fvertex_ai_prompt_optimizer_ui.ipynb)
2. 在 **Create a prompt template and system instructions** 區段中，執行下列操作：

   1. 在 **SYSTEM_INSTRUCTION** 欄位中輸入您的系統指令。例如：

      ```
      Based on the following images and articles respond to the questions.'\n' Be concise,
      and answer \"I don't know\" if the response cannot be found in the provided articles or images.
      ```
   2. 在 **PROMPT_TEMPLATE** 欄位中輸入您的提示詞範本。例如：

      ```
      Article 1:\n\n{article_1}\n\nImage 1:\n\n{image_1} @@@image/jpeg\n\nQuestion: {question}
      ```
   3. 如果您想使用 `question_answering_correctness` 或以運算為基礎的評估來最佳化提示詞，您必須執行下列其中一項：

   - 在提示詞範本中加入 `{target}` 變數，代表提示詞的基準真值回應。例如：

     ```
     Article 1:\n\n{article_1}\n\nImage 1:\n\n{image_1} @@@image/jpeg\n\nQuestion: {question}\n\n Answer: {target}
     ```
   - 如果您的提示詞沒有基準真值回應，但您先前曾將這些提示詞與 [Google 模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/google-models.md.txt)搭配使用並達到目標結果，您可以在[設定](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/data-driven-optimizer.md.txt#configuration)中加入 `source_model` 參數，取代加入基準真值回應。設定 `source_model` 參數後，資料驅動最佳化工具會在來源模型上執行您的範例提示詞，為您產生基準真值回應。

### SDK

如果您想透過 SDK 執行資料驅動最佳化工具而不使用筆記本，請按照下列步驟為提示詞範本與系統指令建立文字檔案：

1. 為您的系統指令建立一個文字檔案。

2. 在文字檔案中，將您的系統指令定義到文字檔案中。例如：

   ```
   Based on the following images and articles respond to the questions.'\n' Be concise, and answer \"I don't know\" if the response cannot be found in the provided articles or images.
   ```
3. 為您的提示詞範本建立一個文字檔案。

4. 在文字檔案中，定義一個包含一或多個變數的提示詞範本。例如：

   ```
   Article 1:\n\n{article_1}\n\nImage 1:\n\n{image_1} @@@image/jpeg\n\nQuestion: {question}
   ```
5. 如果您想使用 `question_answering_correctness` 或以運算為基礎的評估來最佳化提示詞，您必須執行下列其中一項：

   - 在提示詞範本中加入 `{target}` 變數，代表提示詞的基準真值回應。例如：

     ```
     Article 1:\n\n{article_1}\n\nImage 1:\n\n{image_1} @@@image/jpeg\n\nQuestion: {question}\n\n Answer: {target}
     ```
   - 如果您的提示詞沒有基準真值回應，但您先前曾將這些提示詞與 [Google 模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/google-models.md.txt)搭配使用並達到目標結果，您可以在[設定](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/data-driven-optimizer.md.txt#configuration)中加入 `source_model` 參數，取代加入基準真值回應。設定 `source_model` 參數後，資料驅動最佳化工具會在來源模型上執行您的範例提示詞，為您產生基準真值回應。

### 準備範例提示詞

如要從資料驅動最佳化工具獲得最佳結果，請使用 50-100 個範例提示詞。

- 即使只有 5 個範例提示詞，這項工具仍能發揮效果。
- 最好的範例應同時包含目標模型表現不佳的範例與表現良好的範例。

> [!NOTE]
> **注意：** 隨著範例提示詞數量增加，最佳化工具的效能也會提升。如果您發現這組範例提示詞的效能不佳，請考慮加入更多提示詞並重新執行工具。

範例提示詞包含用來取代提示詞範本中變數的資料。您可以使用 JSONL 或 CSV 檔案來儲存範例提示詞。

### JSONL 檔案

1. 建立一個 JSONL 檔案。
2. 在 JSONL 檔案中，加入用來取代每個變數的提示詞資料。例如：

   ```
   {"article_1": "The marine life …", "image_1": "gs://path_to_image", "Question": "What are some most effective ways to reduce ocean pollution?", "target": "The articles and images don't answer this question."}
   {"article_1": "During the year …", "image_1": "gs://path_to_image", "Question": "Who was the president in 2023?", "target": "Joe Biden"}
   ```
3. [將 JSONL 檔案上傳至 Cloud Storage 值區](https://docs.cloud.google.com/storage/docs/uploading-objects.md.txt)。

### CSV 檔案

1. 建立一個 CSV 檔案。
2. 在第一列中，加入提示詞範本中的變數。
3. 在後續列中，加入用來取代每個變數的範例資料。
4. [將 CSV 檔案上傳至 Cloud Storage 值區](https://docs.cloud.google.com/storage/docs/uploading-objects.md.txt)。

### 選用：建立自訂指標

> [!NOTE]
> **注意：** 自訂指標需要您部署 Cloud Run 函式。Cloud Run 是獨立的 Google Cloud 產品，採用獨立的[定價](https://cloud.google.com/run/pricing)。

如要建立自訂指標，請按照下列步驟操作：

1. 建立一個名為 `requirements.txt` 的文字檔案。

2. 在 `requirements.txt` 檔案中，定義自訂評估指標函式所需的程式庫。所有函式都需要 `functions-framework` 套件。

   舉例來說，計算 ROUGE-L 的自訂指標所用的 `requirements.txt` 檔案大致如下：

   ```
   functions-framework==3.*
   rouge-score
   ```
3. 建立一個名為 `main.py` 的 Python 檔案。

4. 在 `main.py` 檔案中，撰寫您的自訂評估函式。該函式必須接受下列內容：

   - HTTP POST 請求
   - 包含 `response` 與 `reference` 的 JSON 輸入，其中 `response` 是 LLM 的輸出，`reference` 則是提示詞的基準真值回應（若提示詞資料集有提供）。

   舉例來說，計算 ROUGE-L 的自訂指標所用的 `main.py` 檔案大致如下：

   ```py
   from typing import Any
   import json
   import functions_framework
   from rouge_score import rouge_scorer

   # Register an HTTP function with the Functions Framework
   @functions_framework.http
   def main(request):
      request_json = request.get_json(silent=True)
      if not request_json:
          raise ValueError('Can not find request json.')

      """Extract 'response' and 'reference' from the request payload. 'response'
      represents the model's response, while 'reference' represents the ground
      truth response."""
      response = request_json['response']
      reference = request_json['reference']

      # Compute ROUGE-L F-measure
      scorer = rouge_scorer.RougeScorer(['rougeL'], use_stemmer=True)
      scores = scorer.score(reference, response)
      final_score = scores['rougeL'].fmeasure

      # Return the custom score in the response
      return json.dumps({
          # The following key is the CUSTOM_METRIC_NAME that you pass to the job
          'custom_accuracy': final_score,
          # The following key is optional
          'explanation': 'ROUGE_L F-measure between reference and response',
      })
   ```
5. 執行 [`gcloud functions deploy` 指令](https://docs.cloud.google.com/sdk/gcloud/reference/functions/deploy.md.txt)，將您的自訂評估函式部署為 Cloud Run 函式：

   ```
   gcloud functions deploy FUNCTION_NAME \
      --project PROJECT_ID \
      --gen2 \
      --memory=2Gb \
      --concurrency=6 \
      --min-instances 6 \
      --region=REGION \
      --runtime="python310" \
      --source="." \
      --entry-point main \
      --trigger-http \
      --timeout=3600 \
      --quiet
   ```

   請替換下列項目：
   - `FUNCTION_NAME`：自訂評估指標的名稱。
   - `PROJECT_ID`：您的專案 ID。
   - `REGION`：您要部署函式的區域。應與使用目標模型的區域相同。

### 建立設定

資料驅動最佳化工具的設定會指定您要為提示詞最佳化工作設定的[參數](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/data-driven-optimizer.md.txt#optimization-parameters)。

請注意，Gemma 模型在 Gemini Enterprise Agent Platform 上沒有代管 API。如要使用 Gemma 模型，您必須先在 Model Garden 或本機上部署經過指令微調（`-it`）的 Gemma 模型。如要進一步瞭解如何在 Model Garden 中部署，請參閱[使用 Gemma 開放模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/use-gemma.md.txt)。如要進一步瞭解如何部署到本機，請參閱[以 Ollama 執行 Gemma](https://gemma.ai/deployment/ollama/)。

使用下列其中一個選項建立設定：

### Notebook

如果您想透過筆記本執行資料驅動最佳化工具，請按照下列步驟建立設定：

1. 在 Colab Enterprise 中，開啟資料驅動最佳化工具筆記本。

   [前往 Gemini Enterprise Agent Platform 提示詞最佳化工具筆記本](https://console.cloud.google.com/agent-platform/colab/notebooks)
2. 在 **Configure project settings** 區段中，執行下列操作：

   1. 在 **PROJECT_ID** 欄位中輸入您的專案 ID。
   2. 在 **LOCATION** 欄位中輸入您要執行資料驅動最佳化工具的位置。
   3. 在 **OUTPUT_PATH** 欄位中輸入 Cloud Storage 值區的 URI，供資料驅動最佳化工具寫入最佳化後的系統指令及／或少樣本範例。例如：`gs://bucket-name/output-path`。
   4. 在 **INPUT_PATH** 欄位中輸入 Cloud Storage 值區中範例提示詞的 URI。例如：`gs://bucket-name/sample-prompts.jsonl`。
3. 在 **Configure optimization settings** 區段中，執行下列操作：

   1. 在 **TARGET_MODEL** 欄位中輸入您要為其最佳化提示詞的[模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/google-models.md.txt)。
   2. 在 **THINKING_BUDGET** 欄位中輸入您要為其最佳化提示詞的目標模型的思考預算。預設為 -1，表示非思考模型不進行思考，Gemini 2.5 等思考模型則採自動思考。請參閱[思考](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/thinking.md.txt)瞭解手動預算設定。
   3. 在 **OPTIMIZATION_MODE** 中輸入您要使用的最佳化模式，必須是下列其中之一：
      - `instruction`：最佳化系統指令。
      - `demonstration`：選取範例提示詞，加入系統指令作為少樣本範例。
      - `instruction_and_demo`：同時執行上述兩項操作。
   4. 在 **EVAL_METRIC** 欄位中輸入您要為其最佳化提示詞的評估指標。
   5. 選用：在 **SOURCE_MODEL** 欄位中輸入系統指令與提示詞先前搭配使用的 [Google 模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/google-models.md.txt)。設定 `source_model` 參數後，對於需要基準真值回應的評估指標，資料驅動最佳化工具會在來源模型上執行您的範例提示詞，為您產生基準真值回應。如果您先前未曾將提示詞與 Google 模型搭配執行，或未達到目標結果，請改為在提示詞中加入基準真值回應。如要進一步瞭解，請參閱本文件的[建立提示詞與系統指令](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/data-driven-optimizer.md.txt#template-si)一節。
4. 選用：在 **Configure advanced optimization settings** 區段中，您可以再將任何選用參數加入設定。


查看選用參數

- 在 **NUM_INST_OPTIMIZATION_STEPS** 欄位中輸入資料驅動最佳化工具在指令最佳化模式中使用的反覆運算次數。提高此值會使執行時間線性增加。必須是介於 `10` 與 `20` 之間的整數。若未設定，預設值為 `10`。
- 在 **NUM_DEMO_OPTIMIZATION_STEPS** 欄位中輸入資料驅動最佳化工具評估的示範數量。與 `demonstration` 和 `instruction_and_demo` 最佳化模式搭配使用。必須是介於 `10` 與 `30` 之間的整數。若未設定，預設值為 `10`。
- 在 **NUM_DEMO_PER_PROMPT** 欄位中輸入每個提示詞產生的示範數量。必須是介於 `2` 與範例提示詞總數 - 1 之間的整數。若未設定，預設值為 `3`。
- 在 **TARGET_MODEL_QPS** 欄位中輸入資料驅動最佳化工具傳送至目標模型的每秒查詢次數 (QPS)。提高此值會使執行時間線性減少。必須是 `3.0` 以上的浮點數，但須低於您在目標模型上的 QPS 配額。若未設定，預設值為 `3.0`。
- 在 **SOURCE_MODEL_QPS** 欄位中輸入資料驅動最佳化工具傳送至來源模型的每秒查詢次數 (QPS)。必須是 `3.0` 以上的浮點數，但須低於您在來源模型上的 QPS 配額。若未設定，預設值為 `3.0`。
- 在 **EVAL_QPS** 欄位中輸入資料驅動最佳化工具傳送至 Gen AI 評估服務或 Cloud Run 函式的每秒查詢次數 (QPS)。
  - 對於以模型為基礎的指標，必須是 `3.0` 以上的浮點數。若未設定，預設值為 `3.0`。
  - 對於自訂指標，必須是 `3.0` 以上的浮點數。這決定資料驅動最佳化工具呼叫您的自訂指標 Cloud Run 函式的速率。
- 如果您想使用一個以上的評估指標，請執行下列操作：
  1. 在 **EVAL_METRIC_1** 欄位中輸入您要使用的評估指標。
  2. 在 **EVAL_METRIC_1_WEIGHT** 欄位中輸入您要資料驅動最佳化工具在執行最佳化時使用的權重。
  3. 在 **EVAL_METRIC_2** 欄位中輸入您要使用的評估指標。
  4. 在 **EVAL_METRIC_2_WEIGHT** 欄位中輸入您要資料驅動最佳化工具在執行最佳化時使用的權重。
  5. 在 **EVAL_METRIC_3** 欄位中選用輸入您要使用的評估指標。
  6. 在 **EVAL_METRIC_3_WEIGHT** 欄位中選用輸入您要資料驅動最佳化工具在執行最佳化時使用的權重。
  7. 在 **METRIC_AGGREGATION_TYPE** 欄位中輸入您要資料驅動最佳化工具在執行最佳化時使用的權重。
- 在 **PLACEHOLDER_TO_VALUE** 欄位中輸入用來取代系統指令中任何變數的資訊。此旗標中包含的資訊不會被資料驅動最佳化工具最佳化。
- 在 **RESPONSE_MIME_TYPE** 欄位中輸入目標模型使用的 MIME 回應類型。必須是 `text/plain` 或 `application/json` 其中之一。若未設定，預設值為 `text/plain`。
- 在 **TARGET_LANGUAGE** 欄位中輸入系統指令的語言。若未設定，預設值為英文。

### SDK

如果您想透過 SDK 執行資料驅動最佳化工具，請按照下列步驟建立一個 JSON 檔案，內含您要用來最佳化提示詞的參數：

1. 建立一個 JSON 檔案，內含您要用來最佳化提示詞的參數。每個設定檔都需要下列參數。設定在 `vertexai.types.PromptOptimizerMethod.OPTIMIZATION_TARGET_GEMINI_NANO` 與 `vertexai.types.PromptOptimizerMethod.VAPO` 之間略有不同。

   ### VAPO

   ```
   {
   "project": "PROJECT_ID",
   "system_instruction": "SYSTEM_INSTRUCTION",
   "prompt_template": "PROMPT_TEMPLATE",
   "target_model": "TARGET_MODEL",
   "thinking_budget": "THINKING_BUDGET",
   EVALUATION_METRIC_PARAMETERS,
   "optimization_mode": "OPTIMIZATION_MODE",
   "input_data_path": "SAMPLE_PROMPT_URI",
   "output_path": "OUTPUT_URI"
   }
   ```

   ### GEMINI_NANO

   ```
   {
   "project": "PROJECT_ID",
   "system_instruction": "SYSTEM_INSTRUCTION",
   "prompt_template": "PROMPT_TEMPLATE",
   "target_model": "TARGET_MODEL",
   "target_model_endpoint_url": "BASE_URL",
   EVALUATION_METRIC_PARAMETERS,
   "optimization_mode": "OPTIMIZATION_MODE",
   "input_data_path": "SAMPLE_PROMPT_URI",
   "output_path": "OUTPUT_URI"
   }
   ```

   請替換下列項目：
   - `PROJECT_ID`：您的專案 ID。
   - `SYSTEM_INSTRUCTION`：您要最佳化的系統指令。
   - `PROMPT_TEMPLATE`：提示詞範本。
   - `TARGET_MODEL`：您要為其最佳化提示詞的[模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/google-models.md.txt)。對於 `OPTIMIZATION_TARGET_GEMINI_NANO`，請使用經過指令微調（`-it`）的模型。
   - `BASE_URL`：部署在 Model Garden 或本機上的模型基礎 URL。例如：`https://<var>DEDICATED_ENDPOINT_DNS</var>/v1beta1/projects/<var>PROJECT_NUMBER</var>/locations/<var>LOCATION</var>/endpoints/<var>ENDPOINT_ID</var>` 或 `http://localhost:8000/v1`。`OPTIMIZATION_TARGET_GEMINI_NANO` 設定必須提供此項。
   - `THINKING_BUDGET`：您要為其最佳化提示詞的目標模型的思考預算。預設為 -1，表示非思考模型不進行思考，Gemini 2.5 等思考模型則採自動思考。如要瞭解手動預算設定，請參閱[思考](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/thinking.md.txt)。請注意，Gemma 等部分模型不支援 `thinking_budget`。
   - `EVALUATION_METRIC_PARAMETERS`：您指定的參數取決於您使用的評估指標數量，以及您的指標是標準指標還是自訂指標：

     ### 單一標準指標

     如果您使用單一[標準評估指標](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/data-driven-optimizer.md.txt#standard-evaluation-metrics)，請使用下列參數：

     ```
      "eval_metric": "EVALUATION_METRIC",
      
     ```

     將 `EVALUATION_METRIC` 替換為您要為其最佳化提示詞的指標。

     ### 單一自訂指標

     如果您使用單一[自訂評估指標](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/data-driven-optimizer.md.txt#custom-evaluation-metrics)，請使用下列參數：

     ```
     "eval_metric": "custom_metric",
     "custom_metric_name": "CUSTOM_METRIC_NAME",
     "custom_metric_cloud_function_name": "FUNCTION_NAME",
     ```

     請替換下列項目：
     - `CUSTOM_METRIC_NAME`：指標名稱，依與 `final_score` 對應的鍵定義。例如：`custom_accuracy`。
     - `FUNCTION_NAME`：您先前部署的 Cloud Run 函式名稱。

     ### 多個標準指標

     如果您使用多個標準評估指標，請使用下列參數：

     ```
     "eval_metrics_types": [EVALUATION_METRIC_LIST],
     "eval_metrics_weights": [EVAL_METRICS_WEIGHTS],
     "aggregation_type": "METRIC_AGGREGATION_TYPE",
     ```

     請替換下列項目：
     - `EVALUATION_METRIC_LIST`：評估指標清單。必須是陣列。例如：`"bleu", "summarization_quality"`。
     - `EVAL_METRICS_WEIGHTS`：每個指標的權重。必須是陣列，且長度須與 `EVALUATION_METRIC_LIST` 相同。
     - `METRIC_AGGREGATION_TYPE`：評估指標使用的彙總類型。必須是 `weighted_sum` 或 `weighted_average` 其中之一。若未設定，預設值為 `weighted_sum`。

     ### 多個標準與自訂指標

     如果您使用多個評估指標，其中混合了一個自訂指標與一或多個標準指標，請使用下列參數：

     > [!NOTE]
     > **注意：** 您使用的指標中只能有一個是自訂指標，其餘必須是標準指標。

     ```
     "eval_metrics_types": ["custom_metric", EVALUATION_METRIC_LIST],
     "eval_metrics_weights": [EVAL_METRICS_WEIGHTS],
     "aggregation_type": "METRIC_AGGREGATION_TYPE",
     "custom_metric_name": "CUSTOM_METRIC_NAME",
     "custom_metric_cloud_function_name": "FUNCTION_NAME",
     ```

     請替換下列項目：
     - `EVALUATION_METRIC_LIST`：標準評估指標清單。必須是陣列。例如：`"bleu", "summarization_quality"`。
     - `EVAL_METRICS_WEIGHTS`：每個指標的權重。必須是陣列。
     - `METRIC_AGGREGATION_TYPE`：評估指標使用的彙總類型。必須是 `weighted_sum` 或 `weighted_average` 其中之一。若未設定，預設值為 `weighted_sum`。
     - `CUSTOM_METRIC_NAME`：指標名稱，依與 `final_score` 對應的鍵定義。例如：`custom_accuracy`。
     - `FUNCTION_NAME`：您先前部署的 Cloud Run 函式名稱。
   - `OPTIMIZATION_MODE`：最佳化模式。必須是下列其中之一：

     - `instruction`：最佳化系統指令。
     - `demonstration`：選取範例提示詞，加入系統指令作為少樣本範例。
     - `instruction_and_demo`：同時執行上述兩項操作。
   - `SAMPLE_PROMPT_URI`：Cloud Storage 值區中範例提示詞的 URI。例如：`gs://bucket-name/sample-prompts.jsonl`。

   - `OUTPUT_URI`：Cloud Storage 值區的 URI，供資料驅動最佳化工具寫入最佳化後的系統指令及／或少樣本範例。例如：`gs://bucket-name/output-path`。

2. 您也可以將任何選用參數加入設定檔。


   選用參數分為 5 個類別：
   - **最佳化程序參數。** 這些參數控制整體最佳化程序，包括其持續時間與執行的最佳化反覆運算次數，直接影響最佳化的品質。
   - **模型選取與位置參數。** 這些參數指定資料驅動最佳化工具使用哪些模型，以及在哪些位置使用這些模型。
   - **延遲 (QPS) 參數。** 這些參數控制 QPS，影響最佳化程序的速度。
   - **其他。** 控制提示詞結構與內容的其他參數。

     <br />

     查看選用參數

     ```
     "num_steps": NUM_INST_OPTIMIZATION_STEPS,
     "num_demo_set_candidates": "NUM_DEMO_OPTIMIZATION_STEPS,
     "demo_set_size": NUM_DEMO_PER_PROMPT,
     "target_model_location": "TARGET_MODEL_LOCATION",
     "source_model": "SOURCE_MODEL",
     "source_model_location": "SOURCE_MODEL_LOCATION",
     "target_model_qps": TARGET_MODEL_QPS,
     "eval_qps": EVAL_QPS,
     "source_model_qps": SOURCE_MODEL_QPS,
     "response_mime_type": "RESPONSE_MIME_TYPE",
     "language": "TARGET_LANGUAGE",
     "placeholder_to_content": "PLACEHOLDER_TO_CONTENT",
     "data_limit": DATA_LIMIT
     ```

     請替換下列項目：
     - 最佳化程序參數：

       - `NUM_INST_OPTIMIZATION_STEPS`：資料驅動最佳化工具在指令最佳化模式中使用的反覆運算次數。提高此值會使執行時間線性增加。必須是介於 `10` 與 `20` 之間的整數。若未設定，預設值為 `10`。
       - `NUM_DEMO_OPTIMIZATION_STEPS`：資料驅動最佳化工具評估的示範數量。與 `demonstration` 和 `instruction_and_demo` 最佳化模式搭配使用。必須是介於 `2` 與範例提示詞總數 - 1 之間的整數。若未設定，預設值為 `10`。
       - `NUM_DEMO_PER_PROMPT`：每個提示詞產生的示範數量。必須是介於 `3` 與 `6` 之間的整數。若未設定，預設值為 `3`。
     - 模型選取與位置參數：

       - `TARGET_MODEL_LOCATION`：您要執行目標模型的[位置](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations.md.txt)。若未設定，預設值為 `us-central1`。
       - `SOURCE_MODEL`：系統指令與提示詞先前搭配使用的 [Google 模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/google-models.md.txt)。設定 `source_model` 參數後，對於需要基準真值回應的評估指標，資料驅動最佳化工具會在來源模型上執行您的範例提示詞，為您產生基準真值回應。如果您先前未曾將提示詞與 Google 模型搭配執行，或未達到目標結果，請改為在提示詞中加入基準真值回應。如要進一步瞭解，請參閱本文件的[建立提示詞與系統指令](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/data-driven-optimizer.md.txt#template-si)一節。
       - `SOURCE_MODEL_LOCATION`：您要執行來源模型的[位置](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations.md.txt)。若未設定，預設值為 `us-central1`。
     - 延遲 (QPS) 參數：

       > [!NOTE]
       > **注意：** 您必須設定小於或等於您可用 QPM 配額的 QPS，否則工作將失敗。如要將 QPM 配額換算為 QPS，請將 QPM 除以 60。例如，QPM 配額 600 相當於 QPS 10（`600/60 = 10`）。

       - `TARGET_MODEL_QPS`：資料驅動最佳化工具傳送至目標模型的每秒查詢次數 (QPS)。提高此值會使執行時間線性減少。必須是 `3.0` 以上的浮點數，但須低於您在目標模型上的 QPS 配額。若未設定，預設值為 `3.0`。
       - `EVAL_QPS`：資料驅動最佳化工具傳送至 Gen AI 評估服務或 Cloud Run 函式的每秒查詢次數 (QPS)。
         - 對於以模型為基礎的指標，必須是 `3.0` 以上的浮點數。若未設定，預設值為 `3.0`。
         - 對於自訂指標，必須是 `3.0` 以上的浮點數。這決定資料驅動最佳化工具呼叫您的自訂指標 Cloud Run 函式的速率。
       - `SOURCE_MODEL_QPS`：資料驅動最佳化工具傳送至來源模型的每秒查詢次數 (QPS)。必須是 `3.0` 以上的浮點數，但須低於您在來源模型上的 QPS 配額。若未設定，預設值為 `3.0`。
     - 其他參數：

       - `RESPONSE_MIME_TYPE`：目標模型使用的 [MIME 回應類型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/control-generated-output.md.txt)。必須是 `text/plain` 或 `application/json` 其中之一。若未設定，預設值為 `text/plain`。
       - `TARGET_LANGUAGE`：系統指令的語言。若未設定，預設值為英文。
       - `PLACEHOLDER_TO_CONTENT`：用來取代系統指令中任何變數的資訊。此旗標中包含的資訊不會被資料驅動提示詞最佳化工具最佳化。
       - `DATA_LIMIT`：用於驗證的資料量。執行時間會隨此值線性增加。必須是介於 `5` 與 `100` 之間的整數。若未設定，預設值為 `100`。
3. [將 JSON 檔案上傳至 Cloud Storage 值區](https://docs.cloud.google.com/storage/docs/uploading-objects.md.txt)。

### 執行提示詞最佳化工具

使用下列其中一個選項執行資料驅動最佳化工具：

### Notebook

按照下列步驟，透過筆記本執行資料驅動最佳化工具：

1. 在 Colab Enterprise 中，開啟 Gemini Enterprise Agent Platform 提示詞最佳化工具筆記本。

   [前往資料驅動最佳化工具筆記本](https://console.cloud.google.com/agent-platform/colab/notebooks)
2. 在 **Run prompt optimizer** 區段中，按一下 play_circle **Run cell**。

   資料驅動最佳化工具隨即執行。

### REST


使用任何要求資料之前，請先進行下列替換：

- <var translate="no">LOCATION</var>：您要執行 Gemini Enterprise Agent Platform 提示詞最佳化工具的位置。
- <var translate="no">PROJECT_ID</var>：您的[專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)。
- <var translate="no">JOB_NAME</var>：Gemini Enterprise Agent Platform 提示詞最佳化工具工作的名稱。
- <var translate="no">PATH_TO_CONFIG</var>：Cloud Storage 值區中設定檔的 URI。例如：`gs://bucket-name/configuration.json`。


HTTP 方法與 URL：

```
POST https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/customJobs
```


要求 JSON 主體：

```
{
  "displayName": "JOB_NAME",
  "jobSpec": {
    "workerPoolSpecs": [
      {
        "machineSpec": {
          "machineType": "n1-standard-4"
        },
        "replicaCount": 1,
        "containerSpec": {
          "imageUri": "us-docker.pkg.dev/vertex-ai-restricted/builtin-algorithm/apd:preview_v1_0",
          "args": ["--config=PATH_TO_CONFIG"]
        }
      }
    ]
  }
}
```

如要傳送要求，請選擇下列其中一個選項：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，以您的使用者帳戶登入 `gcloud` CLI，或使用會自動將您登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將要求主體儲存在名為 `request.json` 的檔案中，並執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/customJobs"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將要求主體儲存在名為 `request.json` 的檔案中，並執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/customJobs" | Select-Object -Expand Content
```

回應大致如下：

#### Response

```
{
  "name": "projects/PROJECT_ID/locations/LOCATION/customJobs/JOB_ID",
  "displayName": "JOB_NAME",
    "jobSpec": {
      "workerPoolSpecs": [
        {
        "machineSpec": {
              "machineType": "n1-standard-4"
          },
          "replicaCount": "1",
          "diskSpec": {
            "bootDiskType": "pd-ssd",
            "bootDiskSizeGb": 100
          },
          "containerSpec": {
            "imageUri": "us-docker.pkg.dev/vertex-ai-restricted/builtin-algorithm/apd:preview_v1_0"
            "args": [
            "--config=https://storage.mtls.cloud.google.com/testing-apd/testing-config.json"
          ]
          }
        }
      ]
    },
  "state": "JOB_STATE_PENDING",
  "createTime": "2020-09-15T19:09:54.342080Z",
  "startTime": "2020-09-15T19:13:42.991045Z",
}
```

<br />

### SDK

透過 SDK 執行資料驅動最佳化工具，將下列程式碼區段加入您的 Colab 或 Notebook。

請進行下列替換：

- `LOCATION`：您要執行資料驅動最佳化工具的位置。
- `PROJECT_ID`：您的專案 ID。
- `PROJECT_NUMBER`：您的專案編號，可在 Google Cloud 控制台中取得。
- `PATH_TO_CONFIG`：Cloud Storage 中設定檔的 URI。例如：`gs://bucket-name/configuration.json`。

```python
# Authenticate
from google.colab import auth
auth.authenticate_user(project_id=PROJECT_ID)

# Set the Service Account
SERVICE_ACCOUNT = f"{PROJECT_NUMBER}-compute@developer.gserviceaccount.com"

# Import Agent Platform SDK and Setup
import vertexai
vertexai.init(project=PROJECT_ID, location=LOCATION)

#Create the Agent Platform Client
client = vertexai.Client(project=PROJECT_ID, location=LOCATION)

# Setup the job dictionary
vapo_config = {
  'config_path': PATH_TO_CONFIG,
  'service_account': SERVICE_ACCOUNT,
  'wait_for_completion': True,
}

#Start the Agent Platform Prompt Optimizer
client = client.prompt_optimizer.optimize(method=vertexai.types.PromptOptimizerMethod.VAPO, config=vapo_config)
```

如要使用 Gemma 模型作為目標模型，請進行下列變更：

```python
nano_config = vertexai.types.PromptOptimizerConfig(
    config_path="gs://sample-bucket/config_nano.json",
    service_account_project_number=project_number,
    wait_for_completion=True
    )
# Simpler version
# nano_config = {
#     "config_path": "gs://sample-bucket/config_nano.json",
#     "service_account": service_account,
#     "wait_for_completion": True
#     }
logging.basicConfig(encoding='utf-8', level=logging.INFO, force=True)

client.prompt_optimizer.optimize(
    method=vertexai.types.PromptOptimizerMethod.OPTIMIZATION_TARGET_GEMINI_NANO,
    config=nano_config
)
```

最佳化完成後，請在設定中指定的輸出位置檢查輸出構件。

<br />

### 分析結果並反覆調整

執行資料驅動最佳化工具後，使用下列其中一個選項查看工作的進度：

### Notebook

如果您想透過筆記本查看資料驅動最佳化工具的結果，請執行下列操作：

1. 開啟 [Gemini Enterprise Agent Platform 提示詞最佳化工具筆記本](https://colab.sandbox.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/gemini/prompts/prompt_optimizer/vertex_ai_prompt_optimizer_ui.ipynb)。

2. 在 **Inspect the results** 區段中，執行下列操作：

   1. 在 **RESULT_PATH** 欄位中，加入您設定供資料驅動最佳化工具寫入結果的 Cloud Storage 值區 URI。例如：`gs://bucket-name/output-path`。

   2. 按一下 play_circle **Run cell**。

### Console

1. 在 Google Cloud 控制台的 Agent Platform 區段中，前往 **Training pipelines** 頁面。

   [前往 Training pipelines](https://console.cloud.google.com/agent-platform/training/training-pipelines)
2. 按一下 **Custom jobs** 分頁。資料驅動最佳化工具的自訂訓練工作會連同其狀態顯示在清單中。

工作完成後，按照下列步驟查看最佳化結果：

1. 在 Google Cloud 控制台中，前往 Cloud Storage **Buckets** 頁面：

   [前往 Buckets](https://console.cloud.google.com/storage/browser)
2. 按一下您的 Cloud Storage 值區名稱。

3. 前往與您用來評估提示詞的最佳化模式同名的資料夾，即 `instruction` 或 `demonstration`。如果您使用 `instruction_and_demo` 模式，兩個資料夾都會出現。`instruction` 資料夾包含系統指令最佳化的結果，`demonstration` 資料夾則包含 `demonstration` 最佳化的結果與最佳化後的系統指令。

   該資料夾包含下列檔案：
   - `config.json`：Gemini Enterprise Agent Platform 提示詞最佳化工具使用的完整設定。
   - `templates.json`：資料驅動最佳化工具產生的每組系統指令及／或少樣本範例，及其評估分數。
   - `eval_results.json`：目標模型針對每組產生的系統指令及／或少樣本範例，對每個範例提示詞的回應，及其評估分數。
   - `optimized_results.json`：表現最佳的系統指令及／或少樣本範例，及其評估分數。
4. 如要查看最佳化後的系統指令，請查看 `optimized_results.json` 檔案。

## 最佳做法

- Preview 模型僅透過 `global` 區域支援，而 Vertex Custom Job 不支援將 `global` 作為區域。因此，請勿使用 VAPO 將 Preview 模型作為目標模型來最佳化。

- 對於 GA 模型，使用者可以選取特定區域的位置（例如 `us-central1` 或 `europe-central2`），而非 `global`，以符合其資料落地要求。

## 後續步驟

- 試用 [Gemini Enterprise Agent Platform 提示詞最佳化工具 SDK 筆記本](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/prompts/prompt_optimizer/get_started_with_vertex_ai_prompt_optimizer.ipynb)。
- 瞭解[負責任 AI 最佳做法與 Agent Platform 的安全篩選器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/responsible-ai.md.txt)。
- 進一步瞭解[提示詞設計策略](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/prompt-design-strategies.md.txt)。
