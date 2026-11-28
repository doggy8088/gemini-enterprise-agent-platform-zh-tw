---
title: "快速入門"
original_title: "Quickstart"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-garden/quickstart"
lastmod: "2026-11-20T00:24:58+00:00"
---

Model Garden 提供多種選項，讓您快速查看及測試模型功能。對於支援的模型，您可以試用示範 playground，或啟動名為 Model Garden Spaces 的示範應用程式，並與他人共用，以展示模型的功能。

<br />

Playground 由預先部署的 Gemini Enterprise Agent Platform [線上預測端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions)提供支援，不會產生費用。當您開啟支援模型的模型卡時，可以使用 **Try out** 面板，透過傳送文字提示詞快速測試模型的功能。您也可以設定一些最常用的參數，例如 temperature 與輸出 token 數量。Playground 僅限文字輸入與輸出。

啟動 Spaces 後，您會得到一個可直接使用的網頁應用程式，所需的人工操作遠少於部署模型並建置使用模型端點的應用程式。Model Garden 會在 Gemini Enterprise Agent Platform 中部署您選取的模型，並將範例應用程式部署到使用該已部署模型端點的 Cloud Run 執行個體上。應用程式也可以使用現有端點或 MaaS 端點。

## 事前準備

本教學課程需要您設定 Google Cloud 專案並啟用 Agent Platform API。

