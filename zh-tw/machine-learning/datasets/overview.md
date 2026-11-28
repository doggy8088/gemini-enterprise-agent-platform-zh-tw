---
title: "資料集總覽"
original_title: "Overview"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/datasets/overview"
lastmod: "2026-11-20T00:25:30+00:00"
---

您可以使用受管理資料集，提供在 Gemini Enterprise Agent Platform 上訓練 AutoML 與自訂模型所用的來源資料。受管理資料集是 AutoML 的必要條件，自訂訓練則可選擇使用。

## 權限與存取控制

當您使用 Cloud Storage 值區中的資料建立資料集時，Agent Platform 需要存取該資料的權限。Agent Platform 會使用一個稱為 Service Agent 的特殊 Google 代管服務帳戶，安全地存取您的資料。如要進一步瞭解所需的角色以及 Service Agent 的運作方式，請參閱[使用 IAM 進行存取控制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/access-control.md.txt#service-agents)。

## 為 AutoML 模型建立受管理資料集

您可以使用 Google Cloud 主控台或 Agent Platform API，為訓練 AutoML 模型建立受管理資料集。具體操作方式會依資料類型與模型目標略有不同。請先從準備訓練資料開始。

### 圖片

瞭解如何為下列類型的圖片 AutoML 模型建立受管理資料集：

- [圖片分類模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/image-data/classification/prepare-data.md.txt)
- [圖片物件偵測模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/image-data/object-detection/prepare-data.md.txt)

### 表格

瞭解如何為下列類型的表格 AutoML 模型建立受管理資料集：

- [表格分類與迴歸模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/classification-regression/prepare-data.md.txt)
- [表格預測模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting/prepare-data.md.txt)

## 為自訂訓練模型建立受管理資料集

無論資料類型或模型目標為何，為訓練自訂模型建立受管理資料集的操作方式都相同。

詳情請參閱[使用受管理資料集](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/using-managed-datasets.md.txt)。

## 使用 Knowledge Catalog 查看受管理資料集

Knowledge Catalog 是一項全代管、可擴充的中繼資料管理服務，與 Agent Platform 整合，提供集中式的位置，讓您跨專案與區域搜尋資料集。

您可以使用 Knowledge Catalog 探索、瞭解資料，並透過面向（aspect）豐富資料內容。

如要進一步瞭解如何管理 Agent Platform 資源的中繼資料與面向，請參閱 [Knowledge Catalog](https://docs.cloud.google.com/dataplex/docs/catalog-overview) 中的[管理面向並豐富中繼資料](https://docs.cloud.google.com/dataplex/docs/enrich-entries-metadata)。
