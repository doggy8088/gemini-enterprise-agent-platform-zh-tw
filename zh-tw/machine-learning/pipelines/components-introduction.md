---
title: "元件簡介"
original_title: "Components Introduction"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/components-introduction"
lastmod: "2026-11-20T00:24:58+00:00"
---

Google Cloud Pipeline Components (GCPC) SDK 提供一組預先建立的
Kubeflow Pipelines 元件，具備正式版品質、效能優異且易於使用。您可以使用 Google Cloud Pipeline Components 來定義及執行 Gemini Enterprise Agent Platform Pipelines 中的 ML
管線，以及其他符合 Kubeflow Pipelines 規範的 ML 管線執行後端。

舉例來說，您可以使用這些元件完成下列事項：

- 建立新的資料集，並將不同資料類型載入資料集 (圖片、表格、文字或影片)。
- 將資料從資料集匯出至 Cloud Storage。
- 使用 AutoML，以圖片、表格或影片資料訓練模型。
- 使用自訂容器或 Python 套件執行自訂訓練工作。
- 將現有模型上傳至 Gemini Enterprise Agent Platform，以進行批次預測。
- 建立新的端點，並將模型部署至該端點以進行線上預測。

此外，Google Cloud Pipeline Components 支援 Gemini Enterprise Agent Platform Pipelines 中的這些預先建立的元件，並提供下列優點：

- **更輕鬆的偵錯**：顯示從元件啟動的底層資源，簡化偵錯作業。
- **標準化構件類型**：提供一致的介面，可使用[標準構件類型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/artifact-types.md.txt)做為輸入與輸出。Vertex ML Metadata 會追蹤這些標準構件，讓您更輕鬆地分析管線構件的譜系。如要進一步瞭解構件譜系，請參閱[追蹤管線構件的譜系](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/lineage)。
- **使用計費標籤瞭解管線成本**：資源標籤會自動傳播至管線執行中由 Google Cloud Pipeline Components 產生的 Google Cloud 服務。請搭配使用計費標籤與 Cloud Billing 匯出至 BigQuery 的功能，查看管線執行的成本。如要進一步瞭解如何使用標籤瞭解管線執行的成本，請參閱[瞭解管線執行成本](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/understand-pipeline-cost-labels.md.txt)。如要進一步瞭解標籤如何從管線執行傳播至 Google Cloud Pipeline Components 產生的資源，請參閱 [Vertex AI Pipelines 的資源標籤](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/gcpc-label-propagation.md.txt)。
- **成本效益** ^\*^：Gemini Enterprise Agent Platform Pipelines 會啟動 Google Cloud 資源來執行這些元件，而不需要啟動容器，藉此最佳化這些元件的執行方式。這可降低啟動延遲，並降低忙碌等待容器的成本。

|---|---|
| \* | 這項功能僅適用於下列元件：- `CustomTrainingJobOp` - `WaitGcpResourcesOp` (適用於 Dataflow) - `DataflowPythonJobOp` |

## 後續步驟

- 查看所有[使用 Google Cloud SDK 的教學課程](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/notebooks.md.txt)。
- 在參考資料區段中進一步瞭解特定的 [Google Cloud Pipeline Components](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/gcpc-list.md.txt)。
- 參閱官方 [Google Cloud SDK 參考資料](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/index.html)。
- 參閱 [Kubeflow Pipelines SDK 存放區](https://github.com/kubeflow/pipelines/tree/master/components/google-cloud)中的 Google Cloud Pipeline Components 一節。
