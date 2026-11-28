---
title: "清楚的指示"
original_title: "Clear instructions"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/clear-instructions"
lastmod: "2026-11-20T00:25:16+00:00"
---

向模型下達要執行的指示，是自訂模型行為的一種有效且高效率的方式。指示應清楚、簡潔且直接，提供所需的上下文並
概述期望的輸出。指示可以簡單如一份逐步指示清單，
也可以複雜如描繪使用者的體驗與心態。

## 如何撰寫有效的指示

有效的指示應遵循下列原則：

- 告訴模型要做什麼。
- 清楚且具體。
- 指定輸出的任何限制或格式要求。

### 範例

舉例來說，假設您擁有一家起司漢堡餐廳，想使用模型協助您
瞭解哪些菜單品項最受歡迎。您希望模型將客戶訂單的逐字稿格式化
為 JSON，以便快速找出菜單品項。下列表格
展示了模型在收到一般指示與遵循指示原則的具體
指示時，所提供回應的差異：

| No |
|---|
| **Prompt:** ``` Extract the transcript in JSON. Transcript: Speaker 1 (Customer): Hi, can I get a cheeseburger and large fries, please? Speaker 2 (Restaurant employee): Coming right up! Anything else you'd like to add to your order? Speaker 1: Hmmm, maybe a small orange juice. And could I get the fries with ketchup on the side? Speaker 2: No problem, one cheeseburger, one large fries with ketchup on the side, and a small orange juice. That'll be $5.87. Drive through to the next window please. ``` **Response:** ``` { "speakers": [ { "speaker": "Customer", "utterances": [ "Hi, can I get a cheeseburger and large fries, please?" ] }, { "speaker": "Restaurant Employee", "utterances": [ "Coming right up! Anything else you'd like to add to your order?" ] }, { "speaker": "Customer", "utterances": [ "Hmm, maybe a small orange juice. And could I get the fries with ketchup on the side?" ] }, { "speaker": "Restaurant Employee", "utterances": [ "No problem, one cheeseburger, one large fries with ketchup on the side, and a small orange juice. That'll be $5.87. Drive through to the next window please." ] } ] } ``` (gemini-pro) |

在這個範例中，一般指示導致回應含有比找出客戶點餐的菜單品項所需更多的 JSON 欄位。您可以加入更具體的輸出限制來改善指示，如下表所示：

| Yes |
|---|
| **Prompt:** ``` Extract the items from this transcript in JSON and separate drinks from food. Transcript: Speaker 1 (Customer): Hi, can I get a cheeseburger and large fries, please? Speaker 2 (Restaurant employee): Coming right up! Anything else you'd like to add to your order? Speaker 1: Hmmm, maybe a small orange juice. And could I get the fries with ketchup on the side? Speaker 2: No problem, one cheeseburger, one large fries with ketchup on the side, and a small orange juice. That'll be $5.87. Drive through to the next window please. ``` **Response:** ``` { "drinks": [ "orange juice" ], "food": [ "cheeseburger", "large fries" ] } ``` (gemini-pro) |

套用指示原則後，這個範例從含有過多
資料的回應，變成恰好含有此用途所需資料的回應。使用
指示原則的指示能協助您引導模型，為您的用途提供最有幫助的回應。
