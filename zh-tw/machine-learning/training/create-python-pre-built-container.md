---
title: "建立使用預先建置容器的 Python 訓練應用程式"
original_title: "Create a Python Pre-built Container"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-python-pre-built-container"
lastmod: "2026-11-20T00:25:16+00:00"
---

在您使用預先建置容器進行 Gemini Enterprise Agent Platform 無伺服器訓練之前，必須先建立包含訓練應用程式的 [Python 來源發行版](https://packaging.python.org/en/latest/overview/#python-source-distributions)，並將其上傳至您的 Google Cloud 專案可以存取的 Cloud Storage 值區。

<br />

> [!NOTE]
> **Note:** Agent Platform 與 Google Cloud 主控台有時會將來源發行版稱為「package」（套件），這是 ["distribution package"（發行套件）](https://packaging.python.org/glossary/#term-Distribution-Package) 的簡稱。每個來源發行版可以包含一或多個 ["import package"（匯入套件）](https://packaging.python.org/glossary/#term-Import-Package)。本文件使用「package」一詞來指匯入套件。

## 建立來源發行版的替代方案

本指南將逐步說明如何手動建立來源發行版並上傳至 Cloud Storage。在遵循本指南之前，請先考慮下列替代工作流程，在某些情況下可能更方便：

- 如果您想使用本機電腦上的程式碼進行訓練，並盡可能減少手動封裝工作，建議您使用 Google Cloud CLI 的「自動封裝」功能。這項功能可讓您建置 Docker 容器映像檔、將其推送至 Artifact Registry，並根據該容器映像檔建立 `CustomJob` 資源，全部以單一指令完成。進一步瞭解[建立 `CustomJob` 的指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-custom-job.md.txt#create)。

  如要使用自動封裝，您必須在本機電腦上安裝 Docker。這個選項只能建立 `CustomJob`，無法建立 `TrainingPipeline` 或 `HyperparameterTuningJob` 資源。（瞭解[無伺服器訓練資源之間的差異](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/custom-training-methods.md.txt)。）
- 如要進一步自訂容器映像檔，並在 Agent Platform 上執行程式碼之前先在本機容器中執行程式碼，您可以使用 gcloud CLI 的 `local-run` 指令來[將程式碼容器化並在本機執行](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/containerize-run-code-local)。接著，您可以手動[將映像檔推送至 Artifact Registry](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-custom-container.md.txt#build-and-push-container)。

  如要使用 `local-run` 指令，您必須在本機電腦上安裝 Docker。
- 如果您的訓練程式碼可以寫在單一 Python 指令碼中，您可以使用 [Agent Platform SDK for Python](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/python-sdk/use-python-sdk.md.txt) 的 [`CustomJob` 類別](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.CustomJob.md.txt)來建立自訂工作，或使用 [`CustomTrainingJob` 類別](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.CustomTrainingJob.md.txt)來建立自訂 [`TrainingPipeline`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.CustomJob.md.txt)。您的訓練程式碼會自動封裝為來源發行版並上傳至 Cloud Storage。

- 如需最大的彈性，您可以手動[建立自訂容器映像檔](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-custom-container)並將其推送至 Artifact Registry。

如果上述選項都不符合您的使用情境，或者您偏好手動將訓練應用程式封裝為來源發行版，請遵循本指南的其餘部分。

## 開始之前

在準備訓練應用程式以便在雲端執行之前，請完成下列步驟：

1. 使用 Agent Platform 其中一個[預先建置訓練容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/pre-built-containers)中提供的機器學習 (ML) 框架來開發訓練應用程式。請確認訓練應用程式符合[訓練程式碼需求](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/code-requirements)。

   如果您要從頭開始撰寫訓練應用程式，建議您依照本文件後續章節所述的[應用程式結構](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-python-pre-built-container.md.txt#structure)來組織程式碼。
2. 在您計畫使用 Agent Platform 的同一個 Google Cloud 專案中[建立 Cloud Storage 值區](https://docs.cloud.google.com/storage/docs/creating-buckets.md.txt)。您將把訓練應用程式儲存在這個值區中。（雖然也可以使用位於不同 Google Cloud 值區的值區，但這需要在本指南範圍之外進行額外設定。）

   為獲得最佳效能，請確認 Cloud Storage 值區位於您計畫使用 Agent Platform 的[位置](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt)。
3. 瞭解訓練應用程式相依的所有 Python 程式庫，不論是自訂相依性，還是可透過 [PyPI](https://pypi.python.org/pypi) 免費取得的程式庫。

## 應用程式結構

使用預先建置容器進行無伺服器訓練時，必須依照下列要求指定訓練程式碼：

- 以一或多個 Python 來源發行版的形式提供程式碼。

  如果您使用 Agent Platform API 啟動無伺服器訓練，請在 [`packageUris` 欄位](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/CustomJobSpec.md.txt#PythonPackageSpec)中指定這些發行版。
- 在其中一個來源發行版中建立一個模組，作為訓練的進入點。

  如果您使用 Agent Platform API 啟動自訂訓練，請在 [`pythonModule` 欄位](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/CustomJobSpec#PythonPackageSpec)中指定此模組。

只要符合這些要求，您可以用任何喜歡的方式組織訓練應用程式。不過，建議您依照下列結構（Agent Platform 範例中經常使用）來建置單一 Python 來源發行版：

- 使用一個主專案目錄，其中包含您的 `setup.py` 檔案。請參閱下一節，瞭解這個檔案內容的指引。

- 在主專案目錄中，建立一個名為 `trainer/` 的子目錄，作為訓練程式碼的主要套件。

- 在 `trainer/` 中，建立一個名為 `task.py` 的模組，作為訓練程式碼的進入點。

- 為了支援 `trainer/task.py`，請在 `trainer/` 套件中建立任何您需要的其他 Python 模組，並在主專案目錄中建立任何您需要的其他子目錄來存放其他程式碼。

- 在每個子目錄中建立 [`__init__.py` 檔案](https://docs.python.org/3/reference/import.html#regular-packages)，使其成為套件。

本指南其餘部分假設您的程式碼是依照這個結構組織的。

## 建立來源發行版

建置 Python 來源發行版是個範圍廣泛的主題，大多超出本文件的範圍。為方便起見，本節概述如何使用 [Setuptools](https://setuptools.readthedocs.io/en/latest/) 建置來源發行版以搭配 Agent Platform 使用。您也可以使用其他程式庫來完成相同的工作。

1. 建立一個 `setup.py` 檔案，告訴 Setuptools 如何建立來源發行版。基本的 `setup.py` 包含下列內容：

   - `setuptools.find_packages` 與 `setuptools.setup` 的匯入陳述式。

   - 呼叫 `setuptools.setup`，並（至少）設定下列參數：

     - `name` 設為來源發行版的名稱。

     - `version` 設為這個來源發行版組建的版本號碼。

     - `install_requires` 設為應用程式所需的相依性清單，並附版本要求，例如 `'docutils>=0.3'`。

     - `packages` 設為 `find_packages()`。這會告訴 Setuptools 將父目錄中所有包含 `__init__.py` 檔案的子目錄納入套件。

     - `include_package_data` 設為 `True`。

   下列範例顯示訓練應用程式的基本 `setup.py` 檔案：

   ```python
   from setuptools import find_packages
   from setuptools import setup

   setup(
       name='trainer',
       version='0.1',
       packages=find_packages(),
       include_package_data=True,
       description='My training application.'
   )
   ```
2. 執行下列指令來建立來源發行版 `dist/trainer-0.1.tar.gz`：

   ```bash
   python setup.py sdist --formats=gztar
   ```

### Python 應用程式相依性

相依性是您在程式碼中 `import` 的套件。您的應用程式可能有許多讓它正常運作所需的相依性。

對於無伺服器訓練工作中的每個副本，您的程式碼會在已安裝許多常見 Python 相依性的容器中執行。請查看您計畫用於訓練的[預先建置容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/pre-built-containers.md.txt)中包含的相依性，並記下尚未安裝的相依性。您只需要為尚未安裝在預先建置容器中的相依性完成下列步驟。

您可能需要新增的相依性有 2 種類型：

- *標準*相依性，也就是 [PyPI](https://pypi.python.org/pypi) 上提供的常見發行套件
- *自訂*相依性，例如您自行開發的套件，或組織內部的套件。

下列各節分別說明每種類型的程序。

#### 標準 (PyPI) 相依性

您可以在應用程式的 `setup.py` 指令碼中指定應用程式的標準相依性。Agent Platform 會使用 `pip`，在為工作配置的副本上安裝您的訓練應用程式。[`pip install`](https://pip.pypa.io/en/stable/user_guide/#installing-packages) 指令會尋找已設定的相依性並加以安裝。

下列範例顯示的 `setup.py` 與前一節的類似。不過，這個 `setup.py` 會告訴 Agent Platform 在安裝訓練應用程式時安裝 `some_PyPI_package`：

```python
from setuptools import find_packages
from setuptools import setup

REQUIRED_PACKAGES = ['some_PyPI_package>=1.0']

setup(
    name='trainer',
    version='0.1',
    install_requires=REQUIRED_PACKAGES,
    packages=find_packages(),
    include_package_data=True,
    description='My training application.'
)
```

#### 自訂相依性

您可以將應用程式自訂相依性的路徑作為工作設定的一部分來指定。您需要每個相依性來源發行版的 URI。自訂相依性必須位於 Cloud Storage 位置。Agent Platform 會使用 [`pip install`](https://pip.pypa.io/en/stable/user_guide/#installing-packages) 來安裝自訂相依性，因此它們也可以在各自的 `setup.py` 指令碼中包含標準相依性。

您加入的每個 URI 都是來源發行版的路徑，格式為 tar 檔案（`.tar.gz`）或 wheel（`.whl`）。Agent Platform 會在為訓練工作配置的每個副本上，使用 [`pip install`](https://pip.pypa.io/en/stable/user_guide/#installing-packages) 安裝每個相依性。

如果您使用 Agent Platform API 啟動無伺服器訓練，請在 [`packageUris` 欄位](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/CustomJobSpec#PythonPackageSpec)中，連同訓練應用程式一起指定這些相依性的 Cloud Storage URI。

## Python 模組

您的應用程式可以包含多個模組（Python 檔案）。您必須指出包含應用程式進入點的模組。訓練服務會像您在本機執行一樣，透過叫用 Python 來執行該模組。

例如，如果您遵循前一節建議的結構，您的主要模組是 `task.py`。由於它位於名為 `trainer` 的匯入套件（含有 `__init__.py` 檔案的目錄）中，因此這個模組的完整限定名稱是 `trainer.task`。所以，如果您使用 Agent Platform API 啟動自訂訓練，請將 [`moduleName` 欄位](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/CustomJobSpec#PythonPackageSpec)設為 `trainer.task`。

如需進一步瞭解模組，請參閱 [Python 套件指南](https://docs.python.org/3/tutorial/modules.html#packages)。

## 將來源發行版上傳至 Cloud Storage

您可以使用 [gcloud CLI](https://docs.cloud.google.com/sdk/gcloud.md.txt) 將來源發行版與任何自訂相依性上傳至 Cloud Storage 值區。例如：

```bash
gcloud storage cp dist/trainer-0.1.tar.gz CLOUD_STORAGE_DIRECTORY
```

請將 <var translate="no">CLOUD_STORAGE_DIRECTORY</var> 替換為 Cloud Storage 目錄的 URI（以 `gs://` 開頭、以 `/` 結尾），該目錄位於您的 Google Cloud 專案可以存取的值區中。

如要瞭解將來源發行版上傳至 Cloud Storage 的其他方式，請參閱 Cloud Storage 文件中的[上傳物件](https://docs.cloud.google.com/storage/docs/uploading-objects)。

## 從 python_package_spec 遷移至 container_spec

[`PythonPackageSpec`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/CustomJobSpec.md.txt#PythonPackageSpec) 設定（`executorImageUri`）僅接受官方支援的[預先建置訓練容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/pre-built-containers.md.txt)。如果您的框架或執行階段已到達終止提供 (EOA)，例如 scikit-learn 或 XGBoost，或者您需要較新的 Python 版本（例如 Python 3.11 以上）與外部系統程式庫，請將訓練工作負載遷移至使用 [`ContainerSpec`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ContainerSpec.md.txt)。

與 `python_package_spec` 不同，`ContainerSpec` 沒有 `package_uris` 或 `python_module` 欄位。

如要將工作負載遷移至 `container_spec`，請選擇下列其中一種方法：

- **將套件保留在 Cloud Storage 上**：透過 `args` 或 `env` 將套件 URI 傳遞給容器中的進入點指令碼，由指令碼下載套件、使用 `pip` 安裝，並執行 `python -m <module>`。

  例如，在容器的進入點指令碼中：

  ```bash
  #!/usr/bin/env bash
  set -e

  PACKAGE_URI="$1"
  MODULE_NAME="$2"
  shift 2

  gcloud storage cp "${PACKAGE_URI}" ./package.tar.gz
  pip install --no-cache-dir ./package.tar.gz
  python -m "${MODULE_NAME}" "$@"
  ```
- **將程式碼建置到映像檔中**：或者，在建置期間將訓練應用程式檔案與相依性直接複製到 Docker 映像檔中（例如，在 `Dockerfile` 中使用 `COPY` 與 `pip install`），並直接在映像檔中設定進入點。

## 後續步驟

- 瞭解無伺服器訓練的其他[訓練程式碼需求](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/code-requirements)。
- 瞭解如何[建立無伺服器訓練工作](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-custom-job.md.txt)或[無伺服器訓練管道](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-training-pipeline.md.txt)，使用您的訓練應用程式。
