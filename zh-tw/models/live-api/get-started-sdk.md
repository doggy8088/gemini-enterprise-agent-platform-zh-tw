---
title: "使用 Google Gen AI SDK 開始使用"
original_title: "Get started using the Google Gen AI SDK"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/get-started-sdk"
lastmod: "2026-11-20T00:25:30+00:00"
---

本教學課程說明如何使用適用於 Python 的 Google Gen AI SDK 連線至 Gemini Live API。在本教學課程中，您將建構一個即時多模態應用程式，由穩健的 Python 後端處理 API 連線。

## 事前準備

完成以下步驟以設定您的環境。

1. [安裝 Git](https://git-scm.com/downloads)。
2. [安裝 Python 3](https://www.python.org/downloads/)。

## 複製示範應用程式

複製示範應用程式存放庫，並前往該目錄：

```bash
git clone https://github.com/GoogleCloudPlatform/generative-ai.git &&
cd generative-ai/gemini/multimodal-live-api/native-audio-websocket-demo-apps/plain-js-python-sdk-demo-app
```

### 專案結構

此應用程式包含以下檔案：

    /
    ├── main.py                 # FastAPI server and WebSocket endpoint
    ├── gemini_live.py          # Gemini Live API wrapper using Gen AI SDK
    ├── requirements.txt        # Python dependencies
    └── frontend/
        ├── index.html          # User Interface
        ├── main.js             # Application logic
        ├── gemini-client.js    # WebSocket client for backend communication
        ├── media-handler.js    # Audio/Video capture and playback
        └── pcm-processor.js    # AudioWorklet for PCM processing

## 設定環境變數

在本示範中，我們唯一需要設定的環境變數，是用來定義 Google Cloud 專案 ID 的那一個。以下指令會建立一個 `.env` 檔案，設定環境變數 `PROJECT_ID`。請將 <var translate="no">PROJECT_ID</var> 換成您 Google Cloud 專案的專案 ID。

```bash
echo "PROJECT_ID=PROJECT_ID" > .env
```

## 執行後端伺服器

後端（`main.py`）負責處理用戶端與 Gemini Live API 之間的連線。進入點是一個 FastAPI 伺服器，對外提供一個 WebSocket 端點。它接受來自前端的音訊與影片片段，並將其轉送至 `GeminiLive` 工作階段。`gemini_live.py` 中的 `GeminiLive` 類別包裝了 `genai.Client`，用以管理工作階段。

```python
# Connects using the SDK
async with self.client.aio.live.connect(model=self.model, config=config) as session:
    # Manages input/output queues
    await asyncio.gather(
        send_audio(),
        send_video(),
        receive_responses()
    )
```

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
   python3 main.py
   ```

## 開啟前端 UI 並與 Gemini 連線

前端負責管理音訊與影片的擷取與播放。`gemini-client.js` 檔案負責處理與後端之間的 WebSocket 連線。它將以 base64 編碼的媒體片段傳送至後端，並接收來自 Gemini Live API 的音訊回應，再播放給使用者。

若要開啟前端 UI 並與 Gemini 連線，請執行以下步驟：

1. 開啟瀏覽器並前往 <http://localhost:8000>。
2. 點擊 **Connect**。

## 與 Gemini 互動

請試著進行以下操作：

- **Text input**：您可以在訊息欄位中輸入訊息，並點擊 **Send**，將文字訊息傳送給 Gemini。Gemini 會以音訊回應訊息。
- **Voice input**：若要對 Gemini 說話，請點擊 **Start mic**。Gemini 會以音訊回應提示詞。
- **Video input**：若要讓 Gemini 透過您的相機觀看畫面，請點擊 **Start camera**。您可以與 Gemini 談論它透過相機看到的內容。

## 後續步驟

- 瞭解如何[設定語言與語音](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/configure-language-voice.md.txt)。
- 瞭解如何[設定 Gemini 功能](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/configure-gemini-capabilities.md.txt)。
- 瞭解 [Gemini Live API 最佳做法](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/best-practices.md.txt)。
