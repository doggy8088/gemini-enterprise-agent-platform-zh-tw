---
title: "使用 ADK 開始使用"
original_title: "Get started with ADK"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/get-started-adk"
lastmod: "2026-11-20T00:25:38+00:00"
---

本教學課程說明如何建立代理程式，並使用 Agent Development Kit (ADK) Streaming 啟用語音與影片通訊。您將安裝 ADK、設定一個使用 Google Search 的基本代理程式，並以 `adk web` 工具執行該代理程式。

## 事前準備

本指南假設您已有在 Windows、macOS 或 Linux 環境中使用終端機的經驗。

## 設定環境並安裝 ADK

本節說明如何準備您的本機環境。

1. 建立並啟用虛擬環境。使用虛擬環境是建議的做法。

   ```bash
   # Create the environment
   python -m venv .venv

   # Activate the environment in each new terminal
   # For macOS or Linux:
   source .venv/bin/activate
   # For Windows CMD:
   .venv\Scripts\activate.bat
   # For Windows PowerShell:
   .venv\Scripts\Activate.ps1
   ```
2. 安裝 ADK。

   ```bash
   pip install google-adk
   ```

## 建立專案結構

為您的代理程式建立必要的目錄與檔案。

1. 建立以下資料夾結構，並放入空白檔案：

   ![專案結構圖：adk-streaming 資料夾內含 app 資料夾，app 資料夾內含 .env 檔案與 google_search_agent 資料夾，google_search_agent 資料夾內含 __init__.py 與 agent.py 檔案。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/live-api/project-structure-diagram.png)
2. 將以下程式碼加入 `app/google_search_agent/agent.py` 檔案。此檔案定義代理程式的邏輯。您必須定義一個 `root_agent`。在以下程式碼中，請將 `model` 欄位更新為支援的模型名稱。

   ```python
   from google.adk.agents import Agent
   from google.adk.tools import google_search  # Import the tool

   root_agent = Agent(
     # A unique name for the agent.
     name="basic_search_agent",
     # The Large Language Model (LLM) that agent will use.
     # Please fill in the latest model id that supports live from
     # https://adk.dev/live/get-started/streaming-python/#supported-models
     model="...",  # for example: model="gemini-3.8-live"
     # A short description of the agent's purpose.
     description="Agent to answer questions using Google Search.",
     # Instructions to set the agent's behavior.
     instruction="You are an expert researcher. You always stick to the facts.",
     # Add google_search tool to perform grounding with Google search.
     tools=[google_search]
   )
   ```
3. 將以下程式碼加入 `app/google_search_agent/__init__.py` 檔案：

   ```python
   from . import agent
   ```

## 設定平台

若要執行代理程式，請將其設定為使用 Google Cloud Gemini Enterprise Agent Platform。

1. 開啟位於 `app/` 目錄中的 `.env` 檔案。

2. 將以下內容加入檔案。請將 `PROJECT_ID` 換成您的 Google Cloud 專案 ID，並將 `LOCATION` 換成您的 Google Cloud 位置。

   ```bash
   GOOGLE_CLOUD_PROJECT=PROJECT_ID
   GOOGLE_CLOUD_LOCATION=LOCATION
   GOOGLE_GENAI_USE_ENTERPRISE=True
   ```

## 使用開發 UI 執行代理程式

啟動開發使用者介面，與您的代理程式互動。

1. 將目前目錄切換至 `app`。

   ```bash
   cd app
   ```
2. 設定 `SSL_CERT_FILE` 環境變數。語音與影片測試需要執行此步驟。

   ### macOS/Linux

   ```bash
   export SSL_CERT_FILE=$(python -m certifi)
       
   ```

   ### Windows

   ```bash
   $env:SSL_CERT_FILE = (python -m certifi)
       
   ```
3. 執行開發 UI。

   ```bash
   adk web
   ```

   > [!NOTE]
   > **Note:** If you use Windows and encounter a `NotImplementedError`, run `adk web
   > --no-reload` instead.

4. 開啟終端機中提供的網址，通常是 `http://localhost:8000` 或 `http://127.0.0.1:8000`。

5. 選取 `google_search_agent`。

下圖顯示使用者輸入如何流向代理程式、代理程式如何使用 Google Search 工具，以及代理程式如何回傳回應：

![圖表顯示使用者輸入流向代理程式，代理程式使用 Google Search 工具取得資訊，代理程式再將回應回傳給使用者。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/live-api/agent-google-search-flow.png)

## 與代理程式互動

啟動開發 UI 後，您可以使用文字、語音或影片與代理程式互動。

### 使用文字輸入

在 UI 中輸入以下提示詞，測試代理程式以文字回應的能力。代理程式會使用 `google_search` 工具取得最新資訊來回答這些問題。

- What is the weather in New York?
- What is the time in New York?
- What is the weather in Paris?
- What is the time in Paris?

### 使用語音與影片輸入

若要使用語音輸入，請重新載入網頁瀏覽器並點擊麥克風按鈕。提出問題後，您會即時聽到答案。

若要使用影片輸入，請重新載入網頁瀏覽器並點擊相機按鈕。提出像是「What do you see?」的問題，代理程式會描述影片輸入的內容。

> [!NOTE]
> **Note:** Click the microphone or camera button only once to start streaming. Clicking the buttons multiple times is not supported.

## 停止開發 UI

若要停止 `adk web` 工具，請在執行它的終端機中按下 `Ctrl+C`。

## 後續步驟

- 若要進一步瞭解如何使用 ADK 開發 Gemini Live API，請參閱 [ADK Gemini Live API Toolkit](https://adk.dev/live/)。
- [使用 Google Gen AI SDK 開始使用](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/get-started-sdk.md.txt)。
- [使用 WebSockets 開始使用](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/get-started-websocket.md.txt)。
- 瞭解如何[設定語言與語音](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/configure-language-voice.md.txt)。
- 瞭解如何[設定 Gemini 功能](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/configure-gemini-capabilities.md.txt)。
- 瞭解 [Gemini Live API 最佳做法](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/best-practices.md.txt)。
