---
title: "PrivateServiceConnectConfig"
original_title: "PrivateServiceConnectConfig"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/PrivateServiceConnectConfig"
lastmod: "2026-06-09T17:56:45+00:00"
---

# PrivateServiceConnectConfig

代表 Private Service Connect 的設定。
欄位 `enablePrivateServiceConnect` `boolean` 必填。如果為 true，透過 Private Service Connect 公開 IndexEndpoint。
`projectAllowlist[]` `string` 轉送規則將從這些專案指向服務附件的專案清單。
`pscAutomationConfigs[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/PSCAutomationConfig`)`` 選填。將建立 PSC 端點的專案與網路清單。此欄位僅用於線上推論（Prediction）。
`enableSecurePrivateServiceConnect` `boolean` 選填。如果設為 true，啟用具備 IAM 授權的安全 Private Service Connect。否則，Private Service Connect 將在沒有授權的情況下進行。請注意，如果啟用授權，延遲會略微增加。
`serviceAttachment` `string` 僅供輸出。所產生的服務附件資源名稱。只有在端點透過 PrivateServiceConnect 部署時，才會填入此欄位。

| JSON 表示法 |
|---|
| ``` { "enablePrivateServiceConnect": boolean, "projectAllowlist": [ string ], "pscAutomationConfigs": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/PSCAutomationConfig`) } ], "enableSecurePrivateServiceConnect": boolean, "serviceAttachment": string } ``` |