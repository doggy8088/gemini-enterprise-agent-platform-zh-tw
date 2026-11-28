---
title: "建立 Cloud Run 服務"
original_title: "Create a Cloud Run service"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/streamlit/create-cloudrun-service"
lastmod: "2026-11-20T00:25:16+00:00"
---

在這個步驟中，您將建立一個 Cloud Run 服務，用來部署上一個步驟中您已建立分支（fork）的存放區裡的應用程式。您也會設定自動 Cloud Build 觸發條件，讓每當您將新的 commit 推送到存放區時，應用程式都會自動建置並部署到 Google Cloud。

## 建立具備持續建置的 Cloud Run 服務

1. 在 Google Cloud 控制台中，前往 Cloud Run。

   [前往 Cloud Run](https://console.cloud.google.com/run)
2. 按一下 **Create service**。

3. 選取 **Continuously deploy from a repository**。

4. 按一下 **Set up with Cloud Build**。

5. 在「**Repository**」清單中，選取您為應用程式建立的已建立分支的 GitHub 存放區。

   如果您的存放區未列出，請按一下 **Manage connected repositories**。完成這個步驟時，如果系統提示，請進行下列操作：
   - 向 GitHub 進行驗證。

   - 在您的 GitHub 帳戶上安裝 Cloud Build。

6. 如果這是您第一次在專案中選取供 Cloud Build 使用的存放區，請勾選核取方塊，表示您同意使用條款政策。

7. 按一下 **Next**。

8. 在「**Build configuration**」區段中，輸入下列詳細資訊：

   - **Branch**：預設分支是 `^main$`。請勿更新這項設定。

   - **Build type**：按一下 **Dockerfile**。

   - **Source location**：輸入下列內容：

         /gemini/sample-apps/gemini-streamlit-cloudrun/Dockerfile

9. 按一下 **Save**。

10. 在「**Create service**」頁面的「**Configure**」區段中，輸入下列詳細資訊：

    - **Service name**：輸入 `gemini-streamlit-cloudrun`。

    - **Authentication**：按一下 **Allow public access**。

    - **Service autoscaling**：將「**Minimum number of instances**」設定為 `1`。

11. 按一下 **Container(s), volumes, networking, security**。

12. 在「**Revision autoscaling**」區段中，輸入下列內容：

    - **Minimum number of instances**：輸入 `1`。

    - **Maximum number of instances**：輸入 `3`。

13. 按一下 **Create**。

14. 選用：如要測試應用程式部署到 Cloud Run 的結果，請進行下列操作：

    1. 在 Cloud Run 的「**Services**」頁面上，按一下服務名稱。

       [前往 Services 頁面](https://console.cloud.google.com/run)
    2. 在「**Service details**」頁面上，按一下服務名稱旁顯示的 **URL**。

## 設定自動 Cloud Build 觸發條件

1. 前往 Cloud Build 中的「**Triggers**」頁面。

   [前往 Triggers 頁面](https://console.cloud.google.com/cloud-build/triggers)
2. 按一下新觸發條件的名稱。

3. 在「**Source**」下方，按一下以展開 **Show included and ignored files filters**。

4. 在「**Included files filter**」方塊中，輸入 `gemini-streamlit-cloudrun/**`。

5. 按一下 **Save**。

   > [!TIP]
   > **Tip:** 如果您想再次手動建置 Cloud Run 服務，請前往「**Triggers**」頁面，然後按一下 **Run**。
