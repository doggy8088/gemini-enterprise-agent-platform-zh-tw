---
title: "介面簡介"
original_title: "Introduction Interfaces"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/introduction-interfaces"
lastmod: "2026-11-20T00:25:16+00:00"
---

本頁說明可用來與 Gemini Enterprise Agent Platform 互動的介面，以及何時應該使用這些介面。您可以將這些介面搭配使用於 Agent Platform 的其中一種[筆記本解決方案](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/notebook-solution.md.txt)。

Gemini Enterprise Agent Platform 的某些操作只能透過特定介面使用，因此在工作流程中，您可能需要在介面之間切換。例如，在 Gemini Enterprise Agent Platform 的 Experiments 中，您必須使用 API 將資料記錄到實驗執行中，但可以在主控台中查看結果。

### Console

Google Cloud console 是一個圖形使用者介面，可用來處理您的機器學習資源。

在 Google Cloud console 中，您可以管理您的 、模型、端點和工作。您也可以透過主控台存取其他 Google Cloud 服務，例如 Cloud Storage 和 BigQuery。

如果您偏好透過圖形使用者介面查看和管理 Gemini Enterprise Agent Platform 資源與視覺化內容，請使用 Google Cloud console。

如需更多資訊，請參閱 Gemini Enterprise Agent Platform 區段的 **Dashboard** 頁面：

[前往 Dashboard](https://console.cloud.google.com/agent-platform/)

### gcloud

[Google Cloud 命令列介面 (CLI)](https://docs.cloud.google.com/sdk/gcloud.md.txt) 是一組工具，可使用 `gcloud` 指令建立和管理 Google Cloud 資源。

如果您想從命令列或透過指令碼和其他自動化方式管理 Gemini Enterprise Agent Platform 資源，請使用 Google Cloud CLI。

如需更多資訊，請參閱 [Install the Google Cloud CLI](https://docs.cloud.google.com/sdk/docs/install) 以及 [`gcloud ai`](https://docs.cloud.google.com/sdk/gcloud/reference/ai.md.txt) 參考資料。

### Terraform

Terraform 是一種 (IaC) 工具，可用來為多項 Google Cloud 服務（包括 Gemini Enterprise Agent Platform）佈建基礎架構，例如資源和權限。

您可以在 Terraform 設定檔中定義 Google Cloud 專案的 Gemini Enterprise Agent Platform 資源和權限。接著，您可以使用 Terraform 將設定套用至專案，方法是建立新的資源並更新現有資源。

如果您想將 Google Cloud 專案中 Gemini Enterprise Agent Platform 資源的基礎架構標準化，並在滿足資源相依性的同時更新現有的 Google Cloud 專案基礎架構，請使用 Terraform。

如要開始使用，請參閱 [Terraform support for Gemini Enterprise Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/use-terraform-vertex-ai.md.txt)。

### Python

使用 [Agent Platform SDK for Python](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/python-sdk/use-python-sdk.md.txt) 以程式化方式自動執行您的 Gemini Enterprise Agent Platform 工作流程。

Agent Platform SDK for Python 與 Gemini Enterprise Agent Platform Python 用戶端程式庫類似，不同之處在於 SDK 的層級較高、細緻度較低。如需更多資訊，請參閱 [Understand the SDK and client library
differences](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/python-sdk/use-python-sdk#sdk-vs-client-library)。

如要開始使用，請參閱 [Install the Agent Platform SDK](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/install-sdk.md.txt)。

### Client libraries

用戶端程式庫會使用各支援語言的自然慣例來呼叫 Agent Platform API，並減少您必須撰寫的樣板程式碼。

Gemini Enterprise Agent Platform 支援下列語言：

- Python。安裝 [Agent Platform SDK for Python](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/python-sdk/use-python-sdk.md.txt) 時，系統會一併安裝 Gemini Enterprise Agent Platform Python 用戶端程式庫。

- Java

- Node.js

- C#

- Go

如需更多資訊，請參閱 [Install the Gemini Enterprise Agent Platform client libraries](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries.md.txt)。

### REST

Gemini Enterprise Agent Platform REST API 提供 RESTful 服務，用於管理工作、模型和端點，以及使用 Google Cloud 上代管的模型進行推論。

如果您需要使用自己的程式庫從應用程式呼叫 Agent Platform API，請使用 REST API。

如要開始使用，請參閱 [Agent Platform API REST reference](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest.md.txt)。

## 後續步驟

- [設定專案與開發環境](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/cloud-environment.md.txt)。
- [選擇訓練方法](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/training-methods.md.txt)。
- [Image](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/image-classification-automl/overview.md.txt)、[Tabular](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/tabular-automl/overview.md.txt) 與 [Custom training](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/image-classification-custom/overview.md.txt) 的教學課程。
- 瞭解 [在 Gemini Enterprise Agent Platform 上實作自訂訓練 ML 模型的最佳做法](https://docs.cloud.google.com/architecture/ml-on-gcp-best-practices)。
