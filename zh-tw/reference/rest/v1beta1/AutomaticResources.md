---
title: "AutomaticResources"
original_title: "AutomaticResources"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/AutomaticResources"
lastmod: "2026-06-09T17:57:07+00:00"
---

# AutomaticResources

關於資源的說明，這些資源在很大程度上由 Agent Platform 決定，只需要少量額外設定。支援這些資源的每個模型都會記載其特定的指引。
欄位 `minReplicaCount` `integer` 不可變更。將一律部署的複本數量下限。若流量增加，可能會動態部署到更多複本，最多達到 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/AutomaticResources#FIELDS.max_replica_count`，而隨著流量減少，其中一些額外複本可能會被釋放。若請求的值過大，部署將會出錯。
`maxReplicaCount` `integer` 不可變更。流量增加時可部署的複本數量上限。若請求的值過大，部署將會出錯，但若部署成功，則保證能夠擴充至該數量的複本（服務中斷除外）。若流量增加到超過上限複本可處理的程度，部分流量將會被捨棄。若未提供此值，將假設在高流量下擴充沒有上限，但 Agent Platform 可能無法擴充超過特定複本數量。

| JSON representation |
|---|
| ``` { "minReplicaCount": integer, "maxReplicaCount": integer } ``` |
