---
title: "追蹤管線構件的譜系"
original_title: "Lineage"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/lineage"
lastmod: "2026-11-20T00:25:38+00:00"
---

使用 Agent Platform Pipelines 建立的每個管線執行都有數個相關的構件與參數，例如模型、資料集、管線範本與元件。管線構件的譜系包含促成其建立的因素，以及衍生自該構件的構件與中繼資料。例如，模型的譜系可能包含下列項目：

- 用來建立模型的訓練、測試與評估資料。

- 模型訓練期間使用的超參數。

- 訓練與評估流程記錄的中繼資料，例如模型的準確度。

- 衍生自這個模型的構件，例如批次預測的結果。

您可以使用這些中繼資料來協助回答下列問題：

- 為什麼某次管線執行產生的模型特別準確？

- 哪次管線執行產生了最準確的模型，訓練該模型時使用了哪些超參數？

- 視管線中的步驟而定，您或許可以回答系統治理問題。例如，您可以使用中繼資料來判斷模型在特定時間點的哪個版本處於正式環境。

如要查看及分析管線構件譜系，您可以使用 Vertex ML Metadata 或 Knowledge Catalog。

下表概述 Vertex ML Metadata 與 Knowledge Catalog 的差異：

| 功能 | Vertex ML Metadata | Knowledge Catalog |
|---|---|---|
| 擷取的管線中繼資料類型 | 管線執行產生的所有輸入與輸出構件。 | 可對應至 Knowledge Catalog 支援的完整名稱 (FQN) 的輸入與輸出構件，一般是透過使用 Google Cloud Pipeline Components。 |
| 地理位置 | 單一區域讀取。 | 全球讀取，也就是跨多個區域。 |
| 專案 | 單一專案讀取。 | 跨多個專案的機構層級讀取。 |
| 整合服務 | 與 Agent Platform Pipelines、Gemini Enterprise Agent Platform Experiments、Gemini Enterprise Agent Platform Model Registry 及 Datasets 整合。 | 與多項 Google Cloud 產品整合，例如 Gemini Enterprise Agent Platform、BigQuery、Managed Service for Apache Airflow 及 Managed Service for Apache Spark。 |
| 需要選擇加入嗎？ | 否，一律開啟。 | 每個專案需啟用 Data Lineage API 才能選擇加入。 |

## 將 Vertex ML Metadata 構件對應至 Knowledge Catalog

如要將 Vertex ML Metadata 構件對應至 Knowledge Catalog 中的 FQN，您需要執行下列操作：

- 建立 Agent Platform 模型與代管資料集時，請使用 Google Cloud Pipeline Components。

- 在 `metadata` 欄位中指定模型或代管資料集資源名稱時，請使用自訂結構定義標題（`google.VertexDataset` 或 `google.VertexModel`），如下列範例所示：

    {
      "name": "projects/example-project/locations/us-central1/metadataStores/default/artifacts/example-artifact",
      "displayName": "My dataset",
      "uri": "https://us-central1-aiplatform.googleapis.com/v1/projects/example-project/locations/us-central1/datasets/example-dataset",
       ...
      "schemaTitle": "google.VertexDataset",
      "schemaVersion": "0.0.1",
      "metadata": {
        "resourceName": "projects/example-project/locations/us-central1/datasets/example-dataset"
      }
    }

## 使用 Vertex ML Metadata 分析管線構件的譜系

使用 Agent Platform Pipelines 執行管線時，管線執行的構件與參數會使用 Vertex ML Metadata 儲存。Vertex ML Metadata 可讓您更輕鬆地分析管線構件的*譜系*，不必自行追蹤管線的中繼資料。

如果您是 Vertex ML Metadata 的新手，請參閱 [Vertex ML Metadata 簡介](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/ml-metadata/introduction)。

