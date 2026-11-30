---
title: "PublisherModelEulaAcceptance"
original_title: "PublisherModelEulaAcceptance"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/PublisherModelEulaAcceptance"
lastmod: "2026-06-09T17:57:11+00:00"
---

# PublisherModelEulaAcceptance

回應訊息，適用於 \[ModelGardenService.UpdatePublisherModelEula\]\[\]。
欄位 `projectNumber` `string (https://developers.google.com/discovery/v1/type-format format)` 要求存取指定模型的專案編號。
`publisherModel` `string` 發布者模型的資源名稱。
`publisherModelEulaAcked` `boolean` EULA 內容的接受狀態。

| JSON 表示法 |
|---|
| ``` { "projectNumber": string, "publisherModel": string, "publisherModelEulaAcked": boolean } ``` |