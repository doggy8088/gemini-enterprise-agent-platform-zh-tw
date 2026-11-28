---
title: "Feature Store 總覽"
original_title: "Featurestore"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore"
lastmod: "2026-11-20T00:25:24+00:00"
---

在機器學習（ML）中，特徵是執行個體或實體的特性屬性，可用來訓練模型或進行線上預測。特徵是透過特徵工程技術，將原始 ML 資料轉換為可量測且可共用的屬性而產生，這類技術一般稱為*特徵轉換*。

*特徵管理*是指建立、維護、共用及供應儲存在集中位置或存放區中的 ML 特徵的流程。特徵管理讓特徵更容易重複用於訓練與重新訓練模型，縮短 AI 與 ML 部署的生命週期。

包含用於儲存、探索、共用及供應 ML 特徵的特徵管理服務的產品或服務，稱為*特徵商店（feature store）*。Gemini Enterprise Agent Platform 包含下列特徵商店服務：

- [Agent Platform Feature Store](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore.md.txt#vaifs)

本頁概述 Agent Platform Feature Store 的功能。

### Agent Platform Feature Store

Agent Platform Feature Store 提供一種新的特徵管理方式，讓您直接從 BigQuery 資料來源維護及供應特徵資料。在這種方式中，Vertex AI Feature Store 扮演中繼資料層的角色，為您在 BigQuery 中的特徵資料來源提供線上供應功能，讓您能根據該資料在線上供應特徵。您不需要將資料複製或匯入 Gemini Enterprise Agent Platform 中另設的離線商店。

Vertex AI Feature Store 與 Knowledge Catalog 整合，可追蹤特徵中繼資料。它也支援 embeddings，並可讓您執行向量相似度搜尋，找出最近鄰居。

Vertex AI Feature Store 已針對超低延遲供應最佳化，可讓您：

- 將離線特徵資料儲存及維護在 BigQuery 中，充分運用 BigQuery 的資料管理功能。

- 將特徵加入特徵登錄庫（Feature Registry），以共用及重複使用特徵。

- 使用 Bigtable 線上供應，以低延遲供應特徵供線上預測使用。

- 在 Knowledge Catalog 中追蹤特徵中繼資料。
