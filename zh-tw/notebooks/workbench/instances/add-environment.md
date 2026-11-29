---
title: "新增環境"
original_title: "Add environment"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/add-environment"
lastmod: "2026-11-20T00:25:16+00:00"
---

本頁說明如何為您的 Gemini Enterprise Agent Platform Workbench 執行個體新增 conda 環境。

## 總覽

當您為 Agent Platform Workbench 執行個體新增 conda 環境後，該環境會以
[核心](https://jupyterlab.readthedocs.io/en/stable/user/documents_kernels.html)
的形式出現在執行個體的 JupyterLab 介面中。

您可能想為 Agent Platform Workbench 執行個體新增 conda 環境，以使用 Agent Platform Workbench 執行個體中沒有提供的核心。舉例來說，您可以新增適用於 R 和 Apache Beam 的 conda 環境；也可以新增適用於特定舊版可用架構（例如 TensorFlow、PyTorch 或 Python）的 conda 環境。

## 開始之前

如果您尚未建立執行個體，請先
[建立
Agent Platform Workbench 執行個體](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/create-console-quickstart)。

## 開啟 JupyterLab

1. 在 Google Cloud 控制台中，前往「**Instances**」頁面。

   [前往 Instances](https://console.cloud.google.com/agent-platform/workbench/instances?project)
2. 在您的 Agent Platform Workbench 執行個體名稱旁邊，
   按一下「**Open JupyterLab**」。

   您的 Agent Platform Workbench 執行個體隨即開啟 JupyterLab。

## 新增 conda 環境

您可以在執行個體的 JupyterLab 終端機中輸入指令，新增 conda 環境。

1. 在 JupyterLab 中，
   選取「**File \> New \> Terminal**」。

2. 在「**Terminal**」視窗中，輸入以下指令：

   ```
   # Creates a conda environment.
   conda create -n CONDA_ENVIRONMENT_NAME -y
   conda activate CONDA_ENVIRONMENT_NAME

   # Install packages using a pip local to the conda environment.
   conda install pip
   pip install PACKAGE
   pip install ipykernel

   # Adds the conda kernel.
   DL_ANACONDA_ENV_HOME="${DL_ANACONDA_HOME}/envs/CONDA_ENVIRONMENT_NAME"
   python -m ipykernel install --prefix "${DL_ANACONDA_ENV_HOME}" --name CONDA_ENVIRONMENT_NAME --display-name KERNEL_DISPLAY_NAME
   ```

   請替換以下項目：
   - `CONDA_ENVIRONMENT_NAME`：您為環境選擇的名稱
   - `PACKAGE`：您要安裝的套件
   - `KERNEL_DISPLAY_NAME`：該核心在 JupyterLab 介面中圖塊的顯示名稱
3. 在安裝至指定的 conda 環境時，可能會建立預設核心。您可以使用
   以下指令移除預設核心：

   ```
   rm -rf "/opt/micromamba/envs/CONDA_ENVIRONMENT_NAME/share/jupyter/kernels/python3
   ```
4. 若要查看新的核心，請執行下列操作：

   1. 重新整理頁面。

   2. 選取「**File \> New Launcher**」。

   該核心會列在「**Launcher**」視窗的其他核心之中。

根據預設，conda 可能會使用系統 `pip` 資料夾中的 pip 套件
（例如 `/usr/bin/pip`）。執行 `conda install pip` 可確保
設定使用的是環境本機的 pip。

## 安裝範例：R Essentials

以下範例會在名為 `r` 的 conda 環境中安裝 R Essentials。

```
conda create -n r
conda activate r
conda install -c r r-essentials
```

## 安裝範例：pip 套件

以下範例會從 `requirements.txt` 檔案安裝 pip 套件。

```
conda create -n myenv
conda activate myenv
conda install pip
pip install -r requirements.txt
pip install ipykernel
DL_ANACONDA_ENV_HOME="${DL_ANACONDA_HOME}/envs/myenv"
python -m ipykernel install --prefix "${DL_ANACONDA_ENV_HOME}" --name myenv --display-name myenv
```

## 疑難排解

如要診斷並解決與新增 conda 環境相關的問題，
請參閱 [Agent Platform Workbench 疑難排解
](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/troubleshooting-workbench#pip-packages-missing-instances)。

## 後續步驟

- 進一步瞭解 [conda](https://docs.conda.io/en/latest/)。

- 如要修改 conda 環境，請參閱 [管理 conda
  環境](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/manage-environment)。
