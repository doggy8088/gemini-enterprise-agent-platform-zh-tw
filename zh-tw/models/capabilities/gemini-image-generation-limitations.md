---
title: "Gemini 圖像生成限制"
original_title: "Gemini Image Generation Limitations"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/gemini-image-generation-limitations"
lastmod: "2026-11-20T00:25:38+00:00"
---

Gemini 圖像生成有下列限制：

- 若要讓 Gemini 2.5 Flash Image 發揮最佳效能，請使用下列
  語言：EN、es-MX、ja-JP、zh-CN 或 hi-IN。若要讓
  Gemini 3 Pro Image 發揮最佳效能，請使用下列語言：ar-EG、de-DE、EN、
  es-MX、fr-FR、hi-IN、id-ID、it-IT、ja-JP、ko-KR、pt-BR、ru-RU、ua-UA、vi-VN
  以及 zh-CN

- 圖像生成不支援音訊或影片輸入。

- 模型可能無法建立您所要求的確切圖像數量。

- 若要使用 Gemini 2.5 Flash Image 取得最佳結果，單次輸入最多包含
  三張圖像。若要使用 Gemini 3 Pro Image 取得最佳結果，
  單次輸入最多包含 14 張圖像。

- 產生含有文字的圖像時，請先產生文字，然後再
  產生包含該文字的圖像。

- 在下列情況下，圖像或文字生成可能無法如預期運作：

  - 如果提示詞含意不明確，模型可能只會建立文字而不產生圖像。如果您想要圖像，請在請求中明確要求圖像。
    例如「provide images as you go along」。

  - 模型可能會將文字建立為圖像。若要產生文字，請明確
    要求文字輸出。例如「generate narrative text along with
    illustrations」。

  - 模型可能會在尚未完成時就停止產生內容。如果
    發生這種情況，請再試一次或使用不同的提示詞。

  - 如果提示詞可能不安全，模型可能不會處理該
    請求，並回傳表示無法建立不安全圖像的回應。在這種情況下，
    [`FinishReason`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/GenerateContentResponse.md.txt#FinishReason) 為
    `STOP`。

- 當您將產生的圖像儲存至位於不同專案的 Cloud Storage 值區時，
  後續讀取這些圖像的多輪請求，需要呼叫端專案的 Gemini Enterprise Agent Platform 服務代理程式具備
  該 Cloud Storage 值區的讀取權限。詳情請參閱
  [Cloud Storage 輸出限制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/image-generation.md.txt#cloud-storage-output-limitations)。

## 後續步驟

如要進一步瞭解 Gemini 圖像
生成，請參閱下列連結：

- [使用
  Gemini 產生圖像](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/image-generation)

- [使用
  Gemini 編輯圖像](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/gemini-edit-images)

- [Gemini 圖像生成最佳
  做法](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/gemini-image-generation-best-practices)

- [Gemini 圖像生成與負責任 AI](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/gemini-image-responsible-ai.md.txt)
