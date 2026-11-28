---
title: "使用 IAM Conditions 控制 Agent Platform Memory Bank 的存取"
original_title: "IAM Conditions"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/iam-conditions"
lastmod: "2026-11-20T00:25:30+00:00"
---

Memory Bank 讓您能根據記憶與記憶修訂版本資源的範圍屬性，控制對它們的存取。您可以使用 [IAM Conditions](https://docs.cloud.google.com/iam/docs/conditions-overview.md.txt) 定義精細的存取控制，例如根據 Common Expression Language 中定義的條件，將存取限制於特定使用者或群組。

本文件說明如何為專案中的記憶與修訂版本建立並套用條件式存取政策。

如需權限的總覽資訊，請參閱[檢視必要角色](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/iam-conditions.md.txt#memory-roles)。

## 總覽

IAM Conditions 讓您只有在符合指定條件時，才能授予對記憶與記憶修訂版本資源的存取。您可以使用 API 屬性
`"aiplatform.googleapis.com/memoryScope"`，搭配以 Common
Expression Language 撰寫的運算式，根據記憶資源內的 `scope` 欄位控制對記憶的存取。範圍是在
建立或產生記憶時提供的任意字典，例如 `{'user_id': '123'}`，讓您
組織哪些記憶屬於哪個群組。

這些條件式 Identity and Access Management 政策是在專案層級建立的，
並套用至專案內的所有記憶。您可以將 IAM
條件套用至各種主體，包括專案的使用者與
服務帳戶。

IAM Conditions 適合用來同時授予許多相關 Memory Bank 資源的 Identity and Access Management (IAM)
權限，
包括尚不存在的資源。您可以限制對記憶
與修訂版本的存取，讓使用者只能存取自己的資訊，或讓
開發人員只能在沒有
特殊權限授予的情況下查看特定的 Memory Bank 資源。

## 事前準備

如要為記憶與記憶
修訂版本設定條件式 IAM 政策，請執行下列事項：

- **檢視 IAM Conditions**：熟悉 [IAM Conditions 總覽](https://docs.cloud.google.com/iam/docs/conditions-overview.md.txt)。
- **決定必要角色**：找出哪些[專門的 Memory Bank
  IAM 角色](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/iam-conditions#memory-roles)適合您的使用案例，以確保符合最小權限原則。
-
  **找出受影響的主體**：找出您的
  機構中誰應獲得哪些權限。例如，請考量
  下列事項：

  - 開發人員是否應能查看所有記憶。
  - 專案管理員是否應能查看所有記憶。
  - 特定的代理程式身分是否只能存取特定記憶。
- **授予 IAM 角色**：確認您擁有包含執行本文件工作所需權限的必要角色。


  如要取得將 IAM Conditions 套用至 Agent Platform Memory Bank 資源所需的權限，

  請管理員授予您
  下列 IAM 角色：

  - 專案：Project IAM Admin (\`roles/resourcemanager.projectIamAdmin\`)


  如需授予角色的詳細資訊，請參閱[管理專案、資料夾與機構的存取權](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access.md.txt)。


  這些預先定義的角色包含

  將 IAM Conditions 套用至 Agent Platform Memory Bank 資源所需的權限。如要查看確切所需的
  權限，請展開**必要權限**一節：


  #### 必要權限

  將 IAM Conditions 套用至 Agent Platform Memory Bank 資源需要下列權限：
  - 在專案層級設定條件式 IAM 存取：\`resourcemanager.projects.setIamPolicy\`


  您也可能透過
  [自訂角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles.md.txt)或
  其他[預先定義的角色](https://docs.cloud.google.com/iam/docs/roles-overview.md.txt#predefined)取得
  這些權限。
  如果您打算在整個機構中使用 IAM Conditions，您還需要[管理機構政策的權限](https://docs.cloud.google.com/resource-manager/docs/organization-policy/using-constraints#required-roles)。

## 為記憶建立條件式存取

對記憶的條件式存取，是透過在專案層級的
IAM 政策綁定中新增條件來授予。該條件使用
`api.getAttribute('aiplatform.googleapis.com/memoryScope', {})` 函式來
檢視記憶資源的範圍對應。您在建立或
產生記憶時定義範圍。

如需建立含條件的 IAM 政策的詳細指南，
請參閱[允許政策中的
條件](https://docs.cloud.google.com/iam/docs/conditions-overview#allow-conditions)。

如要將單一角色授予主體，請執行下列事項：
<br />


### 控制台

1. 在 Google Cloud 控制台中，前往 **IAM** 頁面。

   [前往 IAM](https://console.cloud.google.com/projectselector/iam-admin/iam?supportedpurview=project,folder,organizationId)
2. 選取您的專案。

3. 選取要授予角色的主體：

   - 如要將角色授予在
     資源上已有其他角色的主體，請找到包含該主體的列，點按該列中的 **Edit principal**，並
     點按 **Add another role**。

     如要將角色授予[服務
     代理程式](https://docs.cloud.google.com/iam/docs/service-account-types#service-agents)，請選取
     **Include Google-provided role grants** 核取方塊以查看其
     電子郵件地址。

     > [!NOTE]
     > **注意：** 在管理資源存取時，您無法編輯繼承的角色。如要編輯繼承的角色，請前往授予該角色的資源。

   - 如要將角色授予在
     資源上尚無任何現有角色的主體，請點按
     **Grant Access**，然後輸入
     [主體識別碼](https://docs.cloud.google.com/iam/docs/principal-identifiers.md.txt)
     ——例如
     `my-user@example.com` 或
     `//iam.googleapis.com/locations/global/workforcePools/example-pool/group/example-group@example.com`。

4. 從下拉式清單中選取要授予的角色。為了最佳安全性實務，
   請選擇只包含主體所需權限的角色。
   您可以選擇[專門的 Memory Bank
   IAM 角色](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/iam-conditions#memory-roles)之一。

5. 為角色新增條件，使用
   `aiplatform.googleapis.com/memoryScope` 做為 API 屬性。可能的條件陳述式請參閱
   [範例](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/iam-conditions.md.txt#examples)。

6. 點按 **Save**。主體即在該資源上獲得該角色。

<br />


### gcloud

1. 在 Google Cloud 控制台中，啟用 Cloud Shell。

   [啟用 Cloud Shell](https://console.cloud.google.com/?cloudshell=true)


   在 Google Cloud 控制台底部，
   [Cloud Shell](https://docs.cloud.google.com/shell/docs/how-cloud-shell-works.md.txt)
   工作階段會啟動並顯示指令列提示。Cloud Shell 是已
   預先安裝 Google Cloud CLI，
   且已為
   您目前的專案設定值的殼層環境。工作階段初始化可能需要幾秒鐘。
2.
   `add-iam-policy-binding`

   指令讓您能快速將角色授予主體。


   使用下列任何指令資料之前，
   請先進行下列替換：
   - `PROJECT_ID`：您的 Google Cloud 專案 ID。專案 ID
     為英數字元，例如 `my-project`。

   - `PRINCIPAL`：主體（或成員）的識別碼，
     通常採用下列形式：
     `PRINCIPAL_TYPE:ID`。
     例如 `user:my-user@example.com` 或
     `principalSet://iam.googleapis.com/locations/global/workforcePools/example-pool/group/example-group@example.com`。
     如需 `PRINCIPAL` 可用值的完整清單，請參閱[主體識別碼](https://docs.cloud.google.com/iam/docs/principal-identifiers.md.txt)。

     對於主體類型 `user`，識別碼中的網域名稱必須是
     Google Workspace 網域或 Cloud Identity 網域。如要瞭解如何設定
     Cloud Identity 網域，請參閱
     [Cloud Identity 總覽](https://docs.cloud.google.com/identity/docs/overview.md.txt)。
   -
     `ROLE_NAME`：您想
     撤銷的角色名稱。請使用下列格式之一：

     - 預先定義的角色：`roles/aiplatform.IDENTIFIER`
     - 專案層級自訂角色：`projects/PROJECT_ID/roles/IDENTIFIER`


     從下拉式清單中選取要授予的角色。為了最佳安全性實務，
     請選擇只包含主體所需權限的角色。
     您可以選擇
     [專門的 Memory Bank IAM 角色](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/iam-conditions.md.txt#memory-roles)之一。
   -
     `CONDITION`：為角色新增條件，使用
     `aiplatform.googleapis.com/memoryScope` 做為 API 屬性。
     可能的條件陳述式請參閱下方[範例](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/iam-conditions.md.txt#examples)。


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


   回應會包含更新後的 IAM 政策。

<br />


### Terraform


如要瞭解如何套用或移除 Terraform 設定，請參閱
[Terraform 基本指令](https://docs.cloud.google.com/docs/terraform/basic-commands.md.txt)。


如需詳細資訊，請參閱
[Terraform 供應商參考文件](https://registry.terraform.io/providers/hashicorp/google/latest/docs)。

如果您使用 Terraform 設定 IAM 政策，您可以在
[google_project_iam_member](https://registry.terraform.io/providers/hashicorp/google/latest/docs/resources/google_project_iam#google_project_iam_member)
資源中加入條件，以限制成員對記憶的存取。

```terraform
resource "google_project_iam_member" "example" {
  project    = "PROJECT_ID"
  role       = "ROLE"
  member     = "MEMBER"
  condition {
    title       = "Memory Access Condition"
    description = "IAM condition for Memory Bank"
    expression  = "CONDITION"
  }
}
```

請替換下列變數：

- `PROJECT_ID`：您的 Google Cloud 專案 ID。專案 ID 為英數字元，例如 `my-project`。
- `ROLE`：要授予的 IAM 角色，例如 `roles/aiplatform.memoryEditor`。
- `MEMBER`：要授予角色的主體，例如 `user:developerA@corp.com`。如需 `MEMBER` 可用值的完整清單，請參閱[主體識別碼](https://docs.cloud.google.com/iam/docs/principal-identifiers.md.txt)。
- `CONDITION`：使用 `aiplatform.googleapis.com/memoryScope` 做為 API 屬性的 IAM 條件陳述式。可能的條件陳述式請參閱[範例](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/iam-conditions.md.txt#examples)。

<br />

<br />

<br />

<br />

## 範圍層級權限的最佳實務

為 Memory Bank 建構條件時，請遵循下列最佳
實務：

1. **使用專門的 Memory Bank 角色**：
   Memory Bank IAM Conditions 應只用於適用於
   記憶與記憶修訂版本的角色。您可以使用 `aiplatform.googleapis.com/memoryViewer`、
   `aiplatform.googleapis.com/memoryEditor` 與
   `aiplatform.googleapis.com/memoryUser` 等專門角色，避免過度寬鬆的存取。
   如需詳細資訊，請參閱[專門的 Memory Bank IAM
   角色](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/iam-conditions#memory-roles)。

2. **使用正向條件**：我們建議在
   `aiplatform.googleapis.com/memoryScope` 上使用正向條件（例如
   檢查相等性或鍵值對是否存在），以獲得更高的準確性。由於
   不支援的類型與服務以空範圍表示，負向
   條件（例如檢查不相等）可能會不經意地符合大
   範圍的資源，導致過度寬鬆並允許非預期的
   權限授予。

3. **盡可能縮短條件**：我們建議在 IAM 條件運算式中使用最短且
   最簡單的邏輯，
   特別是當您打算使用大量條件時。
   IAM 允許政策有大小限制，簡化
   條件可以避免碰到這些 IAM 限制。如需詳細資訊，請參閱
   [限制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/iam-conditions.md.txt#limitations)。例如，您可以省略
   在運算式 `'user_id' in
   api.getAttribute('aiplatform.googleapis.com/memoryScope', {}) &&
   api.getAttribute('aiplatform.googleapis.com/memoryScope', {})['user_id'] ==
   'userA'` 中檢查鍵是否存在的部分，改用較短的陳述式
   `api.getAttribute('aiplatform.googleapis.com/memoryScope', {})['user_id'] ==
   'userA'`。如果缺少 `user_id` 鍵，較長的運算式
   會求值為 `false`，而較短的運算式會導致錯誤。
   由於 IAM 條件運算式中的錯誤會導致存取
   被拒絕，兩個運算式會產生相同的結果。

## 專門的 Memory Bank IAM 角色

使用 IAM Conditions 時，避免過度寬鬆的 IAM 政策至關重要。下表列出在為
Memory Bank API 授予條件式 IAM 角色時可以使用的專門角色：

| 角色名稱 | 說明 | 包含的權限 |
|---|---|---|
| `roles/aiplatform.memoryViewer` | 授予對記憶與記憶修訂版本的唯讀存取。 | - `aiplatform.googleapis.com/memories.get` - `aiplatform.googleapis.com/memories.list` - `aiplatform.googleapis.com/memories.retrieve` - `aiplatform.googleapis.com/memoryRevisions.list` - `aiplatform.googleapis.com/memoryRevisions.get` |
| `roles/aiplatform.memoryEditor` | 授予對記憶的寫入與產生存取，以及對記憶修訂版本的還原存取。 | - `aiplatform.googleapis.com/memories.create` - `aiplatform.googleapis.com/memories.update` - `aiplatform.googleapis.com/memories.delete` - `aiplatform.googleapis.com/memories.generate` - `aiplatform.googleapis.com/memoryRevisions.rollback` |
| `roles/aiplatform.memoryUser` | 授予對記憶與修訂版本的完整存取，包括檢視者與編輯者的所有權限。 | 包含 `memoryEditor` 與 `memoryViewer` 兩者的所有權限。 |

## 將 IAM Conditions 與 Memory Bank 搭配使用

本節涵蓋下列將 IAM Conditions 與
Memory Bank 搭配使用的範例：

1. [授予對範圍完全相符的記憶的讀取存取權。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/iam-conditions.md.txt#example-1)

2. [授予對範圍包含特定鍵值
   對的記憶的寫入存取權。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/iam-conditions#example-2)

3. [授予對範圍包含特定
   鍵的記憶的完整存取權。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/iam-conditions#example-3)

4. [授予對範圍包含特定
   前置字串的記憶的完整存取權。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/iam-conditions#example-4)

5. [授予對範圍中某鍵具有一組允許
   值的記憶的完整存取權。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/iam-conditions#example-5)

### 授予對範圍完全相符的記憶的讀取存取權

下列條件授予個人 `userA@gmail.com` 僅能查看
範圍恰好為 `{"userId": "userA"}` 的記憶的存取權。

這表示該成員有能力取得與擷取記憶，
以及列出與取得這些記憶的修訂版本，前提是範圍
恰好為 `{"userId": "userA"}`。該使用者無法存取範圍
如 `{'userId': 'userA', 'source': 'ADK'}` 的記憶。

```
{
  "members": ["user:userA@gmail.com"],
  "role": "roles/aiplatform.memoryViewer",
  "condition": {
    "title": "Memory Access Condition",
    "expression": "api.getAttribute('aiplatform.googleapis.com/memoryScope', {}) == {'userId': 'userA'}"
  }
}
```

### 授予對範圍包含特定鍵值對的記憶的寫入存取權

下列條件授予個人 `developerA@corp.com` 對任何包含鍵值對 `'userId': 'userA'` 的記憶的編輯存取權。

這表示該使用者有能力建立、更新、刪除與產生
記憶，以及建立與還原這些記憶的修訂版本，範圍如
`{'userId': 'userA'}` 與 `{'userId': 'userA', 'source': 'ADK'}`。

```
{
  "members": ["user:developerA@corp.com"],
  "role": "roles/aiplatform.memoryEditor",
  "condition": {
    "title": "Memory Access Condition",
    "expression": "api.getAttribute('aiplatform.googleapis.com/memoryScope', {})['userId'] == 'userA'"
  }
}
```

### 授予對範圍包含特定鍵的記憶的完整存取權

下列條件授予群組 `group:engineering@corp.com` 對具有鍵 `'admin_override'` 或
`'public_access_flag'` 的記憶的使用者
（檢視者與編輯者）存取權。

這表示該群組的成員對範圍如 `{'admin_override': 'true'}`、`{'admin_override': 'true',
'public_access_flag': 'false'}` 與 `{'userId': 'userA', 'public_access_flag':
'false'}` 的記憶具有完整的讀取與寫入存取權。

```
{
  "members": ["group:engineering@corp.com"],
  "role": "roles/aiplatform.memoryUser",
  "condition": {
    "title": "Memory Access Condition",
    "expression": "('admin_override' in api.getAttribute('aiplatform.googleapis.com/memoryScope', {})) || ('public_access_flag' in api.getAttribute('aiplatform.googleapis.com/memoryScope', {}))"
  }
}
```

### 授予對範圍包含特定前置字串的記憶的完整存取權

下列條件授予群組 `group:engineering@corp.com` 對具有鍵 `'userId'` 且值
以 `'user'` 開頭的記憶的使用者
（檢視者與編輯者）存取權。您可以使用 `'startsWith'` 檢查前置字串，使用
`'endsWith'` 檢查後置字串。

這表示該群組的成員對範圍如 `{'userId': 'userA'}`、`{'userId': 'userB', 'public_access_flag':
'false'}` 的記憶具有完整的讀取與寫入存取權。

```
{
  "members": ["group:engineering@corp.com"],
  "role": "roles/aiplatform.memoryUser",
  "condition": {
    "title": "Memory Access Condition",
    "expression": "api.getAttribute('aiplatform.googleapis.com/memoryScope', {})['userId'].startsWith('user')"
  }
}
```

### 授予對範圍中某鍵具有一組允許值的記憶的完整存取權

下列條件授予群組 `group:engineering@corp.com` 對具有鍵 `'userId'` 且值
為 `'userA'` 或 `'userB'` 其中之一的記憶的使用者
（檢視者與編輯者）存取權。

這表示該群組的成員對範圍如 `{'userId': 'userA'}`、`{'userId': 'userB', 'public_access_flag':
'false'}` 的記憶具有完整的讀取與寫入存取權。

```
{
  "members": ["group:engineering@corp.com"],
  "role": "roles/aiplatform.memoryUser",
  "condition": {
    "title": "Memory Access Condition",
    "expression": "api.getAttribute('aiplatform.googleapis.com/memoryScope', {})['userId'] in ['userA', 'userB']"
  }
}
```

## 限制

- **主體上限**：IAM 政策最多可有 1500 個不重複的
  主體。這個上限可以透過使用 Google 群組來管理。詳情請參閱
  [所有
  主體的上限](https://docs.cloud.google.com/iam/docs/allow-policies#principal-limits)。

- **API 支援**：IAM 條件不支援對多個範圍運作的方法，例如
  [`ListMemories`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/fetch-memories.md.txt#list-memories)
  與
  [`PurgeMemories`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/api-quickstart.md.txt#purge-memories)。
  如要授予這些權限，您必須授予主體無條件的
  角色，例如 `aiplatform.googleapis.com/memoryViewer`、
  `aiplatform.googleapis.com/memoryUser`，或相關的無條件
  Gemini Enterprise Agent Platform 角色。