1. 如果您想試用 Model Garden Spaces，請[確認 Compute Engine 預設服務帳戶具備啟動 Spaces 所需的權限](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-garden/quickstart#service-account-roles)。

<br />

### 必要角色

如要在 Model Garden 中測試模型功能，請確保您與 [Compute Engine 預設服務帳戶](https://docs.cloud.google.com/compute/docs/access/service-accounts#default_service_account)都具備必要的 IAM 角色。

#### 使用者所需的角色


如要取得在 Model Garden 中測試模型功能所需的權限，請要求您的管理員在您的 Google Cloud 專案上授予您下列 IAM 角色：

- [Service Usage Admin](https://docs.cloud.google.com/iam/docs/roles-permissions/serviceusage.md.txt#serviceusage.serviceUsageAdmin) (`roles/serviceusage.serviceUsageAdmin`)
- [Artifact Registry Administrator](https://docs.cloud.google.com/iam/docs/roles-permissions/artifactregistry.md.txt#artifactregistry.admin) (`roles/artifactregistry.admin`)
- [Cloud Run Admin](https://docs.cloud.google.com/iam/docs/roles-permissions/run.md.txt#run.admin) (`roles/run.admin`)
- [Storage Admin](https://docs.cloud.google.com/iam/docs/roles-permissions/storage.md.txt#storage.admin) (`roles/storage.admin`)
- [Agent Platform User](https://docs.cloud.google.com/iam/docs/roles-permissions/aiplatform.md.txt#aiplatform.user) (`roles/aiplatform.user`)


如要進一步瞭解如何授予角色，請參閱[管理專案、資料夾與組織的存取權](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access.md.txt)。


您也可能可以透過[自訂角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles)或其他[預先定義的角色](https://docs.cloud.google.com/iam/docs/roles-overview#predefined)取得所需權限。

#### Compute Engine 預設服務帳戶所需的角色

[Compute Engine 預設服務帳戶](https://docs.cloud.google.com/compute/docs/access/service-accounts#default_service_account)用於啟動 Spaces。


如要確保 Compute Engine 預設服務帳戶具備啟動 Spaces 所需的權限，請要求您的管理員在您的 Google Cloud 專案上，將下列 IAM 角色授予 Compute Engine 預設服務帳戶：

**Important:** 您必須將這些角色授予 Compute Engine 預設服務帳戶，*而非*您的使用者帳戶。若未將角色授予正確的主體，可能會導致權限錯誤。

- [Vertex AI Service Agent](https://docs.cloud.google.com/iam/docs/roles-permissions/aiplatform.md.txt#aiplatform.serviceAgent) (`roles/aiplatform.serviceAgent`)
- [Cloud Build Service Account](https://docs.cloud.google.com/iam/docs/roles-permissions/cloudbuild.md.txt#cloudbuild.builds.builder) (`roles/cloudbuild.builds.builder`)


如要進一步瞭解如何授予角色，請參閱[管理專案、資料夾與組織的存取權](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access.md.txt)。


您的管理員也可能可以透過[自訂角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles)或其他[預先定義的角色](https://docs.cloud.google.com/iam/docs/roles-overview#predefined)，為 Compute Engine 預設服務帳戶提供所需權限。

## 試用 Playground

1. 在 Google Cloud 控制台中，前往支援模型的模型卡，例如 **Gemma 2** 模型卡。

   [前往 Gemma 2](https://console.cloud.google.com/agent-platform/publishers/google/model-garden/gemma2)
2. 如果系統提示，請檢閱並接受模型授權協議，以存取模型卡與測試功能。

3. 在 **Try out** 面板中，設定提示詞與測試參數：

   1. 在 **Region** 中，接受預設值或選擇您的區域。

   2. 在 **Endpoint** 中，選取 **Demo playground**。

   3. 在 **Prompt** 方塊中，輸入 `Why is the sky blue?`。

   4. 展開 **Advanced options** 區段並查看預設參數。

   ![The try out panel for Gemma 2b-it](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/model-garden/images/try-out-gemma.png)
4. 按一下 **Submit**。輸出會出現在 **Submit** 按鈕下方。

## 試用 Spaces

> [!NOTE]
> **Note:** Spaces 僅適用於不受組織管轄的專案。如要瞭解如何建立沒有組織的專案，請參閱[建立專案](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects#creating_a_project)。

如要啟動模型，請開啟支援模型的模型卡，並在 **Try out Spaces** 面板中按一下要啟動的 Space。部署所使用的機器以及代管應用程式的 Cloud Run 執行個體都會產生費用。

您可以搭配 Gemini、Gemma、Llama 與 Stable Diffusion 等模型啟動 Spaces。

### 啟動 Spaces

啟動 Spaces，從範例 Gradio 應用程式測試及實驗模型。

1. 在 Google Cloud 控制台中，前往 Model Garden 查看模型的模型卡。

   [前往 Model Garden](https://console.cloud.google.com/agent-platform/model-garden)
2. 選取要使用的模型。支援的模型會有 **Try out Spaces** 面板，例如 **Gemma 3** 模型卡。

   [前往 Gemma 3](https://console.cloud.google.com/agent-platform/publishers/google/model-garden/gemma3)
3. 按一下 rocket_launch **Run** 以啟動 Space。

   1. 您可以選擇 **Require authentication**（透過 [Identity Aware Proxy](https://docs.cloud.google.com/iap/docs/enabling-cloud-run)）或 **Allow public access**。如需更多資訊，請參閱[為首次部署啟用 API 並授予權限](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agent-studio/deploy-vais-prompt#enable_apis_for_the_first_deployment_and_grant_permissions)。

   > [!IMPORTANT]
   > **Important:** 使用應用程式時，請勿在提示詞中包含敏感或可識別個人身分的資訊。

   1. 按一下 **Create new service** 開始部署。您可以從模型卡監控部署狀態。
4. Spaces 狀態變更為 **Ready** 後，按一下它以查看部署的詳細資訊。

   為提供基本保護，網頁應用程式需要一組密鑰，提交提示詞時必須將其附加到 URL。該密鑰會在 **Secret key** 欄位中提供。
   1. 按一下 **Open** 開始使用應用程式。您可以在應用程式內將提示詞傳送給模型並查看其回應。

   您可以共用 URL，讓其他人也能試用應用程式。
   1. 如要關閉應用程式的存取權，請在 **Access control** 欄位中按一下 **Edit**。

   在 Cloud Run 應用程式的 **Security** 分頁中，選取 **Require authentication**，然後按一下 **Save**。應用程式將無法再透過該 URL 存取。造訪該 URL 會出現 403 錯誤（禁止存取）。

## 清理

如要避免本頁所用資源對您的 Google Cloud 帳戶產生費用，請按照下列步驟操作。

### 刪除 Spaces

如要清理 Spaces，您必須同時刪除模型的資源與 Cloud Run 上範例應用程式的資源。

#### 刪除模型資源

在 Gradio 應用程式內，您可以刪除模型端點，以清理 Gemini Enterprise Agent Platform 資源。接著，您需要刪除 Cloud Run 服務，以停止並刪除 Gradio 應用程式。

如要手動刪除 Gemini Enterprise Agent Platform 資源，請參閱[取消部署模型並刪除資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-garden/use-models#undeploy)。

#### 刪除 Cloud Run 服務

刪除與服務相關的資源，包括服務的所有修訂版本。刪除服務不包括 Artifact Registry 中的容器映像等項目。如需更多資訊，請參閱 Cloud Run 文件中的[管理服務](https://docs.cloud.google.com/run/docs/managing/services.md.txt)。

1. 在 Google Cloud 控制台中，查看 Cloud Run 服務清單：

   [前往 Cloud Run](https://console.cloud.google.com/run)
2. 找到要刪除的服務，然後選取它。

3. 按一下 delete **Delete**。這會刪除服務的所有修訂版本。

### 刪除專案


消除計費最簡單的方法，就是刪除您為本教學課程建立的專案。

如要刪除專案：

> [!CAUTION]
> **Caution**：刪除專案會產生下列影響：
>
> - **專案中的所有內容都會被刪除。** 如果您將現有專案用於本文中的工作，刪除專案時也會刪除您在該專案中完成的其他任何工作。
> - **自訂專案 ID 會遺失。** 建立此專案時，您可能建立了日後想使用的自訂專案 ID。如要保留使用該專案 ID 的 URL（例如 `appspot.com` URL），請刪除專案內的選定資源，而不要刪除整個專案。
>
>
> 如果您打算探索多種架構、教學課程或快速入門，重複使用專案可協助您避免超出專案配額上限。

1. 在 Google Cloud 控制台中，前往 **Manage resources** 頁面。

   [前往 Manage resources](https://console.cloud.google.com/iam-admin/projects)
2. 在專案清單中，選取要刪除的專案，然後按一下 **Delete**。
3. 在對話框中輸入專案 ID，然後按一下 **Shut down** 以刪除專案。

<br />

<br />

## 後續步驟

請參閱 [Model Garden 總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-garden/explore-models.md.txt)。
