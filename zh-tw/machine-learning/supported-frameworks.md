---
title: "支援的架構"
original_title: "Supported frameworks"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/supported-frameworks"
lastmod: "2026-11-20T00:25:09+00:00"
---

本頁列出下列服務支援的架構及其組成套件：

- [自訂訓練的預建容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/supported-frameworks.md.txt#custom_training)

- [預測與說明的預建容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/supported-frameworks.md.txt#predictions)

- [Gemini Enterprise Agent Platform 上 Ray 的預建容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/supported-frameworks.md.txt#ray)

- [Gemini Enterprise Agent Platform Pipelines](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/supported-frameworks.md.txt#pipelines)

如需深入了解架構支援政策，請參閱 [Agent Platform
架構支援政策](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/framework-support-policy).

## 自訂訓練支援的架構

Gemini Enterprise Agent Platform 使用容器映像檔來設定雲端資源，以處理您的訓練請求。以下版本支援 [自訂
訓練預建容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/pre-built-containers):

### TensorFlow

ML 架構版本 支援的加速器（以及 CUDA 版本，如適用） 修補與支援結束日期 可用性結束日期 支援的映像檔 2.17 (Python 3.10) CPU only Jul 11, 2025 Jul 11, 2026
- `us-docker.pkg.dev/vertex-ai/training/tf-cpu.2-17.py310:latest`
- `europe-docker.pkg.dev/vertex-ai/training/tf-cpu.2-17.py310:latest`
- `asia-docker.pkg.dev/vertex-ai/training/tf-cpu.2-17.py310:latest`

#### 內含相依套件

PyPI 套件 Ubuntu 套件 tensorflow 2.17.x （最新修補版本）  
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
其他 [Deep Learning Containers 相依套件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
gfortran  
gdb  
openjdk-8-jdk  
openjdk-8-jre-headless  
g++  
libio-all-perl  
libyaml-0-2  
其他 [Deep Learning Containers 相依套件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) 2.17 (Python 3.10) GPU (CUDA 12.x) Jul 11, 2025 Jul 11, 2026
- `us-docker.pkg.dev/vertex-ai/training/tf-gpu.2-17.py310:latest`
- `europe-docker.pkg.dev/vertex-ai/training/tf-gpu.2-17.py310:latest`
- `asia-docker.pkg.dev/vertex-ai/training/tf-gpu.2-17.py310:latest`

#### 內含相依套件

PyPI 套件 Ubuntu 套件 tensorflow 2.17.x （最新修補版本）  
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
其他 [Deep Learning Containers 相依套件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
gfortran  
gdb  
openjdk-8-jdk  
openjdk-8-jre-headless  
g++  
libio-all-perl  
libyaml-0-2  
其他 [Deep Learning Containers 相依套件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) 2.16 (Python 3.10) CPU only Jun 28, 2025 Jun 28, 2026
- `us-docker.pkg.dev/vertex-ai/training/tf-cpu.2-16.py310:latest`
- `europe-docker.pkg.dev/vertex-ai/training/tf-cpu.2-16.py310:latest`
- `asia-docker.pkg.dev/vertex-ai/training/tf-cpu.2-16.py310:latest`

#### 內含相依套件

PyPI 套件 Ubuntu 套件 tensorflow 2.16.x （最新修補版本）  
sympy 1.12  
xgboost 2.0.3  
python-json-logger 2.0.7  
WebOb 1.8.7  
Paste 3.7.1  
webapp2 3.0.0b1  
mock 5.1.0  
google-cloud-resource-manager 1.6.1  
cloudml-hypertune  
其他 [Deep Learning Containers 相依套件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
gfortran  
gdb  
openjdk-8-jdk  
openjdk-8-jre-headless  
g++  
libio-all-perl  
libyaml-0-2  
其他 [Deep Learning Containers 相依套件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) 2.16 (Python 3.10) GPU (CUDA 12.x) Jun 28, 2025 Jun 28, 2026
- `us-docker.pkg.dev/vertex-ai/training/tf-gpu.2-16.py310:latest`
- `europe-docker.pkg.dev/vertex-ai/training/tf-gpu.2-16.py310:latest`
- `asia-docker.pkg.dev/vertex-ai/training/tf-gpu.2-16.py310:latest`

#### 內含相依套件

PyPI 套件 Ubuntu 套件 tensorflow 2.16.x （最新修補版本）  
sympy 1.12  
xgboost 2.0.3  
python-json-logger 2.0.7  
WebOb 1.8.7  
Paste 3.7.1  
webapp2 3.0.0b1  
mock 5.1.0  
google-cloud-resource-manager 1.6.1  
cloudml-hypertune  
其他 [Deep Learning Containers 相依套件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
gfortran  
gdb  
openjdk-8-jdk  
openjdk-8-jre-headless  
g++  
libio-all-perl  
libyaml-0-2  
其他 [Deep Learning Containers 相依套件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) 2.15 (Python 3.10) CPU only Nov 14, 2024 Nov 14, 2025
- `us-docker.pkg.dev/vertex-ai/training/tf-cpu.2-15.py310:latest`
- `europe-docker.pkg.dev/vertex-ai/training/tf-cpu.2-15.py310:latest`
- `asia-docker.pkg.dev/vertex-ai/training/tf-cpu.2-15.py310:latest`

#### 內含相依套件

PyPI 套件 Ubuntu 套件 tensorflow 2.15.x （最新修補版本）  
sympy 1.12  
xgboost 2.0.3  
python-json-logger 2.0.7  
WebOb 1.8.7  
Paste 3.7.1  
webapp2 3.0.0b1  
mock 5.1.0  
google-cloud-resource-manager 1.6.1  
cloudml-hypertune  
其他 [Deep Learning Containers 相依套件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
gfortran  
gdb  
openjdk-8-jdk  
openjdk-8-jre-headless  
g++  
libio-all-perl  
libyaml-0-2  
其他 [Deep Learning Containers 相依套件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) 2.15 (Python 3.10) GPU (CUDA 12.x) Nov 14, 2024 Nov 14, 2025
- `us-docker.pkg.dev/vertex-ai/training/tf-gpu.2-15.py310:latest`
- `europe-docker.pkg.dev/vertex-ai/training/tf-gpu.2-15.py310:latest`
- `asia-docker.pkg.dev/vertex-ai/training/tf-gpu.2-15.py310:latest`

#### 內含相依套件

PyPI 套件 Ubuntu 套件 tensorflow 2.15.x （最新修補版本）  
sympy 1.12  
xgboost 2.0.3  
python-json-logger 2.0.7  
WebOb 1.8.7  
Paste 3.7.1  
webapp2 3.0.0b1  
mock 5.1.0  
google-cloud-resource-manager 1.6.1  
cloudml-hypertune  
其他 [Deep Learning Containers 相依套件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
gfortran  
gdb  
openjdk-8-jdk  
openjdk-8-jre-headless  
g++  
libio-all-perl  
libyaml-0-2  
其他 [Deep Learning Containers 相依套件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) 2.15 (Python 3.10) TPU only Oct 23, 2024 Oct 23, 2025
- `us-docker.pkg.dev/vertex-ai/training/tf-tpu.2-15.cp310:latest`
- `europe-docker.pkg.dev/vertex-ai/training/tf-tpu.2-15.cp310:latest`
- `asia-docker.pkg.dev/vertex-ai/training/tf-tpu.2-15.cp310:latest`

#### 內含相依套件

PyPI 套件 Ubuntu 套件 tensorflow 2.15.x （最新修補版本）  
sympy 1.12  
xgboost 2.0.3  
python-json-logger 2.0.7  
WebOb 1.8.7  
Paste 3.7.1  
webapp2 3.0.0b1  
mock 5.1.0  
google-cloud-resource-manager 1.6.1  
cloudml-hypertune  
其他 [Deep Learning Containers 相依套件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
gfortran  
gdb  
openjdk-8-jdk  
openjdk-8-jre-headless  
g++  
libio-all-perl  
libyaml-0-2  
其他 [Deep Learning Containers 相依套件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) 2.14 (Python 3.10) CPU only Sep 26, 2024 Sep 26, 2025
- `us-docker.pkg.dev/vertex-ai/training/tf-cpu.2-14.py310:latest`
- `europe-docker.pkg.dev/vertex-ai/training/tf-cpu.2-14.py310:latest`
- `asia-docker.pkg.dev/vertex-ai/training/tf-cpu.2-14.py310:latest`

#### 內含相依套件

PyPI 套件 Ubuntu 套件 tensorflow 2.14.x （最新修補版本）  
sympy 1.12  
xgboost 2.0.3  
python-json-logger 2.0.7  
WebOb 1.8.7  
Paste 3.7.1  
webapp2 3.0.0b1  
mock 5.1.0  
google-cloud-resource-manager 1.6.1  
cloudml-hypertune  
其他 [Deep Learning Containers 相依套件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
gfortran  
gdb  
openjdk-8-jdk  
openjdk-8-jre-headless  
g++  
libio-all-perl  
libyaml-0-2  
其他 [Deep Learning Containers 相依套件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) 2.14 (Python 3.10) GPU (CUDA 11.x) Sep 26, 2024 Sep 26, 2025
- `us-docker.pkg.dev/vertex-ai/training/tf-gpu.2-14.py310:latest`
- `europe-docker.pkg.dev/vertex-ai/training/tf-gpu.2-14.py310:latest`
- `asia-docker.pkg.dev/vertex-ai/training/tf-gpu.2-14.py310:latest`

#### 內含相依套件

PyPI 套件 Ubuntu 套件 tensorflow 2.14.x （最新修補版本）  
sympy 1.12  
xgboost 2.0.3  
python-json-logger 2.0.7  
WebOb 1.8.7  
Paste 3.7.1  
webapp2 3.0.0b1  
mock 5.1.0  
google-cloud-resource-manager 1.6.1  
cloudml-hypertune  
其他 [Deep Learning Containers 相依套件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
gfortran  
gdb  
openjdk-8-jdk  
openjdk-8-jre-headless  
g++  
libio-all-perl  
libyaml-0-2  
其他 [Deep Learning Containers 相依套件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) 2.13 (Python 3.10) CPU only Jul 5, 2024 Jul 5, 2025
- `us-docker.pkg.dev/vertex-ai/training/tf-cpu.2-13.py310:latest`
- `europe-docker.pkg.dev/vertex-ai/training/tf-cpu.2-13.py310:latest`
- `asia-docker.pkg.dev/vertex-ai/training/tf-cpu.2-13.py310:latest`

#### 內含相依套件

PyPI 套件 Ubuntu 套件 tensorflow 2.13.x （最新修補版本）  
sympy 1.12  
xgboost 2.0.3  
python-json-logger 2.0.7  
WebOb 1.8.7  
Paste 3.7.1  
webapp2 3.0.0b1  
mock 5.1.0  
google-cloud-resource-manager 1.6.1  
cloudml-hypertune  
其他 [Deep Learning Containers 相依套件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
gfortran  
gdb  
openjdk-8-jdk  
openjdk-8-jre-headless  
g++  
libio-all-perl  
libyaml-0-2  
其他 [Deep Learning Containers 相依套件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) 2.13 (Python 3.10) GPU (CUDA 11.x) Jul 5, 2024 Jul 5, 2025
- `us-docker.pkg.dev/vertex-ai/training/tf-gpu.2-13.py310:latest`
- `europe-docker.pkg.dev/vertex-ai/training/tf-gpu.2-13.py310:latest`
- `asia-docker.pkg.dev/vertex-ai/training/tf-gpu.2-13.py310:latest`

#### 內含相依套件

PyPI 套件 Ubuntu 套件 tensorflow 2.13.x （最新修補版本）  
sympy 1.12  
xgboost 2.0.3  
python-json-logger 2.0.7  
WebOb 1.8.7  
Paste 3.7.1  
webapp2 3.0.0b1  
mock 5.1.0  
google-cloud-resource-manager 1.6.1  
cloudml-hypertune  
其他 [Deep Learning Containers 相依套件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
gfortran  
gdb  
openjdk-8-jdk  
openjdk-8-jre-headless  
g++  
libio-all-perl  
libyaml-0-2  
其他 [Deep Learning Containers 相依套件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) 2.12 (Python 3.10) CPU only Jun 30, 2024 Jun 30, 2025
- `us-docker.pkg.dev/vertex-ai/training/tf-cpu.2-12.py310:latest`
- `europe-docker.pkg.dev/vertex-ai/training/tf-cpu.2-12.py310:latest`
- `asia-docker.pkg.dev/vertex-ai/training/tf-cpu.2-12.py310:latest`

#### 內含相依套件

PyPI 套件 Ubuntu 套件 tensorflow 2.12.x （最新修補版本）  
sympy 1.10.1  
xgboost 1.6.2  
python-json-logger 2.0.4  
WebOb 1.8.7  
Paste 3.5.0  
webapp2 3.0.0b1  
mock 5.0.0  
google-cloud-resource-manager 1.6.1  
cloudml-hypertune  
其他 [Deep Learning Containers 相依套件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
gfortran  
gdb  
openjdk-8-jdk  
openjdk-8-jre-headless  
g++  
libio-all-perl  
libyaml-0-2  
其他 [Deep Learning Containers 相依套件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) 2.12 (Python 3.10) GPU (CUDA 11.x) Jun 30, 2024 Jun 30, 2025
- `us-docker.pkg.dev/vertex-ai/training/tf-gpu.2-12.py310:latest`
- `europe-docker.pkg.dev/vertex-ai/training/tf-gpu.2-12.py310:latest`
- `asia-docker.pkg.dev/vertex-ai/training/tf-gpu.2-12.py310:latest`

#### 內含相依套件

PyPI 套件 Ubuntu 套件 tensorflow 2.12.x （最新修補版本）  
sympy 1.10.1  
xgboost 1.6.2  
python-json-logger 2.0.4  
WebOb 1.8.7  
Paste 3.5.0  
webapp2 3.0.0b1  
mock 5.0.0  
google-cloud-resource-manager 1.6.1  
cloudml-hypertune  
其他 [Deep Learning Containers 相依套件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
gfortran  
gdb  
openjdk-8-jdk  
openjdk-8-jre-headless  
g++  
libio-all-perl  
libyaml-0-2  
其他 [Deep Learning Containers 相依套件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) 2.12 (Python 3.8) TPU only Jun 30, 2024 Jun 30, 2025
- `us-docker.pkg.dev/vertex-ai/training/tf-tpu.2-12:latest`
- `europe-docker.pkg.dev/vertex-ai/training/tf-tpu.2-12:latest`
- `asia-docker.pkg.dev/vertex-ai/training/tf-tpu.2-12:latest`

#### 內含相依套件

PyPI 套件 Ubuntu 套件 tensorflow 2.12.x （最新修補版本）  
sympy 1.10.1  
xgboost 1.6.2  
python-json-logger 2.0.4  
WebOb 1.8.7  
Paste 3.5.0  
webapp2 3.0.0b1  
mock 5.0.0  
google-cloud-resource-manager 1.6.1  
cloudml-hypertune  
其他 [Deep Learning Containers 相依套件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
gfortran  
gdb  
openjdk-8-jdk  
openjdk-8-jre-headless  
g++  
libio-all-perl  
libyaml-0-2  
其他 [Deep Learning Containers 相依套件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) 2.11 (Python 3.10) CPU only Nov 15, 2023 Nov 15, 2024
- `us-docker.pkg.dev/vertex-ai/training/tf-cpu.2-11.py310:latest`
- `europe-docker.pkg.dev/vertex-ai/training/tf-cpu.2-11.py310:latest`
- `asia-docker.pkg.dev/vertex-ai/training/tf-cpu.2-11.py310:latest`

#### 內含相依套件

PyPI 套件 Ubuntu 套件 tensorflow 2.11.x （最新修補版本）  
sympy 1.10.1  
xgboost 1.6.2  
python-json-logger 2.0.4  
WebOb 1.8.7  
Paste 3.5.0  
webapp2 3.0.0b1  
mock 5.0.0  
google-cloud-resource-manager 1.6.1  
cloudml-hypertune  
其他 [Deep Learning Containers 相依套件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
gfortran  
gdb  
openjdk-8-jdk  
openjdk-8-jre-headless  
g++  
libio-all-perl  
libyaml-0-2  
其他 [Deep Learning Containers 相依套件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) 2.11 (Python 3.10) GPU (CUDA 11.x) Nov 15, 2023 Nov 15, 2024
- `us-docker.pkg.dev/vertex-ai/training/tf-gpu.2-11.py310:latest`
- `europe-docker.pkg.dev/vertex-ai/training/tf-gpu.2-11.py310:latest`
- `asia-docker.pkg.dev/vertex-ai/training/tf-gpu.2-11.py310:latest`

#### 內含相依套件

PyPI 套件 Ubuntu 套件 tensorflow 2.11.x （最新修補版本）  
sympy 1.10.1  
xgboost 1.6.2  
python-json-logger 2.0.4  
WebOb 1.8.7  
Paste 3.5.0  
webapp2 3.0.0b1  
mock 5.0.0  
google-cloud-resource-manager 1.6.1  
cloudml-hypertune  
其他 [Deep Learning Containers 相依套件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
gfortran  
gdb  
openjdk-8-jdk  
openjdk-8-jre-headless  
g++  
libio-all-perl  
libyaml-0-2  
其他 [Deep Learning Containers 相依套件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) 2.11 (Python 3.7) CPU only Nov 15, 2023 Nov 15, 2024
- `us-docker.pkg.dev/vertex-ai/training/tf-cpu.2-11:latest`
- `europe-docker.pkg.dev/vertex-ai/training/tf-cpu.2-11:latest`
- `asia-docker.pkg.dev/vertex-ai/training/tf-cpu.2-11:latest`

#### 內含相依套件

PyPI 套件 Ubuntu 套件 tensorflow 2.11.x （最新修補版本）  
sympy 1.10.1  
xgboost 1.6.2  
python-json-logger 2.0.4  
WebOb 1.8.7  
Paste 3.5.0  
webapp2 3.0.0b1  
mock 5.0.0  
google-cloud-resource-manager 1.6.1  
cloudml-hypertune  
其他 [Deep Learning Containers 相依套件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
gfortran  
gdb  
openjdk-8-jdk  
openjdk-8-jre-headless  
g++  
libio-all-perl  
libyaml-0-2  
其他 [Deep Learning Containers 相依套件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) 2.11 (Python 3.7) GPU (CUDA 11.x) Nov 15, 2023 Nov 15, 2024
- `us-docker.pkg.dev/vertex-ai/training/tf-gpu.2-11:latest`
- `europe-docker.pkg.dev/vertex-ai/training/tf-gpu.2-11:latest`
- `asia-docker.pkg.dev/vertex-ai/training/tf-gpu.2-11:latest`

#### 內含相依套件

PyPI 套件 Ubuntu 套件 tensorflow 2.11.x （最新修補版本）  
sympy 1.10.1  
xgboost 1.6.2  
python-json-logger 2.0.4  
WebOb 1.8.7  
Paste 3.5.0  
webapp2 3.0.0b1  
mock 5.0.0  
google-cloud-resource-manager 1.6.1  
cloudml-hypertune  
其他 [Deep Learning Containers 相依套件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
gfortran  
gdb  
openjdk-8-jdk  
openjdk-8-jre-headless  
g++  
libio-all-perl  
libyaml-0-2  
其他 [Deep Learning Containers 相依套件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) 2.9 (Python 3.10) CPU only Nov 15, 2023 Nov 15, 2024
- `us-docker.pkg.dev/vertex-ai/training/tf-cpu.2-9.py310:latest`
- `europe-docker.pkg.dev/vertex-ai/training/tf-cpu.2-9.py310:latest`
- `asia-docker.pkg.dev/vertex-ai/training/tf-cpu.2-9.py310:latest`

#### 內含相依套件

PyPI 套件 Ubuntu 套件 tensorflow 2.9.x （最新修補版本）  
sympy 1.10.1  
xgboost 1.6.1  
python-json-logger 2.0.2  
WebOb 1.8.7  
Paste 3.5.0  
webapp2 3.0.0b1  
mock 4.0.3  
google-cloud-resource-manager 1.5.0  
cloudml-hypertune  
其他 [Deep Learning Containers 相依套件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
gfortran  
gdb  
openjdk-8-jdk  
openjdk-8-jre-headless  
g++  
libio-all-perl  
libyaml-0-2  
其他 [Deep Learning Containers 相依套件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) 2.9 (Python 3.10) GPU (CUDA 11.x) Nov 15, 2023 Nov 15, 2024
- `us-docker.pkg.dev/vertex-ai/training/tf-gpu.2-9.py310:latest`
- `europe-docker.pkg.dev/vertex-ai/training/tf-gpu.2-9.py310:latest`
- `asia-docker.pkg.dev/vertex-ai/training/tf-gpu.2-9.py310:latest`

#### 內含相依套件

PyPI 套件 Ubuntu 套件 tensorflow 2.9.x （最新修補版本）  
sympy 1.10.1  
xgboost 1.6.1  
python-json-logger 2.0.2  
WebOb 1.8.7  
Paste 3.5.0  
webapp2 3.0.0b1  
mock 4.0.3  
google-cloud-resource-manager 1.5.0  
cloudml-hypertune  
其他 [Deep Learning Containers 相依套件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
gfortran  
gdb  
openjdk-8-jdk  
openjdk-8-jre-headless  
g++  
libio-all-perl  
libyaml-0-2  
其他 [Deep Learning Containers 相依套件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) 2.9 (Python 3.7) CPU only Nov 15, 2023 Nov 15, 2024
- `us-docker.pkg.dev/vertex-ai/training/tf-cpu.2-9:latest`
- `europe-docker.pkg.dev/vertex-ai/training/tf-cpu.2-9:latest`
- `asia-docker.pkg.dev/vertex-ai/training/tf-cpu.2-9:latest`

#### 內含相依套件

PyPI 套件 Ubuntu 套件 tensorflow 2.9.x （最新修補版本）  
sympy 1.10.1  
xgboost 1.6.1  
python-json-logger 2.0.2  
WebOb 1.8.7  
Paste 3.5.0  
webapp2 3.0.0b1  
mock 4.0.3  
google-cloud-resource-manager 1.5.0  
cloudml-hypertune  
其他 [Deep Learning Containers 相依套件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
gfortran  
gdb  
openjdk-8-jdk  
openjdk-8-jre-headless  
g++  
libio-all-perl  
libyaml-0-2  
其他 [Deep Learning Containers 相依套件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) 2.9 (Python 3.7) GPU (CUDA 11.x) Nov 15, 2023 Nov 15, 2024
- `us-docker.pkg.dev/vertex-ai/training/tf-gpu.2-9:latest`
- `europe-docker.pkg.dev/vertex-ai/training/tf-gpu.2-9:latest`
- `asia-docker.pkg.dev/vertex-ai/training/tf-gpu.2-9:latest`

#### 內含相依套件

PyPI 套件 Ubuntu 套件 tensorflow 2.9.x （最新修補版本）  
sympy 1.10.1  
xgboost 1.6.1  
python-json-logger 2.0.2  
WebOb 1.8.7  
Paste 3.5.0  
webapp2 3.0.0b1  
mock 4.0.3  
google-cloud-resource-manager 1.5.0  
cloudml-hypertune  
其他 [Deep Learning Containers 相依套件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
gfortran  
gdb  
openjdk-8-jdk  
openjdk-8-jre-headless  
g++  
libio-all-perl  
libyaml-0-2  
其他 [Deep Learning Containers 相依套件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) 2.8 (Python 3.10) CPU only Nov 15, 2023 Nov 15, 2024
- `us-docker.pkg.dev/vertex-ai/training/tf-cpu.2-8.py310:latest`
- `europe-docker.pkg.dev/vertex-ai/training/tf-cpu.2-8.py310:latest`
- `asia-docker.pkg.dev/vertex-ai/training/tf-cpu.2-8.py310:latest`

#### 內含相依套件

PyPI 套件 Ubuntu 套件 tensorflow 2.8.x （最新修補版本）  
sympy 1.9  
xgboost 1.5.2  
python-json-logger 2.0.2  
WebOb 1.8.7  
Paste 3.5.0  
webapp2 3.0.0b1  
mock 4.0.3  
google-cloud-resource-manager 1.3.3  
cloudml-hypertune  
其他 [Deep Learning Containers 相依套件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
gfortran  
gdb  
openjdk-8-jdk  
openjdk-8-jre-headless  
g++  
libio-all-perl  
libyaml-0-2  
其他 [Deep Learning Containers 相依套件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) 2.8 (Python 3.10) GPU (CUDA 11.x) Nov 15, 2023 Nov 15, 2024
- `us-docker.pkg.dev/vertex-ai/training/tf-gpu.2-8.py310:latest`
- `europe-docker.pkg.dev/vertex-ai/training/tf-gpu.2-8.py310:latest`
- `asia-docker.pkg.dev/vertex-ai/training/tf-gpu.2-8.py310:latest`

#### 內含相依套件

PyPI 套件 Ubuntu 套件 tensorflow 2.8.x （最新修補版本）  
sympy 1.9  
xgboost 1.5.2  
python-json-logger 2.0.2  
WebOb 1.8.7  
Paste 3.5.0  
webapp2 3.0.0b1  
mock 4.0.3  
google-cloud-resource-manager 1.3.3  
cloudml-hypertune  
其他 [Deep Learning Containers 相依套件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
gfortran  
gdb  
openjdk-8-jdk  
openjdk-8-jre-headless  
g++  
libio-all-perl  
libyaml-0-2  
其他 [Deep Learning Containers 相依套件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) 2.8 (Python 3.7) CPU only Nov 15, 2023 Nov 15, 2024
- `us-docker.pkg.dev/vertex-ai/training/tf-cpu.2-8:latest`
- `europe-docker.pkg.dev/vertex-ai/training/tf-cpu.2-8:latest`
- `asia-docker.pkg.dev/vertex-ai/training/tf-cpu.2-8:latest`

#### 內含相依套件

PyPI 套件 Ubuntu 套件 tensorflow 2.8.x （最新修補版本）  
sympy 1.9  
xgboost 1.5.2  
python-json-logger 2.0.2  
WebOb 1.8.7  
Paste 3.5.0  
webapp2 3.0.0b1  
mock 4.0.3  
google-cloud-resource-manager 1.3.3  
cloudml-hypertune  
其他 [Deep Learning Containers 相依套件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
gfortran  
gdb  
openjdk-8-jdk  
openjdk-8-jre-headless  
g++  
libio-all-perl  
libyaml-0-2  
其他 [Deep Learning Containers 相依套件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) 2.8 (Python 3.7) GPU (CUDA 11.x) Nov 15, 2023 Nov 15, 2024
- `us-docker.pkg.dev/vertex-ai/training/tf-gpu.2-8:latest`
- `europe-docker.pkg.dev/vertex-ai/training/tf-gpu.2-8:latest`
- `asia-docker.pkg.dev/vertex-ai/training/tf-gpu.2-8:latest`

#### 內含相依套件

PyPI 套件 Ubuntu 套件 tensorflow 2.8.x （最新修補版本）  
sympy 1.9  
xgboost 1.5.2  
python-json-logger 2.0.2  
WebOb 1.8.7  
Paste 3.5.0  
webapp2 3.0.0b1  
mock 4.0.3  
google-cloud-resource-manager 1.3.3  
cloudml-hypertune  
其他 [Deep Learning Containers 相依套件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
gfortran  
gdb  
openjdk-8-jdk  
openjdk-8-jre-headless  
g++  
libio-all-perl  
libyaml-0-2  
其他 [Deep Learning Containers 相依套件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) 2.7 (Python 3.7) CPU only Sep 1, 2023 Sep 1, 2024
- `us-docker.pkg.dev/vertex-ai/training/tf-cpu.2-7:latest`
- `europe-docker.pkg.dev/vertex-ai/training/tf-cpu.2-7:latest`
- `asia-docker.pkg.dev/vertex-ai/training/tf-cpu.2-7:latest`

#### 內含相依套件

PyPI 套件 Ubuntu 套件 tensorflow 2.7.x （最新修補版本）  
sympy 1.9  
xgboost 1.5.0  
python-json-logger 2.0.2  
WebOb 1.8.7  
Paste 3.5.0  
webapp2 3.0.0b1  
mock 4.0.3  
google-cloud-resource-manager 1.3.1  
cloudml-hypertune  
其他 [Deep Learning Containers 相依套件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) curl  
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

#### 內含相依套件

PyPI 套件 Ubuntu 套件 tensorflow 2.7.x （最新修補版本）  
sympy 1.9  
xgboost 1.5.0  
python-json-logger 2.0.2  
WebOb 1.8.7  
Paste 3.5.0  
webapp2 3.0.0b1  
mock 4.0.3  
google-cloud-resource-manager 1.3.1  
cloudml-hypertune  
其他 [Deep Learning Containers 相依套件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) curl  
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

#### 內含相依套件

PyPI 套件 Ubuntu 套件 tensorflow 2.6.x （最新修補版本）  
sympy 1.8  
xgboost 1.4.2  
python-json-logger 2.0.2  
WebOb 1.8.7  
Paste 3.5.0  
webapp2 3.0.0b1  
mock 4.0.3  
google-cloud-resource-manager 1.0.2  
cloudml-hypertune  
其他 [Deep Learning Containers 相依套件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) curl  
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

#### 內含相依套件

PyPI 套件 Ubuntu 套件 tensorflow 2.6.x （最新修補版本）  
sympy 1.8  
xgboost 1.4.2  
python-json-logger 2.0.2  
WebOb 1.8.7  
Paste 3.5.0  
webapp2 3.0.0b1  
mock 4.0.3  
google-cloud-resource-manager 1.0.2  
cloudml-hypertune  
其他 [Deep Learning Containers 相依套件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) curl  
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

#### 內含相依套件

PyPI 套件 Ubuntu 套件 tensorflow 2.5.x （最新修補版本）  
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
其他 [Deep Learning Containers 相依套件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) curl  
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

#### 內含相依套件

PyPI 套件 Ubuntu 套件 tensorflow 2.5.x （最新修補版本）  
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
其他 [Deep Learning Containers 相依套件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) curl  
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

#### 內含相依套件

PyPI 套件 Ubuntu 套件 tensorflow 2.4.x （最新修補版本）  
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

#### 內含相依套件

PyPI 套件 Ubuntu 套件 tensorflow 2.4.x （最新修補版本）  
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

#### 內含相依套件

PyPI 套件 Ubuntu 套件 tensorflow 2.3.x （最新修補版本）  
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

#### 內含相依套件

PyPI 套件 Ubuntu 套件 tensorflow 2.3.x （最新修補版本）  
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

#### 內含相依套件

PyPI 套件 Ubuntu 套件 tensorflow 2.2.x （最新修補版本）  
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

#### 內含相依套件

PyPI 套件 Ubuntu 套件 tensorflow 2.2.x （最新修補版本）  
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

#### 內含相依套件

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

#### 內含相依套件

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

#### 內含相依套件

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

#### 內含相依套件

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

ML 架構版本 支援的加速器（以及 CUDA 版本，如適用） 修補與支援結束日期 可用性結束日期 支援的映像檔 2.4 (Python 3.10) CPU only Jul 24, 2025 Jul 24, 2026
- `us-docker.pkg.dev/vertex-ai/training/pytorch-xla.2-4.py310:latest`
- `europe-docker.pkg.dev/vertex-ai/training/pytorch-xla.2-4.py310:latest`
- `asia-docker.pkg.dev/vertex-ai/training/pytorch-xla.2-4.py310:latest`

#### 內含相依套件

PyPI 套件 Ubuntu 套件 PyTorch 2.4.x （最新修補版本）  
pandas 2.2.3  
absl-py 2.1.0  
cloud-tpu-client 0.10  
python-json-logger 3.2.1  
scikit-learn 1.6.1  
cloudml-hypertune  
其他 [Deep Learning Containers 相依套件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) curl  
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

#### 內含相依套件

PyPI 套件 Ubuntu 套件 PyTorch 2.4.x （最新修補版本）  
pandas 2.2.3  
absl-py 2.1.0  
cloud-tpu-client 0.10  
python-json-logger 3.2.1  
scikit-learn 1.6.1  
cloudml-hypertune  
其他 [Deep Learning Containers 相依套件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) curl  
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

#### 內含相依套件

PyPI 套件 Ubuntu 套件 PyTorch 2.3.x （最新修補版本）  
absl-py 2.1.0  
cloud-tpu-client 0.10  
python-json-logger 2.0.7  
cloudml-hypertune  
其他 [Deep Learning Containers 相依套件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) curl  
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

#### 內含相依套件

PyPI 套件 Ubuntu 套件 PyTorch 2.3.x （最新修補版本）  
absl-py 2.1.0  
cloud-tpu-client 0.10  
python-json-logger 2.0.7  
cloudml-hypertune  
其他 [Deep Learning Containers 相依套件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) curl  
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

#### 內含相依套件

PyPI 套件 Ubuntu 套件 PyTorch 2.2.x （最新修補版本）  
absl-py 2.1.0  
cloud-tpu-client 0.10  
python-json-logger 2.0.7  
cloudml-hypertune  
其他 [Deep Learning Containers 相依套件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) curl  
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

#### 內含相依套件

PyPI 套件 Ubuntu 套件 PyTorch 2.2.x （最新修補版本）  
absl-py 2.1.0  
cloud-tpu-client 0.10  
python-json-logger 2.0.7  
cloudml-hypertune  
其他 [Deep Learning Containers 相依套件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) curl  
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

#### 內含相依套件

PyPI 套件 Ubuntu 套件 PyTorch 2.2.x （最新修補版本）  
absl-py 2.1.0  
cloud-tpu-client 0.10  
python-json-logger 2.0.7  
tpu-info  
cloudml-hypertune  
其他 [Deep Learning Containers 相依套件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) curl  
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

#### 內含相依套件

PyPI 套件 Ubuntu 套件 PyTorch 2.1.x （最新修補版本）  
absl-py 2.1.0  
cloud-tpu-client 0.10  
python-json-logger 2.0.7  
cloudml-hypertune  
其他 [Deep Learning Containers 相依套件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) curl  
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

#### 內含相依套件

PyPI 套件 Ubuntu 套件 PyTorch 2.1.x （最新修補版本）  
absl-py 2.1.0  
cloud-tpu-client 0.10  
python-json-logger 2.0.7  
cloudml-hypertune  
其他 [Deep Learning Containers 相依套件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) curl  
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

#### 內含相依套件

PyPI 套件 Ubuntu 套件 PyTorch 2.3.x （最新修補版本）  
absl-py 2.1.0  
cloud-tpu-client 0.10  
python-json-logger 2.0.7  
tpu-info  
cloudml-hypertune  
其他 [Deep Learning Containers 相依套件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) curl  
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

#### 內含相依套件

PyPI 套件 Ubuntu 套件 PyTorch 2.0.x （最新修補版本）  
absl-py 2.1.0  
cloud-tpu-client 0.10  
python-json-logger 2.0.7  
cloudml-hypertune  
其他 [Deep Learning Containers 相依套件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) curl  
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

#### 內含相依套件

PyPI 套件 Ubuntu 套件 PyTorch 2.0.x （最新修補版本）  
absl-py 2.1.0  
cloud-tpu-client 0.10  
python-json-logger 2.0.7  
cloudml-hypertune  
其他 [Deep Learning Containers 相依套件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) curl  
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

#### 內含相依套件

PyPI 套件 Ubuntu 套件 PyTorch 2.0.x （最新修補版本）  
absl-py 2.1.0  
cloud-tpu-client 0.10  
python-json-logger 2.0.7  
cloudml-hypertune  
其他 [Deep Learning Containers 相依套件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) curl  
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

#### 內含相依套件

PyPI 套件 Ubuntu 套件 PyTorch 1.13.x （最新修補版本）  
absl-py 1.3.0  
cloud-tpu-client 0.10  
python-json-logger 2.0.4  
cloudml-hypertune  
其他 [Deep Learning Containers 相依套件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) ca-certificates-java  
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

#### 內含相依套件

PyPI 套件 Ubuntu 套件 PyTorch 1.13.x （最新修補版本）  
absl-py 1.3.0  
cloud-tpu-client 0.10  
python-json-logger 2.0.4  
cloudml-hypertune  
其他 [Deep Learning Containers 相依套件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) ca-certificates-java  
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

#### 內含相依套件

PyPI 套件 Ubuntu 套件 PyTorch 1.12.x （最新修補版本）  
absl-py 1.3.0  
cloud-tpu-client 0.10  
python-json-logger 2.0.4  
cloudml-hypertune  
其他 [Deep Learning Containers 相依套件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) ca-certificates-java  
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

#### 內含相依套件

PyPI 套件 Ubuntu 套件 PyTorch 1.12.x （最新修補版本）  
absl-py 1.3.0  
cloud-tpu-client 0.10  
python-json-logger 2.0.4  
cloudml-hypertune  
其他 [Deep Learning Containers 相依套件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) ca-certificates-java  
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

#### 內含相依套件

PyPI 套件 Ubuntu 套件 PyTorch 1.11.x （最新修補版本）  
absl-py 1.0.0  
cloud-tpu-client 0.10  
python-json-logger 2.0.2  
cloudml-hypertune  
其他 [Deep Learning Containers 相依套件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) ca-certificates-java  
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

#### 內含相依套件

PyPI 套件 Ubuntu 套件 PyTorch 1.11.x （最新修補版本）  
absl-py 1.0.0  
cloud-tpu-client 0.10  
python-json-logger 2.0.2  
cloudml-hypertune  
其他 [Deep Learning Containers 相依套件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) ca-certificates-java  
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

#### 內含相依套件

PyPI 套件 Ubuntu 套件 PyTorch 1.10.x （最新修補版本）  
absl-py 1.0.0  
cloud-tpu-client 0.10  
python-json-logger 2.0.2  
cloudml-hypertune  
其他 [Deep Learning Containers 相依套件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) ca-certificates-java  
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

#### 內含相依套件

PyPI 套件 Ubuntu 套件 PyTorch 1.10.x （最新修補版本）  
absl-py 1.0.0  
cloud-tpu-client 0.10  
python-json-logger 2.0.2  
cloudml-hypertune  
其他 [Deep Learning Containers 相依套件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) ca-certificates-java  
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

#### 內含相依套件

PyPI 套件 Ubuntu 套件 PyTorch 1.9.x （最新修補版本）  
absl-py 0.13.0  
cloud-tpu-client 0.10  
python-json-logger 2.0.2  
cloudml-hypertune  
其他 [Deep Learning Containers 相依套件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) curl  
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

#### 內含相依套件

PyPI 套件 Ubuntu 套件 PyTorch 1.9.x （最新修補版本）  
absl-py 0.13.0  
cloud-tpu-client 0.10  
python-json-logger 2.0.2  
cloudml-hypertune  
其他 [Deep Learning Containers 相依套件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) curl  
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

#### 內含相依套件

[Deep Learning Containers 相依套件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) 1.7 (Python 3.7) GPU (CUDA 11.x) Sep 1, 2023 Sep 1, 2024
- `us-docker.pkg.dev/vertex-ai/training/pytorch-gpu.1-7:latest`
- `europe-docker.pkg.dev/vertex-ai/training/pytorch-gpu.1-7:latest`
- `asia-docker.pkg.dev/vertex-ai/training/pytorch-gpu.1-7:latest`

#### 內含相依套件

[Deep Learning Containers 相依套件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) 1.6 (Python 3.7) CPU only Sep 1, 2023 Sep 1, 2024
- `us-docker.pkg.dev/vertex-ai/training/pytorch-xla.1-6:latest`
- `europe-docker.pkg.dev/vertex-ai/training/pytorch-xla.1-6:latest`
- `asia-docker.pkg.dev/vertex-ai/training/pytorch-xla.1-6:latest`

#### 內含相依套件

[Deep Learning Containers 相依套件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) 1.6 (Python 3.7) GPU (CUDA 11.x) Sep 1, 2023 Sep 1, 2024
- `us-docker.pkg.dev/vertex-ai/training/pytorch-gpu.1-6:latest`
- `europe-docker.pkg.dev/vertex-ai/training/pytorch-gpu.1-6:latest`
- `asia-docker.pkg.dev/vertex-ai/training/pytorch-gpu.1-6:latest`

#### 內含相依套件

[Deep Learning Containers 相依套件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) 1.4 (Python 3.7) CPU only Sep 1, 2023 Sep 1, 2024
- `us-docker.pkg.dev/vertex-ai/training/pytorch-cpu.1-4:latest`
- `europe-docker.pkg.dev/vertex-ai/training/pytorch-cpu.1-4:latest`
- `asia-docker.pkg.dev/vertex-ai/training/pytorch-cpu.1-4:latest`

#### 內含相依套件

[Deep Learning Containers 相依套件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) 1.4 (Python 3.7) GPU (CUDA 11.x) Sep 1, 2023 Sep 1, 2024
- `us-docker.pkg.dev/vertex-ai/training/pytorch-gpu.1-4:latest`
- `europe-docker.pkg.dev/vertex-ai/training/pytorch-gpu.1-4:latest`
- `asia-docker.pkg.dev/vertex-ai/training/pytorch-gpu.1-4:latest`

#### 內含相依套件

[Deep Learning Containers 相依套件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software)

### scikit-learn

ML 架構版本 支援的加速器（以及 CUDA 版本，如適用） 修補與支援結束日期 可用性結束日期 支援的映像檔 1.6 (Python 3.10) CPU only Jul 11, 2025 Jul 11, 2026
- `us-docker.pkg.dev/vertex-ai/training/sklearn-cpu.1-6:latest`
- `europe-docker.pkg.dev/vertex-ai/training/sklearn-cpu.1-6:latest`
- `asia-docker.pkg.dev/vertex-ai/training/sklearn-cpu.1-6:latest`

#### 內含相依套件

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
其他 [Deep Learning Containers 相依套件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) 1.6 (Python 3.10) GPU (CUDA 12.x) Jul 11, 2025 Jul 11, 2026
- `us-docker.pkg.dev/vertex-ai/training/sklearn-gpu.1-6:latest`
- `europe-docker.pkg.dev/vertex-ai/training/sklearn-gpu.1-6:latest`
- `asia-docker.pkg.dev/vertex-ai/training/sklearn-gpu.1-6:latest`

#### 內含相依套件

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
其他 [Deep Learning Containers 相依套件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) 1.0 (Python 3.10) CPU only June 30, 2024 June 30, 2025
- `us-docker.pkg.dev/vertex-ai/training/sklearn-cpu.1-0:latest`
- `europe-docker.pkg.dev/vertex-ai/training/sklearn-cpu.1-0:latest`
- `asia-docker.pkg.dev/vertex-ai/training/sklearn-cpu.1-0:latest`

#### 內含相依套件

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

#### 內含相依套件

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

#### 內含相依套件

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

ML 架構版本 支援的加速器（以及 CUDA 版本，如適用） 修補與支援結束日期 可用性結束日期 支援的映像檔 2.1 (Python 3.10) CPU only Jul 11, 2025 Jul 11, 2026
- `us-docker.pkg.dev/vertex-ai/training/xgboost-cpu.2-1:latest`
- `europe-docker.pkg.dev/vertex-ai/training/xgboost-cpu.2-1:latest`
- `asia-docker.pkg.dev/vertex-ai/training/xgboost-cpu.2-1:latest`

#### 內含相依套件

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
其他 [Deep Learning Containers 相依套件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) 2.1 (Python 3.10) GPU (CUDA 12.x) Jul 11, 2025 Jul 11, 2026
- `us-docker.pkg.dev/vertex-ai/training/xgboost-gpu.2-1:latest`
- `europe-docker.pkg.dev/vertex-ai/training/xgboost-gpu.2-1:latest`
- `asia-docker.pkg.dev/vertex-ai/training/xgboost-gpu.2-1:latest`

#### 內含相依套件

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
其他 [Deep Learning Containers 相依套件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) 1.6 (Python 3.10) CPU only June 30, 2024 June 30, 2025
- `us-docker.pkg.dev/vertex-ai/training/xgboost-cpu.1-6:latest`
- `europe-docker.pkg.dev/vertex-ai/training/xgboost-cpu.1-6:latest`
- `asia-docker.pkg.dev/vertex-ai/training/xgboost-cpu.1-6:latest`

#### 內含相依套件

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

#### 內含相依套件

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

#### 內含相依套件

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

## 預測與說明支援的架構

Gemini Enterprise Agent Platform 使用容器映像檔來設定雲端資源，以處理您的預測請求。以下版本支援 [預建
預測與說明容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/pre-built-containers):

### TensorFlow

#### 可用的 TensorFlow 容器映像檔（按一下展開）

| ML 架構版本 | 支援的加速器（以及 CUDA 版本，如適用） | 修補與支援結束日期 | 可用性結束日期 | 支援的映像檔 |
|---|---|---|---|---|
| 2.15 | CPU only | July 14, 2026 | Jan 14, 2027 | - `us-docker.pkg.dev/vertex-ai/prediction/tf2-cpu.2-15:latest` - `europe-docker.pkg.dev/vertex-ai/prediction/tf2-cpu.2-15:latest` - `asia-docker.pkg.dev/vertex-ai/prediction/tf2-cpu.2-15:latest` |
| 2.15 | GPU (CUDA 12.x) | July 14, 2026 | Jan 14, 2027 | - `us-docker.pkg.dev/vertex-ai/prediction/tf2-gpu.2-15:latest` - `europe-docker.pkg.dev/vertex-ai/prediction/tf2-gpu.2-15:latest` - `asia-docker.pkg.dev/vertex-ai/prediction/tf2-gpu.2-15:latest` |
| 2.14 | CPU only | Jan 14, 2026 | Jan 14, 2027 | - `us-docker.pkg.dev/vertex-ai/prediction/tf2-cpu.2-14:latest` - `europe-docker.pkg.dev/vertex-ai/prediction/tf2-cpu.2-14:latest` - `asia-docker.pkg.dev/vertex-ai/prediction/tf2-cpu.2-14:latest` |
| 2.14 | GPU (CUDA 12.x) | Jan 14, 2026 | Jan 14, 2027 | - `us-docker.pkg.dev/vertex-ai/prediction/tf2-gpu.2-14:latest` - `europe-docker.pkg.dev/vertex-ai/prediction/tf2-gpu.2-14:latest` - `asia-docker.pkg.dev/vertex-ai/prediction/tf2-gpu.2-14:latest` |
| 2.13 | CPU only | Nov 28, 2024 | Nov 28, 2025 |   |
| 2.13 | GPU (CUDA 12.x) | Nov 28, 2024 | Nov 28, 2025 |   |
| 2.12 | CPU only | June 30, 2024 | June 30, 2025 |   |
| 2.12 | GPU (CUDA 11.x) | June 30, 2024 | June 30, 2025 |   |
| 2.11 | CPU only | Nov 15, 2023 | Nov 15, 2024 |   |
| 2.11 | GPU (CUDA 11.x) | Nov 15, 2023 | Nov 15, 2024 |   |
| 2.10 | CPU only | Nov 15, 2023 | Nov 15, 2024 |   |
| 2.10 | GPU (CUDA 11.x) | Nov 15, 2023 | Nov 15, 2024 |   |
| 2.9 | CPU only | Nov 15, 2023 | Nov 15, 2024 |   |
| 2.9 | GPU (CUDA 11.x) | Nov 15, 2023 | Nov 15, 2024 |   |
| 2.8 | CPU only | Nov 15, 2023 | Nov 15, 2024 |   |
| 2.8 | GPU (CUDA 11.x) | Nov 15, 2023 | Nov 15, 2024 |   |
| 2.7 | CPU only | Nov 15, 2023 | Nov 15, 2024 |   |
| 2.7 | GPU (CUDA 11.x) | Nov 15, 2023 | Nov 15, 2024 |   |
| 2.6 | CPU only | Nov 15, 2023 | Nov 15, 2024 |   |
| 2.6 | GPU (CUDA 11.x) | Nov 15, 2023 | Nov 15, 2024 |   |
| 2.5 | CPU only | Nov 15, 2023 | Nov 15, 2024 |   |
| 2.5 | GPU (CUDA 11.x) | Nov 15, 2023 | Nov 15, 2024 |   |
| 2.4 | CPU only | Nov 15, 2023 | Nov 15, 2024 |   |
| 2.4 | GPU (CUDA 11.x) | Nov 15, 2023 | Nov 15, 2024 |   |
| 2.3 | CPU only | Nov 15, 2023 | Nov 15, 2024 |   |
| 2.3 | GPU (CUDA 11.x) | Nov 15, 2023 | Nov 15, 2024 |   |
| 2.2 | CPU only | Nov 15, 2023 | Nov 15, 2024 |   |
| 2.2 | GPU (CUDA 11.x) | Nov 15, 2023 | Nov 15, 2024 |   |
| 2.1 | CPU only | Nov 15, 2023 | Nov 15, 2024 |   |
| 2.1 | GPU (CUDA 11.x) | Nov 15, 2023 | Nov 15, 2024 |   |
| 1.15 | CPU only | Nov 15, 2023 | Nov 15, 2024 |   |
| 1.15 | GPU (CUDA 11.x) | Nov 15, 2023 | Nov 15, 2024 |   |

### 最佳化 TensorFlow 執行階段

下列容器映像檔使用最佳化 TensorFlow 執行階段。如需更多資訊，請參閱 [使用最佳化 TensorFlow 執行階段](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/optimized-tensorflow-runtime.md.txt).

#### 可用的最佳化 TensorFlow 執行階段容器映像檔（按一下展開）

| ML 架構版本 | 支援的加速器（以及 CUDA 版本，如適用） | 修補與支援結束日期 | 可用性結束日期 | 支援的映像檔 |
|---|---|---|---|---|
| nightly | CPU only | Not applicable | Not applicable | - `us-docker.pkg.dev/vertex-ai-restricted/prediction/tf_opt-cpu.nightly:latest` - `europe-docker.pkg.dev/vertex-ai-restricted/prediction/tf_opt-cpu.nightly:latest` - `asia-docker.pkg.dev/vertex-ai-restricted/prediction/tf_opt-cpu.nightly:latest` |
| nightly | GPU (CUDA 12.x) | Not applicable | Not applicable | - `us-docker.pkg.dev/vertex-ai-restricted/prediction/tf_opt-gpu.nightly:latest` - `europe-docker.pkg.dev/vertex-ai-restricted/prediction/tf_opt-gpu.nightly:latest` - `asia-docker.pkg.dev/vertex-ai-restricted/prediction/tf_opt-gpu.nightly:latest` |
| nightly | Cloud TPU | Not applicable | Not applicable | - `us-docker.pkg.dev/vertex-ai-restricted/prediction/tf_opt-tpu.nightly:latest` - `europe-docker.pkg.dev/vertex-ai-restricted/prediction/tf_opt-tpu.nightly:latest` - `asia-docker.pkg.dev/vertex-ai-restricted/prediction/tf_opt-tpu.nightly:latest` |
| 2.17 | CPU only | Jul 11, 2024 | Jul 11, 2025 | - `us-docker.pkg.dev/vertex-ai-restricted/prediction/tf_opt-cpu.2-17:latest` - `europe-docker.pkg.dev/vertex-ai-restricted/prediction/tf_opt-cpu.2-17:latest` - `asia-docker.pkg.dev/vertex-ai-restricted/prediction/tf_opt-cpu.2-17:latest` |
| 2.17 | GPU (CUDA 12.x) | Jul 11, 2024 | Jul 11, 2025 | - `us-docker.pkg.dev/vertex-ai-restricted/prediction/tf_opt-gpu.2-17:latest` - `europe-docker.pkg.dev/vertex-ai-restricted/prediction/tf_opt-gpu.2-17:latest` - `asia-docker.pkg.dev/vertex-ai-restricted/prediction/tf_opt-gpu.2-17:latest` |
| 2.17 | Cloud TPU | Jul 11, 2024 | Jul 11, 2025 | - `us-docker.pkg.dev/vertex-ai-restricted/prediction/tf_opt-tpu.2-17:latest` - `europe-docker.pkg.dev/vertex-ai-restricted/prediction/tf_opt-tpu.2-17:latest` - `asia-docker.pkg.dev/vertex-ai-restricted/prediction/tf_opt-tpu.2-17:latest` |
| 2.16 | CPU only | Apr 26, 2024 | Apr 26, 2025 |   |
| 2.16 | GPU (CUDA 12.x) | Apr 26, 2024 | Apr 26, 2025 |   |
| 2.16 | Cloud TPU | Apr 26, 2024 | Apr 26, 2025 |   |
| 2.15 | CPU only | Aug 15, 2024 | Aug 15, 2025 |   |
| 2.15 | GPU (CUDA 12.x) | Aug 15, 2024 | Aug 15, 2025 |   |
| 2.15 | Cloud TPU | Aug 15, 2024 | Aug 15, 2025 |   |
| 2.14 | CPU only | Aug 15, 2024 | Aug 15, 2025 |   |
| 2.14 | GPU (CUDA 12.x) | Aug 15, 2024 | Aug 15, 2025 |   |
| 2.13 | CPU only | Aug 15, 2024 | Aug 15, 2025 |   |
| 2.13 | GPU (CUDA 11.x) | Aug 15, 2024 | Aug 15, 2025 |   |
| 2.12 | CPU only | May 15, 2024 | May 15, 2025 |   |
| 2.12 | GPU (CUDA 11.x) | May 15, 2024 | May 15, 2025 |   |
| 2.11 | CPU only | Nov 15, 2023 | Nov 15, 2024 |   |
| 2.11 | GPU (CUDA 11.x) | Nov 15, 2023 | Nov 15, 2024 |   |
| 2.10 | CPU only | Nov 15, 2023 | Nov 15, 2024 |   |
| 2.10 | GPU (CUDA 11.x) | Nov 15, 2023 | Nov 15, 2024 |   |
| 2.9 | CPU only | Nov 15, 2023 | Nov 15, 2024 |   |
| 2.9 | GPU (CUDA 11.x) | Nov 15, 2023 | Nov 15, 2024 |   |
| 2.8 | CPU only | Nov 15, 2023 | Nov 15, 2024 |   |
| 2.8 | GPU (CUDA 11.x) | Nov 15, 2023 | Nov 15, 2024 |   |

<br />

### PyTorch

#### 可用的 PyTorch 容器映像檔（按一下展開）

| ML 架構版本 | 支援的加速器（以及 CUDA 版本，如適用） | 修補與支援結束日期 | 可用性結束日期 | 支援的映像檔 |
|---|---|---|---|---|
| 2.4 (Python 3.9) | CPU only | July 14, 2026 | Jan 14, 2027 | - `us-docker.pkg.dev/vertex-ai/prediction/pytorch-cpu.2-4:latest` - `europe-docker.pkg.dev/vertex-ai/prediction/pytorch-cpu.2-4:latest` - `asia-docker.pkg.dev/vertex-ai/prediction/pytorch-cpu.2-4:latest` |
| 2.4 (Python 3.9) | GPU (CUDA 12.x) | July 14, 2026 | Jan 14, 2027 | - `us-docker.pkg.dev/vertex-ai/prediction/pytorch-gpu.2-4:latest` - `europe-docker.pkg.dev/vertex-ai/prediction/pytorch-gpu.2-4:latest` - `asia-docker.pkg.dev/vertex-ai/prediction/pytorch-gpu.2-4:latest` |
| 2.4 (Python 3.9) | Cloud TPU | July 14, 2026 | Jan 14, 2027 | - `us-docker.pkg.dev/vertex-ai/prediction/pytorch-tpu.2-4:latest` - `europe-docker.pkg.dev/vertex-ai/prediction/pytorch-tpu.2-4:latest` - `asia-docker.pkg.dev/vertex-ai/prediction/pytorch-tpu.2-4:latest` |
| 2.3 (Python 3.9) | CPU only | Jan 14, 2026 | Jan 14, 2027 | - `us-docker.pkg.dev/vertex-ai/prediction/pytorch-cpu.2-3:latest` - `europe-docker.pkg.dev/vertex-ai/prediction/pytorch-cpu.2-3:latest` - `asia-docker.pkg.dev/vertex-ai/prediction/pytorch-cpu.2-3:latest` |
| 2.3 (Python 3.9) | GPU (CUDA 12.x) | Jan 14, 2026 | Jan 14, 2027 | - `us-docker.pkg.dev/vertex-ai/prediction/pytorch-gpu.2-3:latest` - `europe-docker.pkg.dev/vertex-ai/prediction/pytorch-gpu.2-3:latest` - `asia-docker.pkg.dev/vertex-ai/prediction/pytorch-gpu.2-3:latest` |
| 2.3 (Python 3.9) | Cloud TPU | Jan 14, 2026 | Jan 14, 2027 | - `us-docker.pkg.dev/vertex-ai/prediction/pytorch-tpu.2-3:latest` - `europe-docker.pkg.dev/vertex-ai/prediction/pytorch-tpu.2-3:latest` - `asia-docker.pkg.dev/vertex-ai/prediction/pytorch-tpu.2-3:latest` |
| 2.2 (Python 3.9) | CPU only | Jan 14, 2026 | Jan 14, 2027 | - `us-docker.pkg.dev/vertex-ai/prediction/pytorch-cpu.2-2:latest` - `europe-docker.pkg.dev/vertex-ai/prediction/pytorch-cpu.2-2:latest` - `asia-docker.pkg.dev/vertex-ai/prediction/pytorch-cpu.2-2:latest` |
| 2.2 (Python 3.9) | GPU (CUDA 12.x) | Jan 14, 2026 | Jan 14, 2027 | - `us-docker.pkg.dev/vertex-ai/prediction/pytorch-gpu.2-2:latest` - `europe-docker.pkg.dev/vertex-ai/prediction/pytorch-gpu.2-2:latest` - `asia-docker.pkg.dev/vertex-ai/prediction/pytorch-gpu.2-2:latest` |
| 2.2 (Python 3.9) | Cloud TPU | Jan 14, 2026 | Jan 14, 2027 | - `us-docker.pkg.dev/vertex-ai/prediction/pytorch-tpu.2-2:latest` - `europe-docker.pkg.dev/vertex-ai/prediction/pytorch-tpu.2-2:latest` - `asia-docker.pkg.dev/vertex-ai/prediction/pytorch-tpu.2-2:latest` |
| 2.1 (Python 3.9) | CPU only | Dec 01, 2024 | Dec 01, 2025 |   |
| 2.1 (Python 3.9) | GPU (CUDA 12.x) | Dec 01, 2024 | Dec 01, 2025 |   |
| 2.1 (Python 3.9) | Cloud TPU | Dec 01, 2024 | Dec 01, 2025 |   |
| 2.0 (Python 3.9) | CPU only | Jul 27, 2024 | Jul 27, 2025 |   |
| 2.0 (Python 3.9) | GPU (CUDA 11.x) | Jul 27, 2024 | Jul 27, 2025 |   |
| 1.13 (Python 3.8) | CPU only | May 15, 2024 | May 15, 2025 |   |
| 1.13 (Python 3.8) | GPU (CUDA 11.x) | May 15, 2024 | May 15, 2025 |   |
| 1.12 | CPU only | May 15, 2024 | May 15, 2025 |   |
| 1.12 | GPU (CUDA 11.x) | May 15, 2024 | May 15, 2025 |   |
| 1.11 | CPU only | May 15, 2024 | May 15, 2025 |   |
| 1.11 | GPU (CUDA 11.x) | May 15, 2024 | May 15, 2025 |   |

### scikit-learn

#### 可用的 scikit-learn 容器映像檔（按一下展開）

| ML 架構版本 | 支援的加速器（以及 CUDA 版本，如適用） | 修補與支援結束日期 | 可用性結束日期 | 支援的映像檔 |
|---|---|---|---|---|
| 1.6 (Python 3.10) | CPU only | Oct 14, 2026 | Oct 14, 2027 | - `us-docker.pkg.dev/vertex-ai/prediction/sklearn-cpu.1-6:latest` - `europe-docker.pkg.dev/vertex-ai/prediction/sklearn-cpu.1-6:latest` - `asia-docker.pkg.dev/vertex-ai/prediction/sklearn-cpu.1-6:latest` |
| 1.5 (Python 3.10) | CPU only | July 14, 2026 | Jan 14, 2027 | - `us-docker.pkg.dev/vertex-ai/prediction/sklearn-cpu.1-5:latest` - `europe-docker.pkg.dev/vertex-ai/prediction/sklearn-cpu.1-5:latest` - `asia-docker.pkg.dev/vertex-ai/prediction/sklearn-cpu.1-5:latest` |
| 1.4 (Python 3.10) | CPU only | Jan 14, 2026 | Jan 14, 2027 | - `us-docker.pkg.dev/vertex-ai/prediction/sklearn-cpu.1-4:latest` - `europe-docker.pkg.dev/vertex-ai/prediction/sklearn-cpu.1-4:latest` - `asia-docker.pkg.dev/vertex-ai/prediction/sklearn-cpu.1-4:latest` |
| 1.3 (Python 3.10) | CPU only | Nov 28, 2024 | Nov 28, 2025 |   |
| 1.2 (Python 3.10) | CPU only | June 30, 2024 | June 30, 2025 |   |
| 1.0 | CPU only | Nov 15, 2023 | Nov 15, 2024 |   |
| 0.24 | CPU only | Nov 15, 2023 | Nov 15, 2024 |   |
| 0.23 | CPU only | Nov 15, 2023 | Nov 15, 2024 |   |
| 0.22 | CPU only | Nov 15, 2023 | Nov 15, 2024 |   |
| 0.20 | CPU only | Nov 15, 2023 | Nov 15, 2024 |   |

### XGBoost

#### 可用的 XGBoost 容器映像檔（按一下展開）

| ML 架構版本 | 支援的加速器（以及 CUDA 版本，如適用） | 修補與支援結束日期 | 可用性結束日期 | 支援的映像檔 |
|---|---|---|---|---|
| 2.1 (Python 3.10) | CPU only | July 14, 2026 | Jan 14, 2027 | - `us-docker.pkg.dev/vertex-ai/prediction/xgboost-cpu.2-1:latest` - `europe-docker.pkg.dev/vertex-ai/prediction/xgboost-cpu.2-1:latest` - `asia-docker.pkg.dev/vertex-ai/prediction/xgboost-cpu.2-1:latest` |
| 2.0 (Python 3.10) | CPU only | Jan 14, 2026 | Jan 14, 2027 | - `us-docker.pkg.dev/vertex-ai/prediction/xgboost-cpu.2-0:latest` - `europe-docker.pkg.dev/vertex-ai/prediction/xgboost-cpu.2-0:latest` - `asia-docker.pkg.dev/vertex-ai/prediction/xgboost-cpu.2-0:latest` |
| 1.7 (Python 3.10) | CPU only | June 30, 2024 | Dec 30, 2025 |   |
| 1.6 | CPU only | Nov 15, 2023 | Nov 15, 2024 |   |
| 1.5 | CPU only | Nov 15, 2023 | Nov 15, 2024 |   |
| 1.4 | CPU only | Nov 15, 2023 | Nov 15, 2024 |   |
| 1.3 | CPU only | Nov 15, 2023 | Nov 15, 2024 |   |
| 1.2 | CPU only | Nov 15, 2023 | Nov 15, 2024 |   |
| 1.1 | CPU only | Nov 15, 2023 | Nov 15, 2024 |   |
| 0.90 | CPU only | Nov 15, 2023 | Nov 15, 2024 |   |
| 0.82 | CPU only | Nov 15, 2023 | Nov 15, 2024 |   |

## Gemini Enterprise Agent Platform 上支援的 Ray 版本

[Gemini Enterprise Agent Platform 上的 Ray](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/open-source/ray.md.txt) 容器映像檔可供使用。
支援下列預建容器版本：
Ray 版本 支援的加速器（以及 CUDA 版本，如適用） 修補與支援結束日期 可用性結束日期 支援的映像檔 2.47.1 (Python 3.11) CPU only Jul 28, 2026 Jul 28, 2027
- `us-docker.pkg.dev/vertex-ai/training/ray-cpu.2-47.py311:latest`
- `europe-docker.pkg.dev/vertex-ai/training/ray-cpu.2-47.py311:latest`
- `asia-docker.pkg.dev/vertex-ai/training/ray-cpu.2-47.py311:latest`

#### 內含相依套件

PyPI 套件 Ubuntu 套件 absl-py 2.3.0  
cloud-tpu-client 0.10  
cloudml-hypertune  
python-json-logger 3.3.0  
google-cloud-resource-manager 1.14.2  
setuptools 69.5.1  
kubernetes  
其他 [Deep Learning Containers 相依套件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
g++  
libio-all-perl  
libyaml-0-2  
其他 [Deep Learning Containers 相依套件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) 2.47.1 (Python 3.11) GPU (CUDA 11.x) Jul 28, 2026 Jul 28, 2027
- `us-docker.pkg.dev/vertex-ai/training/ray-gpu.2-47.py311:latest`
- `europe-docker.pkg.dev/vertex-ai/training/ray-gpu.2-47.py311:latest`
- `asia-docker.pkg.dev/vertex-ai/training/ray-gpu.2-47.py311:latest`

#### 內含相依套件

PyPI 套件 Ubuntu 套件 absl-py 2.3.0  
cloud-tpu-client 0.10  
cloudml-hypertune  
python-json-logger 3.3.0  
google-cloud-resource-manager 1.14.2  
setuptools 69.5.1  
kubernetes  
其他 [Deep Learning Containers 相依套件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
g++  
libio-all-perl  
libyaml-0-2  
其他 [Deep Learning Containers 相依套件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) 2.42.0 (Python 3.11) CPU only Mar 1, 2026 Mar 1, 2027
- `us-docker.pkg.dev/vertex-ai/training/ray-cpu.2-42.py311:latest`
- `europe-docker.pkg.dev/vertex-ai/training/ray-cpu.2-42.py311:latest`
- `asia-docker.pkg.dev/vertex-ai/training/ray-cpu.2-42.py311:latest`

#### 內含相依套件

PyPI 套件 Ubuntu 套件 absl-py 2.1.0  
cloud-tpu-client 0.10  
cloudml-hypertune  
python-json-logger 3.2.1  
google-cloud-resource-manager 1.12.4  
setuptools 69.5.1  
kubernetes  
其他 [Deep Learning Containers 相依套件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
g++  
libio-all-perl  
libyaml-0-2  
其他 [Deep Learning Containers 相依套件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) 2.42.0 (Python 3.11) GPU (CUDA 11.x) Mar 1, 2026 Mar 1, 2027
- `us-docker.pkg.dev/vertex-ai/training/ray-gpu.2-42.py311:latest`
- `europe-docker.pkg.dev/vertex-ai/training/ray-gpu.2-42.py311:latest`
- `asia-docker.pkg.dev/vertex-ai/training/ray-gpu.2-42.py311:latest`

#### 內含相依套件

PyPI 套件 Ubuntu 套件 absl-py 2.1.0  
cloud-tpu-client 0.10  
cloudml-hypertune  
python-json-logger 3.2.1  
google-cloud-resource-manager 1.12.4  
setuptools 69.5.1  
kubernetes  
其他 [Deep Learning Containers 相依套件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
g++  
libio-all-perl  
libyaml-0-2  
其他 [Deep Learning Containers 相依套件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) 2.42.0 (Python 3.10) CPU only Mar 1, 2026 Mar 1, 2027
- `us-docker.pkg.dev/vertex-ai/training/ray-cpu.2-42.py310:latest`
- `europe-docker.pkg.dev/vertex-ai/training/ray-cpu.2-42.py310:latest`
- `asia-docker.pkg.dev/vertex-ai/training/ray-cpu.2-42.py310:latest`

#### 內含相依套件

PyPI 套件 Ubuntu 套件 absl-py 2.1.0  
cloud-tpu-client 0.10  
cloudml-hypertune  
python-json-logger 3.2.1  
google-cloud-resource-manager 1.12.4  
setuptools 69.5.1  
kubernetes  
其他 [Deep Learning Containers 相依套件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
g++  
libio-all-perl  
libyaml-0-2  
其他 [Deep Learning Containers 相依套件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) 2.42.0 (Python 3.10) GPU (CUDA 11.x) Mar 1, 2026 Mar 1, 2027
- `us-docker.pkg.dev/vertex-ai/training/ray-gpu.2-42.py310:latest`
- `europe-docker.pkg.dev/vertex-ai/training/ray-gpu.2-42.py310:latest`
- `asia-docker.pkg.dev/vertex-ai/training/ray-gpu.2-42.py310:latest`

#### 內含相依套件

PyPI 套件 Ubuntu 套件 absl-py 2.1.0  
cloud-tpu-client 0.10  
cloudml-hypertune  
python-json-logger 3.2.1  
google-cloud-resource-manager 1.12.4  
setuptools 69.5.1  
kubernetes  
其他 [Deep Learning Containers 相依套件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
g++  
libio-all-perl  
libyaml-0-2  
其他 [Deep Learning Containers 相依套件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) 2.33.0 (Python 3.10) CPU only September 16, 2025 September 16, 2026
- `us-docker.pkg.dev/vertex-ai/training/ray-cpu.2-33.py310:latest`
- `europe-docker.pkg.dev/vertex-ai/training/ray-cpu.2-33.py310:latest`
- `asia-docker.pkg.dev/vertex-ai/training/ray-cpu.2-33.py310:latest`

#### 內含相依套件

PyPI 套件 Ubuntu 套件 absl-py 2.1.0  
cloud-tpu-client 0.10  
cloudml-hypertune  
python-json-logger 2.0.7  
google-cloud-resource-manager 1.12.4  
setuptools 69.5.1  
kubernetes  
其他 [Deep Learning Containers 相依套件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
g++  
libio-all-perl  
libyaml-0-2  
其他 [Deep Learning Containers 相依套件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) 2.33.0 (Python 3.10) GPU (CUDA 11.x) September 16, 2025 September 16, 2026
- `us-docker.pkg.dev/vertex-ai/training/ray-gpu.2-33.py310:latest`
- `europe-docker.pkg.dev/vertex-ai/training/ray-gpu.2-33.py310:latest`
- `asia-docker.pkg.dev/vertex-ai/training/ray-gpu.2-33.py310:latest`

#### 內含相依套件

PyPI 套件 Ubuntu 套件 absl-py 2.1.0  
cloud-tpu-client 0.10  
cloudml-hypertune  
python-json-logger 2.0.7  
google-cloud-resource-manager 1.12.4  
setuptools 69.5.1  
kubernetes  
其他 [Deep Learning Containers 相依套件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
g++  
libio-all-perl  
libyaml-0-2  
其他 [Deep Learning Containers 相依套件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) 2.9.3 (Python 3.10) CPU only May 7, 2025 May 7, 2026
- `us-docker.pkg.dev/vertex-ai/training/ray-cpu.2-9.py310:latest`
- `europe-docker.pkg.dev/vertex-ai/training/ray-cpu.2-9.py310:latest`
- `asia-docker.pkg.dev/vertex-ai/training/ray-cpu.2-9.py310:latest`

#### 內含相依套件

PyPI 套件 Ubuntu 套件 absl-py 2.0.0  
cloud-tpu-client 0.10  
cloudml-hypertune  
python-json-logger 2.0.7  
google-cloud-resource-manager 1.11.0  
其他 [Deep Learning Containers 相依套件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
g++  
libio-all-perl  
libyaml-0-2  
其他 [Deep Learning Containers 相依套件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) 2.9.3 (Python 3.10) GPU (CUDA 11.x) May 7, 2025 May 7, 2026
- `us-docker.pkg.dev/vertex-ai/training/ray-gpu.2-9.py310:latest`
- `europe-docker.pkg.dev/vertex-ai/training/ray-gpu.2-9.py310:latest`
- `asia-docker.pkg.dev/vertex-ai/training/ray-gpu.2-9.py310:latest`

#### 內含相依套件

PyPI 套件 Ubuntu 套件 absl-py 2.0.0  
cloud-tpu-client 0.10  
cloudml-hypertune  
python-json-logger 2.0.7  
google-cloud-resource-manager 1.11.0  
其他 [Deep Learning Containers 相依套件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software) ca-certificates-java  
libatlas-base-dev  
liblapack-dev  
g++  
libio-all-perl  
libyaml-0-2  
其他 [Deep Learning Containers 相依套件](https://docs.cloud.google.com/deep-learning-containers/docs/overview.md.txt#pre-installed_software)

## 管道支援的架構

[Agent Platform Pipelines](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/build-pipeline.md.txt#version-pipeline) 支援下列 ML 架構 SDK
版本：

- [Kubeflow Pipelines (KFP) SDK](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/supported-frameworks.md.txt#supported-kfp-sdk)

- [TensorFlow Extended (TFX) SDK](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/supported-frameworks.md.txt#supported-tfx-sdk)

- [Google Cloud Pipeline Components (GCPC)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/supported-frameworks.md.txt#gcpc_framework)

由於這些架構會定期更新以修補錯誤與弱點，建議您
一律使用最新的修補版本，並在支援結束日期之前使用。
如果版本已超過支援結束日期，將不提供客戶支援。
如需更多資訊，請參閱
[Gemini Enterprise Agent Platform 架構支援政策](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/framework-support-policy.md.txt).

一般而言，使用管道範本時請遵循以下指南：

- 隨時使用 ML 架構的最新修補版本。

- 至少每 12 個月將新增與現有的管道範本升級至 ML 架構的最新次要版本。

- 當 ML 架構的新主要版本推出時，請在 24 個月內將新增與現有的管道範本遷移至新主要版本。

### Kubeflow Pipelines SDK

KFP 是在 Agent Platform Pipelines 中編寫與協調管道最常用的架構。
Agent Platform Pipelines 可以執行使用 KFP 編譯為 [`pipeline_spec`](https://github.com/kubeflow/pipelines/blob/master/api/v2alpha1/pipeline_spec.proto) Intermediate
Representation（IR YAML 格式）v2.0 或更新版本的管道定義。

Agent Platform Pipelines 支援下列版本的
KFP SDK：

| 架構 | 發布日期 | 支援結束日期 |
|---|---|---|
| [KFP SDK 2](https://github.com/kubeflow/pipelines/blob/master/sdk/RELEASE.md) | Jun 20, 2023 | Not applicable |
| [KFP SDK 1.8](https://github.com/kubeflow/pipelines/blob/sdk/release-1.8/sdk/RELEASE.md) | Sep 3, 2021 | Dec 20, 2024 |

最新版 KFP SDK 將在 [end-of-life](https://devguide.python.org/versions/) Python 版本宣布終止支援的當天，停止支援這些版本。唯一的例外是 Python 3.7，將於 2024 年 4 月 23 日停止支援。

### TensorFlow Extended (TFX) SDK

TensorFlow 大約每季會發布一個新的 TensorFlow Extended (TFX)
SDK 次要版本。您仍然可以執行以舊版 SDK 編譯的管道，但只有最新次要版本的 SDK 會收到修補程式。因此，建議您隨時使用最新的次要版本。

| 架構 | 發布日期 | 支援結束日期 |
|---|---|---|
| [TensorFlow Extended SDK 1.15](https://github.com/tensorflow/tfx/releases/tag/v1.15.0) | April 29, 2024 | April 29, 2025 |
| [TensorFlow Extended SDK 1.14](https://github.com/tensorflow/tfx/releases/tag/v1.14.0) | September 6, 2023 | September 6, 2024 |
| [TensorFlow Extended SDK 1.13](https://github.com/tensorflow/tfx/releases/tag/v1.13.0) | May 3, 2023 | May 3, 2024 |
| [TensorFlow Extended SDK 1.12](https://github.com/tensorflow/tfx/releases/tag/v1.12.0) | Dec 19, 2022 | Dec 19, 2023 |
| [TensorFlow Extended SDK 1.11](https://github.com/tensorflow/tfx/releases/tag/v1.11.0) | Nov 23, 2022 | Nov 23, 2023 |
| [TensorFlow Extended SDK 1.10](https://github.com/tensorflow/tfx/releases/tag/v1.10.0) | Oct 4, 2022 | Oct 4, 2023 |
| [TensorFlow Extended SDK 1.9](https://github.com/tensorflow/tfx/releases/tag/v1.9.0) | Jul 15, 2022 | Jul 15, 2023 |
| [TensorFlow Extended SDK 1.8](https://github.com/tensorflow/tfx/releases/tag/v1.8.0) | May 25, 2022 | May 25, 2023 |

### Google Cloud Pipeline Components

Agent Platform Pipelines 會發布並定期修補下列 Python
套件與容器映像檔，以協助建立 [KFP 定義](https://www.kubeflow.org/docs/components/pipelines/v2/introduction/#what-is-a-pipeline)：

| 架構 | 發布日期 | 修補與支援結束日期 | 可用性結束日期 | 支援的映像檔 |
|---|---|---|---|---|
| [Google Cloud Pipeline Components 2](https://github.com/kubeflow/pipelines/blob/master/components/google-cloud/RELEASE.md) | Jun 20, 2023 | Not applicable | Not applicable | `gcr.io/ml-pipeline/google-cloud-pipeline-components:latest` |
| [Google Cloud Pipeline Components 1](https://github.com/kubeflow/pipelines/blob/master/components/google-cloud/RELEASE.md) | Feb 25, 2022 | Dec 20, 2024 | Jun 20, 2025 | `gcr.io/ml-pipeline/google-cloud-pipeline-components:1.0.*` |

最新版 Google Cloud Pipeline Components SDK 將在 [end-of-life](https://devguide.python.org/versions/) Python 版本宣布終止支援的當天，停止支援這些版本。唯一的例外是 Python 3.7，將於 2024 年 4 月 23 日停止支援。

## 後續步驟

- [進一步了解 Gemini Enterprise Agent Platform 共同責任](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/shared-responsibility.md.txt).