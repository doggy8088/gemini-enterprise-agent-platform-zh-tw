---
title: "安裝 Agent Platform SDK for Python"
original_title: "Install the Agent Platform SDK for Python"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/install-sdk-ref"
lastmod: "2026-11-20T00:25:24+00:00"
---

使用 Agent Platform SDK for Python，將您的機器學習 (ML) 工作流程自動化。本頁說明如何安裝 Agent Platform SDK for Python。如需瞭解 Agent Platform SDK 的更多資訊，請參閱下列資源：

- 如要瞭解 Agent Platform SDK for Python，請參閱[Agent Platform SDK for Python 簡介](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/python-sdk/use-python-sdk.md.txt)。
- 如要瞭解如何使用 Agent Platform SDK for Python 訓練模型，請參閱[使用 Gemini Enterprise Agent Platform 與 Python SDK 訓練模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/tabular-bq-prediction)。
- 如要瞭解 Agent Platform SDK for Python 中的類別與方法，請參閱 [Agent Platform SDK 參考資料](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.md.txt)。

安裝 Agent Platform SDK for Python 包含下列步驟：

1. [建立隔離的 Python 環境](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/install-sdk-ref.md.txt#create-isolated-environment)
2. [安裝 Agent Platform SDK 套件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/install-sdk-ref.md.txt#install-python-sdk)
3. [初始化 Agent Platform SDK](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/install-sdk-ref.md.txt#initialize-python-sdk)

## 建立隔離的 Python 環境

Python 最佳實務是為每個專案在隔離的 Python 環境中安裝 Agent Platform SDK。這有助於避免相依性、版本與權限衝突。您可以建立隔離環境，以在殼層中使用命令列，或使用筆記本。

如要在使用命令列時建立隔離環境，請[啟用 `venv` 環境](https://docs.cloud.google.com/python/docs/setup#installing_and_using_virtualenv)。啟用 `venv` 環境後，即可安裝 Agent Platform SDK 並執行 Python 指令碼。如需更多資訊，請參閱
[使用 `venv` 隔離相依性](https://docs.cloud.google.com/python/docs/setup.md.txt#installing_and_using_virtualenv)
與[設定 Python 開發環境](https://docs.cloud.google.com/python/docs/setup.md.txt)。

如要在隔離環境中使用筆記本，您可以建立 Gemini Enterprise Agent Platform Workbench 執行個體。接著，安裝 Agent Platform SDK，並在 Gemini Enterprise Agent Platform Workbench 執行個體上的筆記本中執行 Python 指令碼。如需更多資訊，請參閱
[建立 Agent Platform Workbench 執行個體](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/create.md.txt)。

## 安裝或更新 Agent Platform SDK 套件

如要安裝或更新 Agent Platform SDK，請在虛擬環境中執行下列指令：

```
pip install --upgrade google-cloud-aiplatform
```

## 初始化 Agent Platform SDK

安裝 Agent Platform SDK for Python 後，必須使用您的 Gemini Enterprise Agent Platform 與 Google Cloud 詳細資料初始化 SDK。舉例來說，初始化 SDK 時，您需要指定專案名稱、區域，以及暫存 Cloud Storage 儲存桶等資訊。下列方法是初始化 Agent Platform SDK 的方法範例。

```python
def init_sample(
    project: Optional[str] = None,
    location: Optional[str] = None,
    experiment: Optional[str] = None,
    staging_bucket: Optional[str] = None,
    credentials: Optional[google.auth.credentials.Credentials] = None,
    encryption_spec_key_name: Optional[str] = None,
    service_account: Optional[str] = None,
):

    import vertexai

    vertexai.init(
        project=project,
        location=location,
        experiment=experiment,
        staging_bucket=staging_bucket,
        credentials=credentials,
        encryption_spec_key_name=encryption_spec_key_name,
        service_account=service_account,
    )

```

## 後續步驟

- 進一步瞭解 [Agent Platform SDK](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/python-sdk/use-python-sdk.md.txt)。
