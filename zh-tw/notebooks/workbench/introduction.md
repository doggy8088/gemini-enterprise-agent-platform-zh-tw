---
title: "Agent Platform Workbench 簡介"
original_title: "Introduction to Agent Platform Workbench"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/introduction"
lastmod: "2026-11-20T00:25:16+00:00"
---

Gemini Enterprise Agent Platform Workbench 執行個體是支援整個資料科學工作流程的 Jupyter 筆記本式開發環境。您可以從 Agent Platform Workbench 執行個體的 Jupyter 筆記本中，與 Gemini Enterprise Agent Platform 及其他 Google Cloud 服務互動。

Agent Platform Workbench 的整合功能可以讓您更輕鬆地存取資料、更快地處理資料、排定筆記本執行作業等等。

Agent Platform Workbench 執行個體已預先封裝 [JupyterLab](https://jupyterlab.readthedocs.io/en/stable/getting_started/overview.html)，並預先安裝了一套深度學習套件，支援 TensorFlow 和 PyTorch 框架。您可以設定僅使用 CPU 的執行個體，也可以設定支援 GPU 的執行個體。

Agent Platform Workbench 執行個體支援與 [GitHub](https://github.com/) 存放區同步的功能。

Agent Platform Workbench 執行個體會受到 Google Cloud 驗證與授權的保護。

## 存取資料

您可以不必離開 JupyterLab 使用者介面，直接存取您的資料。

在 Agent Platform Workbench 執行個體上的 JupyterLab 導覽選單中，您可以使用 Cloud Storage 整合功能，瀏覽您有權存取的資料和其他檔案。請參閱[在 JupyterLab 中存取 Cloud Storage 值區和檔案](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/cloud-storage)。

您也可以使用 BigQuery 整合功能，瀏覽您有權存取的資料表、撰寫查詢、預覽結果，並將資料載入筆記本。請參閱[在 JupyterLab 中查詢 BigQuery 資料表](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/bigquery)。

## 執行筆記本

使用執行器將筆記本檔案當做一次性執行作業來執行，或依排程執行。選擇您要執行作業的特定環境和硬體。您的筆記本程式碼將在 Agent Platform 自訂訓練上執行，這樣可以更輕鬆地進行分散式訓練、最佳化超參數，或排定持續訓練工作。

您可以在執行作業中使用參數，針對每次執行進行特定變更。舉例來說，您可以指定要使用的不同資料集、變更模型的學習率，或變更模型版本。

您也可以設定筆記本依週期性排程執行。即使您的執行個體已關機，Gemini Enterprise Agent Platform Workbench 仍會執行您的筆記本檔案，並儲存結果供您查看及與他人分享。請參閱[排定筆記本執行](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/schedule-notebook-run-quickstart.md.txt)。

## 分享見解

已執行的筆記本執行作業會儲存在 Cloud Storage 值區中，因此您可以授予他人存取結果的權限，與他人分享您的見解。請參閱[上一節有關執行筆記本的說明](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/introduction#executor)。

## 保護您的執行個體

以下各節說明可協助您保護 Agent Platform Workbench 執行個體的支援功能。

### VPC

您可以部署使用預設 Google 代管網路的 Agent Platform Workbench 執行個體，該網路使用預設 VPC 網路和子網路。您可以指定 VPC 網路供執行個體使用，而不使用預設網路。

如要在服務範圍內使用 Agent Platform Workbench，請參閱[在服務範圍內使用 Agent Platform Workbench 執行個體](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/service-perimeter)。

### 客戶管理的加密金鑰 (CMEK)

根據預設，Google Cloud 會使用 Google 代管的加密金鑰，自動[加密靜態資料](https://docs.cloud.google.com/docs/security/encryption/default-encryption)。如果您對於保護資料的金鑰有特定的合規或法規要求，可以在 Gemini Enterprise Agent Platform Workbench 執行個體中使用客戶管理的加密金鑰 (CMEK)。如要進一步瞭解，請參閱[客戶管理的加密金鑰](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/cmek.md.txt)。

### 機密運算

您可以使用機密運算來加密使用中的資料。如要使用機密運算，請在建立 Agent Platform Workbench 執行個體時啟用 Confidential VM 服務。如要開始使用，請參閱[建立具備機密運算功能的執行個體](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/create-confidential-computing)。

## 閒置執行個體自動關機

為協助管理費用，Agent Platform Workbench 執行個體在閒置一段特定時間後，預設會關機。您可以變更時間長度，或關閉這項功能。如要進一步瞭解，請參閱[閒置關機](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/idle-shutdown.md.txt)。

## 新增 conda 環境

Agent Platform Workbench 執行個體會使用以 conda 環境為基礎的[核心](https://jupyterlab.readthedocs.io/en/stable/user/documents_kernels.html)。您可以將 conda 環境新增至 Agent Platform Workbench 執行個體，該環境會在執行個體的 JupyterLab 介面中顯示為核心。

新增 conda 環境可讓您使用預設 Agent Platform Workbench 執行個體中沒有的核心。舉例來說，您可以為 R 和 Apache Beam 新增 conda 環境。或者，您也可以為特定較舊版本的可用框架（例如 TensorFlow、PyTorch 或 Python）新增 conda 環境。

如要進一步瞭解，請參閱[新增 conda 環境](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/add-environment.md.txt)。

## 自訂容器

您可以根據自訂容器建立 Agent Platform Workbench 執行個體。先從 Google 提供的基礎容器映像檔開始，再依需求修改。然後根據您的自訂容器建立執行個體。

如要進一步瞭解，請參閱[使用自訂容器建立執行個體](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/create-custom-container)。

## Managed Service for Apache Spark 整合

您可以將筆記本在 Managed Service for Apache Spark 叢集上執行，快速處理資料。設定好叢集後，您不必離開 JupyterLab 使用者介面，就可以在叢集上執行筆記本檔案。如要進一步瞭解，請參閱[建立啟用 Managed Service for Apache Spark 的執行個體](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/create-dataproc-enabled)。

## 保留 VM 資源

使用 [Compute Engine 預留資源](https://docs.cloud.google.com/compute/docs/instances/reservations-overview.md.txt)，高度確保您的 Agent Platform Workbench 執行個體有足夠的虛擬機器 (VM) 資源可供執行。

預留資源是 Compute Engine 的功能。它們可協助確保您隨時有資源可用，以建立具備相同硬體（記憶體和 vCPU）及選用資源 (GPU 和本機 SSD 磁碟) 的 VM。

如要進一步瞭解，請參閱[使用預留資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/reservations.md.txt)。

## 使用第三方憑證建立執行個體

您可以透過 Workforce Identity Federation 提供的第三方憑證，建立及管理 Gemini Enterprise Agent Platform Workbench 執行個體。Workforce Identity Federation 會使用您的外部身分識別提供者 (IdP)，透過 Proxy 授予一群使用者存取 Agent Platform Workbench 執行個體的權限。

Agent Platform Workbench 執行個體的存取權，是透過將[人力資源集區主體](https://docs.cloud.google.com/iam/docs/workforce-identity-federation.md.txt#representing-workforce-users)指派給 Agent Platform Workbench 執行個體的服務帳戶來授予。

如要進一步瞭解，請參閱[使用第三方憑證建立執行個體](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/create-third-party-instance)。

## Agent Platform Workbench 執行個體的標記

Agent Platform Workbench 執行個體的底層 VM 是 Compute Engine VM。您可以透過 Compute Engine VM，為 Agent Platform Workbench 執行個體新增及管理資源標記。

建立 Agent Platform Workbench 執行個體時，Agent Platform Workbench 會附加 Compute Engine 資源標記 `vertex-workbench-instances:prod=READ_ONLY`。此資源標記僅供內部使用。

如要進一步瞭解如何管理 Compute Engine 執行個體的標記，請參閱[管理資源標記](https://docs.cloud.google.com/compute/docs/tag-resources.md.txt)。

## 限制

規劃專案時，請考量 Agent Platform Workbench 執行個體的下列限制：

- 不支援第三方 JupyterLab 擴充功能。

- 當您使用 [Access Context Manager](https://docs.cloud.google.com/access-context-manager/docs/create-basic-access-level.md.txt#corporate-network-example) 和 [Chrome Enterprise Premium](https://docs.cloud.google.com/chrome-enterprise-premium/docs/access-levels.md.txt)，以情境感知存取控制來保護 Agent Platform Workbench 執行個體時，每次使用者向執行個體進行驗證時都會評估存取權。舉例來說，使用者第一次存取 JupyterLab 時會評估存取權，之後每次存取時也會評估（如果其網頁瀏覽器的 Cookie 已過期）。

- 使用並非衍生自 Google 提供的基礎容器 (`gcr.io/deeplearning-platform-release/workbench-container:latest`) 的自訂容器，會增加與我們服務發生相容性問題的風險，且不受支援。請改為修改基礎容器，建立符合需求的自訂容器，然後[使用自訂容器建立執行個體](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/create-custom-container)。

- Agent Platform Workbench 執行個體預期使用來自 `cloud-notebooks-managed` 專案的映像檔。映像檔名稱清單可在 Google Cloud 控制台的建立頁面中找到。雖然將自訂虛擬機器 (VM) 映像檔或 [Deep Learning VM](https://docs.cloud.google.com/deep-learning-vm/docs/introduction.md.txt) 映像檔搭配 Agent Platform Workbench 執行個體使用可能是可行的，但 Agent Platform Workbench 不會為使用這些映像檔時發生的意外行為或故障提供任何支援。

- 您無法使用 Google Cloud 控制台或 Compute Engine API 編輯 Agent Platform Workbench 執行個體的底層 VM。如要編輯 Agent Platform Workbench 執行個體的底層 VM，請使用 Notebooks API 中的 [`projects.locations.instances.patch`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances/patch.md.txt) 方法，或 Agent Platform SDK 中的 [`gcloud workbench instances update`](https://docs.cloud.google.com/sdk/gcloud/reference/workbench/instances/update.md.txt) 指令。

- 在使用 VPC Service Controls 的執行個體中，不支援使用[執行器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/schedule-notebook-run-quickstart.md.txt)。

- 如要搭配 Agent Platform Workbench 執行個體使用加速器，您想要的加速器類型必須在執行個體所在的可用區中提供。如要瞭解各可用區的加速器供應情形，請參閱 [GPU 區域和可用區供應情形](https://docs.cloud.google.com/compute/docs/gpus/gpu-regions-zones)。

## 後續步驟

- [建立 Agent Platform Workbench 執行個體](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/create.md.txt)。

- [比較 Gemini Enterprise Agent Platform 的筆記本解決方案](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/notebook-solution)。
