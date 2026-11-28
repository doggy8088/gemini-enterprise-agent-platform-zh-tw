---
title: "支援的文件"
original_title: "Supported documents"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/supported-documents"
lastmod: "2026-11-20T00:25:30+00:00"
---

Gemini Enterprise Agent Platform 上的 RAG Engine 支援 [VPC-SC 安全控制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/security-controls.md.txt) 與
CMEK，但不支援資料落地（data residency）與 AXT 安全控制。

預設剖析器支援下列檔案類型及其檔案大小上限：

| 檔案類型 | 檔案大小上限 |
|---|---|
| Google 文件 | 自 Google Workspace 匯出時為 10 MB |
| Google 繪圖 | 自 Google Workspace 匯出時為 10 MB |
| Google 簡報 | 自 Google Workspace 匯出時為 10 MB |
| HTML 檔案 | 10 MB |
| JSON 檔案 | 10 MB |
| JSONL 或 NDJSON 檔案 | 10 MB |
| Markdown 檔案 | 10 MB |
| Microsoft PowerPoint 簡報（PPTX 檔案） | 10 MB |
| Microsoft Word 文件（DOCX 檔案） | 50 MB |
| PDF 檔案 | 50 MB |
| 文字檔案 | 10 MB |

[LLM Parser](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/llm-parser.md.txt) 還支援其他檔案類型。

RAG Engine 也可以搭配其他文件類型使用，但產生的回應品質可能較低。

## 後續步驟

- [微調 RAG 轉換](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/fine-tune-rag-transformations.md.txt)
