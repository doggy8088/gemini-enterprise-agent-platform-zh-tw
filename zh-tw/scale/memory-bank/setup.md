---
title: "設定 Memory Bank"
original_title: "Setup"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/setup"
lastmod: "2026-11-20T00:24:58+00:00"
---

若要使用 Agent Platform Memory Bank，您必須先建立並設定 Memory Bank 執行個體。此執行個體管理您的記憶，並可跨各種執行階段與您的代理程式整合。

本文件說明如何設定您的 Google Cloud 專案、安裝必要的程式庫，以及在 Google Cloud 主控台或使用 Agent Platform SDK 建立或設定 Memory Bank 執行個體。

## 開始使用

在開始使用 Memory Bank 之前，您必須先設定您的環境。

### 設定您的 Google Cloud 專案

每個專案都可以透過兩種方式識別：專案編號或專案 ID。`PROJECT_NUMBER` 會在您建立專案時自動建立，而 `PROJECT_ID` 則由您（或建立專案的人）建立。若要設定專案：

<br />

> [!NOTE]
> **注意：** 若要啟用 API，您需要 `serviceusage.services.enable` 權限。如果您沒有此權限，請管理員授予您 Service Usage Admin（`roles/serviceusage.serviceUsageAdmin`）角色。

### 取得必要權限


若要取得使用 Memory Bank 所需的權限，

請管理員在您的專案上授予您下列 IAM 角色：

