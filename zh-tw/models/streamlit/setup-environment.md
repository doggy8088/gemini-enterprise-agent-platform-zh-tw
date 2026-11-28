---
title: "設定環境"
original_title: "Set up the environment"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/streamlit/setup-environment"
lastmod: "2026-11-20T00:25:16+00:00"
---

在這個步驟中，您將在 Cloud Shell 中設定 Google Cloud 專案與 Python 環境、啟用所需的 API，並指派完成本教學課程所需的 Identity and Access Management (IAM) 角色。您也會透過建立分支（fork）並複製 [`GoogleCloudPlatform/generative-ai`](https://github.com/GoogleCloudPlatform/generative-ai) 存放區，設定一個包含應用程式原始檔案的 GitHub 存放區。完成這些步驟後，您會在 Cloud Shell 中於本機執行並測試應用程式，驗證設定是否正確。

## 開始之前

<br />

## 設定原始存放區

1. 在 GitHub 中，為 [GoogleCloudPlatform/generative-ai](https://github.com/GoogleCloudPlatform/generative-ai) 存放區建立分支。[進一步瞭解如何在 GitHub 中為存放區建立分支](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/working-with-forks/fork-a-repo)。

   [在 GitHub 中為存放區建立分支](https://github.com/GoogleCloudPlatform/generative-ai/fork)

<!-- -->

2. 在 Google Cloud 控制台中，啟用 Cloud Shell。

   [啟用 Cloud Shell](https://console.cloud.google.com/?cloudshell=true)


   Google Cloud 控制台底部會啟動一個 [Cloud Shell](https://docs.cloud.google.com/shell/docs/how-cloud-shell-works.md.txt) 工作階段，並顯示指令列提示。Cloud Shell 是一個 shell 環境，已預先安裝 Google Cloud CLI，並已為您目前的專案設定好相關值。工作階段可能需要幾秒鐘才能完成初始化。
3. 在 Cloud Shell 終端機中，執行下列指令，複製已建立分支的存放區，並將 `gemini-streamlit-cloudrun` 目錄設為目前目錄：

   ```
   cd
   git clone https://github.com/GIT_USER_NAME/FORK_NAME/
   cd FORK_NAME/gemini/sample-apps/gemini-streamlit-cloudrun
   ```

   替換下列項目：
   - <var translate="no">GIT_USER_NAME</var>：您的 GitHub 使用者名稱。
   - <var translate="no">FORK_NAME</var>：您剛在 GitHub 中建立的分支存放區名稱。

## 設定環境與依附元件

1. 在 Cloud Shell 終端機中，執行下列指令，設定虛擬環境：

   ```bash
   python3 -m venv gemini-streamlit
   source gemini-streamlit/bin/activate
   pip install -r requirements.txt
   ```
2. 執行下列指令，設定 Agent Platform 初始化所需的環境變數：

   ```bash
   export GCP_PROJECT=$GOOGLE_CLOUD_PROJECT
   export GCP_REGION='us-central1' 
   ```

## 在本機測試應用程式

1. 在 Cloud Shell 終端機中，執行下列指令來執行應用程式：

   ```bash
   streamlit run app.py \
     --browser.serverAddress=localhost \
     --server.enableCORS=false \
     --server.enableXsrfProtection=false \
     --server.port 8080
   ```
2. 如要預覽應用程式，請在 Cloud Shell 工作列中按一下 ![Web Preview Button](https://docs.cloud.google.com/static/shell/docs/images/web_preview.svg)，然後按一下 **Preview on port 8080**。

   如要進一步瞭解如何使用 Web Preview 功能，請參閱[預覽 Web 應用程式](https://docs.cloud.google.com/shell/docs/using-web-preview.md.txt)。
