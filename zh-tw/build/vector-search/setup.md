---
title: "設定"
original_title: "Setup"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/setup"
lastmod: "2026-11-20T00:25:24+00:00"
---

在開始使用 Vector Search 之前，您需要選擇嵌入模型、準備資料，並決定要使用的端點類型。本頁提供執行這些事項的相關資訊。

## 準備您的嵌入

若要使用 Vector Search，您需要先備妥嵌入。
如果您已經備妥嵌入，請直接前往[選擇端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/setup#choose-endpoint)。

若要建立嵌入，請執行下列步驟：

1. **選擇嵌入模型**：市面上有許多外部嵌入
   模型可供使用，各自提供不同的功能。

   Vector Search 支援稠密嵌入、稀疏嵌入，
   以及混合搜尋。混合搜尋會依照您為各
   嵌入類型指定的權重，使用稠密與
   稀疏嵌入。

   請依您的使用案例，選擇下列其中一種類型的模型：
   - **即開即用**：
     如果您想僅依文字或圖片本身的相關性，將文字與文字或文字與圖片進行語意比對。這是標準的使用案例，因此您
     不需要訓練或微調模型。[文字
     嵌入](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/get-text-embeddings)
     是此使用案例的建議選項。Agent Platform 使用
     稠密嵌入模型。

   - **自訂嵌入模型**：如果您想根據
     自己的資料或特定使用案例進行比對。

2. **準備您的資料**：清理並預先處理您的資料，
   確保其格式可供嵌入模型使用。

3. **若使用自訂模型，請訓練嵌入模型**：如果您選擇
   使用自訂嵌入模型（微調），您需要在自己的資料上訓練它。
   這可能是一道耗時的程序，取決於資料的規模與複雜度。
   如果您使用來自
   [Model Garden](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-garden/explore-models.md.txt) 的預先訓練模型，
   則可以略過此步驟。

4. **產生嵌入**：模型訓練完成後，使用它為您的資料產生
   嵌入。

## 選擇端點

建立索引後，您會將它部署到端點。如需更多資訊，請參閱[部署及管理公開索引
端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/deploy-index-public)與[在 VPC 網路中部署及管理
索引端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/deploy-index-vpc)。在
建立索引之前，先決定您需要哪一種端點會很有幫助。

您可以將查詢索引部署到下列其中一種端點：

- **公開端點**：如果您部署到公開端點，就不需要
  設定您的網路。公開網路的延遲略高，但
  設定速度較快且更容易維護。

- **私人端點**：如果您想使用 VPC，必須先
  設定網路。Vector Search 支援兩種類型的私人
  網路。

  - [VPC 網路對等互連連線](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/vpc.md.txt)
    可降低網路延遲。

  - [Private Service
    Connect](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/private-service-connect)
    可在屬於不同群組、團隊、專案或
    組織的 VPC 網路之間私下使用服務。

## 後續步驟

產生嵌入並決定索引的部署位置後，下一步是設定您的索引。

- 瞭解如何設定[輸入資料格式與結構](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/format-structure.md.txt)
- 瞭解如何使用[筆記本教學課程](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/notebooks.md.txt)建立 Vector Search 索引
- 瞭解如何[管理索引](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/create-manage-index.md.txt)
