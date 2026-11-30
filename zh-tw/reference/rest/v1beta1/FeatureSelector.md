---
title: "FeatureSelector"
original_title: "FeatureSelector"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FeatureSelector"
lastmod: "2026-06-09T17:57:34+00:00"
---

# FeatureSelector

EntityType 的 Feature 選取器。
欄位 `idMatcher` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FeatureSelector#IdMatcher`)`` 必填。根據 id 比對 Feature。

| JSON 表示法 |
|---|
| ``` { "idMatcher": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FeatureSelector#IdMatcher`) } } ``` |

## IdMatcher

依 feature id 比對 EntityType 的 Feature。
欄位 `ids[]` `string` 必填。`ids` 接受下列值：

- 僅包含 `*` 的單一元素清單，可選取目標 EntityType 中的所有 Feature；或
- 僅包含 feature ID 的清單，僅選取目標 EntityType 中具有這些 ID 的 Feature。

| JSON 表示法 |
|---|
| ``` { "ids": [ string ] } ``` |