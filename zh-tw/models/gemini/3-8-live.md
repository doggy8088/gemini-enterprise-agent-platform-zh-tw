---
title: "Gemini 3.8 Live"
original_title: "Gemini 3.8 Live"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-live"
lastmod: "2026-12-04T20:25:38+00:00"
---

Gemini 3.8 Live 是即時對話模型，可透過
[Gemini Live API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api.md.txt) 進行低延遲的雙向語音與影片互動。3.8 Live 支援
動態多語言切換、情感對話、主動式音訊、函式呼叫，以及同步的 [Live Avatar](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/configure-live-avatars.md.txt)
影片合成。

您可以使用 30 種預建 HD 語音（`prebuilt_voice_config`）中的任一種，或每個工作階段的自訂語音範本
（`replicated_voice_config`）來設定語音輸出。支援的語音與語言清單請參閱
[設定語言與語音](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/configure-language-voice.md.txt#voices-supported)。


[在 Agent Studio 中試用](https://console.cloud.google.com/agent-platform/studio/multimodal-live?model=gemini-3.8-live)


[開發人員指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/guides/gemini-3-8-live.md.txt)
[定價](https://cloud.google.com/model-garden/pricing)

| 模型 ID | `gemini-3.8-live` ||
| 模態 | 文字 輸入與輸出 圖片 僅輸入 音訊 輸入與輸出 影片 輸入與輸出 ||
| Token 限制 | 輸入 token 上限 | 128K |
| Token 限制 | 輸出 token 上限 | 64K |
| 同時進行的工作階段數量上限 | [同時進行的工作階段配額](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-live.md.txt#concurrent-session-quotas) 適用於 Gemini Live API 工作階段與 Live Avatar 工作階段。 ||
| 功能 | - [思考](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/thinking.md.txt) 不支援 - [系統指令](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/system-instruction-introduction.md.txt) 支援 - [結構化輸出](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/control-generated-output.md.txt) 不支援 - [上下文快取](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/context-cache/context-cache-overview.md.txt) 不支援 - [RAG Engine](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-overview.md.txt) 不支援 - [微調](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning.md.txt) 不支援 - [代理式影片理解](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/video-understanding.md.txt#agentic-video-processing) 不支援 ||
| 工具 | - [接地](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/overview.md.txt) Google Search、Web Grounding for Enterprise 支援 - [程式碼執行](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/code-execution.md.txt) 不支援 - [函式呼叫](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/function-calling.md.txt) 支援 - [URL 上下文](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/url-context.md.txt) 不支援 - [電腦使用](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/computer-use.md.txt) 不支援 ||
| API | - [GenerateContent API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/inference.md.txt) 不支援 - [Interactions API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/interactions.md.txt) 不支援 - [Gemini Live API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api.md.txt) 支援 - [Count Tokens API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/get-token-count.md.txt) 不支援 - [Chat Completions API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/migrate/openai/overview.md.txt) 不支援 ||
| 使用選項 | - [Provisioned Throughput](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput.md.txt) 支援 - [批次推論](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/batch-inference.md.txt) 不支援 - [Pay-as-you-go](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deploy/consumption-options.md.txt) Standard PayGo 支援 - [Deferred tier](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deferred-tier.md.txt) 不支援 - [固定配額](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/quotas.md.txt) 不支援 ||
| 技術規格 | **文字** | - 支援的 MIME 類型：`text/plain` |
| 技術規格 |
| 技術規格 |
| 技術規格 |
|---|---|---|
| **圖片** | - 標準輸入解析度：768 x 768 - 自訂虛擬人像參考圖片的最低解析度：704 x 1280（直向）或 1280 x 704（橫向） - 支援的 MIME 類型：`image/png`、`image/jpeg`、`image/webp`、`image/heic`、`image/heif` |
| **音訊** | - 每個提示詞的音訊檔案數量上限：1-stream - 必要的音訊輸入格式：16kHz 的原始 16 位元 PCM 音訊，little-endian - 必要的音訊輸出格式：24kHz 的原始 16 位元 PCM 音訊，little-endian - 支援的 MIME 類型：`audio/x-aac`、`audio/flac`、`audio/mp3`、`audio/m4a`、`audio/mpeg`、`audio/mpga`、`audio/mp4`、`audio/ogg`、`audio/pcm`、`audio/wav`、`audio/webm`、`audio/mpa` |
| **影片** | - 標準輸入解析度：768 x 768（1 FPS） - Live Avatar 輸出最低解析度：704 x 1280（直向）或 1280 x 704（橫向），24 FPS - 支援的 MIME 類型：`video/x-flv`、`video/quicktime`、`video/mpeg`、`video/mpegs`、`video/mpg`、`video/mp4`、`video/webm`、`video/wmv`、`video/3gpp` |
| **[ML 處理](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/data-residency.md.txt)** | - 多區域：`us`、`eu` |
| **[Provisioned Throughput](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/supported-models.md.txt)** | - 多區域：`us`、`eu` - 美國：`us-central1` - 亞太地區：`asia-south1` |
| **[Standard PayGo](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/standard-paygo.md.txt)** | - 多區域：`us`、`eu` - 美國：`us-central1` - 亞太地區：`asia-south1` |
| 詳情請參閱 [Security controls](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/security-controls.md.txt)。 ||


^†^ 上列淘汰日期是指 Gemini Enterprise Agent Platform 停止支援的日期。在這些日期過後，模型可能
仍可透過 Gemini API 存取。Gemini API 不是 Google Cloud 提供的服務，並受其自身服務條款約束。
詳情請參閱
[Gemini API 文件](https://ai.google.dev/)。

## 同時進行的工作階段配額

當您使用 Gemini 3.8 Live（`gemini-3.8-live`）時，
同時進行的工作階段配額同時適用於 Gemini Live API 工作階段與 Live
Avatar 工作階段。同時進行的工作階段配額會在工作階段開始時檢查，
因此無論您使用 [Standard pay-as-you-go
（Standard PayGo）](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/standard-paygo) 或
[Provisioned Throughput](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput.md.txt)，這些限制都適用。

如要查看您專案的具體同時進行工作階段限制，請
依下列步驟操作：

1. 在 Google Cloud 主控台中，前往**配額與系統限制**頁面。

   [前往配額與系統限制](https://console.cloud.google.com/iam-admin/quotas)
2. 在**篩選器**欄位中輸入 `gemini-3.8-live` 並按下
   <kbd>Enter</kbd>，即可查看您專案的同時進行工作階段限制。