- 建立或更新 Memory Bank 執行個體：[Agent Platform User](https://docs.cloud.google.com/iam/docs/roles-permissions/aiplatform.md.txt#aiplatform.user)（`roles/aiplatform.user`）
- 讀取、寫入或產生記憶：[Agent Platform Memory Bank User Role](https://docs.cloud.google.com/iam/docs/roles-permissions/aiplatform.md.txt#aiplatform.memoryUser)（`roles/aiplatform.memoryUser`）


如需授予角色的更多資訊，請參閱[管理專案、資料夾與組織的存取權](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access.md.txt)。


您或許也可以透過[自訂角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles)或其他[預先定義的角色](https://docs.cloud.google.com/iam/docs/roles-overview#predefined)取得必要權限。

如果您是從部署在 Google Kubernetes Engine (GKE) 或 Cloud Run 上的代理程式向 Memory Bank 發出請求，請確保您的服務帳戶具有讀取、寫入或產生記憶所需的權限。[Reasoning Engine Service Agent](https://docs.cloud.google.com/iam/docs/roles-permissions/aiplatform#aiplatform.reasoningEngineServiceAgent) 已具有讀取、寫入與產生記憶所需的權限，因此從 Agent Runtime 發出的傳出請求應該已經有權存取 Memory Bank。

### 安裝程式庫

本節假設您已[設定 Python 開發環境](https://docs.cloud.google.com/python/docs/setup)，或正在使用具有 Python 開發環境的執行階段（例如 Colaboratory）。

安裝 Agent Platform SDK：

```bash
pip install google-cloud-agentplatform>=2.0.1
```

### 驗證

請依照[向 Gemini Enterprise Agent Platform 進行驗證](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/authentication.md.txt)的指示操作。

## 設定 Agent Platform SDK 用戶端

執行下列程式碼以設定 Agent Platform SDK 用戶端：

### Agent Platform SDK

```python
import agentplatform

client = agentplatform.Client(
  project="PROJECT_ID",
  location="LOCATION",
)
```

其中

- `PROJECT_ID` 是您[開發](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-an-agent.md.txt)與[部署](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent.md.txt)代理程式所使用的 Google Cloud [專案 ID](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/setup.md.txt#project)，
- `LOCATION` 是 Memory Bank 的其中一個[支援區域](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/agent-locations)。

### 多區域與全球端點

Memory Bank 支援多區域與全球端點：

- 對於全球執行個體，請將您的位置設為 `global`。
- 對於多區域執行個體，請將您的位置設為 `us` 或 `eu`。

若要將多區域執行個體與區域 ADK 執行階段配對，請參閱[搭配區域執行階段使用多區域 Memory Bank](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/use-with-adk#multi-regional-memory-bank)。

> [!NOTE]
> **注意：** 如果您的 Memory Bank 或 Sessions 執行個體設定為使用 `global` 端點（`location="global"`），您就無法使用 CMEK，因為 Cloud Key Management Service (Cloud KMS) 要求加密金鑰必須位於地理資料落地邊界內。沒有已部署執行階段的獨立父項執行個體，可以在區域或多區域位置使用 CMEK（`us` 搭配 `us` 金鑰，或 `eu` 搭配 `europe` 金鑰）；而在 Agent Runtime 上部署了代理程式的執行個體，則僅在單一區域位置支援 CMEK。如需更多資訊，請參閱 [Memory Bank 的 CMEK](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank.md.txt#cmek) 與 [Memory Bank 的 VPC Service Controls](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank.md.txt#vpc-sc)。

## 建立或更新 Memory Bank 執行個體

若要開始使用 Memory Bank，您首先需要一個 Memory Bank 執行個體。如果您還沒有執行個體，可以在 Google Cloud 主控台或使用 Agent Platform SDK，以預設設定建立一個。

> [!TIP]
> **提示：** 請務必設定顯示名稱，以便在專案中區分各個資源執行個體。

### Console

獨立的 Memory Bank 執行個體會出現在 Google Cloud 主控台的 **Memory Bank** 頁面上（已部署的代理程式則出現在 **Deployments** 頁面上）。

1. 在 Google Cloud 主控台中，前往 Agent Platform 的 **Memory Bank** 頁面。


   [前往 Memory Bank](https://console.cloud.google.com/agent-platform/memory-bank)

   <br />

2. 點按 **Create memory bank**。

3. 輸入 **Display name**，選取 **Region**，並可視需要輸入 **Description**。

4. 選取加密選項（Google 擁有且代管的加密金鑰，或 Cloud Key Management Service 金鑰）。執行個體建立後，您就無法變更區域或加密設定。

5. 點按 **Create**。Agent Platform 會以預設記憶設定建立您的 Memory Bank 執行個體，並開啟 **Configuration** 分頁。

6. 選用：點按動作列中的 **Link to an agent**，在 **Use with ADK**（適用於 Agent Development Kit (ADK)）與 **Retrieve** 分頁上，查看已預先填入您的專案、區域與 Memory Bank ID 的安裝指令與 Python 程式碼。

若要編輯基本資訊、編輯標籤，或從 **Memory Bank** 清單中刪除既有的獨立執行個體，請點按該執行個體的 **more actions** 選單 ()，並選取 **Edit basic info**、**Edit labels** 或 **Delete**。

### Agent Platform SDK

```python
# Create the resource
memory_bank = client.memory_banks.create(
    config={
        "display_name": "My Memory Bank",
    }
)

# Optionally, print out the Memory Bank resource name. You need the
# resource name to interact with your Memory Bank instance later.
print(memory_bank.name)
```

如果您想自訂新的或既有 Memory Bank 執行個體的行為設定，請參閱[設定您的 Memory Bank 執行個體](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/setup#memory-bank-config)。舉例來說，您可以指定 Memory Bank 視為有意義而應保存的資訊。

有了 Memory Bank 執行個體後，您就可以使用該執行個體的名稱來讀取或寫入記憶。例如：

```python
# Generate memories using your Memory Bank instance.
client.memory_banks.memories.generate(
  # `name` should have the format `projects/.../locations/.../reasoningEngines/...`.
  name=memory_bank.name,
  ...
)
```

### 搭配 Agent Runtime 使用

雖然 Memory Bank 可以在任何執行階段中使用，您也可以搭配 Agent Runtime 使用 Memory Bank，從您已部署的代理程式讀取與寫入記憶。

若要在 Agent Runtime 上部署具有內建 Memory Bank 的代理程式，請先[為 Agent Runtime 設定您的環境](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/setup)。接著，[準備您的代理程式以便部署](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-an-agent)至具有記憶整合的 Agent Runtime。您已部署的代理程式應視需要呼叫讀取與寫入記憶。

> [!IMPORTANT]
> **重要：** 如果您使用內建 Memory Bank，刪除 Agent Runtime 執行個體也會一併刪除您的記憶。

### AdkApp

如果您使用 [Agent Platform ADK 範本](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/adk)，代理程式在部署至 Agent Runtime 時，根據預設會使用 `VertexAiMemoryBankService`。這表示 ADK Memory 工具會從 Memory Bank 讀取記憶。

```python
from google.adk.agents import Agent
from agentplatform.frameworks import AdkApp

# Develop an agent using the ADK template.
agent = Agent(...)

adk_app = AdkApp(
      agent=adk_agent,
      ...
)

# Deploy the agent to Agent Runtime.
runtime = client.runtimes.create(
      agent=adk_app,
      config={
            "staging_bucket": "STAGING_BUCKET",
            "requirements": ["google-cloud-agentplatform[runtimes,adk]"],
            # Optional.
            **context_spec
      }
)

# Update an existing Agent Runtime to add or modify the Runtime.
runtime = client.runtimes.update(
      name=runtime.api_resource.name,
      agent=adk_app,
      config={
            "staging_bucket": "STAGING_BUCKET",
            "requirements": ["google-cloud-agentplatform[runtimes,adk]"],
            # Optional.
            **context_spec
      }
)
```

請替換下列項目：

- <var translate="no">STAGING_BUCKET</var>：用於暫存 Agent Runtime 的 Cloud Storage 值區。

若要試用搭配 ADK 的 Memory Bank，請參閱[使用 ADK 的快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/adk-quickstart)。若要選擇記憶工具、回呼與執行階段，請參閱[搭配 ADK 使用 Memory Bank](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/use-with-adk)。

### 自訂代理程式

您可以搭配部署在 Agent Runtime 上的[自訂代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-an-agent)使用 Memory Bank。在這種情況下，您的代理程式應協調編排對 Memory Bank 的呼叫，以觸發[記憶產生](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/generate-memories)與[記憶擷取](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/fetch-memories.md.txt#scope-based)呼叫。

部署至 Agent Runtime 的應用程式可以讀取環境變數 `GOOGLE_CLOUD_PROJECT`、`GOOGLE_CLOUD_LOCATION`、`GOOGLE_CLOUD_AGENT_ENGINE_ID`，從環境推斷 Agent Runtime 名稱：

```python
project = os.environ.get("GOOGLE_CLOUD_PROJECT")
location = os.environ.get("GOOGLE_CLOUD_LOCATION")
agent_engine_id = os.environ.get("GOOGLE_CLOUD_AGENT_ENGINE_ID")

agent_engine_name = f"projects/{project}/locations/{location}/reasoningEngines/{agent_engine_id}"
```

如果您為 Agent Runtime 上的代理程式使用[預設服務代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/setup#default-service-agent)，您的代理程式已經有權讀取與寫入記憶。如果您使用[自訂服務帳戶](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/setup#custom-service-account)，您需要授予您的服務帳戶讀取與寫入記憶的權限。所需權限取決於您的代理程式應能執行的作業。如果您只希望代理程式擷取與產生記憶，[`aiplatform.memories.generate`](https://docs.cloud.google.com/iam/docs/roles-permissions/aiplatform.md.txt#aiplatform.memories.generate) 與 [`aiplatform.memories.retrieve`](https://docs.cloud.google.com/iam/docs/roles-permissions/aiplatform.md.txt#aiplatform.memories.retrieve) 就已足夠。

在 Google Cloud 主控台中，您可以在 **Deployments** 頁面開啟已部署的代理程式，並點按 **Service configuration** \> **Memory bank**，來檢視與編輯其 Memory Bank 設定。

### 在所有其他執行階段中使用

> [!NOTE]
> 若要查看搭配 Cloud Run 使用 Memory Bank 的範例，請在下列其中一個環境中執行「Get started with Agent Platform Sessions and Memory Bank for ADK agents in Cloud Run」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)Open in Colab](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/agents/cloud_run/agents_with_memory/get_started_with_memory_for_adk_in_cloud_run.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)Open in Colab Enterprise](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fagents%2Fcloud_run%2Fagents_with_memory%2Fget_started_with_memory_for_adk_in_cloud_run.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)Open in Agent Platform Workbench](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/generative-ai/main/agents/cloud_run/agents_with_memory/get_started_with_memory_for_adk_in_cloud_run.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)View on GitHub](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/agents/cloud_run/agents_with_memory/get_started_with_memory_for_adk_in_cloud_run.ipynb)

> [!NOTE]
> 若要查看搭配 Google Kubernetes Engine 使用 Memory Bank 的範例，請在下列其中一個環境中執行「Get started with Sessions and Memory Bank for ADK agents in GKE」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)Open in Colab](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/agents/gke/agents_with_memory/get_started_with_memory_for_adk_in_gke.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)Open in Colab Enterprise](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fagents%2Fgke%2Fagents_with_memory%2Fget_started_with_memory_for_adk_in_gke.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)Open in Agent Platform Workbench](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/generative-ai/main/agents/gke/agents_with_memory/get_started_with_memory_for_adk_in_gke.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)View on GitHub](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/agents/gke/agents_with_memory/get_started_with_memory_for_adk_in_gke.ipynb)

如果您想在 Cloud Run 或 Colab 等其他環境中使用 Memory Bank，請建立一個 Memory Bank。如果您未提供[設定](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/setup.md.txt#memory-bank-config)，Memory Bank 會以管理記憶產生與擷取的預設設定建立。

```python
memory_bank = client.memory_banks.create()
```

如果您以前使用過 Memory Bank，建立新的 Memory Bank 執行個體應該只需要幾秒鐘。如果這是您第一次使用 Memory Bank，可能需要較長的時間（1-2 分鐘）。

如果您想設定行為，請提供 [Memory Bank 設定](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/setup#memory-bank-config)：

### Create

```python
memory_bank = client.memory_banks.create(
  managed_semantic_memory_config={
    "generation_config": ...,
    "unstructured_memory_configs": [...],
    "structured_memory_configs": [...],
    "similarity_search_config": ...,
    "ttl_config": ...,
    "disable_memory_revisions": False,
  }
)
```

### Update

如果您想變更您的 [Memory Bank 設定](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/setup#memory-bank-config)，您可以更新您的 Memory Bank 執行個體。

```python
memory_bank = client.runtimes.update(
  # You can access the name using `memory_bank.name` for a MemoryBank object.
  name="MEMORY_BANK_NAME",
  config={
    "context_spec": {
      "memory_bank_config": {
        "generation_config": ...,
        "customization_configs": [...],
        "structured_memory_configs": [...],
        "similarity_search_config": ...,
        "ttl_config": ...,
        "disable_memory_revisions": False,
      }
    }
  }
)
```

請替換下列項目：

- <var translate="no">MEMORY_BANK_NAME</var>：Memory Bank 的名稱。其格式應為 `projects/.../locations/.../reasoningEngines/...`。請參閱 Memory Bank 的[支援區域](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/agent-locations)。

您可以在任何有權讀取與寫入記憶的環境中使用 Memory Bank。舉例來說，若要搭配 Cloud Run 使用 Memory Bank，請授予 [Cloud Run 服務身分](https://docs.cloud.google.com/run/docs/configuring/services/service-identity)讀取與寫入記憶的權限。所需權限取決於您的代理程式應能執行的作業。如果您只希望代理程式擷取與產生記憶，[`aiplatform.memories.generate`](https://docs.cloud.google.com/iam/docs/roles-permissions/aiplatform.md.txt#aiplatform.memories.generate) 與 [`aiplatform.memories.retrieve`](https://docs.cloud.google.com/iam/docs/roles-permissions/aiplatform.md.txt#aiplatform.memories.retrieve) 就已足夠。

## 設定您的 Memory Bank 執行個體

您可以在 Google Cloud 主控台或使用 Agent Platform SDK 設定您的 Memory Bank 執行個體，自訂記憶的產生與管理方式。如果您未提供設定，Memory Bank 會對每個設定選項使用預設設定。

### 在 Google Cloud 主控台中設定

若要在 Google Cloud 主控台中檢視或編輯 Memory Bank 設定（編輯需要 `aiplatform.reasoningEngines.update`）：

1. 開啟您的執行個體設定檢視：
   - **獨立的 Memory Bank 執行個體**：前往 **Memory Bank** 頁面，點按您的執行個體，並開啟 **Configuration** 分頁。
   - **部署在 Agent Runtime 上的代理程式**：前往 **Deployments** 頁面，點按您的代理程式，並點按 **Service configuration** \> **Memory bank**。
2. 在下列任一區段中點按 **Edit** 以更新其設定，然後點按 **Save**：
   - **Details**（獨立執行個體）：編輯顯示名稱與說明。區域、加密與標籤在此面板中為唯讀。
   - **Generation**：開啟或關閉 **Memory extraction**，選擇第一人稱或第三人稱視角，並設定代管或自訂記憶主題（主控台會將範圍層級的覆寫顯示為唯讀）。
   - **Retrieval**：選取相似度搜尋使用的嵌入模型。您只能在 Memory Bank 執行個體中儲存第一則記憶之前變更嵌入模型。
   - **Retention**：設定記憶到期 (TTL) 與記憶修訂記錄的保留方式。
3. 選用：若要在獨立執行個體上新增或編輯結構化記憶設定檔架構，請點按動作列中的 **Schemas**（或 **Generation** 區段中的 **Schemas**）。如需詳細資訊，請參閱[記憶設定檔](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/profiles#schema)。

### 使用 Agent Platform SDK 設定

您可以使用 Agent Platform SDK，為您的執行個體設定下列 Memory Bank 設定：

- [自訂設定 (`unstructured_memory_configs`)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/setup.md.txt#customization-config)：設定如何從來源資料擷取記憶，並將其與既有記憶整合。
- [相似度搜尋設定](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/setup.md.txt#similarity-search-config)：指定 Memory Bank 用於相似度搜尋的嵌入模型。預設為 `text-embedding-005`。
- [產生設定](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/setup.md.txt#generation-config)：設定 Memory Bank 用於記憶產生的 LLM。預設為 `gemini-3.5-flash`。
- [TTL 設定](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/setup.md.txt#ttl-config)：設定如何自動為已建立或已更新的記憶設定 TTL。預設為無 TTL。

下列範例顯示預設的 Memory Bank：

### Dictionary

```python
managed_semantic_memory_config = {
  "generation_config": {
    # `gemini-3.5-flash` will be used to extract and consolidate memories.
    "model": "projects/{PROJECT}/locations/{LOCATION}/publishers/google/models/gemini-3.5-flash"
  },
  "similarity_search_config": {
    # `text-embedding-005` will be used for similarity search, including
    # during consolidation. Consolidation uses similarity search to find
    # candidate memories that may be updated with new information.
    "embedding_model": "projects/{PROJECT}/locations/{LOCATION}/publishers/google/models/text-embedding-005"
  },
  "ttl_config": {
    # Default TTL for memory revisions is 365 days.
    "memory_revision_default_ttl": f"{365 * 24 * 60 * 60}s"
  },
  "unstructured_memory_configs": [
    {
      # Extract user information, preferences, key conversation details,
      # and information that the user explicitly asked to be remembered.
      "memory_topics": [
        {"managed_memory_topic": {"managed_topic_enum": "USER_PERSONAL_INFO"}},
        {"managed_memory_topic": {"managed_topic_enum": "USER_PREFERENCES"}},
        {"managed_memory_topic": {"managed_topic_enum": "KEY_CONVERSATION_DETAILS"}},
        {"managed_memory_topic": {"managed_topic_enum": "EXPLICIT_INSTRUCTIONS"}}
      ],
      "consolidation_config": {
        # Only use the latest memory revision of each candidate memory during
        # consolidation.
        "revisions_per_candidate_count": 1
      },
      # Only use the pre-defined set of examples.
      "generate_memories_examples": [],
      # Generate memories in the first person.
      "enable_third_person_memories": False
    }
  ],
  # Memory revisions will be persisted. This can be overridden on a request-level.
  "disable_memory_revisions": False
}
```

### Class-based

```python
from agentplatform.types import ManagedSemanticMemoryConfig
from agentplatform.types import ManagedSemanticMemoryConfigGenerationConfig as GenerationConfig
from agentplatform.types import ManagedSemanticMemoryConfigSimilaritySearchConfig as SimilaritySearchConfig
from agentplatform.types import ManagedSemanticMemoryConfigTtlConfig as TtlConfig
from agentplatform.types import ManagedTopicEnum
from agentplatform.types import MemoryBankCustomizationConfig as CustomizationConfig
from agentplatform.types import MemoryBankCustomizationConfigConsolidationConfig as ConsolidationConfig
from agentplatform.types import MemoryBankCustomizationConfigMemoryTopic as MemoryTopic
from agentplatform.types import MemoryBankCustomizationConfigMemoryTopicManagedMemoryTopic as ManagedMemoryTopic

managed_semantic_memory_config = ManagedSemanticMemoryConfig(
  generation_config=GenerationConfig(
    # `gemini-3.5-flash` will be used to extract and consolidate memories.
    # Note: The global endpoint will be used for regions that don't have a
    # regional endpoint available.
    model="projects/{PROJECT}/locations/{LOCATION}/publishers/google/models/gemini-3.5-flash"
  ),
  similarity_search_config=SimilaritySearchConfig(
    # `text-embedding-005` will be used for similarity search, including
    # during consolidation. Consolidation uses similarity search to find
    # candidate memories that may be updated with new information.
    embedding_model="projects/{PROJECT}/locations/{LOCATION}/publishers/google/models/text-embedding-005"
  ),
  ttl_config=TtlConfig(
    # Default TTL for memory revisions is 365 days.
    memory_revision_default_ttl=f"{365 * 24 * 60 * 60}s"
  ),
  unstructured_memory_configs=[
    CustomizationConfig(
      # Extract personal information, preferences, key conversation details,
      # and information that the user explicitly asked to be remembered.
      memory_topics=[
        MemoryTopic(
          managed_memory_topic=ManagedMemoryTopic(
            managed_topic_enum=ManagedTopicEnum.USER_PERSONAL_INFO)),
        MemoryTopic(
          managed_memory_topic=ManagedMemoryTopic(
            managed_topic_enum=ManagedTopicEnum.USER_PREFERENCES)),
        MemoryTopic(
          managed_memory_topic=ManagedMemoryTopic(
            managed_topic_enum=ManagedTopicEnum.KEY_CONVERSATION_DETAILS)),
        MemoryTopic(
          managed_memory_topic=ManagedMemoryTopic(
            managed_topic_enum=ManagedTopicEnum.EXPLICIT_INSTRUCTIONS))
      ],
      # Only use the pre-defined set of examples.
      generate_memories_examples=[],
      consolidation_config=ConsolidationConfig(
        # Only use the latest memory revision of each candidate memory during
        # consolidation.
        revisions_per_candidate_count=1
      ),
      # Generate memories in the first person.
      enable_third_person_memories=False,
    )
  ],
  # Memory revisions will be persisted. This can be overridden on a request-level.
  disable_memory_revisions=False
)
```

您可以在建立或更新執行個體時調整 Memory Bank 設定。下列範例示範如何以特定的 Memory Bank 設定建立執行個體。

```python
memory_bank = client.memory_banks.create(
    managed_semantic_memory_config=managed_semantic_memory_config
)
```

### 自然語言記憶自訂設定

若要自訂 Memory Bank 擷取自然語言記憶的方式，請在設定執行個體時設定擷取行為。使用下列選項自訂行為：

- [設定記憶主題](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/setup.md.txt#configure-memory-topics)：定義 Memory Bank 應視為有意義而保存的資訊類型。只有符合這些記憶主題之一的資訊，才會被 Memory Bank 保存。
- [提供少樣本範例](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/setup.md.txt#configure-few-shots)：向 Memory Bank 示範預期的記憶擷取行為。
- [設定記憶視角](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/setup.md.txt#memory-perspective)：設定記憶應以第一人稱（預設）還是第三人稱產生。
- [設定整合](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/setup.md.txt#consolidation-customization)：設定 Memory Bank 在整合每個記憶候選項時，考量多少個記憶修訂版本。
- [套用自訂設定](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/setup.md.txt#apply-customization-config)：使用 `unstructured_memory_configs` 將自訂設定套用至您的執行個體。

您可以將自訂 Memory Bank 擷取行為想成兩個步驟：告知與示範。記憶主題*告知* Memory Bank 要保存哪些資訊。少樣本範例*示範* Memory Bank 哪種資訊應產生特定的記憶，幫助它學習您期望它理解的模式、細微差別與措辭。

您可以視需要為不同的範圍層級設定不同的行為。舉例來說，對工作階段層級記憶有意義的主題，可能對使用者層級記憶（跨多個工作階段）沒有意義。若要為某個記憶子集設定行為，請設定自訂設定的範圍鍵。只有包含這些範圍鍵的 `GenerateMemories` 請求才會使用該設定。您也可以省略 `scope_key` 欄位，設定預設行為（套用至所有範圍鍵集合）。此設定會套用至所有沒有與其他自訂設定的範圍鍵完全相符的請求。

舉例來說，`user_level_config` 只會套用至完全使用範圍鍵 `user_id` 的 `GenerateMemories` 請求（即 `scope={"user_id": "123"}` 且沒有其他鍵）。`default_config` 則會套用至其他請求：

### Dictionary

```python

user_level_config = {
  "scope_keys": ["user_id"],
  "memory_topics": [...],
  "generate_memories_examples": [...]
}

default_config = {
  "memory_topics": [...],
  "generate_memories_examples": [...]
}

managed_semantic_memory_config = {
  "unstructured_memory_configs": [
    user_level_config,
    default_config
  ]
}
```

### Class-based

```python
from agentplatform.types import ManagedSemanticMemoryConfig
from agentplatform.types import MemoryBankCustomizationConfig as CustomizationConfig

user_level_config = CustomizationConfig(
  scope_keys=["user_id"],
  memory_topics=[...],
  generate_memories_examples=[...]
)

default_config = CustomizationConfig(
  memory_topics=[...],
  generate_memories_examples=[...]
)

managed_semantic_memory_config = ManagedSemanticMemoryConfig(
  unstructured_memory_configs=[
    user_level_config,
    default_config,
  ]
)
```

#### 設定記憶主題

「記憶主題」識別 Memory Bank 視為有意義、因此應保存為[產生的記憶](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/generate-memories)的資訊。Memory Bank 支援兩種類型的記憶主題：

- **代管主題**：標籤與指示由 Memory Bank 定義。您只需要提供代管主題的名稱。例如，

  ### Dictionary

  ```python
  memory_topic = {
    "managed_memory_topic": {
      "managed_topic_enum": "USER_PERSONAL_INFO"
    }
  }
  ```

  ### Class-based

  ```python
  from agentplatform.types import ManagedTopicEnum
  from agentplatform.types import MemoryBankCustomizationConfigMemoryTopic as MemoryTopic
  from agentplatform.types import MemoryBankCustomizationConfigMemoryTopicManagedMemoryTopic as ManagedMemoryTopic

  memory_topic = MemoryTopic(
      managed_memory_topic=ManagedMemoryTopic(
          managed_topic_enum=ManagedTopicEnum.USER_PERSONAL_INFO
      )
  )
  ```

  Memory Bank 支援下列代管主題：
  - **使用者資訊** (`USER_PERSONAL_INFO`)：關於使用者的重要資訊，例如姓名、關係、嗜好與重要日期。例如「I work at Google」或「My wedding anniversary is on December 31」。
  - **使用者偏好** (`USER_PREFERENCES`)：明示或暗示的喜好、厭惡、偏好風格或模式。例如「I prefer the middle seat.」
  - **關鍵對話事件與任務結果** (`KEY_CONVERSATION_DETAILS`)：對話中的重要里程碑或結論。例如「I booked plane tickets for a round trip between JFK and SFO. I leave on June 1, 2025 and return on June 7, 2025.」
  - **明確的記住／忘記指示** (`EXPLICIT_INSTRUCTIONS`)：使用者明確要求代理程式記住或忘記的資訊。例如，如果使用者說「Remember that I primarily use Python」，Memory Bank 就會產生類似「I primarily use Python」的記憶。
- **自訂主題**：標籤與指示由您在設定 Memory Bank 執行個體時定義。它們會用於 Memory Bank 擷取步驟的提示詞中。例如，

  ### Dictionary

  ```python
  memory_topic = {
    "custom_memory_topic": {
      "label": "business_feedback",
      "description": """Specific user feedback about their experience at
      the coffee shop. This includes opinions on drinks, food, pastries, ambiance,
      staff friendliness, service speed, cleanliness, and any suggestions for
      improvement."""
      }
  }
  ```

  ### Class-based

  ```python
  from agentplatform.types import MemoryBankCustomizationConfigMemoryTopic as MemoryTopic
  from agentplatform.types import MemoryBankCustomizationConfigMemoryTopicCustomMemoryTopic as CustomMemoryTopic

  memory_topic = MemoryTopic(
    custom_memory_topic=CustomMemoryTopic(
      label="business_feedback",
      description="""Specific user feedback about their experience at
      the coffee shop. This includes opinions on drinks, food, pastries, ambiance,
      staff friendliness, service speed, cleanliness, and any suggestions for
      improvement."""
    )
  )
  ```

  使用自訂主題時，建議同時提供[少樣本範例](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/setup.md.txt#configure-few-shots)，示範應如何從您的對話中擷取記憶。

透過自訂，您可以使用記憶主題的任意組合。舉例來說，您可以使用可用代管記憶主題的子集：

### Dictionary

```python
customization_config = {
  "memory_topics": [
    { "managed_memory_topic": { "managed_topic_enum": "USER_PERSONAL_INFO" } },
    { "managed_memory_topic": { "managed_topic_enum": "USER_PREFERENCES" } }
  ]
}
```

### Class-based

```python
from agentplatform.types import ManagedTopicEnum
from agentplatform.types import MemoryBankCustomizationConfig as CustomizationConfig
from agentplatform.types import MemoryBankCustomizationConfigMemoryTopic as MemoryTopic
from agentplatform.types import MemoryBankCustomizationConfigMemoryTopicManagedMemoryTopic as ManagedMemoryTopic

customization_config = CustomizationConfig(
  memory_topics=[
      MemoryTopic(
          managed_memory_topic=ManagedMemoryTopic(
              managed_topic_enum=ManagedTopicEnum.USER_PERSONAL_INFO)
      ),
      MemoryTopic(
          managed_memory_topic=ManagedMemoryTopic(
              managed_topic_enum=ManagedTopicEnum.USER_PREFERENCES)
      ),
  ]
)
```

您也可以使用代管與自訂主題的組合（或只使用自訂主題）：

### Dictionary

```python
customization_config = {
  "memory_topics": [
    { "managed_memory_topic": { "managed_topic_enum": "USER_PERSONAL_INFO" } },
    {
      "custom_memory_topic": {
        "label": "business_feedback",
        "description": """Specific user feedback about their experience at
the coffee shop. This includes opinions on drinks, food, pastries, ambiance,
staff friendliness, service speed, cleanliness, and any suggestions for
improvement."""
        }
    }
  ]
}
```

### Class-based

```python
from agentplatform.types import ManagedTopicEnum
from agentplatform.types import MemoryBankCustomizationConfig as CustomizationConfig
from agentplatform.types import MemoryBankCustomizationConfigMemoryTopic as MemoryTopic
from agentplatform.types import MemoryBankCustomizationConfigMemoryTopicCustomMemoryTopic as CustomMemoryTopic
from agentplatform.types import MemoryBankCustomizationConfigMemoryTopicManagedMemoryTopic as ManagedMemoryTopic

customization_config = CustomizationConfig(
  memory_topics=[
      MemoryTopic(
          managed_memory_topic=ManagedMemoryTopic(
              managed_topic_enum=ManagedTopicEnum.USER_PERSONAL_INFO)
      ),
      MemoryTopic(
          custom_memory_topic=CustomMemoryTopic(
              label="business_feedback",
              description="""Specific user feedback about their experience at
the coffee shop. This includes opinions on drinks, food, pastries, ambiance,
staff friendliness, service speed, cleanliness, and any suggestions for
improvement."""
          )
    )
  ]
)
```

#### 少樣本範例

少樣本範例讓您能向 Memory Bank 示範預期的記憶擷取行為。舉例來說，您可以提供一段範例輸入對話，以及預期從該對話中擷取出的記憶。

我們建議在使用自訂主題時，永遠搭配少樣本範例，讓 Memory Bank 能學習預期的行為。使用代管主題時，少樣本範例為選用，因為 Memory Bank 已為每個主題定義了範例。若要示範不預期產生記憶的對話，請提供空的 `generated_memories` 清單。

舉例來說，您可以提供少樣本範例，示範如何從顧客訊息中擷取關於您業務的意見回饋：

### Dictionary

```python
example = {
    "conversationSource": {
      "events": [
        {
          "content": {
            "role": "model",
            "parts": [{ "text": "Welcome back to The Daily Grind! We'd love to hear your feedback on your visit." }] }
        },
        {
          "content": {
            "role": "user",
            "parts": [{ "text": "Hey. The drip coffee was a bit lukewarm today, which was a bummer. Also, the music was way too loud, I could barely hear my friend." }] }
        }
      ]
    },
    "generatedMemories": [
      {
        "fact": "The user reported that the drip coffee was lukewarm."
      },
      {
        "fact": "The user felt the music in the shop was too loud."
      }
    ]
}
```

### Class-based

```python
from google.genai.types import Content, Part
from agentplatform.types import MemoryBankCustomizationConfigGenerateMemoriesExample as GenerateMemoriesExample
from agentplatform.types import MemoryBankCustomizationConfigGenerateMemoriesExampleConversationSource as ConversationSource
from agentplatform.types import MemoryBankCustomizationConfigGenerateMemoriesExampleConversationSourceEvent as ConversationSourceEvent
from agentplatform.types import MemoryBankCustomizationConfigGenerateMemoriesExampleGeneratedMemory as ExampleGeneratedMemory

example = GenerateMemoriesExample(
    conversation_source=ConversationSource(
        events=[
            ConversationSourceEvent(
                content=Content(
                    role="model",
                    parts=[Part(text="Welcome back to The Daily Grind! We'd love to hear your feedback on your visit.")]
                )
            ),
            ConversationSourceEvent(
                content=Content(
                    role="user",
                    parts=[Part(text= "Hey. The drip coffee was a bit lukewarm today, which was a bummer. Also, the music was way too loud, I could barely hear my friend.")]
                )
            )
        ]
    ),
    generated_memories=[
        ExampleGeneratedMemory(
            fact="The user reported that the drip coffee was lukewarm."
        ),
        ExampleGeneratedMemory(
            fact="The user felt the music in the shop was too loud."
        )
    ]
)
```

您也可以提供不應產生任何記憶的對話範例，方法是為預期輸出（`generated_memories`）提供空清單：

### Dictionary

```python
example = {
    "conversationSource": {
        "events": [
          {
              "content": {
                  "role": "model",
                  "parts": [{ "text": "Good morning! What can I get for you at The Daily Grind?" }] }
          },
          {
              "content": {
                  "role": "user",
                  "parts": [{ "text": "Thanks for the coffee." }] }
          }
        ]
    },
    "generatedMemories": []
}
```

### Class-based

```python
from google.genai.types import Content, Part
from agentplatform.types import MemoryBankCustomizationConfigGenerateMemoriesExample as GenerateMemoriesExample
from agentplatform.types import MemoryBankCustomizationConfigGenerateMemoriesExampleConversationSource as ConversationSource
from agentplatform.types import MemoryBankCustomizationConfigGenerateMemoriesExampleConversationSourceEvent as ConversationSourceEvent

example = GenerateMemoriesExample(
    conversation_source=ConversationSource(
        events=[
            ConversationSourceEvent(
                content=Content(
                    role="model",
                    parts=[Part(text="Welcome back to The Daily Grind! We'd love to hear your feedback on your visit.")]
                )
            ),
            ConversationSourceEvent(
                content=Content(
                    role="user",
                    parts=[Part(text= "Thanks for the coffee!")]
                )
            )
        ]
    ),
    generated_memories=[]
)
```

#### 記憶視角

根據預設，記憶以第一人稱產生（例如「I use Memory Bank for memory management.」）。您可以使用 `enable_third_person_memories` 參數，設定 Memory Bank 以第三人稱產生（例如「The user uses Memory Bank for memory management.」）。

### Dictionary

```python
customization_config = {
  "enable_third_person_memories": True
}
```

### Class-based

```python
from agentplatform.types import MemoryBankCustomizationConfig as CustomizationConfig

customization_config = CustomizationConfig(
    enable_third_person_memories=True
)
```

> [!NOTE]
> **注意：** 如果您[提供少樣本範例](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/setup.md.txt#configure-few-shots)，請確保其視角與您執行個體設定的視角一致。

#### 整合自訂

在[整合](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/generate-memories.md.txt)期間，Memory Bank 會決定如何將新取得的資訊整合至您既有的記憶集合中。Memory Bank 會評估是要新增 (ADD) 新記憶、以額外脈絡更新 (UPDATE) 既有記憶，還是刪除 (DELETE) 過時的記憶。

為了確保高品質且經佐證的記憶，Memory Bank 可以選擇性地分析記憶的歷史記錄，以區分長期趨勢與一次性的異常值。

根據預設，Memory Bank 只會將新資訊與候選記憶的最新快照（即[「記憶修訂版本」](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/revisions.md.txt)）進行比較。若要增加此分析的深度，請設定 `revisions_per_candidate_count` 參數。此參數定義 Memory Bank 在整合期間，考量每個「候選記憶」（即正在評估是否更新的特定記錄）的多少個先前修訂版本。

### Dictionary

```python
customization_config = {
  "consolidation_config": {
    "revisions_per_candidate_count": 10
  }
}
```

### Class-based

```python
from agentplatform.types import MemoryBankCustomizationConfig as CustomizationConfig
from agentplatform.types import MemoryBankCustomizationConfigConsolidationConfig as ConsolidationConfig

customization_config = CustomizationConfig(
    consolidation_config=ConsolidationConfig(
      revisions_per_candidate_count=10
    )
)
```

提高 `revisions_per_candidate_count`，能將匯入資訊的重複納入考量，從而產生更一致且經佐證的記憶。不過，較高的數量會增加整合過程中的 token 消耗量。

#### 套用自訂設定

若要將自訂設定套用至您的 Memory Bank 執行個體，請將其提供在 `managed_semantic_memory_config` 的 `unstructured_memory_configs` 清單中：

### Dictionary

```python
managed_semantic_memory_config = {
  "unstructured_memory_configs": [customization_config],
  # Include other configurations (similarity search, generation, TTL)...
}
```

### Class-based

```python
from agentplatform.types import ManagedSemanticMemoryConfig

managed_semantic_memory_config = ManagedSemanticMemoryConfig(
  unstructured_memory_configs=[customization_config],
  # Include other configurations (similarity search, generation, TTL)...
)
```

### 相似度搜尋設定

相似度搜尋設定控制您的執行個體用於相似度搜尋的嵌入模型。相似度搜尋用於識別哪些記憶應成為[整合](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/generate-memories.md.txt)的候選項，以及用於[以相似度搜尋為基礎的記憶擷取](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/fetch-memories#similarity-search)。如果未提供此設定，Memory Bank 會使用 `text-embedding-005` 作為預設模型。

如果您預期使用者對話會使用非英文語言，請使用支援多種語言的[模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/get-text-embeddings.md.txt)，例如 `gemini-embedding-2`、`gemini-embedding-001` 或 `text-multilingual-embedding-002`，以提升擷取品質。

> [!NOTE]
> **注意：** 如果您使用 `gemini-embedding-2` 作為嵌入模型，您必須在該模型的資源名稱中使用下列其中一個位置：`global`、`us` 或 `eu`。Memory Bank 不支援對 `gemini-embedding-2` 使用區域位置（例如 `us-central1`）。

### Dictionary

```python
similarity_search_config = {
    "embedding_model": "EMBEDDING_MODEL",
}
```

### Class-based

```python
from agentplatform.types import ManagedSemanticMemoryConfigSimilaritySearchConfig as SimilaritySearchConfig

similarity_search_config = SimilaritySearchConfig(
    embedding_model="EMBEDDING_MODEL"
)
```

請替換下列項目：

- <var translate="no">EMBEDDING_MODEL</var>：用於相似度搜尋的 Google 文字嵌入模型，格式為 `projects/{project}/locations/{location}/publishers/google/models/{model}`。

### 產生設定

產生設定控制用於[產生記憶](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/generate-memories)的 LLM，包括擷取記憶，以及將新記憶與既有記憶整合。

自 2026 年 6 月 29 日起，Memory Bank 使用 `gemini-3.5-flash` 作為預設模型。在該日期之前建立的執行個體使用 `gemini-2.5-flash`。

對於使用預設模型的新 Memory Bank 執行個體：

- 位於 `us` 多區域或 `us-*` 單一區域（例如 us-central1）的 Memory Bank 執行個體，使用多區域 `us` 的 Gemini 3.5 端點。
- 位於 `eu` 多區域或 `eu-*` 單一區域（例如 europe-west2）的 Memory Bank 執行個體，使用多區域 `eu` 的 Gemini 3.5 端點。
- 所有其他 Memory Bank 區域使用全球 Gemini 3.5 端點。

對於在 2026 年 6 月 29 日之前使用預設模型建立的 Memory Bank 執行個體，Memory Bank 會對沒有區域 Gemini 2.5 端點可用的區域，使用 `global` Gemini 端點。

### Dictionary

```python
generation_config = {
  "model": "LLM_MODEL",
}
```

### Class-based

```python
from agentplatform.types import ManagedSemanticMemoryConfigGenerationConfig as GenerationConfig

generation_config = GenerationConfig(
  model="LLM_MODEL"
)
```

請替換下列項目：

- <var translate="no">LLM_MODEL</var>：用於擷取與整合記憶的 Google LLM 模型，格式為 `projects/{project}/locations/{location}/publishers/google/models/{model}`。

### 存留時間 (TTL) 設定

TTL 設定控制 Memory Bank 應如何動態設定記憶的到期時間。到期時間經過後，記憶將無法再供擷取，並會被刪除。

如果未提供此設定，已建立或已更新記憶的到期時間就不會被動態設定，因此除非手動設定到期時間，否則記憶不會到期。

TTL 設定有兩個選項：

- **預設 TTL**：此 TTL 會套用至所有建立或更新記憶的作業，包括 `UpdateMemory`、`CreateMemory` 與 `GenerateMemories`。

  ### Dictionary

  ```python
  ttl_config = {
      "default_ttl": f"TTLs"
  }
  ```

  ### Class-based

  ```python
  from agentplatform.types import ManagedSemanticMemoryConfigTtlConfig as TtlConfig

  ttl_config = TtlConfig(
      default_ttl=f"TTLs"
  )
  ```

  請替換下列項目：
  - <var translate="no">TTL</var>：TTL 的持續時間（以秒為單位）。對於已更新的記憶，新計算的到期時間（現在 + TTL）會覆寫 Memory 先前的到期時間。
- **細緻（依作業）TTL**：TTL 會根據建立或更新該 Memory 的作業來計算。如果某個作業未設定，則該作業不會更新 Memory 的到期時間。

  ### Dictionary

  ```python
  ttl_config = {
      "granular_ttl": {
          "create_ttl": f"CREATE_TTLs",
          "generate_created_ttl": f"GENERATE_CREATED_TTLs",
          "generate_updated_ttl": f"GENERATE_UPDATED_TTLs"
      }
  }
  ```

  ### Class-based

  ```python
  from agentplatform.types import ManagedSemanticMemoryConfigTtlConfig as TtlConfig
  from agentplatform.types import ManagedSemanticMemoryConfigTtlConfigGranularTtlConfig as GranularTtlConfig

  ttl_config = TtlConfig(
      granular_ttl_config=GranularTtlConfig(
          create_ttl=f"CREATE_TTLs",
          generate_created_ttl=f"GENERATE_CREATED_TTLs",
          generate_updated_ttl=f"GENERATE_UPDATED_TTLs",
      )
  )
  ```

  請替換下列項目：
  - <var translate="no">CREATE_TTL</var>：使用 `CreateMemory` 建立的記憶的 TTL 持續時間（以秒為單位）。
  - <var translate="no">GENERATE_CREATED_TTL</var>：使用 `GenerateMemories` 建立的記憶的 TTL 持續時間（以秒為單位）。
  - <var translate="no">GENERATE_UPDATED_TTL</var>：使用 `GenerateMemories` 更新的記憶的 TTL 持續時間（以秒為單位）。新計算的到期時間（現在 + TTL）會覆寫 Memory 先前的到期時間。

## 後續步驟

快速入門

### [Memory Bank API 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/api-quickstart.md.txt)


開始使用 Memory Bank API 來管理長期記憶。

快速入門

### [使用 Agent Development Kit 的快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/adk-quickstart.md.txt)


建構一個能回想使用者偏好的 ADK 代理程式。
