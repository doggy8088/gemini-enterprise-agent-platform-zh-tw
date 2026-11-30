---
title: "ApiKeyConfig"
original_title: "ApiKeyConfig"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ApiKeyConfig"
lastmod: "2026-06-09T17:57:25+00:00"
---

# ApiKeyConfig

API 密鑰。
欄位 `apiKeySecretVersion` `string` 必要。儲存 API 金鑰的 SecretManager 密鑰版本資源名稱。例如 projects/{project}/secrets/{secret}/versions/{version}
`apiKeyString` `string` API 金鑰字串。

必須設定此欄位或 `apiKeySecretVersion` 其中之一。

| JSON representation |
|---|
| ``` { "apiKeySecretVersion": string, "apiKeyString": string } ``` |
