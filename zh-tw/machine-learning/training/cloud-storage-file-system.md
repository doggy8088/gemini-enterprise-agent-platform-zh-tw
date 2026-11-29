---
title: "Cloud Storage 檔案系統"
original_title: "Cloud Storage file system"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/cloud-storage-file-system"
lastmod: "2026-11-20T00:25:38+00:00"
---

[Cloud Storage FUSE](https://docs.cloud.google.com/storage/docs/gcs-fuse) 可讓您將訓練資料載入 Cloud Storage 值區，並像掛載的檔案系統一樣，從 Gemini Enterprise Agent Platform 無伺服器訓練工作中存取這些資料。使用 Cloud Storage FUSE 有以下優點：

<br />

- 訓練資料會串流至您的訓練工作，而不是下載到複本，這可以在工作開始執行時加快資料載入與設定工作。
- 訓練工作可以大規模處理輸入與輸出，不需進行 API 呼叫、處理回應或與用戶端程式庫整合。
- Cloud Storage FUSE 為大型檔案循序讀取與分散式訓練情境提供高輸送量。

## 使用情境

在下列情況下，我們建議使用 Cloud Storage 儲存訓練資料：

- 您的訓練資料為非結構化資料，例如圖片、文字與影片。
- 您的訓練資料為 TFRecord 等格式的結構化資料。
- 您的訓練資料包含大型檔案，例如原始影片。
- 您使用分散式訓練。

## 運作方式

無伺服器訓練工作可以將您的 Cloud Storage 值區存取為根目錄 `/gcs` 的子目錄。例如，如果您的訓練資料位於 `gs://example-bucket/data.csv`，您可以從 Python 訓練應用程式讀取及寫入該值區，如下所示：

**從值區讀取**

```python
with open('/gcs/example-bucket/data.csv', 'r') as f:
  lines = f.readlines()
```

**寫入值區**

```python
with open('/gcs/example-bucket/epoch3.log', 'a') as f:
  f.write('success!\n')
```

## 值區存取權限

根據預設，無伺服器訓練工作可以使用 [Gemini Enterprise Agent Platform Custom Code Service Agent](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/access-control.md.txt#service-agents) 存取同一 Google Cloud 專案中的任何 Cloud Storage 值區。若要控制值區的存取權，您可以為工作指派[自訂服務帳戶](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/custom-service-account.md.txt)。在這種情況下，Cloud Storage 值區的存取權會根據與自訂服務帳戶的 Cloud Storage 角色相關聯的權限授與。

例如，如果您想讓無伺服器訓練工作擁有 Bucket-A 的讀寫存取權，但只有 Bucket-B 的讀取存取權，可以為工作指派具有以下角色的自訂服務帳戶：

- `roles/storage.objectAdmin`（適用於 Bucket-A）
- `roles/storage.objectViewer`（適用於 Bucket-B）

如果訓練工作嘗試寫入 Bucket-B，系統會傳回「permission denied」錯誤。

如需 Cloud Storage 角色的詳細資訊，請參閱 [Cloud Storage 的 IAM 角色](https://docs.cloud.google.com/storage/docs/access-control/iam-roles.md.txt)。

## 最佳做法

- 避免重新命名目錄。在 Cloud Storage FUSE 中，重新命名作業不是不可分割的作業。如果作業中斷，部分檔案會留在舊目錄中。
- 避免不必要地關閉 (`close()`) 或排清檔案 (`flush()`)。關閉或排清檔案會將檔案推送至 Cloud Storage，因而產生費用。

### 效能最佳化指南

若要在使用 Cloud Storage 做為檔案系統時獲得最佳讀取輸送量，建議遵循下列指南：

- 為減少在值區中查詢及開啟物件所造成的延遲，請將資料儲存在較大且較少的檔案中。
- 使用[分散式訓練](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/distributed-training.md.txt)，以最大化頻寬利用率。
- 快取經常存取的檔案，以改善讀取效能。詳情請參閱 [Cloud Storage FUSE 中的快取總覽](https://docs.cloud.google.com/storage/docs/gcsfuse-cache)。
- 使用本機儲存空間進行檢查點與記錄，而非使用 Cloud Storage。

## 限制

如需瞭解 Cloud Storage FUSE 的限制，包括 Cloud Storage FUSE 與 POSIX 檔案系統之間的差異，請參閱 [與 POSIX 檔案系統的限制與差異](https://docs.cloud.google.com/storage/docs/gcs-fuse#differences-and-limitations)。

## 使用 Cloud Storage FUSE

若要在無伺服器訓練中使用 Cloud Storage FUSE，請執行下列操作：

1. [建立 Cloud Storage 值區](https://docs.cloud.google.com/storage/docs/creating-buckets.md.txt)。請注意，無伺服器訓練不支援雙區域與多區域值區。
2. 將訓練資料上傳至值區。詳情請參閱 [關於物件上傳](https://docs.cloud.google.com/storage/docs/uploads.md.txt)。

   如需瞭解將資料傳輸至 Cloud Storage 的其他選項，請參閱 [資料傳輸選項](https://docs.cloud.google.com/storage-transfer/docs/transfer-options.md.txt)。
3. [安裝 Cloud Storage FUSE](https://docs.cloud.google.com/storage/docs/gcsfuse-install)。

4. [使用 Cloud Storage 檔案系統](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/cloud-storage-file-system.md.txt)。

## 後續步驟

- [查看 Cloud Storage FUSE 說明文件](https://docs.cloud.google.com/storage/docs/gcs-fuse)。
- [瞭解 Cloud Storage FUSE 定價](https://docs.cloud.google.com/storage/docs/gcs-fuse#charges)。
- [為在 Gemini Enterprise Agent Platform 上使用做好訓練應用程式的準備](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/code-requirements.md.txt)。
