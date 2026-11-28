---
title: "設定 IAP"
original_title: "Configure IAP"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/streamlit/configure-iap"
lastmod: "2026-11-20T00:25:24+00:00"
---

在這個步驟中，您將設定 Identity-Aware Proxy (IAP)，為部署在 Cloud Run 的應用程式提供集中式授權層，做法如下：

1. **設定 OAuth 同意畫面：** OAuth 同意畫面是一個提示，其中包含您的專案摘要、相關政策，以及所請求的授權存取範圍。為應用程式設定 OAuth 同意畫面後，您便能定義向使用者與應用程式審查人員公開的內容，並註冊您的應用程式，以便日後發布。如要進一步瞭解 OAuth 同意畫面，請參閱[設定 OAuth 同意畫面並選擇範圍](https://developers.google.com/workspace/guides/configure-oauth-consent)。

2. **建立 OAuth 存取憑證：** 您需要為應用程式與網域建立 OAuth 用戶端 ID，應用程式才能呼叫所需的 API。如要進一步瞭解 OAuth 憑證，請參閱[建立存取憑證](https://developers.google.com/workspace/guides/create-credentials)。

3. **在負載平衡器上啟用 IAP**：使用 OAuth 用戶端 ID 與密鑰，在您為應用程式建立的負載平衡器上啟用 IAP。

4. **開啟 IAP**：先建立可存取應用程式的主體，再開啟 IAP，藉此保護您的應用程式。

## 設定 OAuth 同意畫面

1. 在 Google Cloud 控制台中，前往「**OAuth consent screen**」。

   [前往 OAuth consent screen](https://console.cloud.google.com/apis/credentials/consent)
2. 為您的應用程式選取下列其中一種使用者類型：

   - **External**：任何擁有 Google 帳戶的使用者都能提出授權請求。為完成本教學課程，建議您選取 **External**。

   - **Internal**：只有您的 Google Cloud 機構成員能向應用程式提出授權請求。

3. 按一下 **Create**。

4. 在「**Authorized domains**」區段中，按一下 **Add domain**，並指定建立憑證時使用的網域名稱。

5. 在「**Developer contact information**」區段中，輸入您的電子郵件地址。

6. 按一下 **Save and Continue**。

7. 在「**Scopes**」頁面上，按一下 **Save and Continue**。

8. 選用：如果您選取的使用者類型是 **External**，請在「**Test users**」頁面新增測試使用者，步驟如下：

   1. 按一下 **Add users**。

   2. 輸入您的電子郵件地址以及其他獲授權的測試使用者，然後按一下 **Save and continue**。

9. 檢查您的應用程式註冊摘要。如要變更，按一下 **Edit**。如果應用程式註冊內容無誤，按一下 **Back to dashboard**。

## 建立 OAuth 存取憑證

1. 在 Google Cloud 控制台中，前往「**Credentials**」。

   [前往 Credentials](https://console.cloud.google.com/apis/credentials)
2. 按一下 **Create credentials**，然後按一下 **OAuth client ID**。

3. 在「**Application type**」清單中，按一下 **Web application**。

4. 在「**Name**」欄位中，輸入 `gemini-streamlit-app`。

5. 在「**Authorized JavaScript origins**」區段中，按一下 **Add URI**，然後輸入下列 URI：

       https://DOMAIN_NAME

   將 <var translate="no">DOMAIN_NAME</var> 替換為建立憑證時使用的網域名稱。
6. 按一下 **Create**。

   接著會出現「**Oauth client created**」畫面，顯示 **Client ID** 與 **Client secret**。
7. 複製 **Client ID** 與 **Client secret**。在教學課程的下一個步驟中，您會需要這些詳細資訊。

## 在負載平衡器上啟用 IAP

1. 在 Google Cloud 控制台中，啟用 Cloud Shell。

   [啟用 Cloud Shell](https://console.cloud.google.com/?cloudshell=true)


   Google Cloud 控制台底部會啟動一個 [Cloud Shell](https://docs.cloud.google.com/shell/docs/how-cloud-shell-works.md.txt) 工作階段，並顯示指令列提示。Cloud Shell 是一個 shell 環境，已預先安裝 Google Cloud CLI，並已為您目前的專案設定好相關值。工作階段可能需要幾秒鐘才能完成初始化。
2. 在 Cloud Shell 終端機中，執行下列指令：


             gcloud compute backend-services update gemini-streamlit-app-backend \
             --iap=enabled,oauth2-client-id=CLIENT_ID,oauth2-client-secret=CLIENT_SECRET \
             --global
             
   替換下列項目
   - <var translate="no">CLIENT_ID</var>：您剛建立的 OAuth 憑證中的 OAuth 用戶端 ID。
   - <var translate="no">CLIENT_SECRET</var>：您剛建立的 OAuth 憑證中的 OAuth 用戶端密鑰。

## 設定並使用 IAP

> [!CAUTION]
> **Caution:** IAP 關閉時，任何人只要有網址就能存取該資源。請務必開啟 IAP，確保資源只有已設定的主體可以存取。

1. 前往「**Identity-Aware Proxy**」頁面。

   [前往 Identity-Aware Proxy 頁面](https://console.cloud.google.com/security/iap)
2. 選取您的專案。

3. 勾選 `gemini-streamlit-app-backend` 旁的核取方塊。

4. 按一下 **Add principal**。

5. 在下列欄位中輸入詳細資訊：

   - **New principals**：輸入群組或個人的電子郵件地址，授予他們應用程式的存取權。下列任一對象都可以是主體：

     - Google Account

     - Google Group

     - Service account

     - Google Workspace domain

     請務必包含一個您可以存取的 Google 帳戶。
6. 在「**Role**」清單中，選取 **Cloud IAP** \> **IAP-secured Web App User**。

7. 按一下 **Save**。

8. 在「**Identity-Aware Proxy**」頁面的「**Applications**」下方，在 `gemini-streamlit-app-backend` 資源對應的那一列中，將 **IAP** 切換開關切換為開啟。

9. 在隨即出現的「**Turn on IAP**」視窗中，勾選核取方塊，確認您已詳閱設定要求，並已據此設定好後端。

10. 按一下 **Turn on**。開啟 IAP 後，所有連向負載平衡器的連線都需要登入憑證。只有在專案中擁有 **IAP-Secured Web App User** 角色的帳戶，才會獲准存取。
