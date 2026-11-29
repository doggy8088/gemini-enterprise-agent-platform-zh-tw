---
title: "自訂訓練方法"
original_title: "Custom training methods"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/custom-training-methods"
lastmod: "2026-11-20T00:25:24+00:00"
---

如果您要撰寫自己的訓練程式碼，而不是使用 AutoML}，您可以考慮
幾種在 Gemini Enterprise Agent Platform 上執行無伺服器訓練的方式。本文件提供
各種無伺服器訓練執行方式的簡要總覽與比較。

## Agent Platform 上的無伺服器訓練資源

您可以在 Agent Platform 上建立三種 Agent Platform 資源來
訓練自訂模型：

- [自訂工作](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-custom-job.md.txt)
- [超參數調校工作](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/using-hyperparameter-tuning.md.txt)
- [訓練管線](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-training-pipeline.md.txt)

當您建立*自訂工作*時，需要指定 Agent Platform 執行訓練程式碼所需的設定，包括：

- 單節點訓練使用一個工作站集區（[`WorkerPoolSpec`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/CustomJobSpec#workerpoolspec)），分散式訓練則使用多個工作站集區
- 設定工作排程的選用設定（[`Scheduling`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/CustomJobSpec#scheduling)）、[為訓練程式碼設定特定環境變數](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/code-requirements#environment-variables)、[使用自訂服務帳戶](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/custom-service-account)，以及[使用 VPC Network Peering](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/vpc-peering.md.txt)

在工作站集區內，您可以指定下列設定：

- [機器類型與加速器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/configure-compute.md.txt)
- [設定工作站集區所執行訓練程式碼類型的組態](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/configure-container-settings)：Python 訓練應用程式（[`PythonPackageSpec`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/CustomJobSpec#pythonpackagespec)）或自訂容器（[`ContainerSpec`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/CustomJobSpec#containerspec)）

[超參數調校工作](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/using-hyperparameter-tuning.md.txt)還有其他需要設定的項目，例如
評估指標。進一步瞭解
[超參數調校](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/hyperparameter-tuning-overview.md.txt)。

*訓練管線*會協調無伺服器訓練工作或超參數調校工作，並搭配其他步驟，例如載入資料集，或在訓練工作成功完成後將模型上傳至 Agent Platform。

### 無伺服器訓練資源

如要查看專案中現有的訓練管線，請前往 Google Cloud 控制台中 **Agent Platform** 區段的「**訓練管線**」頁面。

[前往「訓練管線」](https://console.cloud.google.com/agent-platform/training/training-pipelines)

> [!NOTE]
> **注意：**「**訓練管線**」頁面除了顯示無伺服器訓練管線，也會顯示 AutoML 訓練管線。您可以使用「**模型類型**」欄位來區分兩者。

如要查看專案中現有的自訂工作，請前往「**自訂工作**」頁面。

[前往「自訂工作」](https://console.cloud.google.com/agent-platform/training/custom-jobs)

如要查看專案中現有的超參數調校工作，請前往「**超參數調校**」頁面。

[前往「超參數調校」](https://console.cloud.google.com/agent-platform/training/hyperparameter-tuning-jobs)

## 預先建置容器與自訂容器

在將無伺服器訓練工作、超參數調校工作或訓練管線提交至 Agent Platform 之前，您需要建立 [Python 訓練應用程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-python-pre-built-container)或[自訂容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-custom-container.md.txt)，以定義要在 Agent Platform 上執行的訓練程式碼與相依性。如果您使用 TensorFlow、PyTorch、scikit-learn 或 XGBoost 建立 Python 訓練應用程式，可以使用我們的預先建置容器來執行程式碼。如果您不確定該選擇哪一種方式，請參閱[訓練程式碼需求](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/code-requirements.md.txt)以進一步瞭解。

## 分散式訓練

您可以將無伺服器訓練工作、超參數調校工作或訓練管線設定為分散式訓練，方法是指定多個工作站集區：

- 使用第一個工作站集區設定主要複本，並將複本數量設為 1。
- 新增更多工作站集區來設定工作站複本、參數伺服器複本或評估器複本（如果您的機器學習架構支援這些額外的分散式訓練叢集任務）。

進一步瞭解[使用分散式訓練](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/distributed-training.md.txt)。

## 後續步驟

- 瞭解如何[建立持續性資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/persistent-resource-create.md.txt)以執行無伺服器訓練工作。
- 參閱[建立無伺服器訓練工作](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-custom-job.md.txt)，瞭解如何在 Gemini Enterprise Agent Platform 上建立無伺服器訓練工作，以執行無伺服器訓練應用程式。
- 參閱[建立訓練管線](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-training-pipeline.md.txt)，瞭解如何建立訓練管線，以在 Gemini Enterprise Agent Platform 上執行無伺服器訓練應用程式。
- 參閱[使用超參數調校](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/using-hyperparameter-tuning.md.txt)，瞭解超參數調校搜尋。
