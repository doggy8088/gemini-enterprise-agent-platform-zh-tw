---
title: "查看應用程式"
original_title: "View App"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/streamlit/view-app"
lastmod: "2026-11-20T00:25:38+00:00"
---

在本節中，您將在瀏覽器中查看部署至 Cloud Run 的應用程式，以進行測試。只有在 Google 代管憑證的狀態變為 `ACTIVE` 後，您才能查看應用程式。佈建 Google 代管憑證最多可能需要 60 分鐘。如需進一步瞭解 Google 代管 SSL 憑證，請參閱[使用 Google 代管 SSL 憑證](https://docs.cloud.google.com/load-balancing/docs/ssl-certificates/google-managed-certs.md.txt#certificate-resource-status)。

## 檢查憑證狀態

1. 前往 Google Cloud 控制台的 **Classic Certificates** 分頁。

   [前往 Classic Certificates](https://console.cloud.google.com/security/ccm/list/lbCertificates)
2. 在 **Status** 欄中，檢查 `my-genai-app-certificate` 憑證的狀態。

   狀態變更為 **Active** 後，您即可繼續進行本教學課程的其餘步驟。請注意，憑證佈建最多可能需要 60 分鐘。

## 查看已部署的應用程式

1. 使用您在 IAP 中設定的主體帳戶登入。

2. 在瀏覽器中開啟下列 URL：

       https://DOMAIN_NAME/app

   將 <var translate="no">DOMAIN_NAME</var> 替換為建立憑證時提供的網域名稱。
