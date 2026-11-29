---
title: "管理 conda 環境"
original_title: "Manage your conda environment"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/manage-environment"
lastmod: "2026-11-20T00:25:09+00:00"
---

# 管理 conda 環境

本頁說明如何在您的 Gemini Enterprise Agent Platform Workbench 執行個體中管理 conda 環境。

## 總覽

如果您已在 Agent Platform Workbench 執行個體中新增 conda 環境，
該環境會以
[核心](https://jupyterlab.readthedocs.io/en/stable/user/documents_kernels.html)
的形式出現在執行個體的 JupyterLab 介面中。

您可能已在執行個體中新增 conda 環境，以使用預設 Agent Platform Workbench 執行個體中沒有的核心。
本頁說明如何修改與刪除該核心。

## 開啟 JupyterLab

1. 在 Google Cloud 控制台中，前往**執行個體**頁面。

   [前往執行個體](https://console.cloud.google.com/agent-platform/workbench/instances?project)
2. 在您的 Agent Platform Workbench 執行個體名稱旁邊，
   按一下**開啟 JupyterLab**。

   您的 Agent Platform Workbench 執行個體會開啟 JupyterLab。

## 修改 conda 核心

Gemini Enterprise Agent Platform Workbench 執行個體隨附預先安裝的架構，例如 PyTorch
與 TensorFlow。如果您需要不同的版本，可以在相關的 conda 環境中使用 pip 修改
程式庫。

例如，如果您想升級 PyTorch：

```
# Check the name of the conda environment for PyTorch
conda env list

# Activate the environment for PyTorch
conda activate pytorch

# Display the PyTorch version
python -c "import torch; print(torch.__version__)"

# Make sure to use pip from the conda environment for PyTorch
# This should be `/opt/conda/envs/pytorch/bin/pip`
which pip

# Upgrade PyTorch
pip install --upgrade torch
```

## 刪除 conda 核心

安裝套件時，有些 conda 套件會在您的環境中新增預設核心。例如，安裝 R 時，conda 可能也會新增
`python3` 核心。這可能會導致您的環境中出現重複的核心。如要避免核心重複，請在建立同名的新核心之前，先刪除預設核心。

```
rm -rf /opt/conda/envs/CONDA_ENVIRONMENT_NAME/share/jupyter/kernels/python3
```

## 疑難排解

如要診斷並解決與管理 Agent Platform Workbench 執行個體中 conda 環境相關的問題，請參閱[疑難排解
Agent Platform Workbench](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/troubleshooting-workbench#instances)。

## 後續步驟

- 進一步瞭解 [conda](https://docs.conda.io/en/latest/)。
