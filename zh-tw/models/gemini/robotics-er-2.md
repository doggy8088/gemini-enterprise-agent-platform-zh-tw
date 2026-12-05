---
title: "Gemini Robotics ER 2"
original_title: "Gemini Robotics ER 2"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/robotics-er-2"
lastmod: "2026-12-04T20:25:38+00:00"
---

> [!WARNING]
> **Preview**
>
>
> This feature is a Generative AI Preview offering, subject to the "Pre-GA
> Offerings Terms" of the
> [Service Specific Terms](https://docs.cloud.google.com/terms/service-terms#1) and the
> [Additional Terms for Generative AI Preview Products](https://cloud.google.com/terms/genai-preview-products). Pre-GA features
> are available "as is" and might have limited support. For more information,
> see the [launch
> stage descriptions](https://cloud.google.com/products/#product-launch-stages).
>
>
> For this Generative AI Preview offering, Customers may elect to use it for
> production or commercial purposes, or disclose Generated Output to
> third-parties, and may process personal data as outlined in the
> [Cloud Data Processing Addendum](https://cloud.google.com/terms/data-processing-addendum), subject to the obligations and
> restrictions described in the agreement under which you access Google
> Cloud.

<br />

Gemini Robotics ER 2（`gemini-robotics-er-2-preview`）是
Gemini Enterprise Agent Platform 上提供的*視覺語言模型*（VLM），能對機器人的實體環境進行
精確推理。它以
Gemini 3.5 Flash 為基礎，專精於具身推理能力，
例如空間推理、指向、儀器判讀、機器人影片
理解（包括時刻查找與進度分類），以及
多步驟的機器人與工具編排。

如需設定說明、程式碼範例與功能指南，請參閱
[Gemini Robotics ER 2 總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/gemini-robotics-er.md.txt)。


[在 Agent Studio 中試用](https://console.cloud.google.com/agent-platform/studio/multimodal?mode=prompt&model=gemini-robotics-er-2-preview)
[在 Model Garden 中查看](https://console.cloud.google.com/agent-platform/publishers/google/model-garden/gemini-robotics-er-2-preview-info)
[部署範例應用程式](https://console.cloud.google.com/agent-platform/studio/multimodal?mode=prompt&model=gemini-robotics-er-2-preview&deploy=true)
[開發人員指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/gemini-robotics-er.md.txt)
[定價](https://cloud.google.com/gemini-enterprise-agent-platform/generative-ai/pricing#gemini-robotics)
注意：「部署範例應用程式」需要一個已啟用計費與 Agent Platform API 的 Google Cloud 專案。

| 模型 ID | `gemini-robotics-er-2-preview` ||
| 模態 | 文字 輸入與輸出 圖片 僅輸入 音訊 僅輸入 影片 僅輸入 ||
| Token 限制 | 輸入 token 限制 | 131,072 |
| Token 限制 | 輸出 token 限制 | 65,536 |
| 功能 | - [思考](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/thinking.md.txt) 支援 - [系統指令](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/system-instruction-introduction.md.txt) 支援 - [結構化輸出](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/control-generated-output.md.txt) 支援 - [上下文快取](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/context-cache/context-cache-overview.md.txt) 支援隱含上下文快取（記憶體內） - [RAG Engine](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-overview.md.txt) 不支援 - [微調](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning.md.txt) 不支援 - [代理式影片理解](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/video-understanding.md.txt#agentic-video-processing) 不支援 ||
| 工具 | - [接地](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/overview.md.txt) 支援 Google Search、Google Maps - [程式碼執行](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/code-execution.md.txt) 支援 - [函式呼叫](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/function-calling.md.txt) 支援 - [URL 上下文](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/url-context.md.txt) 支援 - [電腦使用](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/computer-use.md.txt) 不支援 ||
| API | - [GenerateContent API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/inference.md.txt) 支援 - [Interactions API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/interactions.md.txt) 不支援 - [Gemini Live API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api.md.txt) 不支援 - [Count Tokens API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/get-token-count.md.txt) 支援 - [Chat Completions API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/migrate/openai/overview.md.txt) 不支援 ||
| 使用選項 | - [Provisioned Throughput](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput.md.txt) 不支援 - [批次推論](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/batch-inference.md.txt) 不支援 - [Pay-as-you-go](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deploy/consumption-options.md.txt) Standard PayGo 支援 - [Deferred 層級](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deferred-tier.md.txt) 不支援 - [固定配額](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/quotas.md.txt) 不支援 ||
| 支援的區域 | **[模型可用性](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations.md.txt)** | - 全域：`global` |
| 支援的區域 |
|---|---|---|
| **[Standard PayGo](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/standard-paygo.md.txt)** | - 全域：`global` |
