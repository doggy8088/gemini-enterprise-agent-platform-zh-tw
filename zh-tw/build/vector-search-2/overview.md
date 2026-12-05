---
title: "總覽"
original_title: "Overview"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/overview"
lastmod: "2026-12-04T20:44:42+00:00"
---

> [!NOTE]
> 如需查看 Vector Search 2.0 的範例，
> 請在下列任一環境中執行「Vector Search 2.0 Quickstart」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)Open in Colab](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/embeddings/vector-search-2-intro.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)Open in Colab Enterprise](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fembeddings%2Fvector-search-2-intro.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)Open
> in Agent Platform Workbench](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/generative-ai/main/embeddings/vector-search-2-intro.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)View on GitHub](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/embeddings/vector-search-2-intro.ipynb)

> [!NOTE]
> **注意：** Agent Retrieval 支援 VPC Service Controls。如需 VPC Service Controls 的詳細資訊，請參閱 [VPC Service Controls 文件](https://docs.cloud.google.com/vpc-service-controls/docs/overview.md.txt)。

Agent Retrieval（前身為 Vector Search 2.0）是 Google Cloud 的一項產品，從根本開始設計，
是一款可自我調整、完全代管、AI 原生的搜尋引擎。Google Cloud
現有的 Vector Search 是強大的近似最近鄰（ANN）
索引即服務系統，而 Agent Retrieval 將這個概念進一步發展為
完整的儲存與擷取系統。您不再以索引作為主要管理的資源，
而是改以 *Data Objects* 的 *Collections* 為操作對象。

這套搜尋引擎架構提供具備複寫能力、可擴充的儲存引擎，
讓 Agent Retrieval 成為您 AI 應用程式的單一整合資料來源，
無需再額外維護輔助資料儲存空間。

主要優勢包括：

- **對開發人員友善：** 透過直覺的用戶端程式庫，只需少量程式碼即可快速上手。系統會自動調整以維持高效能，並將底層基礎架構抽象化，您無需設定 VM 或副本。

- **快速上手與評估：** 建立 Collections、加入資料，即可迅速開始搜尋。

- **整合式資料儲存：** 在同一個地方依向量相似度與酬載資料儲存、擷取及篩選文件。

- **強大功能：** 使用內建模型自動填入嵌入欄位、以豐富的查詢功能探索資料、自備嵌入（BYOE），並快速建立索引以擴充效能。

- **簡化定價：** 彈性的定價提供兩種模式：適合較小工作負載的用量計價，以及追求最佳效能的資源計價。如需瞭解如何估算您的使用情境成本，請前往[定價估算](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/overview.md.txt#pricing)。

Agent Retrieval 延續了 Vector Search 1.0 的
[高效能與大規模擴充能力](https://cloud.google.com/blog/products/ai-machine-learning/build-fast-and-scalable-ai-applications-with-vertex-ai)，
讓您能無縫上手並輕鬆擴充。

## 概念

開始之前，先瞭解以下 Agent Retrieval 概念會很有幫助：

- [**Collection：**](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/collections/collections.md.txt) 一組相關 JSON 物件的容器，類似關聯式資料庫中的資料表。您可以在單一資料庫中建立多個 Collections。

- [**Data Object：**](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/data-objects/data-objects.md.txt) 儲存在 Collection 中的單一 JSON 物件。

- [**Collection schema：**](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/collections/collections.md.txt#collection_schema) 定義 Collection 中 Data Objects 的結構與限制，可設定為嚴格或寬鬆的結構定義驗證。

- **Collection Index：** 讓您能在 Collection 的 Data Objects 間進行高效率的近似最近鄰（ANN）搜尋。一個 Collection 可以有多個 Indexes，例如為 Data Objects 中的每個向量欄位各建立一個。

## 定價估算

[Agent Retrieval 定價與定價計算工具](https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing?e=48754805#agent-retrieval)：
Agent Retrieval 的定價包括用於託管已部署索引的虛擬機器成本，以及建立與更新索引的費用。即使是最低限度的設定（每月不到 100 美元），也能為中等規模的使用情境提供高輸送量。如需估算每月成本：

1. 前往 [Agent Platform Agent Retrieval 定價計算工具](https://cloud.google.com/products/calculator?e=48754805&dl=CjhDaVJtWkRGaU1UVXhOaTFoTm1aakxUUmpOREF0T0RBME1pMWhZamt4WmpGaU1HRTBOVGtRQVE9PRApGiRDOUY1MjA3My04MzZDLTRGRkYtOUMxMy04RjNFMjU5OUE4MEI)。
2. 更新設定，內容包括：
   - 描述您的 [Collection](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/collections/collections.md.txt#creating_a_collection)
   - 選擇搜尋方法：KNN 或 ANN
   - 部署（僅適用於 ANN 搜尋方法）
   - 每月流量
   - 資料擷取
3. 成本估算會在「Cost Details」窗格中更新。

## 支援的地區

支援下列地區：

- `asia-east1`
- `asia-northeast1`
- `asia-southeast1`
- `europe-north1`
- `europe-west2`
- `europe-west3`
- `europe-west4`
- `us-central1`
- `us-east1`
- `us-east4`
- `us-west1`
- `us-west4`

## 後續步驟

- 試用[互動式示範](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/try-it.md.txt)。
- 瞭解如何[建立 Collection](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/collections/collections.md.txt#creating_a_collection)。
