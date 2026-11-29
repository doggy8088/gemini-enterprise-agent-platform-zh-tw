---
title: "將筆記本儲存至 GitHub"
original_title: "Save to GitHub"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/save-to-github"
lastmod: "2026-11-20T00:25:24+00:00"
---

本頁說明如何使用 `jupyterlab-git` 擴充功能，將 Agent Platform Workbench 執行個體的
筆記本檔案儲存至 GitHub。您可以這麼做來建立筆記本的備份，或讓其他人可以使用該筆記本。

在 Agent Platform Workbench 執行個體中，您可以使用 `jupyterlab-git`
擴充功能協助進行版本控管。如需瞭解詳情，請參閱
GitHub 上的 [`jupyterlab-git`](https://github.com/jupyterlab/jupyterlab-git/blob/main/README.md)。

## 建立 GitHub 存放區

如果您尚未擁有
[GitHub](https://github.com/) 存放區，
必須先建立一個。

建立 GitHub 存放區時，請務必勾選 **使用 README 初始化此存放區**
核取方塊，確保您的 GitHub 存放區可以複製。

![使用 README 檔案初始化 GitHub 存放區。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/notebooks/workbench/instances/images/github-01.png)

## 在 Agent Platform Workbench 執行個體中複製 GitHub 存放區

若要在 Agent Platform Workbench 執行個體中複製 GitHub 存放區，
請完成下列步驟：

1. 在 GitHub 存放區中，按一下 **程式碼** 按鈕，
   然後按一下 **本機** 分頁。

2. 複製 **HTTPS** 網址。

3. 在 Google Cloud 主控台中，前往 **執行個體** 頁面。

   [前往「執行個體」](https://console.cloud.google.com/agent-platform/workbench/instances?project)
4. 按一下 **開啟 JupyterLab** 以開啟
   您的 Agent Platform Workbench 執行個體。

5. 在 JupyterLab
   **檔案瀏覽器** 中，選取
   您要複製 GitHub 存放區的資料夾。例如
   主資料夾。

   ![Gemini Enterprise Agent Platform Workbench 中的 JupyterLab 檔案瀏覽器，醒目顯示可複製 GitHub 存放區的主資料夾。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/notebooks/workbench/instances/images/github-04.png)
6. 在 JupyterLab 中，選取
   **Git \> 複製存放區**。

7. 在 **複製存放區** 對話方塊中，貼上
   GitHub 存放區的 HTTPS 網址。

   ![顯示存放區網址欄位以及子模組與下載存放區選項的對話方塊。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/notebooks/workbench/instances/images/github-06.png)
8. 如果系統提示，請輸入您的憑證。

   - 如果您使用 GitHub 使用者名稱和密碼，請輸入您的
     GitHub 使用者名稱和密碼。

   - 如果您在 GitHub 上使用雙重驗證，
     請建立並使用 [個人存取 token](https://help.github.com/en/articles/creating-a-personal-access-token-for-the-command-line)。

9. 按一下 **複製**。

10. 您的 Agent Platform Workbench 執行個體會將存放區
    顯示為新的資料夾。如果您看不到已複製的 GitHub 存放區
    資料夾，請按一下 **重新整理檔案清單** 按鈕。

    ![Gemini Enterprise Agent Platform Workbench 中的 JupyterLab 檔案瀏覽器，醒目顯示「重新整理檔案清單」按鈕。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/notebooks/workbench/instances/images/github-09.png)

## 使用 GitHub 使用者資訊設定執行個體

1. 在 JupyterLab 中，開啟存放區所在的資料夾。

2. 選取 **Git \> 在終端機中開啟 Git 存放區**
   以開啟 Git 終端機視窗。

3. 在 Git 終端機視窗中，輸入下列指令以設定
   您的 Git 使用者名稱和電子郵件：

   ```
   git config --global user.name "USERNAME"
   git config --global user.email "EMAIL_ADDRESS"
   ```

   請替換下列內容：
   - `USERNAME`：您的 GitHub 使用者名稱
   - `EMAIL_ADDRESS`：您的 GitHub 帳戶電子郵件地址
4. 如果您的 GitHub 帳戶需要 SSH 驗證，請完成
   下列步驟以連接您的帳戶：

   1. 在 Agent Platform Workbench 執行個體的 Git 終端機中，依照 GitHub 的 [產生新 SSH 金鑰的說明](https://help.github.com/en/github/authenticating-to-github/generating-a-new-ssh-key-and-adding-it-to-the-ssh-agent) 進行操作。

   2. 依照 [將該 SSH 金鑰新增至 GitHub 帳戶的說明](https://help.github.com/en/github/authenticating-to-github/adding-a-new-ssh-key-to-your-github-account) 進行操作。

5. 關閉 Git 終端機視窗。

## 將已提交的檔案新增至 GitHub 存放區

1. 在 JupyterLab 中，開啟存放區所在的資料夾。

2. [新增筆記本](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/create-console-quickstart.md.txt#open-a-new-notebook-file)。

3. 選取 **Git** 分頁。您的新筆記本會列在 **未追蹤**
   群組中。

4. 若要將新筆記本新增為 GitHub 存放區的檔案，請在新筆記本上按一下滑鼠右鍵，然後選取 **追蹤** 。在 **Git** 分頁中，您的筆記本
   現在會新增至 **已暫存** 群組。

5. 若要將新筆記本提交至 GitHub 存放區，請在 **Git** 分頁的
   **摘要** 欄位中新增提交註解，然後按一下 **提交**。

6. 選取 **Git \> 推送至遠端**。

   - 如果您使用 GitHub 使用者名稱和密碼，系統提示時請輸入您的
     GitHub 使用者名稱和密碼。

   - 如果您在 GitHub 上使用雙重驗證，請輸入您的
     GitHub 使用者名稱和個人存取 token。

   `git push` 指令完成後，您已提交的檔案即位於
   您的 GitHub 存放區中。

## 後續步驟

- [使用 Cloud Storage 備份及還原檔案](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/restore-cloud-storage)

- [使用快照備份及還原資料](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/restore-snapshot)
