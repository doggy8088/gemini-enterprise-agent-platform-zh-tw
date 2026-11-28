---
title: "使用 IAM 條件控管工作階段存取"
original_title: "IAM Conditions"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sessions/iam-conditions"
lastmod: "2026-11-20T00:25:38+00:00"
---

根據預設，工作階段的 Identity and Access Management 權限是在專案層級授予的。本文件說明如何使用 IAM 條件（IAM Conditions），對 Agent Platform Sessions 資源進行更精細的存取控管。

## 總覽

IAM 條件可讓您只在符合指定條件時，才授予工作階段與工作階段事件資源的存取權。您可以依據 Session 資源中的 `userId` 字串來控管工作階段的存取，方法是使用 API 屬性 `aiplatform.googleapis.com/sessionUserId`，並以 Common Expression Language 撰寫運算式。使用者 ID 是建立工作階段時提供的任意字串，例如 `userId = "userA"`。

這些條件式 Identity and Access Management 政策是在專案層級建立的，適用於專案內的所有工作階段與工作階段事件。您可以將 IAM 條件套用到各種主體，包括專案的使用者與服務帳戶。

IAM 條件很適合用來同時將 Identity and Access Management（IAM）權限授予許多相關的工作階段資源，包括尚未存在的資源。您可以限制工作階段與事件的存取，讓使用者只能存取自己的資訊，或讓開發人員只能檢視特定的 Session 資源，無須額外授予特殊權限。

## 事前準備

如要為工作階段與工作階段事件設定條件式 Identity and Access Management 政策，請先完成下列事項：

