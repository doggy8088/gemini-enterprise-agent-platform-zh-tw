---
title: "微調 RAG 轉換"
original_title: "Fine-tune RAG Transformations"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/fine-tune-rag-transformations"
lastmod: "2026-11-20T00:25:16+00:00"
---

Gemini Enterprise Agent Platform 上的 RAG Engine 支援 [VPC-SC 安全控制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/security-controls.md.txt) 與 CMEK。不支援資料落地與 AXT 安全控制。

文件擷取後，Gemini Enterprise Agent Platform 上的 RAG Engine 會執行一組轉換，為索引準備資料。您可以使用下列參數控制您的使用案例：

| 參數 | 說明 |
|---|---|
| `chunk_size` | 文件擷取至索引時，會分割成多個區塊 (chunk)。`chunk_size` 參數（以 token 為單位）指定區塊的大小。預設區塊大小為 1,024 個 token。 |
| `chunk_overlap` | 預設情況下，文件分割成區塊時會帶有一定量的重疊，以提升相關性與檢索品質。預設區塊重疊為 256 個 token。 |

較小的區塊大小表示嵌入更精確。較大的區塊大小表示嵌入可能更概括，但可能遺漏特定細節。

舉例來說，若您將 1,000 個單字轉換為原本供 200 個單字使用的嵌入陣列，可能會遺漏細節。每個區塊的嵌入容量是固定的。大段文字可能無法放入小視窗模型中。

## 後續步驟

- 使用 [搭配 RAG Engine 使用 Document AI 版面解析器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/layout-parser-integration)。
