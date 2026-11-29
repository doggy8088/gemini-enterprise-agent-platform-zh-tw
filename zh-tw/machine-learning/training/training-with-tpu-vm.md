---
title: "使用 TPU VM 進行訓練"
original_title: "Training with TPU VM"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/training-with-tpu-vm"
lastmod: "2026-11-20T00:25:16+00:00"
---

Agent Platform 支援使用 TPU VM，搭配各種架構和程式庫進行訓練。設定運算資源時，您可以指定 [TPU v2](https://docs.cloud.google.com/tpu/docs/v2)、[TPU v3](https://docs.cloud.google.com/tpu/docs/v3.md.txt) 或 [TPU v5e](https://docs.cloud.google.com/tpu/docs/v5e.md.txt) VM。TPU v5e 支援 JAX 0.4.6+、TensorFlow 2.15+ 和 PyTorch 2.1+。TPU v6e 支援 Python 3.10+、JAX 0.4.37+ 和 PyTorch 2.1+，並使用 PJRT 做為預設執行階段。

如需設定 TPU VM 以進行無伺服器訓練的詳細資訊，請參閱[設定無伺服器訓練的運算資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/configure-compute#tpu)。

## TensorFlow 訓練

> [!NOTE]
> **注意：** 從 TPU v6e 開始，TensorFlow 不支援在 Agent Platform 上進行訓練。如要在 TPU v6e VM 上直接使用 TensorFlow，請參閱[Cloud TPU 執行階段](https://docs.cloud.google.com/tpu/docs/runtimes.md.txt#training-v5p-v5e)。

### 預先建置容器

請使用支援 TPU 的[預先建置訓練容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/pre-built-containers.md.txt)，並建立[Python 訓練應用程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-python-pre-built-container.md.txt)。

> [!NOTE]
> **注意：** TPU v5e 沒有可用的預先建置容器。

### 自訂容器

請使用[自訂容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-custom-container.md.txt)，其中已安裝專為 TPU VM 特別建置的 `tensorflow` 和 `libtpu` 版本。這些程式庫由 Cloud TPU 服務維護，並列於[支援的 TPU 設定](https://docs.cloud.google.com/tpu/docs/supported-tpu-versions#tensorflow)文件。

> [!NOTE]
> **注意：** Agent Platform 僅支援自訂容器的 TensorFlow 2.11 以上版本，以及預先建置訓練容器的 TensorFlow 2.12 以上版本。

請選取您要使用的 `tensorflow` 版本及其對應的 `libtpu` 程式庫。接著，在建置容器時，將這些程式庫安裝至 Docker 容器映像檔。

例如，如果您要使用 TensorFlow 2.15，請在 Dockerfile 中加入下列指示：

```bash
  # Download and install `tensorflow`.
  RUN pip install https://storage.googleapis.com/cloud-tpu-tpuvm-artifacts/tensorflow/tf-2.15.0/tensorflow-2.15.0-cp310-cp310-manylinux_2_17_x86_64.manylinux2014_x86_64.whl

  # Download and install `libtpu`.
  # You must save `libtpu.so` in the '/lib' directory of the container image.
  RUN curl -L https://storage.googleapis.com/cloud-tpu-tpuvm-artifacts/libtpu/1.9.0/libtpu.so -o /lib/libtpu.so

  # TensorFlow training on TPU v5e requires the PJRT runtime. To enable the PJRT
  # runtime, configure the following environment variables in your Dockerfile.
  # For details, see https://cloud.google.com/tpu/docs/runtimes#tf-pjrt-support.
  # ENV NEXT_PLUGGABLE_DEVICE_USE_C_API=true
  # ENV TF_PLUGGABLE_DEVICE_LIBRARY_PATH=/lib/libtpu.so
```

> [!NOTE]
> **注意：** 這不是完整的 Dockerfile。如果您要使用這些指示，請將其加入[無伺服器訓練容器的 Dockerfile](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-custom-container.md.txt#create_a_dockerfile)。您也可以在[Cloud TPU 設定頁面](https://docs.cloud.google.com/tpu/docs/supported-tpu-configurations#tpu_vm_with_tpu_v4)中找到 TensorFlow 版本對應的 libtpu 版本。

#### TPU Pod

在 `TPU Pod` 上進行 `tensorflow` 訓練時，訓練容器需要額外設定。Agent Platform 維護一個基礎 Docker 映像檔來處理初始設定。

| 映像檔 URI | Python 版本 |
|---|---|
| - `us-docker.pkg.dev/vertex-ai/training/tf-tpu-pod-base-cp38:latest` - `europe-docker.pkg.dev/vertex-ai/training/tf-tpu-pod-base-cp38:latest` - `asia-docker.pkg.dev/vertex-ai/training/tf-tpu-pod-base-cp38:latest` | Python 3.8 |
| - `us-docker.pkg.dev/vertex-ai/training/tf-tpu-pod-base-cp310:latest` - `europe-docker.pkg.dev/vertex-ai/training/tf-tpu-pod-base-cp310:latest` - `asia-docker.pkg.dev/vertex-ai/training/tf-tpu-pod-base-cp310:latest` | Python 3.10 |

<br />

以下是建置自訂容器的步驟：

1. 選擇適合您要使用的 Python 版本的基礎映像檔。TensorFlow 2.12 以下版本的 TPU TensorFlow wheel 支援 Python 3.8。TensorFlow 2.13 以上版本支援 Python 3.10 以上版本。如需瞭解特定的 TensorFlow wheel，請參閱[Cloud TPU 設定](https://docs.cloud.google.com/tpu/docs/supported-tpu-configurations#tpu_vm_with_tpu_v4)。
2. 使用訓練程式碼和啟動指令擴充映像檔。

```bash
# Specifies base image and tag
FROM us-docker.pkg.dev/vertex-ai/training/tf-tpu-pod-base-cp310:latest
WORKDIR /root

# Download and install `tensorflow`.
RUN pip install https://storage.googleapis.com/cloud-tpu-tpuvm-artifacts/tensorflow/tf-2.15.0/tensorflow-2.15.0-cp310-cp310-manylinux_2_17_x86_64.manylinux2014_x86_64.whl

# Download and install `libtpu`.
# You must save `libtpu.so` in the '/lib' directory of the container image.
RUN curl -L https://storage.googleapis.com/cloud-tpu-tpuvm-artifacts/libtpu/1.9.0/libtpu.so -o /lib/libtpu.so

# Copies the trainer code to the docker image.
COPY your-path-to/model.py /root/model.py
COPY your-path-to/trainer.py /root/trainer.py

# The base image is setup so that it runs the CMD that you provide.
# You can provide CMD inside the Dockerfile like as follows.
# Use CMD, not ENTRYPOINT, to avoid accidentally overriding the pod base image's ENTRYPOINT.
# Alternatively, you can pass it as an `args` value in ContainerSpec:
# (https://cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/CustomJobSpec#containerspec)
CMD ["python3", "trainer.py"]
```

> [!NOTE]
> 如要查看使用 Pipelines 中的 TPU 訓練自訂 TensorFlow 模型的範例，請在下列其中一個環境中執行「Pipelines: TPU model train, upload, and deploy using google-cloud-pipeline-components」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)在 Colab 中開啟](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/pipelines/google_cloud_pipeline_components_TPU_model_train_upload_deploy.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)在 Colab Enterprise 中開啟](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fpipelines%2Fgoogle_cloud_pipeline_components_TPU_model_train_upload_deploy.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)在 Agent Platform Workbench 中開啟](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/vertex-ai-samples/main/notebooks/official/pipelines/google_cloud_pipeline_components_TPU_model_train_upload_deploy.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/pipelines/google_cloud_pipeline_components_TPU_model_train_upload_deploy.ipynb)

## PyTorch 訓練

使用 TPU 進行訓練時，PyTorch 可以使用預先建置容器或自訂容器。

### 預先建置容器

請使用支援 TPU 的[預先建置訓練容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/pre-built-containers.md.txt)，並建立[Python 訓練應用程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-python-pre-built-container.md.txt)。

### 自訂容器

請使用[自訂容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-custom-container.md.txt)，其中已安裝 `PyTorch` 程式庫。

例如，您的 Dockerfile 可能如下所示：

```bash
FROM python:3.10

# v5e, v6e specific requirement - enable PJRT runtime
ENV PJRT_DEVICE=TPU

# install pytorch and torch_xla
RUN pip3 install torch~=2.1.0 torchvision torch_xla[tpu]~=2.1.0
 -f https://storage.googleapis.com/libtpu-releases/index.html

# Add your artifacts here
COPY trainer.py .

# Run the trainer code
CMD ["python3", "trainer.py"]
```

#### TPU Pod

訓練會在 TPU Pod 的所有主機上執行（請參閱[在 TPU Pod 切片上執行 PyTorch 程式碼](https://docs.cloud.google.com/tpu/docs/pytorch-pods.md.txt)）。

Agent Platform 會等待所有主機的回應，以決定工作是否完成。

## JAX 訓練

如要在 Agent Platform 上執行 JAX 訓練，您需要提供包含 JAX 環境的容器映像檔。

### 預先建置容器

JAX 沒有預先建置容器。

### 自訂容器

請使用[自訂容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-custom-container.md.txt)，其中已安裝 `JAX` 程式庫。

例如，您的 Dockerfile 可能如下所示：

```bash
# Install JAX.
RUN pip install 'jax[tpu]>=0.4.6' -f https://storage.googleapis.com/jax-releases/libtpu_releases.html

# Add your artifacts here
COPY trainer.py trainer.py

# Set an entrypoint.
ENTRYPOINT ["python3", "trainer.py"]
```

#### TPU Pod

訓練會在 TPU Pod 的所有主機上執行（請參閱[在 TPU Pod 切片上執行 JAX 程式碼](https://docs.cloud.google.com/tpu/docs/jax-pods.md.txt)）。

Agent Platform 會監看 TPU Pod 的第一個主機，以決定工作是否完成。您可以使用下列程式碼片段，確保所有主機同時結束：

```python
# Your training logic
...

if jax.process_count() > 1:
  # Make sure all hosts stay up until the end of main.
  x = jnp.ones([jax.local_device_count()])
  x = jax.device_get(jax.pmap(lambda x: jax.lax.psum(x, 'i'), 'i')(x))
  assert x[0] == jax.device_count()
```

## 環境變數

下表詳細說明您可以在容器中使用的環境變數：

| 名稱 | 值 |
|---|---|
| TPU_NODE_NAME | my-first-tpu-node |
| TPU_CONFIG | {"project": "tenant-project-xyz", "zone": "us-central1-b", "tpu_node_name": "my-first-tpu-node"} |

## 自訂服務帳戶

自訂服務帳戶可用於 TPU 訓練。如需瞭解如何使用自訂服務帳戶，請參閱[如何使用自訂服務帳戶](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/custom-service-account.md.txt)頁面。

## 訓練的私人 IP（VPC 網路對接）

私人 IP 可用於 TPU 訓練。請參閱[如何為無伺服器訓練使用私人 IP](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/using-private-ip.md.txt)頁面。

## VPC Service Controls

已啟用 VPC Service Controls 的專案可以提交 TPU 訓練工作。

## 限制

使用 TPU VM 進行訓練時，適用下列限制：

- [TPU 僅適用於特定 Agent Platform 區域](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt#accelerators)。

## TPU 類型

如需瞭解 TPU 加速器的詳細資訊（例如記憶體上限），請參閱 [TPU 類型](https://docs.cloud.google.com/tpu/docs/types-zones)。
