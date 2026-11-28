---
title: "拆解提示詞"
original_title: "Break down prompts"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/break-down-prompts"
lastmod: "2026-11-20T00:25:24+00:00"
---

對於需要多項指示或多個步驟的複雜工作，您可以將提示詞拆解為子工作，藉此改善模型的
回應。較小的提示詞有助於提升
可控性、偵錯能力和準確性。

將複雜提示詞拆解並輸入模型的方式有兩種：

- **鏈結提示詞：**將工作拆解為子工作，並依序執行子工作。
- **彙整回應：**將工作拆解為子工作，並平行執行子工作。

## 鏈結提示詞

對於涉及多個*依序*步驟的複雜工作，請將每個步驟做成一個提示詞，
並將這些提示詞依序鏈結在一起。在這條依序排列的提示詞鏈中，一個
提示詞的輸出會成為下一個提示詞的輸入。序列中最後一個提示詞的
輸出就是最終輸出。

### 範例

舉例來說，假設您經營一家電信事業，想使用模型協助您
分析客戶意見回饋，以找出常見的客戶問題、將問題分類，並
為各類問題產生解決方案。

#### 工作 1：找出客戶問題

您希望模型完成的第一項工作，是從原始客戶
意見回饋中擷取有意義的資料。能達成這項工作的提示詞可能類似以下內容，其中
`CUSTOMER_FEEDBACK` 是包含客戶意見回饋的檔案：

| 擷取資料 |
|---|
| **Prompt:** ``` Extract the main issues and sentiments from the customer feedback on our telecom services. Focus on comments related to service disruptions, billing issues, and customer support interactions. Please format the output into a list with each issue/sentiment in a sentence, separated by semicolon. Input: CUSTOMER_FEEDBACK ``` |

我們預期模型的回應會包含從客戶意見回饋中擷取的問題與情感
清單。

#### 工作 2：將問題分類

接著，您要提示模型將資料分類，以便
使用前一項工作的回應，瞭解客戶面臨的問題類型。能達成
這項工作的提示詞可能類似以下內容，其中
`TASK_1_RESPONSE` 是前一項工作的回應：

| 將資料分類 |
|---|
| **Prompt:** ``` Classify the extracted issues into categories such as service reliability, pricing concerns, customer support quality, and others. Please organize the output into JSON format with each issue as the key, and category as the value. Input: TASK_1_RESPONSE ``` |

我們預期模型的回應會包含已分類的問題。

#### 工作 3：產生解決方案

現在，您要提示模型根據
已分類的問題產生可行的建議，以提升客戶滿意度，並使用前一項工作的回應。能達成
這項目標的提示詞可能類似以下內容，其中
`TASK_2_RESPONSE` 是前一項工作的回應：

| 產生建議 |
|---|
| **Prompt:** ``` Generate detailed recommendations for each category of issues identified from the feedback. Suggest specific actions to address service reliability, improving customer support, and adjusting pricing models, if necessary. Please organize the output into a JSON format with each category as the key, and recommendation as the value. Input: TASK_2_RESPONSE ``` |

我們預期模型的回應會包含針對每個類別的建議，目標是
提升客戶體驗與服務品質，滿足我們的整體目標。

## 彙整回應

如果您有複雜工作，但不需要以特定
順序執行這些工作，您可以平行執行提示詞，並彙整模型的回應。

### 範例

舉例來說，假設您擁有一家唱片行，想使用模型協助您
根據音樂串流趨勢與商店的銷售資料，決定要進哪些
唱片。

#### 工作 1：分析資料

您首先需要做的是分析這兩個資料集：串流資料與銷售資料。您
可以平行執行完成這些工作的提示詞。能達成這些工作的提示詞可能
類似以下內容，其中 `STORE_SALES_DATA` 是包含
銷售資料的檔案，`STREAMING_DATA` 是包含串流
資料的檔案：

| 工作 1a：分析銷售資料 |
|---|
| **Prompt:** ``` Analyze the sales data to identify the number of sales of each record. Please organize the output into a JSON format with each record as the key, and sales as the value. Input: STORE_SALES_DATA ``` |

我們預期輸出會包含每張唱片的銷售數量，並以 JSON 格式呈現。

| 工作 1b：分析串流資料 |
|---|
| **Prompt:** ``` Analyze the streaming data to provide a the number of streams for each album. Please organize the output into a JSON format with each album as the key, and streams as the value. Input: STREAMING_DATA ``` |

我們預期輸出會包含每張專輯的串流次數，並以 JSON 格式呈現。

#### 工作 2：彙整資料

現在您可以彙整這兩個資料集的資料，協助您規劃採購決策。如要
彙整資料，請將兩項工作的輸出都納入輸入。能達成這項目標的提示詞
可能類似以下內容，其中 `TASK_1A_RESPONSE` 與
`TASK_1B_RESPONSE` 是前幾項工作的回應：

| 彙整銷售與串流資料 |
|---|
| **Prompt:** ``` Recommend a stocklist of about 20 records based on the most sold and most streamed records. Roughly three quarters of the stock list should be based on record sales, and the rest on streaming. Input: TASK_1A_RESPONSE and TASK_1B_RESPONSE ``` |

我們預期輸出會包含一份約 20 張唱片的建議進貨清單，根據唱片
銷售與串流表現，並對已有實證銷售紀錄的唱片給予較高比重，而非
串流人氣較高的唱片。
