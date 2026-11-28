---
title: "示範應用程式"
original_title: "Demos"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/demos"
lastmod: "2026-11-20T00:24:58+00:00"
---

本頁彙整了 Gemini Enterprise Agent Platform 上 Gemini Live API 的參考實作範例。從不依賴任何套件的 JavaScript 入門專案，到完整的 React 架構，這些示範展示如何運用 Gemini Live API 與 ADK，建構穩健的即時語音代理程式。

## 示範應用程式

- [React 示範應用程式](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/multimodal-live-api/native-audio-websocket-demo-apps/react-demo-app)：完整的 React 用戶端，具備即時串流、工具使用與媒體處理功能。
- [純 JS 示範應用程式](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/multimodal-live-api/native-audio-websocket-demo-apps/plain-js-demo-app)：不依賴任何套件的 JavaScript 實作，協助您理解 API 的核心運作機制。
- [即時顧問](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/multimodal-live-api/native-audio-websocket-demo-apps/realtime-advisor-demo-app)：專門的顧問角色，可在沉默與主動發言模式之間切換。
- [客戶支援代理程式](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/multimodal-live-api/native-audio-websocket-demo-apps/customer-support-demo-app)：進階代理程式，具備情緒偵測、多模態輸入與工具執行功能。
- [遊戲助理](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/multimodal-live-api/native-audio-websocket-demo-apps/gaming-assistant-demo-app)：遊戲夥伴，可切換角色並具備螢幕分享功能。
- [Gemini Live Telephony App](https://github.com/GoogleCloudPlatform/generative-ai/tree/main/gemini/sample-apps/gemini-live-telephony-app)：即時的語音轉 AI 應用程式，使用 Twilio 提供電話服務、FastAPI 後端，以及 Gemini Live API 進行對話式 AI。

## ADK Gemini Live API 工具包

[Agent Development Kit (ADK)](https://google.github.io/adk-docs/) (ADK) 提供一套可投入正式環境的框架，用於以 Gemini Live API 建構雙向串流（Bidi-streaming）應用程式。以下指南與示範介紹 ADK 的串流架構，該架構能讓使用者與 AI 代理程式透過多模態管道（文字、音訊、影片）進行即時雙向通訊。

- [ADK Gemini Live API Toolkit](https://adk.dev/live/)

## 其他工具

- [PCM 音訊除錯工具](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/multimodal-live-api/pcm-audio-debugger)：獨立工具，用於測試與除錯原始 PCM 音訊串流及 WebSocket 連線。
