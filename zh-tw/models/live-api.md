---
title: "Gemini Live API"
original_title: "Live API"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api"
lastmod: "2026-12-04T00:47:31+00:00"
---

![](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/live-api/live-api-diagram.png)

Gemini Live API 能與 Gemini 進行低延遲、即時的語音與影片互動。它處理連續的音訊、影片或文字串流，即時提供近似真人的語音回應，為您的使用者帶來自然的對話體驗。即時虛擬人像（Live avatars）更提供與真人般圖像互動的選項，該圖像會與語音回應同步，為使用者帶來更佳、更親切的體驗。
[影片](https://www.youtube.com/watch?v=oVG-5BF-dWo)

[在 Agent Studio 中試用 Gemini Live API](https://console.cloud.google.com/agent-platform/studio/multimodal-live)

## 範例使用案例

Gemini Live API 可用於為多種產業建構即時語音與影片代理程式，包括：

- **品牌企業大使**：部署在企業網站或行動應用程式上的互動式品牌代表，由經授權的員工肖像或已簽署企業授權的付費人才生成。

- **電子商務與零售**：提供個人化推薦的購物助理，以及解決客戶問題的支援代理程式。

- **遊戲**：互動式非玩家角色（NPC）、遊戲內協助助理，以及遊戲內容的即時翻譯。

- **新一代介面**：在機器人、智慧眼鏡與車輛中提供語音與影片體驗。

- **醫療保健**：協助處理設施與照護後勤的導覽指引。

- **金融服務**：為日常銀行請求進行分類處理的對話式代理程式。

- **教育**：提供個人化指導與回饋的 AI 導師與學習夥伴。

## 主要功能

Gemini Live API 提供一整套功能，用於建構穩健的語音與影片代理程式：

- **高音訊品質**：Gemini Live API 以多種語言提供自然、逼真的語音。

- [**預建與自訂語音**](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/configure-language-voice#voices-supported)：以 30 種預建 HD 語音設定回應，或依每個工作階段複製自訂語音。

- [**多語言支援**](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/configure-language-voice#languages-supported)：以 24 種支援語言進行對話。

- [**插話（Barge-in）**](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/configure-language-voice.md.txt#voice-activity-detection)：使用者可以隨時打斷模型，實現靈敏的互動。

- [**情感對話**](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/configure-gemini-capabilities.md.txt#use-affective-dialog)：調整回應風格與語氣，以配合使用者輸入的表達方式。

- [**工具使用**](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/configure-gemini-capabilities.md.txt#configure-tool-use)：整合函式呼叫與 Google Search 等工具，實現動態互動。

- [**音訊轉錄**](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/start-manage-session.md.txt#enable-audio-transcription)：提供使用者輸入與模型輸出的文字轉錄。若目標是轉錄本身、而非作為對話的附帶管道，請參閱 [Gemini 3.5 Transcribe](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-transcribe.md.txt)。

- [**主動式音訊**](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/configure-gemini-capabilities#use-proactive-audio)：讓您控制模型在何時、於何種情境下回應。

## 技術規格

下表概述 Gemini Live API 的技術規格：

| 類別 | 詳細資料 |
|---|---|
| 輸入型態 | 音訊（原始 16 位元 PCM 音訊、16 kHz、小端序）、圖片/影片（JPEG 1 FPS）、文字 |
| 輸出型態 | 對話式 Gemini Live API 模型會輸出音訊（原始 16 位元 PCM 音訊、24 kHz、小端序），啟用[音訊轉錄](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/start-manage-session.md.txt#enable-audio-transcription)後可選擇性提供文字轉錄內容。`gemini-3.5-transcribe-live` 僅輸出文字。 |
| 影片（即時虛擬人像） | 影片（MP4） |
| 通訊協定 | 有狀態的 WebSocket 連線（WSS） |

## 支援的模型

下列模型支援 Gemini Live API。請依據您的互動需求選取適當的模型。

| 模型 ID | 可用性 | 使用案例 | 主要功能 |
|---|---|---|---|
| [`gemini-3.8-live`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-live.md.txt) | 正式推出 | **建議使用**。低延遲語音代理程式。支援流暢的多語言切換。 | - 原生音訊 - 音訊轉錄 - 語音活動偵測 - 情感對話 - 主動式音訊 - 工具使用 - 即時虛擬人像 |
| [`gemini-live-2.5-flash-native-audio`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-live-api.md.txt) | 正式推出 | **建議使用**。低延遲語音代理程式。支援流暢的多語言切換與情感語氣。 | - 原生音訊 - 音訊轉錄 - 語音活動偵測 - 情感對話 - 主動式音訊 - 工具使用 |
| [`gemini-3.5-transcribe-live`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-transcribe.md.txt) | 正式推出 | 僅限語音轉文字。即時字幕、聽寫與通話轉錄。傳回文字而非音訊，因此不進行對話。 | - 暫時與最終轉錄 - 具語碼切換的自動語言偵測 - 話語層級時間戳記 - 自訂詞彙偏重 |

## 開始使用

請選取符合您開發環境的指南：

> [!TIP]
> **提示：** 如果您使用 AI 程式設計助理，可以執行 `npx skills add google/skills --skill gemini-live-api`，從 [`google/skills` GitHub 存放區](https://github.com/google/skills/blob/main/skills/cloud/gemini-live-api/SKILL.md) 安裝 Gemini Live API 代理程式技能（`gemini-live-api`）。

<br />

建議用於易用性

### [Gen AI SDK 教學課程](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/get-started-sdk.md.txt)


使用 Gen AI SDK 連線至 Gemini Live API，以 Python 後端建構即時多型態應用程式。

原始通訊協定控制

### [WebSocket 教學課程](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/get-started-websocket.md.txt)


使用 WebSocket 連線至 Gemini Live API，以 JavaScript 前端與 Python 後端建構即時多型態應用程式。

代理程式開發套件

### [ADK 教學課程](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/get-started-adk.md.txt)


建立代理程式，並使用 Agent Development Kit (ADK) Streaming 啟用語音與影片通訊。

<br />

<br />

### 合作夥伴整合

如果您想與我們的某些合作夥伴整合，下列平台已透過 WebRTC 通訊協定整合 Gemini Live API，以簡化即時音訊與影片應用程式的開發。

- [Daily](https://www.daily.co/products/gemini/multimodal-live-api/)
- [LiveKit](https://docs.livekit.io/agents/integrations/google/#multimodal-live-api)
- [Twilio](https://www.twilio.com/docs)
- [Voximplant](https://voximplant.com/products/gemini-client)

#### LiveKit \& ADK 參考架構

對於需要精密工作階段協調編排、路由與多代理程式委派的進階生產級語音助理，您可以使用 **LiveKit (WebRTC)** 與透過 **Agent Development Kit (ADK)** 的 **Gemini Live API**，建構低延遲的雙向整合。

此架構讓您部署一個 Orchestrator 代理程式，處理初始客戶互動，並將請求動態路由至專門的子代理程式（例如，使用 `transferAgent` 協調編排，將上下文委派給機票預訂或飯店預訂代理程式）。

如要探索並部署此參考設計，請參閱 GitHub 上的官方 [參考程式碼庫實作](https://github.com/GoogleCloudPlatform/generative-ai/tree/main/gemini/multimodal-live-api/livekit-adk)。
