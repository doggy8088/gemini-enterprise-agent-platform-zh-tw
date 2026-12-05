---
title: "Gemini 2.5 Flash Live API"
original_title: "Gemini 2.5 Flash Live API"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-live-api"
lastmod: "2026-12-04T20:25:38+00:00"
---

具備 Gemini Live API 原生音訊功能的 Gemini 2.5 Flash，為
[Gemini Live API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api.md.txt) 提供尖端的原生音訊功能。除了
標準的 Gemini Live API 功能外，本模型還包括：

- **音訊品質提升：** 體驗大幅改善的音訊品質，感覺就像在與真人交談。
- **語音品質與適應性提升：** Gemini Live API 原生音訊以 [24 種語言](https://docs.cloud.google.com/text-to-speech/docs/chirp3-hd.md.txt#language_availability) 的 [30 種 HD 語音](https://docs.cloud.google.com/text-to-speech/docs/chirp3-hd.md.txt#voice_options)，提供更豐富、更自然的語音互動。
- **推出 [Proactive Audio](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/configure-gemini-capabilities.md.txt#use-proactive-audio)：**（預覽）啟用 Proactive Audio 後，模型只會在相關時才回應。模型只會針對指向裝置的查詢，主動生成文字轉錄稿與音訊回應，不會回應非指向裝置的查詢。
- **推出 Affective Dialog：** 使用 Gemini Live API 原生音訊的模型能理解使用者的情緒表達並做出適當回應，讓對話更細膩。
- **插話功能改善：** 即使在吵雜的環境中，也能更自然、更可靠地打斷 Gemini。
- **函式呼叫更可靠：** 我們提高了觸發率，讓 Gemini 能成功執行您定義的函式，支援您的使用情境。
- **轉錄更準確：** 音訊轉文字的轉錄準確度已大幅提升。若想獲得更好的結果，您可以提供語言提示，引導模型使用正確的語言。詳情請參閱[為工作階段啟用音訊轉錄](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/start-manage-session.md.txt#enable-audio-transcription)。
- **流暢的多語言支援：** 以多種語言與 Gemini 交談，它會毫不費力地在語言之間切換，無需任何預先設定。語言不再是障礙。


如需 Gemini Live API 的更多資訊，請參閱：

- 我們的[獨立 Gemini Live API 文件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api.md.txt)。
- 我們的 [Gemini Live API 支援的音訊格式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api.md.txt#supported-audio-formats)。
- 我們的 [Gemini Live API 同時連線工作階段限制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/start-manage-session.md.txt#max-concurrent-sessions)。


[在 Agent Studio 中試用](https://console.cloud.google.com/agent-platform/studio/multimodal-live?model=gemini-live-2.5-flash-native-audio)


[定價](https://cloud.google.com/model-garden/pricing)

| 模型 ID | `gemini-live-2.5-flash-native-audio` ||
| 模態 | 文字 輸入與輸出 圖片 僅輸入 音訊 輸入與輸出 影片 僅輸入 ||
| Token 限制 | 上下文視窗 | 128K |
| Token 限制 | 輸出 token 上限 | 64K |
| 同時連線工作階段上限 | [1000](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/start-manage-session.md.txt#maximum_concurrent_sessions) ||
| 功能 | - [思考](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/thinking.md.txt) 不支援 - [系統指令](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/system-instruction-introduction.md.txt) 支援 - [結構化輸出](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/control-generated-output.md.txt) 不支援 - [上下文快取](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/context-cache/context-cache-overview.md.txt) 不支援 - [RAG Engine](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-overview.md.txt) 不支援 - [微調](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning.md.txt) 不支援 - [代理式影片理解](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/video-understanding.md.txt#agentic-video-processing) 不支援 ||
| 工具 | - [接地](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/overview.md.txt) 支援 Google Search、Web Grounding for Enterprise - [程式碼執行](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/code-execution.md.txt) 不支援 - [函式呼叫](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/function-calling.md.txt) 支援 - [URL 上下文](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/url-context.md.txt) 不支援 - [電腦使用](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/computer-use.md.txt) 不支援 ||
| API | - [GenerateContent API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/inference.md.txt) 不支援 - [Interactions API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/interactions.md.txt) 不支援 - [Gemini Live API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api.md.txt) 支援 - [Count Tokens API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/get-token-count.md.txt) 不支援 - [Chat Completions API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/migrate/openai/overview.md.txt) 不支援 ||
| 使用選項 | - [Provisioned Throughput](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput.md.txt) 支援 - [批次推論](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/batch-inference.md.txt) 不支援 - [Pay-as-you-go](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deploy/consumption-options.md.txt) 支援 Standard PayGo - - [Deferred tier](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deferred-tier.md.txt) 不支援 - [固定配額](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/quotas.md.txt) 不支援 ||
| 技術規格 | **圖片** | - 每個提示詞的圖片數量上限：3,000 - 內嵌資料或在主控台直接上傳時，每個檔案的大小上限：7 MB - 來自 Google Cloud Storage 的每個檔案大小上限：30 MB - 支援的 MIME 類型：`image/png`、`image/jpeg`、`image/webp`、`image/heic`、`image/heif` |
| 技術規格 |
| 技術規格 |
| 技術規格 |
|---|---|---|
| **影片** | - 標準解析度：768 x 768 - 支援的 MIME 類型：`video/x-flv`、`video/quicktime`、`video/mpeg`、`video/mpegs`、`video/mpg`、`video/mp4`、`video/webm`、`video/wmv`、`video/3gpp` |
| **音訊** | - 對話長度上限：預設 10 分鐘，可[延長。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/start-manage-session.md.txt#session-extension) - 必要的音訊輸入格式：原始 16 位元 PCM 音訊，16kHz，小端序 - 必要的音訊輸出格式：原始 16 位元 PCM 音訊，24kHz，小端序 - 支援的 MIME 類型：`audio/x-aac`、`audio/flac`、`audio/mp3`、`audio/m4a`、`audio/mpeg`、`audio/mpga`、`audio/mp4`、`audio/ogg`、`audio/pcm`、`audio/wav`、`audio/webm` |
| **參數預設值** | - 語音起始敏感度：低 - 語音結束敏感度：高 - 前綴填充：0 - 上下文大小上限：128K |
| 詳情請參閱 [Security controls](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/security-controls.md.txt)。 ||


^†^ 上列淘汰日期是指 Gemini Enterprise Agent Platform 停止支援的日期。在這些日期過後，模型可能
仍可透過 Gemini API 存取。Gemini API 不是 Google Cloud 提供的服務，並受其自身服務條款約束。
詳情請參閱
[Gemini API 文件](https://ai.google.dev/)。
