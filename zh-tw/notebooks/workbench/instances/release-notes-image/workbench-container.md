---
title: "Workbench 容器"
original_title: "Workbench Container"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/release-notes-image/workbench-container"
lastmod: "2026-12-04T06:09:19+00:00"
---

本頁記錄 Agent Platform Workbench `workbench-container` 映像檔系列（Python 3.10）的映像檔版本。每個項目會列出已發行的映像檔版本及其包含的變更。

<br />

如需瞭解版本編號方案與生命週期日期，請參閱[映像檔版本編號與生命週期](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/image-versioning.md.txt)。如需瞭解與映像檔無關的產品層級更新，請參閱[Agent Platform Workbench 版本資訊](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/release-notes.md.txt)。


您可以在 [Google Cloud](https://docs.cloud.google.com/release-notes.md.txt) 頁面查看所有 Google Cloud 的最新產品更新、在 [Google Cloud 主控台](https://console.cloud.google.com/release-notes)中瀏覽並篩選所有版本資訊，或在 [BigQuery](https://console.cloud.google.com/bigquery?p=bigquery-public-data&d=google_cloud_release_notes&t=release_notes&page=table) 中以程式設計方式存取版本資訊。

## 2026 年 11 月 30 日

已停用

### 支援終止：2026 年 12 月 15 日

`workbench-container`（Python 3.10）自訂容器基礎映像檔系列將於 2026 年 12 月 15 日終止支援。此後將不再收到新的映像檔版本、安全性更新（CVE）與錯誤修正。

現有執行個體將繼續執行，先前發布的 `workbench-container` 映像檔標籤仍可在 Artifact Registry 中取得。您仍可使用現有的映像檔標籤建置自訂容器，但不建議這麼做，因為這些映像檔不會再收到未來的安全性或錯誤修正。

如要繼續收到安全性更新與錯誤修正，請將衍生容器的 `FROM` 陳述式更新為仍在支援中的基礎映像檔系列（例如 `workbench-container-2606`（Python 3.12）），然後重新建置自訂容器。詳情請參閱[映像檔版本編號與生命週期](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/image-versioning)。

## 2026 年 11 月 15 日

變更

### 20261115-2230-rc0 版本

變更 已安裝上游相依元件的最新套件。
變更 JupyterLab 擴充功能設定現在會在映像檔建置時預先準備，因此使用未修改容器映像檔搭配 JupyterLab 4（預設值）的 Workbench 執行個體會更快重新啟動。

## 2026 年 11 月 1 日

變更

### 20261101-2230-rc0 版本

變更 已安裝上游相依元件的最新套件。
安全性 已更新 CA 憑證設定。
安全性 已將容器主機升級至最新的 Container-Optimized OS LTS 版本，並以最新的作業系統、Go 與 containerd 安全性修正為基礎重新建置。

## 2026 年 10 月 25 日

變更

### 20261025-2230-rc0 版本

變更 已安裝上游相依元件的最新套件。
安全性 已將 certifi、pip 與 conda ca-certificates 更新至最新版本。
修正 已修正 BigQuery 面板中的資料集與資料表搜尋問題，該搜尋有時無法傳回結果。根本原因在於 Datacatalog API 已停用，改由 Dataplex API 取代。
修正 已修正 Jupyter Server 終端機設定可能覆寫 Dataproc 外掛程式伺服器擴充功能設定，或在容器啟動時無法套用終端機停用設定的問題。
安全性 已處理綑綁套件中多個已通報的安全性弱點。

## 2026 年 10 月 13 日

變更

### 20261013-2230-rc0 版本

變更 已安裝上游相依元件的最新套件。

## 2026 年 10 月 11 日

變更

### 20261011-2230-rc0 版本

變更 已安裝上游相依元件的最新套件。
修正 已修正 gcloud 與 gsutil 因 pyOpenSSL 與 cryptography 之間的版本不相符，導致 OpenSSL.crypto 出現 AttributeError 而無法載入的問題。

## 2026 年 10 月 4 日

變更

### 20261004-2230-rc0 版本

變更 已安裝上游相依元件的最新套件。
變更 BigQuery JupyterLab 外掛程式現在已獨立於 Dataproc 外掛程式啟用：預設為啟用狀態，可使用新的 disable-bigquery 執行個體中繼資料鍵將其關閉，而 disable-mixer 現在僅控制 Dataproc 外掛程式。
安全性 大規模安全性修補程式，修正 Agent Platform Workbench 自訂容器映像檔中嚴重與高度嚴重性的 CVE。

## 2026 年 9 月 27 日

變更

### 20260927-1408-rc0 版本

變更 已安裝上游相依元件的最新套件。

## 2026 年 9 月 18 日

變更

### 20260918-2230-rc0 版本

變更 已安裝上游相依元件的最新套件。
功能 JupyterLab 現在會將用戶端記錄（主控台錯誤、未攔截的例外狀況、未處理的 Promise 拒絕，以及失敗的網路請求）轉送至執行個體後端，並顯示於 Cloud Logging 中，方便偵錯。

## 2026 年 9 月 13 日

變更

### 20260913-2230-rc0 版本

變更 已安裝上游相依元件的最新套件。
修正 已修正自訂容器中 `notebook-disable-nbconvert` 中繼資料旗標遭到忽略的問題。
變更 已不再安裝過時的 `google-cloud-sdk` 過渡套件。Google Cloud CLI 本身並未變更；它已由 `google-cloud-cli` 套件提供。
修正 已修正 `%%bigquery` 筆記本儲存格魔法，該魔法會傳回錯誤，而非在 JupyterLab 4 中傳回查詢結果。

## 2026 年 8 月 30 日

變更

### 20260830-2230-rc0 版本

變更 已安裝上游相依元件的最新套件。
修正 透過檔案瀏覽器掛載的 Cloud Storage 值區，現在會在執行個體重新啟動或停止後再啟動時自動重新掛載。先前掛載的資料夾可能會被留下來，成為必須手動移除並重新掛載的空白、無法使用的目錄。
修正 終端機與檔案瀏覽器在處理透過檔案瀏覽器掛載的 Cloud Storage 值區時，現在反應更快。系統現在會快取針對不存在檔案的頻繁背景檢查，而非重複查詢 Cloud Storage；先前這可能導致列出檔案或執行終端機指令等動作需要數秒時間。

## 2026 年 8 月 23 日

變更

### 20260823-2230-rc0 版本

變更 已安裝上游相依元件的最新套件。

## 2026 年 8 月 16 日

變更

### 20260816-2230-rc0 版本

變更 已安裝上游相依元件的最新套件。

## 2026 年 8 月 9 日

變更

### 20260809-2230-rc0 版本

變更 已安裝上游相依元件的最新套件。
修正 已修正 Git 面板的按鈕呈現灰色而遭到停用的問題，原因是 Jupyter Lab 的 Git 外掛程式 0.54.0 版引入的問題。

## 2026 年 8 月 2 日

變更

### 20260802-2230-rc0 版本

修正 已修正 JupyterLab UI 因 Gemini CLI 的自動重新載入擴充功能，導致檔案變更遭到無訊息還原並中斷核心的問題。
變更 JupyterLab 上次活動與自動重新載入擴充功能，現在僅在已設定 Gemini CLI 時才會啟用，避免在其他情況下影響原生 JupyterLab UI。
變更 已安裝上游相依元件的最新套件。
