---
title: "版本說明"
original_title: "Release Notes"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/release-notes"
lastmod: "2026-12-04T06:09:19+00:00"
---

本頁記錄 Agent Platform Workbench 的正式環境更新。請查看本頁，瞭解新功能或更新功能、錯誤修正、已知問題與已淘汰功能的公告。Agent Platform Workbench 是 Gemini Enterprise Agent Platform 的元件。如需瞭解所有 Agent Platform 版本的資訊，請參閱 [Agent Platform 版本說明](https://docs.cloud.google.com/gemini-enterprise-agent-platform/release-notes.md.txt)。
您可以在 [Google Cloud](https://docs.cloud.google.com/release-notes.md.txt) 頁面上查看所有 Google Cloud 產品的最新更新，在 [Google Cloud 主控台](https://console.cloud.google.com/release-notes)中瀏覽並篩選所有版本說明，或透過程式化方式在 [BigQuery](https://console.cloud.google.com/bigquery?p=bigquery-public-data&d=google_cloud_release_notes&t=release_notes&page=table) 中存取版本說明。

如要接收最新的產品更新，請將本頁的網址加入您的[摘要閱讀器](https://wikipedia.org/wiki/Comparison_of_feed_aggregators)，或直接加入[摘要網址](https://docs.cloud.google.com/feeds/aiplatformnotebooks-release-notes.xml)。

## 2026 年 11 月 30 日

v2 淘汰 **終止支援 Python 3.10（舊版）Agent Platform Workbench 映像檔**

Python 3.10（舊版）Agent Platform Workbench 映像檔將於 2026 年 12 月 15 日終止支援。在此日期之後，下列映像檔系列將停止接收新版本、安全性更新（CVE）與錯誤修正：

- `workbench-instances`（Debian 11、Python 3.10）VM 映像檔
- `workbench-container`（Python 3.10）自訂容器基礎映像檔
- `workbench-container-slim`（Python 3.10）自訂容器基礎映像檔

現有執行個體會繼續執行，您仍可從這些系列中的特定映像檔名稱建立執行個體，但不建議這麼做。若要繼續接收安全性與錯誤修正，請升級至目前仍受支援的映像檔系列，例如 VM 映像檔使用 `workbench-instances-2603`（Debian 12、Python 3.12），自訂容器則使用 `workbench-container-2606`（Python 3.12）。詳情請參閱[映像檔版本管理與生命週期](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/image-versioning)與[管理映像檔版本](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/manage-image-versions)。

v2 功能 **Agent Platform Workbench 執行個體中的 Antigravity CLI 已正式推出**

Antigravity CLI 現已在 Agent Platform Workbench 執行個體中正式推出（[GA](https://cloud.google.com/products#product-launch-stages)），適用於使用 Debian 12（`workbench-instances-2603`）或更新映像檔的執行個體。新執行個體預設會開啟此功能。在 JupyterLab 終端機中，您可以使用它來建立、說明、編輯、檢查及執行筆記本。您也可以建立 Jupyter 核心，以及執行殼層或 Google Cloud 指令。若要在執行個體上將其關閉，請將 `enable-antigravity` 中繼資料鍵設為 `false`。詳情請參閱[使用 Antigravity CLI](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/antigravity-cli)。

## 2026 年 11 月 16 日

v2 功能 **升級與回復使用 Container-Optimized OS 自訂容器的安全開機執行個體**

您現在可以升級與回復已啟用安全開機、且使用在 [Container-Optimized OS](https://docs.cloud.google.com/container-optimized-os/docs/concepts/features-and-benefits)（COS）上執行的自訂容器的 Agent Platform Workbench 執行個體。Agent Platform Workbench 會在這些操作期間更換 VM。執行個體會保留其名稱、資料磁碟與保留的 IP 位址，並取得新的 Compute Engine VM ID 與新的暫時 IP 位址。如果無法建立更換用的 VM，執行個體會進入 [`ORPHANED`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances.md.txt#State) 狀態。若要復原執行個體，請重試升級或回復。如需操作說明，請參閱[升級執行個體的環境](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/upgrade)。

## 2026 年 11 月 10 日

v2 功能 **Agent Platform Workbench 執行個體中的 Antigravity CLI**

[預覽版](https://cloud.google.com/products#product-launch-stages)：Antigravity CLI 適用於使用 Debian 12（`workbench-instances-2603`）或更新映像檔的 Agent Platform Workbench 執行個體。Antigravity CLI 是 Google Antigravity 的終端機介面，Google Antigravity 是可在終端機中工作的 AI 代理程式。新的執行個體預設會開啟此功能。您可以使用 Antigravity CLI 執行下列工作：

- 建立、說明、編輯、檢查及執行筆記本。
- 使用您需要的套件建立 Jupyter 核心。
- 執行殼層指令與 Google Cloud 指令，例如 `gcloud` 與 `bq`。
- 使用 `%%agy` 儲存格魔法，根據描述撰寫筆記本儲存格的程式碼。

Antigravity CLI 會在編輯檔案或執行指令之前先徵求您的核准。如要在執行個體上將其關閉，請將 `enable-antigravity` 中繼資料鍵設為 `false`。如要開始使用，請參閱[使用 Antigravity CLI](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/antigravity-cli)。

## 2026 年 10 月 26 日

v2 功能 **Agent Platform Workbench 執行個體的自訂機構政策**

您現在可以使用自訂機構政策，根據 Agent Platform Workbench 執行個體的設定，允許或拒絕建立與更新執行個體。`notebooks.googleapis.com/Instance` 資源的自訂限制會在建立或更新執行個體時強制執行，並支援演練模式。此功能現已正式推出（[GA](https://cloud.google.com/products#product-launch-stages)）。詳情請參閱[建立自訂機構政策限制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/custom-constraints)。

## 2026 年 9 月 9 日

v2 功能 **排程筆記本執行的新設定選項**

當您從 Agent Platform Workbench 執行個體排程筆記本執行時，現在可以設定下列項目：

- **執行身分。**您可以選擇自己的使用者帳戶，而非服務帳戶。筆記本會以您的身分執行，因此筆記本內的應用程式預設憑證會解析為您的身分，且執行作業只會存取您可以存取的資源。如果您尚未授予同意，排程器會提供授權存取的連結。
- **Shielded VM 選項。**為符合要求驗證開機完整性的工作負載需求，您可以在執行筆記本的運算資源上啟用 Shielded VM 選項，包括安全開機。詳情請參閱[修改 Shielded VM 選項](https://cloud.google.com/compute/docs/instances/modifying-shielded-vm)。
- **執行階段環境。**除了預設環境之外，您也可以指定 VM 映像檔或自訂容器，讓排程執行使用與互動式環境相同的相依元件。

請確認 `scheduler-jupyter-plugin` 為 0.1.8 以上版本，才能使用這些功能。詳情請參閱[排程筆記本執行](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/schedule-notebook-run-quickstart)。

## 2026 年 9 月 8 日

v2 修正 **排程升級中繼資料已通過驗證**

建立或更新 Agent Platform Workbench 執行個體時，現在會驗證 `notebook-upgrade-schedule` 中繼資料鍵的值。該值必須是單行的 [unix-cron 格式](https://man7.org/linux/man-pages/man5/crontab.5.html)排程。詳情請參閱[透過中繼資料管理功能](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/manage-metadata#keys)。

## 2026 年 7 月 13 日

v2 功能 **Agent Platform Workbench 映像檔版本**

提供下列 Agent Platform Workbench 執行個體映像檔版本：

- **20260712-2130-rc0 (`workbench-instances-2603` - Debian 12)**
  - 已安裝來自上游相依元件的最新套件。
  - 已修正 cupy 安裝損壞的問題。
- **M144 (`workbench-instances` - Debian 11)**
  - 已安裝來自上游相依元件的最新套件。
  - 已修正可能導致 GPU 執行個體上的 JupyterLab 無法連線 (HTTP 524) 的競爭條件。
v2 功能 **安全開機與 GPU 相容**

您現在可以在已連接 GPU 的 Agent Platform Workbench 執行個體上啟用安全開機。搭配 GPU 的安全開機支援 `workbench-instances-2603` VM 映像檔與 `workbench-container-2606` 自訂容器，兩者皆包含經安全開機簽署的 NVIDIA GPU 驅動程式，因此驅動程式可在安全開機下載入。詳情請參閱[建立執行個體](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/create)。

## 2026 年 7 月 6 日

v2 功能 **Agent Platform Workbench 映像檔版本**

提供下列 Agent Platform Workbench 執行個體映像檔版本：

- **20260701-2130-rc0 (`workbench-instances-2603` - Debian 12)**
  - 已安裝來自上游相依元件的最新套件。
  - 已修正可能導致 GPU 執行個體上的 JupyterLab 無法連線 (HTTP 524) 的競爭條件。
  - 已修正長時間執行的請求（例如串流或長輪詢連線）可能在約 60 秒後遭到終止的問題。

## 2026 年 6 月 30 日

v2 功能 **Agent Platform Workbench 自訂容器的 Python 3.12 基礎容器**

除了預設的 Python 3.10 基礎容器之外，您也可以使用 Python 3.12 基礎容器，為 Agent Platform Workbench 執行個體建置[自訂容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/create-custom-container.md.txt)。Python 3.12 標準與精簡基礎容器可於下列 URI 取得：

- `us-docker.pkg.dev/workbench-images/gcr.io/workbench-container-2606:latest`
- `us-docker.pkg.dev/workbench-images/gcr.io/workbench-container-slim-2606:latest`

## 2026 年 6 月 29 日

v2 功能 **Agent Platform Workbench 映像檔版本**

提供下列 Agent Platform Workbench 執行個體映像檔版本：

- **20260628-2130-rc0 (`workbench-instances-2603` - Debian 12)**
  - 已安裝來自上游相依元件的最新套件。
  - 已將 TensorFlow 與 PyTorch 套件安裝至預設核心。

## 2026 年 6 月 24 日

v2 功能 **Agent Platform Workbench 映像檔版本**

提供下列 Agent Platform Workbench 執行個體映像檔版本：

- **20260624-1604-rc0 (`workbench-instances-2603` - Debian 12)**
  - 已安裝來自上游相依元件的最新套件。
  - 已修正 Dataproc 外掛程式載入失敗時，筆記本核心可能變得無法使用的問題。

## 2026 年 6 月 23 日

v2 功能 **Agent Platform Workbench 映像檔版本**

提供下列 Agent Platform Workbench 執行個體映像檔版本：

- **20260622-2130-rc0 (`workbench-instances-2603` - Debian 12)**
  - 已安裝來自上游相依元件的最新套件。
  - 已修正啟動器中出現重複的「Python 3 (ipykernel)」核心。
- **M143 (`workbench-instances` - Debian 11)**
  - 已安裝來自上游相依元件的最新套件。

## 2026 年 6 月 1 日

v2 功能 **Agent Platform Workbench 映像檔版本**

提供下列 Agent Platform Workbench 執行個體映像檔版本：

- **20260531-2130-rc0 (`workbench-instances-2603` - Debian 12)**
  - 已安裝來自上游相依元件的最新套件。

## 2026 年 5 月 28 日

v2 功能 **Agent Platform Workbench 映像檔版本**

提供下列 Agent Platform Workbench 執行個體映像檔版本：

- **M142 (`workbench-instances` - Debian 11)**
  - 已安裝來自上游相依元件的最新套件。
  - 已修正基礎環境中的 pip 可用性。
  - 已強化 JupyterLab 驗證設定。

## 2026 年 5 月 25 日

v2 功能 **Agent Platform Workbench 映像檔版本**

提供下列 Agent Platform Workbench 執行個體映像檔版本：

- **20260524-2130-rc0 (`workbench-instances-2603` - Debian 12)**
  - 已安裝來自上游相依元件的最新套件。
  - 已修正 JupyterLab 伺服器設定中的 Python 3.12 相容性問題。
  - 已強化 JupyterLab 驗證設定。

## 2026 年 5 月 11 日

v2 功能 **Agent Platform Workbench 映像檔版本**

提供下列 Agent Platform Workbench 執行個體映像檔版本：

- **20260510-2130-rc0 (`workbench-instances-2603` - Debian 12)**
  - 已安裝來自上游相依元件的最新套件。

## 2026 年 5 月 4 日

v2 功能 **Agent Platform Workbench 映像檔版本**

提供下列 Agent Platform Workbench 執行個體映像檔版本：

- **20260503-2130-rc0 (`workbench-instances-2603` - Debian 12)**
  - 已安裝來自上游相依元件的最新套件。
  - 改用建議的 metadata.google.internal 名稱，提升 Debian 12 上中繼資料伺服器解析的可靠性。

## 2026 年 4 月 27 日

v2 功能 **Agent Platform Workbench 映像檔版本**

提供下列 Agent Platform Workbench 執行個體映像檔版本：

- **20260426-2130-rc0 (`workbench-instances-2603` - Debian 12)**
  - 已安裝來自上游相依元件的最新套件。

## 2026 年 4 月 20 日

v2 功能 **Agent Platform Workbench 映像檔版本**

提供下列 Agent Platform Workbench 執行個體映像檔版本：

- **20260419-2130-rc0 (`workbench-instances-2603` - Debian 12)**
  - 已安裝來自上游相依元件的最新套件。
  - 已修正代理伺服器 TLS 憑證輪替造成的間歇性連線失敗。
  - 執行個體自動升級後，啟動後指令碼現在會重新執行。
- **M141 (`workbench-instances` - Debian 11)**
  - 已安裝來自上游相依元件的最新套件。
  - 已修正代理伺服器 TLS 憑證輪替造成的間歇性連線失敗。
  - 執行個體自動升級後，啟動後指令碼現在會重新執行。

## 2026 年 3 月 30 日

v2 功能 **M140 版本**

Vertex AI Workbench 執行個體的 M140 版本包含下列內容：

- **Gemini CLI 更新**：Gemini CLI 相依元件的次要更新。
v2 功能 **Workbench 映像檔版本 26.03**

已在下列映像檔系列 `workbench-instances-2603` 下發布新的 26.03 映像檔版本。此重大更新包含：

- **作業系統升級**：遷移至 Debian 12 (Bookworm)，提升安全性與效能。
- **Python 升級**：Python 3.12 為預設版本。
- **新版本編號機制** ：已改用以日期為基礎的版本編號格式（例如 v26.03），為映像檔更新提供更清楚的歷史脈絡。如需瞭解新版本編號機制，請參閱[最新文件](https://cloud.google.com/vertex-ai/docs/workbench/instances/manage-image-versions)
- **Micromamba CLI**：預設安裝
- **JupyterLab 環境**：僅支援 JupyterLab 4。

## 2026 年 2 月 20 日

v2 修正 已修正使用受管理憑證的使用者之 Vertex AI Workbench 漏洞。

## 2026 年 1 月 29 日

v2 功能 **M139 版本**

Vertex AI Workbench 執行個體的 M139 版本包含下列內容：

- 已移除啟動指令碼對 `gs://dl-platform-public-configs` 的相依性。

## 2026 年 1 月 16 日

v2 功能 [預覽版](https://cloud.google.com/products#product-launch-stages)：Gemini CLI 現已適用於 Vertex AI Workbench 執行個體。Gemini CLI 是開放原始碼 AI 代理程式，可直接在終端機中使用 Gemini。您可以使用 Gemini CLI 執行下列工作：

- 建立新的筆記本。
- 執行筆記本儲存格。
- 撰寫與編輯筆記本的程式碼與文字儲存格。
- 說明程式碼與技術概念。
- 與 Vertex AI Workbench 執行個體的本機檔案系統互動，包括根據單一高階指示，執行橫跨多個檔案的複雜檔案操作。
- 執行基本殼層指令。
- 執行指令以與其他 Google Cloud 服務互動，例如 Vertex AI 與 BigQuery。

如要開始使用，請參閱[使用 Gemini CLI](https://docs.cloud.google.com/vertex-ai/docs/workbench/instances/gemini-cli)。

## 2026 年 1 月 14 日

v2 功能 **M138 版本**

Vertex AI Workbench 執行個體的 M138 版本包含下列內容：

- 已修正啟動後指令碼啟動的常駐程式（例如 gcsfuse 掛接）在指令碼執行完畢後無法持續存在的問題。

## 2025 年 12 月 12 日

v2 功能
- 下列功能現已[正式推出 (GA)](https://cloud.google.com/products#product-launch-stages)：

  - [使用 JupyterLab 4+ 建立新的 Vertex AI Workbench 執行個體](https://docs.cloud.google.com/vertex-ai/docs/workbench/instances/create#create)。

  - [建立具備受管理使用者憑證存取權的執行個體。](https://docs.cloud.google.com/vertex-ai/docs/workbench/instances/create-euc-instance)

- 新執行個體若使用使用者憑證存取權，現在可於非公開 GA 中使用啟動後指令碼。如需瞭解如何存取此版本，請參閱[存取要求頁面](https://docs.google.com/forms/d/e/1FAIpQLSdzNZUFsRRbB0KaMCObGUYzIo6lK3X2tO7JZOm_DZrUhBYw5Q/viewform)。詳情請參閱[使用啟動後指令碼建立執行個體](https://docs.cloud.google.com/vertex-ai/docs/workbench/instances/create-euc-instance#post-startup-scripts)。

## 2025 年 12 月 10 日

v2 功能 **M137 版本**

Vertex AI Workbench 執行個體的 M137 版本包含下列內容：

- 已修補指定自訂 Jupyter 使用者名稱時，`sudo` 會提示輸入密碼的問題。

## 2025 年 12 月 9 日

v2 功能 [正式推出 (GA)](https://cloud.google.com/products#product-launch-stages)：使用 [Confidential Computing](https://docs.cloud.google.com/confidential-computing/docs/confidential-computing-overview.md.txt) 加密使用中的資料。建立 Vertex AI Workbench 執行個體時，即可啟用 Confidential VM 服務。如要開始使用，請參閱[建立具備 Confidential Computing 的執行個體](https://docs.cloud.google.com/vertex-ai/docs/workbench/instances/create-confidential-computing)。

## 2025 年 11 月 21 日

v2 功能 **M136 版本**

Vertex AI Workbench 執行個體的 M136 版本包含下列內容：

- 已修補映像檔輸出無法正常顯示的問題。

## 2025 年 11 月 17 日

v2 功能 **M135 版本**

Vertex AI Workbench 執行個體的 M135 版本包含下列內容：

- 已修補使用者觸發的作業系統關機未向 Notebooks API 回報的問題。

## 2025 年 10 月 9 日

v2 功能 **M134 版本**

Vertex AI Workbench 執行個體的 M134 版本包含下列內容：

- 已修補自訂筆記本指標回報的迴歸問題（例如 `jupyterlab_kernels` 與 `docker_status metrics`）。
- 已將 Dataproc JupyterLab 外掛程式 (`dataproc-jupyter-plugin`) 更新至 0.1.92 版。
- 使用 Google Cloud CLI 指令時，`project` 與 `region` 屬性已預先設定。

## 2025 年 10 月 1 日

v2 功能 [正式推出 (GA)](https://cloud.google.com/products/#product-launch-stages)：您可以在 Vertex AI Workbench 執行個體上使用 [Workforce Identity Federation](https://docs.cloud.google.com/iam/docs/workforce-identity-federation.md.txt)。Workforce Identity Federation 可讓您使用外部身分提供者 (IdP) 提供的憑證，建立及管理 Vertex AI Workbench 執行個體。詳情請參閱[使用第三方憑證建立執行個體](https://docs.cloud.google.com/vertex-ai/docs/workbench/instances/create-third-party-instance)。

## 2025 年 9 月 17 日

v2 功能 **M133 版本**

Vertex AI Workbench 執行個體的 M133 版本包含下列內容：

- 已修補 Dataproc JupyterLab 外掛程式 (`dataproc-jupyter-plugin`) 與已啟用終端使用者憑證的執行個體之間的不相容問題。

## 2025 年 8 月 29 日

v2 功能 **M132 版本**

Vertex AI Workbench 執行個體的 M132 版本包含下列內容：

- 新的排程器 Jupyter 外掛程式 (`scheduler-jupyter-plugin`) 現在已預先安裝於 Jupyterlab 4 環境，同時支援 Cloud Composer 與 Vertex AI 筆記本排程器。

- 已將 Dataproc JupyterLab 外掛程式 (`dataproc-jupyter-plugin`) 更新至 0.1.90 版。

- 已修補與受管理終端使用者憑證功能（預覽版）相關的錯誤，解決列出 Dataproc 遠端核心時的不相容問題。

- 已修補導致已停用代理伺服器存取權的執行個體卡在佈建中的錯誤。

- 已移除已封存的 Debian 11 backports 存放區，解決在執行個體內執行 `apt update` 時發生的問題。

## 2025 年 8 月 5 日

v2 功能 [正式推出](https://cloud.google.com/products#product-launch-stages)：您可以在 Vertex AI Workbench 執行個體上使用預約。Compute Engine 區域資源的預約可讓您高度確保工作具備必要的資源。詳情請參閱[在 Vertex AI Workbench 執行個體上使用預約](https://docs.cloud.google.com/vertex-ai/docs/workbench/instances/reservations)。

## 2025 年 7 月 10 日

v2 功能 **M131 版本**

Vertex AI Workbench 執行個體的 M131 版本包含下列內容：

- 已將 Dataproc JupyterLab 外掛程式更新至 0.1.89 版。

## 2025 年 6 月 26 日

v2 功能 **M130 版本**

Vertex AI Workbench 執行個體的 M130 版本包含下列內容：

- 已將 Dataproc JupyterLab 外掛程式更新至 0.1.87 版。
- 已新增 BigQuery JupyterLab 外掛程式 0.0.1 版。
- 現在預設會設定 `GOOGLE_CLOUD_REGION` 環境變數。

## 2025 年 6 月 10 日

v2 功能 [預覽版](https://cloud.google.com/products#product-launch-stages)提供：您可以在 Vertex AI Workbench 執行個體上使用預約。Compute Engine 區域資源的預約可讓您高度確保工作具備必要的資源。詳情請參閱[在 Vertex AI Workbench 執行個體上使用預約](https://docs.cloud.google.com/vertex-ai/docs/workbench/instances/reservations)。

## 2025 年 4 月 16 日

v2 功能 **M129 版本**

Vertex AI Workbench 執行個體的 M129 版本包含下列內容：

- 已將 Dataproc JupyterLab 外掛程式更新至 0.1.85 版。

## 2025 年 3 月 26 日

v2 功能 在 Vertex AI Workbench 執行個體上備份與還原資料的功能現已[正式推出](https://cloud.google.com/products#product-launch-stages)。詳情請參閱[在執行個體上備份與還原資料](https://docs.cloud.google.com/vertex-ai/docs/workbench/instances/restore)。

## 2025 年 3 月 20 日

v2 功能 使用 [Confidential Computing](https://docs.cloud.google.com/confidential-computing/docs/confidential-computing-overview.md.txt) 加密使用中的資料。此功能現已推出[預覽版](https://cloud.google.com/products#product-launch-stages)。建立 Vertex AI Workbench 執行個體時，即可啟用 Confidential VM 服務。如要開始使用，請參閱[建立具備 Confidential Computing 的執行個體](https://docs.cloud.google.com/vertex-ai/docs/workbench/instances/create-confidential-computing)。

## 2025 年 3 月 12 日

v1 功能 **M128 版本**

Vertex AI Workbench 使用者自管筆記本的 M128 版本包含下列內容：

- 其他套件更新。
v1 功能 Vertex AI Workbench 受管理筆記本的 M128 版本包含下列內容：

- 其他套件更新。
v2 功能 **M128 版本**

Vertex AI Workbench 執行個體的 M128 版本包含下列內容：

- 其他套件更新。

## 2025 年 1 月 16 日

v1 功能 **M127 版本**

Vertex AI Workbench 使用者自管筆記本的 M127 版本包含下列內容：

- 已修正使用授權 SSH 金鑰時，主目錄擁有權相關的問題。
v2 功能 **M127 版本**

Vertex AI Workbench 執行個體的 M127 版本包含下列內容：

- 已修正使用授權 SSH 金鑰時，主目錄擁有權相關的問題。
v1 功能 Vertex AI Workbench 受管理筆記本的 M127 版本包含下列內容：

- 已修正使用授權 SSH 金鑰時，主目錄擁有權相關的問題。

## 2024 年 11 月 20 日

v2 功能 **M126 版本**

Vertex AI Workbench 執行個體的 M126 版本包含下列內容：

- [預覽版](https://cloud.google.com/products#product-launch-stages)：新的 Vertex AI Workbench 執行個體現已提供 JupyterLab 4+。如要試用，請在[建立執行個體](https://docs.cloud.google.com/vertex-ai/docs/workbench/instances/create#create)時選取 JupyterLab 4。
- 已將 JupyterLab 升級至 3.6.8 版。
v1 功能 Vertex AI Workbench 受管理筆記本的 M126 版本包含下列內容：

- 已將 JupyterLab 升級至 3.6.8 版。
v1 功能 **M126 版本**

Vertex AI Workbench 使用者自管筆記本的 M126 版本包含下列內容：

- 已將 JupyterLab 升級至 3.6.8 版。
- 一或多個架構版本已達到修補與支援結束日期。如要查看修補與支援結束日期，請參閱[支援的架構版本](https://docs.cloud.google.com/vertex-ai/docs/workbench/user-managed/images#supported-frameworks)。

## 2024 年 9 月 26 日

v2 功能 **M125 版本**

Vertex AI Workbench 執行個體的 M125 版本包含下列內容：

- `bigframes` 1.9.0 現已適用於 TensorFlow 以外的所有環境。
- 已修正 M124 引入的迴歸問題，該問題導致 Conda 降級為舊版本。
- 已修補執行個體未啟用根存取權時，`adm` 與 `docker` 權限的漏洞。
v1 功能 **M125 版本**

Vertex AI Workbench 使用者自管筆記本的 M125 版本包含下列內容：

- 已修補執行個體未啟用根存取權時，`adm` 與 `docker` 權限的漏洞。
v1 功能 Vertex AI Workbench 受管理筆記本的 M125 版本包含下列內容：

- 已修補執行個體未啟用根存取權時，`adm` 與 `docker` 權限的漏洞。

## 2024 年 9 月 10 日

v2 功能 在 Vertex AI Workbench 執行個體上備份與還原資料的功能現已推出[預覽版](https://cloud.google.com/products#product-launch-stages)。詳情請參閱[備份與還原執行個體](https://docs.cloud.google.com/vertex-ai/docs/workbench/instances/restore)。

## 2024 年 8 月 20 日

v1 功能 **M124 版本**

Vertex AI Workbench 使用者自管筆記本的 M124 版本包含下列內容：

- 現已提供搭配 CUDA 12.1 與 Python 3.10 的 Pytorch 2.3.0 使用者自管筆記本執行個體。
- 已修正關閉 Cloud Resource Manager API 並啟用 Dataproc 時，核心無法顯示的錯誤。

## 2024 年 8 月 19 日

v2 公告 以自訂容器為基礎建立 Vertex AI Workbench 執行個體的功能現已[正式推出](https://cloud.google.com/products#product-launch-stages)。僅支援衍生自 Google 提供的基礎容器的自訂容器。詳情請參閱[使用自訂容器建立執行個體](https://docs.cloud.google.com/vertex-ai/docs/workbench/instances/create-custom-container)。

## 2024 年 8 月 8 日

v2 功能 **M124 版本**

Vertex AI Workbench 執行個體的 M124 版本包含下列內容：

- 已修正關閉 Cloud Resource Manager API 並啟用 Dataproc 時，核心無法顯示的錯誤。
- Dataproc 上的 Spark 筆記本：Serverless Spark 執行階段範本建立畫面現在提供易於使用的 UI，可設定資源配置、自動調度資源配置與 GPU 設定。
v1 功能 **M124 版本**

Vertex AI Workbench 受管理筆記本的 M124 版本包含下列內容：

- 已修正關閉 Cloud Resource Manager API 並啟用 Dataproc 時，核心無法顯示的錯誤。

## 2024 年 7 月 24 日

v1 功能 **M123 版本**

Vertex AI Workbench 受管理筆記本的 M123 版本包含下列內容：

- 已修正 Jupyter 使用者與 google-sudoers 之間權限衝突的錯誤。
- 已將 Nvidia 驅動程式更新至 550.90.07 版，以修正漏洞。

## 2024 年 7 月 16 日

v1 功能 **M123 版本**

Vertex AI Workbench 使用者自管筆記本的 M123 版本包含下列內容：

- 已修正 Jupyter 使用者與 google-sudoers 之間權限衝突的錯誤。
- 已修正使用已停用根目錄的自訂容器執行個體時的錯誤。
v2 功能 **M123 版本**

Vertex AI Workbench 執行個體的 M123 版本包含下列內容：

- 已修正 Jupyter 使用者與 google-sudoers 之間權限衝突的錯誤。

## 2024 年 6 月 21 日

v2 功能 **M122 版本**

Vertex AI Workbench 執行個體的 M122 版本包含下列內容：

- 已將 Nvidia 驅動程式更新至 550.90.07 版，以修正漏洞。
v1 功能 **M122 版本**

Vertex AI Workbench 使用者自管筆記本的 M122 版本包含下列內容：

- 已將 Nvidia 驅動程式更新至 550.90.07 版，以修正漏洞。

## 2024 年 6 月 7 日

v2 功能 您現在可以建立以自訂容器為基礎的 Vertex AI Workbench 執行個體。此功能現已推出[預覽版](https://cloud.google.com/products#product-launch-stages)。僅支援衍生自 Google 提供的基礎容器的自訂容器。詳情請參閱[使用自訂容器建立執行個體](https://docs.cloud.google.com/vertex-ai/docs/workbench/instances/create-custom-container)。

## 2024 年 6 月 3 日

v2 功能 您現在可以在[預覽版](https://cloud.google.com/products/#product-launch-stages)中使用 [Workforce Identity Federation](https://docs.cloud.google.com/iam/docs/workforce-identity-federation.md.txt) 搭配 Vertex AI Workbench 執行個體。Workforce Identity Federation 可讓您使用外部身分提供者 (IdP) 提供的憑證，建立及管理 Vertex AI Workbench 執行個體。
詳情請參閱[使用第三方憑證建立執行個體](https://docs.cloud.google.com/vertex-ai/docs/workbench/instances/create-third-party-instance)。

## 2024 年 5 月 17 日

v1 功能 **M121 版本**

Vertex AI Workbench 使用者自管筆記本的 M121 版本包含下列內容：

- 已將 Nvidia 驅動程式更新至 550.54.15 版，以修正 Debian 11 映像檔將核心升級至 `linux-image-5.10.0-29-cloud-amd64` 後，Nvidia 驅動程式在啟動時無法安裝的問題。
- 現在已安裝 `linux-headers-cloud-amd64` 中繼套件，以便在核心升級時更快重新編譯驅動程式。
- TensorFlow 2.6 CPU 與 GPU 映像檔已淘汰。未來版本將不再更新這些映像檔。
v2 功能 **M121 版本**

Vertex AI Workbench 執行個體的 M121 版本包含下列內容：

- 已將 Nvidia 驅動程式更新至 550.54.15 版，以修正 Debian 11 映像檔將核心升級至 `linux-image-5.10.0-29-cloud-amd64` 後，Nvidia 驅動程式在啟動時無法安裝的問題。
- 現在已安裝 `linux-headers-cloud-amd64` 中繼套件，以便在核心升級時更快重新編譯驅動程式。
v1 功能 Vertex AI Workbench 受管理筆記本的 M121 版本包含下列內容：

- 已將 R CPU 核心從 R 4.3 更新至 R 4.4。

## 2024 年 4 月 29 日

v1 功能 **M120 版本**

Vertex AI Workbench 受管理筆記本的 M120 版本包含下列內容：

- `libcurl` 套件的次要錯誤修正。

## 2024 年 4 月 25 日

v2 功能 **M120 版本**

Vertex AI Workbench 執行個體的 M120 版本包含下列內容：

- `libcurl` 套件的次要錯誤修正。
v1 功能 **M120 版本**

Vertex AI Workbench 使用者自管筆記本的 M120 版本包含下列內容：

- 已將 TensorFlow 2.15 使用者自管筆記本升級至 TensorFlow 2.15.1。
- `libcurl` 套件的次要錯誤修正。

## 2024 年 3 月 29 日

v1 修正 **M119 版本**

Vertex AI Workbench 使用者自管筆記本的 M119 版本包含下列內容：

- 已修正遠端核心無法使用時，Dataproc 擴充功能導致 JupyterLab 當機的問題。

## 2024 年 3 月 18 日

v2 功能 **M118 版本**

Vertex AI Workbench 執行個體的 M118 版本包含下列內容：

- 已將 Nvidia 驅動程式更新至 R535。
v1 功能 **M118 版本**

Vertex AI Workbench 使用者自管筆記本的 M118 版本包含下列內容：

- 現已提供搭配 CUDA 12.1 與 Python 3.10 的 PyTorch 2.1.0 使用者自管筆記本執行個體。
- 現已提供搭配 CUDA 12.1 與 Python 3.10 的 PyTorch 2.2.0 使用者自管筆記本執行個體。
- 已將舊版使用者自管筆記本映像檔的 Nvidia 驅動程式更新至 R535。
v1 功能 Vertex AI Workbench 受管理筆記本的 M118 版本包含下列內容：

- 已將 Nvidia 驅動程式更新至 R535，修正最新 PyTorch 2.0 核心因驅動程式過舊而無法運作的錯誤。

## 2024 年 2 月 28 日

v2 功能 **M117 版本**

Vertex AI Workbench 執行個體的 M117 版本包含下列內容：

- 已移除左側窗格中的 Cloud Storage 瀏覽器，改用現有的**掛接共用儲存空間**按鈕。

## 2024 年 2 月 8 日

v1 功能 **M116 版本**

Vertex AI Workbench 使用者自管筆記本的 M116 版本包含下列內容：

- 已將自訂容器使用者自管筆記本更新為使用 NVIDIA 驅動程式 535.104.05 版。
- 已修正自訂容器使用者自管筆記本中的錯誤，該錯誤導致 GPU 無法正確連接至容器，或在一段時間後卸離。
v1 功能 Vertex AI Workbench 受管理筆記本的 M116 版本包含下列內容：

- 已修正 M113 至 M115 版本中存在的錯誤，該錯誤導致新的本機核心無法使用。

## 2024 年 1 月 19 日

v2 功能 **M115 版本**

Vertex AI Workbench 執行個體的 M115 版本包含下列內容：

- 已新增對 `venv` 核心的支援。
v1 功能 Vertex AI Workbench 受管理筆記本的 M115 版本包含下列內容：

- 已修正 PySpark 容器內的 BigQuery 連接器。
v1 功能 **M115 版本**

Vertex AI Workbench 使用者自管筆記本的 M115 版本包含下列內容：

- 已新增在 Debian 11 上搭配 Python 3.10 使用 TensorFlow 2.15 的支援。
- 已新增在 Debian 11 上搭配 Python 3.10 使用 TensorFlow 2.14 的支援。

## 2024 年 1 月 16 日

v1 已淘汰 Vertex AI Workbench 使用者自管筆記本已[淘汰](https://docs.cloud.google.com/vertex-ai/docs/deprecations.md.txt)。2025 年 1 月 30 日將終止對使用者自管筆記本的支援，並移除建立使用者自管筆記本執行個體的功能。現有執行個體將繼續運作，但不再提供修補程式、更新與升級。如要繼續使用 Vertex AI Workbench，您可以[將使用者自管筆記本執行個體遷移至 Vertex AI Workbench 執行個體](https://docs.cloud.google.com/vertex-ai/docs/workbench/user-managed/migrate-to-instances)。
v1 已淘汰 Vertex AI Workbench 受管理筆記本已[淘汰](https://docs.cloud.google.com/vertex-ai/docs/deprecations.md.txt)。2025 年 1 月 30 日將終止對受管理筆記本的支援，並移除建立受管理筆記本執行個體的功能。現有執行個體將繼續運作，但不再提供修補程式、更新與升級。如要繼續使用 Vertex AI Workbench，您可以[將受管理筆記本執行個體遷移至 Vertex AI Workbench 執行個體](https://docs.cloud.google.com/vertex-ai/docs/workbench/managed/migrate-to-instances)。

## 2023 年 12 月 14 日

v1 功能 **M114 版本**

Vertex AI Workbench 使用者自管筆記本的 M114 版本包含下列內容：

- 自此版本起，不再提供 Python 3.7。
- 已在 Debian 11 Python 3.10 執行個體上將 R 升級至 4.3。
- 已將 JupyterLab 升級至 3.6.6 版。
v1 功能 Vertex AI Workbench 受管理筆記本的 M114 版本包含下列內容：

- 自此版本起，不再提供 Python 3.7。
- 已新增用於遠端核心的 Dataproc 擴充功能。
- 已將 JupyterLab 升級至 3.6.6 版。
- 已修正有時導致使用者無法使用預設核心執行或排程筆記本的問題。

## 2023 年 11 月 16 日

v2 功能 **M113 版本**

Vertex AI Workbench 執行個體的 M113 版本包含下列內容：

- 已將 Dataproc JupyterLab 外掛程式新增至 Vertex AI Workbench 執行個體。如要開始使用，請參閱[建立已啟用 Dataproc 的執行個體](https://docs.cloud.google.com/vertex-ai/docs/workbench/instances/create-dataproc-enabled)。
- 使用執行個體的 Google Cloud CLI 時，`gcloud config` 已預設下列值：
  - `project` 已設為您執行個體的專案。
  - 您的運算區域已設為您執行個體的區域。
  - 您的 Dataproc 區域已設為您執行個體的區域。
- 已修正導致 Dataproc 核心無法運作的問題。
- 已修正 CORS（跨來源資源共用）錯誤。
v1 功能 **M113 版本**

Vertex AI Workbench 使用者自管筆記本的 M113 版本包含下列內容：

- Python 3.10 筆記本中的其他錯誤修正與改善。

## 2023 年 10 月 10 日

v1 功能 **M112 版本**

Vertex AI Workbench 使用者自管筆記本的 M112 版本包含下列內容：

- 其他錯誤修正與改善。

## 2023 年 9 月 25 日

v2 功能 Vertex AI Workbench 執行個體現已正式推出 ([GA](https://cloud.google.com/products/#product-launch-stages))。Vertex AI Workbench 執行個體結合受管理筆記本與使用者自管筆記本的功能，提供穩健的資料科學解決方案。支援的功能包括：

- 閒置逾時
- BigQuery 與 Cloud Storage 整合
- 終端使用者與服務帳戶驗證
- VPC Service Controls
- 客戶自管加密金鑰 (CMEK) 與 Cloud External Key Manager (Cloud EKM)
- 健康狀態監控
- 排程筆記本執行
- Dataproc 整合

如要開始使用，請參閱 [Vertex AI Workbench 執行個體簡介](https://docs.cloud.google.com/vertex-ai/docs/workbench/instances/introduction)。

## 2023 年 9 月 18 日

v1 已淘汰 Debian 10 與 Python 3.7 映像檔已達到 Vertex AI Workbench 受管理筆記本與使用者自管筆記本的修補與支援生命週期結束。現已提供 Debian 11 與 Python 3.10 映像檔。

## 2023 年 9 月 14 日

v1 與 v2 功能 **M111 版本**

Vertex AI Workbench 執行個體的 M111 版本包含下列內容：

- 其他軟體更新。
v1 與 v2 功能 Vertex AI Workbench 使用者自管筆記本的 M111 版本包含下列內容：

- PyTorch 2.0 使用者自管筆記本執行個體現在包含 PyTorch XLA 2.0。
- 其他軟體更新。
v1 與 v2 功能 Vertex AI Workbench 受管理筆記本的 M111 版本包含下列內容：

- 其他軟體更新。

## 2023 年 8 月 10 日

v1 與 v2 功能 **M110 版本**

Vertex AI Workbench 使用者自管筆記本的 M110 版本包含下列內容：

- 已新增在 Debian 11 上搭配 Python 3.10 使用 TensorFlow 2.13 的支援。
- 已新增在 Debian 11 上搭配 Python 3.10 使用 TensorFlow 2.8 的支援。
- 其他軟體更新。
v1 與 v2 已淘汰 TensorFlow 2.9 使用者自管執行個體已淘汰。
v1 與 v2 功能 Vertex AI Workbench 受管理筆記本的 M110 版本包含下列內容：

- 已將共用記憶體大小增加至可用記憶體容量。
- 已新增在 Debian 11 上搭配 Python 3.10 的支援。
  - 已新增搭配 Python 3.10 使用 PyTorch 2.0 的支援。

> [!NOTE]
> **注意：** Debian 10 映像檔上的 Python 3.7 仍可使用。

## 2023 年 7 月 19 日

v2 功能 Vertex AI Workbench 執行個體現已推出[預覽版](https://cloud.google.com/products/#product-launch-stages)。Vertex AI Workbench 執行個體結合受管理筆記本與使用者自管筆記本的功能，提供穩健的資料科學解決方案。支援的功能包括：

- 閒置逾時
- BigQuery 與 Cloud Storage 整合
- 終端使用者與服務帳戶驗證
- VPC Service Controls
- 客戶自管加密金鑰 (CMEK) 與 Cloud External Key Manager (Cloud EKM)
- 健康狀態監控
- 依排程執行筆記本
- Dataproc 整合

如要開始使用，請參閱 [Vertex AI Workbench 執行個體簡介](https://docs.cloud.google.com/vertex-ai/docs/workbench/instances/introduction)。

## 2023 年 6 月 26 日

v1 功能 **M109 版本**

Vertex AI Workbench 使用者自管筆記本的 M109 版本包含下列內容：

- 現已提供搭配 Python 3.10 與 CUDA 11.8 的 PyTorch 2.0 使用者自管筆記本執行個體。
- 其他軟體更新。
v1 功能 Vertex AI Workbench 受管理筆記本的 M109 版本包含下列內容：

- 已修正因內部診斷工具處理程序過多而導致 CPU 使用率過高的錯誤。
- 已修正 Jupyterlab 啟動器中顯示錯誤的核心映像檔圖示的錯誤。

## 2023 年 5 月 4 日

v1 功能 **M108 版本**

Vertex AI Workbench 使用者自管筆記本的 M108 版本包含下列內容：

- 其他軟體更新。

## 2023 年 4 月 13 日

v1 功能 **M107 版本**

Vertex AI Workbench 使用者自管筆記本的 M107 版本包含下列內容：

- 已修正顯示錯誤的 JupyterLab 使用者介面版本的錯誤。
- 已修正每次重新啟動時都會為診斷工具新增 cron 工作。
- 其他軟體更新。

## 2023 年 4 月 6 日

v1 功能 **M106 版本**

Vertex AI Workbench 使用者自管筆記本的 M106 版本包含下列內容：

- 已回退先前的一項變更，該變更將 Jupyter 相依元件置於獨立的 Conda 環境中。
- 已修正筆記本使用的核心未包含指定機器學習架構的錯誤。
- 其他軟體更新。

## 2023 年 3 月 31 日

v1 功能 **M105 版本**

Vertex AI Workbench 使用者自管筆記本的 M105 版本包含下列內容：

- 下列使用者自管筆記本映像檔現已提供 Debian 11 上的 Python 3.10 版本：

  - TensorFlow 2.11 CPU (`tf-2-11-cpu-debian-11-py310`)
  - TensorFlow 2.11 GPU 搭配 Cuda 11.3 (`tf-2-11-cu113-notebooks-debian-11-py310`)
  - PyTorch 1.13 搭配 Cuda 11.3 (`pytorch-1-13-cu113-notebooks-debian-11-py310`)
  - 基礎 CPU (`common-cpu-notebooks-debian-11-py310`)
  - 基礎 GPU 搭配 Cuda 11.3 (`common-cu113-notebooks-debian11-py310`)
- 下列使用者自管筆記本映像檔現已提供 Debian 11 上的 Python 3.9 版本：

  - TensorFlow 2.6 CPU (`tf-2-6-cpu-notebooks-debian-11-py39`)
  - TensorFlow 2.6 GPU 搭配 Cuda 11.3 (`tf-2-6-cu113-notebooks-debian-11-py39`)
- Jupyter 相關程式庫已移至與機器學習架構及基礎軟體程式庫不同的 Conda 環境。

## 2023 年 3 月 27 日

v1 功能 **M105 版本**

Vertex AI Workbench 受管理筆記本的 M105 版本包含下列內容：

- 已修正啟用閒置關機的執行階段無法偵測活動並關機的問題。
- 已修正執行階段資料磁碟空間耗盡並導致無法存取的問題。
- 已修正終端使用者憑證在關機後未保留的問題。
- 已將 Health Agent 記錄層級從 `DEBUG` 變更為 `INFO`。

## 2023 年 3 月 16 日

v1 功能 **M104 版本**

Vertex AI Workbench 使用者自管筆記本的 M104 版本包含下列內容：

- 已修正忽略 `jupyter-user` 中繼資料的迴歸問題。
- 已透過 `notebook-enable-gateway-client` 與 `gateway-client-url` 中繼資料標記，啟用 Jupyter Gateway 用戶端設定的存取權。
- 已新增下列套件：
  - google-cloud-artifact-registry
  - google-cloud-bigquery-storage
  - google-cloud-language
  - keyring
  - keyrings.google-artifactregistry-auth
- 已修正 curl 預設找不到正確 SSL 憑證路徑的錯誤。
v1 變更 TensorFlow Enterprise 2.1 已達到支援期限結束。請參閱[版本詳細資料](https://docs.cloud.google.com/tensorflow-enterprise/docs/overview.md.txt#version_details)。

## 2023 年 2 月 21 日

v1 功能 **M104 更新**

Vertex AI Workbench 受管理筆記本的 M104 版本此次更新包含下列內容：

- 已修正本機與遠端核心未顯示的錯誤。當遠端核心無法存取時會發生此問題。
- 次要錯誤修正與改善。

## 2023 年 2 月 9 日

v1 功能 **M104 版本**

Vertex AI Workbench 受管理筆記本的 M104 版本包含下列內容：

- 已新增針對單一使用者受管理筆記本執行個體的安全性漏洞修正。
- 已改善受管理筆記本執行器中的網路選取使用者體驗。
- 次要錯誤修正與改善。

## 2023 年 1 月 30 日

v1 功能 **M103 版本**

Vertex AI Workbench 使用者自管筆記本的 M103 版本包含下列內容：

- 已修正建立新執行個體時，警告會告知使用者執行 `jupyter lab build` 的錯誤。
- 已將 PyTorch 升級至 1.13.1。
- 次要錯誤修正與改善。

## 2022 年 12 月 15 日

v1 功能 **M102 版本**

Vertex AI Workbench 使用者自管筆記本的 M102 版本包含下列內容：

- 現已提供 TensorFlow 2.11。
- 現已提供 PyTorch 1.13。
- 定期安全性修補程式與套件升級。

## 2022 年 12 月 9 日

v1 功能 **M101 版本**

Vertex AI Workbench 的 M101 版本包含下列內容：

- TensorFlow 修補程式版本升級：
  - 從 2.8.3 升級至 2.8.4。
  - 從 2.9.2 升級至 2.9.3。
  - 從 2.10.0 升級至 2.10.1。
- TensorFlow 1.15 on Vertex AI Workbench 現已淘汰。
- 已新增 `*.notebooks.cloud.google.com`，作為使用者存取 Notebooks API 所需的網域。已移除 `*.datalab.cloud.google.com`。
- 定期安全性修補程式與套件升級。

## 2022 年 11 月 8 日

v1 功能 **M100 版本**

Vertex AI Workbench 的 M100 版本包含下列內容：

- 已修正導致具備 GPU 的執行個體無法啟動的錯誤。
- 定期套件更新。
- 其他錯誤與顯示修正。
v1 修正 已修正伺服器端請求偽造 (SSRF) 漏洞。舊版受管理筆記本與使用者自管筆記本執行個體仍含有此漏洞。建議您將[資料遷移](https://docs.cloud.google.com/vertex-ai/docs/workbench/managed/migrate)至新的執行個體。

## 2022 年 10 月 25 日

v1beta1 重大變更 Notebooks API 的 `v1beta1` 版本預定不早於 2023 年 1 月 16 日移除。此日期之後，您必須使用 Notebooks API `v1` 管理 Vertex AI Workbench 資源。

## 2022 年 10 月 18 日

v1 功能 **M98 版本**

Vertex AI Workbench 受管理筆記本的 M98 版本包含下列內容：

- 已將 Go 從 1.16.5 升級至 1.19.2。
- 已將 R 從 4.1 升級至 4.2。
- 已將 JupyterLab 從 3.2 升級至 3.4。
- 其他錯誤修正與顯示修正。
- 已新增 BigQuery SQL 編輯器的修正，讓查詢可在非美國地區正確執行。
- 定期套件更新。

[進一步瞭解受管理筆記本版本](https://docs.cloud.google.com/vertex-ai/docs/workbench/managed/versions)。

## 2022 年 9 月 20 日

v1 功能 **M96 版本**

Vertex AI Workbench 受管理筆記本的 M96 版本包含下列內容：

- 已修正使用者無法儲存大型筆記本的問題。
- 已修正使用 JupyterLab 簡易介面時的顯示問題。
- 已改善切換硬體作業的逾時行為。
- 已改善服務帳戶無法存取執行階段時的錯誤訊息。
- 安全性修正。
- 定期套件更新與錯誤修正。

[進一步瞭解受管理筆記本版本](https://docs.cloud.google.com/vertex-ai/docs/workbench/managed/versions)。
v1 修正 已修正伺服器端請求偽造 (SSRF) 漏洞。舊版受管理筆記本與使用者自管筆記本執行個體仍含有此漏洞。建議您將[資料遷移](https://docs.cloud.google.com/vertex-ai/docs/workbench/managed/migrate)至新的執行個體。

## 2022 年 8 月 17 日

v1 與 v1beta1 功能 **M95 版本**

Vertex AI Workbench 受管理筆記本的 M95 版本包含下列內容：

- 已修正使用者嘗試存取 JupyterLab 時經常收到 502 錯誤的錯誤。
- 已修正以單一使用者模式開啟執行個體時，執行個體啟動速度變慢的錯誤。
- 已修正新增 GPU 後，受管理筆記本執行個體無法啟動的錯誤。
- 已修正 Serverless Spark 表單輸入的錯誤。
- 已改善建立 Serverless Spark 後的 ActivityLog 重新整理。
- 已修正與在 BigQuery 中顯示具體化檢視相關的錯誤。
- 已使用改善的 Google 專屬主題重新整理 JupyterLab 介面。
- 已修正與查看含有大量物件的 Cloud Storage 值區與資料夾相關的錯誤。
- 定期套件更新與錯誤修正。

[進一步瞭解受管理筆記本版本](https://docs.cloud.google.com/vertex-ai/docs/workbench/managed/versions)。

## 2022 年 5 月 27 日

v1 與 v1beta1 功能 **M93 版本**

Vertex AI Workbench 受管理筆記本的 M93 版本包含下列內容：
v1 與 v1beta1 修正
- 已修正導致核心無法在 Vertex AI Workbench 受管理筆記本中正常關閉的錯誤。

[進一步瞭解受管理筆記本版本](https://docs.cloud.google.com/vertex-ai/docs/workbench/managed/versions)。

## 2022 年 5 月 12 日

v1 與 v1beta1 功能 **M91 版本**

Vertex AI Workbench 受管理筆記本的 M91 版本包含下列內容：

- 現在支援透過 Logs Viewer 將記錄串流至消費者專案。
- 已新增 `net-tools` 套件。
- 定期套件更新與錯誤修正。
v1 與 v1beta1 修正
- 已修正使用 Dataproc Serverless Spark 與 VPC 對等互連時，導致 Spark 伺服器網路錯誤的問題。

[進一步瞭解受管理筆記本版本](https://docs.cloud.google.com/vertex-ai/docs/workbench/managed/versions)。

## 2022 年 4 月 6 日

v1 與 v1beta1 功能 [Vertex AI Workbench](https://docs.cloud.google.com/vertex-ai/docs/workbench) 已正式推出 ([GA](https://cloud.google.com/products#product-launch-stages))。Vertex AI Workbench 是適用於所有資料科學需求的單一筆記本介面，可讓您在 JupyterLab 內存取 BigQuery 資料與 Cloud Storage、在 Vertex AI 自訂訓練與 Spark 中執行筆記本程式碼、使用自訂容器、透過閒置逾時管理成本，並使用 VPC Service Controls 與客戶自管加密金鑰 (CMEK) 保護執行個體。

支援的功能包括：

- Google 代管執行個體與最新的 GPU 支援
- 受管理筆記本執行個體的[閒置關機](https://docs.cloud.google.com/vertex-ai/docs/workbench/managed/idle-shutdown)
- [自訂容器](https://docs.cloud.google.com/vertex-ai/docs/workbench/managed/custom-container)
- 終端使用者與服務帳戶驗證
- [BigQuery](https://docs.cloud.google.com/vertex-ai/docs/workbench/managed/bigquery) 與 [Cloud Storage](https://docs.cloud.google.com/vertex-ai/docs/workbench/managed/cloud-storage) 的原生外掛程式
- 筆記本內 Spark 連線至 Dataproc 叢集
- 透過 Vertex AI 自訂訓練與 Spark 上的[受管理筆記本執行器](https://docs.cloud.google.com/vertex-ai/docs/workbench/managed/executor)支援工作
- NGC 容器的一鍵部署
- VPC Service Controls
- [客戶自管加密金鑰 (CMEK)](https://docs.cloud.google.com/vertex-ai/docs/workbench/managed/cmek)
v1 與 v1beta1 功能 Vertex AI Workbench 受管理筆記本[執行器](https://docs.cloud.google.com/vertex-ai/docs/workbench/managed/executor)已正式推出 ([GA](https://cloud.google.com/products#product-launch-stages))。使用執行器可依排程或一次性執行筆記本檔案。您可以在執行作業中使用參數，針對每次執行進行特定變更。舉例來說，您可以指定不同的資料集、變更模型的學習率，或變更模型版本。詳情請參閱[使用執行器執行筆記本檔案](https://docs.cloud.google.com/vertex-ai/docs/workbench/managed/executor)。

## 2021 年 10 月 11 日

v1 與 v1beta1 功能 [Vertex AI Workbench](https://docs.cloud.google.com/vertex-ai/docs/workbench) 現已推出[預覽版](https://cloud.google.com/products#product-launch-stages)。Vertex AI Workbench 是適用於整個資料科學工作流程的筆記本式開發環境。
v1 與 v1beta1 公告 Notebooks 產品與所有現有的 Notebooks 執行個體，現已成為 Vertex AI Workbench 的一部分，稱為[使用者自管筆記本](https://docs.cloud.google.com/vertex-ai/docs/workbench/user-managed/introduction)。

## 2021 年 9 月 10 日

v1 與 v1beta1 變更 由於最近的變更，筆記本執行個體的指定服務帳戶必須具備 `iam.serviceAccounts.actAs` 權限，使用者才能繼續存取筆記本執行個體。提供筆記本執行個體存取權的 Google 內部反向代理伺服器，現在會在允許使用者存取 JupyterLab 網址之前，驗證此權限是否存在。此更新涵蓋的 JupyterLab 網址為：
`*.notebooks.googleusercontent.com`
此更新僅適用於**單一使用者**模式的筆記本執行個體，並會驗證指派的單一使用者是否有權在筆記本執行個體內執行程式碼。以服務帳戶或專案編輯者模式執行的筆記本執行個體，已透過反向代理伺服器執行此驗證。

## 2021 年 7 月 26 日

v1 與 v1beta1 變更 如果使用代理伺服器單一使用者模式，Notebooks API 現在會驗證指定的使用者（`proxy-user-mail`）是否對服務帳戶具備服務帳戶權限。此檢查會在執行個體建立與註冊期間執行。

## 2021 年 6 月 18 日

v1 功能 支援 Compute 預約。Notebooks API 允許在建立執行個體期間使用 Compute 預約。

## 2021 年 3 月 26 日

v1 功能 跨專案服務帳戶現已支援使用者自管筆記本。

## 2021 年 3 月 4 日

v1 變更 新的 Notebooks 執行個體會為 VM 映像檔（`goog-caip-notebook`）與磁碟區（`goog-caip-notebook-volume`）新增標籤。

## 2021 年 2 月 1 日

v1 功能 Notebooks [Terraform 模組](https://registry.terraform.io/providers/hashicorp/google/latest/docs/resources/notebooks_instance)支援 Notebooks API v1

## 2021 年 1 月 23 日

v1 功能 Notebooks API 支援 [Shielded VM 設定](https://cloud.google.com/security/products/shielded-vm)。
v1 公告 Notebooks 的 VPC-SC（現稱為使用者自管筆記本）現已[正式推出](https://cloud.google.com/products#product-launch-stages)。

## 2020 年 9 月 21 日

v1 功能 AI Platform Notebooks（現稱為使用者自管筆記本）API 現已[正式推出](https://cloud.google.com/products#product-launch-stages)。API 現在包含 [isUpgradable](https://docs.cloud.google.com/ai-platform/notebooks/docs/reference/rest/v1/projects.locations.instances/isUpgradeable) 端點，並為透過 API 建立的筆記本執行個體新增手動與自動升級功能。
v1 功能 [AI Platform Notebooks 的 Cloud Audit Logging](https://docs.cloud.google.com/vertex-ai/docs/workbench/user-managed/audit-logging)（現稱為使用者自管筆記本）現已[正式推出](https://cloud.google.com/products#product-launch-stages)。

[AI Platform Notebooks 的精細 IAM 權限](https://docs.cloud.google.com/vertex-ai/docs/workbench/user-managed/iam)（現稱為使用者自管筆記本）現已[正式推出](https://cloud.google.com/products#product-launch-stages)。

AI Platform Notebooks 現在支援 [E2 機器類型](https://docs.cloud.google.com/compute/docs/machine-types#e2_machine_types)。

已新增下列新區域：

- `europe-west2` (London, UK)
- `europe-west3` (Frankfurt, Germany)
- `europe-west6` (Zürich, Switzerland)

## 2020 年 3 月 31 日

v1beta1 功能 AI Platform Notebooks（現稱使用者自管筆記本）現已[正式推出](https://cloud.google.com/products#product-launch-stages)。AI Platform Notebooks 的部分整合與特定功能仍處於 Beta 版，例如 [Virtual Private Cloud Service Controls](https://docs.cloud.google.com/ai-platform/notebooks/docs/service-perimeter)、[身分與存取權管理 (IAM)](https://docs.cloud.google.com/ai-platform/notebooks/docs/iam) 角色，以及 [AI Platform Notebooks API](https://docs.cloud.google.com/ai-platform/notebooks/docs/reference/rest)。

## 2020 年 2 月 4 日

v1beta1 功能 [VPC Service Controls](https://docs.cloud.google.com/vpc-service-controls/docs/overview.md.txt) 現在支援 AI Platform Notebooks。瞭解[如何在服務邊界內使用筆記本執行個體](https://docs.cloud.google.com/ai-platform/notebooks/docs/service-perimeter)。此功能處於 [Beta 版](https://cloud.google.com/products/#product-launch-stages)。

## 2020 年 2 月 3 日

v1beta1 功能 AI Platform Notebooks 現在支援 Access Transparency。Access Transparency 會向您提供 Google 員工存取您的資料時所採取動作的記錄。如要進一步瞭解 Access Transparency，請參閱 [Access Transparency 總覽](https://docs.cloud.google.com/assured-workloads/access-transparency/docs/overview)。

## 2019 年 9 月 12 日

v1 功能 您現在可以使用客戶自管加密金鑰 (CMEK) 保護 AI Platform Notebooks（現稱為使用者自管筆記本）VM 執行個體的開機磁碟。AI Platform Notebooks 中的 CMEK 已正式推出。詳情請參閱[使用客戶自管加密金鑰 (CMEK)](https://docs.cloud.google.com/vertex-ai/docs/workbench/user-managed/cmek)。

## 2019 年 9 月 9 日

v1beta1 功能 AI Platform Notebooks 現在提供更多方式，可自訂網路設定、加密筆記本內容，以及授予筆記本執行個體的存取權。您可以在[建立筆記本](https://docs.cloud.google.com/ai-platform/notebooks/docs/create-new#create-with-options)時使用這些選項。
v1beta1 功能 現在您可以使用自訂容器實作 AI Platform Notebooks。使用 [Deep Learning Containers 映像檔](https://docs.cloud.google.com/ai-platform/deep-learning-containers/docs/choosing-container#choose_a_container_image_type)或[建立您自己的衍生容器](https://docs.cloud.google.com/ai-platform/deep-learning-containers/docs/derivative-container)，然後[使用自訂容器建立新的筆記本執行個體](https://docs.cloud.google.com/ai-platform/notebooks/docs/custom-container)。

## 2019 年 7 月 12 日

v1beta1 變更 R 已升級至 3.6 版。

R 筆記本不再依賴 Conda 環境。

## 2019 年 6 月 3 日

v1beta1 功能 您現在可以建立已安裝 R 與核心 R 套件的 AI Platform Notebooks 執行個體。瞭解[如何安裝 R 相依元件](https://docs.cloud.google.com/ai-platform/notebooks/docs/dependencies)，並參閱[在 AI Platform Notebooks 中搭配 BigQuery 使用 R](https://docs.cloud.google.com/ai-platform/notebooks/docs/use-r-bigquery) 與[在同一筆記本中使用 R 與 Python](https://docs.cloud.google.com/ai-platform/notebooks/docs/r-python-same-notebook) 的指南。

## 2019 年 3 月 1 日

v1beta1 功能 [AI Platform Notebooks](https://docs.cloud.google.com/ai-platform/notebooks/docs/overview) 現已推出 Beta 版。AI Platform Notebooks 可讓您建立及管理 VM 執行個體，這些執行個體已預先封裝 [JupyterLab](https://jupyterlab.readthedocs.io/en/stable/getting_started/overview.html) 與一套深度學習軟體。

請參閱 [AI Platform Notebooks 總覽](https://docs.cloud.google.com/ai-platform/notebooks/docs/overview)與[建立新的筆記本執行個體指南](https://docs.cloud.google.com/ai-platform/notebooks/docs/create-new)，以進一步瞭解。
