---
title: "Google Cloud 驗證"
original_title: "GCP Auth"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start/gcp-auth"
lastmod: "2026-11-20T00:25:09+00:00"
---

若要在 Gemini Enterprise Agent Platform 上使用 Gemini，您需要使用
[**Google Cloud API 金鑰**](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start/api-keys.md.txt) 或
[**應用程式預設憑證**](https://docs.cloud.google.com/docs/authentication/application-default-credentials)
進行驗證。我們建議測試時使用 API 金鑰，正式環境則使用應用程式預設憑證。本頁說明如何設定應用程式預設憑證。

## 事前準備

#### 選取專案、啟用帳單、啟用 Agent Platform API、安裝 gcloud CLI

## 建立本機驗證憑證

### Console


如果您使用本機 shell，請為您的使用者帳戶建立本機驗證憑證：

```bash
gcloud auth application-default login
```

如果您使用的是 Cloud Shell，則不需要執行此步驟。


如果傳回驗證錯誤，且您使用的是外部身分提供者 (IdP)，請確認您已
[使用聯合身分登入 gcloud CLI](https://docs.cloud.google.com/iam/docs/workforce-log-in-gcloud.md.txt)。

### curl


執行下列指令，安裝並執行 `gcloud` 以設定應用程式預設憑證：

```bash
bash <(curl -sSL https://storage.googleapis.com/cloud-samples-data/adc/setup_adc.sh)
```

> [!NOTE]
> **注意：** 您可以在不同環境中設定應用程式預設憑證，例如附加了服務帳戶的資源、容器化環境、內部部署或其他雲端供應商的環境，或是 Google Cloud 架構的開發環境。如需更多資訊，請參閱 [設定應用程式預設憑證](https://docs.cloud.google.com/docs/authentication/provide-credentials-adc.md.txt)。

## 發出您的第一個 API 請求

設定應用程式預設憑證後，請在 [API 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start/express-mode/express-mode-api-quickstart.md.txt) 中瞭解如何發出第一個請求。
