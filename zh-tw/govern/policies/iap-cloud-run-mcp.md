---
title: "使用 IAP 保護 Cloud Run 上的 MCP 伺服器"
original_title: "IAP Cloud Run MCP"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/iap-cloud-run-mcp"
lastmod: "2026-11-20T00:24:58+00:00"
---

Identity-Aware Proxy (IAP) 可讓您透過集中式身分驗證，保護部署在 Cloud Run 上的 Model Context Protocol (MCP) 伺服器。接著，您可以設定 Gemini CLI 或 AI 代理程式等用戶端，讓它們透過 IAP 進行驗證，並在您的遠端伺服器上安全地執行工具。

## 事前準備

1. [確認您具備所需的角色](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/iap-cloud-run-mcp.md.txt#required-roles)。

2. 在您的專案中啟用 Cloud Run。

3. 在您的專案中啟用 IAP。

4. [在 Cloud Run 上部署 MCP 伺服器](https://docs.cloud.google.com/run/docs/tutorials/deploy-remote-mcp-server.md.txt)。

### 所需角色


如需取得為 Cloud Run MCP 伺服器設定 IAP 驗證所需的權限，

請管理員授予您下列 IAM 角色：

- 專案的 [Cloud Run Admin](https://docs.cloud.google.com/iam/docs/roles-permissions/run.md.txt#run.admin)（`roles/run.admin`）
- 專案的 [IAP Admin](https://docs.cloud.google.com/iam/docs/roles-permissions/iap.md.txt#iap.admin)（`roles/iap.admin`）
- 部署新服務，或部署現有服務的新修訂版本：
  - 執行階段服務帳戶的 [Service Account User](https://docs.cloud.google.com/iam/docs/roles-permissions/iam.md.txt#iam.serviceAccountUser)（`roles/iam.serviceAccountUser`）
  - 容器映像存放庫的 [Artifact Registry Reader](https://docs.cloud.google.com/iam/docs/roles-permissions/artifactregistry.md.txt#artifactregistry.reader)（`roles/artifactregistry.reader`）
- 建立並設定 OAuth 用戶端：專案的 [OAuth Config Editor](https://docs.cloud.google.com/iam/docs/roles-permissions/oauthconfig.md.txt#oauthconfig.editor)（`roles/oauthconfig.editor`）
- 連線至受 IAP 保護的 MCP 伺服器或呼叫該伺服器：專案或 Cloud Run 服務的 [IAP-secured Web App User](https://docs.cloud.google.com/iam/docs/roles-permissions/iap.md.txt#iap.httpsResourceAccessor)（`roles/iap.httpsResourceAccessor`）


如需瞭解如何授予角色，請參閱 [Manage access to projects, folders, and organizations](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access.md.txt)。


您也可能可以透過[自訂角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles)或其他[預先定義的角色](https://docs.cloud.google.com/iam/docs/roles-overview#predefined)取得所需的權限。

## 在 Cloud Run 服務上設定 IAP

如要在 Cloud Run MCP 伺服器上設定 IAP，請執行下列操作：

1. 將 Cloud Run Invoker 角色（`roles/run.invoker`）授予 IAP 服務代理程式：

   ```sh
   gcloud beta run services add-iam-policy-binding SERVICE_NAME \
       --member='serviceAccount:service-PROJECT_NUMBER@gcp-sa-iap.iam.gserviceaccount.com' \
       --role='roles/run.invoker'
   ```

   請替換下列項目：
   - `SERVICE_NAME`：服務名稱
   - `PROJECT_NUMBER`：您的 Google Cloud 專案編號
2. 在部署新服務或部署現有服務的新修訂版本時啟用 IAP：

   ### New service

   如要部署已啟用 IAP 的新服務，請執行 [`gcloud beta run deploy`](https://docs.cloud.google.com/sdk/gcloud/reference/beta/run/deploy.md.txt) 指令：

   ```sh
   gcloud beta run deploy SERVICE_NAME \
     --image=CONTAINER_IMAGE \
     --region=REGION \
     --project=PROJECT_ID \
     --allow-unauthenticated \
     --iap \
     --functional-type=mcp-server
   ```

   請替換下列項目：
   - `SERVICE_NAME`：服務名稱
   - `CONTAINER_IMAGE`：您的容器映像
   - `REGION`：您部署服務的區域
   - `PROJECT_ID`：已啟用 Cloud Run 的專案 ID

   ### Existing service

   如要部署已啟用 IAP 的現有服務新修訂版本，請執行 [`gcloud beta run services update`](https://docs.cloud.google.com/sdk/gcloud/reference/beta/run/services/update.md.txt) 指令：

   ```sh
   gcloud beta run services update SERVICE_NAME \
     --region=REGION \
     --iap \
     --functional-type=mcp-server
   ```

   請替換下列項目：
   - `SERVICE_NAME`：服務名稱
   - `REGION`：您部署服務的區域
3. 建立並設定 OAuth 用戶端：

   如要註冊您的 OAuth 用戶端通用用戶端 ID 以供 IAP 使用，請參閱 [Sharing OAuth clients for programmatic access](https://docs.cloud.google.com/iap/docs/sharing-oauth-clients.md.txt)。

   請記錄下列值：
   - OAuth 用戶端 ID
   - OAuth 用戶端密鑰
   - 重新導向 URI
4. 如要將 Gemini CLI 或您的代理程式等用戶端連線至已部署的 MCP 伺服器，請編輯 `~/.gemini/settings.json` 檔案。

   將下列設定加入您的 `settings.json` 檔案：

   ```json
   {
     "mcpServers": {
       "my_mcp_server": {
         "httpUrl": "https://SERVICE_URL",
         "oauth": {
           "enabled": "true",
           "clientId": "OAUTH_CLIENT_ID",
           "clientSecret": "OAUTH_CLIENT_SECRET",
           "scopes": [ "email", "openid" ],
           "redirectUri": "REDIRECT_URI"
         }
       }
     }
   }
   ```

   請替換下列項目：
   - `SERVICE_URL`：您的 Cloud Run 服務 URL
   - `OAUTH_CLIENT_ID`：OAuth 用戶端設定中的用戶端 ID
   - `OAUTH_CLIENT_SECRET`：OAuth 用戶端設定中的用戶端密鑰
   - `REDIRECT_URI`：OAuth 用戶端設定中的重新導向 URI

## 驗證連線

如要驗證您的用戶端能透過 IAP 進行驗證並連線至 MCP 伺服器，請執行下列操作：

1. 在您的終端機中啟動 Gemini CLI：

   ```sh
   gemini
   ```
2. 當瀏覽器出現提示時，完成 IAP 驗證流程。

3. 確認 Gemini CLI 成功探索並列出您的 MCP 伺服器所提供的工具。
