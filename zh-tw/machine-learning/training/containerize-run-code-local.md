---
title: "將程式碼容器化並在本機執行"
original_title: "Containerize and run code locally"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/containerize-run-code-local"
lastmod: "2026-11-20T00:24:58+00:00"
---

您可以使用 [`gcloud ai custom-jobs local-run` 指令](https://docs.cloud.google.com/sdk/gcloud/reference/ai/custom-jobs/local-run.md.txt)，根據訓練程式碼建置 Docker 容器映像檔，並將映像檔做為容器在本機電腦上執行。這項功能有下列幾項優點：

- 您只需具備最基本的 Docker 知識即可建置容器映像檔，不需要自行撰寫 Dockerfile。稍後您可以將這個映像檔推送至 [Artifact Registry](https://docs.cloud.google.com/artifact-registry/docs/docker.md.txt)，並將其用於[自訂容器訓練](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/containers-overview)。

  對於進階用途，您可能仍想[自行撰寫 Dockerfile](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-custom-container)。
- 容器映像檔可以執行 Python 訓練應用程式或 Bash 指令碼。

  您可以使用 Bash 指令碼執行以其他程式語言撰寫的訓練程式碼（前提是您也指定支援該其他語言的基礎容器映像檔）。
- 在本機執行容器時，訓練程式碼的執行方式與在 Agent Platform 上的執行方式類似。

  在 Agent Platform 上執行無伺服器訓練之前，先在本機執行程式碼，有助於對程式碼問題進行除錯。

## 開始之前

1. [設定 Agent Platform 開發環境。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/cloud-environment)

2. [安裝 Docker Engine。](https://docs.docker.com/engine/install/)

3. 如果您使用 Linux，請[設定 Docker，讓您不需要使用 `sudo` 即可執行 Docker](https://docs.docker.com/engine/install/linux-postinstall/#manage-docker-as-a-non-root-user)。

   `local-run` 指令需要這項設定才能使用 Docker。

## 使用 `local-run` 指令

執行下列指令，即可根據訓練程式碼建置容器映像檔，並在本機執行容器：

```bash
gcloud ai custom-jobs local-run \
  --executor-image-uri=BASE_IMAGE_URI \
  --local-package-path=WORKING_DIRECTORY \
  --script=SCRIPT_PATH \
  --output-image-uri=OUTPUT_IMAGE_NAME
```

請替換下列項目：

- <var translate="no">BASE_IMAGE_URI</var>：要用做容器基礎的 Docker 映像檔 URI。請選擇包含訓練程式碼所需相依性的基礎映像檔。

  您可以使用[預先建置訓練容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/pre-built-containers)映像檔的 URI，或任何可做為 [Dockerfile `FROM` 指令](https://docs.docker.com/engine/reference/builder/#from)有效值的其他值；例如，公開提供的 Docker 映像檔，或是您有權存取、位於 [Artifact Registry](https://docs.cloud.google.com/artifact-registry/docs/docker.md.txt) 中的 Docker 映像檔。
- <var translate="no">WORKING_DIRECTORY</var>：檔案系統中包含您訓練所需的所有訓練程式碼與本機相依性的最底層目錄。

  根據預設，指令只會將 `--script` 旗標指定的檔案（請參閱下一個清單項目）的父目錄複製到產生的 Docker 映像檔中。Docker 映像檔*不一定*包含 <var translate="no">WORKING_DIRECTORY</var> 內的所有檔案；如要自訂要納入哪些檔案，請參閱本文件中關於[納入相依性](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/containerize-run-code-local.md.txt#dependencies)的一節。

  如果您省略 `--local-package-path` 旗標（以及這個預留位置），`local-run` 指令會使用目前的工作目錄做為這個值。
-
  <var translate="no">SCRIPT_PATH</var>：本機檔案系統上，相對於 <var translate="no">WORKING_DIRECTORY</var> 的路徑，指向做為訓練程式碼進入點的指令碼。這可以是 Python 指令碼（以 `.py` 結尾）或 Bash 指令碼。


  例如，如果您想執行 `/hello-world/trainer/task.py`，且 <var translate="no">WORKING_DIRECTORY</var> 是 `/hello-world`，請為這個值使用 `trainer/task.py`。

  如果您指定 Python 指令碼，基礎映像檔必須已安裝 Python；如果您指定 Bash 指令碼，基礎映像檔必須已安裝 Bash。（所有預先建置訓練容器與許多其他公開提供的 Docker 映像檔都包含這兩項相依性。）

  #### 使用 `--python-module`，而非 `--script`

  如果您省略 `--script` 旗標（以及 <var translate="no">SCRIPT_PATH</var>），則必須改用 `--python-module` 旗標，指定 <var translate="no">WORKING_DIRECTORY</var> 中要做為訓練進入點執行的 Python 模組名稱。例如，您可以指定 `--python-module=trainer.task`，而非 `--script=trainer/task.py`。


  在這種情況下，產生的 Docker 容器會[將程式碼做為模組載入](https://docs.python.org/3/using/cmdline.html#cmdoption-m)，而非做為指令碼載入。如果進入點指令碼會匯入 <var translate="no">WORKING_DIRECTORY</var> 中的其他 Python 模組，您可能想使用這個選項。
- <var translate="no">OUTPUT_IMAGE_NAME</var>：指令所建置的 Docker 映像檔名稱。您可以使用 [`docker build` 的 `-t` 旗標](https://docs.docker.com/engine/reference/commandline/build/#tag-an-image--t)接受的任何值。

  如果您計畫稍後將映像檔推送至 Artifact Registry，可以使用[符合 Artifact Registry 規定的映像檔名稱](https://docs.cloud.google.com/artifact-registry/docs/docker/pushing-and-pulling.md.txt#tag)。（或者，您也可以稍後再為映像檔加上其他標籤。）

  如果您省略 `--output-image-uri` 旗標（以及這個預留位置），`local-run` 指令會根據目前時間與進入點指令碼的檔案名稱，為映像檔加上標籤。

指令會根據您的設定建置 Docker 容器映像檔。建置映像檔後，指令會印出下列輸出內容：

    A training image is built.
    Starting to run ...

接著，指令會立即使用這個容器映像檔在本機電腦上執行容器。容器結束時，指令會印出下列輸出內容：

    A local run is finished successfully using custom image: OUTPUT_IMAGE_NAME

## 其他選項

下列各節說明可用來自訂 `local-run` 指令行為的額外選項。

### 安裝相依性

訓練程式碼可以依賴基礎映像檔上安裝的任何相依性（例如，[預先建置訓練容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/pre-built-containers.md.txt)映像檔包含許多機器學習用的 Python 程式庫），以及您納入 `local-run` 指令建立的 Docker 映像檔中的任何檔案。

當您使用 `--script` 旗標或 `--python-module` 旗標指定指令碼時，指令會將該指令碼的父目錄（及其子目錄）複製到 Docker 映像檔中。例如，如果您指定 `--local-package-path=/hello-world` 與 `--script=trainer/task.py`，指令會將 `/hello-world/trainer/` 複製到 Docker 映像檔中。

您也可以透過完成下列其中一節所述的額外步驟，納入其他 Python 相依性或檔案系統中的任意檔案：

- [使用 `requirements.txt` 檔案處理 Python 相依性](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/containerize-run-code-local.md.txt#requirements)
- [使用 `setup.py` 檔案處理 Python 相依性](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/containerize-run-code-local.md.txt#setup)
- [指定個別 PyPI 相依性](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/containerize-run-code-local.md.txt#pypi)
- [指定本機 Python 相依性](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/containerize-run-code-local.md.txt#local-dependencies)
- [納入其他檔案](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/containerize-run-code-local.md.txt#other-files)

#### 安裝其他 Python 相依性

您可以透過數種方式，將其他 Python 相依性納入 Docker 映像檔：

##### 使用 `requirements.txt` 檔案

如果工作目錄中有名為 `requirements.txt` 的檔案，`local-run` 指令會將其視為 [pip 需求檔案](https://pip.pypa.io/en/stable/user_guide/#requirements-files)，並使用它在 Docker 映像檔中安裝 Python 相依性。

##### 使用 `setup.py` 檔案

如果工作目錄中有名為 `setup.py` 的檔案，`local-run` 指令會將其視為 [Python `setup.py` 檔案](https://packaging.python.org/guides/distributing-packages-using-setuptools/#setup-py)，將檔案複製到 Docker 映像檔中，並對 Docker 映像檔中包含這個檔案的目錄執行 `pip install`。

例如，您可以在 `setup.py` 中加入 [`install_requires` 引數](https://packaging.python.org/guides/distributing-packages-using-setuptools/#install-requires)，以便在 Docker 映像檔中安裝 Python 相依性。

##### 指定個別 PyPI 相依性

您可以使用 `--requirements` 旗標，在 Docker 映像檔中安裝來自 [PyPI](https://pypi.org/) 的特定相依性。例如：

```bash
gcloud ai custom-jobs local-run \
  --executor-image-uri=BASE_IMAGE_URI \
  --local-package-path=WORKING_DIRECTORY \
  --script=SCRIPT_PATH \
  --output-image-uri=OUTPUT_IMAGE_NAME \
  --requirements=REQUIREMENTS
```

請將 <var translate="no">REQUIREMENTS</var> 替換為以逗號分隔的 [Python 需求規格](https://pip.pypa.io/en/stable/cli/pip_install/#requirement-specifiers)清單。

##### 指定其他本機 Python 相依性

您可以使用 `--extra-packages` 旗標安裝特定的本機 Python 相依性。這些 Python 相依性必須位於工作目錄下，且每個相依性必須是 [`pip install`](https://pip.pypa.io/en/stable/cli/pip_install) 支援的格式；例如 [wheel 檔案](https://pip.pypa.io/en/stable/user_guide/#installing-from-wheels)或 [Python 來源發佈套件](https://packaging.python.org/en/latest/overview/#python-source-distributions)。

For example:

```bash
gcloud ai custom-jobs local-run \
  --executor-image-uri=BASE_IMAGE_URI \
  --local-package-path=WORKING_DIRECTORY \
  --script=SCRIPT_PATH \
  --output-image-uri=OUTPUT_IMAGE_NAME \
  --extra-packages=LOCAL_DEPENDENCIES
```

請將 <var translate="no">LOCAL_DEPENDENCIES</var> 替換為以逗號分隔的本機檔案路徑清單，以相對於工作目錄的方式表示。

#### 納入其他檔案

如要將其他目錄複製到 Docker 映像檔（不將其安裝為 Python 相依性），可以使用 `--extra-dirs` 旗標。您只能指定工作目錄下的目錄。例如：

```bash
gcloud ai custom-jobs local-run \
  --executor-image-uri=BASE_IMAGE_URI \
  --local-package-path=WORKING_DIRECTORY \
  --script=SCRIPT_PATH \
  --output-image-uri=OUTPUT_IMAGE_NAME \
  --extra-dirs=EXTRA_DIRECTORIES
```

請將 <var translate="no">EXTRA_DIRECTORIES</var> 替換為以逗號分隔的本機目錄清單，以相對於工作目錄的方式表示。

### 訓練應用程式引數

如果訓練應用程式的進入點指令碼需要指令列引數，您可以在執行 `local-run` 指令時指定這些引數。這些引數不會儲存在 Docker 映像檔中；而是在映像檔做為容器執行時做為引數傳遞。

如要將引數傳遞給進入點指令碼，請在指令的所有其他旗標之後，將 `--` 引數及其後的指令碼引數傳遞給 `local-run` 指令。

例如，假設您在本機使用下列指令執行指令碼：

```bash
python /hello-world/trainer/task.py \
  --learning_rate=0.1 \
  --input_data=gs://BUCKET/small-dataset/
```

使用 `local-run` 指令時，您可以使用下列旗標，在容器中使用相同的引數執行指令碼：

```bash
gcloud ai custom-jobs local-run \\
  --executor-image-uri=BASE_IMAGE_URI \
  --local-package-path=/hello-world \
  --script=/trainer/task.py \
  --output-image-uri=OUTPUT_IMAGE_NAME \
  -- \\
--learning_rate=0.1 \\
--input_data=gs://BUCKET/small-dataset/
```

### 使用 GPU 加速模型訓練

如果您最終想將 `local-run` 指令建立的 Docker 映像檔部署至 Agent Platform 並[使用 GPU 進行訓練](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/configure-compute#specifying_gpus)，請務必[撰寫能善用 GPU 的訓練程式碼](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/code-requirements#gpus)，並為 `--executor-image-uri` 旗標的值使用支援 GPU 的 Docker 映像檔。例如，您可以使用其中一個支援 GPU 的[預先建置訓練容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/pre-built-containers)映像檔。

如果您的本機電腦執行 Linux 且配備 GPU，也可以設定 `local-run` 指令在本機執行容器時使用您的 GPU。這是選用設定，但如果您想測試訓練程式碼搭配 GPU 的運作方式，可能會很有用。請執行下列操作：

1. 如果尚未安裝，請在本機電腦上[安裝 NVIDIA Container Toolkit (`nvidia-docker`)](https://docs.nvidia.com/datacenter/cloud-native/container-toolkit/install-guide.html#setting-up-nvidia-container-toolkit)。

2. 執行 `local-run` 指令時，請指定 `--gpu` 旗標。例如：

   ```bash
   gcloud ai custom-jobs local-run \
     --executor-image-uri=BASE_IMAGE_URI \
     --local-package-path=WORKING_DIRECTORY \
     --script=SCRIPT_PATH \
     --output-image-uri=OUTPUT_IMAGE_NAME \
     --gpu
   ```

### 指定自訂服務帳戶

根據預設，`local-run` 指令在本機容器中執行訓練程式碼時，會透過 [Application Default Credentials (ADC)](https://docs.cloud.google.com/docs/authentication#adc)，將本機環境中可用的 Google Cloud 憑證掛載至容器，讓訓練程式碼可以使用 ADC 以相同的憑證進行驗證。換句話說，在本機殼層中可透過 ADC 取得的憑證，在您執行 `local-run` 指令時，程式碼也可以透過 ADC 取得。

您可以使用 [`gcloud auth application-default login` 指令](https://docs.cloud.google.com/sdk/gcloud/reference/auth/application-default/login)，以使用者帳戶做為 ADC，或[在殼層中設定環境變數，以服務帳戶做為 ADC](https://docs.cloud.google.com/docs/authentication/production#passing_variable)。

如果您想讓容器使用本機殼層中可透過 ADC 取得的憑證以外的 Google Cloud 憑證執行，請執行下列操作：

1. [建立或選取服務帳戶](https://docs.cloud.google.com/iam/docs/creating-managing-service-accounts)，並授予您希望訓練程式碼擁有的存取權限。

2. [下載這個服務帳戶的服務帳戶金鑰](https://docs.cloud.google.com/iam/docs/creating-managing-service-account-keys)至本機電腦。

3. 執行 `local-run` 指令時，請指定 `--service-account-key-file` 旗標。例如：

   ```bash
   gcloud ai custom-jobs local-run \
     --executor-image-uri=BASE_IMAGE_URI \
     --local-package-path=WORKING_DIRECTORY \
     --script=SCRIPT_PATH \
     --output-image-uri=OUTPUT_IMAGE_NAME \
     --service-account-key-file=KEY_PATH
   ```

   請將 <var translate="no">KEY_PATH</var> 替換為本機檔案系統中服務帳戶金鑰的路徑。這個路徑必須是絕對路徑，或相對於殼層目前的工作目錄，*而非*相對於 `--local-package-path` 旗標指定的目錄。

在產生的容器中，訓練程式碼可以使用 ADC，以指定的服務帳戶憑證進行驗證。

#### 與在 Agent Platform 上訓練的比較

在 Agent Platform 上執行無伺服器訓練時，Agent Platform 預設會使用您專案的 [Gemini Enterprise Agent Platform Custom Code Service Agent](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/access-control#service-agents) 來執行程式碼。您也可以為無伺服器訓練[附加不同的服務帳戶](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/custom-service-account)。

使用 `local-run` 指令時，您無法以 Gemini Enterprise Agent Platform Custom Code Service Agent 的身分進行驗證，但可以建立具有類似權限的服務帳戶，並在本機使用它。

## 後續步驟

- 瞭解[訓練程式碼的需求](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/code-requirements)。

- 瞭解如何[將 Docker 映像檔推送至 Artifact Registry](https://docs.cloud.google.com/artifact-registry/docs/docker/pushing-and-pulling.md.txt)，並[將其用做在 Agent Platform 上訓練的自訂容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/configure-container-settings.md.txt)。