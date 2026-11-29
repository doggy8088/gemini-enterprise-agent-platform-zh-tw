---
title: "使用 Gemini CLI"
original_title: "Use the Gemini CLI"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/gemini-cli"
lastmod: "2026-11-20T00:24:58+00:00"
---

# 使用 Gemini CLI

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

本頁說明如何在 Gemini Enterprise Agent Platform Workbench 執行個體中使用 Gemini 命令列介面 (CLI)。

本文件適用於在 Agent Platform Workbench 中工作的資料分析師、資料科學家和
資料開發人員。本文件假設您具備在筆記本環境中撰寫程式碼的知識。

## 總覽

Gemini CLI 是一款開放原始碼 AI 代理程式，可讓您直接在終端機中使用
Gemini。如需更多資訊，請參閱 [geminicli.com](https://geminicli.com/)。

Gemini CLI 可在 Agent Platform Workbench 執行個體中使用。
您可以使用 Gemini CLI 執行下列操作：

- 建立新筆記本。
- 執行筆記本儲存格。
- 撰寫及編輯筆記本的程式碼與文字儲存格。
- 解釋程式碼與技術概念。
- 與 Agent Platform Workbench 執行個體的本機檔案系統互動，包括根據單一高階指示執行橫跨多個檔案的複雜檔案操作。
- 執行基本殼層指令。
- 執行指令以與其他 Google Cloud 服務互動，例如 Gemini Enterprise Agent Platform 與 BigQuery。

## 限制

在 Agent Platform Workbench 中使用 Gemini CLI 時，請考量下列限制：

- Gemini CLI 僅提供 CLI。圖形化聊天介面與進階編輯器內工具並未包含在內。

- 當您要求 Gemini CLI 修改筆記本時，Gemini CLI 會直接在執行個體磁碟上變更筆記本檔案。因此，您無法使用筆記本編輯器的 **復原** 按鈕或 <kbd>Control+Z</kbd>（macOS 上為 <kbd>Command+Z</kbd>）來復原 Gemini CLI 所做的編輯。不過，您可以使用自然語言指令要求 Gemini CLI 復原變更，例如 `Undo your last change`。

## 開始之前

> [!CAUTION]
> Gemini for Google Cloud 產品屬於早期階段技術，
> 可能產生看似合理但實際上不正確的輸出。建議您在使用 Gemini for Google Cloud 產品的所有輸出之前，先加以驗證。
> 如需更多資訊，請參閱
> [Gemini for Google Cloud 與負責任的 AI](https://docs.cloud.google.com/gemini/docs/discover/responsible-ai.md.txt)。

<br />

### 必要角色

如要在 Agent Platform Workbench 中使用 Gemini CLI，您必須授予
Agent Platform Workbench 執行個體的使用者與執行個體的服務帳戶相關權限。

> [!NOTE]
> **注意：** Gemini CLI 嚴格在您的 Agent Platform Workbench 執行個體環境的權限範圍內運作。如果您（或執行個體使用的服務帳戶）沒有存取特定資源的權限，Gemini CLI 也無法存取該資源。如果指令因權限問題而失敗，請要求管理員授予必要的權限。

#### 授予執行個體使用者權限


如要取得
在 Agent Platform Workbench 執行個體中使用 Gemini CLI 所需的權限，

請要求管理員在專案中授予您
[](https://docs.cloud.google.com/iam/docs/roles-permissions/aiplatform.md.txt#aiplatform.user)[Agent Platform User](https://docs.cloud.google.com/iam/docs/roles-permissions/aiplatform.md.txt#aiplatform.user) (`roles/aiplatform.user`) IAM 角色。


如需授予角色的更多資訊，請參閱 [管理專案、資料夾和機構的存取權](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access.md.txt)。


您或許也可以透過 [自訂
角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles)或其他 [預先定義的
角色](https://docs.cloud.google.com/iam/docs/roles-overview#predefined)取得
所需權限。

#### 授予執行個體服務帳戶權限


為確保您的 Agent Platform Workbench 執行個體的服務帳戶具備必要的權限，讓 Gemini CLI 能在 Agent Platform Workbench 執行個體中執行，

請要求管理員在專案中授予您的 Agent Platform Workbench 執行個體服務帳戶
[](https://docs.cloud.google.com/iam/docs/roles-permissions/aiplatform.md.txt#aiplatform.user)[Agent Platform User](https://docs.cloud.google.com/iam/docs/roles-permissions/aiplatform.md.txt#aiplatform.user) (`roles/aiplatform.user`) IAM 角色。


**重要事項：** 您必須將此角色授予 Agent Platform Workbench 執行個體的服務帳戶，*而非*授予您的使用者帳戶。將角色授予錯誤的主體可能會導致權限錯誤。如需授予角色的更多資訊，請參閱 [管理專案、資料夾和機構的存取權](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access.md.txt)。

<br />


此預先定義的角色包含
`aiplatform.endpoints.predict`
權限，
此權限是讓 Gemini CLI 能在 Agent Platform Workbench 執行個體中執行所必需的。


管理員或許也可以透過 [自訂角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles.md.txt)或
其他 [預先定義的角色](https://docs.cloud.google.com/iam/docs/roles-overview.md.txt#predefined)，授予您的 Agent Platform Workbench 執行個體服務帳戶此權限。

## 使用 Gemini CLI

1. 在 Google Cloud 控制台中，前往「**Instances**」頁面。


   [前往 Instances](https://console.cloud.google.com/agent-platform/workbench/instances)
2. 在 Agent Platform Workbench 執行個體名稱旁邊，按一下「**Open JupyterLab**」。

   您的 Agent Platform Workbench 執行個體將開啟 JupyterLab。
3. 在 JupyterLab 中，按一下「**File**」\>
   「**New launcher**」。

4. 在「**Launcher**」分頁的「**Other**」區段中，按一下「**Gemini CLI**」圖塊。

5. 如果這是您第一次開啟 Gemini CLI 終端機，請輸入 `Y` 以同意條款與條件。

   您的 Agent Platform Workbench 執行個體將安裝
   Gemini CLI。
6. 在 Gemini CLI 終端機中，輸入提示詞。

   例如，您可以輸入 `Create a new notebook named
   'test-notebook'`。如需可能有幫助的提示詞範例，請參閱 [範例提示詞](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/gemini-cli.md.txt#sample-prompts)。

## 範例提示詞

為協助您瞭解如何使用 Gemini CLI，請參閱下列提示詞範例：

- "Create a new notebook that trains a model to predict 'income bracket' from
  bigquery-public-data.ml_datasets.census_adult_income, using
  BigQuery and Python."

- "Summarize the notebook named 'test-file', and propose next steps for the
  project."

- "I want to get a quick overview of the notebooks in this directory.
  For every .ipynb file, show me the first 5 lines of the file."

- "Create a script using the contents of the 'test-file' notebook."

- "Show me how to access data from BigQuery tables
  from within Agent Platform Workbench."

- "Query the bigquery-public-data.ml_datasets.census_adult_income table
  to find the number of people with an income bracket of \> 50K."

- "Set my default Google Cloud project to my-project."

- "Create a Cloud Storage bucket, and upload all the CSV files
  from my current directory to it."

- "Create a Compute Engine instance with a Debian 11 image and an
  n1-standard-4 machine type."

- "Create a notebook file that runs through the code in the 'test-script'.
  Add text cells that explain the code."

## 控制 Gemini CLI 的存取權

您可以透過下列方法，控制 Agent Platform Workbench 中 Gemini CLI 的存取權：

- 管理員可以設定組織政策，在機構、資料夾或專案層級限制特定 Gemini 模型的使用。請參閱 [控制 Model Garden 模型的存取權](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/control-model-access)。
  Gemini CLI 仍會顯示在 JupyterLab 中，但 CLI 不會回應提示詞。

- 管理員可以不授予 `aiplatform.endpoints.predict` 權限，阻止某些身分使用 Gemini 端點進行推論。

## 使用 Gemini CLI 魔法指令

如要在筆記本檔案的儲存格中直接使用 Gemini CLI，請執行下列操作：

1. 確認 Gemini CLI 已啟用，且使用者或建立者已同意條款與條件。
2. 在新儲存格的第一行輸入 `%%geminicli_magic`。
3. 在同一個儲存格中，於下一行輸入您的提示詞。
4. 執行該儲存格。

Gemini CLI 會在下方新增一個儲存格，顯示其回應。

## 疑難排解

如果您在使用 Gemini CLI 搭配 Agent Platform Workbench 執行個體時遇到問題，請參閱 [Agent Platform Workbench 疑難排解](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/troubleshooting-workbench#gemini-cli)，尋求常見問題的協助。

## 後續步驟

- 進一步瞭解 [Gemini](https://docs.cloud.google.com/gemini/docs/overview.md.txt)。

- 如要瞭解在 Agent Platform Workbench 筆記本中查詢 BigQuery 資料的方法，請參閱 [在 JupyterLab 中查詢 BigQuery 資料](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/bigquery)。