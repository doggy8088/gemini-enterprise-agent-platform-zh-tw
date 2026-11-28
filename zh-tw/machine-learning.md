---
title: "機器學習"
original_title: "Machine Learning"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning"
lastmod: "2026-11-20T00:24:58+00:00"
---

Gemini Enterprise Agent Platform 提供一套完整的工具，協助您大規模建構、訓練與管理機器學習（ML）模型。無論您是使用 AutoML 快速取得高品質模型，還是以 TensorFlow、PyTorch 等熱門架構建立自訂模型，Agent Platform 都能將整個 ML 生命週期投入營運。

## 資料準備

在訓練模型之前，您需要先準備資料。Agent Platform 提供受管理的資料集，讓這個流程更簡單。

受管理的資料集可讓您提供訓練模型所需的來源資料。AutoML 必須使用受管理的資料集，自訂訓練則可選擇使用。您可以為不同資料類型建立資料集，包括圖片與表格資料。

如需更多資訊，請參閱[在 Gemini Enterprise Agent Platform 上建立受管理資料集總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/datasets/overview.md.txt)。

## 模型訓練

Agent Platform 提供受管理的訓練服務，協助您將大規模模型訓練投入營運。

您可以在 Google Cloud 基礎架構上執行以任何 ML 架構為基礎的訓練應用程式。Agent Platform 也整合支援 PyTorch、TensorFlow、scikit-learn 與 XGBoost 等熱門架構。

無伺服器訓練的主要優點包括：

- **全代管運算基礎架構**：訓練模型時無需佈建或管理伺服器。
- **高效能**：經過最佳化的訓練工作可提供更快的效能。
- **分散式訓練**：支援多節點分散式訓練，縮短時間並降低成本。
- **超參數最佳化**：自動找出模型的最佳參數值。

如需更多資訊，請參閱[無伺服器訓練總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/overview.md.txt)。

## 模型管理

訓練完成後，您可以在 Model Registry 中管理模型。

Model Registry 是集中式存放區，可讓您管理 ML 模型的生命週期。您可以在此追蹤模型版本、評估模型品質，並部署模型以提供推論服務。

如需更多資訊，請參閱 [Model Registry 簡介](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-registry/introduction.md.txt)。

## 後續步驟

- [建立受管理的資料集](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/datasets/overview.md.txt)。
- [探索訓練選項](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/overview.md.txt)。
- [瞭解 Model Registry](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-registry/introduction.md.txt)。
