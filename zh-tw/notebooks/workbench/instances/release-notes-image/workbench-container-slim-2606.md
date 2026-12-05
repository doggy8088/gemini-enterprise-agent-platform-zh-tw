---
title: "workbench-container-slim-2606 版本說明"
original_title: "workbench-container-slim-2606 release notes"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/release-notes-image/workbench-container-slim-2606"
lastmod: "2026-12-04T06:09:19+00:00"
---

本頁記錄 Agent Platform Workbench 的 `workbench-container-slim-2606` 映像檔系列（精簡版與 Python 3.12）的映像檔版本。每個項目列出已發布的映像檔版本及其包含的變更。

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
變更 映像檔建置時，現在會預先準備 JupyterLab 擴充功能設定，因此使用未修改的容器映像檔搭配 JupyterLab 4（預設）的 Workbench 執行個體重新啟動的速度更快。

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

### 20260911.00_p0 版本

變更 已安裝上游相依元件的最新套件。
修正 已修正 %%bigquery 筆記本儲存格 magic，其在 JupyterLab 4 中會傳回錯誤而非查詢結果。

## 2026 年 8 月 30 日

變更

### 20260830-2330-rc0 版本

變更 已安裝上游相依元件的最新套件。

## 2026 年 8 月 23 日

變更

### 20260823-2330-rc0 版本

變更 已安裝上游相依元件的最新套件。

## 2026 年 8 月 16 日

變更

### 20260816-2330-rc0 版本

安全性 已將內含的 Ruby gem rexml 與 net-imap 更新至已修補的版本，修復已知弱點。
安全性 已將 aiohttp、joblib 與 cryptography 更新至已修補的版本，修復已知弱點，包括 CVE-2022-21797 與 CVE-2025-69223。
變更 已安裝上游相依元件的最新套件。

## 2026 年 8 月 9 日

變更 已安裝上游相依元件的最新套件。
變更

### 20260809-2330-rc0 版本

## 2026 年 8 月 2 日

變更

### 20260802-2330-rc0 版本

修正 已修正 JupyterLab UI 會無聲還原檔案變更並中斷核心的問題，原因是 Gemini CLI 的自動重新載入擴充功能。
變更 JupyterLab 的上次活動與自動重新載入擴充功能現在僅在設定 Gemini CLI 時才啟用，避免在其他情況下影響原生 JupyterLab UI。
變更 已安裝上游相依元件的最新套件。
修正 已修正因套件快取權限問題，可能導致無法在執行階段建立新的 `micromamba` 環境的錯誤。

## 2026 年 6 月 30 日

功能 **適用於 Agent Platform Workbench 自訂容器的 Python 3.12 基礎容器**

除了預設的 Python 3.10 基礎容器外，您現在也可以使用 Python 3.12 基礎容器，為 Agent Platform Workbench 執行個體建構[自訂容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/create-custom-container.md.txt)。Python 3.12 標準與精簡版基礎容器位於下列 URI：

- `us-docker.pkg.dev/workbench-images/gcr.io/workbench-container-2606:latest`
- `us-docker.pkg.dev/workbench-images/gcr.io/workbench-container-slim-2606:latest`
