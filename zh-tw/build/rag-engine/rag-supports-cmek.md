---
title: "RAG 支援 CMEK"
original_title: "RAG supports CMEK"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-supports-cmek"
lastmod: "2026-11-20T00:25:24+00:00"
---

Gemini Enterprise Agent Platform 上的 RAG Engine 支援 [VPC-SC 安全控制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/security-controls.md.txt) 與
CMEK，但不支援資料落地（data residency）與 AXT 安全控制。

本頁說明如何為 Gemini Enterprise Agent Platform 上的 RAG Engine 啟用 CMEK。

## 總覽

RAG Engine 提供完善的選項，讓您管理靜態資料的加密方式。依預設，`RagManagedDb` 內的所有使用者資料都會使用 Google 擁有且由 Google 管理的加密金鑰進行加密，這也是預設設定。此預設設定可確保您的資料安全無虞，且無需任何額外設定。

如果您需要更全面地掌控用於加密的金鑰，RAG Engine 支援 [Customer-managed encryption keys (CMEK)](https://docs.cloud.google.com/kms/docs/cmek.md.txt)。透過 CMEK，您可以使用在 Cloud Key Management Service (Cloud KMS) 中管理的加密金鑰，來保護您的 RAG 語料庫資料。

## 為您的 RAG 語料庫設定加密金鑰

如要設定加密金鑰，請按照[設定您的 Cloud KMS 金鑰並授予權限](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/use-ragmanageddb-with-rag#set-up-your-kms-key-and-grant-permissions)中的步驟操作。

## Gemini Enterprise Agent Platform 上 RAG Engine 的 CMEK 限制

Gemini Enterprise Agent Platform 上的 RAG Engine 支援 CMEK，但有以下限制：

- 在建立 RAG 語料庫之前，您必須先手動啟用 RAG 服務帳戶。詳細操作說明請參閱[將權限授予 RAG Engine 服務代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/use-ragmanageddb-with-rag#grant-permissions-to-rag-engine-service-agent)。

- CMEK 僅支援類型為 `RagManagedDb` 的 `RagVectorDbConfig`。

- `encryption_spec` 欄位定義 Cloud KMS 金鑰，且此欄位不可變更，也就是說，在 RAG 語料庫建立後，無法再啟用或停用 CMEK。

- 每個專案在每個區域最多可使用 50 把不重複的 Cloud KMS 金鑰來建立 RAG 語料庫。

## 後續步驟

- 如需管理加密的相關資訊，請參閱[管理您的加密](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/use-ragmanageddb-with-rag#manage_your_encryption)。

- 如需 RAG Engine 的更多資訊，請參閱
  [Gemini Enterprise Agent Platform 上的 RAG Engine 總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-overview)。

- 如需進一步瞭解靜態資料，請參閱[資料落地](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/data-residency.md.txt)。

- 如需進一步瞭解 RAG API 方法與資源，請參閱
  [Agent Platform API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest)。
