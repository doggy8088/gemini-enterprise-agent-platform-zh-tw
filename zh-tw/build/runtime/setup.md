---
title: "設定"
original_title: "Setup"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/setup"
lastmod: "2026-12-04T00:47:48+00:00"
---

在使用 Agent Runtime 之前，你需要先確認環境已設定完成。你需要一個已啟用計費功能的 Google Cloud 專案、具備所需權限、設定好 Cloud Storage bucket，並安裝 Agent Platform SDK for Python。請透過下列主題，確認已準備好開始使用 Agent Runtime。

如需可簡化 Agent Runtime 環境設定與部署的 Terraform 參考範例，可以參考 [agent-starter-pack](https://github.com/GoogleCloudPlatform/agent-starter-pack?tab=readme-ov-file#-agent-starter-pack)。

## 使用 Google Cloud 進行設定

你可以為 Agent Runtime 進行 Google Cloud 設定，方法是建立一個 Google Cloud 專案。

### Google Cloud 專案

每個專案都有兩種識別方式：專案編號或專案 ID。`PROJECT_NUMBER` 會在你建立專案時自動產生，而 `PROJECT_ID` 則由你（或建立專案的人）建立。如要設定專案：


<br />

> [!NOTE]
> **注意：** 如要啟用 API，你需要 `serviceusage.services.enable` 權限。如果你沒有這項權限，請要求管理員授予你 Service Usage Admin（`roles/serviceusage.serviceUsageAdmin`）角色。

## 取得所需角色


如要取得使用 Agent Runtime 所需的權限，

請要求管理員在你的專案上授予你
[Agent Platform User](https://docs.cloud.google.com/iam/docs/roles-permissions/aiplatform.md.txt#aiplatform.user)（`roles/aiplatform.user`）IAM 角色。


如需授予角色的詳細資訊，請參閱[管理專案、資料夾與機構的存取權](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access.md.txt)。


你也可能透過[自訂
角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles)或其他[預先定義
角色](https://docs.cloud.google.com/iam/docs/roles-overview#predefined)取得所需權限。

## 為你的代理程式設定身分與權限

設定身分與權限時，你有下列選項：

- [代理程式身分（建議）](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/agent-identity.md.txt)
  使用 Identity Access Management (IAM) 代理程式身分，在 Agent Runtime 上使用代理程式時提供安全性與存取管理功能。代理程式身分與每個個別代理程式綁定。根據預設，代理程式擁有
  *Vertex AI Agent Engine - Agent Default Access Role*
  （`roles/aiplatform.agentDefaultAccess`），其中僅包含基本的全專案記錄與模型呼叫權限；以及
  *Vertex AI Agent Engine - Agent Context Editor Role*
  （`roles/aiplatform.agentContextEditor`），將代理程式限制為只能存取自己的工作階段、記憶與沙箱。


  注意：此角色可存取的部分功能可能處於
  [Preview](https://cloud.google.com/products/#product-launch-stages) 階段
- [服務帳戶](https://docs.cloud.google.com/iam/docs/service-account-overview.md.txt)：服務帳戶
  會在你部署到 Agent Runtime 的各個代理程式之間共用。
  服務帳戶有兩種選項：

  - **預設服務代理程式：** 根據預設，代理程式會使用 *AI Platform Reasoning
    Engine Service Agent*。這個由 Google 管理的服務帳戶擁有 *Vertex AI Reasoning Engine Service Agent* 角色（`roles/aiplatform.reasoningEngineServiceAgent`），其中包含已部署代理程式所需的預設權限。
  - **自訂服務帳戶：** 你可以為代理程式指定自己的服務帳戶使用。這讓你能更精細地控制授予代理程式的權限。

### 代理程式身分

如要在部署代理程式之前先設定 IAM 政策，你可以建立一個代理程式身分，而不部署你的代理程式程式碼。做法是建立一個只包含 `identity_type` 欄位的 Agent Platform 執行個體：

```python
remote_app = client.agent_engines.create(
      config={
          "identity_type": types.IdentityType.AGENT_IDENTITY,
      },
)
```

使用代理程式身分建立 Agent Platform 執行個體後，你可以進行下列操作：

1. 依你的用途需求，授予代理程式身分額外的角色。

2. 使用
   [`agent_engine.update(...)`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/manage-deployed-agents.md.txt#update) 加入代理程式程式碼。

### 預設服務代理程式

系統會根據預設使用 *AI Platform Reasoning Engine Service Agent*。你可以在
[IAM 文件](https://docs.cloud.google.com/iam/docs/roles-permissions/aiplatform.md.txt#aiplatform.reasoningEngineServiceAgent)中查看預設權限的完整清單。

> [!CAUTION]
> **警告：**預設的 *AI Platform Reasoning Engine Service Agent* 由專案中所有未設定代理程式身分或自訂服務帳戶的代理程式共用。授予它的任何權限或密鑰，任何有權在專案中部署或更新代理程式的主體都能存取（即使未使用 `secret_env`，也可直接從代理程式程式碼呼叫 API）。對於 Secret Manager 密鑰等敏感資源，請改用獨立的[代理程式身分](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/agent-identity.md.txt)（將 `aiplatform.reasoningEngines.update` 存取權限限制為該代理程式）或專用的[自訂服務帳戶](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/setup.md.txt#custom-service-account)。

如果你的代理程式需要超出預設集合的非敏感權限，你可以授予這個服務代理程式額外的角色：

1. 前往 **IAM** 頁面，勾選「包含 Google 提供的角色授予」核取方塊。

   [前往 IAM](https://console.cloud.google.com/iam-admin/iam)
2. 找到與
   `service-PROJECT_NUMBER@gcp-sa-aiplatform-re.iam.gserviceaccount.com` 相符的主體。

3. 按一下編輯按鈕，再按一下儲存按鈕，將所需角色加入該主體。

### 手動產生預設服務代理程式

雖然 Reasoning Engine Service Agent 會在 Agent Runtime 部署期間自動佈建，但在某些情況下，你可能需要事先手動產生它。當你需要授予服務代理程式特定角色，以確保部署程序具備必要權限、避免潛在的部署失敗時，這一點尤其重要。

手動產生 Reasoning Engine Service Agent 的步驟如下：

1. 使用 Google Cloud CLI 產生 Reasoning Engine Service Agent。

   ```bash
   gcloud beta services identity create --service=aiplatform.googleapis.com --project=PROJECT-ID-OR-PROJECT-NUMBER
   ```

   > [!NOTE]
   > **注意：** Google Cloud CLI 指令的回應可能只會顯示 Vertex AI Service Agent。不過，Reasoning Engine Service Agent 也會一併建立。

2. 前往 **IAM** 頁面，按一下**授予存取權**。

   [前往 IAM](https://console.cloud.google.com/iam-admin/iam)
3. 在**新增主體**一節的**新增主體**欄位中，輸入
   `service-PROJECT_NUMBER@gcp-sa-aiplatform-re.iam.gserviceaccount.com`。

4. 在**指派角色**一節中，尋找並選取你需要的角色。

5. 按一下**儲存**按鈕。

### 自訂服務帳戶

如要使用你自己的服務帳戶，你需要授予它執行代理程式所需的權限。你的自訂服務帳戶很可能需要
*Agent Platform User* 角色（`roles/aiplatform.user`）。

1. 如果你還沒有服務帳戶，請先建立一個。請參閱
   [建立服務帳戶](https://docs.cloud.google.com/iam/docs/service-accounts-create.md.txt)。

2. 授予服務帳戶
   [Agent Platform User](https://docs.cloud.google.com/iam/docs/roles-permissions/aiplatform.md.txt#aiplatform.user)
   （`roles/aiplatform.user`）角色。

3. 將你的代理程式程式碼所需的其他任何角色授予服務帳戶。

4. 如要使用這個服務帳戶部署你的代理程式，請在此自訂服務帳戶上授予你自己 *Service
   Account User* 角色（`roles/iam.serviceAccountUser`）。

5. 部署代理程式時，指定你的自訂服務帳戶的電子郵件地址。詳情請參閱[設定自訂服務帳戶](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent.md.txt#service-account)。

### 跨專案自訂服務帳戶

如果你的自訂服務帳戶來自不同的專案，你需要在服務帳戶所在的專案，以及你部署代理程式的專案中進行額外設定。

1. **停用跨專案服務帳戶使用機構政策：** 在
   服務帳戶所在的專案中，確認
   `iam.disableCrossProjectServiceAccountUsage` 機構政策**未**被強制執行。詳情請參閱
   [停用跨專案服務帳戶使用強制執行](https://docs.cloud.google.com/resource-manager/docs/organization-policy/restricting-service-accounts#disable_cross-project_service_account_usage_enforcement)。

2. **授予 Agent Platform Service Agent 權限：** 在服務帳戶所在的專案中，將 *Service Account Token Creator*
   （`roles/iam.serviceAccountTokenCreator`）角色授予你計畫部署代理程式之專案的 Agent Platform Service Agent
   （`service-RESOURCE_PROJECT_NUMBER@gcp-sa-aiplatform.iam.gserviceaccount.com`）。

3. **授予自訂服務帳戶權限：** 在你計畫部署代理程式的專案中，將所需角色授予自訂服務帳戶。這通常包括 *Agent Platform User* 角色
   （`roles/aiplatform.user`），以及你的代理程式程式碼所需的其他任何角色。

## （選用）建立 Cloud Storage bucket

是否需要 Cloud Storage bucket，取決於 Agent Platform SDK for Python 在部署前是否需要一個地方來暫存你的代理程式程式碼：

- **從原始檔案部署**：代理程式以檔案形式存在。Agent Platform SDK for Python 可以直接將這些檔案打包並上傳到部署服務，因此不需要 Cloud Storage 暫存 bucket。

- **從代理程式物件部署**：代理程式存在於記憶體中。Agent Platform SDK for Python 會將這個物件打包並上傳到 Cloud Storage bucket，該 bucket 會作為部署服務的暫存區。

### 從原始檔案部署

如果你[從原始檔案](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent.md.txt#create-agent-platform-instance)部署代理程式，就不需要 Cloud Storage bucket。

### 從物件部署

當你[從代理程式物件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent.md.txt)部署時，Agent Runtime 會在部署程序中，將已部署代理程式的構件暫存於 Cloud Storage bucket。請確認已驗證使用 Gemini Enterprise Agent Platform 的主體（你本人或服務帳戶）對這個 bucket 擁有 `Storage Admin` 存取權。這是必要的，因為 Agent Platform SDK for Python 會將你的程式碼寫入這個 bucket。

如果你已經設定好 bucket，可以略過這個步驟。否則，你可以按照建立 bucket 的標準說明操作。

> [!NOTE]
> **注意：** 我們強烈建議你在部署代理程式到 Agent Runtime 的同一個專案中建立 Cloud Storage bucket。如果你使用不同專案中的 bucket，你必須手動授予 Agent Platform Service Agent（`service-PROJECT_NUMBER@gcp-sa-aiplatform.iam.gserviceaccount.com`）對你的 Cloud Storage bucket 的讀取權限。

請要求管理員在你的專案上授予你 [Storage Admin](https://docs.cloud.google.com/iam/docs/roles-permissions/storage.md.txt#storage.admin)（`roles/storage.admin`）IAM 角色。


### Google Cloud 主控台

1. 在 Google Cloud 主控台中，前往 Cloud Storage 的 **Buckets** 頁面。

   [前往 Buckets](https://console.cloud.google.com/storage/browser)
2. 按一下**建立**。
3. 在**建立 bucket** 頁面上，輸入你的 bucket 資訊。如要前往下一個步驟，請按一下**繼續**。
   1. 在**開始使用**一節中，執行下列操作：
      - 輸入一個符合 [bucket 命名規定](https://docs.cloud.google.com/storage/docs/bucket-naming#requirements)的全域不重複名稱。
      - 如要加入 [bucket 標籤](https://docs.cloud.google.com/storage/docs/tags-and-labels.md.txt#bucket-labels)，請展開**標籤**一節（），按一下**新增標籤**，並為你的標籤指定 `key` 與 `value`。
   2. 在**選擇資料的儲存位置**一節中，執行下列操作：
      1. 選取一個[位置類型](https://docs.cloud.google.com/storage/docs/locations.md.txt)。
      2. 從 **[Location type](https://docs.cloud.google.com/storage/docs/locations.md.txt#available-locations)** 下拉式選單中，選擇 bucket 資料永久儲存的位置。
         - 如果你選取 [dual-region](https://docs.cloud.google.com/storage/docs/locations.md.txt#location-dr) 位置類型，你也可以使用相關核取方塊，選擇啟用 [turbo replication](https://docs.cloud.google.com/storage/docs/availability-durability.md.txt#turbo-replication)。
      3. 如要設定 [cross-bucket replication](https://docs.cloud.google.com/storage/docs/availability-durability.md.txt#cross-bucket-replication)，請選取 **Add cross-bucket replication via Storage Transfer Service**，並按照下列步驟操作：

         #### 設定 cross-bucket replication

         1. 在 **Bucket** 選單中，選取一個 bucket。
         2. 在**複寫設定**一節中，
            按一下**設定**，為複寫工作設定相關設定。

            **設定 cross-bucket replication** 窗格隨即出現。
            - 如要依物件名稱前綴篩選要複寫的物件，請輸入你想要納入或排除物件的前綴，然後按一下**新增前綴**。
            - 如要為複寫的物件設定儲存空間級別，請從**儲存空間級別**選單中選取一個儲存空間級別。如果你略過這個步驟，複寫的物件將根據預設使用目的地 bucket 的儲存空間級別。
            - 按一下**完成**。
   3. 在**選擇資料的儲存方式**一節中，執行下列操作：
      1. 為 bucket 選取一個[預設儲存空間級別](https://docs.cloud.google.com/storage/docs/storage-classes.md.txt)，或選取 [Autoclass](https://docs.cloud.google.com/storage/docs/autoclass.md.txt) 以自動管理 bucket 資料的儲存空間級別。
      2. 如要啟用[階層命名空間](https://docs.cloud.google.com/storage/docs/hns-overview.md.txt)，請在**為資料密集型工作負載最佳化儲存空間**一節中，選取**在此 bucket 上啟用階層命名空間**。**注意：** 你無法在現有的 bucket 中啟用階層命名空間。
   4. 在**選擇如何控管物件存取**一節中，選取你的 bucket 是否強制執行[防止公開存取](https://docs.cloud.google.com/storage/docs/public-access-prevention.md.txt)，並為 bucket 的物件選取一個[存取控管方法](https://docs.cloud.google.com/storage/docs/access-control.md.txt)。**注意：** 如果**防止公開存取**設定是由[機構政策](https://docs.cloud.google.com/storage/docs/org-policy-constraints.md.txt#public-access-prevention)強制執行，你就無法變更這項設定。
   5. 在**選擇如何保護物件資料**一節中，執行下列操作：
      - 在**資料保護**下方，選取你想要為 bucket 設定的任何選項。
        - 如要啟用[虛刪除](https://docs.cloud.google.com/storage/docs/soft-delete.md.txt)，請按一下 **Soft delete policy (For data recovery)** 核取方塊，並指定刪除後要保留物件的天數。
        - 如要設定[物件版本管理](https://docs.cloud.google.com/storage/docs/object-versioning.md.txt)，請按一下 **Object versioning (For version control)** 核取方塊，並指定每個物件的版本數上限，以及非目前版本到期前的天數。
        - 如要在物件與 bucket 上啟用保留政策，請按一下 **Retention (For compliance)** 核取方塊，然後執行下列操作：
          - 如要啟用 [Object Retention Lock](https://docs.cloud.google.com/storage/docs/object-lock.md.txt)，請按一下**啟用物件保留**核取方塊。
          - 如要啟用 [Bucket Lock](https://docs.cloud.google.com/storage/docs/bucket-lock.md.txt)，請按一下**設定 bucket 保留政策**核取方塊，並為你的保留期限選擇時間單位與長度。
      - 如要選擇物件資料的加密方式，請展開**資料加密**一節（），並選取一種[**資料加密**方法](https://docs.cloud.google.com/storage/docs/encryption.md.txt)。
4. 按一下**建立**。

### 指令列

建立一個 Cloud Storage bucket，並依下列方式設定：
- 將 `STORAGE_CLASS` 換成你偏好的[儲存空間級別](https://docs.cloud.google.com/storage/docs/storage-classes.md.txt)。
- 將 `LOCATION` 換成你偏好的位置（`ASIA`、`EU` 或 `US`）
- 將 `BUCKET_NAME` 換成符合 [bucket 名稱
  規定](https://docs.cloud.google.com/storage/docs/buckets#naming)的 bucket 名稱。

```bash
gcloud storage buckets create gs://BUCKET_NAME --default-storage-class STORAGE_CLASS --location LOCATION
```

<br />

## 安裝並初始化 Agent Platform SDK for Python

本節假設你已經[設定好 Python 開發環境](https://docs.cloud.google.com/python/docs/setup.md.txt)，或正在使用 Colab（或任何其他已為你設定好環境的合適執行階段）。

### （選用）設定虛擬環境

我們也建議[設定虛擬環境](https://docs.cloud.google.com/python/docs/setup.md.txt#installing_and_using_virtualenv)，以隔離你的相依項目。

### 安裝

為了將你需要安裝的相依項目集合降到最低，我們已將相依項目區分如下：

- `agent_engines`：部署到 Agent Runtime 所需的套件集合。
- `adk`：相容的 Agent Development Kit (ADK) 套件集合。
- `langchain`：相容的 LangChain 與 LangGraph 套件集合。
- `ag2`：相容的 AG2 套件集合。
- `llama_index`：相容的 LlamaIndex 套件集合。

安裝 Agent Platform SDK for Python 時，你可以指定所需的相依項目（以逗號分隔）。如要全部安裝：

```bash
pip install google-cloud-aiplatform[agent_engines,adk,langchain,ag2,llama_index]>=1.112.0
```

如要在 Agent Platform 上使用 [Agent2Agent (A2A)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-an-a2a-agent.md.txt)，你還必須安裝 a2a-sdk 套件：

```bash
pip install google-adk[a2a]
```

### 驗證

### Colab

執行下列程式碼：

```python
from google.colab import auth

auth.authenticate_user(project_id="PROJECT_ID")
```

### Cloud Shell

無須任何操作。

### Local Shell

執行下列指令：

```bash
gcloud auth application-default login
```

### 匯入並初始化 SDK

執行下列程式碼，為 Agent Runtime 匯入並初始化 SDK：

### Google Cloud 專案

```python
import vertexai
from vertexai import agent_engines # For the prebuilt templates

client = vertexai.Client(  # For service interactions via client.agent_engines
    project="PROJECT_ID",
    location="LOCATION",
)
```

其中

- `PROJECT_ID` 是你[開發](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent.md.txt)與[部署](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent.md.txt)代理程式所屬的 Google Cloud [專案 ID](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/setup.md.txt#project)，以及
- `LOCATION` 是[支援的區域](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/agent-locations.md.txt)之一。

## （選用）自備容器 (BYOC)

> [!NOTE]
> 如要查看自備容器 (BYOC) 的範例，
> 請在下列任一環境中執行「Deploy your containerized agent on Agent Runtime」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)Open in Colab](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/agents/agent_engine/tutorial_deploy_your_containerised_agent.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)Open in Colab Enterprise](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fagents%2Fagent_engine%2Ftutorial_deploy_your_containerised_agent.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)Open
> in Agent Platform Workbench](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/generative-ai/main/agents/agent_engine/tutorial_deploy_your_containerised_agent.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)View on GitHub](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/agents/agent_engine/tutorial_deploy_your_containerised_agent.ipynb)

根據預設，Agent Runtime 會在部署程序中為你建置容器。如果你想要為[部署](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent.md.txt#from-container-image)建置自訂容器，請按照本節的說明操作。

如要使用自訂容器部署你的代理程式，請完成下列高階工作：

1. 建置你的容器映像檔並推送到 Artifact Registry。
2. [為你的代理程式設定身分與權限](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/setup#identity-and-permissions)。
3. 將 Artifact Registry Reader 角色授予 Agent Runtime 的[預設服務代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/setup#default-service-agent)。

> [!IMPORTANT]
> **重要：** 如果你計畫透過 Agent Gateway 路由 BYOC 代理程式的流量，你必須設定你的自訂容器映像檔，使其信任閘道的根憑證授權單位 (CA)。如需相關說明，請參閱[為 Agent Gateway 設定自訂容器 (BYOC) 代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/agent-gateway-runtime-deploy#configure-byoc)。

### 建置並推送你的容器映像檔

如要建置並推送你的容器映像檔，請按照[使用 Cloud Build 建置並推送 Docker 映像檔](https://docs.cloud.google.com/build/docs/build-push-docker-image)的說明操作。

### 為 Agent Runtime 設定身分與權限

Agent Runtime 需要[預設服務代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/setup.md.txt#default-service-agent)，才能從你的 Artifact Registry 儲存庫匯入容器。

服務代理程式會根據預設在你的專案中自動產生。如果它不存在，請按照[為你的代理程式設定身分與權限](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/setup#identity-and-permissions)建立並設定它。

### 授予 Artifact Registry Reader 角色

將 Artifact Registry Reader 角色（`roles/artifactregistry.reader`）
授予預設服務代理程式
（`service-PROJECT_NUMBER@gcp-sa-aiplatform-re.iam.gserviceaccount.com`）。

執行下列指令，將所需角色授予預設服務代理程式：

```bash
gcloud projects add-iam-policy-binding PROJECT_NUMBER \
  --member="serviceAccount:service-PROJECT_NUMBER@gcp-sa-aiplatform-re.iam.gserviceaccount.com" \
  --role="roles/artifactregistry.reader"
```

#### （選用）授予跨專案權限

如果你的容器映像檔儲存在與你部署代理程式不同的 Google Cloud 專案中的 Artifact Registry 儲存庫，就需要跨專案權限。

在這種情況下，請在你的 Artifact Registry 儲存庫專案中，將 Artifact Registry Reader 角色授予 Agent Platform
Service Agent（`service-PROJECT_NUMBER@gcp-sa-aiplatform.iam.gserviceaccount.com`）。

```bash
gcloud projects add-iam-policy-binding AR_REPO_PROJECT_NUMBER \
  --member="serviceAccount:service-PROJECT_NUMBER@gcp-sa-aiplatform.iam.gserviceaccount.com" \
  --role="roles/artifactregistry.reader"
```

## 後續步驟

總覽

### [建立代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-an-agent.md.txt)


瞭解如何使用 Agent Platform Runtime 建立代理程式。

疑難排解

### [排解代理程式建立問題](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/agent-creation.md.txt)


瞭解如何解決建立自訂代理程式時的常見錯誤。

資源

### [取得支援](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/agent-support.md.txt)


尋找 Google Agent Platform 的資源與支援。
