---
title: "EnterpriseWebSearch"
original_title: "EnterpriseWebSearch"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/EnterpriseWebSearch"
lastmod: "2026-06-09T17:57:02+00:00"
---

# EnterpriseWebSearch

用於搜尋公開網路資料的工具，由 Agent Platform Search 提供支援，並符合 Sec4 合規要求。
Fields `excludeDomains[]` `string` 選用。要從搜尋結果中排除的網域名稱清單。預設上限為 2000 個網域。
`blockingConfidence` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/PhishBlockThreshold`)`` 選用。信心水準達到所選值 \& 以上的網站，將從搜尋結果中遭到封鎖。

| JSON 表示法 |
|---|
| ``` { "excludeDomains": [ string ], "blockingConfidence": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/PhishBlockThreshold`) } ``` |
