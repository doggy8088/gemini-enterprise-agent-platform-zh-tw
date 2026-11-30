---
title: "AutomaticResources"
original_title: "AutomaticResources"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/AutomaticResources"
lastmod: "2026-06-09T17:57:11+00:00"
---

# AutomaticResources

對在很大程度上由 Agent Platform 決定、僅需少量額外設定的資源所做的描述。支援這些資源的每個 Model 都會記錄其專屬準則。
欄位 `minReplicaCount` `integer` 不可變更。將一律部署的複本數量下限。若針對它的流量增加，可能會動態部署到更多複本，最多可達 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/AutomaticResources#FIELDS.max_replica_count`；流量減少時，部分額外複本可能會被釋放。若請求的值過大，部署將會出錯。
`maxReplicaCount` `integer` 不可變更。流量增加時可部署的複本數量上限。若請求的值過大，部署將會出錯；但若部署成功，則保證可擴充至該數量的複本（服務中斷除外）。若流量增加到超過其上限複本可處理的程度，部分流量將會被捨棄。若未提供此值，則假設在高流量下擴充沒有上限，不過 Agent Platform 可能無法擴充超過特定複本數量。

| JSON 表示法 |
|---|
| ``` { "minReplicaCount": integer, "maxReplicaCount": integer } ``` |
