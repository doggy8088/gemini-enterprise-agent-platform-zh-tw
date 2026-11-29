---
title: "Model Registry 簡介"
original_title: "Introduction"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-registry/introduction"
lastmod: "2026-11-20T00:24:58+00:00"
---

> [!NOTE]
> 如要查看 Model Registry 的入門範例，
> 請在下列任一環境中執行「Get started with 」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)在 Colab 中開啟](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/model_registry/get_started_with_model_registry.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)在 Colab Enterprise 中開啟](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fmodel_registry%2Fget_started_with_model_registry.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)在 Agent Platform Workbench 中開啟](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/vertex-ai-samples/main/notebooks/official/model_registry/get_started_with_model_registry.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/model_registry/get_started_with_model_registry.ipynb)

Gemini Enterprise Agent Platform 上的 Model Registry 是一個集中式存放庫，可用來管理機器學習模型的生命週期。

透過 Model Registry，您可以總覽模型，以便更好地整理、追蹤模型，並訓練新版本。

當您有想要部署的模型版本時，可以直接從登錄檔將模型指派給端點，或使用別名將模型部署到端點。

Model Registry 支援自訂模型以及所有 AutoML 資料類型——表格與影像。

Model Registry 也可以支援 BigQuery ML 模型。如果您有在 BigQuery ML 中訓練的模型，可以直接向 Model Registry 註冊，無須先從 BigQuery ML 匯出，也無須匯入 Model Registry。


在模型版本詳細資料頁面中，您可以評估模型、部署到端點、設定批次推論，以及查看特定的模型詳細資料。

Model Registry 提供簡單明瞭的介面，讓您管理和部署最優秀的模型到正式環境。

使用 Model Registry 有許多有效的工作流程。

請遵循以下指南，瞭解您可以在 Model Registry 中執行哪些操作，以及在模型訓練歷程的哪個階段執行。


- 將模型匯入 Model Registry。
- 建立新模型，並將模型版本指派預設別名，以備正式上線。
- 新增其他別名或標籤，協助您管理和整理模型與模型版本。
- 將模型部署到端點，以進行線上推論。
- 執行批次推論，並啟動模型評估管道。
- 查看模型詳細資料，並在模型詳細資料頁面查看成效指標。如要進一步瞭解如何將 BigQuery ML 模型與 Gemini Enterprise Agent Platform 整合，請參閱 [BigQuery ML 說明文件。](https://docs.cloud.google.com/bigquery/docs/managing-models-vertex.md.txt)

## 使用 Knowledge Catalog 搜尋與探索模型

Knowledge Catalog 是一個用於儲存、管理及存取中繼資料的平台。Knowledge Catalog 提供一種方式，讓您跨專案與區域搜尋 Agent Platform 模型。

詳情請參閱 [Knowledge Catalog 中的資料目錄管理簡介](https://docs.cloud.google.com/dataplex/docs/catalog-overview)。

## 後續步驟

如要開始使用 Model Registry，請參閱：

- [將模型匯入 Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-registry/import-model.md.txt)
- [使用 Model Registry 進行模型版本管理](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-registry/versioning.md.txt)
- [如何使用模型版本別名](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-registry/model-alias.md.txt)
- [在 Model Registry 中複製模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-registry/copy-model.md.txt)
