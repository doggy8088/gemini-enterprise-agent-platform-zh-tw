---
title: "筆記本解決方案"
original_title: "Notebook solutions"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/notebook-solution"
lastmod: "2026-11-20T00:25:30+00:00"
---

本頁說明 Gemini Enterprise Agent Platform 筆記本環境選項之間的差異，以便您為專案選擇最適合的選項。

Agent Platform 提供兩種筆記本環境解決方案：

- **Colab Enterprise：**協作式代管筆記本環境，具備 Google Cloud 的安全性和合規功能。如果您專案的首要考量是與他人協作，以及避免花時間管理基礎架構，Colab Enterprise 可能是最適合您的選項。請參閱下列 [Colab Enterprise](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/notebook-solution.md.txt#colab-enterprise) 一節。

- **Gemini Enterprise Agent Platform Workbench：**以虛擬機器 (VM) 執行個體提供的 Jupyter 筆記本式環境，具備支援整個資料科學工作流程的功能。如果您專案的首要考量是控制能力和自訂彈性，Agent Platform Workbench 可能是最適合您的選項。請參閱下列 [Agent Platform Workbench](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/notebook-solution.md.txt#agent-platform-workbench) 一節。

## Colab Enterprise

請參閱下列各節，瞭解 Colab Enterprise 的幾項優勢。如要進一步瞭解，請參閱[Colab Enterprise 簡介](https://docs.cloud.google.com/colab/docs/introduction)。

### 分享與協作

Colab Enterprise 可讓您分享筆記本並與他人協作。您可以與單一使用者、Google 群組或 Google Workspace 網域分享筆記本。您可以透過身分與存取權管理 (IAM) 控制此存取權。

### 代管運算資源

Colab Enterprise 可讓您在筆記本中工作，而不必管理基礎架構。Colab Enterprise 會在您需要時為您佈建執行階段。如果您想要，可以針對特定需求設定執行階段，但 Colab Enterprise 會為您啟動執行階段，並在您不再需要時將其關閉。

### 整合至 Google Cloud 控制台

Colab Enterprise 與 Google Cloud 服務的整合功能，可讓您更輕鬆地使用與這些服務互動的筆記本。您可以在 Google Cloud 控制台中使用 Colab Enterprise，其中內建了 Agent Platform 和 BigQuery 的功能。

### 使用 Gemini 協助撰寫程式碼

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

您可以在 Gemini Enterprise Agent Platform 筆記本中使用 Agent Platform 中的 Gemini，這是 [Gemini for Google Cloud](https://docs.cloud.google.com/gemini/docs/overview.md.txt) 產品組合中的產品，協助您撰寫及產生程式碼。Agent Platform 中的 Gemini 可以在您於程式碼儲存格中輸入時，產生程式碼自動完成建議。您也可以使用「**Help me code**」工具，根據您想要的內容說明產生程式碼。如要進一步瞭解，請參閱[使用 Gemini 協助撰寫程式碼](https://docs.cloud.google.com/colab/docs/use-code-completion)。

## Agent Platform Workbench

請參閱下列各節，瞭解 Agent Platform Workbench 的幾項優勢。如要進一步瞭解，請參閱[Agent Platform Workbench 簡介](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/introduction)。

### 總覽

所有 Agent Platform Workbench 執行個體均提供下列功能：

- 預先封裝 [JupyterLab](https://jupyterlab.readthedocs.io/en/stable/getting_started/overview.html)。
- 預先安裝一套深度學習套件，支援 TensorFlow 和 PyTorch 框架。
- 支援 GPU 加速器。
- 能夠與 [GitHub](https://github.com/) 存放區同步。
- Google Cloud 驗證與授權。

### 新增 conda 環境

Agent Platform Workbench 執行個體會使用以 conda 環境為基礎的[核心](https://jupyterlab.readthedocs.io/en/stable/user/documents_kernels.html)。您可以將 conda 環境新增至 Agent Platform Workbench 執行個體，該環境會在執行個體的 JupyterLab 介面中顯示為核心。

新增 conda 環境可讓您使用預設 Agent Platform Workbench 執行個體中沒有的核心。舉例來說，您可以為 R 和 Apache Beam 新增 conda 環境。或者，您也可以為特定較舊版本的可用框架（例如 TensorFlow、PyTorch 或 Python）新增 conda 環境。

如要進一步瞭解，請參閱[新增 conda 環境](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/add-environment.md.txt)。

### 存取資料

您可以不必離開 JupyterLab 介面，直接存取資料，進而更有效率地工作。

在 Agent Platform Workbench 執行個體上的 JupyterLab 導覽選單中，您可以[使用 Cloud Storage 整合功能](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/cloud-storage)，瀏覽您有權存取的資料和其他檔案。

同樣在導覽選單中，您可以[使用 BigQuery 整合功能](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/bigquery)，瀏覽您有權存取的資料表、撰寫查詢、預覽結果，並將資料載入筆記本。

### 自動執行筆記本

您可以[設定筆記本依週期性排程執行](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/schedule-notebook-run-quickstart)。即使您的執行個體已關機，Gemini Enterprise Agent Platform Workbench 仍會執行您的筆記本檔案，並儲存結果供您查看及與他人分享。

### 閒置執行個體自動關機

為協助管理費用，您可以設定 Agent Platform Workbench 執行個體在閒置一段特定時間後關機。如要進一步瞭解，請參閱[閒置關機](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/idle-shutdown.md.txt)。

### 自訂容器

您可以根據自訂容器建立 Agent Platform Workbench 執行個體。先從 Google 提供的基礎容器映像檔開始，再依需求修改。然後根據您的自訂容器建立執行個體。

如要進一步瞭解，請參閱[使用自訂容器建立執行個體](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/create-custom-container)。

### 使用第三方憑證

您可以透過 Workforce Identity Federation 提供的第三方憑證，建立及管理 Gemini Enterprise Agent Platform Workbench 執行個體。Workforce Identity Federation 會使用您的外部身分識別提供者 (IdP)，透過 Proxy 授予一群使用者存取 Agent Platform Workbench 執行個體的權限。

如要進一步瞭解，請參閱[使用第三方憑證建立執行個體](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/create-third-party-instance)。

### 健康狀態監控

為協助確保您的 Agent Platform Workbench 執行個體正常運作，您可以[監控健康狀態](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/monitor-health)。

### 可編輯的 Deep Learning VM 執行個體

Agent Platform Workbench 提供 API 方法，可透過 Notebooks API 修改底層 VM。

> [!NOTE]
> **注意：**您無法使用 Google Cloud 控制台或 Compute Engine API 編輯執行個體的底層 VM。

## 後續步驟

如要開始使用：

- [建立 Colab Enterprise 筆記本](https://docs.cloud.google.com/colab/docs/create-console-quickstart)。

- [建立 Agent Platform Workbench 執行個體](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/create.md.txt)。
