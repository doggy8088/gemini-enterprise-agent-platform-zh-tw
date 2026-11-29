---
title: "容器總覽"
original_title: "Containers Overview"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/containers-overview"
lastmod: "2026-11-20T00:24:58+00:00"
---

自訂容器是您建立的 Docker 映像檔，用來執行訓練應用程式。將機器學習 (ML) 訓練工作放在*自訂容器*中執行，您可以使用 Agent Platform 原本不支援的 ML 框架、非 ML 相依性、程式庫與二進位檔。

## 容器訓練的運作方式

您的訓練應用程式是以您選擇的 ML 框架實作，是訓練流程的核心。

1. 使用您選擇的 ML 框架，建立一個訓練模型的應用程式。

2. 決定是否使用自訂容器。可能已有支援您相依性的[預先建置容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/pre-built-containers.md.txt)。否則，您需要[為訓練工作建置自訂容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-custom-container)。在自訂容器中，您將訓練應用程式及其所有相依性預先安裝到映像檔中，再用該映像檔執行訓練工作。

3. 將訓練與驗證資料儲存在 Agent Platform 可以存取的來源中。為簡化驗證並降低延遲，請將資料儲存在 Cloud Storage、Bigtable 或其他 Google Cloud 儲存空間服務中，且與您用於 Agent Platform 的 Google Cloud 專案和區域相同。進一步瞭解 [Agent Platform 載入資料的方式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/code-requirements.md.txt#loading-data)。

4. 應用程式準備好執行後，您必須建置 Docker 映像檔並將其推送至 Artifact Registry 或 Docker Hub，並確認 [Agent Platform 可以存取您的登錄檔](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-custom-container.md.txt#manage-container-registry-permissions)。

5. 提交無伺服器訓練工作，方法是[建立自訂工作](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-custom-job)或[建立無伺服器訓練管道](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-training-pipeline)。

6. Agent Platform 會為您的工作設定資源。它會根據您的工作設定，配置一或多部虛擬機器（稱為*訓練執行個體*）。您可以使用自訂容器來設定訓練執行個體，方法是在[提交無伺服器訓練工作](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-custom-job)時，將您指定的自訂容器納入 [`WorkerPoolSpec`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/CustomJobSpec.md.txt#WorkerPoolSpec) 物件。

7. Agent Platform 會執行您的 Docker 映像檔，並傳入您在建立訓練工作時指定的任何命令列引數。

8. 當訓練工作成功或遇到無法復原的錯誤時，Agent Platform 會停止所有工作處理程序並清理資源。

## 自訂容器的優點

自訂容器可讓您指定並預先安裝應用程式所需的所有相依性。

- **更快的啟動時間。** 如果使用已預先安裝相依性的自訂容器，您可以節省訓練應用程式在啟動時安裝相依性所需的時間。
- **使用您選擇的 ML 框架。** 如果找不到具備您想使用之 ML 框架的 Agent Platform 預先建置容器，您可以建置使用所選框架的自訂容器，並用它在 Agent Platform 上執行工作。例如，您可以使用客戶容器以 PyTorch 進行訓練。
- **擴充的分散式訓練支援。** 使用自訂容器時，您可以使用任何 ML 框架進行分散式訓練。
- **使用最新版本。** 您也可以使用 ML 框架的最新組建或次要版本。例如，您可以建置自訂容器以使用 `tf-nightly` 進行訓練。

## 使用自訂容器進行超參數調校

如要在 Agent Platform 上進行[超參數調校](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/hyperparameter-tuning-overview.md.txt)，請指定目標指標，以及要將各個指標最小化或最大化。例如，您可能想讓模型準確度最大化，或讓模型損失最小化。您也要列出想調校的超參數，以及各個超參數可接受的值的範圍。Agent Platform 會對您的訓練應用程式進行多次*試驗*，在每次試驗後追蹤並調整超參數。超參數調校工作完成後，Agent Platform 會回報超參數最有效設定的值，以及每次試驗的摘要。

如要使用自訂容器進行超參數調校，您需要進行下列調整：

- 在 Dockerfile 中：安裝 [`cloudml-hypertune`](https://github.com/GoogleCloudPlatform/cloudml-hypertune)。
- 在訓練程式碼中：
  - 使用 `cloudml-hypertune`，呼叫其輔助函式 [`report_hyperparameter_tuning_metric`](https://github.com/GoogleCloudPlatform/cloudml-hypertune/blob/master/hypertune/hypertune.py#L49) 來回報每次試驗的結果。
  - 為每個超參數新增命令列引數，並使用引數剖析器（例如 [`argparse`](https://docs.python.org/3/library/argparse.html)）處理引數剖析。

瞭解如何[設定使用自訂容器的超參數調校工作](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/using-hyperparameter-tuning)，或進一步瞭解 [Agent Platform 上的超參數調校運作方式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/hyperparameter-tuning-overview.md.txt)。

## 自訂容器中的 GPU

如要使用 GPU 進行訓練，自訂容器需要符合一些特殊要求。您必須建置與使用 CPU 訓練時不同的 Docker 映像檔。

- 在 Docker 映像檔中預先安裝 CUDA 工具組與 cuDNN。建置支援 GPU 的自訂容器的建議方式，是使用 [`nvidia/cuda`](https://hub.docker.com/r/nvidia/cuda/) 映像檔作為自訂容器的基底映像檔。`nvidia/cuda` 容器映像檔已預先安裝相符版本的 CUDA 工具組與 cuDNN，可協助您正確設定相關的環境變數。
- 在 Docker 映像檔中安裝訓練應用程式，以及所需的 ML 框架與其他相依性。

請參閱[使用 GPU 訓練的 Dockerfile 範例](https://github.com/GoogleCloudPlatform/cloudml-samples/blob/master/pytorch/containers/quickstart/mnist/Dockerfile-gpu)。

## 後續步驟

- 進一步瞭解如何[為訓練工作建立自訂容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-custom-container)。
