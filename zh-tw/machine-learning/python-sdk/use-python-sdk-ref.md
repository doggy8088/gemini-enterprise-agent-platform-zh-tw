---
title: "使用 Agent Platform SDK for Python"
original_title: "Use the Agent Platform SDK for Python"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/python-sdk/use-python-sdk-ref"
lastmod: "2026-11-20T00:25:09+00:00"
---

Agent Platform SDK for Python 可協助您自動化資料擷取、訓練模型，並在 Gemini Enterprise Agent Platform 上取得預測結果。Agent Platform SDK 使用 Python 程式碼存取 Agent Platform API，讓您可以透過程式完成在 Google Cloud 控制台中能執行的大多數操作。

如需了解如何安裝或更新 Agent Platform SDK for Python，請參閱 [Install the
Agent Platform SDK for Python](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/install-sdk)。如需進一步了解，請參閱
[Agent Platform SDK for Python API reference documentation](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest.md.txt)。

## 為何使用 Agent Platform SDK

如果您是經驗豐富的機器學習 (ML) 與人工智慧 (AI) 工程師或資料科學家，希望透過程式自動化工作流程，建議使用 Agent Platform SDK for Python。Agent Platform SDK for Python 與 Gemini Enterprise Agent Platform Python 客戶端程式庫相似，差別在於 Agent Platform SDK 的層級更高、粒度較粗。如需進一步了解，請參閱
[Understand the SDK and client library differences](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/python-sdk/use-python-sdk-ref.md.txt#sdk-vs-client-library)。

<br />

## 使用 Agent Platform SDK for Python 撰寫程式碼

使用 Agent Platform SDK for Python 的步驟如下：

1. 在虛擬環境中執行下列指令，安裝 `google-cloud-aiplatform` 套件，該套件同時包含 Agent Platform SDK for Python 與 Gemini Enterprise Agent Platform Python 客戶端程式庫：

   ```python
   pip install --upgrade google-cloud-aiplatform
   ```
2. 使用下列程式碼匯入 `google.cloud.aiplatform` 命名空間：

   ```python
   from google.cloud import aiplatform
   ```

   > [!WARNING]
   > **Preview:** 如要使用 Agent Platform SDK for Python 中仍處於 [preview](https://cloud.google.com/products/#product-launch-stages) 階段的功能，請匯入 `vertexai.preview`：
   >
   > ```python
   > import vertexai.preview
   > ```

3.

   如果您使用本機殼層，請為您的使用者帳戶建立本機驗證憑證：

   ```bash
   gcloud auth application-default login
   ```

   如果您使用 Cloud Shell，則不需要執行此步驟。


   如果傳回驗證錯誤，且您使用外部身分識別提供者
   (IdP)，請確認您已
   [signed in to the gcloud CLI with your federated identity](https://docs.cloud.google.com/iam/docs/workforce-log-in-gcloud.md.txt)。

### 進一步了解 Agent Platform SDK for Python

請參閱下列文件：

- [Agent Platform SDK class overview](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/python-sdk/python-sdk-class-overview.md.txt)：介紹 Agent Platform SDK 中的主要類別與功能。

- [Python reference for Gemini Enterprise Agent Platform](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest.md.txt)：包含 `google-cloud-aiplatform` 套件中所有命名空間、類別、方法與屬性的參考文件，該套件包含 Agent Platform SDK、Agent Platform SDK 預覽版，以及 Gemini Enterprise Agent Platform 客戶端程式庫。

### 試用程式碼範例與教學課程

筆記本教學課程示範如何將 Agent Platform SDK for Python 用於更大的工作流程。如需進一步了解，請參閱
[Gemini Enterprise Agent Platform notebook tutorials](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/jupyter-notebooks.md.txt)。

Agent Platform SDK for Python GitHub 存放區中的程式碼範例示範如何完成個別工作。如需進一步了解，請參閱
[Agent Platform SDK for Python GitHub repository](https://github.com/googleapis/python-aiplatform/)。

> [!NOTE]
> 如需查看將 Agent Platform SDK 用於更完整工作流程的範例，請在下列其中一個環境中執行「Custom training and online prediction」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)Open in Colab](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/custom/sdk-custom-image-classification-online.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)Open in Colab Enterprise](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fcustom%2Fsdk-custom-image-classification-online.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)Open
> in Agent Platform Workbench](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/vertex-ai-samples/main/notebooks/official/custom/sdk-custom-image-classification-online.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)View on GitHub](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/custom/sdk-custom-image-classification-online.ipynb)

## 了解 Agent Platform SDK 與客戶端程式庫的差異

安裝 Agent Platform SDK for Python 時，也會一併安裝 Gemini Enterprise Agent Platform Python 客戶端程式庫。Agent Platform SDK 與 Gemini Enterprise Agent Platform Python 客戶端程式庫提供相似的功能，但粒度不同。Agent Platform SDK 的抽象層級高於客戶端程式庫，適用於大多數常見的資料科學工作流程。如果您需要較低層級的功能，請使用 Gemini Enterprise Agent Platform Python 客戶端程式庫。

Agent Platform SDK 提供 Python 版本，Gemini Enterprise Agent Platform 客戶端程式庫則提供 Python、Java 與 Node.js 版本。如需了解如何安裝 Java 或 Node.js 客戶端程式庫，請參閱
[Install the Gemini Enterprise Agent Platform client libraries](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries.md.txt)。
如果您偏好的程式語言沒有可用的客戶端程式庫，可以使用 Gemini Enterprise Agent Platform REST API。如需進一步了解，請參閱
[Gemini Enterprise Agent Platform REST reference](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest.md.txt)。

### 同時使用 Gemini Enterprise Agent Platform Python 客戶端程式庫與 SDK

如果您使用 Agent Platform SDK for Python 後發現需要更高的彈性或控制能力，或需要 Agent Platform SDK 未包含的方法，可以在同一個工作流程中使用 Gemini Enterprise Agent Platform Python 客戶端程式庫。Gemini Enterprise Agent Platform Python 客戶端程式庫使用不同的命名空間存取 Agent Platform API。只要在 Python 指令碼中為兩者各加入一個 `import` 陳述式，就可以在同一個 Python 指令碼中同時使用客戶端程式庫與 Agent Platform SDK for Python 的命名空間。

### 匯入 Gemini Enterprise Agent Platform Python 客戶端程式庫命名空間

Gemini Enterprise Agent Platform Python 客戶端程式庫命名空間為
`google.cloud.aiplatform.gapic`。此命名空間會對應至
`google.cloud.aiplatform_v1` 命名空間。這兩個命名空間可以互換使用。如要匯入 Python 客戶端程式庫，請在 Python 指令碼中加入下列其中一個：

```
from google.cloud import aiplatform_v1
```

```
from google.cloud.aiplatform import gapic
```

## 後續步驟

- 了解如何 [choose a training method](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/training-methods.md.txt)。
