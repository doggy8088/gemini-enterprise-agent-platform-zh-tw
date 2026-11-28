---
title: "API 金鑰"
original_title: "API Keys"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start/api-keys"
lastmod: "2026-11-20T00:25:30+00:00"
---

若要在 Gemini Enterprise Agent Platform 上使用 Gemini，請使用
**Google Cloud API 金鑰**或
[**應用程式預設憑證**](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start/gcp-auth.md.txt)
進行驗證。測試時使用 API 金鑰，正式環境則使用應用程式預設憑證。

本頁說明如何取得 Google Cloud API 金鑰，內容依您是 Google Cloud 新使用者或既有使用者而有所不同。

請選擇您的使用者類型：
<button value="expressmode" default="">我是 Google Cloud 新使用者，或使用快速模式</button> <button value="standard">我是已有帳單帳戶的既有 Google Cloud 使用者</button>

*** ** * ** ***

## 建立快速模式 API 金鑰

取得 API 金鑰最快的方式，是透過 Google Cloud 控制台中的快速模式帳戶。這個精簡的體驗專為快速完成新手導入而設計，無論您是 Google Cloud 新手還是既有使用者，都會自動為您建立 API 金鑰：

- **如果您是 Google Cloud 新手**，系統會引導您完成快速且免費的設定，提供免費的 90 天試用環境。
- **如果您是既有 Google Cloud 使用者**，您可以連結現有的帳單帳戶，在 Gemini Enterprise Agent Platform 快速模式的精簡體驗中立即取得 API 金鑰。

> [!NOTE]
> **注意：** Gemini Enterprise Agent Platform 快速模式適用於使用 `@gmail.com` Google 帳戶的開發人員。如果您使用的是 Google Workspace 帳戶，請選擇 [**我是已有帳單帳戶的既有 Google Cloud 使用者**](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start/api-keys?usertype=standard) 建立標準 Google Cloud API 金鑰，或使用[應用程式預設憑證](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start/gcp-auth.md.txt) 進行驗證。

如要進一步瞭解快速模式的 Agent Platform，請參閱
[快速模式總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start/express-mode/overview.md.txt) 頁面。
在快速模式下傳送的請求會指向無專案的端點，且不會在 Cloud Logging 中產生客戶可存取的
[Data Access (`DATA_READ`) 稽核記錄](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/enable-audit-logs.md.txt#authentication-attribution)。

使用快速模式取得 API 金鑰：

[使用快速模式取得 API 金鑰](https://console.cloud.google.com/expressmode)

如要查看及管理您的 API 金鑰，請前往 Agent Studio 中的 **API Keys** 頁面：

[前往 API Keys](https://console.cloud.google.com/agent-platform/studio/settings/api-keys)

## 發出您的第一個 API 請求

取得 API 金鑰後，請在 [API 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start.md.txt?usertype=apikey#rest_1) 中瞭解如何使用 API 金鑰發出第一個請求。

## 選用：在本機設定您的 API 金鑰

在初期測試時，您可以直接在程式碼中寫死 API 金鑰，但這只能是暫時做法，因為並不安全。本節其餘內容將說明如何在不同作業系統上，將 API 金鑰設定為本機環境變數。

#### 點按以展開說明

### Linux/macOS

1. 執行下列指令，查看您正在使用的指令列 shell：

   ```
   echo $SHELL
   ```

   輸出結果與下列類似：

   ```
   /bin/bash
   ```
2. 依下列其中一種方式，為您的 API 金鑰新增 shell 匯出變數：

   - 如果前一個步驟的輸出為 `/bin/bash`：

     1. 開啟 `.bashrc`：

        ```
        touch ~/.bashrc
                open ~/.bashrc
        ```
     2. 在 `.bashrc` 中加入下列這行：

        ```
        export GOOGLE_API_KEY=YOUR_API_KEY
        ```
     3. 儲存檔案，然後執行下列指令以套用變更：

        ```
        source ~/.bashrc
        ```
   - 如果前一個步驟的輸出為 `/bin/zsh`：

     1. 開啟 `.zshrc`：

        ```
        touch ~/.zshrc
                open ~/.zshrc
        ```
     2. 在 `.zshrc` 中加入下列這行：

        ```
        export GOOGLE_API_KEY=YOUR_API_KEY
        ```
     3. 儲存檔案，然後執行下列指令以套用變更：

        ```
        source ~/.zshrc
        ```

### Windows

1. 在系統設定中搜尋「Environment Variables」（環境變數）
2. 編輯「User variables」（目前使用者）或「System variables」（所有使用者，請謹慎使用）。
3. 建立變數並加入 `export GOOGLE_API_KEY=YOUR_API_KEY`
4. 套用變更

*** ** * ** ***

> [!WARNING]
> **警告：** 妥善保管您的 API 金鑰非常重要。使用 API 金鑰時，請注意下列事項：
>
> - Google Cloud 建議使用[應用程式預設憑證](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start/gcp-auth.md.txt)，以安全地在正式環境中驗證您的應用程式
> - Gemini Enterprise Agent Platform 使用 API 金鑰進行授權。如果他人取得您的 API 金鑰，他們就能使用您專案的配額進行呼叫，除了可能存取已微調的模型與檔案外，還可能導致配額耗損，或使計費專案產生額外費用。
> - 加上 [API 金鑰限制](https://docs.cloud.google.com/api-keys/docs/add-restrictions-api-keys.md.txt#add-api-restrictions) 可協助縮小每個 API 金鑰可用的攻擊面。
> - 標準 Google Cloud API 金鑰會將 [Data Access (`DATA_READ`) 稽核記錄](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/enable-audit-logs.md.txt#authentication-attribution) 中的所有請求，都歸屬於單一繫結的服務帳戶，而快速模式 API 金鑰則不會產生客戶可存取的 `DATA_READ` 稽核記錄。當您需要依呼叫者逐一歸屬稽核記錄時，請使用[應用程式預設憑證](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start/gcp-auth.md.txt)。
> - 您有責任妥善保管您的 API 金鑰。
>   - 請**勿**將 API 金鑰提交至原始碼控制系統。
>   - 用戶端應用程式（Android、Swift、Web 與 Dart/Flutter）有暴露 API 金鑰的風險。我們不建議在正式環境應用程式中使用 Google AI 用戶端 SDK，直接從您的行動與 Web 應用程式呼叫 API。
>
> 如需一些一般最佳做法，您也可以參閱這篇
> [支援文章](https://support.google.com/googleapi/answer/6310037)。