> [!NOTE]
> 如要查看逐步教學課程，瞭解如何分析 Agent Platform Pipelines 執行作業產生的構件與中繼資料，請參閱 [Using Vertex ML Metadata with Agent Platform Pipelines](https://codelabs.developers.google.com/vertex-mlmd-pipelines#0) 程式碼研究室。

請按照下列指示，使用 Vertex ML Metadata 查看管線構件的譜系圖：

1. 在 Google Cloud console 的 Gemini Enterprise Agent Platform 區段中，前往
   **Metadata** 頁面。

   [前往 Metadata](https://console.cloud.google.com/agent-platform/metadata)

   Metadata 頁面會列出已在
   **預設**中繼資料存放區中建立的構件。
2. 在 **區域** 下拉式清單中，選取建立執行所在的區域。

3. 點選構件的 **顯示名稱**，即可查看其譜系圖。

   隨即顯示靜態圖表，呈現屬於這個譜系圖的構件與執行作業。
4. 點選構件或執行作業，即可進一步瞭解。

## 使用 Knowledge Catalog 分析管線構件的譜系

Knowledge Catalog 會從 Google Cloud 資源探索中繼資料，包括模型、代管資料集等 Agent Platform Pipelines 構件，以及 Knowledge Catalog 中可探索的其他 Google Cloud 資源。您可以使用 Knowledge Catalog 的中繼資料搜尋功能探索這些構件，並查看其譜系圖。

如要進一步瞭解 Knowledge Catalog 的中繼資料搜尋功能，請參閱[在 Knowledge Catalog 中搜尋資源](https://docs.cloud.google.com/dataplex/docs/search-assets)。

請注意，Knowledge Catalog 不一定在所有支援 Agent Platform Pipelines 的區域都提供。如果您的區域不支援 Knowledge Catalog，請使用 Vertex ML Metadata。
[查看 Knowledge Catalog 支援的區域清單。](https://docs.cloud.google.com/dataplex/docs/locations)

請按照下列指示，在 Knowledge Catalog 中查看管線構件的譜系圖：

1. 如要在 Google Cloud console 中啟動 Knowledge Catalog 搜尋查詢，請前往 Knowledge Catalog 的 **搜尋** 頁面。

   [前往搜尋](https://console.cloud.google.com/dataplex/dp-search)
2. 使用篩選器搜尋構件。例如，您可以使用
   **資料類型** 篩選器指定構件類型，例如模型、資料集或 BigQuery 資料表。如要進一步瞭解，請參閱[在 Knowledge Catalog 中搜尋資源](https://docs.cloud.google.com/dataplex/docs/search-assets)。

   您也可以[在搜尋欄位中定義查詢](https://docs.cloud.google.com/dataplex/docs/search-syntax)。
3. 如要查看構件的譜系，請點選構件名稱，然後點選 **譜系** 分頁。

   在譜系圖上，Agent Platform 處理程序前面會顯示
   ![Agent Platform 譜系圖示](https://docs.cloud.google.com/static/dataplex/images/vertex-lineage-icon.png)。
   這些處理程序包括管線構件、管線元件與管線範本。
   - 如要查看處理程序的詳細資料，請在譜系圖中點選該處理程序。

     > [!NOTE]
     > **注意事項：**只有使用完整名稱 (FQN) 在 Knowledge Catalog 中編目的處理程序，才提供處理程序詳細資料。

   - 對於以管線執行中的管線工作為基礎的處理程序，您可以執行下列操作：

     - 在 **詳細資料** 分頁中點選 **在 Agent Platform 中開啟**，即可在 Agent Platform 中查看管線執行。如要查看管線執行的執行階段詳細資料（例如狀態、時間戳記與屬性），請點選 **更多**。如要在 Agent Platform 中查看管線執行，請點選 **在 Agent Platform 中開啟**。
   - 對於以管線範本為基礎的處理程序，您可以執行下列操作：

     - 在 **詳細資料** 分頁中點選 **在 Agent Platform 中開啟**，即可在 Agent Platform 中查看範本詳細資料。

     - 在 **執行** 分頁中查看管線執行中建立的管線工作清單。如要在 Agent Platform 中查看管線範本的詳細資料，請點選 **更多**，然後點選 **在 Agent Platform 中開啟**。

## 後續步驟

- 瞭解如何[執行管線](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/run-pipeline.md.txt)。
- 開始[視覺化及分析管線結果](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/visualize-pipeline)。
- 瞭解如何[建構機器學習管線](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/build-pipeline.md.txt)。
