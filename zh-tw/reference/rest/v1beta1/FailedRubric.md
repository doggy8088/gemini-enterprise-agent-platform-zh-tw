---
title: "FailedRubric"
original_title: "FailedRubric"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FailedRubric"
lastmod: "2026-06-09T17:56:17+00:00"
---

# FailedRubric

代表某個失敗的評分標準及其相關分析。
欄位 `rubricId` `string` 該評分標準的唯一 ID（若可從指標來源取得）。用戶端使用此 ID 查詢對應的評分標準判定結果。
`classificationRationale` `string` Loss Analysis Classifier 提供的理由，說明為何此失敗會對應到這個特定的 Loss Cluster。例如："The agent claimed an action without a tool call, matching 'Hallucination of Action'."

| JSON 表示法 |
|---|
| ``` { "rubricId": string, "classificationRationale": string } ``` |