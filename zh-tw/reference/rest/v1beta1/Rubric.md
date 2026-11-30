---
title: "Rubric"
original_title: "Rubric"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Rubric"
lastmod: "2026-09-26T03:40:45+00:00"
---

代表單一可測試評估準則的訊息。一個輸入提示詞可以有多個評分標準。
欄位 `rubricId` `string` 評分標準的唯一識別碼。此 ID 用於參照此評分標準，例如在 RubricVerdict 中。
`content` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Rubric#Content`)`` 必填。評分標準實際的可測試準則。
`type` `string` 選填。評分標準的類型標示，可供系統或使用者了解其評估或解讀方式。建議使用一致、定義明確的大寫蛇形命名法字串。範例："SUMMARIZATION_QUALITY"、"SAFETY_HARMFUL_CONTENT"、"INSTRUCTION_ADHERENCE"。
`importance` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Rubric#Importance`)`` 選填。此評分標準的相對重要性。

| JSON 表示法 |
|---|
| ``` { "rubricId": string, "content": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Rubric#Content`) }, "type": string, "importance": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Rubric#Importance`) } ``` |

## Content

評分標準的內容，定義可測試的準則。
欄位 `content_type` `Union type` 定義評分標準的內容特定類型。以下是互斥欄位清單。在回應中最多只會設定其中一個欄位：`property` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Rubric#Property`)`` 根據特定屬性制定的評估準則。
互斥欄位結束。

| JSON 表示法 |
|---|
| ``` { // content_type "property": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Rubric#Property`) } // Union type } ``` |

## Property

定義根據特定屬性制定的準則。
欄位 `description` `string` 受評估屬性的說明。範例："The model's response is grammatically correct."

| JSON 表示法 |
|---|
| ``` { "description": string } ``` |

## Importance

評分標準的重要性程度。

| 列舉 ||
|---|---|
| `IMPORTANCE_UNSPECIFIED` | 未指定重要性。 |
| `HIGH` | 高重要性。 |
| `MEDIUM` | 中等重要性。 |
| `LOW` | 低重要性。 |
