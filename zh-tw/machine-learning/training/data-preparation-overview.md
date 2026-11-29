---
title: "資料準備總覽"
original_title: "Data preparation overview"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/data-preparation-overview"
lastmod: "2026-11-20T00:25:09+00:00"
---

開發訓練資料有幾種選擇。

<br />

- [Cloud Storage](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/data-preparation-overview.md.txt#cloud-storage-fuse)
- [Network File System](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/data-preparation-overview.md.txt#network-file-system)
- [受管理資料集](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/data-preparation-overview.md.txt#managed-dataset)
- [BigQuery](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/data-preparation-overview.md.txt#bigquery)

選擇哪一種方式取決於許多因素。

## 將 Cloud Storage 做為掛載檔案系統（Cloud Storage FUSE）

基於下列原因，您可以考慮將 Cloud Storage 做為掛載檔案系統（Cloud Storage FUSE）使用：

- 當訓練資料為非結構化資料，例如圖片、文字或影片時：Cloud Storage 天生適合儲存這類大型、通常各自獨立的檔案。
- 當訓練資料以 TFRecord 這類結構化格式儲存時：Cloud Storage 常用於儲存這些機器學習專用格式。
- 當您處理非常大的檔案時：Cloud Storage FUSE 會將資料串流傳輸至訓練工作，而不需要將整個檔案下載到複本。這可以加快大型資料集的資料載入速度與工作啟動時間。
- 當您執行分散式訓練時：Cloud Storage FUSE 為大型檔案的循序讀取提供高輸送量，這在多個工作站需要平行存取資料的分散式訓練情境中相當有幫助。
- 當您希望像存取本機檔案系統一樣方便地存取 Cloud Storage 資料，而不需要在訓練程式碼中明確進行 API 呼叫時。
- 當您的主要需求是可擴充的儲存空間，而不太在意大量小型檔案隨機存取的最低延遲時。

### Agent Platform 上的 Ray 專屬事項

- 您可以將資料儲存在 Cloud Storage 儲存桶中，Agent Platform 上的 Ray 可以存取這些儲存桶。
- Ray 可以直接從 Cloud Storage 讀取資料。例如，執行 [Spark on Ray](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/open-source/ray/run-spark-on-ray.md.txt) 時，您可以從 Cloud Storage 讀取檔案。
- Agent Platform 會使用 Cloud Storage FUSE，將 Cloud Storage 儲存桶掛載為 Ray 上訓練工作內的本機檔案系統。這可讓您的 Ray 應用程式使用標準檔案 I/O 操作，像存取本機磁碟上的資料一樣存取資料。
- 為了獲得最佳效能，建議您使用與 Ray 叢集相同區域的 Cloud Storage 儲存桶。

### 進一步瞭解

- [使用 Cloud Storage FUSE](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/cloud-storage-file-system.md.txt)

## Network File System (NFS) 共用

- 當您需要以極高的輸送量與低延遲存取遠端檔案，就像檔案儲存在本機一樣時。這對訓練期間某些資料類型或複雜的檔案互動可能很重要。
- 當您需要讓遠端檔案隨時可供運算叢集中的所有節點使用時，例如 Agent Platform 上的 Ray 叢集。
- 當您的應用程式受益於更標準的檔案系統介面，且相較於 Cloud Storage FUSE 可能具備更強的 POSIX 相容性時。
- 當您在虛擬私有雲內已有現成的 NFS 基礎架構想要使用時。
- 當您需要在多個工作或叢集之間共用檔案或目錄，並維持一致的低延遲存取，且偏好在檔案系統層級管理權限時。

### Agent Platform 上的 Ray 專屬事項

- 您可以將 NFS 共用掛載到 Agent Platform 上的 Ray 叢集，讓遠端檔案像本機檔案一樣可供存取。
- 這對共用檔案系統的高輸送量與低延遲存取很有幫助。
- 您可以在使用 Agent Platform SDK for Python 建立 Ray 叢集時設定 NFS 掛載，指定伺服器、路徑與掛載點。掛載完成後，您的 Ray 程式碼便可使用標準檔案操作讀寫這些 NFS 磁碟區。

### 進一步瞭解

- [使用 NFS 共用](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/train-nfs-share.md.txt)

## 受管理資料集

- 集中式資料管理與治理：受管理資料集提供集中位置，讓您在 Agent Platform 內整理與管理資料集。這有助於跨不同專案與實驗追蹤與治理您的資料資產。
- Gemini Enterprise Agent Platform 上的資料標註：您可以在受管理資料集內直接建立標註任務並管理註解集。
- 追蹤資料沿革：受管理資料集會自動追蹤資料到以其訓練的模型的沿革。這對於瞭解特定模型的資料來源，以及確保可重現性與治理至關重要。
- 比較自訂模型與 AutoML 模型：受管理資料集讓您可以使用相同的資料訓練自訂模型與 AutoML 模型。這有助於在相同資料集上直接比較兩者的效能，協助您為問題選擇最合適的方法。
- 產生資料統計資料與視覺化圖表：Agent Platform 可以自動為受管理資料集內的資料產生統計資料與視覺化圖表。這有助於探索性資料分析，並協助您瞭解資料的特性。
- 自動分割資料：當您在訓練管線中使用受管理資料集時，Agent Platform 可以根據指定的比例、篩選器、預先定義的分割或時間戳記，自動將資料分割為訓練集、驗證集與測試集。這可以簡化資料準備流程。
- 使用資料集版本：受管理資料集支援版本管理，讓您可以追蹤資料隨時間的變化，並在需要時回復到先前的版本。

### Gemini Enterprise Agent Platform 上的 Ray 專屬事項

- 如果您在利用 Ray 進行分散式訓練的 Agent Platform 訓練管線中使用受管理資料集，受管理資料集的資料會提供給訓練容器，您的 Ray 應用程式接著便可存取（如果資料集連結至這些來源，則透過掛載的 Cloud Storage 或 BigQuery 存取）。環境變數 `AIP_TRAINING_DATA_URI`、`AIP_VALIDATION_DATA_URI` 與 `AIP_TEST_DATA_URI` 會指向這些資料。

### 進一步瞭解

- [使用受管理資料集](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/using-managed-datasets.md.txt)

## BigQuery

- 當您連接 Agent Platform 元件內的資料時：許多 Agent Platform 工具與服務會直接與 BigQuery 整合。您可以從 JupyterLab 內查詢 BigQuery 中的資料。這可讓您直接與 BigQuery 資料互動，進行探索、視覺化與模型開發，而不需要將資料移至其他儲存系統。
- 當您建置訓練管線時：在 Agent Platform 中建置訓練管線時，您可以直接使用來自 BigQuery 的資料。例如，管線可以從 BigQuery 擷取資料、進行前置處理，然後訓練模型。
- 持續模型訓練管線：如要設定持續模型訓練，您可以根據新資料抵達 BigQuery 資料表來觸發管線執行。這可讓模型重新訓練自動化。您可以設定 Eventarc 觸發條件，在新的工作插入特定 BigQuery 資料表時啟動管線。
- 模型監控：BigQuery 可做為監控已部署模型特徵偏移與漂移的資料來源。就偏移偵測而言，您可以指定訓練資料集的 BigQuery URI。此外，BigQuery 也可以儲存來自線上推論端點的日誌，接著將其做為持續監控的資料來源。為此，您的 BigQuery 資料表最好有一個時間戳記欄位。
- BigQuery ML 整合：當您使用 BigQuery ML 以 SQL 建置機器學習模型時，可以使用 BigQuery 資料集。Agent Platform Workbench 可在筆記本環境中進行 BigQuery 資料的互動式探索分析，並使用 BigQuery ML。
- 資料探索與準備：在訓練之前，您可以使用 BigQuery 探索並視覺化資料。您也可以在將資料用於訓練之前，直接在 BigQuery 中使用 SQL 查詢執行資料轉換。
- 存取公開資料集：BigQuery 託管了許多公開資料集，例如 Chicago Taxi Trips 資料集，您可以隨時在 Agent Platform Workbench 中將其用於實驗與訓練。

### Gemini Enterprise Agent Platform 上的 Ray 專屬事項

- Gemini Enterprise Agent Platform 上的 Ray 具備直接從 BigQuery 讀取資料的功能。您可以在 Ray 任務中使用 Agent Platform SDK for Python 執行 BigQuery 查詢，並將結果具體化，以供 Ray 應用程式使用。
- 從 BigQuery 讀取資料時，請注意查詢回應大小上限為 10 GB。
- 您也可以使用 Agent Platform SDK for Python，將資料從 Ray 應用程式寫回 BigQuery。

### 進一步瞭解

- [Agent Platform 適用的 BigQuery 使用者](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/beginner/bqml.md.txt)
- [建置持續模型訓練管線](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/continuous-training-tutorial.md.txt)
- [在 Gemini Enterprise Agent Platform 上將 Ray 與 BigQuery 搭配使用](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/open-source/ray/bigquery-integration.md.txt)
