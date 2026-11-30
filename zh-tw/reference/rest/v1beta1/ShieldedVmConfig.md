---
title: "ShieldedVmConfig"
original_title: "ShieldedVmConfig"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ShieldedVmConfig"
lastmod: "2026-06-09T17:56:40+00:00"
---

# ShieldedVmConfig

一組 Shielded Instance 選項。請參閱[使用受支援 Shielded VM 功能的映像檔](https://cloud.google.com/compute/docs/instances/modifying-shielded-vm)。
欄位 `enableSecureBoot` `boolean` 定義執行個體是否已啟用 [Secure Boot](https://cloud.google.com/compute/shielded-vm/docs/shielded-vm#secure-boot)。

Secure Boot 會驗證所有開機元件的數位簽章，若簽章驗證失敗則停止開機程序，藉此協助確保系統僅執行正版軟體。

| JSON 表示法 |
|---|
| ``` { "enableSecureBoot": boolean } ``` |
