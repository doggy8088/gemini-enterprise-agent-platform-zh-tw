---
title: "管理您的 RAG 語料庫"
original_title: "Manage Your RAG Corpus"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/manage-your-rag-corpus"
lastmod: "2026-11-20T00:25:24+00:00"
---

Gemini Enterprise Agent Platform 上的 RAG Engine 支援 [VPC-SC 安全控制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/security-controls.md.txt) 與
CMEK。不支援資料落地（data residency）與 AXT 安全控制。

本頁說明如何透過語料庫管理與檔案管理，管理您用於 RAG 工作的語料庫。

## 語料庫管理

語料庫（corpus，又稱為索引）是文件或資訊來源的集合。您可以查詢語料庫，擷取相關脈絡以
生成回應。第一次建立語料庫時，處理過程
可能需要多花一分鐘左右。

支援下列語料庫操作：

| 操作 | 說明 | 參數 | 範例 |
|---|---|---|---|
| 建立 RAG 語料庫。 | 建立 RAG 語料庫，以匯入或上傳文件。如果您使用 VPC-SC，且是第一次呼叫 `createRagCorpus` 而呼叫傳回錯誤，請稍等幾分鐘後再重試。 | [建立參數 v1beta1](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora/create.md.txt) [建立參數 v1](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.ragCorpora/create.md.txt) |
| 更新 RAG 語料庫。 | 更新先前建立的 RAG 語料庫，以匯入或上傳文件。 | [更新參數 v1beta1](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora/patch.md.txt) [更新參數 v1](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.ragCorpora/patch.md.txt) |
| 列出 RAG 語料庫。 | 列出所有 RAG 語料庫。 | [列出參數 v1beta1](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora/list.md.txt) [列出參數 v1](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.ragCorpora/list.md.txt) |
| 取得 RAG 語料庫。 | 取得描述 RAG 語料庫的中繼資料。 | [取得參數 v1beta1](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora/get.md.txt) [取得參數 v1](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.ragCorpora/get.md.txt) |
| 刪除 RAG 語料庫。 | 刪除 RAG 語料庫。 | [刪除參數 v1beta1](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora/delete.md.txt) [刪除參數 v1](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.ragCorpora/delete.md.txt) |

不支援對語料庫同時執行多項操作。詳情請參閱
[v1beta1 的 RAG API 參考文件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora)
或 [v1 的 RAG API 參考文件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.ragCorpora)。

### 檔案管理

支援下列檔案操作：

| 操作 | 說明 | 參數 | 範例 |
|---|---|---|---|
| 上傳 RAG 檔案。 | 從本機儲存空間上傳檔案，並附上額外資訊，為 LLM 提供脈絡，以生成更準確的回應。 | [上傳參數 v1beta1](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/media/upload.md.txt) [上傳參數 v1](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/media/upload.md.txt) |
| 匯入 RAG 檔案。 | 將一組檔案從其他儲存空間匯入某個儲存位置。 | [匯入參數 v1beta1](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora.ragFiles/import.md.txt) [匯入參數 v1](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.ragCorpora.ragFiles/import.md.txt) |
| 列出 RAG 檔案。 | 列出 RAG 語料庫中的所有檔案。 | [列出參數 v1beta1](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora.ragFiles/list.md.txt) [列出參數 v1](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.ragCorpora.ragFiles/list.md.txt) |
| 取得 RAG 檔案。 | 取得 RAG 檔案的詳細資訊，供 LLM 使用。 | [取得參數 v1beta1](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora.ragFiles/get.md.txt) [取得參數 v1](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.ragCorpora.ragFiles/get.md.txt) |
| 刪除 RAG 檔案。 | 從 RAG 語料庫中刪除檔案。 | [刪除參數 v1beta1](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora.ragFiles/delete.md.txt) [刪除參數 v1](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.ragCorpora.ragFiles/delete.md.txt) |

## 後續步驟

- [Gemini Enterprise Agent Platform 上 RAG Engine 的配額](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/quotas.md.txt#rag-engine-quotas)

- 如要進一步瞭解 Gemini Enterprise Agent Platform 上的 RAG Engine，請參閱
  下列參考文件：

  - [`RagEngineConfig`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/RagEngineConfig.md.txt)

  - [`RagChunk`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/RagChunk.md.txt)

  - [`RagContexts`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/RagContexts.md.txt)

  - [`RagFileTransformationConfig`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/RagFileTransformationConfig.md.txt)

  - [`RagQuery`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/RagQuery.md.txt)
