---
title: "說明推理過程"
original_title: "Explain reasoning"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/explain-reasoning"
lastmod: "2026-11-20T00:25:16+00:00"
---

當您要求模型說明其推理過程時，模型會在回應中列出它用來解決問題的步驟。走完這個過程有時能提升準確度與細膩程度，對於棘手的查詢尤其如此。

推理步驟會包含在回應內容中。如要從您想找的答案中分離出推理步驟，您可以使用 XML 或其他分隔符號來指定輸出格式。

## 範例

舉例來說，假設您正在撰寫美食部落格，希望模型告訴您讀者可能會如何解讀部落格的不同段落。如果您不指示模型說明其推理過程，模型給出的回應可能不如您預期的實用：

| No |
|---|
| **Prompt:** ``` What is the most likely interpretation of this sentence? The sentence: "The chef seasoned the chicken and put it in the oven because it looked pale." ``` **Response:** ``` The chef seasoned the chicken and put it in the oven because it lacked color and needed cooking. ``` (gemini-pro) |

雖然您瞭解了模型如何預測讀者解讀這個句子，但進一步瞭解模型為產生回應所做的具體推論，可能對您有所幫助。如下列範例所示，回應的品質也可能隨之提升：

| Yes |
|---|
| **Prompt:** ``` What is the most likely interpretation of this sentence? Explain your reasoning The sentence: "The chef seasoned the chicken and put it in the oven because it looked pale." ``` **Response:** ``` Interpreting "The chef seasoned the chicken and put it in the oven because it looked pale." The most likely interpretation is that the chef seasoned the chicken to add flavor and color, then put it in the oven to cook it. Here's the reasoning: - Seasoning is typically used to enhance the flavor of food. Chefs often use spices, herbs, and other ingredients to make their dishes more appealing. - "Pale" suggests the chicken lacked visual appeal before being seasoned. This could imply it was unseasoned or simply lacking color from spices. - Putting the chicken in the oven is a common cooking method. The sentence implies the chef's intention is to cook the chicken, not just season it. Therefore, the chef's actions are likely aimed at both improving the taste and appearance of the chicken through seasoning and then cooking it in the oven. ``` (gemini-pro) |

另一個可用來改善模型回應的技巧，是指示模型逐步思考並說明其推理過程。這要求模型將輸入拆解為步驟，並提供它用來解決問題的推理：

| Yes |
|---|
| **Prompt:** ``` What is the most likely interpretation of this sentence? Think step by step and print out the thinking process. Please output in JSON format with final answer in 'answer', and thinking steps in 'think' fields. The sentence: "The chef seasoned the chicken and put it in the oven because it looked pale." ``` **Response:** ``` { "answer": "The chef seasoned the chicken to enhance its flavor and put it in the oven to cook it because it appeared to be undercooked.", "think": [ { "step": 1, "thought": "The chef seasoned the chicken. This suggests that the chef is preparing the chicken for cooking." }, { "step": 2, "thought": "The chef put the chicken in the oven. This indicates that the chef is cooking the chicken." }, { "step": 3, "thought": "The sentence states that the chicken looked pale. Pale chicken is often undercooked." }, { "step": 4, "thought": "Combining these observations, it is most likely that the chef seasoned the chicken to enhance its flavor and put it in the oven to cook it because it appeared to be undercooked." } ] } ``` (gemini-pro) |

藉由提示模型輸出其思考過程，模型產生了更完整的回應，您也更瞭解它是如何產生該回應的。
