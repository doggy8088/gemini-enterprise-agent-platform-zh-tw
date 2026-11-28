---
title: "使用 Google Cloud 主控台進行 Gen AI 評估"
original_title: "Evaluation GenAI console"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/evaluation-genai-console"
lastmod: "2026-11-20T00:25:24+00:00"
---

瞭解如何使用 Google Cloud 主控台開始使用 Gen AI 評估服務。

## 開始之前

<br />

## 評估您的模型

如要評估模型：

1. 在 Google Cloud 主控台中，前往 Gen AI Evaluation 頁面。

   [前往 Evaluation](https://console.cloud.google.com/agent-platform/evaluation)
2. 按一下「New evaluation」開啟評估頁面。

3. 選取來源以載入評估用的資料集：

   - 如要上傳本機 CSV 或 JSONL 檔案，請選取「Upload file」。該
     資料集必須包含提示詞，或包含要用於提示詞範本的記錄，
     也可以選擇性地包含模型回應。最多 200 列。

   - 如要從提示詞範本產生提示詞，請選取「Generate data」。
     Gen AI 評估服務會在建立資料集時，產生並填入您在提示詞範本中定義的變數。如要進一步瞭解如何撰寫提示詞範本，請參閱[使用提示詞
     範本](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/prompt-templates)。

     1. 在「Prompt template」欄位中輸入含有變數的提示詞範本。

     2. 如要為每個變數加上說明，或指定
        要產生的樣本數量，請展開「Define variables and sample size」。

     3. 按一下「Generate dataset」產生提示詞。

4. 依據您的提示詞產生回應並加以評估：

   1. 在「Evaluation candidates」部分，按一下「Add evaluation
      candidate」；如果已有候選項目，則按一下
      「Edit」，定義要評估的提示詞與
      回應。例如，您可以指定來自上傳檔案或產生資料的提示詞或回應。

   2. 如要比較多個候選項目，請按一下「Add comparison candidate」。

   3. 在「Metrics」部分，至少加入一個指標，為候選項目的回應品質評分。如要進一步瞭解指標類型，請參閱
      Gen AI 評估服務總覽頁面上的
      [評估指標](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/evaluation-overview.md.txt#metrics)
      部分。

   對於某些適應性評分標準，您可以展開「Advanced」並提供自訂指令（例如
   `Evaluate the dataset on cultural sensitivity`），來引導系統依據
   每個提示詞產生的評分標準。
   1. 在「Name and storage configuration」部分，為您的評估指定名稱，並指定儲存評估結果的 Cloud Storage 值區。
5. 按一下「Evaluate」。

## 查看評估結果

如要查看評估結果：

1. 在 Google Cloud 主控台中，前往「GenAI Evaluation」頁面。

   [前往 Evaluation](https://console.cloud.google.com/agent-platform/evaluation)
2. 按一下評估名稱。

   對於評估資料集中的每個提示詞，系統會顯示回應
   以及評估結果。

## 評估合作夥伴模型

您可以使用 Gen AI 評估服務評估下列合作夥伴模型：

- **Anthropic**
- **Llama**

合作夥伴模型是透過 Gemini Enterprise Agent Platform Model Garden 提供支援。您必須先在 [Model Garden](https://console.cloud.google.com/agent-platform/model-garden) 中啟用合作夥伴模型，才能在評估時選取該模型。如要評估合作夥伴模型，請在評估設定期間，於模型選取選單中選取該模型。

### 定價

評估第三方模型的定價，取決於在 Gemini Enterprise Agent Platform Model Garden 中進行模型推論所產生的費用。請參閱[Agent Platform 生成式 AI 定價頁面](https://cloud.google.com/gemini-enterprise-agent-platform/generative-ai/pricing)。

## 後續步驟

- [定義評估指標](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/determine-eval.md.txt)。
