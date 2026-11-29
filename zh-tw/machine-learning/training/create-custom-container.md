---
title: "建立自訂容器"
original_title: "Create a Custom Container"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-custom-container"
lastmod: "2026-11-20T00:25:30+00:00"
---

使用自訂容器映像檔可為 Gemini Enterprise Agent Platform 上的訓練提供最大的彈性。如要瞭解使用自訂容器映像檔與[使用預先建置容器搭配 Python 訓練應用程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-python-pre-built-container)有何不同，請參閱[訓練程式碼需求](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/code-requirements)。

本指南將逐步說明下列步驟：

1. 建立自訂容器：
   1. 撰寫 Dockerfile，設定容器以配合 Agent Platform 運作，並納入訓練應用程式所需的相依性。
   2. 在本機建置並執行 Docker 容器。
2. 將容器映像檔推送至 Artifact Registry。

> [!NOTE]
> **Note:** Agent Platform 支援在 Artifact Registry 或 Docker Hub 上使用容器映像檔進行 Gemini Enterprise Agent Platform 無伺服器訓練。本指南著重於在 Agent Platform 上使用 Artifact Registry。

## 開始之前

如要設定 Artifact Registry API 存放區，並在開發環境中設定 Docker，請依照 [Artifact Registry 的 Docker 快速入門](https://docs.cloud.google.com/artifact-registry/docs/docker/quickstart#before-you-begin)進行。
具體來說，請務必完成快速入門中的下列步驟：

- 開始之前
- 選擇 Shell
- 建立 Docker 存放區
- 設定驗證

## 建立自訂容器映像檔

我們建議使用下列兩種可能的工作流程來建立自訂容器映像檔：

- 撰寫訓練程式碼。接著，[使用 gcloud CLI 的 `local-run` 指令，根據訓練程式碼建置並測試自訂容器映像檔](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/containerize-run-code-local)，無須自行撰寫 Dockerfile。

  如果您不熟悉 Docker，這個工作流程可能更為直接。
  如果您採用這個工作流程，可以跳過本節的其餘部分。
- 撰寫訓練程式碼。接著撰寫 Dockerfile，並據此建置容器映像檔。最後，在本機測試容器。

  這個工作流程提供更大的彈性，因為您可以隨意自訂容器映像檔。

本節其餘部分將以第二個工作流程的範例逐步說明。

### 訓練程式碼

您可以使用任何程式設計語言中的任何相依性來撰寫訓練程式碼。請確認程式碼符合[訓練程式碼需求](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/code-requirements)。如果您打算使用超參數調校、GPU 或分散式訓練，請務必閱讀該文件的對應章節；這些章節說明了搭配自訂容器使用這些功能時的特定考量。

### 建立 Dockerfile

建立 [Dockerfile](https://docs.docker.com/develop/develop-images/dockerfile_best-practices/)，指定建置容器映像檔所需的所有指令。

本節將逐步說明如何建立一個可用於無伺服器訓練的通用 Dockerfile 範例。如要進一步瞭解如何建立容器映像檔，請參閱 [Docker 文件的快速入門](https://docs.docker.com/get-started/)。

如要搭配 Agent Platform 使用，Dockerfile 需要包含涵蓋下列工作的指令：

- 選擇基底映像檔
- 安裝其他相依性
- 將訓練程式碼複製到映像檔
- 設定進入點，供 Agent Platform 叫用您的訓練程式碼

Dockerfile 可以視需要加入其他邏輯。如需進一步瞭解各個特定指令，請參閱 [Dockerfile 參考資料](https://docs.docker.com/engine/reference/builder/)。

| Dockerfile 指令 | 說明 | 範例 |
|---|---|---|
| `FROM image:tag` | 指定基本映像檔及其標籤。 | 附標籤的基底映像檔範例： - `pytorch/pytorch:latest` - `tensorflow/tensorflow:nightly` - `python:2.7.15-jessie` - `nvidia/cuda:9.0-cudnn7-runtime` |
| `WORKDIR /path/to/directory` | 指定映像檔中執行後續指令的目錄。 | `/root` |
| `RUN pip install pkg1 pkg2 pkg3` | 使用 `pip` 安裝其他套件。注意：如果基底映像檔沒有 `pip`，您必須先加入安裝 `pip` 的指令，再安裝其他套件。 | 套件範例： - `google-cloud-storage` - `cloudml-hypertune` - `pandas` |
| `COPY src/training-app.py dest/training-app.py` | 將訓練應用程式的程式碼複製到映像檔中。視訓練應用程式的結構而定，這可能包含多個檔案。 | 訓練應用程式中的檔案名稱範例： - `model.py` - `task.py` - `data_utils.py` |
| `ENTRYPOINT ["exec", "file"]` | 設定進入點，以叫用訓練程式碼來執行。當您開始無伺服器訓練時，可以在 [`ContainerSpec`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/CustomJobSpec#ContainerSpec) 中指定 `command` 欄位，覆寫這個進入點。您也可以在 `ContainerSpec` 中指定 `args` 欄位，為進入點提供其他引數（並覆寫容器映像檔的 [`CMD` 指令](https://docs.docker.com/engine/reference/builder/#cmd)，如果有的話）。 | `["python", "task.py"]` |

Dockerfile 中的邏輯可能會因需求而異，但一般來說如下所示：

```bash
# Specifies base image and tag
FROM image:tag
WORKDIR /root

# Installs additional packages
RUN pip install pkg1 pkg2 pkg3

# Downloads training data
RUN curl https://example-url/path-to-data/data-filename --output /root/data-filename

# Copies the trainer code to the docker image.
COPY your-path-to/model.py /root/model.py
COPY your-path-to/task.py /root/task.py

# Sets up the entry point to invoke the trainer.
ENTRYPOINT ["python", "task.py"]
```

#### （選用）針對 TPU VM 調整 Dockerfile

如果您想在 Agent Platform 上使用 TPU VM 進行訓練，則必須調整 Dockerfile，安裝特別建置的 `tensorflow` 與 `libtpu` 程式庫版本。進一步瞭解[如何調整容器以搭配 TPU VM 使用](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/configure-compute#tpu-requirements)。

### 建置容器映像檔

使用環境變數建立正確的映像檔 URI，然後建置 Docker 映像檔：

```bash
export PROJECT_ID=$(gcloud config list project --format "value(core.project)")
export REPO_NAME=REPOSITORY_NAME
export IMAGE_NAME=IMAGE_NAME
export IMAGE_TAG=IMAGE_TAG
export IMAGE_URI=us-central1-docker.pkg.dev/${PROJECT_ID}/${REPO_NAME}/${IMAGE_NAME}:${IMAGE_TAG}

docker build -f Dockerfile -t ${IMAGE_URI} ./
```

在這些指令中，請替換下列項目：

- <var translate="no">REPOSITORY_NAME</var>：您在[開始之前](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-custom-container.md.txt#before-you-begin)一節中建立的 Artifact Registry 存放區名稱。
- <var translate="no">IMAGE_NAME</var>：您為容器映像檔選擇的名稱。
- <var translate="no">IMAGE_TAG</var>：您為這個容器映像檔版本選擇的標籤。

進一步瞭解 [Artifact Registry 對容器映像檔命名的要求](https://docs.cloud.google.com/artifact-registry/docs/docker/pushing-and-pulling#tag)。

### 在本機執行容器（選用）

在本機將容器映像檔作為容器執行，以驗證映像檔。您可能會想使用比在 Agent Platform 上執行時更小的資料集，或更少的反覆運算次數來執行訓練程式碼。例如，如果容器映像檔中的進入點指令碼接受 `--epochs` 旗標來控制執行多少個 [epoch](https://developers.google.com/machine-learning/glossary#epoch)，您可以執行下列指令：

```bash
docker run ${IMAGE_URI} --epochs 1
```

## 將容器推送至 Artifact Registry

如果本機執行順利，您可以將容器推送至 Artifact Registry。

首先，如果您尚未在開發環境中執行過，請執行 [`gcloud auth configure-docker us-central1-docker.pkg.dev`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/configure-docker.md.txt)。然後執行下列指令：

```bash
docker push ${IMAGE_URI}
```
模型、預測容器與訓練容器都是程式碼。將較不受信任的程式碼與敏感模型及資料隔離非常重要。請將端點與訓練階段部署在各自的專案中、使用權限非常有限的專用服務帳戶，並使用 VPC Service Controls 加以隔離，以降低授予這類容器與模型的存取權所造成的影響。

### Artifact Registry 權限

如果您使用的 Artifact Registry 映像檔與使用 Agent Platform 的 Google Cloud 專案相同，則無須進一步設定權限。您可以立即[建立無伺服器訓練工作](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-custom-job)，使用您的容器映像檔。

不過，如果您已將容器映像檔推送至與計畫使用 Agent Platform 的專案不同的 Google Cloud 專案中的 Artifact Registry，則必須授予 Agent Platform 專案的 Agent Platform 服務代理程式權限，讓它能從另一個專案提取映像檔。[進一步瞭解 Agent Platform 服務代理程式以及如何授予其權限](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/access-control#service-agents)。

### Artifact Registry

如要瞭解如何授予 Agent Platform 服務代理程式存取 Artifact Registry 存放區的權限，請參閱 Artifact Registry 文件中有關[授予存放區專屬權限](https://docs.cloud.google.com/artifact-registry/docs/access-control#grant-repo)的說明。

## 後續步驟

- 進一步瞭解[使用容器所涉及的概念](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/containers-overview)。
- 瞭解無伺服器訓練的其他[訓練程式碼需求](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/code-requirements)。
- 瞭解如何[建立無伺服器訓練工作](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-custom-job)或[訓練管道](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-training-pipeline)，使用您的自訂容器。
