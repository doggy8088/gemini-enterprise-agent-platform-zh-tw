---
title: "Python SDK 類別總覽"
original_title: "Python SDK class overview"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/python-sdk/python-sdk-class-overview"
lastmod: "2026-11-20T00:25:24+00:00"
---

資料科學家與機器學習 (ML) 開發人員會使用 Agent Platform SDK for Python，在自訂 ML 工作流程中建置、訓練及部署模型。這包括建立資料集與上傳資料、訓練 ML 模型、上傳並儲存模型、部署模型、執行批次預測工作，以及管理模型與端點。

Agent Platform SDK 也包含類別，可用來透過文字、程式碼、對話與文字嵌入基礎模型建立生成式 AI 解決方案。您可以使用這些類別產生文字、建立文字或程式碼聊天機器人、微調基礎模型，以及建立文字嵌入。文字嵌入是以向量形式表示的文字，可用來搜尋項目。如需進一步瞭解，請參閱 [Agent Platform SDK 語言模型類別](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/vertexai)。

您可以在 Gemini Enterprise Agent Platform 內代管的 JupyterLab 筆記本中使用 Agent Platform SDK for Python 來撰寫及執行程式碼。這些筆記本已預先安裝 ML 架構，例如 TensorFlow 與 PyTorch。您也可以使用其他筆記本，例如 Colab 筆記本，或使用任何支援 Python 的開發環境。

如果您想立即試用 Agent Platform SDK for Python，請參閱下列資源：

- [Agent Platform SDK for Python 簡介](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/python-sdk/use-python-sdk.md.txt)
- [Agent Platform SDK 參考](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.md.txt)
- [Agent Platform SDK 語言模型參考](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/vertexai)
- [使用 Gemini Enterprise Agent Platform 與 Python SDK 訓練模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/tabular-bq-prediction.md.txt)

Agent Platform SDK 包含許多類別，可協助您自動化資料擷取、訓練模型及取得預測。SDK 也包含類別，可協助您監控、評估及最佳化機器學習 (ML) 工作流程。這些類別大致可分為下列幾類：

- [資料類別](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/python-sdk/data-classes.md.txt)包含可處理結構化資料、非結構化資料與 Gemini Enterprise Agent Platform Feature Store 的類別。
- [訓練類別](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/python-sdk/training-classes.md.txt)包含可處理結構化與非結構化資料的 AutoML 訓練、自訂訓練、超參數訓練與管道訓練的類別。
- [模型類別](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/python-sdk/model-classes.md.txt)可處理模型與模型評估。
- [預測類別](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/python-sdk/prediction-classes.md.txt)可處理批次預測、線上預測與 Vector Search 預測。
- [追蹤類別](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/python-sdk/tracking-classes.md.txt)可處理 Gemini Enterprise Agent Platform ML Metadata、Experiments on Agent Platform 與 Vertex AI TensorBoard。
