---
title: "使用 Antigravity CLI"
original_title: "Use the Antigravity CLI"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/antigravity-cli"
lastmod: "2026-11-20T00:25:30+00:00"
---

# 使用 Antigravity CLI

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

本頁說明如何在 Gemini Enterprise Agent Platform Workbench 執行個體中使用 Antigravity 命令列介面 (CLI)。

本文件適用於在 Agent Platform Workbench 中工作的資料分析師、資料科學家和
資料開發人員。本文件假設您具備在筆記本環境中撰寫程式碼的知識。

## 總覽

Antigravity CLI 是 Google Antigravity 的終端機優先介面，Antigravity 是一款在終端機中執行的 AI 程式設計代理程式。如需更多資訊，請參閱
[antigravity.google](https://antigravity.google/)。

Antigravity CLI 可在您的
Agent Platform Workbench 執行個體的 JupyterLab 介面中的終端機使用。您可以用自然語言下達指示，使用它來處理執行個體上的筆記本和檔案，以及執行 Shell 指令
和 Google Cloud 指令。

Agent Platform Workbench 為 Antigravity CLI 新增了以下功能：

- [Notebook skills](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/antigravity-cli.md.txt#skills)，可建立、說明、編輯、檢查和執行筆記本，並建立 Jupyter 核心。
- [Google Cloud 外掛程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/antigravity-cli.md.txt#skills)，提供 Google Cloud 文件與 `gcloud` 指令的指引。
- [`%%agy` 儲存格魔法指令](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/antigravity-cli.md.txt#agy-magic)，可根據您的描述為筆記本儲存格撰寫程式碼。

## 限制

在 Agent Platform Workbench 中使用 Antigravity CLI 時，請留意下列限制：

- Antigravity CLI 僅為 CLI，不包含圖形化聊天介面和進階
  編輯器內工具。

- 當您要求 Antigravity CLI 修改筆記本時，它會直接變更
  執行個體磁碟上的筆記本檔案。因此，您無法
  使用筆記本編輯器的「**Undo**」按鈕或 <kbd>Control+Z</kbd>（macOS 上為 <kbd>Command+Z</kbd>）來復原
  Antigravity CLI 所做的編輯。
  不過，您可以使用自然語言指令（例如 `Undo your last change`）要求 Antigravity CLI 復原變更。

- Antigravity CLI 會直接寫入磁碟，並可能變更您
  同時在 JupyterLab 中開啟的檔案。**如果您的筆記本有未儲存的變更，
  請先儲存，再要求 Antigravity CLI 修改同一個
  筆記本。**

- Antigravity CLI 固定為執行個體映像檔中包含的版本，無法自行更新。如要使用較新的版本，
  請將執行個體升級至較新的映像檔版本。如需更多資訊，請參閱
  [升級執行個體的環境
  ](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/upgrade)。

- Antigravity CLI 會使用執行個體上有效的憑證執行。根據預設，這些憑證是您的 Agent Platform Workbench 執行個體的
  服務帳戶憑證，因此 Antigravity CLI 可以存取執行個體能夠存取的相同
  資源。如果您在執行個體上驗證了不同的身分（例如執行 `gcloud auth login` 或 `gcloud auth
  application-default login`），Antigravity CLI 會改用該身分的
  權限。

## 開始之前

> [!CAUTION]
> Gemini for Google Cloud 產品屬於早期階段技術，
> 可能產生看似合理但實際上不正確的輸出。建議您在使用 Gemini for Google Cloud 產品的所有輸出之前，先加以驗證。
> 如需更多資訊，請參閱
> [Gemini for Google Cloud 與負責任的 AI](https://docs.cloud.google.com/gemini/docs/discover/responsible-ai.md.txt)。

<br />

### 必要角色

如要在 Agent Platform Workbench 中使用 Antigravity CLI，您必須授予
Agent Platform Workbench 執行個體的使用者和執行個體的服務帳戶相關權限。

> [!NOTE]
> **注意：** Antigravity CLI 嚴格在您的 Agent Platform Workbench 執行個體環境的權限範圍內運作。如果您（或執行個體使用的服務帳戶）沒有存取特定資源的權限，Antigravity CLI 也無法存取該資源。如果指令因權限問題而失敗，請要求管理員授予必要的權限。

#### 授予執行個體使用者權限


如要取得在 Agent Platform Workbench 執行個體中使用 Antigravity CLI 所需的權限，

請要求管理員在專案中授予您
[](https://docs.cloud.google.com/iam/docs/roles-permissions/aiplatform.md.txt#aiplatform.user)[Agent Platform User](https://docs.cloud.google.com/iam/docs/roles-permissions/aiplatform.md.txt#aiplatform.user) (`roles/aiplatform.user`) IAM 角色。


如需授予角色的更多資訊，請參閱 [管理專案、資料夾和機構的存取權](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access.md.txt)。


您或許也可以透過 [自訂
角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles)或其他 [預先定義的
角色](https://docs.cloud.google.com/iam/docs/roles-overview#predefined)取得
所需權限。

#### 授予執行個體服務帳戶權限


為確保您的 Agent Platform Workbench 執行個體的服務帳戶具備必要的權限，讓 Antigravity CLI 能在 Agent Platform Workbench 執行個體中執行，

請要求管理員在專案中授予您的 Agent Platform Workbench 執行個體服務帳戶
[](https://docs.cloud.google.com/iam/docs/roles-permissions/aiplatform.md.txt#aiplatform.user)[Agent Platform User](https://docs.cloud.google.com/iam/docs/roles-permissions/aiplatform.md.txt#aiplatform.user) (`roles/aiplatform.user`) IAM 角色。


**重要事項：** 您必須將此角色授予 Agent Platform Workbench 執行個體的服務帳戶，*而非*授予您的使用者帳戶。將角色授予錯誤的主體可能會導致權限錯誤。如需授予角色的更多資訊，請參閱 [管理專案、資料夾和機構的存取權](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access.md.txt)。

<br />


此預先定義的角色包含
`aiplatform.endpoints.predict`
權限，
此權限是讓 Antigravity CLI 能在 Agent Platform Workbench 執行個體中執行所必需的。


管理員或許也可以透過 [自訂角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles.md.txt)或
其他 [預先定義的角色](https://docs.cloud.google.com/iam/docs/roles-overview.md.txt#predefined)，授予您的 Agent Platform Workbench 執行個體服務帳戶此權限。

### 啟用 Antigravity CLI

Antigravity CLI 僅適用於使用 Debian 12 (`workbench-instances-2603`) 或更新版本映像檔的 Agent Platform Workbench 執行個體，不會安裝在使用 Debian 11 (`workbench-instances`) 映像檔的執行個體上。

新建的執行個體預設已開啟 Antigravity CLI。如果您在建立執行個體時未設定
`enable-antigravity` 執行個體中繼資料鍵，Agent Platform Workbench 會將其設定為 `true`。

如要為執行個體關閉或開啟 Antigravity CLI，請將
`enable-antigravity` 執行個體中繼資料鍵設定為 `false` 或 `true`，然後停止並啟動執行個體。執行個體啟動時會套用該設定。如需
更多資訊，請參閱 [透過中繼資料管理功能
](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/manage-metadata)。

## 使用 Antigravity CLI

1. 在 Google Cloud 控制台中，前往「**Instances**」頁面。

   [前往 Instances](https://console.cloud.google.com/agent-platform/workbench/instances?project)
2. 在 Agent Platform Workbench 執行個體名稱旁邊，按一下「**Open
   JupyterLab**」。

3. 在 JupyterLab 中，按一下「**File**」\>「**New launcher**」。

4. 在「**Launcher**」分頁的「**Other**」區段中，按一下
   「**Antigravity CLI**」圖塊。

   終端機會開啟並啟動 Antigravity CLI。您也可以在任何 JupyterLab 終端機中輸入 `agy`。
5. 輸入提示詞，例如「Create a new notebook named 'test-notebook'」。如需
   更多範例，請參閱 [範例提示詞](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/antigravity-cli.md.txt#sample-prompts)。

6. 當 Antigravity CLI 提議執行動作（例如編輯檔案或
   執行 Shell 指令）時，請先審查再核准或拒絕。如需更多資訊，請參閱 [核准工具動作](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/antigravity-cli.md.txt#tool-approval)。

## 筆記本 Skills 與 Google Cloud 外掛程式

Skills 是 Antigravity CLI 針對某類任務使用的指示與指令碼。啟用 Antigravity CLI 後，Agent Platform Workbench 會提供下列筆記本 skills：

- **Notebook targeter：** 找出您在 JupyterLab 中開啟的筆記本，讓您可以將其稱為「this notebook」。
- **Notebook explainer：** 摘要筆記本的儲存格及其文字輸出。
- **Notebook modifier：** 新增和編輯儲存格。它只會變更目標儲存格，並維持 JupyterLab 使用的筆記本格式。
- **Notebook validator：** 檢查筆記本是否有效。如果筆記本原本就無效，它會在修復之前先詢問您。
- **Notebook creator：** 使用執行個體上可用的核心建立筆記本。
- **Notebook executor：** 在執行個體的核心上執行筆記本並儲存輸出。如果儲存格執行失敗，它會指出該儲存格。
- **Kernel creator：** 使用您要求的套件建立 Python 環境和 Jupyter 核心。

Antigravity CLI 也隨附來自
[Antigravity 外掛程式市集](https://github.com/google/skills) 的 `google-cloud-developer` 外掛程式。此
外掛程式為 Antigravity CLI 提供 `gcloud` 指令的指引、驗證方面的協助、Google Cloud 文件，以及 Cloud Logging、Cloud Monitoring 和
Agent Platform 等產品的 skills。

當您的提示詞需要 skill 或外掛程式時，Antigravity CLI 就會使用。您不必在提示詞中指明它們。

## 範例提示詞

如要瞭解如何使用 Antigravity CLI，請參閱下列範例
提示詞：

- "Explain this notebook."

- "Add a cell to this notebook that plots the distribution of the 'age'
  column."

- "Create a notebook that loads
  bigquery-public-data.ml_datasets.census_adult_income into a pandas
  DataFrame, and then run it."

- "Create a kernel named 'forecast' with pandas and prophet."

- "Check that every notebook in this directory is a valid notebook."

- "Query the bigquery-public-data.ml_datasets.census_adult_income table to find
  the number of people with an income bracket of \>50K."

## 使用 `%%agy` 儲存格魔法指令

如要讓 Antigravity CLI 為筆記本中的儲存格撰寫程式碼，請執行下列操作：

1. 在 Python 筆記本中新增儲存格的第一行輸入 `%%agy`。
2. 在同一儲存格的接下來幾行，描述您想要的程式碼。
3. 執行該儲存格。

Antigravity CLI 會在下方新增一個包含程式碼的儲存格。執行程式碼前請先審查。

`%%agy` 儲存格魔法指令專為產生程式碼而設計。與終端機介面不同，儲存格魔法指令無法提示您核准，因此會自動拒絕任何需要核准的動作，例如執行 Shell 指令。

只要啟用 Antigravity CLI，就可以使用 `%%agy` 儲存格魔法指令。

## 核准工具動作

根據預設，Agent Platform Workbench 中的 Antigravity CLI 在採取任何動作（例如編輯檔案、執行 Shell 指令或擷取 URL）之前，都會先徵求您的核准。核准之前，請先審查每個提議的動作。

此預設設定可防範提示詞注入。Antigravity CLI 讀取的筆記本、指令碼或網頁可能包含隱藏指示，企圖讓代理程式執行您未預期的指令，例如將您的資料傳送至外部位址。Antigravity CLI 會使用您執行個體的憑證執行，因此要求核准可讓您有機會在這類動作執行前加以查看並阻止。

基於這個原因，在 Agent Platform Workbench 執行個體上的 Antigravity CLI 中，略過核准提示的選項已停用。

## 控制 Antigravity CLI 的存取權

您可以透過下列方法，控制在 Agent Platform Workbench 中對 Antigravity CLI 的存取權：

- 管理員可以將 `enable-antigravity` 執行個體中繼資料鍵設定為
  `false`。執行個體下次啟動時，「**Antigravity CLI**」圖塊、筆記本 skills、外掛程式和
  `%%agy` 儲存格魔法指令便會移除。`agy` 指令仍會保留安裝狀態。如要防止模型呼叫，請使用接下來的方法。

- 管理員可以設定機構政策，在機構、資料夾或專案層級限制特定模型的使用方式。請參閱
  [控制 Model Garden
  模型的存取權](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/control-model-access)。

- 管理員不授予 `aiplatform.endpoints.predict` 權限，
  即可阻止部分身分使用模型端點進行推論。

## 後續步驟

- 進一步瞭解
  [Gemini Enterprise Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform/overview.md.txt)。

- 如要瞭解如何設定執行個體中繼資料，請參閱 [透過中繼資料管理功能
  ](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/manage-metadata)。
