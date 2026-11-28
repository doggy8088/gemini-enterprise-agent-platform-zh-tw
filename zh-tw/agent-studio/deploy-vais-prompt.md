---
title: "將提示詞部署為 Web 應用程式"
original_title: "Deploy Vais Prompt"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/agent-studio/deploy-vais-prompt"
lastmod: "2026-11-23T22:55:12+00:00"
---

> [!WARNING]
>
> **Preview**
>
>
> This feature is
>
> subject to the "Pre-GA Offerings Terms" in the General Service Terms section of the
> [Service Specific
> Terms](https://docs.cloud.google.com/terms/service-terms#1).
>
> Pre-GA features are available "as is" and might have limited support.
>
> For more information, see the
> [launch stage descriptions](https://cloud.google.com/products/#product-launch-stages).

在 Agent Studio 中，您可以設計提示詞並反覆迭代，
並比較不同設定與模型的結果。完成
提示詞工程後，您可以將提示詞部署為 Web 應用程式，
與協作者或目標使用者分享，讓他們測試該 Web
應用程式。Web 應用程式託管於 Cloud Run，且
可在 Google Cloud 控制台之外存取。

在本快速入門中，您將執行下列事項：

- 建立含有提示詞變數的提示詞
- 將提示詞部署為 Web 應用程式
- 監控部署進度並測試已部署的應用程式
- 更新並重新部署您的提示詞
- 測試具多模態支援的提示詞提交

## 開始之前

如果您從未使用過 Agent Studio，可以依照
[另一個快速入門
指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agent-studio/quickstart)，或參加
[Google Cloud Skills Boost
課程](https://www.cloudskillsboost.google/course_templates/552) 來學習
Agent Studio 的基礎知識。在本指南中，您應具備
下列條件：

1. 已啟用帳單與 Agent Platform API 的 Google Cloud 專案。
2. 將 Agent Studio 提示詞部署為 Web 應用程式所需的[角色](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agent-studio/deploy-vais-prompt.md.txt#required-roles)。如果您是為本指南新建的專案，那麼您已經擁有所需的權限。

此外，您也可以選擇確保 [Compute Engine
預設服務帳戶](https://docs.cloud.google.com/compute/docs/access/service-accounts#default_service_account)擁有[部署服務
帳戶所需的角色](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agent-studio/deploy-vais-prompt#service-account-required-roles)。如果您有授予約
角色的權限，也可以在部署應用程式時再授予這些角色。

### 所需角色


若要取得將
Agent Studio 提示詞部署為 Web 應用程式所需的權限，

請管理員在您的專案上授予約您下列
IAM 角色：

- [Agent Platform User](https://docs.cloud.google.com/iam/docs/roles-permissions/aiplatform.md.txt#aiplatform.user)（`roles/aiplatform.user`）
- 啟用所需的 API：[Service Usage Admin](https://docs.cloud.google.com/iam/docs/roles-permissions/serviceusage.md.txt#serviceusage.serviceUsageAdmin)（`roles/serviceusage.serviceUsageAdmin`）
- 將所需角色授予約 Compute Engine 預設服務帳戶：[Project IAM Admin](https://docs.cloud.google.com/iam/docs/roles-permissions/resourcemanager.md.txt#resourcemanager.projectIamAdmin)（`roles/resourcemanager.projectIamAdmin`）
- 部署 Cloud Run 應用程式：
  - [Cloud Run Admin](https://docs.cloud.google.com/iam/docs/roles-permissions/run.md.txt#run.admin)（`roles/run.admin`）
  - [Cloud Run Source Developer](https://docs.cloud.google.com/iam/docs/roles-permissions/run.md.txt#run.sourceDeveloper)（`roles/run.sourceDeveloper`）


如需瞭解如何授予約角色，請參閱[管理專案、資料夾與機構的存取權](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access.md.txt)。


您也可能可以透過[自訂
角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles)或其他[預先定義的
角色](https://docs.cloud.google.com/iam/docs/roles-overview#predefined)取得所需的權限。

### 部署服務帳戶所需的角色


若要確保 [Compute Engine 預設服務帳戶](https://docs.cloud.google.com/compute/docs/access/service-accounts.md.txt#default_service_account)擁有所需的
權限，能代表您執行建置，

請管理員在您的專案上，將下列 IAM 角色授予約 [Compute Engine 預設服務帳戶](https://docs.cloud.google.com/compute/docs/access/service-accounts.md.txt#default_service_account)：

**重要：** 您必須將這些角色授予約 [Compute Engine 預設服務帳戶](https://docs.cloud.google.com/compute/docs/access/service-accounts.md.txt#default_service_account)，而*不是*您的使用者帳戶。若將角色授予約錯誤的主體，可能會導致權限錯誤。

- [Vertex AI Service Agent](https://docs.cloud.google.com/iam/docs/roles-permissions/aiplatform.md.txt#aiplatform.serviceAgent)（`roles/aiplatform.serviceAgent`）
- [Cloud Build Service Account](https://docs.cloud.google.com/iam/docs/roles-permissions/cloudbuild.md.txt#cloudbuild.builds.builder)（`roles/cloudbuild.builds.builder`）


如需瞭解如何授予約角色，請參閱[管理專案、資料夾與機構的存取權](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access.md.txt)。


您的管理員也可能可以透過[自訂
角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles)或其他[預先定義的
角色](https://docs.cloud.google.com/iam/docs/roles-overview#predefined)，為 [Compute Engine 預設服務帳戶](https://docs.cloud.google.com/compute/docs/access/service-accounts.md.txt#default_service_account)
授予約所需的權限。

如果您有授予約角色的權限，也可以在部署應用程式時再授予約這些角色。

## 建立含有提示詞變數的提示詞

前往 Agent Studio 的[建立提示詞頁面](https://console.cloud.google.com/agent-platform/studio/multimodal)，
然後在提示詞輸入框中按一下 **Add
variable**。

在 **Manage prompt variables** 對話框中，輸入變數名稱並為其指定
值。然後按一下 **Apply**。

![Manage prompt variables 對話框](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/agent-studio/images/deploy/02-prompt-variable-dialog.png)

在提示詞輸入框中，使用該變數撰寫提示詞，然後調整
其他參數。例如，您可以啟用 **Grounding with
Google Search**，並將「Always get current weather from the web」設為
系統指令。

## 將提示詞部署為 Web 應用程式

若要將提示詞部署為 Web 應用程式，請按一下
，然後按一下
**Deploy as app**。

![按一下 build with code 按鈕，再按一下 deploy as app](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/agent-studio/images/deploy/04-click-build-with-code-button.png)

### 儲存提示詞

儲存提示詞的對話框會彈出，因為提示詞必須先儲存
才能部署。提示詞儲存後，部署對話框會自動開啟。

![部署前先儲存提示詞](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/agent-studio/images/deploy/05-save-prompt.png)

> [!NOTE]
> **注意：** 首次在某個區域儲存提示詞可能需要 2-3 分鐘才能完成。1 分鐘後會出現警告框。這是預期的一次性緩慢操作。之後在相同專案與區域進行的任何提示詞儲存操作，只需幾秒鐘即可完成。

### 首次部署時啟用 API 並授予約權限

1. 提示詞儲存後，部署流程將繼續。如果這是您的首次部署，您會看到啟用所需 API 的對話框。按一下 **Enable required APIs**。
2. API 啟用後，**Create a web app** 對話框會出現。您可以選擇 **Require authentication (via [Identity-Aware Proxy](https://docs.cloud.google.com/iap/docs/enabling-cloud-run.md.txt))** 或 **Allow public access**。
   - 若選擇需要驗證，請依照[授予約存取權的指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agent-studio/deploy-vais-prompt.md.txt#grant-access)（包括您自己）。
   - 當您選取 **Allow public access** 時，表示任何人都可以存取該應用程式。因此，**請勿在提示詞中包含敏感或可識別個人身分的資訊（PII）**。勾選 **I understand this app will be deployed publicly** 核取方塊以確認。
3. 按一下 **Create app** 以開始部署。
4. 如果這是您的首次部署，會再彈出另一個對話框，要求您將所需角色授予約服務帳戶。按一下 **Grant all** 以繼續。

   > [!NOTE]
   > **注意：** 如果您沒有啟用 API 或授予約存取權的權限，請專案管理員為您授予約必要的權限。詳情請參閱[部署服務帳戶所需的角色](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agent-studio/deploy-vais-prompt.md.txt#service-account-required-roles)。

### 部署開始

Agent Studio 會建立一個 zip 檔案，其中包含 Web 應用程式的原始
程式碼，並將 zip 檔案上傳至 Cloud Storage
值區。部署開始後，**Manage web app** 對話框會彈出，其中包含
您部署的相關資訊，例如應用程式的名稱、上次
部署時間、部署狀態等。

![Manage app 對話框](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/agent-studio/images/deploy/10-manage-app-dialog.png)

## 監控部署狀態

部署需要 2-3 分鐘才能完成，部署狀態會顯示在
**Manage web app** 對話框的 **Status** 欄中。如果您關閉了
**Manage web app** 對話框，可以從 **Build
with code** 按鈕下方的選單重新開啟。

部署完成後，狀態欄會變更為 **Ready**，
且 **Open** 按鈕會出現在應用程式名稱旁。

![Open 按鈕出現在應用程式名稱旁](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/agent-studio/images/deploy/12-open-app.png)

### 存取控制與密鑰

您的 Web 應用程式部署時，預設啟用 **Allow unauthenticated** 存取控制
。您可以按一下鉛筆圖示
按鈕將其關閉。詳情請參閱[關閉公開存取一節](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agent-studio/deploy-vais-prompt.md.txt#turn-off-public-access)。

為了提供基本保護，Web 應用程式要求在提交提示詞的 URL 後附加密鑰。您可以在
**Secret Key** 欄中找到密鑰。如果您從
Agent Studio 開啟 Web 應用程式，密鑰會自動附加到 URL。

### 開啟 Web 應用程式並提交提示詞

在 **Manage web app** 對話框中按一下 **Open**，即可存取已部署的
應用程式。開啟應用程式時，URL 應已附加密鑰，格式為 `?key=SECRET_KEY`。

![從 manage app 對話框開啟 Web 應用程式。密鑰已附加到 URL。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/agent-studio/images/deploy/13-web-app.png)

為變數輸入值，然後按一下 **Submit**。您應該能在
右側看到結果。

![從 Web 應用程式提交提示詞](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/agent-studio/images/deploy/13-2-web-applications-results.png)

### 從 Build with code 按鈕選單開啟 Web 應用程式

如果您的 Web 應用程式已就緒，您也可以從 **Build with
code** 按鈕選單開啟它。

![從 build with code 按鈕選單開啟應用程式](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/agent-studio/images/deploy/16-open-app-from-build-with-code.png)

Cloud Run 是無伺服器服務，也就是說，應用程式的容器
在未被積極使用時會關閉。因此，Web
應用程式有時可能需要幾秒鐘才能載入，或者如果您讓 Web 應用程式閒置太久，提交可能無法運作。重新整理頁面
應該可以解決此問題。

### 從通知鈴鐺監控狀態

您也可以按一下鈴鐺圖示，從 **Notifications** 選單監控狀態。如果部署成功完成，鈴鐺圖示會停止載入動畫並顯示綠色圓圈。

![從通知鈴鐺監控狀態](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/agent-studio/images/deploy/14-notification-bell.png)

如果您按一下該通知，它會將您重新導向至 Cloud Run
頁面。Cloud Run 頁面中的 URL 並未附加
密鑰。您需要以 `?key=SECRET_KEY` 格式手動附加。

![Cloud Run 頁面中的應用程式連結未附加密鑰](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/agent-studio/images/deploy/15-cloud-run-page.png)

## 更新並重新部署您的提示詞

您可以進一步在 Agent Studio 中編輯提示詞，並將
提示詞轉換為對話。然後按一下 **Build with code** 按鈕，再按一下
**Manage app** 以開啟 **Manage web app** 對話框。按一下 **Update app**，
即可使用更新後的提示詞重新部署 Web 應用程式。

確認對話框會出現。它會告訴您，如果重新部署，您將
失去在 Agent Studio 之外對已部署 Web 應用程式所做的任何變更
（例如在 [Cloud Run 原始程式碼
編輯器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agent-studio/deploy-vais-prompt#edit-source-code)中所做的變更）。按一下 **Confirm** 以繼續。

**Manage web app** 對話框會再次彈出。流程與
初次部署類似。您可以[用與首次
部署相同的方式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agent-studio/deploy-vais-prompt#monitoring_the_deployment_status)監控進度。

更新完成後，您可以再次開啟 Web 應用程式。您會看到
帶有提示詞變數的對話 UI。填入值並輸入任何
非空白內容，即可繼續對話。

![更新後的應用程式具有聊天 UI](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/agent-studio/images/deploy/20-updated-app.png)

## 插入多模態內容

您可以將圖片、影片、音訊與文件等輸入插入
對話 UI。支援哪些輸入取決於為
提示詞選取的模型。請參閱[各
模型的多模態支援文件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/google-models)。

若要插入檔案，請按一下對話
輸入框中的迴紋針圖示按鈕。

![插入多模態輸入](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/agent-studio/images/deploy/21-multimodal.png)

您將能使用所提供的輸入與模型互動。

![使用多模態輸入與模型互動](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/agent-studio/images/deploy/22-multimodal-image.png)

## 進階主題

熟悉部署流程後，您可以考慮
下列操作。

### 在 Cloud Run 中編輯原始程式碼

如果您想自訂 Web 應用程式，可以在 Cloud Run 中變更
原始程式碼。從 **Manage web app** 對話框中，按一下該列末尾的
更多圖示按鈕，開啟 Cloud Run 原始程式碼
頁面。
![從 manage web app 對話框開啟原始程式碼編輯器](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/agent-studio/images/deploy/adv-edit-01-open-source-code.png)


或者，您也可以從 Web
應用程式中按一下 **source code editor** 連結，前往安全性頁面。


在 Cloud Run 原始程式碼頁面中，按一下 **Edit source** 以開始
編輯模式。完成後，按一下 **Save and redeploy**。

> [!NOTE]
> **注意：** Cloud Run 不直接支援版本控制。如果您從 Agent Studio 重新部署，變更也會被覆寫。若要儲存某個版本，您可以按一下左下角的 **Download ZIP**，在重新部署前儲存目前版本。


重新部署完成後，您需要從
Agent Studio 開啟應用程式。您可以從
**Deployed from
Agent Platform** 徽章中的連結前往
Agent Studio 頁面。

### 授予約存取權


若要授予約使用者或群組存取應用程式的權限，請依照下列步驟操作：

1. 開啟 **Manage Web App** 對話框。
2. 按一下 **Access Control** 欄中的鉛筆圖示。Cloud Run 安全性頁面會在新分頁中開啟。
3. 在 Cloud Run 安全性頁面上，找到 Identity-Aware Proxy (IAP) 的核取方塊。確認已勾選，然後按一下 **Edit Policy**。
4. 會出現一個子工作，讓您編輯存取權。將使用者或群組電子郵件輸入 **Principal** 欄位。如果您是機構中的使用者，只能新增來自相同機構的使用者。
   ![編輯 IAP 的子工作](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/agent-studio/images/deploy/adv-07-edit-iap.png)
5. 將存取等級欄位留空。
6. 按一下 **Save**。
7. 子工作關閉後，再在 Cloud Run 頁面中按一下 **Save**。
   ![再次在 Cloud Run UI 中儲存](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/agent-studio/images/deploy/adv-08-edit-iap-cloudrun-save.png)

   > [!WARNING]
   > 第二次按一下 **Save** 的步驟是讓變更生效的必要步驟。政策編輯生效也可能有幾分鐘的延遲。

### 關閉公開存取


當您不需要 Web 應用程式可公開存取時，可以
在 Cloud Run 中將其關閉。開啟 **Manage Web App** 對話框，並
按一下 **Access Control** 欄中的鉛筆圖示。
Cloud Run 安全性頁面會在新分頁中開啟。


您也可以從 Web
應用程式中按一下 **Security settings** 連結，前往安全性頁面。


在 Web 應用程式對應的
Cloud Run 服務的安全性頁面中，勾選 **Use Cloud IAM to
authenticate incoming requests**，並選擇 **Require authentication**。
按一下 **Save**。


如此一來，您的 Web 應用程式將無法再透過
URL 存取。如果您嘗試存取，將會看到 **Error: Forbidden** 頁面。

### 再次開啟公開存取


如果您想重新開啟公開存取，請清除 **Use Cloud
IAM to authenticate incoming requests** 核取方塊並儲存。
如果您選擇 **Allow unauthenticated invocations**，若
您的專案位於機構中，將無法運作。
詳情請參閱 [Cloud Run
中的驗證](https://docs.cloud.google.com/run/docs/authenticating/overview)。

### 設定本機存取以供開發


在 Public Preview 中，尚不支援存取控制。因此，一旦
您關閉公開存取，存取 Web 應用程式的唯一方式就是
設定本機 Proxy。您可以透過 gcloud
指令來完成。首先，透過 Google Cloud 控制台右上角的終端機圖示
按鈕開啟 Cloud Shell。

系統會要求您授權 Cloud Shell。按一下 **Authorize** 以
繼續。


完成後，開啟 **Manage web app** 對話框，並按一下該列末尾的
更多圖示按鈕以查看更多操作。按一下 **Set up
local access via Cloud Shell**。
![從 manage web app 對話框取得設定本機存取的指令](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/agent-studio/images/deploy/adv-05-cloud-shell-command.png)


一條指令會新增到您的 Cloud Shell。按 Enter 並等待其
列印完畢。按一下以 `Click on the
link to preview` 開頭的那一行中的連結。您將能查看您的應用程式。此連結
僅在 gcloud 指令執行期間有效。
![Cloud Shell 中的本機存取連結](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/agent-studio/images/deploy/adv-06-local-access.png)

## 常見問題

#### 驗證錯誤：無密鑰

如果您看到下列錯誤，表示 URL 未附加密鑰
。請依照[從 Agent Studio 開啟 Web
應用程式的說明](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agent-studio/deploy-vais-prompt.md.txt#open-web-app)，
或從
**Manage app** 對話框複製密鑰，並以
`?key=SECRET_KEY` 格式將其附加到 URL。
![無密鑰的錯誤](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/agent-studio/images/deploy/error-01-no-secret-key.png)

#### 驗證錯誤：密鑰無效

下列錯誤表示附加到 URL 的密鑰無效。
密鑰是每個提示詞專屬的。如果您有來自另一個
提示詞的密鑰，將無法運作。請依照[正確開啟
Web 應用程式的說明](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agent-studio/deploy-vais-prompt#open-web-app)。
![無效密鑰的錯誤](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/agent-studio/images/deploy/error-02-invalid-key.png)

#### 400 Invalid argument：輸入空白

下列錯誤發生於提示詞變數中有輸入，
但聊天內容空白時；會出現 400 錯誤訊息。您可以透過
輸入任何非空白內容並重新提交來修正。
![空白內容的錯誤](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/agent-studio/images/deploy/error-03-invalid-input.png)

#### 400 Invalid argument：mimeType 不受支援

如果您選擇模型不支援的檔案類型，它會傳回
400 錯誤。這是預期行為，您必須使用模型
支援的其他檔案類型。請參閱
[各模型的多模態支援文件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/google-models.md.txt)。
![不受支援的 mime 類型的錯誤](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/agent-studio/images/deploy/error-03-invalid-input.png)

## 後續步驟

總覽

### [建構總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build.md.txt)


瞭解如何在 Google Agent Platform 中建構代理程式。

指南

### [Agent Studio 功能](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agent-studio/agent-studio-capabilities.md.txt)


瞭解 Agent Studio 的功能。

快速入門

### [Agent Studio 快速入門：向 Gemini 傳送文字提示詞](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agent-studio/quickstart.md.txt)


瞭解如何使用 Agent Studio 向 Gemini 傳送文字提示詞。
