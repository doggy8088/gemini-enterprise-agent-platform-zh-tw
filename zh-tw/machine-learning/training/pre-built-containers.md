---
title: "預先建置的容器"
original_title: "Pre-built containers"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/pre-built-containers"
lastmod: "2026-11-20T00:25:38+00:00"
---

Gemini Enterprise Agent Platform 提供 Docker 容器映像檔，您可以將其作為無伺服器訓練用的*預先建置容器*來執行。這些容器依機器學習 (ML) 架構與架構版本分類，包含您在訓練程式碼中可能會用到的常見相依元件。相較於[自行建立訓練用的自訂容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-custom-container)，使用預先建置的容器通常更簡單。

本文件列出訓練用的預先建置容器，並說明如何將這些容器與 [Python 訓練應用程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-python-pre-built-container.md.txt)搭配使用。

Gemini Enterprise Agent Platform 會依據排程支援各個架構版本，以盡量減少安全性漏洞。請參閱 [Agent Platform 架構支援政策](https://docs.cloud.google.com/gemini-enterprise-agent-platform//machine-learning/framework-support-policy)，瞭解支援結束日期與可用性結束日期的影響。

## 可用的容器映像檔

下列各容器映像檔皆可於多個 [Artifact Registry 存放區](https://docs.cloud.google.com/artifact-registry/docs/repositories.md.txt)中取得，這些存放區會[將資料儲存在不同位置](https://docs.cloud.google.com/artifact-registry/docs/repo-locations)。執行無伺服器訓練時，您可以使用映像檔的任一 URI；每個 URI 提供的都是相同的容器映像檔。使用 Google Cloud 控制台執行無伺服器訓練時，Google Cloud 控制台會選取與[您使用 Agent Platform 的位置](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations)最相符的 URI，以降低延遲。

不支援使用不含 `latest` 標記的映像檔名稱，您必須使用帶有 `latest` 標記的映像檔。

> [!NOTE]
> **注意：**目前沒有計畫為 scikit-learn 或 XGBoost 推出新的預先建置訓練映像檔。現有映像檔已到達可用性結束 (EOA) 日期，不會再收到維護或執行階段更新。如果您的工作負載需要較新的架構版本或新版 Python，請改用[自訂容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-custom-container.md.txt) (`container_spec`)，而非搭配 `python_package_spec` 的預先建置映像檔。如需遷移操作說明，請參閱[從 python_package_spec 遷移至 container_spec](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-python-pre-built-container#migrate-to-custom-container)。

### TensorFlow

機器學習架構版本 支援的加速器（以及適用的 CUDA 版本，若適用） 修補程式與支援結束日期 可用性結束日期 支援的映像檔 2.17 (Python 3.10) CPU only Jul 11, 2025 Jul 11, 2026
- `us-docker.pkg.dev/vertex-ai/training/tf-cpu.2-17.py310:latest`
- `europe-docker.pkg.dev/vertex-ai/training/tf-cpu.2-17.py310:latest`
- `asia-docker.pkg.dev/vertex-ai/training/tf-cpu.2-17.py310:latest`

#### 隨附的相依元件

PyPI 套件 Ubuntu 套件 tensorflow 2.17.x (latest patch)  
sympy 1.12  
pandas 2.2.3  
xgboost 2.1.3  
python-json-logger 3.2.1  
WebOb 1.8.7  
Paste 3.7.1  
webapp2 3.0.0b1  
mock 5.1.0  
google-cloud-resource-manager 1.6.1  
cloudml-hypertune  
其他 [Deep Learning Containers 相依元件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
gfortran  
gdb  
openjdk-8-jdk  
openjdk-8-jre-headless  
g++  
libio-all-perl  
libyaml-0-2  
其他 [Deep Learning Containers 相依元件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) 2.17 (Python 3.10) GPU (CUDA 12.x) Jul 11, 2025 Jul 11, 2026
- `us-docker.pkg.dev/vertex-ai/training/tf-gpu.2-17.py310:latest`
- `europe-docker.pkg.dev/vertex-ai/training/tf-gpu.2-17.py310:latest`
- `asia-docker.pkg.dev/vertex-ai/training/tf-gpu.2-17.py310:latest`

#### 隨附的相依元件

PyPI 套件 Ubuntu 套件 tensorflow 2.17.x (latest patch)  
sympy 1.12  
pandas 2.2.3  
xgboost 2.1.3  
python-json-logger 3.2.1  
WebOb 1.8.7  
Paste 3.7.1  
webapp2 3.0.0b1  
mock 5.1.0  
google-cloud-resource-manager 1.6.1  
cloudml-hypertune  
其他 [Deep Learning Containers 相依元件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
gfortran  
gdb  
openjdk-8-jdk  
openjdk-8-jre-headless  
g++  
libio-all-perl  
libyaml-0-2  
其他 [Deep Learning Containers 相依元件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) 2.16 (Python 3.10) CPU only Jun 28, 2025 Jun 28, 2026
- `us-docker.pkg.dev/vertex-ai/training/tf-cpu.2-16.py310:latest`
- `europe-docker.pkg.dev/vertex-ai/training/tf-cpu.2-16.py310:latest`
- `asia-docker.pkg.dev/vertex-ai/training/tf-cpu.2-16.py310:latest`

#### 隨附的相依元件

PyPI 套件 Ubuntu 套件 tensorflow 2.16.x (latest patch)  
sympy 1.12  
xgboost 2.0.3  
python-json-logger 2.0.7  
WebOb 1.8.7  
Paste 3.7.1  
webapp2 3.0.0b1  
mock 5.1.0  
google-cloud-resource-manager 1.6.1  
cloudml-hypertune  
其他 [Deep Learning Containers 相依元件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
gfortran  
gdb  
openjdk-8-jdk  
openjdk-8-jre-headless  
g++  
libio-all-perl  
libyaml-0-2  
其他 [Deep Learning Containers 相依元件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) 2.16 (Python 3.10) GPU (CUDA 12.x) Jun 28, 2025 Jun 28, 2026
- `us-docker.pkg.dev/vertex-ai/training/tf-gpu.2-16.py310:latest`
- `europe-docker.pkg.dev/vertex-ai/training/tf-gpu.2-16.py310:latest`
- `asia-docker.pkg.dev/vertex-ai/training/tf-gpu.2-16.py310:latest`

#### 隨附的相依元件

PyPI 套件 Ubuntu 套件 tensorflow 2.16.x (latest patch)  
sympy 1.12  
xgboost 2.0.3  
python-json-logger 2.0.7  
WebOb 1.8.7  
Paste 3.7.1  
webapp2 3.0.0b1  
mock 5.1.0  
google-cloud-resource-manager 1.6.1  
cloudml-hypertune  
其他 [Deep Learning Containers 相依元件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
gfortran  
gdb  
openjdk-8-jdk  
openjdk-8-jre-headless  
g++  
libio-all-perl  
libyaml-0-2  
其他 [Deep Learning Containers 相依元件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) 2.15 (Python 3.10) CPU only Nov 14, 2024 Nov 14, 2025
- `us-docker.pkg.dev/vertex-ai/training/tf-cpu.2-15.py310:latest`
- `europe-docker.pkg.dev/vertex-ai/training/tf-cpu.2-15.py310:latest`
- `asia-docker.pkg.dev/vertex-ai/training/tf-cpu.2-15.py310:latest`

#### 隨附的相依元件

PyPI 套件 Ubuntu 套件 tensorflow 2.15.x (latest patch)  
sympy 1.12  
xgboost 2.0.3  
python-json-logger 2.0.7  
WebOb 1.8.7  
Paste 3.7.1  
webapp2 3.0.0b1  
mock 5.1.0  
google-cloud-resource-manager 1.6.1  
cloudml-hypertune  
其他 [Deep Learning Containers 相依元件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
gfortran  
gdb  
openjdk-8-jdk  
openjdk-8-jre-headless  
g++  
libio-all-perl  
libyaml-0-2  
其他 [Deep Learning Containers 相依元件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) 2.15 (Python 3.10) GPU (CUDA 12.x) Nov 14, 2024 Nov 14, 2025
- `us-docker.pkg.dev/vertex-ai/training/tf-gpu.2-15.py310:latest`
- `europe-docker.pkg.dev/vertex-ai/training/tf-gpu.2-15.py310:latest`
- `asia-docker.pkg.dev/vertex-ai/training/tf-gpu.2-15.py310:latest`

#### 隨附的相依元件

PyPI 套件 Ubuntu 套件 tensorflow 2.15.x (latest patch)  
sympy 1.12  
xgboost 2.0.3  
python-json-logger 2.0.7  
WebOb 1.8.7  
Paste 3.7.1  
webapp2 3.0.0b1  
mock 5.1.0  
google-cloud-resource-manager 1.6.1  
cloudml-hypertune  
其他 [Deep Learning Containers 相依元件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
gfortran  
gdb  
openjdk-8-jdk  
openjdk-8-jre-headless  
g++  
libio-all-perl  
libyaml-0-2  
其他 [Deep Learning Containers 相依元件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) 2.15 (Python 3.10) TPU only Oct 23, 2024 Oct 23, 2025
- `us-docker.pkg.dev/vertex-ai/training/tf-tpu.2-15.cp310:latest`
- `europe-docker.pkg.dev/vertex-ai/training/tf-tpu.2-15.cp310:latest`
- `asia-docker.pkg.dev/vertex-ai/training/tf-tpu.2-15.cp310:latest`

#### 隨附的相依元件

PyPI 套件 Ubuntu 套件 tensorflow 2.15.x (latest patch)  
sympy 1.12  
xgboost 2.0.3  
python-json-logger 2.0.7  
WebOb 1.8.7  
Paste 3.7.1  
webapp2 3.0.0b1  
mock 5.1.0  
google-cloud-resource-manager 1.6.1  
cloudml-hypertune  
其他 [Deep Learning Containers 相依元件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
gfortran  
gdb  
openjdk-8-jdk  
openjdk-8-jre-headless  
g++  
libio-all-perl  
libyaml-0-2  
其他 [Deep Learning Containers 相依元件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) 2.14 (Python 3.10) CPU only Sep 26, 2024 Sep 26, 2025
- `us-docker.pkg.dev/vertex-ai/training/tf-cpu.2-14.py310:latest`
- `europe-docker.pkg.dev/vertex-ai/training/tf-cpu.2-14.py310:latest`
- `asia-docker.pkg.dev/vertex-ai/training/tf-cpu.2-14.py310:latest`

#### 隨附的相依元件

PyPI 套件 Ubuntu 套件 tensorflow 2.14.x (latest patch)  
sympy 1.12  
xgboost 2.0.3  
python-json-logger 2.0.7  
WebOb 1.8.7  
Paste 3.7.1  
webapp2 3.0.0b1  
mock 5.1.0  
google-cloud-resource-manager 1.6.1  
cloudml-hypertune  
其他 [Deep Learning Containers 相依元件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
gfortran  
gdb  
openjdk-8-jdk  
openjdk-8-jre-headless  
g++  
libio-all-perl  
libyaml-0-2  
其他 [Deep Learning Containers 相依元件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) 2.14 (Python 3.10) GPU (CUDA 11.x) Sep 26, 2024 Sep 26, 2025
- `us-docker.pkg.dev/vertex-ai/training/tf-gpu.2-14.py310:latest`
- `europe-docker.pkg.dev/vertex-ai/training/tf-gpu.2-14.py310:latest`
- `asia-docker.pkg.dev/vertex-ai/training/tf-gpu.2-14.py310:latest`

#### 隨附的相依元件

PyPI 套件 Ubuntu 套件 tensorflow 2.14.x (latest patch)  
sympy 1.12  
xgboost 2.0.3  
python-json-logger 2.0.7  
WebOb 1.8.7  
Paste 3.7.1  
webapp2 3.0.0b1  
mock 5.1.0  
google-cloud-resource-manager 1.6.1  
cloudml-hypertune  
其他 [Deep Learning Containers 相依元件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
gfortran  
gdb  
openjdk-8-jdk  
openjdk-8-jre-headless  
g++  
libio-all-perl  
libyaml-0-2  
其他 [Deep Learning Containers 相依元件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) 2.13 (Python 3.10) CPU only Jul 5, 2024 Jul 5, 2025
- `us-docker.pkg.dev/vertex-ai/training/tf-cpu.2-13.py310:latest`
- `europe-docker.pkg.dev/vertex-ai/training/tf-cpu.2-13.py310:latest`
- `asia-docker.pkg.dev/vertex-ai/training/tf-cpu.2-13.py310:latest`

#### 隨附的相依元件

PyPI 套件 Ubuntu 套件 tensorflow 2.13.x (latest patch)  
sympy 1.12  
xgboost 2.0.3  
python-json-logger 2.0.7  
WebOb 1.8.7  
Paste 3.7.1  
webapp2 3.0.0b1  
mock 5.1.0  
google-cloud-resource-manager 1.6.1  
cloudml-hypertune  
其他 [Deep Learning Containers 相依元件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
gfortran  
gdb  
openjdk-8-jdk  
openjdk-8-jre-headless  
g++  
libio-all-perl  
libyaml-0-2  
其他 [Deep Learning Containers 相依元件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) 2.13 (Python 3.10) GPU (CUDA 11.x) Jul 5, 2024 Jul 5, 2025
- `us-docker.pkg.dev/vertex-ai/training/tf-gpu.2-13.py310:latest`
- `europe-docker.pkg.dev/vertex-ai/training/tf-gpu.2-13.py310:latest`
- `asia-docker.pkg.dev/vertex-ai/training/tf-gpu.2-13.py310:latest`

#### 隨附的相依元件

PyPI 套件 Ubuntu 套件 tensorflow 2.13.x (latest patch)  
sympy 1.12  
xgboost 2.0.3  
python-json-logger 2.0.7  
WebOb 1.8.7  
Paste 3.7.1  
webapp2 3.0.0b1  
mock 5.1.0  
google-cloud-resource-manager 1.6.1  
cloudml-hypertune  
其他 [Deep Learning Containers 相依元件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
gfortran  
gdb  
openjdk-8-jdk  
openjdk-8-jre-headless  
g++  
libio-all-perl  
libyaml-0-2  
其他 [Deep Learning Containers 相依元件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) 2.12 (Python 3.10) CPU only Jun 30, 2024 Jun 30, 2025
- `us-docker.pkg.dev/vertex-ai/training/tf-cpu.2-12.py310:latest`
- `europe-docker.pkg.dev/vertex-ai/training/tf-cpu.2-12.py310:latest`
- `asia-docker.pkg.dev/vertex-ai/training/tf-cpu.2-12.py310:latest`

#### 隨附的相依元件

PyPI 套件 Ubuntu 套件 tensorflow 2.12.x (latest patch)  
sympy 1.10.1  
xgboost 1.6.2  
python-json-logger 2.0.4  
WebOb 1.8.7  
Paste 3.5.0  
webapp2 3.0.0b1  
mock 5.0.0  
google-cloud-resource-manager 1.6.1  
cloudml-hypertune  
其他 [Deep Learning Containers 相依元件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
gfortran  
gdb  
openjdk-8-jdk  
openjdk-8-jre-headless  
g++  
libio-all-perl  
libyaml-0-2  
其他 [Deep Learning Containers 相依元件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) 2.12 (Python 3.10) GPU (CUDA 11.x) Jun 30, 2024 Jun 30, 2025
- `us-docker.pkg.dev/vertex-ai/training/tf-gpu.2-12.py310:latest`
- `europe-docker.pkg.dev/vertex-ai/training/tf-gpu.2-12.py310:latest`
- `asia-docker.pkg.dev/vertex-ai/training/tf-gpu.2-12.py310:latest`

#### 隨附的相依元件

PyPI 套件 Ubuntu 套件 tensorflow 2.12.x (latest patch)  
sympy 1.10.1  
xgboost 1.6.2  
python-json-logger 2.0.4  
WebOb 1.8.7  
Paste 3.5.0  
webapp2 3.0.0b1  
mock 5.0.0  
google-cloud-resource-manager 1.6.1  
cloudml-hypertune  
其他 [Deep Learning Containers 相依元件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
gfortran  
gdb  
openjdk-8-jdk  
openjdk-8-jre-headless  
g++  
libio-all-perl  
libyaml-0-2  
其他 [Deep Learning Containers 相依元件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) 2.12 (Python 3.8) TPU only Jun 30, 2024 Jun 30, 2025
- `us-docker.pkg.dev/vertex-ai/training/tf-tpu.2-12:latest`
- `europe-docker.pkg.dev/vertex-ai/training/tf-tpu.2-12:latest`
- `asia-docker.pkg.dev/vertex-ai/training/tf-tpu.2-12:latest`

#### 隨附的相依元件

PyPI 套件 Ubuntu 套件 tensorflow 2.12.x (latest patch)  
sympy 1.10.1  
xgboost 1.6.2  
python-json-logger 2.0.4  
WebOb 1.8.7  
Paste 3.5.0  
webapp2 3.0.0b1  
mock 5.0.0  
google-cloud-resource-manager 1.6.1  
cloudml-hypertune  
其他 [Deep Learning Containers 相依元件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
gfortran  
gdb  
openjdk-8-jdk  
openjdk-8-jre-headless  
g++  
libio-all-perl  
libyaml-0-2  
其他 [Deep Learning Containers 相依元件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) 2.11 (Python 3.10) CPU only Nov 15, 2023 Nov 15, 2024
- `us-docker.pkg.dev/vertex-ai/training/tf-cpu.2-11.py310:latest`
- `europe-docker.pkg.dev/vertex-ai/training/tf-cpu.2-11.py310:latest`
- `asia-docker.pkg.dev/vertex-ai/training/tf-cpu.2-11.py310:latest`

#### 隨附的相依元件

PyPI 套件 Ubuntu 套件 tensorflow 2.11.x (latest patch)  
sympy 1.10.1  
xgboost 1.6.2  
python-json-logger 2.0.4  
WebOb 1.8.7  
Paste 3.5.0  
webapp2 3.0.0b1  
mock 5.0.0  
google-cloud-resource-manager 1.6.1  
cloudml-hypertune  
其他 [Deep Learning Containers 相依元件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
gfortran  
gdb  
openjdk-8-jdk  
openjdk-8-jre-headless  
g++  
libio-all-perl  
libyaml-0-2  
其他 [Deep Learning Containers 相依元件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) 2.11 (Python 3.10) GPU (CUDA 11.x) Nov 15, 2023 Nov 15, 2024
- `us-docker.pkg.dev/vertex-ai/training/tf-gpu.2-11.py310:latest`
- `europe-docker.pkg.dev/vertex-ai/training/tf-gpu.2-11.py310:latest`
- `asia-docker.pkg.dev/vertex-ai/training/tf-gpu.2-11.py310:latest`

#### 隨附的相依元件

PyPI 套件 Ubuntu 套件 tensorflow 2.11.x (latest patch)  
sympy 1.10.1  
xgboost 1.6.2  
python-json-logger 2.0.4  
WebOb 1.8.7  
Paste 3.5.0  
webapp2 3.0.0b1  
mock 5.0.0  
google-cloud-resource-manager 1.6.1  
cloudml-hypertune  
其他 [Deep Learning Containers 相依元件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
gfortran  
gdb  
openjdk-8-jdk  
openjdk-8-jre-headless  
g++  
libio-all-perl  
libyaml-0-2  
其他 [Deep Learning Containers 相依元件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) 2.11 (Python 3.7) CPU only Nov 15, 2023 Nov 15, 2024
- `us-docker.pkg.dev/vertex-ai/training/tf-cpu.2-11:latest`
- `europe-docker.pkg.dev/vertex-ai/training/tf-cpu.2-11:latest`
- `asia-docker.pkg.dev/vertex-ai/training/tf-cpu.2-11:latest`

#### 隨附的相依元件

PyPI 套件 Ubuntu 套件 tensorflow 2.11.x (latest patch)  
sympy 1.10.1  
xgboost 1.6.2  
python-json-logger 2.0.4  
WebOb 1.8.7  
Paste 3.5.0  
webapp2 3.0.0b1  
mock 5.0.0  
google-cloud-resource-manager 1.6.1  
cloudml-hypertune  
其他 [Deep Learning Containers 相依元件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
gfortran  
gdb  
openjdk-8-jdk  
openjdk-8-jre-headless  
g++  
libio-all-perl  
libyaml-0-2  
其他 [Deep Learning Containers 相依元件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) 2.11 (Python 3.7) GPU (CUDA 11.x) Nov 15, 2023 Nov 15, 2024
- `us-docker.pkg.dev/vertex-ai/training/tf-gpu.2-11:latest`
- `europe-docker.pkg.dev/vertex-ai/training/tf-gpu.2-11:latest`
- `asia-docker.pkg.dev/vertex-ai/training/tf-gpu.2-11:latest`

#### 隨附的相依元件

PyPI 套件 Ubuntu 套件 tensorflow 2.11.x (latest patch)  
sympy 1.10.1  
xgboost 1.6.2  
python-json-logger 2.0.4  
WebOb 1.8.7  
Paste 3.5.0  
webapp2 3.0.0b1  
mock 5.0.0  
google-cloud-resource-manager 1.6.1  
cloudml-hypertune  
其他 [Deep Learning Containers 相依元件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
gfortran  
gdb  
openjdk-8-jdk  
openjdk-8-jre-headless  
g++  
libio-all-perl  
libyaml-0-2  
其他 [Deep Learning Containers 相依元件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) 2.9 (Python 3.10) CPU only Nov 15, 2023 Nov 15, 2024
- `us-docker.pkg.dev/vertex-ai/training/tf-cpu.2-9.py310:latest`
- `europe-docker.pkg.dev/vertex-ai/training/tf-cpu.2-9.py310:latest`
- `asia-docker.pkg.dev/vertex-ai/training/tf-cpu.2-9.py310:latest`

#### 隨附的相依元件

PyPI 套件 Ubuntu 套件 tensorflow 2.9.x (latest patch)  
sympy 1.10.1  
xgboost 1.6.1  
python-json-logger 2.0.2  
WebOb 1.8.7  
Paste 3.5.0  
webapp2 3.0.0b1  
mock 4.0.3  
google-cloud-resource-manager 1.5.0  
cloudml-hypertune  
其他 [Deep Learning Containers 相依元件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
gfortran  
gdb  
openjdk-8-jdk  
openjdk-8-jre-headless  
g++  
libio-all-perl  
libyaml-0-2  
其他 [Deep Learning Containers 相依元件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) 2.9 (Python 3.10) GPU (CUDA 11.x) Nov 15, 2023 Nov 15, 2024
- `us-docker.pkg.dev/vertex-ai/training/tf-gpu.2-9.py310:latest`
- `europe-docker.pkg.dev/vertex-ai/training/tf-gpu.2-9.py310:latest`
- `asia-docker.pkg.dev/vertex-ai/training/tf-gpu.2-9.py310:latest`

#### 隨附的相依元件

PyPI 套件 Ubuntu 套件 tensorflow 2.9.x (latest patch)  
sympy 1.10.1  
xgboost 1.6.1  
python-json-logger 2.0.2  
WebOb 1.8.7  
Paste 3.5.0  
webapp2 3.0.0b1  
mock 4.0.3  
google-cloud-resource-manager 1.5.0  
cloudml-hypertune  
其他 [Deep Learning Containers 相依元件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
gfortran  
gdb  
openjdk-8-jdk  
openjdk-8-jre-headless  
g++  
libio-all-perl  
libyaml-0-2  
其他 [Deep Learning Containers 相依元件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) 2.9 (Python 3.7) CPU only Nov 15, 2023 Nov 15, 2024
- `us-docker.pkg.dev/vertex-ai/training/tf-cpu.2-9:latest`
- `europe-docker.pkg.dev/vertex-ai/training/tf-cpu.2-9:latest`
- `asia-docker.pkg.dev/vertex-ai/training/tf-cpu.2-9:latest`

#### 隨附的相依元件

PyPI 套件 Ubuntu 套件 tensorflow 2.9.x (latest patch)  
sympy 1.10.1  
xgboost 1.6.1  
python-json-logger 2.0.2  
WebOb 1.8.7  
Paste 3.5.0  
webapp2 3.0.0b1  
mock 4.0.3  
google-cloud-resource-manager 1.5.0  
cloudml-hypertune  
其他 [Deep Learning Containers 相依元件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
gfortran  
gdb  
openjdk-8-jdk  
openjdk-8-jre-headless  
g++  
libio-all-perl  
libyaml-0-2  
其他 [Deep Learning Containers 相依元件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) 2.9 (Python 3.7) GPU (CUDA 11.x) Nov 15, 2023 Nov 15, 2024
- `us-docker.pkg.dev/vertex-ai/training/tf-gpu.2-9:latest`
- `europe-docker.pkg.dev/vertex-ai/training/tf-gpu.2-9:latest`
- `asia-docker.pkg.dev/vertex-ai/training/tf-gpu.2-9:latest`

#### 隨附的相依元件

PyPI 套件 Ubuntu 套件 tensorflow 2.9.x (latest patch)  
sympy 1.10.1  
xgboost 1.6.1  
python-json-logger 2.0.2  
WebOb 1.8.7  
Paste 3.5.0  
webapp2 3.0.0b1  
mock 4.0.3  
google-cloud-resource-manager 1.5.0  
cloudml-hypertune  
其他 [Deep Learning Containers 相依元件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
gfortran  
gdb  
openjdk-8-jdk  
openjdk-8-jre-headless  
g++  
libio-all-perl  
libyaml-0-2  
其他 [Deep Learning Containers 相依元件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) 2.8 (Python 3.10) CPU only Nov 15, 2023 Nov 15, 2024
- `us-docker.pkg.dev/vertex-ai/training/tf-cpu.2-8.py310:latest`
- `europe-docker.pkg.dev/vertex-ai/training/tf-cpu.2-8.py310:latest`
- `asia-docker.pkg.dev/vertex-ai/training/tf-cpu.2-8.py310:latest`

#### 隨附的相依元件

PyPI 套件 Ubuntu 套件 tensorflow 2.8.x (latest patch)  
sympy 1.9  
xgboost 1.5.2  
python-json-logger 2.0.2  
WebOb 1.8.7  
Paste 3.5.0  
webapp2 3.0.0b1  
mock 4.0.3  
google-cloud-resource-manager 1.3.3  
cloudml-hypertune  
其他 [Deep Learning Containers 相依元件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
gfortran  
gdb  
openjdk-8-jdk  
openjdk-8-jre-headless  
g++  
libio-all-perl  
libyaml-0-2  
其他 [Deep Learning Containers 相依元件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) 2.8 (Python 3.10) GPU (CUDA 11.x) Nov 15, 2023 Nov 15, 2024
- `us-docker.pkg.dev/vertex-ai/training/tf-gpu.2-8.py310:latest`
- `europe-docker.pkg.dev/vertex-ai/training/tf-gpu.2-8.py310:latest`
- `asia-docker.pkg.dev/vertex-ai/training/tf-gpu.2-8.py310:latest`

#### 隨附的相依元件

PyPI 套件 Ubuntu 套件 tensorflow 2.8.x (latest patch)  
sympy 1.9  
xgboost 1.5.2  
python-json-logger 2.0.2  
WebOb 1.8.7  
Paste 3.5.0  
webapp2 3.0.0b1  
mock 4.0.3  
google-cloud-resource-manager 1.3.3  
cloudml-hypertune  
其他 [Deep Learning Containers 相依元件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
gfortran  
gdb  
openjdk-8-jdk  
openjdk-8-jre-headless  
g++  
libio-all-perl  
libyaml-0-2  
其他 [Deep Learning Containers 相依元件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) 2.8 (Python 3.7) CPU only Nov 15, 2023 Nov 15, 2024
- `us-docker.pkg.dev/vertex-ai/training/tf-cpu.2-8:latest`
- `europe-docker.pkg.dev/vertex-ai/training/tf-cpu.2-8:latest`
- `asia-docker.pkg.dev/vertex-ai/training/tf-cpu.2-8:latest`

#### 隨附的相依元件

PyPI 套件 Ubuntu 套件 tensorflow 2.8.x (latest patch)  
sympy 1.9  
xgboost 1.5.2  
python-json-logger 2.0.2  
WebOb 1.8.7  
Paste 3.5.0  
webapp2 3.0.0b1  
mock 4.0.3  
google-cloud-resource-manager 1.3.3  
cloudml-hypertune  
其他 [Deep Learning Containers 相依元件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
gfortran  
gdb  
openjdk-8-jdk  
openjdk-8-jre-headless  
g++  
libio-all-perl  
libyaml-0-2  
其他 [Deep Learning Containers 相依元件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) 2.8 (Python 3.7) GPU (CUDA 11.x) Nov 15, 2023 Nov 15, 2024
- `us-docker.pkg.dev/vertex-ai/training/tf-gpu.2-8:latest`
- `europe-docker.pkg.dev/vertex-ai/training/tf-gpu.2-8:latest`
- `asia-docker.pkg.dev/vertex-ai/training/tf-gpu.2-8:latest`

#### 隨附的相依元件

PyPI 套件 Ubuntu 套件 tensorflow 2.8.x (latest patch)  
sympy 1.9  
xgboost 1.5.2  
python-json-logger 2.0.2  
WebOb 1.8.7  
Paste 3.5.0  
webapp2 3.0.0b1  
mock 4.0.3  
google-cloud-resource-manager 1.3.3  
cloudml-hypertune  
其他 [Deep Learning Containers 相依元件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
gfortran  
gdb  
openjdk-8-jdk  
openjdk-8-jre-headless  
g++  
libio-all-perl  
libyaml-0-2  
其他 [Deep Learning Containers 相依元件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) 2.7 (Python 3.7) CPU only Sep 1, 2023 Sep 1, 2024
- `us-docker.pkg.dev/vertex-ai/training/tf-cpu.2-7:latest`
- `europe-docker.pkg.dev/vertex-ai/training/tf-cpu.2-7:latest`
- `asia-docker.pkg.dev/vertex-ai/training/tf-cpu.2-7:latest`

#### 隨附的相依元件

PyPI 套件 Ubuntu 套件 tensorflow 2.7.x (latest patch)  
sympy 1.9  
xgboost 1.5.0  
python-json-logger 2.0.2  
WebOb 1.8.7  
Paste 3.5.0  
webapp2 3.0.0b1  
mock 4.0.3  
google-cloud-resource-manager 1.3.1  
cloudml-hypertune  
其他 [Deep Learning Containers 相依元件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) curl  
libcurl3-dev  
wget  
zip  
unzip  
git  
vim  
build-essential  
ca-certificates  
pkg-config  
rsync  
ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
gfortran  
libpng-dev  
libjpeg-dev  
python3.7  
python3-dev  
python3.7-dev  
python3-pip  
python3-setuptools  
python2.7  
python-dev  
python-setuptools  
gdb  
openjdk-8-jdk  
openjdk-8-jre-headless  
g++  
zlib1g-dev  
libio-all-perl  
module-init-tools  
libsnappy-dev  
libyaml-0-2  
python-opencv  
2.7 (Python 3.7) GPU (CUDA 11.x) Sep 1, 2023 Sep 1, 2024
- `us-docker.pkg.dev/vertex-ai/training/tf-gpu.2-7:latest`
- `europe-docker.pkg.dev/vertex-ai/training/tf-gpu.2-7:latest`
- `asia-docker.pkg.dev/vertex-ai/training/tf-gpu.2-7:latest`

#### 隨附的相依元件

PyPI 套件 Ubuntu 套件 tensorflow 2.7.x (latest patch)  
sympy 1.9  
xgboost 1.5.0  
python-json-logger 2.0.2  
WebOb 1.8.7  
Paste 3.5.0  
webapp2 3.0.0b1  
mock 4.0.3  
google-cloud-resource-manager 1.3.1  
cloudml-hypertune  
其他 [Deep Learning Containers 相依元件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) curl  
libcurl3-dev  
wget  
zip  
unzip  
git  
vim  
build-essential  
ca-certificates  
pkg-config  
rsync  
ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
gfortran  
libpng-dev  
libjpeg-dev  
python3.7  
python3-dev  
python3.7-dev  
python3-pip  
python3-setuptools  
python2.7  
python-dev  
python-setuptools  
gdb  
openjdk-8-jdk  
openjdk-8-jre-headless  
g++  
zlib1g-dev  
libio-all-perl  
module-init-tools  
libsnappy-dev  
libyaml-0-2  
python-opencv  
2.6 (Python 3.7) CPU only Sep 1, 2023 Sep 1, 2024
- `us-docker.pkg.dev/vertex-ai/training/tf-cpu.2-6:latest`
- `europe-docker.pkg.dev/vertex-ai/training/tf-cpu.2-6:latest`
- `asia-docker.pkg.dev/vertex-ai/training/tf-cpu.2-6:latest`

#### 隨附的相依元件

PyPI 套件 Ubuntu 套件 tensorflow 2.6.x (latest patch)  
sympy 1.8  
xgboost 1.4.2  
python-json-logger 2.0.2  
WebOb 1.8.7  
Paste 3.5.0  
webapp2 3.0.0b1  
mock 4.0.3  
google-cloud-resource-manager 1.0.2  
cloudml-hypertune  
其他 [Deep Learning Containers 相依元件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) curl  
libcurl3-dev  
wget  
zip  
unzip  
git  
vim  
build-essential  
ca-certificates  
pkg-config  
rsync  
ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
gfortran  
libpng-dev  
libjpeg-dev  
python3.7  
python3-dev  
python3.7-dev  
python3-pip  
python3-setuptools  
python2.7  
python-dev  
python-setuptools  
gdb  
openjdk-8-jdk  
openjdk-8-jre-headless  
g++  
zlib1g-dev  
libio-all-perl  
module-init-tools  
libsnappy-dev  
libyaml-0-2  
python-opencv  
2.6 (Python 3.7) GPU (CUDA 11.x) Sep 1, 2023 Sep 1, 2024
- `us-docker.pkg.dev/vertex-ai/training/tf-gpu.2-6:latest`
- `europe-docker.pkg.dev/vertex-ai/training/tf-gpu.2-6:latest`
- `asia-docker.pkg.dev/vertex-ai/training/tf-gpu.2-6:latest`

#### 隨附的相依元件

PyPI 套件 Ubuntu 套件 tensorflow 2.6.x (latest patch)  
sympy 1.8  
xgboost 1.4.2  
python-json-logger 2.0.2  
WebOb 1.8.7  
Paste 3.5.0  
webapp2 3.0.0b1  
mock 4.0.3  
google-cloud-resource-manager 1.0.2  
cloudml-hypertune  
其他 [Deep Learning Containers 相依元件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) curl  
libcurl3-dev  
wget  
zip  
unzip  
git  
vim  
build-essential  
ca-certificates  
pkg-config  
rsync  
ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
gfortran  
libpng-dev  
libjpeg-dev  
python3.7  
python3-dev  
python3.7-dev  
python3-pip  
python3-setuptools  
python2.7  
python-dev  
python-setuptools  
gdb  
openjdk-8-jdk  
openjdk-8-jre-headless  
g++  
zlib1g-dev  
libio-all-perl  
module-init-tools  
libsnappy-dev  
libyaml-0-2  
python-opencv  
2.5 (Python 3.7) CPU only Sep 1, 2023 Sep 1, 2024
- `us-docker.pkg.dev/vertex-ai/training/tf-cpu.2-5:latest`
- `europe-docker.pkg.dev/vertex-ai/training/tf-cpu.2-5:latest`
- `asia-docker.pkg.dev/vertex-ai/training/tf-cpu.2-5:latest`

#### 隨附的相依元件

PyPI 套件 Ubuntu 套件 tensorflow 2.5.x (latest patch)  
sympy 1.8  
xgboost 1.4.0  
PyYAML 3.13  
python-json-logger 2.0.1  
WebOb 1.8.7  
Paste 3.5.0  
webapp2 3.0.0b1  
mock 4.0.3  
google-cloud-resource-manager 0.30.3  
cloudml-hypertune  
其他 [Deep Learning Containers 相依元件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) curl  
libcurl3-dev  
wget  
zip  
unzip  
git  
vim  
build-essential  
ca-certificates  
pkg-config  
rsync  
ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
gfortran  
libpng-dev  
libjpeg-dev  
python3.7  
python3-dev  
python3.7-dev  
python3-pip  
python3-setuptools  
python2.7  
python-dev  
python-setuptools  
gdb  
openjdk-8-jdk  
openjdk-8-jre-headless  
g++  
zlib1g-dev  
libio-all-perl  
module-init-tools  
libsnappy-dev  
libyaml-0-2  
python-opencv  
2.5 (Python 3.7) GPU (CUDA 11.x) Sep 1, 2023 Sep 1, 2024
- `us-docker.pkg.dev/vertex-ai/training/tf-gpu.2-5:latest`
- `europe-docker.pkg.dev/vertex-ai/training/tf-gpu.2-5:latest`
- `asia-docker.pkg.dev/vertex-ai/training/tf-gpu.2-5:latest`

#### 隨附的相依元件

PyPI 套件 Ubuntu 套件 tensorflow 2.5.x (latest patch)  
sympy 1.8  
xgboost 1.4.0  
PyYAML 3.13  
python-json-logger 2.0.1  
WebOb 1.8.7  
Paste 3.5.0  
webapp2 3.0.0b1  
mock 4.0.3  
google-cloud-resource-manager 0.30.3  
cloudml-hypertune  
其他 [Deep Learning Containers 相依元件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) curl  
libcurl3-dev  
wget  
zip  
unzip  
git  
vim  
build-essential  
ca-certificates  
pkg-config  
rsync  
ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
gfortran  
libpng-dev  
libjpeg-dev  
python3.7  
python3-dev  
python3.7-dev  
python3-pip  
python3-setuptools  
python2.7  
python-dev  
python-setuptools  
gdb  
openjdk-8-jdk  
openjdk-8-jre-headless  
g++  
zlib1g-dev  
libio-all-perl  
module-init-tools  
libsnappy-dev  
libyaml-0-2  
python-opencv  
2.4 (Python 3.7) CPU only Sep 1, 2023 Sep 1, 2024
- `us-docker.pkg.dev/vertex-ai/training/tf-cpu.2-4:latest`
- `europe-docker.pkg.dev/vertex-ai/training/tf-cpu.2-4:latest`
- `asia-docker.pkg.dev/vertex-ai/training/tf-cpu.2-4:latest`

#### 隨附的相依元件

PyPI 套件 Ubuntu 套件 tensorflow 2.4.x (latest patch)  
numpy 1.19.4  
pandas 1.1.5  
scipy 1.5.4  
scikit-learn 0.24.0  
sympy 1.7.1  
statsmodels 0.12.1  
xgboost 1.3.1  
oauth2client 4.1.3  
httplib2 0.15.0  
python-dateutil 2.8.1  
six 1.15.0  
future 0.18.2  
PyYAML 3.13  
wrapt 1.12.1  
crcmod 1.7  
google-api-python-client 1.9.0  
python-json-logger 2.0.1  
wheel 0.36.2  
WebOb 1.8.6  
Paste 3.5.0  
tornado 5.1.1  
grpcio 1.32.0  
requests 2.25.1  
webapp2 3.0.0b1  
mock 4.0.3  
google-cloud-bigquery 2.6.1  
google-cloud-bigtable 1.6.1  
google-cloud-datastore 2.1.0  
google-cloud-logging 1.15.0  
google-cloud-pubsub 2.2.0  
google-cloud-resource-manager 0.30.3  
google-cloud-storage 1.35.0  
joblib 1.0.0  
cloudml-hypertune  
psutil 5.8.0 curl  
libcurl3-dev  
wget  
zip  
unzip  
git  
vim  
build-essential  
ca-certificates  
pkg-config  
rsync  
ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
gfortran  
libpng-dev  
libjpeg-dev  
python3.7  
python3-dev  
python3.7-dev  
python3-pip  
python3-setuptools  
python2.7  
python-dev  
python-setuptools  
gdb  
openjdk-8-jdk  
openjdk-8-jre-headless  
g++  
zlib1g-dev  
libio-all-perl  
module-init-tools  
libsnappy-dev  
libyaml-0-2  
python-opencv  
2.4 (Python 3.7) GPU (CUDA 11.x) Sep 1, 2023 Sep 1, 2024
- `us-docker.pkg.dev/vertex-ai/training/tf-gpu.2-4:latest`
- `europe-docker.pkg.dev/vertex-ai/training/tf-gpu.2-4:latest`
- `asia-docker.pkg.dev/vertex-ai/training/tf-gpu.2-4:latest`

#### 隨附的相依元件

PyPI 套件 Ubuntu 套件 tensorflow 2.4.x (latest patch)  
numpy 1.19.4  
pandas 1.1.5  
scipy 1.5.4  
scikit-learn 0.24.0  
sympy 1.7.1  
statsmodels 0.12.1  
xgboost 1.3.1  
oauth2client 4.1.3  
httplib2 0.15.0  
python-dateutil 2.8.1  
six 1.15.0  
future 0.18.2  
PyYAML 3.13  
wrapt 1.12.1  
crcmod 1.7  
google-api-python-client 1.9.0  
python-json-logger 2.0.1  
wheel 0.36.2  
WebOb 1.8.6  
Paste 3.5.0  
tornado 5.1.1  
grpcio 1.32.0  
requests 2.25.1  
webapp2 3.0.0b1  
mock 4.0.3  
google-cloud-bigquery 2.6.1  
google-cloud-bigtable 1.6.1  
google-cloud-datastore 2.1.0  
google-cloud-logging 1.15.0  
google-cloud-pubsub 2.2.0  
google-cloud-resource-manager 0.30.3  
google-cloud-storage 1.35.0  
joblib 1.0.0  
cloudml-hypertune  
psutil 5.8.0 curl  
libcurl3-dev  
wget  
zip  
unzip  
git  
vim  
build-essential  
ca-certificates  
pkg-config  
rsync  
ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
gfortran  
libpng-dev  
libjpeg-dev  
python3.7  
python3-dev  
python3.7-dev  
python3-pip  
python3-setuptools  
python2.7  
python-dev  
python-setuptools  
gdb  
openjdk-8-jdk  
openjdk-8-jre-headless  
g++  
zlib1g-dev  
libio-all-perl  
module-init-tools  
libsnappy-dev  
libyaml-0-2  
python-opencv  
2.3 (Python 3.7) CPU only Sep 1, 2023 Sep 1, 2024
- `us-docker.pkg.dev/vertex-ai/training/tf-cpu.2-3:latest`
- `europe-docker.pkg.dev/vertex-ai/training/tf-cpu.2-3:latest`
- `asia-docker.pkg.dev/vertex-ai/training/tf-cpu.2-3:latest`

#### 隨附的相依元件

PyPI 套件 Ubuntu 套件 tensorflow 2.3.x (latest patch)  
numpy 1.18.5  
pandas 1.1.3  
scipy 1.4.1  
scikit-learn 0.23.2  
sympy 1.6.2  
statsmodels 0.12.0  
xgboost 1.2.1  
oauth2client 4.1.3  
httplib2 0.15.0  
python-dateutil 2.8.1  
six 1.15.0  
future 0.18.2  
PyYAML 3.13  
wrapt 1.12.1  
crcmod 1.7  
google-api-python-client 1.9.0  
python-json-logger 2.0.1  
wheel 0.35.1  
WebOb 1.8.6  
Paste 3.5.0  
tornado 5.1.1  
grpcio 1.33.1  
requests 2.24.0  
webapp2 3.0.0b1  
mock 4.0.2  
google-cloud-bigquery 2.2.0  
google-cloud-bigtable 1.5.1  
google-cloud-datastore 1.15.3  
google-cloud-logging 1.15.0  
google-cloud-pubsub 2.1.0  
google-cloud-resource-manager 0.30.2  
google-cloud-storage 1.32.0  
joblib 0.17.0  
cloudml-hypertune  
psutil 5.7.2 curl  
libcurl3-dev  
wget  
zip  
unzip  
git  
vim  
build-essential  
ca-certificates  
pkg-config  
rsync  
ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
gfortran  
libpng-dev  
libjpeg-dev  
python3.7  
python3-dev  
python3.7-dev  
python3-pip  
python3-setuptools  
python2.7  
python-dev  
python-setuptools  
gdb  
openjdk-8-jdk  
openjdk-8-jre-headless  
g++  
zlib1g-dev  
libio-all-perl  
module-init-tools  
libsnappy-dev  
libyaml-0-2  
python-opencv  
2.3 (Python 3.7) GPU (CUDA 11.x) Sep 1, 2023 Sep 1, 2024
- `us-docker.pkg.dev/vertex-ai/training/tf-gpu.2-3:latest`
- `europe-docker.pkg.dev/vertex-ai/training/tf-gpu.2-3:latest`
- `asia-docker.pkg.dev/vertex-ai/training/tf-gpu.2-3:latest`

#### 隨附的相依元件

PyPI 套件 Ubuntu 套件 tensorflow 2.3.x (latest patch)  
numpy 1.18.5  
pandas 1.1.3  
scipy 1.4.1  
scikit-learn 0.23.2  
sympy 1.6.2  
statsmodels 0.12.0  
xgboost 1.2.1  
oauth2client 4.1.3  
httplib2 0.15.0  
python-dateutil 2.8.1  
six 1.15.0  
future 0.18.2  
PyYAML 3.13  
wrapt 1.12.1  
crcmod 1.7  
google-api-python-client 1.9.0  
python-json-logger 2.0.1  
wheel 0.35.1  
WebOb 1.8.6  
Paste 3.5.0  
tornado 5.1.1  
grpcio 1.33.1  
requests 2.24.0  
webapp2 3.0.0b1  
mock 4.0.2  
google-cloud-bigquery 2.2.0  
google-cloud-bigtable 1.5.1  
google-cloud-datastore 1.15.3  
google-cloud-logging 1.15.0  
google-cloud-pubsub 2.1.0  
google-cloud-resource-manager 0.30.2  
google-cloud-storage 1.32.0  
joblib 0.17.0  
cloudml-hypertune  
psutil 5.7.2 curl  
libcurl3-dev  
wget  
zip  
unzip  
git  
vim  
build-essential  
ca-certificates  
pkg-config  
rsync  
ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
gfortran  
libpng-dev  
libjpeg-dev  
python3.7  
python3-dev  
python3.7-dev  
python3-pip  
python3-setuptools  
python2.7  
python-dev  
python-setuptools  
gdb  
openjdk-8-jdk  
openjdk-8-jre-headless  
g++  
zlib1g-dev  
libio-all-perl  
module-init-tools  
libsnappy-dev  
libyaml-0-2  
python-opencv  
2.2 (Python 3.7) CPU only Sep 1, 2023 Sep 1, 2024
- `us-docker.pkg.dev/vertex-ai/training/tf-cpu.2-2:latest`
- `europe-docker.pkg.dev/vertex-ai/training/tf-cpu.2-2:latest`
- `asia-docker.pkg.dev/vertex-ai/training/tf-cpu.2-2:latest`

#### 隨附的相依元件

PyPI 套件 Ubuntu 套件 tensorflow 2.2.x (latest patch)  
numpy 1.18.5  
pandas 1.0.4  
scipy 1.4.1  
scikit-learn 0.23.1  
sympy 1.6  
statsmodels 0.11.1  
xgboost 1.1.1  
oauth2client 4.1.3  
httplib2 0.18.1  
python-dateutil 2.8.1  
six 1.15.0  
future 0.18.2  
PyYAML 5.3.1  
wrapt 1.12.1  
crcmod 1.7  
google-api-python-client 1.9.3  
python-json-logger 0.1.11  
wheel 0.34.2  
WebOb 1.8.6  
Paste 3.4.1  
tornado 5.1.1  
grpcio 1.29.0  
requests 2.23.0  
webapp2 3.0.0b1  
mock 4.0.2  
google-cloud-bigquery 1.25.0  
google-cloud-bigtable 1.2.1  
google-cloud-datastore 1.12.0  
google-cloud-logging 1.15.0  
google-cloud-pubsub 1.6.0  
google-cloud-resource-manager 0.30.2  
google-cloud-storage 1.29.0  
joblib 0.15.1  
cloudml-hypertune  
psutil 5.7.0 curl  
libcurl3-dev  
wget  
zip  
unzip  
git  
vim  
build-essential  
ca-certificates  
pkg-config  
rsync  
ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
gfortran  
libpng-dev  
libjpeg-dev  
python3.7  
python3-dev  
python3.7-dev  
python3-pip  
python3-setuptools  
python2.7  
python-dev  
python-setuptools  
gdb  
openjdk-8-jdk  
openjdk-8-jre-headless  
g++  
zlib1g-dev  
libio-all-perl  
module-init-tools  
libsnappy-dev  
libyaml-0-2  
python-opencv  
2.2 (Python 3.7) GPU (CUDA 11.x) Sep 1, 2023 Sep 1, 2024
- `us-docker.pkg.dev/vertex-ai/training/tf-gpu.2-2:latest`
- `europe-docker.pkg.dev/vertex-ai/training/tf-gpu.2-2:latest`
- `asia-docker.pkg.dev/vertex-ai/training/tf-gpu.2-2:latest`

#### 隨附的相依元件

PyPI 套件 Ubuntu 套件 tensorflow 2.2.x (latest patch)  
numpy 1.18.5  
pandas 1.0.4  
scipy 1.4.1  
scikit-learn 0.23.1  
sympy 1.6  
statsmodels 0.11.1  
xgboost 1.1.1  
oauth2client 4.1.3  
httplib2 0.18.1  
python-dateutil 2.8.1  
six 1.15.0  
future 0.18.2  
PyYAML 5.3.1  
wrapt 1.12.1  
crcmod 1.7  
google-api-python-client 1.9.3  
python-json-logger 0.1.11  
wheel 0.34.2  
WebOb 1.8.6  
Paste 3.4.1  
tornado 5.1.1  
grpcio 1.29.0  
requests 2.23.0  
webapp2 3.0.0b1  
mock 4.0.2  
google-cloud-bigquery 1.25.0  
google-cloud-bigtable 1.2.1  
google-cloud-datastore 1.12.0  
google-cloud-logging 1.15.0  
google-cloud-pubsub 1.6.0  
google-cloud-resource-manager 0.30.2  
google-cloud-storage 1.29.0  
joblib 0.15.1  
cloudml-hypertune  
psutil 5.7.0 curl  
libcurl3-dev  
wget  
zip  
unzip  
git  
vim  
build-essential  
ca-certificates  
pkg-config  
rsync  
ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
gfortran  
libpng-dev  
libjpeg-dev  
python3.7  
python3-dev  
python3.7-dev  
python3-pip  
python3-setuptools  
python2.7  
python-dev  
python-setuptools  
gdb  
openjdk-8-jdk  
openjdk-8-jre-headless  
g++  
zlib1g-dev  
libio-all-perl  
module-init-tools  
libsnappy-dev  
libyaml-0-2  
python-opencv  
2.1 (Python 3.7) CPU only Sep 1, 2023 Sep 1, 2024
- `us-docker.pkg.dev/vertex-ai/training/tf-cpu.2-1:latest`
- `europe-docker.pkg.dev/vertex-ai/training/tf-cpu.2-1:latest`
- `asia-docker.pkg.dev/vertex-ai/training/tf-cpu.2-1:latest`

#### 隨附的相依元件

PyPI 套件 Ubuntu 套件 tensorflow 2.1.0  
numpy 1.18.0  
pandas 0.25.3  
scipy 1.4.1  
scikit-learn 0.22.1  
sympy 1.5  
statsmodels 0.10.2  
xgboost 0.90  
oauth2client 4.1.3  
httplib2 0.15.0  
python-dateutil 2.8.1  
six 1.13.0  
future 0.18.2  
PyYAML 5.2  
wrapt 1.11.2  
crcmod 1.7  
google-api-python-client 1.7.11  
python-json-logger 0.1.11  
wheel 0.33.6  
WebOb 1.8.5  
Paste 3.2.3  
tornado 5.1.1  
grpcio 1.26.0  
requests 2.22.0  
webapp2 3.0.0b1  
mock 3.0.5  
google-cloud-bigquery 1.23.1  
google-cloud-bigtable 1.2.0  
google-cloud-datastore 1.10.0  
google-cloud-logging 1.14.0  
google-cloud-pubsub 1.1.0  
google-cloud-resource-manager 0.30.0  
google-cloud-storage 1.23.0  
joblib 0.14.1  
cloudml-hypertune  
psutil 5.7.0  
curl  
libcurl3-dev  
wget  
zip  
unzip  
git  
vim  
build-essential  
ca-certificates  
pkg-config  
rsync  
ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
gfortran  
libpng-dev  
libjpeg-dev  
python3.7  
python3-dev  
python3.7-dev  
python3-pip  
python3-setuptools  
python2.7  
python-dev  
python-setuptools  
gdb  
openjdk-8-jdk  
openjdk-8-jre-headless  
g++  
zlib1g-dev  
libio-all-perl  
module-init-tools  
libsnappy-dev  
libyaml-0-2  
python-opencv  
2.1 (Python 3.7) GPU (CUDA 11.x) Sep 1, 2023 Sep 1, 2024
- `us-docker.pkg.dev/vertex-ai/training/tf-gpu.2-1:latest`
- `europe-docker.pkg.dev/vertex-ai/training/tf-gpu.2-1:latest`
- `asia-docker.pkg.dev/vertex-ai/training/tf-gpu.2-1:latest`

#### 隨附的相依元件

PyPI 套件 Ubuntu 套件 tensorflow 2.1.0  
numpy 1.18.0  
pandas 0.25.3  
scipy 1.4.1  
scikit-learn 0.22.1  
sympy 1.5  
statsmodels 0.10.2  
xgboost 0.90  
oauth2client 4.1.3  
httplib2 0.15.0  
python-dateutil 2.8.1  
six 1.13.0  
future 0.18.2  
PyYAML 5.2  
wrapt 1.11.2  
crcmod 1.7  
google-api-python-client 1.7.11  
python-json-logger 0.1.11  
wheel 0.33.6  
WebOb 1.8.5  
Paste 3.2.3  
tornado 5.1.1  
grpcio 1.26.0  
requests 2.22.0  
webapp2 3.0.0b1  
mock 3.0.5  
google-cloud-bigquery 1.23.1  
google-cloud-bigtable 1.2.0  
google-cloud-datastore 1.10.0  
google-cloud-logging 1.14.0  
google-cloud-pubsub 1.1.0  
google-cloud-resource-manager 0.30.0  
google-cloud-storage 1.23.0  
joblib 0.14.1  
cloudml-hypertune  
psutil 5.7.0  
curl  
libcurl3-dev  
wget  
zip  
unzip  
git  
vim  
build-essential  
ca-certificates  
pkg-config  
rsync  
ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
gfortran  
libpng-dev  
libjpeg-dev  
python3.7  
python3-dev  
python3.7-dev  
python3-pip  
python3-setuptools  
python2.7  
python-dev  
python-setuptools  
gdb  
openjdk-8-jdk  
openjdk-8-jre-headless  
g++  
zlib1g-dev  
libio-all-perl  
module-init-tools  
libsnappy-dev  
libyaml-0-2  
python-opencv  
1.15 (Python 3.7) CPU only Sep 1, 2023 Sep 1, 2024
- `us-docker.pkg.dev/vertex-ai/training/tf-cpu.1-15:latest`
- `europe-docker.pkg.dev/vertex-ai/training/tf-cpu.1-15:latest`
- `asia-docker.pkg.dev/vertex-ai/training/tf-cpu.1-15:latest`

#### 隨附的相依元件

PyPI 套件 Ubuntu 套件 tensorflow 1.15.0  
numpy 1.16.5  
pandas 0.24.2  
scipy 1.2.2  
scikit-learn 0.20.4  
sympy 1.4  
statsmodels 0.10.1  
xgboost 0.82  
oauth2client 4.1.3  
httplib2 0.12.0  
python-dateutil 2.7.5  
argparse 1.4.0  
six 1.12.0  
future 0.17.1  
PyYAML 3.13  
wrapt 1.11.1  
crcmod 1.7  
google-api-python-client 1.7.8  
python-json-logger 0.1.10  
wheel 0.32.3  
WebOb 1.8.5  
Paste 3.0.6  
tornado 5.1.1  
grpcio 1.18.0  
requests 2.19.0  
webapp2 3.0.0b1  
mock 2.0.0  
google-cloud-bigquery 1.20.0  
google-cloud-bigtable 1.0.0  
google-cloud-datastore 1.9.0  
google-cloud-logging 1.12.1  
google-cloud-pubsub 1.0.0  
google-cloud-resource-manager 0.29.2  
google-cloud-storage 1.19.1  
joblib 0.13.0  
cloudml-hypertune  
psutil 5.7.0  
curl  
libcurl3-dev  
wget  
zip  
unzip  
git  
vim  
build-essential  
ca-certificates  
pkg-config  
rsync  
ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
gfortran  
libpng-dev  
libjpeg-dev  
python3.7  
python3-dev  
python3.7-dev  
python3-pip  
python3-setuptools  
python2.7  
python-dev  
python-setuptools  
gdb  
openjdk-8-jdk  
openjdk-8-jre-headless  
g++  
zlib1g-dev  
libio-all-perl  
module-init-tools  
libsnappy-dev  
libyaml-0-2  
python-opencv  
1.15 (Python 3.7) GPU (CUDA 11.x) Sep 1, 2023 Sep 1, 2024
- `us-docker.pkg.dev/vertex-ai/training/tf-gpu.1-15:latest`
- `europe-docker.pkg.dev/vertex-ai/training/tf-gpu.1-15:latest`
- `asia-docker.pkg.dev/vertex-ai/training/tf-gpu.1-15:latest`

#### 隨附的相依元件

PyPI 套件 Ubuntu 套件 tensorflow 1.15.0  
numpy 1.16.5  
pandas 0.24.2  
scipy 1.2.2  
scikit-learn 0.20.4  
sympy 1.4  
statsmodels 0.10.1  
xgboost 0.82  
oauth2client 4.1.3  
httplib2 0.12.0  
python-dateutil 2.7.5  
argparse 1.4.0  
six 1.12.0  
future 0.17.1  
PyYAML 3.13  
wrapt 1.11.1  
crcmod 1.7  
google-api-python-client 1.7.8  
python-json-logger 0.1.10  
wheel 0.32.3  
WebOb 1.8.5  
Paste 3.0.6  
tornado 5.1.1  
grpcio 1.18.0  
requests 2.19.0  
webapp2 3.0.0b1  
mock 2.0.0  
google-cloud-bigquery 1.20.0  
google-cloud-bigtable 1.0.0  
google-cloud-datastore 1.9.0  
google-cloud-logging 1.12.1  
google-cloud-pubsub 1.0.0  
google-cloud-resource-manager 0.29.2  
google-cloud-storage 1.19.1  
joblib 0.13.0  
cloudml-hypertune  
psutil 5.7.0  
curl  
libcurl3-dev  
wget  
zip  
unzip  
git  
vim  
build-essential  
ca-certificates  
pkg-config  
rsync  
ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
gfortran  
libpng-dev  
libjpeg-dev  
python3.7  
python3-dev  
python3.7-dev  
python3-pip  
python3-setuptools  
python2.7  
python-dev  
python-setuptools  
gdb  
openjdk-8-jdk  
openjdk-8-jre-headless  
g++  
zlib1g-dev  
libio-all-perl  
module-init-tools  
libsnappy-dev  
libyaml-0-2  
python-opencv  

### PyTorch

機器學習架構版本 支援的加速器（以及適用的 CUDA 版本，若適用） 修補程式與支援結束日期 可用性結束日期 支援的映像檔 2.4 (Python 3.10) CPU only Jul 24, 2025 Jul 24, 2026
- `us-docker.pkg.dev/vertex-ai/training/pytorch-xla.2-4.py310:latest`
- `europe-docker.pkg.dev/vertex-ai/training/pytorch-xla.2-4.py310:latest`
- `asia-docker.pkg.dev/vertex-ai/training/pytorch-xla.2-4.py310:latest`

#### 隨附的相依元件

PyPI 套件 Ubuntu 套件 PyTorch 2.4.x (latest patch)  
pandas 2.2.3  
absl-py 2.1.0  
cloud-tpu-client 0.10  
python-json-logger 3.2.1  
scikit-learn 1.6.1  
cloudml-hypertune  
其他 [Deep Learning Containers 相依元件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) curl  
libcurl3-dev  
wget  
zip  
unzip  
git  
vim  
build-essential  
ca-certificates  
pkg-config  
rsync  
ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
gfortran  
libpng-dev  
libjpeg-dev  
python3.8  
python3-dev  
python3.7-dev  
python3-pip  
python3-setuptools  
gdb  
openjdk-8-jdk  
openjdk-8-jre-headless  
g++  
zlib1g-dev  
libio-all-perl  
module-init-tools  
libsnappy-dev  
libyaml-0-2  
python-opencv  
2.4 (Python 3.10) GPU only (CUDA 12.x) Jul 24, 2025 Jul 24, 2026
- `us-docker.pkg.dev/vertex-ai/training/pytorch-gpu.2-4.py310:latest`
- `europe-docker.pkg.dev/vertex-ai/training/pytorch-gpu.2-4.py310:latest`
- `asia-docker.pkg.dev/vertex-ai/training/pytorch-gpu.2-4.py310:latest`

#### 隨附的相依元件

PyPI 套件 Ubuntu 套件 PyTorch 2.4.x (latest patch)  
pandas 2.2.3  
absl-py 2.1.0  
cloud-tpu-client 0.10  
python-json-logger 3.2.1  
scikit-learn 1.6.1  
cloudml-hypertune  
其他 [Deep Learning Containers 相依元件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) curl  
libcurl3-dev  
wget  
zip  
unzip  
git  
vim  
build-essential  
ca-certificates  
pkg-config  
rsync  
ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
gfortran  
libpng-dev  
libjpeg-dev  
python3.8  
python3-dev  
python3.7-dev  
python3-pip  
python3-setuptools  
gdb  
openjdk-8-jdk  
openjdk-8-jre-headless  
g++  
zlib1g-dev  
libio-all-perl  
module-init-tools  
libsnappy-dev  
libyaml-0-2  
python-opencv  
2.3 (Python 3.10) CPU only Apr 24, 2025 Apr 24, 2026
- `us-docker.pkg.dev/vertex-ai/training/pytorch-xla.2-3.py310:latest`
- `europe-docker.pkg.dev/vertex-ai/training/pytorch-xla.2-3.py310:latest`
- `asia-docker.pkg.dev/vertex-ai/training/pytorch-xla.2-3.py310:latest`

#### 隨附的相依元件

PyPI 套件 Ubuntu 套件 PyTorch 2.3.x (latest patch)  
absl-py 2.1.0  
cloud-tpu-client 0.10  
python-json-logger 2.0.7  
cloudml-hypertune  
其他 [Deep Learning Containers 相依元件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) curl  
libcurl3-dev  
wget  
zip  
unzip  
git  
vim  
build-essential  
ca-certificates  
pkg-config  
rsync  
ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
gfortran  
libpng-dev  
libjpeg-dev  
python3.8  
python3-dev  
python3.7-dev  
python3-pip  
python3-setuptools  
gdb  
openjdk-8-jdk  
openjdk-8-jre-headless  
g++  
zlib1g-dev  
libio-all-perl  
module-init-tools  
libsnappy-dev  
libyaml-0-2  
python-opencv  
2.3 (Python 3.10) GPU only (CUDA 12.x) Apr 24, 2025 Apr 24, 2026
- `us-docker.pkg.dev/vertex-ai/training/pytorch-gpu.2-3.py310:latest`
- `europe-docker.pkg.dev/vertex-ai/training/pytorch-gpu.2-3.py310:latest`
- `asia-docker.pkg.dev/vertex-ai/training/pytorch-gpu.2-3.py310:latest`

#### 隨附的相依元件

PyPI 套件 Ubuntu 套件 PyTorch 2.3.x (latest patch)  
absl-py 2.1.0  
cloud-tpu-client 0.10  
python-json-logger 2.0.7  
cloudml-hypertune  
其他 [Deep Learning Containers 相依元件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) curl  
libcurl3-dev  
wget  
zip  
unzip  
git  
vim  
build-essential  
ca-certificates  
pkg-config  
rsync  
ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
gfortran  
libpng-dev  
libjpeg-dev  
python3.8  
python3-dev  
python3.7-dev  
python3-pip  
python3-setuptools  
gdb  
openjdk-8-jdk  
openjdk-8-jre-headless  
g++  
zlib1g-dev  
libio-all-perl  
module-init-tools  
libsnappy-dev  
libyaml-0-2  
python-opencv  
2.2 (Python 3.10) CPU only Jan 30, 2025 Oct 23, 2026
- `us-docker.pkg.dev/vertex-ai/training/pytorch-xla.2-2.py310:latest`
- `europe-docker.pkg.dev/vertex-ai/training/pytorch-xla.2-2.py310:latest`
- `asia-docker.pkg.dev/vertex-ai/training/pytorch-xla.2-2.py310:latest`

#### 隨附的相依元件

PyPI 套件 Ubuntu 套件 PyTorch 2.2.x (latest patch)  
absl-py 2.1.0  
cloud-tpu-client 0.10  
python-json-logger 2.0.7  
cloudml-hypertune  
其他 [Deep Learning Containers 相依元件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) curl  
libcurl3-dev  
wget  
zip  
unzip  
git  
vim  
build-essential  
ca-certificates  
pkg-config  
rsync  
ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
gfortran  
libpng-dev  
libjpeg-dev  
python3.8  
python3-dev  
python3.7-dev  
python3-pip  
python3-setuptools  
gdb  
openjdk-8-jdk  
openjdk-8-jre-headless  
g++  
zlib1g-dev  
libio-all-perl  
module-init-tools  
libsnappy-dev  
libyaml-0-2  
python-opencv  
2.2 (Python 3.10) GPU only (CUDA 12.x) Jan 30, 2025 Jan 30, 2026
- `us-docker.pkg.dev/vertex-ai/training/pytorch-gpu.2-2.py310:latest`
- `europe-docker.pkg.dev/vertex-ai/training/pytorch-gpu.2-2.py310:latest`
- `asia-docker.pkg.dev/vertex-ai/training/pytorch-gpu.2-2.py310:latest`

#### 隨附的相依元件

PyPI 套件 Ubuntu 套件 PyTorch 2.2.x (latest patch)  
absl-py 2.1.0  
cloud-tpu-client 0.10  
python-json-logger 2.0.7  
cloudml-hypertune  
其他 [Deep Learning Containers 相依元件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) curl  
libcurl3-dev  
wget  
zip  
unzip  
git  
vim  
build-essential  
ca-certificates  
pkg-config  
rsync  
ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
gfortran  
libpng-dev  
libjpeg-dev  
python3.8  
python3-dev  
python3.7-dev  
python3-pip  
python3-setuptools  
gdb  
openjdk-8-jdk  
openjdk-8-jre-headless  
g++  
zlib1g-dev  
libio-all-perl  
module-init-tools  
libsnappy-dev  
libyaml-0-2  
python-opencv  
2.2 (Python 3.10) TPU only Nov 6, 2024 Nov 6, 2025
- `us-docker.pkg.dev/vertex-ai/training/pytorch-tpu.2-2.cp310:latest`
- `europe-docker.pkg.dev/vertex-ai/training/pytorch-tpu.2-2.cp310:latest`
- `asia-docker.pkg.dev/vertex-ai/training/pytorch-tpu.2-2.cp310:latest`

#### 隨附的相依元件

PyPI 套件 Ubuntu 套件 PyTorch 2.2.x (latest patch)  
absl-py 2.1.0  
cloud-tpu-client 0.10  
python-json-logger 2.0.7  
tpu-info  
cloudml-hypertune  
其他 [Deep Learning Containers 相依元件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) curl  
libcurl3-dev  
wget  
zip  
unzip  
git  
vim  
build-essential  
ca-certificates  
pkg-config  
rsync  
ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
gfortran  
libpng-dev  
libjpeg-dev  
python3.8  
python3-dev  
python3.7-dev  
python3-pip  
python3-setuptools  
gdb  
openjdk-8-jdk  
openjdk-8-jre-headless  
g++  
zlib1g-dev  
libio-all-perl  
module-init-tools  
libsnappy-dev  
libyaml-0-2  
python-opencv  
2.1 (Python 3.10) CPU only Oct 4, 2024 Oct 4, 2025
- `us-docker.pkg.dev/vertex-ai/training/pytorch-xla.2-1.py310:latest`
- `europe-docker.pkg.dev/vertex-ai/training/pytorch-xla.2-1.py310:latest`
- `asia-docker.pkg.dev/vertex-ai/training/pytorch-xla.2-1.py310:latest`

#### 隨附的相依元件

PyPI 套件 Ubuntu 套件 PyTorch 2.1.x (latest patch)  
absl-py 2.1.0  
cloud-tpu-client 0.10  
python-json-logger 2.0.7  
cloudml-hypertune  
其他 [Deep Learning Containers 相依元件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) curl  
libcurl3-dev  
wget  
zip  
unzip  
git  
vim  
build-essential  
ca-certificates  
pkg-config  
rsync  
ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
gfortran  
libpng-dev  
libjpeg-dev  
python3.8  
python3-dev  
python3.7-dev  
python3-pip  
python3-setuptools  
gdb  
openjdk-8-jdk  
openjdk-8-jre-headless  
g++  
zlib1g-dev  
libio-all-perl  
module-init-tools  
libsnappy-dev  
libyaml-0-2  
python-opencv  
2.1 (Python 3.10) GPU only (CUDA 12.x) Oct 4, 2024 Oct 4, 2025
- `us-docker.pkg.dev/vertex-ai/training/pytorch-gpu.2-1.py310:latest`
- `europe-docker.pkg.dev/vertex-ai/training/pytorch-gpu.2-1.py310:latest`
- `asia-docker.pkg.dev/vertex-ai/training/pytorch-gpu.2-1.py310:latest`

#### 隨附的相依元件

PyPI 套件 Ubuntu 套件 PyTorch 2.1.x (latest patch)  
absl-py 2.1.0  
cloud-tpu-client 0.10  
python-json-logger 2.0.7  
cloudml-hypertune  
其他 [Deep Learning Containers 相依元件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) curl  
libcurl3-dev  
wget  
zip  
unzip  
git  
vim  
build-essential  
ca-certificates  
pkg-config  
rsync  
ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
gfortran  
libpng-dev  
libjpeg-dev  
python3.8  
python3-dev  
python3.7-dev  
python3-pip  
python3-setuptools  
gdb  
openjdk-8-jdk  
openjdk-8-jre-headless  
g++  
zlib1g-dev  
libio-all-perl  
module-init-tools  
libsnappy-dev  
libyaml-0-2  
python-opencv  
2.1 (Python 3.8) TPU only Oct 23, 2024 Oct 23, 2025
- `us-docker.pkg.dev/vertex-ai/training/pytorch-tpu.2-1.cp310:latest`
- `europe-docker.pkg.dev/vertex-ai/training/pytorch-tpu.2-1.cp310:latest`
- `asia-docker.pkg.dev/vertex-ai/training/pytorch-tpu.2-1.cp310:latest`

#### 隨附的相依元件

PyPI 套件 Ubuntu 套件 PyTorch 2.3.x (latest patch)  
absl-py 2.1.0  
cloud-tpu-client 0.10  
python-json-logger 2.0.7  
tpu-info  
cloudml-hypertune  
其他 [Deep Learning Containers 相依元件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) curl  
libcurl3-dev  
wget  
zip  
unzip  
git  
vim  
build-essential  
ca-certificates  
pkg-config  
rsync  
ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
gfortran  
libpng-dev  
libjpeg-dev  
python3.8  
python3-dev  
python3.7-dev  
python3-pip  
python3-setuptools  
gdb  
openjdk-8-jdk  
openjdk-8-jre-headless  
g++  
zlib1g-dev  
libio-all-perl  
module-init-tools  
libsnappy-dev  
libyaml-0-2  
python-opencv  
2.0 (Python 3.10) CPU only Mar 15, 2024 Mar 15, 2025
- `us-docker.pkg.dev/vertex-ai/training/pytorch-xla.2-0.py310:latest`
- `europe-docker.pkg.dev/vertex-ai/training/pytorch-xla.2-0.py310:latest`
- `asia-docker.pkg.dev/vertex-ai/training/pytorch-xla.2-0.py310:latest`

#### 隨附的相依元件

PyPI 套件 Ubuntu 套件 PyTorch 2.0.x (latest patch)  
absl-py 2.1.0  
cloud-tpu-client 0.10  
python-json-logger 2.0.7  
cloudml-hypertune  
其他 [Deep Learning Containers 相依元件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) curl  
libcurl3-dev  
wget  
zip  
unzip  
git  
vim  
build-essential  
ca-certificates  
pkg-config  
rsync  
ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
gfortran  
libpng-dev  
libjpeg-dev  
python3.8  
python3-dev  
python3.7-dev  
python3-pip  
python3-setuptools  
gdb  
openjdk-8-jdk  
openjdk-8-jre-headless  
g++  
zlib1g-dev  
libio-all-perl  
module-init-tools  
libsnappy-dev  
libyaml-0-2  
python-opencv  
2.0 (Python 3.10) GPU only (CUDA 11.x) Mar 15, 2024 Mar 15, 2025
- `us-docker.pkg.dev/vertex-ai/training/pytorch-gpu.2-0.py310:latest`
- `europe-docker.pkg.dev/vertex-ai/training/pytorch-gpu.2-0.py310:latest`
- `asia-docker.pkg.dev/vertex-ai/training/pytorch-gpu.2-0.py310:latest`

#### 隨附的相依元件

PyPI 套件 Ubuntu 套件 PyTorch 2.0.x (latest patch)  
absl-py 2.1.0  
cloud-tpu-client 0.10  
python-json-logger 2.0.7  
cloudml-hypertune  
其他 [Deep Learning Containers 相依元件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) curl  
libcurl3-dev  
wget  
zip  
unzip  
git  
vim  
build-essential  
ca-certificates  
pkg-config  
rsync  
ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
gfortran  
libpng-dev  
libjpeg-dev  
python3.8  
python3-dev  
python3.7-dev  
python3-pip  
python3-setuptools  
gdb  
openjdk-8-jdk  
openjdk-8-jre-headless  
g++  
zlib1g-dev  
libio-all-perl  
module-init-tools  
libsnappy-dev  
libyaml-0-2  
python-opencv  
2.0 (Python 3.8) TPU only May 15, 2024 May 15, 2025
- `us-docker.pkg.dev/vertex-ai/training/pytorch-tpu.2-0:latest`
- `europe-docker.pkg.dev/vertex-ai/training/pytorch-tpu.2-0:latest`
- `asia-docker.pkg.dev/vertex-ai/training/pytorch-tpu.2-0:latest`

#### 隨附的相依元件

PyPI 套件 Ubuntu 套件 PyTorch 2.0.x (latest patch)  
absl-py 2.1.0  
cloud-tpu-client 0.10  
python-json-logger 2.0.7  
cloudml-hypertune  
其他 [Deep Learning Containers 相依元件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) curl  
libcurl3-dev  
wget  
zip  
unzip  
git  
vim  
build-essential  
ca-certificates  
pkg-config  
rsync  
ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
gfortran  
libpng-dev  
libjpeg-dev  
python3.8  
python3-dev  
python3.7-dev  
python3-pip  
python3-setuptools  
gdb  
openjdk-8-jdk  
openjdk-8-jre-headless  
g++  
zlib1g-dev  
libio-all-perl  
module-init-tools  
libsnappy-dev  
libyaml-0-2  
python-opencv  
1.13 (Python 3.10) CPU or GPU (CUDA 11.x) May 15, 2024 May 15, 2025
- `us-docker.pkg.dev/vertex-ai/training/pytorch-gpu.1-13.py310:latest`
- `europe-docker.pkg.dev/vertex-ai/training/pytorch-gpu.1-13.py310:latest`
- `asia-docker.pkg.dev/vertex-ai/training/pytorch-gpu.1-13.py310:latest`

#### 隨附的相依元件

PyPI 套件 Ubuntu 套件 PyTorch 1.13.x (latest patch)  
absl-py 1.3.0  
cloud-tpu-client 0.10  
python-json-logger 2.0.4  
cloudml-hypertune  
其他 [Deep Learning Containers 相依元件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
gfortran  
gdb  
openjdk-8-jdk  
openjdk-8-jre-headless  
g++  
libio-all-perl  
libyaml-0-2  
1.13 (Python 3.7) CPU or GPU (CUDA 11.x) Dec 8, 2023 Dec 8, 2024
- `us-docker.pkg.dev/vertex-ai/training/pytorch-gpu.1-13:latest`
- `europe-docker.pkg.dev/vertex-ai/training/pytorch-gpu.1-13:latest`
- `asia-docker.pkg.dev/vertex-ai/training/pytorch-gpu.1-13:latest`

#### 隨附的相依元件

PyPI 套件 Ubuntu 套件 PyTorch 1.13.x (latest patch)  
absl-py 1.3.0  
cloud-tpu-client 0.10  
python-json-logger 2.0.4  
cloudml-hypertune  
其他 [Deep Learning Containers 相依元件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
gfortran  
gdb  
openjdk-8-jdk  
openjdk-8-jre-headless  
g++  
libio-all-perl  
libyaml-0-2  
1.12 (Python 3.10) CPU or GPU (CUDA 11.x) May 15, 2024 May 15, 2025
- `us-docker.pkg.dev/vertex-ai/training/pytorch-gpu.1-12.py310:latest`
- `europe-docker.pkg.dev/vertex-ai/training/pytorch-gpu.1-12.py310:latest`
- `asia-docker.pkg.dev/vertex-ai/training/pytorch-gpu.1-12.py310:latest`

#### 隨附的相依元件

PyPI 套件 Ubuntu 套件 PyTorch 1.12.x (latest patch)  
absl-py 1.3.0  
cloud-tpu-client 0.10  
python-json-logger 2.0.4  
cloudml-hypertune  
其他 [Deep Learning Containers 相依元件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
gfortran  
gdb  
openjdk-8-jdk  
openjdk-8-jre-headless  
g++  
libio-all-perl  
libyaml-0-2  
1.12 (Python 3.7) CPU or GPU (CUDA 11.x) Sep 1, 2023 Sep 1, 2024
- `us-docker.pkg.dev/vertex-ai/training/pytorch-gpu.1-12:latest`
- `europe-docker.pkg.dev/vertex-ai/training/pytorch-gpu.1-12:latest`
- `asia-docker.pkg.dev/vertex-ai/training/pytorch-gpu.1-12:latest`

#### 隨附的相依元件

PyPI 套件 Ubuntu 套件 PyTorch 1.12.x (latest patch)  
absl-py 1.3.0  
cloud-tpu-client 0.10  
python-json-logger 2.0.4  
cloudml-hypertune  
其他 [Deep Learning Containers 相依元件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
gfortran  
gdb  
openjdk-8-jdk  
openjdk-8-jre-headless  
g++  
libio-all-perl  
libyaml-0-2  
1.11 (Python 3.7) CPU only Sep 1, 2023 Sep 1, 2024
- `us-docker.pkg.dev/vertex-ai/training/pytorch-xla.1-11:latest`
- `europe-docker.pkg.dev/vertex-ai/training/pytorch-xla.1-11:latest`
- `asia-docker.pkg.dev/vertex-ai/training/pytorch-xla.1-11:latest`

#### 隨附的相依元件

PyPI 套件 Ubuntu 套件 PyTorch 1.11.x (latest patch)  
absl-py 1.0.0  
cloud-tpu-client 0.10  
python-json-logger 2.0.2  
cloudml-hypertune  
其他 [Deep Learning Containers 相依元件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
gfortran  
gdb  
openjdk-8-jdk  
openjdk-8-jre-headless  
g++  
libio-all-perl  
libyaml-0-2  
1.11 (Python 3.7) GPU (CUDA 11.x) Sep 1, 2023 Sep 1, 2024
- `us-docker.pkg.dev/vertex-ai/training/pytorch-gpu.1-11:latest`
- `europe-docker.pkg.dev/vertex-ai/training/pytorch-gpu.1-11:latest`
- `asia-docker.pkg.dev/vertex-ai/training/pytorch-gpu.1-11:latest`

#### 隨附的相依元件

PyPI 套件 Ubuntu 套件 PyTorch 1.11.x (latest patch)  
absl-py 1.0.0  
cloud-tpu-client 0.10  
python-json-logger 2.0.2  
cloudml-hypertune  
其他 [Deep Learning Containers 相依元件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
gfortran  
gdb  
openjdk-8-jdk  
openjdk-8-jre-headless  
g++  
libio-all-perl  
libyaml-0-2  
1.10 (Python 3.7) CPU only Sep 1, 2023 Sep 1, 2024
- `us-docker.pkg.dev/vertex-ai/training/pytorch-xla.1-10:latest`
- `europe-docker.pkg.dev/vertex-ai/training/pytorch-xla.1-10:latest`
- `asia-docker.pkg.dev/vertex-ai/training/pytorch-xla.1-10:latest`

#### 隨附的相依元件

PyPI 套件 Ubuntu 套件 PyTorch 1.10.x (latest patch)  
absl-py 1.0.0  
cloud-tpu-client 0.10  
python-json-logger 2.0.2  
cloudml-hypertune  
其他 [Deep Learning Containers 相依元件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
gfortran  
gdb  
openjdk-8-jdk  
openjdk-8-jre-headless  
g++  
libio-all-perl  
libyaml-0-2  
1.10 (Python 3.7) GPU (CUDA 11.x) Sep 1, 2023 Sep 1, 2024
- `us-docker.pkg.dev/vertex-ai/training/pytorch-gpu.1-10:latest`
- `europe-docker.pkg.dev/vertex-ai/training/pytorch-gpu.1-10:latest`
- `asia-docker.pkg.dev/vertex-ai/training/pytorch-gpu.1-10:latest`

#### 隨附的相依元件

PyPI 套件 Ubuntu 套件 PyTorch 1.10.x (latest patch)  
absl-py 1.0.0  
cloud-tpu-client 0.10  
python-json-logger 2.0.2  
cloudml-hypertune  
其他 [Deep Learning Containers 相依元件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
gfortran  
gdb  
openjdk-8-jdk  
openjdk-8-jre-headless  
g++  
libio-all-perl  
libyaml-0-2  
1.9 (Python 3.7) CPU only Sep 1, 2023 Sep 1, 2024
- `us-docker.pkg.dev/vertex-ai/training/pytorch-xla.1-9:latest`
- `europe-docker.pkg.dev/vertex-ai/training/pytorch-xla.1-9:latest`
- `asia-docker.pkg.dev/vertex-ai/training/pytorch-xla.1-9:latest`

#### 隨附的相依元件

PyPI 套件 Ubuntu 套件 PyTorch 1.9.x (latest patch)  
absl-py 0.13.0  
cloud-tpu-client 0.10  
python-json-logger 2.0.2  
cloudml-hypertune  
其他 [Deep Learning Containers 相依元件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) curl  
libcurl3-dev  
wget  
zip  
unzip  
git  
vim  
build-essential  
ca-certificates  
pkg-config  
rsync  
ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
gfortran  
libpng-dev  
libjpeg-dev  
python3.7  
python3-dev  
python3.7-dev  
python3-pip  
python3-setuptools  
python2.7  
python-dev  
python-setuptools  
gdb  
openjdk-8-jdk  
openjdk-8-jre-headless  
g++  
zlib1g-dev  
libio-all-perl  
module-init-tools  
libsnappy-dev  
libyaml-0-2  
python-opencv  
1.9 (Python 3.7) GPU (CUDA 11.x) Sep 1, 2023 Sep 1, 2024
- `us-docker.pkg.dev/vertex-ai/training/pytorch-gpu.1-9:latest`
- `europe-docker.pkg.dev/vertex-ai/training/pytorch-gpu.1-9:latest`
- `asia-docker.pkg.dev/vertex-ai/training/pytorch-gpu.1-9:latest`

#### 隨附的相依元件

PyPI 套件 Ubuntu 套件 PyTorch 1.9.x (latest patch)  
absl-py 0.13.0  
cloud-tpu-client 0.10  
python-json-logger 2.0.2  
cloudml-hypertune  
其他 [Deep Learning Containers 相依元件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) curl  
libcurl3-dev  
wget  
zip  
unzip  
git  
vim  
build-essential  
ca-certificates  
pkg-config  
rsync  
ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
gfortran  
libpng-dev  
libjpeg-dev  
python3.7  
python3-dev  
python3.7-dev  
python3-pip  
python3-setuptools  
python2.7  
python-dev  
python-setuptools  
gdb  
openjdk-8-jdk  
openjdk-8-jre-headless  
g++  
zlib1g-dev  
libio-all-perl  
module-init-tools  
libsnappy-dev  
libyaml-0-2  
python-opencv  
1.7 (Python 3.7) CPU only Sep 1, 2023 Sep 1, 2024
- `us-docker.pkg.dev/vertex-ai/training/pytorch-xla.1-7:latest`
- `europe-docker.pkg.dev/vertex-ai/training/pytorch-xla.1-7:latest`
- `asia-docker.pkg.dev/vertex-ai/training/pytorch-xla.1-7:latest`

#### 隨附的相依元件

[Deep Learning Containers 相依元件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) 1.7 (Python 3.7) GPU (CUDA 11.x) Sep 1, 2023 Sep 1, 2024
- `us-docker.pkg.dev/vertex-ai/training/pytorch-gpu.1-7:latest`
- `europe-docker.pkg.dev/vertex-ai/training/pytorch-gpu.1-7:latest`
- `asia-docker.pkg.dev/vertex-ai/training/pytorch-gpu.1-7:latest`

#### 隨附的相依元件

[Deep Learning Containers 相依元件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) 1.6 (Python 3.7) CPU only Sep 1, 2023 Sep 1, 2024
- `us-docker.pkg.dev/vertex-ai/training/pytorch-xla.1-6:latest`
- `europe-docker.pkg.dev/vertex-ai/training/pytorch-xla.1-6:latest`
- `asia-docker.pkg.dev/vertex-ai/training/pytorch-xla.1-6:latest`

#### 隨附的相依元件

[Deep Learning Containers 相依元件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) 1.6 (Python 3.7) GPU (CUDA 11.x) Sep 1, 2023 Sep 1, 2024
- `us-docker.pkg.dev/vertex-ai/training/pytorch-gpu.1-6:latest`
- `europe-docker.pkg.dev/vertex-ai/training/pytorch-gpu.1-6:latest`
- `asia-docker.pkg.dev/vertex-ai/training/pytorch-gpu.1-6:latest`

#### 隨附的相依元件

[Deep Learning Containers 相依元件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) 1.4 (Python 3.7) CPU only Sep 1, 2023 Sep 1, 2024
- `us-docker.pkg.dev/vertex-ai/training/pytorch-cpu.1-4:latest`
- `europe-docker.pkg.dev/vertex-ai/training/pytorch-cpu.1-4:latest`
- `asia-docker.pkg.dev/vertex-ai/training/pytorch-cpu.1-4:latest`

#### 隨附的相依元件

[Deep Learning Containers 相依元件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) 1.4 (Python 3.7) GPU (CUDA 11.x) Sep 1, 2023 Sep 1, 2024
- `us-docker.pkg.dev/vertex-ai/training/pytorch-gpu.1-4:latest`
- `europe-docker.pkg.dev/vertex-ai/training/pytorch-gpu.1-4:latest`
- `asia-docker.pkg.dev/vertex-ai/training/pytorch-gpu.1-4:latest`

#### 隨附的相依元件

[Deep Learning Containers 相依元件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software)

### scikit-learn

機器學習架構版本 支援的加速器（以及適用的 CUDA 版本，若適用） 修補程式與支援結束日期 可用性結束日期 支援的映像檔 1.6 (Python 3.10) CPU only Jul 11, 2025 Jul 11, 2026
- `us-docker.pkg.dev/vertex-ai/training/sklearn-cpu.1-6:latest`
- `europe-docker.pkg.dev/vertex-ai/training/sklearn-cpu.1-6:latest`
- `asia-docker.pkg.dev/vertex-ai/training/sklearn-cpu.1-6:latest`

#### 隨附的相依元件

PyPI 套件 Ubuntu 套件 numpy 1.26.4  
pandas 2.2.3  
scipy 1.15.2  
scikit-learn 1.6.1  
sympy 1.12  
xgboost 2.1.3  
oauth2client 4.1.3  
httplib2 0.22.0  
python-dateutil 2.9.0.post0  
six 1.17.0  
wrapt 1.17.2  
google-api-python-client 2.162.0  
python-json-logger 3.2.1  
wheel 0.45.1  
WebOb 1.8.7  
Paste 3.7.1  
grpcio 1.71.0rc2  
requests 2.32.3  
webapp2 3.0.0b1  
mock 5.1.0  
google-cloud-bigquery 3.29.0  
google-cloud-datastore 1.15.5  
google-cloud-resource-manager 1.6.1  
google-cloud-storage 2.19.0  
joblib 1.4.2  
cloudml-hypertune  
ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
gfortran  
gdb  
openjdk-8-jdk  
openjdk-8-jre-headless  
g++  
libio-all-perl  
libyaml-0-2  
其他 [Deep Learning Containers 相依元件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) 1.6 (Python 3.10) GPU (CUDA 12.x) Jul 11, 2025 Jul 11, 2026
- `us-docker.pkg.dev/vertex-ai/training/sklearn-gpu.1-6:latest`
- `europe-docker.pkg.dev/vertex-ai/training/sklearn-gpu.1-6:latest`
- `asia-docker.pkg.dev/vertex-ai/training/sklearn-gpu.1-6:latest`

#### 隨附的相依元件

PyPI 套件 Ubuntu 套件 numpy 1.26.4  
pandas 2.2.3  
scipy 1.15.2  
scikit-learn 1.6.1  
sympy 1.12  
xgboost 2.1.3  
oauth2client 4.1.3  
httplib2 0.22.0  
python-dateutil 2.9.0.post0  
six 1.17.0  
wrapt 1.17.2  
google-api-python-client 2.162.0  
python-json-logger 3.2.1  
wheel 0.45.1  
WebOb 1.8.7  
Paste 3.7.1  
grpcio 1.71.0rc2  
requests 2.32.3  
webapp2 3.0.0b1  
mock 5.1.0  
google-cloud-bigquery 3.29.0  
google-cloud-datastore 1.15.5  
google-cloud-resource-manager 1.6.1  
google-cloud-storage 2.19.0  
joblib 1.4.2  
cloudml-hypertune  
ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
gfortran  
gdb  
openjdk-8-jdk  
openjdk-8-jre-headless  
g++  
libio-all-perl  
libyaml-0-2  
其他 [Deep Learning Containers 相依元件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) 1.0 (Python 3.10) CPU only June 30, 2024 June 30, 2025
- `us-docker.pkg.dev/vertex-ai/training/sklearn-cpu.1-0:latest`
- `europe-docker.pkg.dev/vertex-ai/training/sklearn-cpu.1-0:latest`
- `asia-docker.pkg.dev/vertex-ai/training/sklearn-cpu.1-0:latest`

#### 隨附的相依元件

PyPI 套件 Ubuntu 套件 numpy 1.18.5  
pandas 1.0.4  
scipy 1.4.1  
scikit-learn 1.0  
sympy 1.6  
statsmodels 0.11.1  
xgboost 1.6.2  
oauth2client 4.1.3  
httplib2 0.18.1  
python-dateutil 2.8.1  
six 1.15.0  
future 0.18.2  
PyYAML 5.3.1  
wrapt 1.12.1  
crcmod 1.7  
google-api-python-client 1.9.3  
python-json-logger 0.1.11  
wheel 0.34.2  
WebOb 1.8.6  
Paste 3.4.1  
tornado 5.1.1  
grpcio 1.29.0  
requests 2.23.0  
webapp2 3.0.0b1  
mock 4.0.2  
google-cloud-bigquery 1.25.0  
google-cloud-bigtable 1.2.1  
google-cloud-datastore 1.12.0  
google-cloud-logging 1.15.0  
google-cloud-pubsub 1.6.0  
google-cloud-resource-manager 0.30.2  
google-cloud-storage 1.29.0  
joblib 0.15.1  
cloudml-hypertune  
curl  
libcurl3-dev  
wget  
zip  
unzip  
git  
vim  
build-essential  
ca-certificates  
pkg-config  
rsync  
ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
gfortran  
libpng-dev  
libjpeg-dev  
python3.10  
python3-dev  
python3.10-dev  
python3-pip  
python3-setuptools  
python2.7  
python-dev  
python-setuptools  
gdb  
openjdk-8-jdk  
openjdk-8-jre-headless  
g++  
zlib1g-dev  
libio-all-perl  
module-init-tools  
libsnappy-dev  
libyaml-0-2  
python-opencv  
1.0 (Python 3.10) GPU (CUDA 11.x) June 30, 2024 June 30, 2025
- `us-docker.pkg.dev/vertex-ai/training/sklearn-gpu.1-0:latest`
- `europe-docker.pkg.dev/vertex-ai/training/sklearn-gpu.1-0:latest`
- `asia-docker.pkg.dev/vertex-ai/training/sklearn-gpu.1-0:latest`

#### 隨附的相依元件

PyPI 套件 Ubuntu 套件 numpy 1.18.5  
pandas 1.0.4  
scipy 1.4.1  
scikit-learn 1.0  
sympy 1.6  
statsmodels 0.11.1  
xgboost 1.6.2  
oauth2client 4.1.3  
httplib2 0.18.1  
python-dateutil 2.8.1  
six 1.15.0  
future 0.18.2  
PyYAML 5.3.1  
wrapt 1.12.1  
crcmod 1.7  
google-api-python-client 1.9.3  
python-json-logger 0.1.11  
wheel 0.34.2  
WebOb 1.8.6  
Paste 3.4.1  
tornado 5.1.1  
grpcio 1.29.0  
requests 2.23.0  
webapp2 3.0.0b1  
mock 4.0.2  
google-cloud-bigquery 1.25.0  
google-cloud-bigtable 1.2.1  
google-cloud-datastore 1.12.0  
google-cloud-logging 1.15.0  
google-cloud-pubsub 1.6.0  
google-cloud-resource-manager 0.30.2  
google-cloud-storage 1.29.0  
joblib 0.15.1  
cloudml-hypertune  
curl  
libcurl3-dev  
wget  
zip  
unzip  
git  
vim  
build-essential  
ca-certificates  
pkg-config  
rsync  
ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
gfortran  
libpng-dev  
libjpeg-dev  
python3.10  
python3-dev  
python3.10-dev  
python3-pip  
python3-setuptools  
python2.7  
python-dev  
python-setuptools  
gdb  
openjdk-8-jdk  
openjdk-8-jre-headless  
g++  
zlib1g-dev  
libio-all-perl  
module-init-tools  
libsnappy-dev  
libyaml-0-2  
python-opencv  
0.23 (Python 3.7) CPU only Sep 1, 2023 Sep 1, 2024
- `us-docker.pkg.dev/vertex-ai/training/scikit-learn-cpu.0-23:latest`
- `europe-docker.pkg.dev/vertex-ai/training/scikit-learn-cpu.0-23:latest`
- `asia-docker.pkg.dev/vertex-ai/training/scikit-learn-cpu.0-23:latest`

#### 隨附的相依元件

PyPI 套件 Ubuntu 套件 numpy 1.18.5  
pandas 1.0.4  
scipy 1.4.1  
scikit-learn 0.23.1  
sympy 1.6  
statsmodels 0.11.1  
xgboost 1.1.1  
oauth2client 4.1.3  
httplib2 0.18.1  
python-dateutil 2.8.1  
six 1.15.0  
future 0.18.2  
PyYAML 5.3.1  
wrapt 1.12.1  
crcmod 1.7  
google-api-python-client 1.9.3  
python-json-logger 0.1.11  
wheel 0.34.2  
WebOb 1.8.6  
Paste 3.4.1  
tornado 5.1.1  
grpcio 1.29.0  
requests 2.23.0  
webapp2 3.0.0b1  
mock 4.0.2  
google-cloud-bigquery 1.25.0  
google-cloud-bigtable 1.2.1  
google-cloud-datastore 1.12.0  
google-cloud-logging 1.15.0  
google-cloud-pubsub 1.6.0  
google-cloud-resource-manager 0.30.2  
google-cloud-storage 1.29.0  
joblib 0.15.1  
cloudml-hypertune  
curl  
libcurl3-dev  
wget  
zip  
unzip  
git  
vim  
build-essential  
ca-certificates  
pkg-config  
rsync  
ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
gfortran  
libpng-dev  
libjpeg-dev  
python3.7  
python3-dev  
python3.7-dev  
python3-pip  
python3-setuptools  
python2.7  
python-dev  
python-setuptools  
gdb  
openjdk-8-jdk  
openjdk-8-jre-headless  
g++  
zlib1g-dev  
libio-all-perl  
module-init-tools  
libsnappy-dev  
libyaml-0-2  
python-opencv  

### XGBoost

機器學習架構版本 支援的加速器（以及適用的 CUDA 版本，若適用） 修補程式與支援結束日期 可用性結束日期 支援的映像檔 2.1 (Python 3.10) CPU only Jul 11, 2025 Jul 11, 2026
- `us-docker.pkg.dev/vertex-ai/training/xgboost-cpu.2-1:latest`
- `europe-docker.pkg.dev/vertex-ai/training/xgboost-cpu.2-1:latest`
- `asia-docker.pkg.dev/vertex-ai/training/xgboost-cpu.2-1:latest`

#### 隨附的相依元件

PyPI 套件 Ubuntu 套件 numpy 1.26.4  
pandas 2.2.3  
scipy 1.15.2  
scikit-learn 1.6.1  
sympy 1.12  
xgboost 2.1.3  
oauth2client 4.1.3  
httplib2 0.22.0  
python-dateutil 2.9.0.post0  
six 1.17.0  
wrapt 1.17.2  
google-api-python-client 2.162.0  
python-json-logger 3.2.1  
wheel 0.45.1  
WebOb 1.8.7  
Paste 3.7.1  
grpcio 1.71.0rc2  
requests 2.32.3  
webapp2 3.0.0b1  
mock 5.1.0  
google-cloud-bigquery 3.29.0  
google-cloud-datastore 1.15.5  
google-cloud-resource-manager 1.6.1  
google-cloud-storage 2.19.0  
joblib 1.4.2  
cloudml-hypertune  
ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
gfortran  
gdb  
openjdk-8-jdk  
openjdk-8-jre-headless  
g++  
libio-all-perl  
libyaml-0-2  
其他 [Deep Learning Containers 相依元件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) 2.1 (Python 3.10) GPU (CUDA 12.x) Jul 11, 2025 Jul 11, 2026
- `us-docker.pkg.dev/vertex-ai/training/xgboost-gpu.2-1:latest`
- `europe-docker.pkg.dev/vertex-ai/training/xgboost-gpu.2-1:latest`
- `asia-docker.pkg.dev/vertex-ai/training/xgboost-gpu.2-1:latest`

#### 隨附的相依元件

PyPI 套件 Ubuntu 套件 numpy 1.26.4  
pandas 2.2.3  
scipy 1.15.2  
scikit-learn 1.6.1  
sympy 1.12  
xgboost 2.1.3  
oauth2client 4.1.3  
httplib2 0.22.0  
python-dateutil 2.9.0.post0  
six 1.17.0  
wrapt 1.17.2  
google-api-python-client 2.162.0  
python-json-logger 3.2.1  
wheel 0.45.1  
WebOb 1.8.7  
Paste 3.7.1  
grpcio 1.71.0rc2  
requests 2.32.3  
webapp2 3.0.0b1  
mock 5.1.0  
google-cloud-bigquery 3.29.0  
google-cloud-datastore 1.15.5  
google-cloud-resource-manager 1.6.1  
google-cloud-storage 2.19.0  
joblib 1.4.2  
cloudml-hypertune  
ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
gfortran  
gdb  
openjdk-8-jdk  
openjdk-8-jre-headless  
g++  
libio-all-perl  
libyaml-0-2  
其他 [Deep Learning Containers 相依元件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) 1.6 (Python 3.10) CPU only June 30, 2024 June 30, 2025
- `us-docker.pkg.dev/vertex-ai/training/xgboost-cpu.1-6:latest`
- `europe-docker.pkg.dev/vertex-ai/training/xgboost-cpu.1-6:latest`
- `asia-docker.pkg.dev/vertex-ai/training/xgboost-cpu.1-6:latest`

#### 隨附的相依元件

PyPI 套件 Ubuntu 套件 numpy 1.18.5  
pandas 1.0.4  
scipy 1.4.1  
scikit-learn 0.23.1  
sympy 1.6  
statsmodels 0.11.1  
xgboost 1.6.2  
oauth2client 4.1.3  
httplib2 0.18.1  
python-dateutil 2.8.1  
six 1.15.0  
future 0.18.2  
PyYAML 5.3.1  
wrapt 1.12.1  
crcmod 1.7  
google-api-python-client 1.9.3  
python-json-logger 0.1.11  
wheel 0.34.2  
WebOb 1.8.6  
Paste 3.4.1  
tornado 5.1.1  
grpcio 1.29.0  
requests 2.23.0  
webapp2 3.0.0b1  
mock 4.0.2  
google-cloud-bigquery 1.25.0  
google-cloud-bigtable 1.2.1  
google-cloud-datastore 1.12.0  
google-cloud-logging 1.15.0  
google-cloud-pubsub 1.6.0  
google-cloud-resource-manager 0.30.2  
google-cloud-storage 1.29.0  
joblib 0.15.1  
cloudml-hypertune  
curl  
libcurl3-dev  
wget  
zip  
unzip  
git  
vim  
build-essential  
ca-certificates  
pkg-config  
rsync  
ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
gfortran  
libpng-dev  
libjpeg-dev  
python3.10  
python3-dev  
python3.10-dev  
python3-pip  
python3-setuptools  
python2.7  
python-dev  
python-setuptools  
gdb  
openjdk-8-jdk  
openjdk-8-jre-headless  
g++  
zlib1g-dev  
libio-all-perl  
module-init-tools  
libsnappy-dev  
libyaml-0-2  
python-opencv  
1.6 (Python 3.10) GPU (CUDA 11.x) June 30, 2024 June 30, 2025
- `us-docker.pkg.dev/vertex-ai/training/xgboost-gpu.1-6:latest`
- `europe-docker.pkg.dev/vertex-ai/training/xgboost-gpu.1-6:latest`
- `asia-docker.pkg.dev/vertex-ai/training/xgboost-gpu.1-6:latest`

#### 隨附的相依元件

PyPI 套件 Ubuntu 套件 numpy 1.18.5  
pandas 1.0.4  
scipy 1.4.1  
scikit-learn 0.23.1  
sympy 1.6  
statsmodels 0.11.1  
xgboost 1.6.2  
oauth2client 4.1.3  
httplib2 0.18.1  
python-dateutil 2.8.1  
six 1.15.0  
future 0.18.2  
PyYAML 5.3.1  
wrapt 1.12.1  
crcmod 1.7  
google-api-python-client 1.9.3  
python-json-logger 0.1.11  
wheel 0.34.2  
WebOb 1.8.6  
Paste 3.4.1  
tornado 5.1.1  
grpcio 1.29.0  
requests 2.23.0  
webapp2 3.0.0b1  
mock 4.0.2  
google-cloud-bigquery 1.25.0  
google-cloud-bigtable 1.2.1  
google-cloud-datastore 1.12.0  
google-cloud-logging 1.15.0  
google-cloud-pubsub 1.6.0  
google-cloud-resource-manager 0.30.2  
google-cloud-storage 1.29.0  
joblib 0.15.1  
cloudml-hypertune  
curl  
libcurl3-dev  
wget  
zip  
unzip  
git  
vim  
build-essential  
ca-certificates  
pkg-config  
rsync  
ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
gfortran  
libpng-dev  
libjpeg-dev  
python3.10  
python3-dev  
python3.10-dev  
python3-pip  
python3-setuptools  
python2.7  
python-dev  
python-setuptools  
gdb  
openjdk-8-jdk  
openjdk-8-jre-headless  
g++  
zlib1g-dev  
libio-all-perl  
module-init-tools  
libsnappy-dev  
libyaml-0-2  
python-opencv  
1.1 (Python 3.7) CPU only Nov 15, 2023 Nov 15, 2024
- `us-docker.pkg.dev/vertex-ai/training/xgboost-cpu.1-1:latest`
- `europe-docker.pkg.dev/vertex-ai/training/xgboost-cpu.1-1:latest`
- `asia-docker.pkg.dev/vertex-ai/training/xgboost-cpu.1-1:latest`

#### 隨附的相依元件

PyPI 套件 Ubuntu 套件 numpy 1.18.5  
pandas 1.0.4  
scipy 1.4.1  
scikit-learn 0.23.1  
sympy 1.6  
statsmodels 0.11.1  
xgboost 1.1.1  
oauth2client 4.1.3  
httplib2 0.18.1  
python-dateutil 2.8.1  
six 1.15.0  
future 0.18.2  
PyYAML 5.3.1  
wrapt 1.12.1  
crcmod 1.7  
google-api-python-client 1.9.3  
python-json-logger 0.1.11  
wheel 0.34.2  
WebOb 1.8.6  
Paste 3.4.1  
tornado 5.1.1  
grpcio 1.29.0  
requests 2.23.0  
webapp2 3.0.0b1  
mock 4.0.2  
google-cloud-bigquery 1.25.0  
google-cloud-bigtable 1.2.1  
google-cloud-datastore 1.12.0  
google-cloud-logging 1.15.0  
google-cloud-pubsub 1.6.0  
google-cloud-resource-manager 0.30.2  
google-cloud-storage 1.29.0  
joblib 0.15.1  
cloudml-hypertune  
curl  
libcurl3-dev  
wget  
zip  
unzip  
git  
vim  
build-essential  
ca-certificates  
pkg-config  
rsync  
ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
gfortran  
libpng-dev  
libjpeg-dev  
python3.7  
python3-dev  
python3.7-dev  
python3-pip  
python3-setuptools  
python2.7  
python-dev  
python-setuptools  
gdb  
openjdk-8-jdk  
openjdk-8-jre-headless  
g++  
zlib1g-dev  
libio-all-perl  
module-init-tools  
libsnappy-dev  
libyaml-0-2  
python-opencv  

### 支援的 Ray on Vertex AI 版本

您可以使用 [Ray on Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/open-source/ray.md.txt) 容器映像檔。以下是支援的預先建置容器版本：
Ray 版本 支援的加速器（以及適用的 CUDA 版本，若適用） 修補程式與支援結束日期 可用性結束日期 支援的映像檔 2.47.1 (Python 3.11) CPU only Jul 28, 2026 Jul 28, 2027
- `us-docker.pkg.dev/vertex-ai/training/ray-cpu.2-47.py311:latest`
- `europe-docker.pkg.dev/vertex-ai/training/ray-cpu.2-47.py311:latest`
- `asia-docker.pkg.dev/vertex-ai/training/ray-cpu.2-47.py311:latest`

#### 隨附的相依元件

PyPI 套件 Ubuntu 套件 absl-py 2.3.0  
cloud-tpu-client 0.10  
cloudml-hypertune  
python-json-logger 3.3.0  
google-cloud-resource-manager 1.14.2  
setuptools 69.5.1  
kubernetes  
其他 [Deep Learning Containers 相依元件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
g++  
libio-all-perl  
libyaml-0-2  
其他 [Deep Learning Containers 相依元件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) 2.47.1 (Python 3.11) GPU (CUDA 11.x) Jul 28, 2026 Jul 28, 2027
- `us-docker.pkg.dev/vertex-ai/training/ray-gpu.2-47.py311:latest`
- `europe-docker.pkg.dev/vertex-ai/training/ray-gpu.2-47.py311:latest`
- `asia-docker.pkg.dev/vertex-ai/training/ray-gpu.2-47.py311:latest`

#### 隨附的相依元件

PyPI 套件 Ubuntu 套件 absl-py 2.3.0  
cloud-tpu-client 0.10  
cloudml-hypertune  
python-json-logger 3.3.0  
google-cloud-resource-manager 1.14.2  
setuptools 69.5.1  
kubernetes  
其他 [Deep Learning Containers 相依元件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
g++  
libio-all-perl  
libyaml-0-2  
其他 [Deep Learning Containers 相依元件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) 2.42.0 (Python 3.11) CPU only Mar 1, 2026 Mar 1, 2027
- `us-docker.pkg.dev/vertex-ai/training/ray-cpu.2-42.py311:latest`
- `europe-docker.pkg.dev/vertex-ai/training/ray-cpu.2-42.py311:latest`
- `asia-docker.pkg.dev/vertex-ai/training/ray-cpu.2-42.py311:latest`

#### 隨附的相依元件

PyPI 套件 Ubuntu 套件 absl-py 2.1.0  
cloud-tpu-client 0.10  
cloudml-hypertune  
python-json-logger 3.2.1  
google-cloud-resource-manager 1.12.4  
setuptools 69.5.1  
kubernetes  
其他 [Deep Learning Containers 相依元件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
g++  
libio-all-perl  
libyaml-0-2  
其他 [Deep Learning Containers 相依元件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) 2.42.0 (Python 3.11) GPU (CUDA 11.x) Mar 1, 2026 Mar 1, 2027
- `us-docker.pkg.dev/vertex-ai/training/ray-gpu.2-42.py311:latest`
- `europe-docker.pkg.dev/vertex-ai/training/ray-gpu.2-42.py311:latest`
- `asia-docker.pkg.dev/vertex-ai/training/ray-gpu.2-42.py311:latest`

#### 隨附的相依元件

PyPI 套件 Ubuntu 套件 absl-py 2.1.0  
cloud-tpu-client 0.10  
cloudml-hypertune  
python-json-logger 3.2.1  
google-cloud-resource-manager 1.12.4  
setuptools 69.5.1  
kubernetes  
其他 [Deep Learning Containers 相依元件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
g++  
libio-all-perl  
libyaml-0-2  
其他 [Deep Learning Containers 相依元件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) 2.42.0 (Python 3.10) CPU only Mar 1, 2026 Mar 1, 2027
- `us-docker.pkg.dev/vertex-ai/training/ray-cpu.2-42.py310:latest`
- `europe-docker.pkg.dev/vertex-ai/training/ray-cpu.2-42.py310:latest`
- `asia-docker.pkg.dev/vertex-ai/training/ray-cpu.2-42.py310:latest`

#### 隨附的相依元件

PyPI 套件 Ubuntu 套件 absl-py 2.1.0  
cloud-tpu-client 0.10  
cloudml-hypertune  
python-json-logger 3.2.1  
google-cloud-resource-manager 1.12.4  
setuptools 69.5.1  
kubernetes  
其他 [Deep Learning Containers 相依元件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
g++  
libio-all-perl  
libyaml-0-2  
其他 [Deep Learning Containers 相依元件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) 2.42.0 (Python 3.10) GPU (CUDA 11.x) Mar 1, 2026 Mar 1, 2027
- `us-docker.pkg.dev/vertex-ai/training/ray-gpu.2-42.py310:latest`
- `europe-docker.pkg.dev/vertex-ai/training/ray-gpu.2-42.py310:latest`
- `asia-docker.pkg.dev/vertex-ai/training/ray-gpu.2-42.py310:latest`

#### 隨附的相依元件

PyPI 套件 Ubuntu 套件 absl-py 2.1.0  
cloud-tpu-client 0.10  
cloudml-hypertune  
python-json-logger 3.2.1  
google-cloud-resource-manager 1.12.4  
setuptools 69.5.1  
kubernetes  
其他 [Deep Learning Containers 相依元件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
g++  
libio-all-perl  
libyaml-0-2  
其他 [Deep Learning Containers 相依元件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) 2.33.0 (Python 3.10) CPU only September 16, 2025 September 16, 2026
- `us-docker.pkg.dev/vertex-ai/training/ray-cpu.2-33.py310:latest`
- `europe-docker.pkg.dev/vertex-ai/training/ray-cpu.2-33.py310:latest`
- `asia-docker.pkg.dev/vertex-ai/training/ray-cpu.2-33.py310:latest`

#### 隨附的相依元件

PyPI 套件 Ubuntu 套件 absl-py 2.1.0  
cloud-tpu-client 0.10  
cloudml-hypertune  
python-json-logger 2.0.7  
google-cloud-resource-manager 1.12.4  
setuptools 69.5.1  
kubernetes  
其他 [Deep Learning Containers 相依元件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
g++  
libio-all-perl  
libyaml-0-2  
其他 [Deep Learning Containers 相依元件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) 2.33.0 (Python 3.10) GPU (CUDA 11.x) September 16, 2025 September 16, 2026
- `us-docker.pkg.dev/vertex-ai/training/ray-gpu.2-33.py310:latest`
- `europe-docker.pkg.dev/vertex-ai/training/ray-gpu.2-33.py310:latest`
- `asia-docker.pkg.dev/vertex-ai/training/ray-gpu.2-33.py310:latest`

#### 隨附的相依元件

PyPI 套件 Ubuntu 套件 absl-py 2.1.0  
cloud-tpu-client 0.10  
cloudml-hypertune  
python-json-logger 2.0.7  
google-cloud-resource-manager 1.12.4  
setuptools 69.5.1  
kubernetes  
其他 [Deep Learning Containers 相依元件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
g++  
libio-all-perl  
libyaml-0-2  
其他 [Deep Learning Containers 相依元件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) 2.9.3 (Python 3.10) CPU only May 7, 2025 May 7, 2026
- `us-docker.pkg.dev/vertex-ai/training/ray-cpu.2-9.py310:latest`
- `europe-docker.pkg.dev/vertex-ai/training/ray-cpu.2-9.py310:latest`
- `asia-docker.pkg.dev/vertex-ai/training/ray-cpu.2-9.py310:latest`

#### 隨附的相依元件

PyPI 套件 Ubuntu 套件 absl-py 2.0.0  
cloud-tpu-client 0.10  
cloudml-hypertune  
python-json-logger 2.0.7  
google-cloud-resource-manager 1.11.0  
其他 [Deep Learning Containers 相依元件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
g++  
libio-all-perl  
libyaml-0-2  
其他 [Deep Learning Containers 相依元件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) 2.9.3 (Python 3.10) GPU (CUDA 11.x) May 7, 2025 May 7, 2026
- `us-docker.pkg.dev/vertex-ai/training/ray-gpu.2-9.py310:latest`
- `europe-docker.pkg.dev/vertex-ai/training/ray-gpu.2-9.py310:latest`
- `asia-docker.pkg.dev/vertex-ai/training/ray-gpu.2-9.py310:latest`

#### 隨附的相依元件

PyPI 套件 Ubuntu 套件 absl-py 2.0.0  
cloud-tpu-client 0.10  
cloudml-hypertune  
python-json-logger 2.0.7  
google-cloud-resource-manager 1.11.0  
其他 [Deep Learning Containers 相依元件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
g++  
libio-all-perl  
libyaml-0-2  
其他 [Deep Learning Containers 相依元件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software)

## 使用預先建置的容器進行訓練

> [!NOTE]
> > 如要查看將預先建置容器用於訓練的範例（屬於更完整的端對端工作流程的一部分），請在下列其中一個環境中執行「Custom training and online inference」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)在 Colab 中開啟](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/custom/sdk-custom-image-classification-online.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)在 Colab Enterprise 中開啟](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fcustom%2Fsdk-custom-image-classification-online.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)在 Agent Platform Workbench 中開啟](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/vertex-ai-samples/main/notebooks/official/custom/sdk-custom-image-classification-online.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/custom/sdk-custom-image-classification-online.ipynb)

如要使用預先建置的容器，請參閱[設定容器的指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/configure-container-settings)。

如果您使用的容器映像檔支援 GPU，請在建立 `CustomJob`、`HyperparameterTuningJob` 或 `TrainingPipeline` 資源時，務必指定 [`machineSpec.acceleratorType` 和 `machineSpec.acceleratorCount`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/CustomJobSpec#MachineSpec) 欄位。

## 後續步驟

- 瞭解如何[建立 Python 訓練應用程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-python-pre-built-container)，以搭配預先建置的容器使用。