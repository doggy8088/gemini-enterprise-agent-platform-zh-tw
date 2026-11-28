---
title: "使用 Agent Development Kit (ADK) 在 Agent Runtime 上開發與部署代理程式"
original_title: "Develop and deploy agents on Agent Runtime with Agent Development Kit (ADK)"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/quickstart-adk"
lastmod: "2026-11-20T00:25:30+00:00"
---

# 使用 Agent Development Kit (ADK) 在 Agent Runtime 上開發與部署代理程式

Agent Runtime 可讓你託管以 [Agent Development Kit (ADK)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/adk.md.txt) 開發的代理程式。本文件說明如何使用 ADK 建立、部署及測試代理程式。

本快速入門指南將引導你完成以下步驟：

- 設定你的 Google Cloud 專案。
- 安裝 Agent Platform SDK for Python 與 ADK。
- 開發一個貨幣兌換代理程式。
- 將代理程式部署到 Agent Runtime。
- 測試已部署的代理程式。

你也可以使用下列 ADK 的其他快速入門指南：

- [ADK 快速入門指南](https://google.github.io/adk-docs/get-started/quickstart/)：ADK 快速入門指南完全在你的電腦上執行，並假設你使用本機 IDE 與終端機存取。
- [Agent Starter Pack](https://github.com/GoogleCloudPlatform/agent-starter-pack)：一套為 Agent Platform 打造、可直接用於正式環境的生成式 AI 代理程式範本集合。

如需使用 ADK 以外支援架構的快速入門指南，請參閱[在 Agent Runtime 上開發與部署代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/quickstart.md.txt)。

## 事前準備

> [!NOTE]
> **注意：** 如要啟用 API，你需要 `serviceusage.services.enable` 權限。如果你沒有這項權限，請要求管理員授予你 Service Usage Admin（`roles/serviceusage.serviceUsageAdmin`）角色。


如要取得使用 Agent Runtime 所需的權限，

請要求管理員在你的專案上授予你
下列 IAM 角色：

- [Agent Platform User](https://docs.cloud.google.com/iam/docs/roles-permissions/aiplatform.md.txt#aiplatform.user)（`roles/aiplatform.user`）
- [Storage Admin](https://docs.cloud.google.com/iam/docs/roles-permissions/storage.md.txt#storage.admin)（`roles/storage.admin`）


如需授予角色的詳細資訊，請參閱[管理專案、資料夾與機構的存取權](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access.md.txt)。


你也可能透過[自訂
角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles)或其他[預先定義
角色](https://docs.cloud.google.com/iam/docs/roles-overview#predefined)取得所需權限。

## 安裝並初始化 Agent Platform SDK for Python

1. 執行下列指令，安裝 [Agent Platform SDK for Python](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/python-sdk/use-python-sdk.md.txt) 與其他
   所需套件：

   ```bash
   pip install --upgrade --quiet google-cloud-aiplatform[agent_engines,adk]>=1.112
   ```
2. 以使用者身分進行驗證

   ### Local Shell

   執行下列指令：

   ```bash
   gcloud auth application-default login
   ```

   ### Colab

   執行下列程式碼：

   ```python
   from google.colab import auth

   auth.authenticate_user(project_id="PROJECT_ID")
   ```

   ### Cloud Shell

   無須任何操作。
3. 執行下列程式碼，匯入 Agent Platform 並初始化 SDK：

   ### Google Cloud 專案

   ```python
   import vertexai

   client = vertexai.Client(
       project="PROJECT_ID",               # Your project ID.
       location="LOCATION",                # Your cloud region.
   )
   ```

   其中：
   - `PROJECT_ID` 是你[開發](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-an-agent.md.txt)與[部署](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent.md.txt)代理程式所屬的 Google Cloud 專案 ID

   - `LOCATION` 是[支援的區域](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/agent-locations.md.txt)之一。

## 開發代理程式

1. 為你的代理程式開發一個貨幣兌換工具：

   ```python
   def get_exchange_rate(
       currency_from: str = "USD",
       currency_to: str = "EUR",
       currency_date: str = "latest",
   ):
       """Retrieves the exchange rate between two currencies on a specified date."""
       import requests

       response = requests.get(
           f"https://api.frankfurter.app/{currency_date}",
           params={"from": currency_from, "to": currency_to},
       )
       return response.json()
   ```
2. 建立代理程式執行個體：

   ```python
   from google.adk.agents import Agent
   from vertexai import agent_engines

   agent = Agent(
       model="gemini-3.5-flash",
       name='currency_exchange_agent',
       tools=[get_exchange_rate],
   )

   app = agent_engines.AdkApp(agent=agent)
   ```
3. 在本機測試代理程式：

   > [!NOTE]
   > **注意：** 在本機測試 ADK 代理程式會使用記憶體內的工作階段。

   ```python
   async for event in app.async_stream_query(
       user_id="USER_ID",
       message="What is the exchange rate from US dollars to SEK today?",
   ):
       print(event)
   ```

   其中 <var translate="no">USER_ID</var> 是使用者自訂的 ID，字元上限為 128。

## 部署代理程式

在 Agent Platform 中建立 [`reasoningEngine`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.reasoningEngines.md.txt) 資源，即可部署代理程式：

> [!NOTE]
> **注意：** 將 ADK 代理程式部署到 Agent Platform 時，系統會自動產生一個受管理的工作階段資源。你可以在[清理資源一節](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/quickstart-adk.md.txt#clean-up)中，連同代理程式一起刪除這個受管理的工作階段資源。

```python
from vertexai import types

remote_agent = client.agent_engines.create(
    agent=app,
    config={
        "requirements": ["google-cloud-aiplatform[agent_engines,adk]"],
        "staging_bucket": "STAGING_BUCKET",
        "identity_type": types.IdentityType.AGENT_IDENTITY,
    }
)
```

其中 <var translate="no">STAGING_BUCKET</var> 是以 `gs://` 為前綴的 Cloud Storage bucket。

## 使用代理程式

傳送查詢來測試已部署的代理程式：

```python
async for event in remote_agent.async_stream_query(
    user_id="USER_ID",
    message="What is the exchange rate from US dollars to SEK today?",
):
    print(event)
```

## 清理資源


為避免你的 Google Cloud 帳戶因本頁所用資源而產生費用，請按照下列步驟操作。

```python
remote_agent.delete(force=True)
```

## 後續步驟

指南

### [Agent Platform Runtime 設定](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/setup.md.txt)


設定你的環境以使用 Agent Platform Runtime。

指南

### [部署代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent.md.txt)


瞭解依據你的開發需求，在 Agent Platform Runtime 上部署代理程式的五種方式。

指南

### [管理已部署的代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/manage-deployed-agents.md.txt)


瞭解如何管理已部署到 Agent Platform 受管理執行階段的代理程式。

指南

### [使用代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-an-agent.md.txt)


透過 Agent Platform Runtime 使用代理程式。

資源

### [取得支援](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/agent-support.md.txt)


尋找 Google Agent Platform 的資源與支援。
