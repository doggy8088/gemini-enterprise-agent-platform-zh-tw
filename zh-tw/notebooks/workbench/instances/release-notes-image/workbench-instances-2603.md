---
title: "workbench-instances-2603 版本說明"
original_title: "workbench-instances-2603 release notes"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/release-notes-image/workbench-instances-2603"
lastmod: "2026-12-04T06:09:19+00:00"
---

本頁記錄 Agent Platform Workbench 的 `workbench-instances-2603` 映像檔系列（Debian 12）的映像檔版本。每個項目列出已發布的映像檔版本及其包含的變更。

<br />

如需瞭解版本編號方案與生命週期日期，請參閱
[映像檔版本編號與生命週期](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/image-versioning.md.txt)。
如需瞭解與特定映像檔無關的產品層級更新，請參閱
[Agent Platform Workbench 版本說明](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/release-notes.md.txt)。


您可以在 [Google Cloud](https://docs.cloud.google.com/release-notes.md.txt) 頁面查看所有 Google Cloud 的最新產品更新、在 [Google Cloud 主控台](https://console.cloud.google.com/release-notes) 中瀏覽並篩選所有版本說明，或在 [BigQuery](https://console.cloud.google.com/bigquery?p=bigquery-public-data&d=google_cloud_release_notes&t=release_notes&page=table) 中以程式化方式存取版本說明。

## 2026 年 11 月 14 日

變更

### 20261114-2130-rc0 版本

變更 已安裝上游相依元件的最新套件。
已棄用 已移除已棄用的開放原始碼反向 Proxy 代理程式映像檔（gcr.io/inverting-proxy/agent）。執行個體一律執行目前的 Agent Platform Workbench Proxy 代理程式，且 new-proxy-agent-enabled 中繼資料鍵不再有任何作用。
安全性 已更新 Java CA 憑證儲存區。
修正 從 Turing 之前的 GPU（例如 NVIDIA V100）切換至 Turing 或更新 GPU（例如 NVIDIA T4）的執行個體，現在會在開機時切換回 CUDA 13，以及 PyTorch、torchvision 和 CuPy 的 CUDA 13 組建版本。此開機程序耗時較長，且需要網際網路連線。

## 2026 年 11 月 1 日

變更

### 20261101-2130-rc0 版本

變更 已安裝上游相依元件的最新套件。
安全性 已更新 CA 憑證設定。
修正 閒置關機逾時的變更，現在無需重新啟動即可在執行中的執行個體上生效。先前執行個體在重新啟動前，仍可能在舊的逾時時間後停止。
修正 已修正暫時性中繼資料伺服器錯誤可能會延遲閒置關機，或導致閒置關機在執行個體重新啟動前無法運作的問題。

## 2026 年 10 月 25 日

變更

### 20261025-2130-rc0 版本

變更 已安裝上游相依元件的最新套件。

## 2026 年 10 月 11 日

變更

### 20261011-2130-rc0 版本

變更 已安裝上游相依元件的最新套件。

## 2026 年 10 月 4 日

變更

### 20261004-2157-rc0 版本

變更 已安裝上游相依元件的最新套件。
修正 已預先安裝適用於 V100 等 Pre-Turing GPU 的 CUDA 驅動程式。
變更 BigQuery JupyterLab 外掛程式現在可獨立於 Dataproc 外掛程式啟用：預設為啟用，可使用新的 disable-bigquery 執行個體中繼資料鍵停用，而 disable-mixer 現在僅控制 Dataproc 外掛程式。

## 2026 年 9 月 27 日

變更

### 20260927-2130-rc0 版本

變更 已安裝上游相依元件的最新套件。

## 2026 年 9 月 18 日

變更

### 20260918-2130-rc0 版本

變更 已安裝上游相依元件的最新套件。
功能 JupyterLab 現在會將用戶端記錄（主控台錯誤、未攔截的例外狀況、未處理的 Promise 拒絕，以及失敗的網路請求）轉送至執行個體後端，並顯示於 Cloud Logging 中，方便除錯。

## 2026 年 9 月 13 日

變更

### 20260913-2130-rc0 版本

變更 已安裝上游相依元件的最新套件。
修正 已修正 %%bigquery 筆記本儲存格 magic，其在 JupyterLab 4 中會傳回錯誤而非查詢結果。

## 2026 年 8 月 30 日

變更

### 20260830-2154-rc1 版本

變更 已安裝上游相依元件的最新套件。
修正 已修正筆記本儲存格及其輸出可能會意外遭到清除的問題。開啟的筆記本自動重新載入（可讓筆記本與磁碟上檔案的變更保持同步）現在僅在 Gemini CLI 使用期間執行，因此筆記本在其他時間不會再遭到覆寫。
修正 透過檔案瀏覽器掛接的 Cloud Storage 值區，現在會在執行個體重新啟動或停止後再啟動時自動重新掛接。先前掛接的資料夾可能會殘留為空白且無法使用的目錄，必須手動移除並重新掛接。
修正 在透過檔案瀏覽器掛接的 Cloud Storage 值區中工作時，終端機與檔案瀏覽器現在反應更迅速。針對不存在檔案的頻繁背景檢查現在會快取，而非重複查詢 Cloud Storage；先前這類檢查可能導致列出檔案或執行終端機指令等動作耗時數秒。
變更 Agent Platform Workbench 執行個體的內部代理程式現在會遵循安裝於主機 OS 上的自訂 CA 憑證（例如透過自訂 VM 映像檔安裝），修復 Google API 流量經由客戶管理的 Proxy 轉送時發生的 TLS 憑證驗證失敗問題。

## 2026 年 8 月 23 日

變更

### 20260823-2130-rc0 版本

修正 排程筆記本執行作業現在會在執行使用者的憑證於執行期間中途失效時，回報其最終狀態，而非持續執行至執行逾時。
變更 已安裝上游相依元件的最新套件。

## 2026 年 8 月 16 日

變更

### 20260816-2130-rc0 版本

變更 已安裝上游相依元件的最新套件。

## 2026 年 8 月 9 日

變更

### 20260809-2130-rc0 版本

變更 已將 Workbench Debian 12 映像檔上的 NVIDIA GPU 驅動程式從 580.65.06 更新至 580.126.20，以相容於 Debian 12 6.1.0-52 核心。
變更 已安裝上游相依元件的最新套件。
修正 已修正 Git 面板中呈灰色停用的按鈕，該問題是因 Jupyter Lab 的 Git 外掛程式 0.54.0 版所引入。

## 2026 年 7 月 30 日

變更

### 20260730-2130-rc0 版本

變更 已安裝上游相依元件的最新套件。
修正 已修正 JupyterLab UI 會無聲還原檔案變更並中斷核心的問題，原因是 Gemini CLI 的自動重新載入擴充功能。
變更 JupyterLab 的上次活動與自動重新載入擴充功能現在僅在設定 Gemini CLI 時才啟用，避免在其他情況下影響原生 JupyterLab UI。
修正 已修正 JupyterLab Git 擴充功能的「Pull」與「Push」按鈕遭到停用的問題，方法是將 `jupyterlab-git` 固定於 0.53.0 版。
修正 已修正因套件快取權限問題，可能導致無法在執行階段建立新的 `micromamba` 環境的錯誤。
修正 Workbench 內部代理程式現在信任安裝於主機作業系統上的自訂與企業 CA 憑證，修復經由執行個體 Proxy 轉送的連線發生 TLS 憑證驗證失敗的問題。
修正 由啟動後指令碼建立的檔案現在由 `jupyter` 使用者擁有，且已設定 `git safe.directory`，讓 root 擁有的存放區可繼續運作。
變更 JupyterLab 的上次活動與自動重新載入擴充功能現在僅在設定 Gemini CLI 時才啟用，避免在其他情況下影響原生 JupyterLab UI。

## 2026 年 7 月 13 日

變更

### 20260712-2130-rc0 版本

變更 已安裝上游相依元件的最新套件。
修正 已修正 cupy 安裝損壞的問題。
功能 **安全開機與 GPU 相容**

您現在可以在已連接 GPU 的 Agent Platform Workbench 執行個體上啟用安全開機。具備 GPU 的安全開機支援 `workbench-instances-2603`
VM 映像檔與 `workbench-container-2606` 自訂容器，這些映像檔包含
經安全開機簽署的 NVIDIA GPU 驅動程式，因此驅動程式可在安全開機下順利載入。詳情請參閱[建立執行個體](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/create)。

## 2026 年 7 月 6 日

變更

### 20260701-2130-rc0 版本

變更 已安裝上游相依元件的最新套件。
修正 已修正可能導致 JupyterLab 在 GPU 執行個體上無法連線（HTTP 524）的競爭條件問題。
修正 已修正長時間執行的請求（例如串流或長輪詢連線）可能在約 60 秒後遭到終止的問題。

## 2026 年 6 月 29 日

變更

### 20260628-2130-rc0 版本

變更 已安裝上游相依元件的最新套件。
功能 已將 TensorFlow 與 PyTorch 套件安裝至預設核心。

## 2026 年 6 月 24 日

變更

### 20260624-1604-rc0 版本

變更 已安裝上游相依元件的最新套件。
修正 已修正 Dataproc 外掛程式載入失敗時，筆記本核心可能無法使用的問題。

## 2026 年 6 月 23 日

變更

### 20260622-2130-rc0 版本

變更 已安裝上游相依元件的最新套件。
修正 已修正啟動器中出現重複「Python 3 (ipykernel)」核心的問題。

## 2026 年 6 月 1 日

變更

### 20260531-2130-rc0 版本

變更 已安裝上游相依元件的最新套件。

## 2026 年 5 月 25 日

變更

### 20260524-2130-rc0 版本

變更 已安裝上游相依元件的最新套件。
修正 已修正 JupyterLab 伺服器設定中的 Python 3.12 相容性問題。
變更 已強化 JupyterLab 驗證設定。

## 2026 年 5 月 11 日

變更

### 20260510-2130-rc0 版本

變更 已安裝上游相依元件的最新套件。

## 2026 年 5 月 4 日

變更

### 20260503-2130-rc0 版本

變更 已安裝上游相依元件的最新套件。
變更 已透過使用建議的 metadata.google.internal 名稱，提升 Debian 12 上中繼資料伺服器解析的可靠性。

## 2026 年 4 月 27 日

變更

### 20260426-2130-rc0 版本

變更 已安裝上游相依元件的最新套件。

## 2026 年 4 月 20 日

變更

### 20260419-2130-rc0 版本

變更 已安裝上游相依元件的最新套件。
修正 已修正因 Proxy TLS 憑證輪替而導致的間歇性連線失敗問題。
變更 啟動後指令碼現在會在執行個體自動升級後重新執行。
