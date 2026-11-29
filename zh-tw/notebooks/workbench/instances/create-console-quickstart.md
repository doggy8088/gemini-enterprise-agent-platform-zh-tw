---
title: "使用 Google Cloud 主控台建立執行個體"
original_title: "Create an instance by using the Google Cloud console"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/create-console-quickstart"
lastmod: "2026-11-20T00:25:16+00:00"
---

# 使用 Google Cloud 主控台建立執行個體

瞭解如何使用 Google Cloud 主控台建立 Gemini Enterprise Agent Platform Workbench 執行個體並開啟 JupyterLab。本頁也說明如何停止、啟動、重設或刪除執行個體。

## 事前準備

<br />

> [!NOTE]
> **注意：** [Notebooks API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest.md.txt) 可讓您管理 Agent Platform Workbench 資源。如需管理 Agent Platform 資源，請參閱 [Agent Platform API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest.md.txt)。

### 必要角色


若要取得建立及管理 Agent Platform Workbench 執行個體所需的權限，

請要求管理員授予您專案層級的 [Notebooks Admin](https://docs.cloud.google.com/iam/docs/roles-permissions/notebooks.md.txt#notebooks.admin)（`roles/notebooks.admin`）IAM 角色。


如需瞭解授予角色的相關資訊，請參閱[管理專案、資料夾和機構的存取權](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access.md.txt)。


您或許也可以透過[自訂角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles)或其他[預先定義的角色](https://docs.cloud.google.com/iam/docs/roles-overview#predefined)取得所需權限。

## 建立執行個體

1. 在 Google Cloud 主控台中，前往**執行個體**頁面。

   [前往執行個體](https://console.cloud.google.com/agent-platform/workbench/instances)
2. 按一下**建立新執行個體**。

3. 在**名稱**中輸入 `my-instance`。

4. 按一下**建立**。

完成本文件所述的工作後，您可以刪除所建立的資源，以避免持續計費。如需瞭解詳情，請參閱[清理](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/create-console-quickstart.md.txt#clean-up)。

## 開啟 JupyterLab

建立執行個體後，Agent Platform Workbench 會自動啟動執行個體。在執行個體佈建期間，**開啟 JupyterLab** 連結一開始為停用狀態。請等待執行個體狀態變為啟用。

當執行個體可供使用時，請在執行個體名稱旁邊按一下**開啟 JupyterLab**。

您的 Agent Platform Workbench 執行個體隨即開啟 JupyterLab。

## 開啟新的筆記本檔案

1. 在 JupyterLab 中，選取**檔案 \> 新增 \> 筆記本**。

2. 在**選取核心**對話方塊中，選取 **Python 3**，然後按一下**選取**。

   新的筆記本檔案隨即開啟。

## 停止執行個體

1. 在 Google Cloud 主控台中，前往**執行個體**頁面。

   [前往執行個體](https://console.cloud.google.com/agent-platform/workbench/instances)
2. 選取您要停止的執行個體。

3. 按一下**停止**。

## 啟動執行個體

1. 在 Google Cloud 主控台中，前往**執行個體**頁面。

   [前往執行個體](https://console.cloud.google.com/agent-platform/workbench/instances)
2. 選取您要啟動的執行個體。

3. 按一下**啟動**。

## 重設執行個體

重設執行個體會強制清除執行個體的記憶體內容，並將執行個體重設為初始狀態。如需瞭解重設執行個體的運作方式，請參閱[重設作業](https://docs.cloud.google.com/compute/docs/instances/suspend-stop-reset-instances-overview.md.txt#resetting-instance)。

1. 在 Google Cloud 主控台中，前往**執行個體**頁面。

   [前往執行個體](https://console.cloud.google.com/agent-platform/workbench/instances)
2. 選取您要重設的執行個體。

3. 按一下
   ![重設圖示](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/notebooks/workbench/images/reset.png)
   **重設**，然後按一下**重設**以確認。

## 清理


為避免 Google Cloud 帳戶因本頁使用的資源而產生費用，請依下列步驟操作。

如果您是為了瞭解 Agent Platform Workbench 執行個體而建立新專案，且不再需要該專案，請[刪除專案](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#shutting_down_projects)。

如果您使用的是現有的 Google Cloud 專案，請刪除您建立的資源，以避免帳戶產生費用：

1. 在 Google Cloud 主控台中，前往**執行個體**頁面。

   [前往執行個體](https://console.cloud.google.com/agent-platform/workbench/instances)
2. 選取包含您要刪除的執行個體的資料列。

3. 按一下**刪除**。
   （視視窗大小而定，
   **刪除**按鈕可能位於
   選項選單中。）

4. 若要確認，請按一下**確認**。

## 後續步驟

1. 閱讀[Agent Platform Workbench 執行個體簡介](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/introduction)。
2. 若要使用筆記本協助您開始使用 Gemini Enterprise Agent Platform 和其他 Google Cloud 服務，請參閱 [Agent Platform 筆記本教學課程](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/jupyter-notebooks)。
