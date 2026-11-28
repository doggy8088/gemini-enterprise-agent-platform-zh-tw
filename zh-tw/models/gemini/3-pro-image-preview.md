---
title: "Gemini 3 Pro Image Preview"
original_title: "Gemini 3 Pro Image Preview"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-pro-image-preview"
lastmod: "2026-09-16T20:35:17+00:00"
---

> [!WARNING]
> **Preview**
>
>
> This product or feature is a Generative AI Preview offering, subject to the
> "Pre-GA Offerings Terms" of the
> [Google Cloud Service Specific Terms](https://cloud.google.com/terms/service-terms). For this Generative AI Preview
> offering, Customers may elect to use it for production or commercial
> purposes, or disclose Generated Output to third-parties, and may process
> personal data as outlined in the
> [Cloud Data Processing Addendum](https://cloud.google.com/terms/data-processing-addendum), subject to the obligations and
> restrictions described in the agreement under which you access Google
> Cloud.

Gemini 3 Pro Image（Nano Banana Pro）專為
因應最具挑戰性的圖片生成而設計，融入了最先進的
推理能力。它是處理複雜與多輪圖片
生成與編輯的最佳模型，準確度更高、圖片品質也更出色。


> [!CAUTION]
> **注意：** 下表說明已淘汰的圖片生成端點及其替代端點。建議您在 2026 年 7 月 17 日之前更新模型端點，以避免服務中斷。
>
> | 已停止提供的端點 | 建議的端點遷移 |
> |---|---|
> | `gemini-3.1-flash-image-preview` | `gemini-3.1-flash-image` |
> | `gemini-3-pro-image-preview` | `gemini-3-pro-image` |
>
<br />

如需使用 Gemini 3 Pro Image
Preview 生成圖片的詳情，請參閱[使用
Gemini 生成與編輯圖片](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/image-generation)。


[在 Agent Studio 中試用](https://console.cloud.google.com/agent-platform/studio/multimodal?model=gemini-3-pro-image-preview)
[在 Model Garden 中查看](https://console.cloud.google.com/agent-platform/publishers/google/model-garden/gemini-3-pro-image-preview)
[部署範例應用程式](https://console.cloud.google.com/agent-platform/studio/multimodal?suggestedPrompt=How+does+AI+work&deploy=true&model=gemini-3-pro-image-preview)
[查看定價](https://cloud.google.com/gemini-enterprise-agent-platform/generative-ai/pricing)
注意：「部署範例應用程式」需要一個已啟用計費與 Agent Platform API 的 Google Cloud 專案。

| 模型 ID | `gemini-3-pro-image-preview` ||
| 模態 | 文字 輸入與輸出 圖片 輸入與輸出 音訊 不支援 影片 不支援 ||
| Token 限制 | 上下文視窗 | 65,536 |
| Token 限制 | 輸出 token 上限 | 32,768 |
| 功能 | - [思考](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/thinking) 支援 - [系統指令](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/system-instruction-introduction) 支援 - [Gemini Live API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api) 不支援 - [結構化輸出](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/control-generated-output) 不支援 - [上下文快取](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/context-cache/context-cache-overview) 不支援 - [Count Tokens](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/get-token-count) 支援 - [RAG Engine](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-overview) 不支援 - [Chat completions](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/migrate/openai/overview) 不支援 - [微調](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tune-models) 不支援 - [URL 上下文](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/url-context) 不支援 - [圖片生成](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/image-generation) 支援圖片生成 - [編輯圖片](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/gemini-edit-images) 支援編輯圖片、多輪圖片編輯 - [交錯的圖片與文字](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/image-generation#interleaved-images) 支援 - [Content Credentials (C2PA)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/content-credentials) 支援 ||
| 工具 | - [接地](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/overview) 支援 Google Search - [程式碼執行](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/code-execution) 不支援 - [函式呼叫](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/function-calling) 不支援 ||
| 使用選項 | - [Provisioned Throughput](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput) 支援 - [批次推論](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/batch-inference) 支援 - [Pay-as-you-go](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deploy/consumption-options) 支援 Standard PayGo、Flex PayGo - [固定配額](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/quotas) 不支援 ||
| 輸入大小限制 | 500 MB ||
| 技術規格 | **圖片** | - 每個提示詞的圖片數量上限：14 - 內嵌資料或透過主控台直接上傳時，每個檔案的大小上限：7 MB - 來自 Google Cloud Storage 的每個檔案大小上限：30 MB - 每個提示詞的輸出圖片數量上限：受限於 32,768 個輸出 token - 支援的長寬比：1:1、3:2、2:3、3:4、4:3、4:5、5:4、9:16、16:9 與 21:9 - 支援的 MIME 類型：`image/png`、`image/jpeg`、`image/webp`、`image/heic`、`image/heif` |
| 技術規格 |
| 技術規格 |
|---|---|---|
| **文字** | - 每個提示詞的檔案數量上限：以 65,536 token 上下文視窗所支援的範圍為準 - 每個檔案的頁數上限：以 65,536 token 上下文視窗所支援的範圍為準 - API 或 Cloud Storage 匯入時，每個檔案的大小上限：50 MB（application/pdf）或 7 MB（text/plain） - 透過主控台直接上傳時，每個檔案的大小上限：7 MB - 支援的 MIME 類型：`application/pdf`、`text/plain` |
| **參數預設值** | - Temperature：0.0-2.0 - topP：0.0-1.0（預設 0.95） - topK：64（固定） - candidateCount：1 |
