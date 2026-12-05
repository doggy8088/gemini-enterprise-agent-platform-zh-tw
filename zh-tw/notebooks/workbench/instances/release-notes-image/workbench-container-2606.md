---
title: "workbench-container-2606 版本說明"
original_title: "workbench-container-2606 release notes"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/release-notes-image/workbench-container-2606"
lastmod: "2026-12-04T06:09:19+00:00"
---

本頁記錄 Agent Platform Workbench 的 `workbench-container-2606` 映像檔系列（Python 3.12）的映像檔版本。每個項目列出已發布的映像檔版本及其包含的變更。

<br />

如需瞭解版本編號方案與生命週期日期，請參閱
[映像檔版本編號與生命週期](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/image-versioning.md.txt)。
如需瞭解與特定映像檔無關的產品層級更新，請參閱
[Agent Platform Workbench 版本說明](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/release-notes.md.txt)。


您可以在 [Google Cloud](https://docs.cloud.google.com/release-notes.md.txt) 頁面查看所有 Google Cloud 的最新產品更新、在 [Google Cloud 主控台](https://console.cloud.google.com/release-notes) 中瀏覽並篩選所有版本說明，或在 [BigQuery](https://console.cloud.google.com/bigquery?p=bigquery-public-data&d=google_cloud_release_notes&t=release_notes&page=table) 中以程式化方式存取版本說明。

## 2026 年 11 月 16 日

變更

### 20261115.00_p0 版本

變更 已安裝上游相依元件的最新套件。
變更 JupyterLab 擴充功能設定現在會在映像檔建置時預先準備，因此使用未修改容器映像檔搭配 JupyterLab 4（預設）的 Workbench 執行個體，重新啟動速度更快。

## 2026 年 11 月 2 日

變更

### 20261101.00_p0 版本

變更 已安裝上游相依元件的最新套件。
安全性 已將容器主機升級至最新的 Container-Optimized OS LTS 版本，並以最新的作業系統、Go 與 containerd 安全性修正為基礎重新建置。
安全性 已更新 CA 憑證設定。

## 2026 年 10 月 26 日

變更

### 20261025.00_p0 版本

變更 已安裝上游相依元件的最新套件。
安全性 已處理內含套件中多個已回報的安全性弱點。
安全性 已將 certifi、pip 與 conda ca-certificates 更新至最新版本。

## 2026 年 10 月 19 日

變更

### 20261018.00_p0 版本

變更 已安裝上游相依元件的最新套件。
修正 已修正 Jupyter Server 終端機設定可能會覆寫 Dataproc 外掛程式伺服器擴充功能設定，或在容器啟動時無法套用終端機停用設定的問題。

## 2026 年 10 月 12 日

變更

### 20261011.00_p0 版本

變更 已安裝上游相依元件的最新套件。
修正 已修正 gcloud 與 gsutil 因 pyOpenSSL 和 cryptography 版本不符，而在 OpenSSL.crypto 中發生 AttributeError 且無法載入的問題。

## 2026 年 10 月 5 日

變更

### 20261004.00_p0 版本

變更 已安裝上游相依元件的最新套件。
變更 BigQuery JupyterLab 外掛程式現在可獨立於 Dataproc 外掛程式啟用：預設為啟用，可使用新的 disable-bigquery 執行個體中繼資料鍵停用，而 disable-mixer 現在僅控制 Dataproc 外掛程式。

## 2026 年 9 月 28 日

變更

### 20260927.00_p0 版本

變更 已安裝上游相依元件的最新套件。
安全性 大量安全性修補程式，修復 Workbench 自訂容器映像檔中的重大與高度嚴重性 CVE。

## 2026 年 9 月 21 日

變更

### 20260920.00_p0 版本

變更 已安裝上游相依元件的最新套件。
功能 JupyterLab 現在會將用戶端記錄（主控台錯誤、未攔截的例外狀況、未處理的 Promise 拒絕，以及失敗的網路請求）轉送至執行個體後端，並顯示於 Cloud Logging 中，方便除錯。

## 2026 年 9 月 13 日

變更

### 20260913.00_p0 版本

變更 已安裝上游相依元件的最新套件。
修正 已修正 %%bigquery 筆記本儲存格 magic，其在 JupyterLab 4 中會傳回錯誤而非查詢結果。

## 2026 年 8 月 30 日

變更

### 20260831.01_p0 版本

變更 已安裝上游相依元件的最新套件。
修正 在透過檔案瀏覽器掛接的 Cloud Storage 值區中工作時，終端機與檔案瀏覽器現在反應更迅速。針對不存在檔案的頻繁背景檢查現在會快取，而非重複查詢 Cloud Storage；先前這類檢查可能導致列出檔案或執行終端機指令等動作耗時數秒。
修正 透過檔案瀏覽器掛接的 Cloud Storage 值區，現在會在執行個體重新啟動或停止後再啟動時自動重新掛接。先前掛接的資料夾可能會殘留為空白且無法使用的目錄，必須手動移除並重新掛接。
變更 已不再安裝過時的
google-cloud-sdk 過渡套件。Google Cloud
CLI 本身維持不變；它原本就由 google-cloud-cli
套件提供。

## 2026 年 8 月 23 日

變更

### 20260823-2330-rc0 版本

變更 已安裝上游相依元件的最新套件。

## 2026 年 8 月 16 日

變更

### 20260816-2330-rc0 版本

變更 已將 CUDA 基礎映像檔從 12.8.1 更新至 12.9.2（CUDA 12.9、cuDNN 9.10）。這是 CUDA 12 的次要更新，與先前的映像檔二進位相容，同時也修復了內含 NVIDIA 效能分析元件中的已知弱點。
安全性 已將內含的 Ruby gem rexml 與 net-imap 更新至已修補的版本，修復已知弱點。
已淘汰 已從 Python 3.12 自訂容器中移除 JupyterLab 3 環境；JupyterLab 4 現在是唯一的 JupyterLab 環境，且一律使用。Python 3.10 映像檔不受影響。
安全性 已將 aiohttp、joblib 與 cryptography 更新至已修補的版本，修復已知弱點，包括 CVE-2022-21797 與 CVE-2025-69223。
變更 已安裝上游相依元件的最新套件。

## 2026 年 8 月 9 日

變更 已安裝上游相依元件的最新套件。
變更

### 20260809-2330-rc0 版本

修正 已修正 Git 面板中呈灰色停用的按鈕，該問題是因 Jupyter Lab 的 Git 外掛程式 0.54.0 版所引入。

## 2026 年 8 月 2 日

變更

### 20260802-2330-rc0 版本

修正 已修正 JupyterLab UI 會無聲還原檔案變更並中斷核心的問題，原因是 Gemini CLI 的自動重新載入擴充功能。
變更 JupyterLab 的上次活動與自動重新載入擴充功能現在僅在設定 Gemini CLI 時才啟用，避免在其他情況下影響原生 JupyterLab UI。
變更 已安裝上游相依元件的最新套件。
修正 已修正因套件快取權限問題，可能導致無法在執行階段建立新的 `micromamba` 環境的錯誤。

## 2026 年 7 月 13 日

功能 **安全開機與 GPU 相容**

您現在可以在已連接 GPU 的 Agent Platform Workbench 執行個體上啟用安全開機。具備 GPU 的安全開機支援 `workbench-instances-2603`
VM 映像檔與 `workbench-container-2606` 自訂容器，這些映像檔包含
經安全開機簽署的 NVIDIA GPU 驅動程式，因此驅動程式可在安全開機下順利載入。詳情請參閱[建立執行個體](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/create)。

## 2026 年 6 月 30 日

功能 **適用於 Agent Platform Workbench 自訂容器的 Python 3.12 基礎容器**

除了預設的 Python 3.10 基礎容器外，您現在也可以使用 Python 3.12 基礎容器，為 Agent Platform Workbench 執行個體建構[自訂容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/create-custom-container.md.txt)。Python 3.12 標準與精簡版基礎容器位於下列 URI：

- `us-docker.pkg.dev/workbench-images/gcr.io/workbench-container-2606:latest`
- `us-docker.pkg.dev/workbench-images/gcr.io/workbench-container-slim-2606:latest`
