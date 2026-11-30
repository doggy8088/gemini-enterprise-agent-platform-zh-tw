---
title: "NetworkSpec"
original_title: "NetworkSpec"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/NetworkSpec"
lastmod: "2026-06-09T17:56:40+00:00"
---

# NetworkSpec

網路規格。
欄位 `enableInternetAccess` `boolean` 是否啟用公開網際網路存取權。預設為 false。
`network` `string` Google Compute Engine [網路](https://cloud.google.com//compute/docs/networks-and-firewalls#networks) 的完整名稱
`subnetwork` `string` 此執行個體所屬子網路的名稱。格式：`projects/{project_id_or_number}/regions/{region}/subnetworks/{subnetwork_id}`

| JSON 表示法 |
|---|
| ``` { "enableInternetAccess": boolean, "network": string, "subnetwork": string } ``` |
