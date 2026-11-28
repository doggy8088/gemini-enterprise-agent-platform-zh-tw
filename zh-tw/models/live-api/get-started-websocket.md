---
title: "使用 WebSocket 開始使用"
original_title: "Get started using WebSockets"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/get-started-websocket"
lastmod: "2026-11-20T00:25:16+00:00"
---

本教學課程說明如何使用 WebSocket 連線至 Gemini Live API。在本教學課程中，您將建構一個即時多模態應用程式，包含原生的 JavaScript 前端，以及負責驗證與代理的 Python 伺服器。

## 事前準備

完成以下步驟以設定您的環境。

1. [安裝 Git](https://git-scm.com/downloads)。
2. [安裝 Python 3](https://www.python.org/downloads/)。

## 複製示範應用程式

複製示範應用程式存放庫，並前往該目錄：

```bash
git clone https://github.com/GoogleCloudPlatform/generative-ai.git &&
cd generative-ai/gemini/multimodal-live-api/native-audio-websocket-demo-apps/plain-js-demo-app
```

### 專案結構

此應用程式包含以下檔案：

    /
    ├── server.py            # WebSocket proxy + HTTP server
    ├── requirements.txt     # Python dependencies
    └── frontend/
        ├── index.html       # UI
        ├── geminilive.js    # Gemini API client
        ├── mediaUtils.js    # Audio/video streaming
        ├── tools.js         # Custom tool definitions
        └── script.js        # App logic

## 執行後端伺服器

後端（`server.py`）負責處理驗證，並在用戶端與 Gemini Live API 之間擔任 WebSocket 代理。

若要執行後端伺服器，請執行以下指令：

1. 安裝相依套件：

   ```bash
   pip3 install -r requirements.txt
   ```
2. 向 Google Cloud 進行驗證：

   ```bash
   gcloud auth application-default login
   ```
3. 啟動伺服器：

   ```bash
   python3 server.py
   ```

## 開啟前端 UI 並與 Gemini 連線

前端負責管理音訊與影片的擷取與播放。`geminilive.js` 檔案負責處理與後端之間的 WebSocket 連線。

```javascript
const client = new GeminiLiveAPI(proxyUrl, projectId, model);
client.addFunction(toolInstance); // Add custom tools
client.connect(accessToken); // Connect (token optional with proxy)
```

若要開啟前端 UI 並與 Gemini 連線，請執行以下步驟：

1. 開啟瀏覽器並前往 <http://localhost:8000>。
2. 在 **Project ID** 欄位中，輸入您 Google Cloud 專案的 ID。
3. 點擊 **Connect**。

## 與 Gemini 互動

請試著進行以下操作：

- **Text input**：您可以在訊息欄位中輸入訊息，並點擊 **Send**，將文字訊息傳送給 Gemini。Gemini 會以音訊回應訊息。
- **Voice input**：若要對 Gemini 說話，請點擊 **Start mic**。Gemini 會以音訊回應提示詞。
- **Video input**：若要讓 Gemini 透過您的相機觀看畫面，請點擊 **Start camera**。您可以與 Gemini 談論它透過相機看到的內容。

## 後續步驟

- 瞭解如何[設定語言與語音](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/configure-language-voice.md.txt)。
- 瞭解如何[設定 Gemini 功能](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/configure-gemini-capabilities.md.txt)。
- 瞭解 [Gemini Live API 最佳做法](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/best-practices.md.txt)。