- **查看 IAM 條件**：先熟悉 [IAM 條件總覽](https://docs.cloud.google.com/iam/docs/conditions-overview.md.txt)。
- **決定需要的角色**：找出適合您使用情境的[專用 Session IAM 角色](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sessions/iam-conditions.md.txt#session-roles)，以確保遵循最小權限原則。
- **找出受影響的主體**：找出組織中哪些人應該獲得哪些權限。例如，請考量下列問題：
  - 使用者是否應該能看到其他使用者的工作階段？
  - 開發人員是否應該能看到所有工作階段？
  - 專案管理員是否應該能看到所有工作階段？
  - 某些代理程式身分是否應該能存取某些工作階段？
- **授予 IAM 角色**：確認您具備執行本文件所述工作所需的角色，其中包含必要的權限。


  如要取得
  將 IAM 條件套用到 Agent Platform Sessions 資源
  所需的權限，

  請管理員授予您
  下列 IAM 角色：

  - 專案方面：Project IAM Admin（`roles/resourcemanager.projectIamAdmin`）


  如要進一步瞭解如何授予角色，請參閱[管理專案、資料夾與機構的存取權](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access.md.txt)。


  這些預先定義的角色包含

  將 IAM 條件套用到 Agent Platform Sessions 資源
  所需的權限。如要查看確切
  需要的權限，請展開「**必要權限**」一節：


  #### 必要權限

  將 IAM 條件套用到 Agent Platform Sessions 資源
  需要下列權限：
  - 在專案層級設定條件式 IAM 存取權：`resourcemanager.projects.setIamPolicy`


  您也可能可以透過[自訂角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles.md.txt)或其他[預先定義的角色](https://docs.cloud.google.com/iam/docs/roles-overview.md.txt#predefined)取得這些權限。如果您打算在整個機構中使用 IAM 條件，還需要[管理機構政策的權限](https://docs.cloud.google.com/resource-manager/docs/organization-policy/using-constraints#required-roles)。

## 為工作階段建立條件式存取

在專案層級的 Identity and Access Management 政策繫結中加入條件，即可授予工作階段的條件式存取。條件會使用 `api.getAttribute('aiplatform.googleapis.com/sessionUserId', "")` 函式來檢查工作階段資源的使用者 ID。使用者 ID 是您在[建立工作階段](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sessions/manage-with-api.md.txt#create-a-session)時定義的。

如需使用條件建立 IAM 政策的詳細指南，請參閱[允許政策中的條件](https://docs.cloud.google.com/iam/docs/conditions-overview#allow-conditions)。

如要將單一角色授予主體，請執行下列步驟：
<br />


### 主控台

1. 在 Google Cloud 主控台中，前往 **IAM** 頁面。

   [前往 IAM](https://console.cloud.google.com/projectselector/iam-admin/iam?supportedpurview=project,folder,organizationId)
2. 選取您的專案。

3. 選取要授予角色的主體：

   - 如要將角色授予在該資源上已擁有其他角色的主體，請找到包含該主體的那一列，按一下該列中的「**編輯主體**」，然後按一下「**新增其他角色**」。

     如要將角色授予[服務代理程式](https://docs.cloud.google.com/iam/docs/service-account-types#service-agents)，請勾選「**納入 Google 提供的角色授權**」核取方塊，即可看到其電子郵件地址。

     > [!NOTE]
     > **注意：**管理資源存取權時，無法編輯繼承的角色。如要編輯繼承的角色，請前往授予該角色的資源。

   - 如要在該資源上沒有任何既有角色的主體授予角色，請按一下「**授予存取權**」，然後輸入[主體識別碼](https://docs.cloud.google.com/iam/docs/principal-identifiers)。例如 `my-user@example.com` 或 `//iam.googleapis.com/locations/global/workforcePools/example-pool/group/example-group@example.com`。

4. 從下拉式清單中選取要授予的角色。為了最佳的安全性做法，請選擇只包含主體所需權限的角色。您可以選擇[專用 Session IAM 角色](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sessions/iam-conditions#session-roles)之一。

5. 使用 `aiplatform.googleapis.com/sessionUserId` 做為 API 屬性，為角色加入條件。可能的條件陳述式請參閱下方的[範例](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sessions/iam-conditions.md.txt#examples)。

6. 按一下「**儲存**」。主體即在該資源上獲得該角色。

<br />


### gcloud

1. 在 Google Cloud 主控台中，啟用 Cloud Shell。

   [啟用 Cloud Shell](https://console.cloud.google.com/?cloudshell=true)


   在 Google Cloud 主控台底部，會啟動一個
   [Cloud Shell](https://docs.cloud.google.com/shell/docs/how-cloud-shell-works.md.txt)
   工作階段並顯示指令列提示。Cloud Shell 是一個 shell 環境，已預先安裝 Google Cloud CLI，並已為您目前的專案設定好相關值。工作階段可能需要幾秒鐘才能完成初始化。
2.
   `add-iam-policy-binding`

   指令可讓您快速將角色授予主體。


   使用下列任何指令資料之前，請先完成下列替換：
   - `PROJECT_ID`：您的 Google Cloud 專案 ID。專案 ID 由英數字元組成，例如 `my-project`。

   - `PRINCIPAL`：主體（或成員）的識別碼，通常採用下列格式：`PRINCIPAL_TYPE:ID`。例如 `user:my-user@example.com` 或 `principalSet://iam.googleapis.com/locations/global/workforcePools/example-pool/group/example-group@example.com`。如需 `PRINCIPAL` 可用值的完整清單，請參閱[主體識別碼](https://docs.cloud.google.com/iam/docs/principal-identifiers.md.txt)。

     對於主體類型 `user`，識別碼中的網域名稱必須是 Google Workspace 網域或 Cloud Identity 網域。如要瞭解如何設定 Cloud Identity 網域，請參閱 [Cloud Identity 總覽](https://docs.cloud.google.com/identity/docs/overview.md.txt)。
   -
     `ROLE_NAME`：您要撤銷的角色名稱。請使用下列其中一種格式：

     - 預先定義的角色：`roles/aiplatform.IDENTIFIER`
     - 專案層級的自訂角色：`projects/PROJECT_ID/roles/IDENTIFIER`


     從下拉式清單中選取要授予的角色。為了最佳的安全性做法，請選擇只包含主體所需權限的角色。您可以選擇[專用 Session IAM 角色](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sessions/iam-conditions.md.txt#session-roles)之一。
   -
     `CONDITION`：使用 `aiplatform.googleapis.com/sessionUserId` 做為 API 屬性，為角色加入條件。可能的條件陳述式請參閱下方的[範例](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sessions/iam-conditions.md.txt#examples)。


   執行

   下列

   指令：

   #### Linux、macOS 或 Cloud Shell

   ```bash
   gcloud projects add-iam-policy-binding PROJECT_ID \
       --member=PRINCIPAL --role=ROLE_NAME \
       --condition=CONDITION
   ```

   #### Windows (PowerShell)

   ```bash
   gcloud projects add-iam-policy-binding PROJECT_ID `
       --member=PRINCIPAL --role=ROLE_NAME `
       --condition=CONDITION
   ```

   #### Windows (cmd.exe)

   ```bash
   gcloud projects add-iam-policy-binding PROJECT_ID ^
       --member=PRINCIPAL --role=ROLE_NAME ^
       --condition=CONDITION
   ```


   回應中會包含更新後的 IAM 政策。

<br />


### Terraform


如要瞭解如何套用或移除 Terraform 設定，請參閱 [Terraform 基本指令](https://docs.cloud.google.com/docs/terraform/basic-commands.md.txt)。


如需更多資訊，請參閱 [Terraform 供應商參考文件](https://registry.terraform.io/providers/hashicorp/google/latest/docs)。

如果您使用 Terraform 來設定 IAM 政策，可以在 [google_project_iam_member](https://registry.terraform.io/providers/hashicorp/google/latest/docs/resources/google_project_iam#google_project_iam_member) 資源中加入條件，以限制成員對工作階段的存取。

```terraform
resource "google_project_iam_member" "example" {
  project    = "PROJECT_ID"
  role       = "ROLE"
  member     = "MEMBER"
  condition {
    title       = "Session Access Condition"
    description = "IAM condition for Session"
    expression  = "CONDITION"
  }
}
```

請替換下列變數：

- `PROJECT_ID`：您的 Google Cloud 專案 ID。專案 ID 由英數字元組成，例如 `my-project`。
- `ROLE`：要授予的 IAM 角色，例如 `roles/aiplatform.sessionEditor`。
- `MEMBER`：要授予角色的主體，例如 `user:developerA@corp.com`。如需 `MEMBER` 可用值的完整清單，請參閱[主體識別碼](https://docs.cloud.google.com/iam/docs/principal-identifiers.md.txt)。
- `CONDITION`：使用 `aiplatform.googleapis.com/sessionUserId` 做為 API 屬性的 IAM 條件陳述式。可能的條件陳述式請參閱下方的[範例](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sessions/iam-conditions.md.txt#examples)。

<br />

<br />

<br />

## 使用者 ID 層級權限的最佳做法

為工作階段建立條件時，請遵循下列最佳做法：

1. **使用專用 Session IAM 角色**：Session IAM 條件只應用於適用於工作階段與工作階段事件的角色。您可以使用 `aiplatform.googleapis.com/sessionViewer`、`aiplatform.googleapis.com/sessionEditor` 與 `aiplatform.googleapis.com/sessionUser` 等專用角色，避免授予過於寬鬆的存取權。詳情請參閱[專用 Session IAM 角色](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sessions/iam-conditions.md.txt#session-roles)一節。

2. **使用正向條件**：我們建議對 `aiplatform.googleapis.com/sessionUserId` 使用正向條件（例如檢查是否相等，或檢查是否存在特定前置字串），以提高準確度。由於不支援的類型與服務會以空的使用者 ID 表示，負向條件（例如檢查是否不相等）可能會在無意間比對到大量資源，導致權限過於寬鬆、授予非預期的權限。

3. **盡可能縮短條件**：我們建議在 IAM 條件運算式中使用最短、最簡單的邏輯，特別是當您打算使用大量條件時。IAM 允許政策有大小限制，簡化條件可以避免碰到 IAM 的限制。詳情請參閱[限制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sessions/iam-conditions.md.txt#limitations)。例如，您可以將檢查兩個不同使用者 ID 的複合陳述式 `api.getAttribute('aiplatform.googleapis.com/sessionUserId', '') == 'sessionA' || api.getAttribute('aiplatform.googleapis.com/sessionUserId', '') == sessionB'` 簡化，因為它與較短的陳述式 `api.getAttribute('aiplatform.googleapis.com/sessionUserId', '') in ['sessionA', 'sessionB']` 評估結果相同。

## 專用 Session IAM 角色

使用 IAM 條件時，避免 IAM 政策過於寬鬆至關重要。下表列出在為工作階段 API 授予條件式 IAM 角色時可以使用的專用角色：

| 角色名稱 | 說明 | 包含的權限 |
|---|---|---|
| `roles/aiplatform.sessionViewer` | 授予工作階段的唯讀存取權與事件的列出權限。 | - `aiplatform.googleapis.com/sessions.get` - `aiplatform.googleapis.com/sessions.list` - `aiplatform.googleapis.com/sessionEvents.list` |
| `roles/aiplatform.sessionEditor` | 授予工作階段的寫入存取權與事件的附加權限。 | - `aiplatform.googleapis.com/sessions.create` - `aiplatform.googleapis.com/sessions.update` - `aiplatform.googleapis.com/sessions.delete` - `aiplatform.googleapis.com/sessionEvents.append` |
| `roles/aiplatform.sessionUser` | 授予工作階段與事件的完整存取權，包含檢視者與編輯者的所有權限。 | 包含 `sessionEditor` 與 `sessionViewer` 兩者的所有權限。 |

## 搭配工作階段使用 IAM 條件

本節涵蓋下列搭配工作階段使用 IAM 條件的範例：

1. [授予與使用者 ID 完全相符的工作階段讀取存取權。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sessions/iam-conditions.md.txt#example-1)

2. [授予使用者 ID 含有特定前置字串的工作階段寫入存取權。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sessions/iam-conditions#example-2)

3. [授予含有兩個使用者 ID 之一的工作階段完整存取權。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sessions/iam-conditions.md.txt#example-3)

### 授予與使用者 ID 完全相符的工作階段讀取存取權

下列條件僅授予個人 `userA@gmail.com` 檢視使用者 ID 恰好為 `userA` 的工作階段的權限。

這表示該個人可以取得工作階段並列出工作階段事件，前提是使用者 ID 恰好為 `userA`。該使用者無法存取使用者 ID 為 `userB` 等其他值的工作階段。

```
{
  "members": ["user:userA@gmail.com"],
  "role": "roles/aiplatform.sessionViewer",
  "condition": {
    "title": "Session Access Condition",
    "expression": "api.getAttribute('aiplatform.googleapis.com/sessionUserId', '') == 'userA'"
  }
}
```

### 授予使用者 ID 含有特定前置字串的工作階段寫入存取權

下列條件授予個人 `developerA@corp.com` 編輯任何使用者 ID 以 `user` 開頭的工作階段的權限。您可以使用 `startsWith` 檢查前置字串，使用 `endsWith` 檢查後置字串。

這表示該開發人員可以建立、更新與刪除工作階段，並附加事件，適用於使用者 ID 為 `userA` 或 `user1234` 等值的工作階段。

```
{
  "members": ["user:developerA@corp.com"],
  "role": "roles/aiplatform.sessionEditor",
  "condition": {
    "title": "Session Access Condition",
    "expression": "api.getAttribute('aiplatform.googleapis.com/sessionUserId', '').startsWith('user')"
  }
}
```

### 授予含有兩個使用者 ID 之一的工作階段完整存取權

下列條件授予群組 `group:engineering@corp.com` 使用者（檢視者與編輯者）存取權，適用於使用者 ID 僅為 `userA` 或 `user123` 的工作階段。

```
{
  "members": ["group:engineering@corp.com"],
  "role": "roles/aiplatform.sessionUser",
  "condition": {
    "title": "Session Access Condition",
    "expression": "api.getAttribute('aiplatform.googleapis.com/sessionUserId', '') in ['userA', 'user123']"
  }
}
```

## 限制

1. **主體數量限制**：IAM 政策最多可包含 1500 個不重複的主體。這個限制可以透過使用 Google 群組來管理。詳情請參閱[所有主體的限制](https://cloud.google.com/iam/docs/allow-policies#principal-limits)。

2. **`ListSessions` API 支援**：ListSessions API 不支援 IAM 條件。如要授予 ListSessions 權限，您必須授予主體無條件的角色，例如 `aiplatform.googleapis.com/sessionViewer`、`aiplatform.googleapis.com/sessionUser`，或相關的無條件 Gemini Enterprise Agent Platform 角色。
