---
title: "workbench-instances 版本說明"
original_title: "workbench-instances release notes"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/release-notes-image/workbench-instances"
lastmod: "2026-12-04T06:09:19+00:00"
---

本頁記錄 Agent Platform Workbench 的 `workbench-instances` 映像檔系列（Debian 11）的映像檔版本。每個項目列出已發布的映像檔版本及其包含的變更。

<br />

如需瞭解版本編號方案與生命週期日期，請參閱
[映像檔版本編號與生命週期](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/image-versioning.md.txt)。
如需瞭解與特定映像檔無關的產品層級更新，請參閱
[Agent Platform Workbench 版本說明](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/release-notes.md.txt)。


您可以在 [Google Cloud](https://docs.cloud.google.com/release-notes.md.txt) 頁面查看所有 Google Cloud 的最新產品更新、在 [Google Cloud 主控台](https://console.cloud.google.com/release-notes) 中瀏覽並篩選所有版本說明，或在 [BigQuery](https://console.cloud.google.com/bigquery?p=bigquery-public-data&d=google_cloud_release_notes&t=release_notes&page=table) 中以程式化方式存取版本說明。

## 2026 年 11 月 30 日

已淘汰

### 終止支援：2026 年 12 月 15 日

`workbench-instances`（Debian 11、Python 3.10）映像檔系列將於 2026 年 12 月 15 日終止支援。此後將不再收到新的映像檔版本、安全性更新（CVE）與錯誤修正。

現有執行個體將繼續執行，先前發布的 `workbench-instances` 映像檔也仍可使用。您仍可使用此系列中的特定映像檔版本建立執行個體，但不建議這麼做，因為這些映像檔不會再收到後續的安全性或錯誤修正。

如要繼續收到安全性更新與錯誤修正，請使用仍在支援中的映像檔系列建立新的執行個體，例如 `workbench-instances-2603`（Debian 12、Python 3.12）。如需瞭解詳情，請參閱[映像檔版本編號與生命週期](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/image-versioning)。

## 2026 年 11 月 15 日

變更

### M157 版本

變更 已安裝上游相依元件的最新套件。
已淘汰 已移除已淘汰的開放原始碼反向 Proxy 代理程式映像檔（gcr.io/inverting-proxy/agent）。執行個體一律執行目前的 Agent Platform Workbench Proxy 代理程式，且 new-proxy-agent-enabled 中繼資料鍵不再有任何作用。

## 2026 年 11 月 1 日

變更

### M155 版本

變更 已安裝上游相依元件的最新套件。
安全性 已更新 CA 憑證設定。
修正 閒置關機逾時的變更，現在無需重新啟動即可在執行中的執行個體上生效。先前執行個體在重新啟動前，仍可能在舊的逾時時間後停止。
修正 已修正暫時性中繼資料伺服器錯誤可能會延遲閒置關機，或導致閒置關機在執行個體重新啟動前無法運作的問題。

## 2026 年 10 月 20 日

變更

### M154 版本

變更 已安裝上游相依元件的最新套件。
修正 已修正 BigQuery 面板中的資料集與資料表搜尋功能，該功能有時無法傳回結果。根本原因是 Datacatalog API 已停用，改由 Dataplex API 取代。

## 2026 年 10 月 6 日

變更

### M153 版本

變更 已安裝上游相依元件的最新套件。

## 2026 年 10 月 4 日

變更

### M152 版本

變更 已安裝上游相依元件的最新套件。
變更 BigQuery JupyterLab 外掛程式現在可獨立於 Dataproc 外掛程式啟用：預設為啟用，可使用新的 disable-bigquery 執行個體中繼資料鍵停用，而 disable-mixer 現在僅控制 Dataproc 外掛程式。

## 2026 年 9 月 27 日

變更

### M151 版本

變更 已安裝上游相依元件的最新套件。
功能 JupyterLab 現在會將用戶端記錄（主控台錯誤、未攔截的例外狀況、未處理的 Promise 拒絕，以及失敗的網路請求）轉送至執行個體後端，並顯示於 Cloud Logging 中，方便除錯。

## 2026 年 9 月 14 日

變更

### M150 版本

變更 已安裝上游相依元件的最新套件。

## 2026 年 9 月 13 日

變更

### M149 版本

變更 已安裝上游相依元件的最新套件。
修正 已修正 %%bigquery 筆記本儲存格 magic，其在 JupyterLab 4 中會傳回錯誤而非查詢結果。

## 2026 年 8 月 30 日

變更

### M148 版本

變更 已安裝上游相依元件的最新套件。
修正 已修正筆記本儲存格及其輸出可能會意外遭到清除的問題。開啟的筆記本自動重新載入（可讓筆記本與磁碟上檔案的變更保持同步）現在僅在 Gemini CLI 使用期間執行，因此筆記本在其他時間不會再遭到覆寫。
修正 在透過檔案瀏覽器掛接的 Cloud Storage 值區中工作時，終端機與檔案瀏覽器現在反應更迅速。針對不存在檔案的頻繁背景檢查現在會快取，而非重複查詢 Cloud Storage；先前這類檢查可能導致列出檔案或執行終端機指令等動作耗時數秒。
修正 透過檔案瀏覽器掛接的 Cloud Storage 值區，現在會在執行個體重新啟動或停止後再啟動時自動重新掛接。先前掛接的資料夾可能會殘留為空白且無法使用的目錄，必須手動移除並重新掛接。
變更 Agent Platform Workbench 執行個體的內部代理程式現在會遵循安裝於主機 OS 上的自訂 CA 憑證（例如透過自訂 VM 映像檔安裝），修復 Google API 流量經由客戶管理的 Proxy 轉送時發生的 TLS 憑證驗證失敗問題。

## 2026 年 8 月 23 日

變更

### M147 版本

修正 排程筆記本執行作業現在會在執行使用者的憑證於執行期間中途失效時，回報其最終狀態，而非持續執行至執行逾時。
變更 已安裝上游相依元件的最新套件。

## 2026 年 8 月 16 日

變更

### M146 版本

變更 已安裝上游相依元件的最新套件。
修正 已修正 Git 面板中呈灰色停用的按鈕，該問題是因 Jupyter Lab 的 Git 外掛程式 0.54.0 版所引入。

## 2026 年 7 月 30 日

變更

### M145 版本

變更 已安裝上游相依元件的最新套件。
修正 已修正 JupyterLab Git 擴充功能的「Pull」與「Push」按鈕遭到停用的問題，方法是將 `jupyterlab-git` 固定於 0.53.0 版。
修正 已修正因套件快取權限問題，可能導致無法在執行階段建立新的 `micromamba` 環境的錯誤。
修正 Workbench 內部代理程式現在信任安裝於主機作業系統上的自訂與企業 CA 憑證，修復經由執行個體 Proxy 轉送的連線發生 TLS 憑證驗證失敗的問題。
修正 由啟動後指令碼建立的檔案現在由 `jupyter` 使用者擁有，且已設定 `git safe.directory`，讓 root 擁有的存放區可繼續運作。
修正 已修正 JupyterLab UI 會無聲還原檔案變更並中斷核心的問題，原因是 Gemini CLI 的自動重新載入擴充功能。
變更 JupyterLab 的上次活動與自動重新載入擴充功能現在僅在設定 Gemini CLI 時才啟用，避免在其他情況下影響原生 JupyterLab UI。

## 2026 年 7 月 13 日

變更

### M144 版本

變更 已安裝上游相依元件的最新套件。
修正 已修正可能導致 JupyterLab 在 GPU 執行個體上無法連線（HTTP 524）的競爭條件問題。

## 2026 年 6 月 23 日

變更

### M143 版本

變更 已安裝上游相依元件的最新套件。

## 2026 年 5 月 28 日

變更

### M142 版本

變更 已安裝上游相依元件的最新套件。
修正 已修正基礎環境中 pip 的可用性問題。
變更 已強化 JupyterLab 驗證設定。

## 2026 年 4 月 20 日

變更

### M141 版本

變更 已安裝上游相依元件的最新套件。
修正 已修正因 Proxy TLS 憑證輪替而導致的間歇性連線失敗問題。
變更 啟動後指令碼現在會在執行個體自動升級後重新執行。

## 2026 年 3 月 30 日

變更

### M140 版本

變更 **Gemini CLI 更新**：Gemini CLI 相依元件的次要更新。

## 2026 年 1 月 29 日

變更

### M139 版本

變更 已移除啟動指令碼對 `gs://dl-platform-public-configs` 的相依性。

## 2026 年 1 月 14 日

變更

### M138 版本

修正 已修正由啟動後指令碼啟動的 Daemon 處理程序（例如
gcsfuse 掛接）在指令碼執行完畢後無法持續存在的問題。

## 2025 年 12 月 10 日

變更

### M137 版本

修正 已修補指定自訂 Jupyter 使用者名稱時，`sudo` 會提示輸入密碼的問題。

## 2025 年 11 月 21 日

變更

### M136 版本

修正 已修補映像檔輸出顯示不正確的問題。

## 2025 年 11 月 17 日

變更

### M135 版本

修正 已修補使用者觸發的 OS 關機未回報至 Notebooks API 的問題。

## 2025 年 10 月 9 日

變更

### M134 版本

修正 已修補自訂筆記本指標回報（例如
`jupyterlab_kernels` 與 `docker_status metrics`）的迴歸問題。
變更 已將 Dataproc JupyterLab 外掛程式（`dataproc-jupyter-plugin`）更新至
0.1.92 版。
變更 使用 Google Cloud CLI 指令時，`project` 與 `region` 屬性會
預先設定。

## 2025 年 9 月 17 日

變更

### M133 版本

修正 已修補 Dataproc JupyterLab 外掛程式
（`dataproc-jupyter-plugin`）與已啟用終端使用者憑證的執行個體之間的不相容問題。

## 2025 年 8 月 29 日

變更

### M132 版本

變更 新的排程器 Jupyter 外掛程式（`scheduler-jupyter-plugin`）現在
已預先安裝於 Jupyterlab 4 環境中，同時支援 Cloud
Composer 與 Vertex AI 筆記本排程器。
變更 已將 Dataproc JupyterLab 外掛程式（`dataproc-jupyter-plugin`）更新至
0.1.90 版。
修正 已修補受管理終端使用者憑證功能（預覽版）相關的錯誤，解決列出 Dataproc 遠端核心時的不相容問題。
修正 已修補導致已停用 Proxy 存取的執行個體卡在佈建程序中的錯誤。
變更 已移除已封存的 Debian 11 backports 存放區，解決在執行個體內執行 `apt update` 時發生的問題。

## 2025 年 7 月 10 日

變更

### M131 版本

變更 已將 Dataproc JupyterLab 外掛程式更新至 0.1.89 版。

## 2025 年 6 月 26 日

變更

### M130 版本

變更 已將 Dataproc JupyterLab 外掛程式更新至 0.1.87 版。
功能 已新增 BigQuery JupyterLab 外掛程式 0.0.1 版。
變更 `GOOGLE_CLOUD_REGION` 環境變數現在預設為已設定。

## 2025 年 4 月 16 日

變更

### M129 版本

變更 已將 Dataproc JupyterLab 外掛程式更新至 0.1.85 版。

## 2025 年 3 月 12 日

變更

### M128 版本

變更 其他套件更新。

## 2025 年 1 月 16 日

變更

### M127 版本

修正 已修正使用已授權
ssh 金鑰時，與主目錄擁有權相關的問題。

## 2024 年 11 月 20 日

變更

### M126 版本

功能 [預覽版](https://cloud.google.com/products#product-launch-stages)：JupyterLab
4 以上版本現已適用於新的 Vertex AI Workbench 執行個體。如要試用，請在[建立執行個體](https://docs.cloud.google.com/vertex-ai/docs/workbench/instances/create#create)時選取
JupyterLab 4。
變更 已將 JupyterLab 升級至 3.6.8 版。

## 2024 年 9 月 26 日

變更

### M125 版本

功能 `bigframes` 1.9.0 現已適用於 TensorFlow 以外的所有環境。
修正 已修正 M124 引入的迴歸問題，該問題導致 Conda 遭到降級至
舊版。
修正 已修補執行個體未啟用 root 存取時，`adm` 與 `docker` 權限的弱點。

## 2024 年 8 月 8 日

變更

### M124 版本

修正 已修正當 Cloud Resource
Manager API 已關閉且 Dataproc 已啟用時，導致核心無法顯示的錯誤。
變更 Dataproc 上的 Spark 筆記本：Serverless Spark 執行階段範本建立
畫面現在提供易於使用的 UI，可設定資源配置、
自動調度與 GPU 設定。

## 2024 年 7 月 16 日

變更

### M123 版本

修正 已修正導致 Jupyter 使用者與
google-sudoers 之間權限衝突的錯誤。

## 2024 年 6 月 21 日

變更

### M122 版本

變更 已將 Nvidia 驅動程式更新至 550.90.07 版，以修復弱點。

## 2024 年 5 月 17 日

變更

### M121 版本

變更 已將 Nvidia 驅動程式更新至 550.54.15 版，以修正 Debian 11 映像檔將核心升級至
`linux-image-5.10.0-29-cloud-amd64` 後，Nvidia 驅動程式在啟動時無法安裝的問題。
變更 現在已安裝 `linux-headers-cloud-amd64` metapackage，以便在核心升級時更快重新編譯驅動程式。

## 2024 年 4 月 25 日

變更

### M120 版本

修正 已修正 `libcurl` 套件的次要錯誤。

## 2024 年 3 月 18 日

變更

### M118 版本

變更 已將 Nvidia 驅動程式更新至 R535 版。

## 2024 年 2 月 28 日

變更

### M117 版本

變更 已移除左側窗格中的 Cloud Storage 瀏覽器，改用現有的
**掛接共用儲存空間**按鈕。

## 2024 年 1 月 19 日

變更

### M115 版本

功能 已新增對 `venv` 核心的支援。

## 2023 年 11 月 16 日

變更

### M113 版本

功能 已將 Dataproc JupyterLab 外掛程式新增至 Vertex AI Workbench 執行個體。如要開始使用，請參閱[建立啟用 Dataproc 的執行個體](https://docs.cloud.google.com/vertex-ai/docs/workbench/instances/create-dataproc-enabled)。
變更 使用執行個體的 Google Cloud CLI 時，`gcloud config` 會預設為下列預設值：\* `project` 會設為您執行個體的專案。\* 您的運算區域會設為您執行個體的區域。\* 您的 Dataproc 區域會設為您執行個體的區域。
修正 已修正導致 Dataproc 核心無法運作的問題。
修正 已修正 CORS（跨來源資源共用）錯誤。

## 2023 年 9 月 14 日

變更

### M111 版本

變更 其他軟體更新。
