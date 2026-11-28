---
title: "使用 RAG 為回應接地"
original_title: "Ground responses using RAG"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/ground-responses-using-rag"
lastmod: "2026-11-20T00:24:58+00:00"
---

接地是一種技術，可用來協助產生更可信、更有幫助且更符合事實的模型回應。當你為生成式 AI 模型回應接地時，就是把回應連結到可驗證的資訊來源。要實作接地，你必須擷取相關的來源資料。建議的最佳做法是使用檢索增強生成（RAG）技術。檢索通常透過搜尋引擎完成，搜尋引擎會使用已嵌入來源文字語意的索引。

也有一些服務與元件 API 實作了 RAG 生命週期，例如 Gemini Enterprise Agent Platform Builder API 上的 Agent Search，可進行混搭式建構（mix-and-match building）。透過混搭式建構，你可以使用下列任一服務或 API 來實作 RAG 解決方案：

- **Grounding generation API**：你可以用它來實作接地，或連結至檢索供應商以完成完整的 RAG 生命週期。
- **Document layout parser**：此解析器集 Document AI 與 Gemini 之大成，專為文件理解而設計。如需版面配置解析器的詳細資訊，請參閱[使用版面配置解析器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/layout-parser-integration.md.txt)。
- **Gemini Enterprise Agent Platform Vector Search**：此搜尋服務效能卓越，並使用高品質的向量資料庫。
- **Check grounding API**：此 API 會將 RAG 輸出與擷取到的事實進行比對，協助確保所有陳述在回應傳回給使用者之前都已完成接地。

## 在 Gemini Enterprise Agent Platform 上使用 RAG Engine 為回應接地

若要使用 RAG Engine 為回應接地，你必須建立提示詞。請按照下列步驟操作：

1. 在 Google Cloud 主控台中，前往 **Agent Studio** 頁面。

   [前往 Agent Studio](https://console.cloud.google.com/agent-platform/studio/multimodal;mode=prompt)
2. 在側邊面板的 **Model settings** 下，前往 **Grounding** 區段，並開啟 **Your data** 切換開關。

3. 在設定窗格中，選取 **RAG Engine** 作為接地來源。

4. 從 **Corpus** 清單中，選取你的語料庫名稱。

5. 在 **Top-K Similarity** 欄位中，選取 **20**（預設值）。

6. 按一下 **Save**。

## 後續步驟

- 如需進一步瞭解負責任 AI 與安全篩選器，請參閱[負責任 AI 最佳做法與 Gemini Enterprise Agent Platform 的安全篩選器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/responsible-ai.md.txt)。
- 如需進一步瞭解 RAG Engine 如何實作 RAG，請參閱 [RAG Engine](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-overview.md.txt)。
