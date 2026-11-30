---
title: "EncryptionSpec"
original_title: "EncryptionSpec"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/EncryptionSpec"
lastmod: "2026-06-09T17:57:20+00:00"
---

# EncryptionSpec

代表可套用至 Agent Platform 資源的客戶自控加密金鑰規格。
欄位 `kmsKeyName` `string` 必填。用於保護資源的 Cloud KMS 金鑰的資源名稱。

Cloud KMS 金鑰必須與資源位於同一區域。其格式必須為 `projects/{project}/locations/{location}/keyRings/{key_ring}/cryptoKeys/{crypto_key}`。

| JSON 表示法 |
|---|
| ``` { "kmsKeyName": string } ``` |
