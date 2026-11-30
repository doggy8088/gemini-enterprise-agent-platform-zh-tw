---
title: "Explanation"
original_title: "Explanation"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Explanation"
lastmod: "2026-06-09T17:57:11+00:00"
---

# 模型針對指定 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints/explain#body.request_body.FIELDS.instances` 所產生之預測結果（見 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/PredictResponse#FIELDS.predictions`）的說明。
欄位 `attributions[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelExplanation#Attribution`)`` 僅供輸出。依預測輸出分組的特徵歸因。

對於只預測一個輸出的模型，例如只預測一個分數的迴歸模型，只會有一個歸因來說明預測輸出。對於預測多個輸出的模型，例如預測多個類別的多類別模型，每個元素說明一個特定項目。`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelExplanation#Attribution.FIELDS.output_index` 可用於識別此歸因所說明的輸出。

根據預設，我們會為預測類別提供 Shapley 值。不過，您也可以設定說明請求，為任何其他類別產生 Shapley 值。舉例來說，如果模型預測核准貸款申請的機率為 `0.4`，模型的決策是拒絕該申請，因為 `p(reject) = 0.6 > p(approve) = 0.4`，而預設的 Shapley 值會針對拒絕決策計算，而非核准，即使後者可能是正類別。

如果使用者設定了 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExplanationSpec#ExplanationParameters.FIELDS.top_k`，歸因會依 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelExplanation#Attribution.FIELDS.instance_output_value` 以遞減順序排序。如果指定了 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExplanationSpec#ExplanationParameters.FIELDS.output_indices`，歸因會依 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelExplanation#Attribution.FIELDS.output_index`，以其在 outputIndices 中出現的相同順序儲存。
`neighbors[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Explanation#Neighbor`)`` 僅供輸出。範例式說明的最近鄰近項目清單。

對於已啟用範例說明功能的部署模型，attributions 欄位為空，改為填入 neighbors 欄位。

| JSON 表示法 |
|---|
| ``` { "attributions": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelExplanation#Attribution`) } ], "neighbors": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Explanation#Neighbor`) } ] } ``` |

## Neighbor

範例式說明的鄰近項目。
欄位 `neighborId` `string` 僅供輸出。鄰近項目的 ID。
`neighborDistance` `number` 僅供輸出。鄰近項目的距離。

| JSON 表示法 |
|---|
| ``` { "neighborId": string, "neighborDistance": number } ``` |
