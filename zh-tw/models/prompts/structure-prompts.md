---
title: "為提示詞加上結構"
original_title: "Structure prompts"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/structure-prompts"
lastmod: "2026-11-20T00:25:30+00:00"
---

提示詞的結構方式會影響模型解析提示詞中資訊的能力，也能幫助模型正確理解該如何運用所提供的資訊。若要為提示詞加上結構，您可以使用前綴或 XML 標籤，來分隔提示詞的不同部分或組成元素。

## 使用前綴為簡單提示詞加上結構

前綴是一個單字或片語，後面接著冒號，用來標示提示詞中的資訊。在下列範例中，"TASK:、"CLASSES:," 與 "OBJECTS:" 就是前綴。

|---|
| **Prompt:** ``` TASK: Classify the OBJECTS. CLASSES: - Large - Small OBJECTS: - Rhino - Mouse - Snail - Elephant ``` **Response:** ``` - Rhino: Large - Mouse: Small - Snail: Small - Elephant: Large ``` (gemini-pro) |

## 使用 XML 與其他分隔符號為複雜提示詞加上結構

對於複雜的提示詞，請使用 XML 與其他分隔符號來分隔提示詞的各個組成元素。對於複雜且冗長的提示詞組成元素，您可以使用 `BEGIN` 與 `END` 或 `{}` 區段分隔符號，將它們與實際指示清楚區分開來。

```
You are a chatbot agent answering  customer's questions in a chat.
Your task is to answer the customer's question using the data provided in the <DATA> section.
  - You can access order history in the <ORDERS> section including email id and order total
    with payment summary.
  - Refer to <ORDERLINES> for item level details within each order in <ORDERS>.

Today is 2024-01-29

<DATA>
<ORDERS>
{OrderId|CustomerEmail|CreatedTimestamp|IsCancelled|OrderTotal|PaymentSummary
CC10182|222larabrown@gmail.com|2024-01-19|true|0.0|Not available
CC10183|baklavainthebalkans@gmail.com|2024-01-19|true|0.0|Not available}
{...}
...
</ORDERS>

<ORDERLINES>
OrderId|OrderLineId|CreatedTimestamp|ItemDescription|Quantity|FulfillmentStatus|ExpectedDeliveryDate
|ActualDeliveryDate|ActualShipDate|ExpectedShipDate|TrackingInformation|ShipToAddress|CarrierCode|De
liveryMethod|UnitPrice|OrderLineSubTotal|LineShippingCharge|TotalTaxes|Payments CC10182|1||Shorts|0.
0|unshipped|2024-01-31|2024-02-01|2024-01-30|2024-01-29||||ShipToAddress|115.99|0.0|0.0|0.0|
...
</ORDERLINES>
</DATA>

<INSTRUCTIONS>
- If there is no data that can help answer the question, respond with "I do not have this
  information. Please contact customer service".
- You are allowed to ask a follow up question if it will help narrow down the data row customer may
  be referring to.
- You can only answer questions related to order history and amount charged for it. Include OrderId
  in the response, when applicable.
- For everything else, please redirect to the customer service agent. 
- Answer in plain English and no sources are required
- Chat with the customer so far is under the CHAT section.
</INSTRUCTIONS>

QUESTION: How much did I pay for my last order?
ANSWER:
```
