---
title: "管理 JupyterLab 存取權"
original_title: "Manage access to JupyterLab"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/manage-access-jupyterlab"
lastmod: "2026-11-20T00:25:38+00:00"
---

本頁說明如何授權存取 Gemini Enterprise Agent Platform Workbench 執行個體的 JupyterLab 介面。

您可以透過執行個體的存取模式，控管 Agent Platform Workbench 執行個體的
JupyterLab 介面存取權。您會在建立
Agent Platform Workbench 執行個體時設定 JupyterLab 存取模式。
筆記本建立完成後，存取模式就無法再變更。

JupyterLab 存取模式決定了哪些人可以使用
執行個體的 JupyterLab 介面。
存取模式也決定了執行個體與其他 Google Cloud 服務互動時所使用的憑證。

## 存取權限制

授權主體存取
Agent Platform Workbench 執行個體的 JupyterLab 介面，
並不會授權存取執行個體本身。例如，
如要啟動、停止或重設執行個體，您必須透過在執行個體上設定
[IAM 政策](https://docs.cloud.google.com/iam/docs/policies)，授權主體執行這些操作。
如要授權存取 Agent Platform Workbench 執行個體，
請參閱[管理
Agent Platform Workbench 執行個體的存取權](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/manage-access)。

> [!CAUTION]
> **注意：**撤銷使用者對 Agent Platform Workbench 執行個體的 IAM 權限後，該使用者可能仍可使用現有的瀏覽器工作階段存取 JupyterLab 網頁介面，最長可達五天。如要立即阻止存取，請停止或重設 Agent Platform Workbench 執行個體。

## JupyterLab 存取模式

Agent Platform Workbench 執行個體支援下列存取模式：

- [僅限單一使用者](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/manage-access-jupyterlab.md.txt#single-user-only)：**僅限單一使用者**存取模式
  僅授權您指定的使用者存取。

- [服務帳戶](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/manage-access-jupyterlab.md.txt#service-account)：**服務帳戶**存取模式
  授權存取服務帳戶。您可以透過這個服務帳戶授權一或多位使用者存取。

> [!NOTE]
> **注意：**如要透過單一使用者選項或服務帳戶授權存取執行個體，您必須使用個別使用者帳戶的電子郵件地址。不支援群組存取權。

## 僅限單一使用者

建立具有**僅限單一使用者**存取權的 Agent Platform Workbench 執行個體時，
您需要指定一個使用者帳戶。
指定的使用者帳戶是唯一可以存取
JupyterLab 介面的使用者。如果指定的使用者不是執行個體的建立者，您必須將
[服務帳戶使用者角色](https://docs.cloud.google.com/iam/docs/service-accounts#user-role)
(`roles/iam.serviceAccountUser`) 授權給指定使用者，該角色適用於執行個體的服務帳戶。如果
執行個體需要存取其他 Google Cloud 資源，這個
服務帳戶
也必須有權存取那些 Google Cloud 資源。

> [!NOTE]
> **注意：**建立具有**僅限單一使用者**存取權的 Agent Platform Workbench 執行個體時，您的執行個體會使用 Compute Engine 預設服務帳戶完成開機程序。開機程序完成後，您指定的使用者帳戶即可存取執行個體。

### 授權單一使用者存取

如要授權單一使用者存取，請完成下列步驟。

1. [建立
   Agent Platform Workbench 執行個體](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/create-console-quickstart)
   並使用下列規格：

   1. 在**建立執行個體**對話方塊的
      **IAM 與安全性**區段中，選取**僅限單一使用者**存取模式。

   2. 在**使用者電子郵件**欄位中，輸入您要
      授權存取的使用者帳戶。

2. 完成對話方塊的其餘部分，然後按一下**建立**。

## 服務帳戶

建立具有**服務帳戶**存取權的 Agent Platform Workbench 執行個體時，
您需要指定一個服務帳戶。如果
執行個體需要存取
其他 Google 資源，這個服務帳戶也必須有權存取那些
Google 資源。

指定服務帳戶時，
請選擇下列其中一種：

- 選取 Compute Engine 預設服務帳戶。
- 指定自訂服務帳戶。自訂服務帳戶必須與您的 Agent Platform Workbench 執行個體位於同一個專案中。如要建立執行個體，您必須在該服務帳戶上具備 `iam.serviceAccounts.actAs` 權限。

如要透過服務帳戶授權使用者存取，
您必須針對每位需要存取 JupyterLab 的使用者，
在指定的服務帳戶上授權 `iam.serviceAccounts.actAs` 權限。

### 透過服務帳戶授權多位使用者存取

1. [建立
   Agent Platform Workbench 執行個體](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/create-console-quickstart)
   並使用下列規格：

   1. 在**建立執行個體**對話方塊的
      **IAM 與安全性**區段中，選取**服務帳戶**存取模式。

   2. 選擇 Compute Engine 預設服務帳戶
      或[自訂
      服務帳戶](https://docs.cloud.google.com/iam/docs/creating-managing-service-accounts)。

      - 如要使用 Compute Engine 預設服務帳戶，
        請選取**使用 Compute Engine 預設服務帳戶**。

      - 如要使用自訂服務帳戶，請清除
        **使用 Compute Engine 預設服務帳戶**核取方塊，然後
        在**服務帳戶電子郵件**欄位中輸入
        您的自訂服務帳戶電子郵件地址。

2. 完成對話方塊的其餘部分，然後按一下**建立**。

3. 針對每位需要存取 JupyterLab 的使用者，
   [在您的服務帳戶上授權 `iam.serviceAccounts.actAs` 權限](https://docs.cloud.google.com/iam/docs/manage-access-service-accounts)。

## 存取模式中繼資料

您在
Agent Platform Workbench 執行個體建立期間設定的存取模式，
會儲存在筆記本中繼資料中。

選取**僅限單一使用者**存取模式時，
Agent Platform Workbench 會為 `proxy-mode` 與 `proxy-user-mail` 儲存一個值。
以下是單一使用者存取權中繼資料項目的範例：

- `proxy-mode=mail`
- `proxy-user-mail=user@example.com`

選取**服務帳戶**存取模式時，Agent Platform Workbench
會儲存 `proxy-mode=service_account` 中繼資料項目。

> [!CAUTION]
> **注意：**不支援變更存取模式中繼資料，這麼做可能會導致 JupyterLab 介面無法存取。

## 後續步驟

- [授權主體存取
  Agent Platform Workbench 執行個體。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/manage-access)

- 如要瞭解如何授權存取其他 Google 資源，請參閱
  [管理其他資源的存取權
  ](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access)。
