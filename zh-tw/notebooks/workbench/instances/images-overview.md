---
title: "Agent Platform Workbench 映像檔"
original_title: "Agent Platform Workbench images"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/images-overview"
lastmod: "2026-11-20T00:25:38+00:00"
---

# Agent Platform Workbench 映像檔

每個 Gemini Enterprise Agent Platform Workbench 執行個體都在 Google 建置與維護的映像檔上執行。映像檔決定了作業系統、Python 版本、預先安裝的 ML 架構（例如 TensorFlow 和 PyTorch）、GPU 與 CUDA 堆疊，以及執行個體啟動時使用的 JupyterLab 環境。

Agent Platform Workbench 提供兩種互斥的映像檔類型：

- **VM 映像檔**：Google 建置的開機映像檔，會將作業系統、架構、核心與 JupyterLab 直接安裝在執行個體主機上。
- **自訂容器**：Google 提供的基礎容器映像檔，您可以自行擴充套件、核心與 JupyterLab 設定。您的容器會在 Google 管理的主機上執行。使用自訂容器可建立可重現、預先佈建的環境，並在多個執行個體間重複使用。

如要比較這兩種映像檔類型並選擇其中一種，請參閱
[選擇映像檔類型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/images-overview.md.txt#choose-an-image-type)。

## 選擇映像檔類型

請使用下表選擇適合您工作流程的類型。如需瞭解每個映像檔的內容、版本與生命週期，請參閱
[映像檔版本與生命週期](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/image-versioning.md.txt)。

| 選項 | VM 映像檔 | 自訂容器 |
|---|---|---|
| 內容 | Google 建置的開機映像檔，會將作業系統、架構、核心與 JupyterLab 直接安裝在執行個體主機上。 | Google 提供的基礎容器，會在 Google 管理的主機上執行。 |
| 作業系統 | Debian | 主機：Container-Optimized OS (COS)，由 Google 管理；容器：Ubuntu |
| 自訂方式 | 在執行中的執行個體上新增套件與 micromamba 環境。映像檔本身由 Google 管理且不可變動。 | 事先建置自訂容器映像檔，並在多個執行個體間重複使用。 |
| 主機存取權 | 可完整存取執行個體主機。 | COS 主機由 Google 管理，無法修改。 |
| 適用情境 | 預設體驗；需要主機存取權或自訂系統程序的工作負載。 | 可大規模部署的自訂環境。 |
| 建立方式 | [使用特定版本建立執行個體](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/create-specific-version.md.txt) | [使用自訂容器建立執行個體](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/create-custom-container.md.txt) |

## Agent Platform Workbench VM 映像檔

Agent Platform Workbench VM 映像檔是 Google 建置的私人映像檔，會將所需的套件與核心直接佈建到主機上。
Agent Platform Workbench 支援以 Debian 為基礎的 VM 映像檔。VM 會直接安裝在執行個體主機上，因此您可以與主機互動。

如要使用特定 VM 映像檔版本建立執行個體，請參閱
[使用特定映像檔版本建立執行個體](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/create-specific-version.md.txt)。

## Agent Platform Workbench 自訂容器

自訂容器可讓您使用 Docker 容器，將自訂映像檔帶入 Agent Platform Workbench 執行個體。使用自訂容器來提供自訂套件、核心與現成的 JupyterLab 環境，而不必在執行個體啟動時才建置。

您從 Google 提供的基礎容器映像檔開始，加入所需的內容，再從您建置的容器佈建 Agent Platform Workbench 執行個體。Google 會發佈基礎容器映像檔的兩種變體：

- **Standard：支援所有 Agent Platform Workbench 功能**。包含預先安裝的資料科學套件、CUDA 程式庫、Google Cloud JupyterLab 整合功能（BigQuery 與 Managed Service for Apache Spark）、常用系統套件，以及以 micromamba 為基礎的核心管理功能。
- **Slim**：精簡的基礎映像檔，包含 JupyterLab、以中繼資料為基礎的 JupyterLab 設定，以及以 micromamba 為基礎的核心管理功能。您可自行安裝任何額外的套件或擴充功能。

您的容器會在 Google 管理的主機上執行，該主機以 Container-Optimized OS (COS) 為基礎，提供閒置關機、Proxy Agent 與服務遙測等功能。詳情請參閱
[Container-Optimized OS 功能與優點](https://docs.cloud.google.com/container-optimized-os/docs/concepts/features-and-benefits.md.txt)。

如需基礎映像檔 URI、大小與支援的 Python 版本，請參閱
[建立自訂容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/create-custom-container.md.txt)。
如需瞭解限制，請參閱
[自訂容器限制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/create-custom-container.md.txt#limitations)。

## 預先安裝的套件

Agent Platform Workbench 映像檔可以設定為包含下列項目：

- 特定的 ML 架構（例如 TensorFlow 和 PyTorch）及其支援套件。
- Python 與常用的資料科學套件，例如 numpy、scipy、matplotlib、pandas、nltk、pillow、scikit-image、opencv-python 與 scikit-learn 等。
- 用於快速建立原型的 JupyterLab 筆記本環境。
- NVIDIA 套件，包括 NVIDIA 驅動程式、CUDA、cuDNN 與 NCCL，適用於啟用 GPU 的執行個體。

## 後續步驟

- [映像檔版本與生命週期](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/image-versioning.md.txt)：瞭解每個映像檔的內容、版本編號方式，以及映像檔淘汰的時間。
- [管理映像檔版本](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/manage-image-versions.md.txt)：使用特定版本建立執行個體、升級與回復。
- [映像檔版本資訊](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/release-notes-image.md.txt)：查看每個映像檔版本的變更內容。
- [支援政策](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/support-policy.md.txt)：瞭解 CVE 處理、套件、支援期間與淘汰通知。
