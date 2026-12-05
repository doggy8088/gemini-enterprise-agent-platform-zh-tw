---
title: "部署代理程式"
original_title: "Deploy an Agent"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent"
lastmod: "2026-12-04T00:47:13+00:00"
---

在 Agent Runtime 上部署代理程式，可讓它遠端處理請求。本文說明依您的開發工作流程部署代理程式的各種方式：從執行物件、本機原始檔案、Dockerfile、託管於 Artifact Registry 的容器映像檔、公開 Git 存放區，或直接透過已連結的 Git 存放區部署。

若要在 Agent Runtime 上部署代理程式，請在下列方法中選擇：

### Developer Connect


建議用於透過 [Developer Connect](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent.md.txt#developer-connect-deployment) 連結、以 Git 存放區管理的專案。此方法可直接從您的原始程式碼簡化代理程式部署，並原生支援版本控制、團隊協作與 CI/CD 管道。使用此方法之前，請依[設定 Developer Connect Git 存放區連結](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent.md.txt#developer-connect-setup)中的說明，設定您的 Git 存放區連結。


此部署方法僅能搭配 Python 使用。

### 公開 Git 存放區


適用於您可以透過 HTTPS 存取的[公開 Git 存放區](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent.md.txt#git-repository-deployment)中的專案。此方法可讓您直接從存放區 URL 部署，無需設定 Developer Connect 連線或 Git 存放區連結。此方法僅支援公開存放區；若要從私人存放區部署，請使用 [Developer Connect](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent.md.txt#developer-connect-overview)。


此部署方法僅能搭配 Python 使用。

### 原始檔案


非常適合 CI/CD 管道與 Terraform 等基礎架構即程式碼工具等自動化工作流程，能實現完全宣告式與自動化的部署。它直接從本機原始程式碼部署您的代理程式，且不需要 Cloud Storage 值區。


此部署方法僅能搭配 Python 使用。

### Dockerfile


與從原始檔案部署類似。您直接從本機原始程式碼部署代理程式，無需 Cloud Storage 值區。若您需要定義並控制所部署的 API 伺服器，此方法很合適。部署的容器必須遵守[執行階段合約](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/runtime-contract.md.txt)。


此部署方法可搭配任何語言使用。

### 容器映像檔


與從 Dockerfile 部署類似。您部署託管於 Artifact Registry 的容器映像檔。若您需要控制容器映像檔的建置流程並降低部署延遲，請使用此方法。容器映像檔必須遵守[執行階段合約](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/runtime-contract.md.txt)。


此部署方法可搭配任何語言使用。

### Agent Platform SDK


非常適合在 Colab 等環境中進行互動式開發，能部署記憶體中的 `local_agent` 物件。此方法最適合結構不包含複雜、不可序列化元件的代理程式。

若要開始使用，請依下列步驟進行：

1. [完成事前準備](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent.md.txt#prerequisites)
2. 選用：[為部署設定您的代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent.md.txt#configure-agent)
3. [建立 Gemini Enterprise Agent Platform 執行個體](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent.md.txt#create-agent-platform-instance)
4. 選用：[取得代理程式資源 ID](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent.md.txt#resource-identifier)
5. 選用：[列出支援的操作](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent.md.txt#supported-operations)
6. 選用：[授予已部署代理程式權限](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent.md.txt#agent-permissions)

## 事前準備

在部署代理程式之前，請確保您已完成下列工作：

1. [設定您的環境](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/setup.md.txt)
2. [建立代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-an-agent.md.txt)

## 選用：為部署設定您的代理程式

您可以為代理程式進行選用設定。本節的範例使用 Python。

#### 定義套件需求

> [!NOTE]
> **注意：** 對於從原始檔案部署，您不需要使用 `requirements` 參數。改為直接在原始程式碼套件中包含 `requirements.txt` 檔案。當您[建立 Agent Platform 執行個體](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent#create-agent-platform-instance)時，可以在 `requirements_file` 參數中指定此檔案的路徑。


提供代理程式部署所需的套件集合。套件集合可以是要由 pip 安裝的項目清單，或是符合 [Requirements File Format](https://pip.pypa.io/en/stable/reference/requirements-file-format) 的檔案路徑。請使用下列最佳做法：

1. 鎖定您的套件版本，以獲得可重現的建置。常見需要追蹤的套件包括：`google-cloud-aiplatform`、`cloudpickle`、`langchain`、`langchain-core`、`langchain-google-vertexai` 與 `pydantic`。
2. 盡量減少代理程式的相依性數量。這可減少更新相依性與代理程式時發生破壞性變更的次數。


若代理程式沒有任何相依性，您可以將 `requirements` 設為 `None`：

```python
requirements = None
```


若代理程式使用框架專屬範本，您應指定開發代理程式時匯入的 SDK 版本（例如 `1.112.0`）。

### ADK

```python
requirements = [
    "google-cloud-aiplatform[agent_engines,adk]",
    # any other dependencies
]
```

### A2A

> [!WARNING]
>
> **Preview**
>
>
> This feature is
>
> subject to the "Pre-GA Offerings Terms" in the General Service Terms section of the
> [Service Specific
> Terms](https://docs.cloud.google.com/terms/service-terms#1).
>
> Pre-GA features are available "as is" and might have limited support.
>
> For more information, see the
> [launch stage descriptions](https://cloud.google.com/products/#product-launch-stages).

```python
requirements = [
    "google-cloud-aiplatform[agent_engines]",
    "google-adk[a2a]",
    # any other dependencies
]
```

### LangChain

```python
requirements = [
    "google-cloud-aiplatform[agent_engines,langchain]",
    # any other dependencies
]
```

### LangGraph

```python
requirements = [
    "google-cloud-aiplatform[agent_engines,langgraph]",
    # any other dependencies
]
```

### AG2

```python
requirements = [
    "google-cloud-aiplatform[agent_engines,ag2]",
    # any other dependencies
]
```

### LlamaIndex

> [!WARNING]
>
> **Preview**
>
>
> This feature is
>
> subject to the "Pre-GA Offerings Terms" in the General Service Terms section of the
> [Service Specific
> Terms](https://docs.cloud.google.com/terms/service-terms#1).
>
> Pre-GA features are available "as is" and might have limited support.
>
> For more information, see the
> [launch stage descriptions](https://cloud.google.com/products/#product-launch-stages).


下列說明適用於 LlamaIndex Query Pipeline：

```python
requirements = [
    "google-cloud-aiplatform[agent_engines,llama_index]",
    # any other dependencies
]
```


您也可以對套件 `requirements` 進行下列操作：

- 為指定套件設定版本上限或鎖定版本（例如 `google-cloud-aiplatform`）：

  ```python
    requirements = [
        # See https://pypi.org/project/google-cloud-aiplatform for the latest version.
        "google-cloud-aiplatform[agent_engines,adk]==1.112.0",
    ]
    
  ```
- 加入額外套件與限制：

  ```python
    requirements = [
        "google-cloud-aiplatform[agent_engines,adk]==1.112.0",
        "cloudpickle==3.0", # new
    ]
    
  ```
- 指向 GitHub 分支或提取請求上的套件版本：

  ```python
    requirements = [
        "google-cloud-aiplatform[agent_engines,adk] @ git+https://github.com/googleapis/python-aiplatform.git@`BRANCH_NAME`", # new
    ]
    
  ```
- 將需求清單維護在檔案中（例如 `path/to/requirements.txt`）：

  ```python
    requirements = "path/to/requirements.txt"
    
  ```


  其中 `path/to/requirements.txt` 是符合 [Requirements File Format](https://pip.pypa.io/en/stable/reference/requirements-file-format/#example) 的文字檔案。例如：

  ```
    google-cloud-aiplatform[agent_engines,adk]
    cloudpickle==3.0
    
  ```

#### 定義額外套件

> [!NOTE]
> **注意：** `extra_packages` 參數僅在從代理程式物件部署時使用。


您可以包含含有本機所需 Python 原始檔案的本機檔案或目錄。相較於[套件需求](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent.md.txt#package-requirements)，這可讓您使用自行開發、在 PyPI 或 GitHub 上無法取得的私人公用程式。


若代理程式不需要任何額外套件，您可以將 `extra_packages` 設為 `None`：

```python
extra_packages = None
```


您也可以對 `extra_packages` 進行下列操作：

- 包含單一檔案（例如 `agents/agent.py`）：

  ```python
    extra_packages = ["agents/agent.py"]
    
  ```
- 包含整個目錄中的檔案集合（例如 `agents/`）：

  ```python
    extra_packages = ["agents"] # directory that includes agents/agent.py
    
  ```
- 指定 [Python wheel 二進位檔](https://peps.python.org/pep-0427/)（例如 `path/to/python_package.whl`）：

  ```python
    requirements = [
        "google-cloud-aiplatform[agent_engines,adk]",
        "cloudpickle==3.0",
        "path/to/python_package.whl",  # install from the whl file that was uploaded
    ]
    extra_packages = ["path/to/python_package.whl"]  # bundle the whl file for uploading
    
  ```

#### 定義環境變數

若您的代理程式相依於某些環境變數，您可以在 `env_vars=` 引數中指定它們。若代理程式不相依於任何環境變數，您可以將其設為 `None`：

```python
env_vars = None
```

當您將 Secret Manager 中的密鑰參照為環境變數時，代理程式會在容器啟動時（以及在使用服務帳戶部署時進行部署驗證期間），使用其設定的執行階段身分存取所參照的密鑰。請依[管理密鑰存取權](https://docs.cloud.google.com/secret-manager/docs/manage-access-to-secrets)中的說明，將 Secret Manager Secret Accessor 角色（`roles/secretmanager.secretAccessor`）授予特定密鑰上隔離的[代理程式身分](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/agent-identity.md.txt)（`AGENT_IDENTITY`）或代理程式上設定的專屬[自訂服務帳戶](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/setup#custom-service-account)。

由於[代理程式身分](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/agent-identity)主體是在建立代理程式時產生的，因此使用 `AGENT_IDENTITY` 參照密鑰（在 Python SDK 中使用 `env_vars` 設定，會對應到 API 中的 `secret_env`，並搭配 `identity_type` 與 `spec.effective_identity`）需要兩個步驟的工作流程：先建立 `identity_type` 設為 `AGENT_IDENTITY` 的代理程式（不含密鑰環境變數），將 `roles/secretmanager.secretAccessor` 授予特定密鑰上已佈建的主體（在 IAM 政策繫結中，將 `principal://` 加在 `spec.effective_identity` 前面，例如 `--member="principal://EFFECTIVE_IDENTITY"`），然後更新代理程式以附加密鑰環境變數。請限制代理程式上的 `aiplatform.reasoningEngines.update` 權限，因為任何獲准更新代理程式的主體都能以其身分執行程式碼。

> [!WARNING]
> **警告：** 下列環境變數名稱為保留名稱，若設定這些名稱，部署將會失敗：`GOOGLE_CLOUD_PROJECT`、`GOOGLE_CLOUD_QUOTA_PROJECT`、`EXTENSION_APP_FILE`、`PORT`、`K_SERVICE`、`K_REVISION`、`K_CONFIGURATION` 與 `GOOGLE_APPLICATION_CREDENTIALS`。前置字元 `GOOGLE_CLOUD_AGENT_ENGINE` 與 `X_GOOGLE_` 也是保留的，但 `GOOGLE_CLOUD_AGENT_ENGINE_ENABLE_TELEMETRY` 與 `GOOGLE_CLOUD_AGENT_ENGINE_RUN_SYNC_IN_THREADPOOL` 例外，您可以設定這兩者。相同的保留名稱與前置字元也適用於密鑰環境變數。`GOOGLE_CLOUD_LOCATION` 並非保留名稱。根據預設，Agent Runtime 會將其設為部署代理程式的位置，您可以加以覆寫。

若要指定環境變數，有幾種不同的選項可供使用：

### Dictionary

```python
env_vars = {
  "VARIABLE_1": "VALUE_1",
  "VARIABLE_2": "VALUE_2",
}
# These environment variables will become available in Agent Platform
# through `os.environ`, e.g.
#
#   import os
#   os.environ["VARIABLE_1"] # will have the value "VALUE_1"
#
# and
#
#   os.environ["VARIABLE_2"] # will have the value "VALUE_2"
#
```

若要引用 Secret Manager 中的密鑰，並讓它作為環境變數使用（例如 `CLOUD_SQL_CREDENTIALS_SECRET`），請先依[建立密鑰](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/manage-agent-access.md.txt#create-secret)的說明，在[您的專案](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/setup.md.txt#project)中為 `CLOUD_SQL_CREDENTIALS_SECRET` 建立密鑰，再將環境變數指定如下：

```python
env_vars = {
  # ... (other environment variables and their values)
  "CLOUD_SQL_CREDENTIALS_SECRET": {"secret": SECRET_ID, "version": SECRET_VERSION_ID},
}
```

其中

- `SECRET_VERSION_ID` 是密鑰版本的 ID。
- `SECRET_ID` 是密鑰的 ID。

> [!NOTE]
> **注意：** 您只能引用與已部署代理程式位於相同專案中管理的密鑰（及其版本）。

在您的[代理程式程式碼](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-a-custom-agent.md.txt)中，您接著可以像這樣引用密鑰：

```python
secret = os.environ.get("CLOUD_SQL_CREDENTIALS_SECRET")
if secret:
  # Secrets are stored as strings, so use json.loads to parse JSON
  # payloads.
  return json.loads(secret)
```

### List

> [!NOTE]
> **注意：** 此選項不支援 Secret Manager 整合。若您需要指定受管理的密鑰，您需要將環境變數指定為字典。

```python
env_vars = ["VARIABLE_1", "VARIABLE_2"]
# This corresponds to the following code snippet:
#
#   import os
#
#   env_vars = {
#     "VARIABLE_1": os.environ["VARIABLE_1"],
#     "VARIABLE_2": os.environ["VARIABLE_2"],
#   }
```

請依[管理密鑰存取權](https://docs.cloud.google.com/secret-manager/docs/manage-access-to-secrets)中的說明，將 Secret Manager Secret Accessor 角色（`roles/secretmanager.secretAccessor`）授予特定密鑰上您的代理程式的[代理程式身分](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/agent-identity.md.txt)或專屬[自訂服務帳戶](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/setup#custom-service-account)，而非共用的預設服務代理程式。

> [!CAUTION]
> **注意：** 請避免將 `roles/secretmanager.secretAccessor` 授予共用的預設 AI Platform Reasoning Engine Service Agent（`service-PROJECT_NUMBER@gcp-sa-aiplatform-re.iam.gserviceaccount.com`）或 Agent Platform Service Agent（`service-PROJECT_NUMBER@gcp-sa-aiplatform.iam.gserviceaccount.com`）。預設的 AI Platform Reasoning Engine Service Agent 是專案中所有未設定代理程式身分或自訂服務帳戶的代理程式共用的，因此專案中任何有權部署或更新代理程式的主體，都能存取授予它的密鑰（即使未使用 `secret_env`，也可直接從代理程式程式碼呼叫 Secret Manager）。

#### 定義自訂資源控制

> [!WARNING]
>
> **Preview**
>
>
> This feature is
>
> subject to the "Pre-GA Offerings Terms" in the General Service Terms section of the
> [Service Specific
> Terms](https://docs.cloud.google.com/terms/service-terms#1).
>
> Pre-GA features are available "as is" and might have limited support.
>
> For more information, see the
> [launch stage descriptions](https://cloud.google.com/products/#product-launch-stages).

您可以為代理程式指定執行階段資源控制，例如應用程式執行個體的最小與最大數量、每個容器的資源限制，以及每個容器的並行數。如需部署參數的詳細資訊，請參閱 [`ReasoningEngineSpec`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ReasoningEngineSpec.md.txt#DeploymentSpec) REST 參考文件。

- `min_instances`：隨時保持運行的應用程式執行個體最小數量，範圍為 `[0, 75]`。預設值為 1。

  > [!NOTE]
  > **注意：** 本功能處於預覽期間，即使您設定了較高的最小執行個體數量，代理程式閒置時也不會向您收費。此計費行為未來可能變更。

- `max_instances`：為處理增加的流量可啟動的應用程式執行個體最大數量，範圍為 `[1, 1000]`。預設值為 100。若啟用了 VPC-SC 或 PSC-I，可接受的範圍為每個 Agent Platform 資源 `[1, 100]`。

- `resource_limits`：每個容器的資源限制。僅支援 `cpu` 與 `memory` 鍵。預設值為 `{"cpu": "4", "memory": "4Gi"}`。

  - `cpu` 僅支援的值為 `1`、`2`、`4`、`6` 與 `8`。如需詳細資訊，請參閱[設定 CPU 分配](https://docs.cloud.google.com/run/docs/configuring/cpu)。

  - `memory` 僅支援的值為 `1Gi`、`2Gi`、… `32Gi`。

  - 如需不同記憶體值所需的 CPU，請參閱[設定記憶體限制](https://docs.cloud.google.com/run/docs/configuring/memory-limits)。

- `container_concurrency`：每個容器與代理程式伺服器的並行數。建議值為 2 \* `cpu` + 1。預設值為 `9`。

```python
remote_agent = client.runtimes.create(
    agent=local_agent,
    config={
        "min_instances": 1,
        "max_instances": 10,
        "resource_limits": {"cpu": "4", "memory": "8Gi"},
        "container_concurrency": 9,
        # ... other configs
    }
)
```

如需如何最佳化執行階段資源的最佳做法，請參閱[最佳化並擴展 Agent Runtime](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/optimize-and-scale)。

#### 設定 keep-alive 探測

> [!WARNING]
>
> **Preview**
>
>
> This feature is
>
> subject to the "Pre-GA Offerings Terms" in the General Service Terms section of the
> [Service Specific
> Terms](https://docs.cloud.google.com/terms/service-terms#1).
>
> Pre-GA features are available "as is" and might have limited support.
>
> For more information, see the
> [launch stage descriptions](https://cloud.google.com/products/#product-launch-stages).

依預設，閒置的 Agent Runtime 執行個體在 15 分鐘（`900` 秒）沒有有效請求後可以縮減。若您的代理程式會執行背景工作，或在回傳回應後維持溫熱的記憶體內狀態，您可以設定 `keep_alive_probe`（[`KeepAliveProbe`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ReasoningEngineSpec.md.txt#KeepAliveProbe)），輪詢容器上的 HTTP `GET` 端點，並在它回報忙碌時讓閒置執行個體保持運作，最多至最後一個請求完成後 `max_seconds`（`[900, 3600]` 秒，或最多 1 小時）。

> [!NOTE]
> **注意：** 設定 `keep_alive_probe` 會在執行個體運行時持續分配 CPU（停用 CPU 節流）。在執行個體縮減之前，您會依分配的 CPU 與記憶體計費。

### 自訂容器或 Dockerfile

從預先建置的容器映像檔（`image_uri`）或 `Dockerfile`（`image_spec`）部署時，請設定 `http_get`，輪詢由您的容器實作的自訂端點（請參閱執行階段合約中的 [Keep-alive 探測端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/runtime-contract#keep-alive-endpoint)）：

- `http_get.path`：指定 `http_get` 時必填（且對於預先建置容器映像檔部署永遠必填）。必須以 `/` 開頭（例如 `"/is_busy"`）。
- `http_get.port`：選用的容器通訊埠，範圍 `[1, 65535]`。預設為容器通訊埠（`8080`）。不可使用保留通訊埠 `15000`、`15001`、`15006`、`15007`、`15020` 或 `15021`。
- `max_seconds`：選用的最長持續時間，範圍 `[900, 3600]` 秒，在最後一個請求完成後使用探測讓閒置執行個體保持運作。指定 `http_get` 時預設為 `900`。

```python
remote_agent = client.runtimes.create(
    config={
        "source_packages": ["agent.py", "main.py", "requirements.txt", "Dockerfile"],
        "image_spec": {},  # or set "image_uri" when deploying a prebuilt container image
        "keep_alive_probe": {
            "http_get": {
                "path": "/is_busy",
                "port": 8080,
            },
            "max_seconds": 3600,
        },
        # ... other configs
    }
)
```

若您的 `Dockerfile`（`image_spec`）部署在通訊埠 `8080` 上運行 ADK `AdkApp` 伺服器，您也可以傳遞空字典（`"keep_alive_probe": {}`）使用預設的 keep-alive 探測，並將 `max_seconds=3600`。

### 受管理的 ADK 代理程式

從代理程式物件、本機原始檔案、Developer Connect 或公開 Git 存放區部署受管理的 ADK 代理程式（`AdkApp`，其中 `agent_framework` 為 `"google-adk"`）時，請傳遞空字典（`"keep_alive_probe": {}`）以啟用受管理的預設探測：

```python
remote_agent = client.runtimes.create(
    agent=local_agent,
    config={
        "requirements": ["google-cloud-aiplatform[agent_engines,adk]"],
        "keep_alive_probe": {},
        # ... other configs
    }
)
```

傳遞 `"keep_alive_probe": {}` 會啟用預設的 keep-alive 探測，並將 `max_seconds=3600`（1 小時）。在非容器部署中，自訂 `http_get` 或 `max_seconds` 欄位會被以 `400 FAILED_PRECONDITION` 拒絕。

> [!NOTE]
> **注意：** 在受管理的 Python 部署中，僅 `AdkApp`（`agent_framework="google-adk"`）支援預設的 keep-alive 探測，它會在每次查詢、串流查詢或雙向串流請求後回報忙碌最多 1 小時。其他受管理代理程式框架不支援預設的 keep-alive 探測；若要搭配其他框架使用 keep-alive 探測，請使用[自訂容器或 Dockerfile](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent#keep-alive-custom-container) 部署，並實作自訂探測端點。

#### 定義建置選項

您可以為代理程式指定建置選項，例如建置代理程式容器映像檔時要執行的安裝指令碼。這對於安裝系統相依性（例如 `gcloud cli`、`npx`）或其他自訂設定很有用。這些指令碼會以 root 權限執行。

若要使用安裝指令碼，請建立名為 `installation_scripts` 的目錄，並將您的 shell 指令碼放在該目錄內：

```
.
├── ...
└── installation_scripts/
    └── install.sh
```

接著，在 `extra_packages` 中指定 `installation_scripts` 目錄，並在 `build_options` 中指定指令碼路徑：

```bash
extra_packages = [..., "installation_scripts/install.sh"]
build_options = {"installation_scripts": ["installation_scripts/install.sh"]}
```

您可以使用下列其中一個常見的安裝指令碼：

### install_npx.sh

```bash
#!/bin/bash

# Exit immediately if a command exits with a non-zero status.
set -e

echo "--- Installing System-Wide Node.js v20.x ---"

# 1. Install prerequisites
apt-get update
apt-get install -y ca-certificates curl gnupg

# 2. Add the NodeSource repository GPG key
mkdir -p /etc/apt/keyrings
curl -fsSL https://deb.nodesource.com/gpgkey/nodesource-repo.gpg.key | gpg --dearmor -o /etc/apt/keyrings/nodesource.gpg

# 3. Add the NodeSource repository for Node.js v20
NODE_MAJOR=20
echo "deb [signed-by=/etc/apt/keyrings/nodesource.gpg] https://deb.nodesource.com/node_$NODE_MAJOR.x nodistro main" | tee /etc/apt/sources.list.d/nodesource.list

# 4. Update package lists again and install Node.js
apt-get update
apt-get install nodejs -y

echo "--- System-wide Node.js installation complete ---"
echo "Verifying versions:"

# These commands will now work for ANY user because node and npx
# are installed in /usr/bin/ which is in everyone's default PATH.
node -v
npm -v
npx -v
```

### install_uvx.sh

```bash
#!/bin/bash

# Exit immediately if a command exits with a non-zero status.
set -e

echo "Starting setup..."

# Install uv
apt-get update
apt-get install -y curl
curl -LsSf https://astral.sh/uv/install.sh | env UV_INSTALL_DIR="/usr/local/bin" sh

# These commands will now work for ANY user because uv and uvx
# are installed in /usr/local/bin/ which is in everyone's default PATH.
uv --version
uvx --version
```

### install_gcloud_cli.sh

```bash
#!/bin/bash

# Exit immediately if a command exits with a non-zero status.
set -e

apt-get install -y curl gpg
curl https://packages.cloud.google.com/apt/doc/apt-key.gpg | gpg --dearmor -o /usr/share/keyrings/cloud.google.gpg
echo "deb [signed-by=/usr/share/keyrings/cloud.google.gpg] https://packages.cloud.google.com/apt cloud-sdk main" | tee -a /etc/apt/sources.list.d/google-cloud-sdk.list
apt-get update -y && apt-get install google-cloud-cli -y

gcloud --version
```

#### 定義代理程式框架

您可以指定您的代理程式所使用的代理程式框架：

```python
agent_framework = "google-adk"
```


支援的值如下：

- [`google-adk`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-an-adk-agent.md.txt)
- [`langchain`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-a-langchain-agent.md.txt)
- [`langgraph`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-a-langgraph-agent.md.txt)
- [`ag2`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-an-ag2-agent.md.txt)
- [`llama-index`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-a-llamaindex-agent.md.txt)
- [`custom`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-a-custom-agent.md.txt)


若未指定 `agent_framework`，當您[從代理程式物件部署](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent.md.txt#create-agent-platform-instance)時，該值會自動偵測。若您[從原始檔案部署](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent.md.txt#create-agent-platform-instance)，`agent_framework` 預設為 \`custom\`。

#### 定義 Cloud Storage 資料夾

> [!NOTE]
> **注意：** `gcs_dir_name` 參數僅在從代理程式物件部署時使用。


若暫存成品對應 Cloud Storage 值區中現有的[資料夾](https://docs.cloud.google.com/storage/docs/folder-types.md.txt)，它們會被覆寫。如有必要，您可以指定暫存成品的 Cloud Storage 資料夾。若您不介意可能覆寫預設資料夾中的檔案，可以將 `gcs_dir_name` 設為 `None`：

```python
gcs_dir_name = None
```


若要避免覆寫檔案（例如針對開發、預備與正式等不同環境），您可以設定對應的資料夾，並指定要將成品暫存於哪個資料夾下：

```python
gcs_dir_name = "dev" # or "staging" or "prod"
```


若您想要或需要避免衝突，可以產生隨機的 `uuid`：

```python
import uuid
gcs_dir_name = str(uuid.uuid4())
```

#### 定義顯示名稱

您可以為 [`ReasoningEngine`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.reasoningEngines.md.txt) 資源設定顯示名稱：

```python
display_name = "Currency Exchange Rate Agent (Staging)"
```

#### 定義說明

您可以設定 [`ReasoningEngine`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.reasoningEngines.md.txt) 資源的說明：

```python
description = """
An agent that has access to tools for looking up the exchange rate.

If you run into any issues, please contact the dev team.
"""
```

#### 定義標籤

您可以將 [`ReasoningEngine`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.reasoningEngines.md.txt) 資源的標籤設定為鍵值字串對的字典。範例如下：

```python
labels = {"author": "username", "version": "latest"}
```

#### 設定預設代理程式身分

您可以在建立代理程式時，為部署至 Agent Platform 的代理程式佈建唯一身分。此身分與 Agent Platform 的代理程式資源 ID 綁定，且與您用來開發代理程式的框架無關：

```python
identity_type=AGENT_IDENTITY
```

如需詳細資訊，請參閱[建立具有代理程式身分的代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/agent-identity.md.txt#create-agent-identity)。

#### 設定自訂服務帳戶

您可以將自訂服務帳戶設定為已部署代理程式的身分，而不使用[代理程式身分或預設身分](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/setup#identity-and-permissions)。

做法是在建立或更新 Agent Platform 執行個體時，將您自訂服務帳戶的電子郵件指定為 `service_account`，例如：

```python
# Create a new instance
client.runtimes.create(
    agent=local_agent,
    config={
        "service_account": "my-custom-service-account@my-project.iam.gserviceaccount.com",
        # ...
    },
)

# Update an existing instance
resource_name = "projects/{project_id}/locations/{location}/reasoningEngines/{reasoning_engine_id}"
client.runtimes.update(
    name=resource_name,
    agent=local_agent,
    config={
        "service_account": "my-new-custom-service-account@my-project.iam.gserviceaccount.com",
        # ...
    },
)
```

> [!NOTE]
> **注意：** 僅指定服務帳戶電子郵件，不要指定完整資源 URI，例如 `projects/{project_id}/serviceAccounts/{service_account_email}`。

#### 設定 Private Service Connect 介面


若您已設定 [Private Service Connect 介面與私人 DNS 區域](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/private-service-connect-interface.md.txt)，您可以在部署代理程式時指定您的網路附件並建立私人 DNS 對等互連：

```python
remote_agent = client.runtimes.create(
    agent=local_agent,
    config={
        "psc_interface_config": {
            "network_attachment": "NETWORK_ATTACHMENT",
            "dns_peering_configs": [
                {
                    "domain": "DOMAIN_SUFFIX",
                    "target_project": "TARGET_PROJECT",
                    "target_network": "TARGET_NETWORK",
                },
            ],
        },
    },
)
```

其中

- `NETWORK_ATTACHMENT` 是您網路附件的名稱或完整路徑。若網路附件是在與您使用 Agent Platform 不同的專案（例如 Shared VPC 主專案）中建立，您需要傳遞網路附件的完整路徑。
- `DOMAIN_SUFFIX` 是私人 Cloud DNS 區域的 DNS 名稱。
- `TARGET_PROJECT` 是託管 VPC 網路的專案。它可以與網路附件專案不同。
- `TARGET_NETWORK` 是建立 DNS 對等互連的 \`TARGET_PROJECT\` 中的 VPC 網路名稱。


您可以設定多個代理程式使用單一共用網路附件，或使用各自專屬的網路附件。若要使用共用網路附件，請在您建立的每個代理程式的 `psc_interface_config` 中提供相同的網路附件。

#### 設定客戶管理的加密金鑰

您可以使用自訂金鑰加密代理程式的靜態資料。詳情請參閱 Agent Engine [客戶管理的加密金鑰 (CMEK)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/manage-agent-access.md.txt#cmek)。

若要為代理程式設定自訂金鑰 (CMEK)，您需要在建立 Agent Platform 執行個體時，將金鑰資源名稱提供給 `encryption_spec` 參數。

```python
# The fully qualified key name
kms_key_name = "projects/`PROJECT_ID`/locations/`LOCATION`/keyRings/`KEY_RING`/cryptoKeys/`KEY_NAME`"

remote_agent = client.runtimes.create(
    agent=local_agent,
    config={
        "encryption_spec": {"kms_key_name": kms_key_name},
        # ... other parameters
    },
)
```

#### 設定 Developer Connect Git 存放區連結


若要使用 Developer Connect 從 Git 存放區部署，請依 [Developer Connect 文件](https://docs.cloud.google.com/developer-connect/docs/connect-repo.md.txt) 建立連線並連結至特定存放區。連結的資源名稱會在[部署](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent.md.txt#developer-connect-deployment)時作為 `git_repository_link` 使用，格式如下：`projects/PROJECT_ID/locations/LOCATION/connections/CONNECTION_ID/gitRepositoryLinks/REPO_ID`。

## 建立 Agent Platform 執行個體

本節說明如何建立用於部署代理程式的 Agent Platform 執行個體。您可以在下列方法中選擇：

### Developer Connect


若要從 Developer Connect 在 Agent Platform 上部署，請使用 `client.runtimes.create`，在設定字典中提供 `developer_connect_source`、`entrypoint_module` 與 `entrypoint_object`，以及其他[選用設定](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent.md.txt#configure-agent)。此方法可讓您直接從已連結的 Git 存放區部署程式碼。


此部署方法僅能搭配 Python 使用。

```python
remote_agent = client.runtimes.create(
    config={
        "developer_connect_source": {                   # Required.
            "git_repository_link": "projects/PROJECT_ID/locations/LOCATION/connections/CONNECTION_ID/gitRepositoryLinks/REPO_ID",
            "revision": "main",
            "dir": "path/to/dir",
        },
        "entrypoint_module": "agent",                   # Required.
        "entrypoint_object": "root_agent",              # Required.
        "requirements_file": "requirements.txt",        # Optional.
        # Other optional configs:
        # "env_vars": {...},
        # "service_account": "...",
    },
)
```

Developer Connect 部署的參數如下：

- `developer_connect_source` (`dict`)：擷取原始程式碼的設定。詳情請參閱[設定 Developer Connect Git 存放區連結](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent.md.txt#developer-connect-setup)。
  - `git_repository_link` (`str`)：Developer Connect Git 存放區連結資源名稱。
  - `revision` (`str`)：要擷取的修訂版本（分支、標記或 commit SHA）。
  - `dir` (`str`)：存放區內代理程式程式碼的根目錄。
- `entrypoint_module` (`str`)：包含代理程式進入點的 Python 模組名稱，相對於 `developer_connect_source.dir` 中指定的目錄。
- `entrypoint_object` (`str`)：`entrypoint_module` 內代表代理程式應用程式的可呼叫物件名稱（例如 `root_agent`）。
- `requirements_file` (`str`)：選用：相對於原始碼根目錄的 pip 需求檔案路徑。預設為 `requirements.txt`。

部署需要幾分鐘，期間下列步驟會在背景執行：

1. Agent Runtime 服務會從指定的 Git 存放區修訂版本擷取原始程式碼。
2. 服務會從 `requirements_file` 安裝相依性（若有提供）。
3. 服務會使用指定的 `entrypoint_module` 與 `entrypoint_object` 啟動代理程式應用程式。


部署延遲取決於安裝所需套件的總時間。部署完成後，`remote_agent` 對應在 Agent Platform 上運行的 `local_agent` 執行個體，可以被查詢或刪除。


`remote_agent` 物件對應 [`AgentRuntime`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.types.AgentRuntime) 類別，其中包含下列內容：

- [`remote_agent.api_resource`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.types.ReasoningEngine)，包含已部署代理程式的資訊。您也可以呼叫 `remote_agent.operation_schemas()` 回傳 `remote_agent` 支援的操作清單。詳情請參閱[支援的操作](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent.md.txt#supported-operations)。
- [`remote_agent.api_client`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.runtimes.Runtimes)，可進行同步服務互動。
- [`remote_agent.async_api_client`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.runtimes.AsyncRuntimes)，可進行非同步服務互動。

### 公開 Git 存放區


若要從公開 Git 存放區在 Agent Platform 上部署，請使用 `client.runtimes.create`，在設定字典中提供 `git_source`、`entrypoint_module`、`entrypoint_object` 與 `class_methods`，以及其他[選用設定](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent.md.txt#configure-agent)。若要從私人存放區部署，請使用 [Developer Connect](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent.md.txt#developer-connect-deployment)。


此部署方法僅能搭配 Python 使用。

```python
remote_agent = client.runtimes.create(
    config={
        "git_source": {                                 # Required.
            "url": "https://github.com/OWNER/REPO.git", # Required.
            "revision": "main",                         # Required.
            "dir": "path/to/dir",                       # Optional.
        },
        "entrypoint_module": "agent",                   # Required.
        "entrypoint_object": "root_agent",              # Required.
        "class_methods": class_methods,                 # Required.
        "requirements_file": "requirements.txt",        # Optional.
        # Other optional configs:
        # "env_vars": {...},
        # "service_account": "...",
    },
)
```

公開 Git 存放區部署的參數如下：

- `git_source` (`dict`)：從公開 Git 存放區擷取原始程式碼的設定。
  - `url` (`str`)：公開 Git 存放區的 HTTPS URL（例如 `https://github.com/OWNER/REPO.git`）。URL 不可包含憑證，例如 `user:password@`。
  - `revision` (`str`)：要擷取的分支、標記或完整 commit SHA。不支援縮寫的 commit SHA。
  - `dir` (`str`)：選用：相對於存放區根目錄、建置執行的目錄。僅部署此目錄的內容。若未設定，則使用存放區根目錄。路徑不可用 `/` 開頭，也不可包含 `..` 區段。
- `entrypoint_module` (`str`)：包含代理程式進入點的 Python 模組名稱，相對於 `git_source.dir` 中指定的目錄。
- `entrypoint_object` (`str`)：`entrypoint_module` 內代表代理程式應用程式的可呼叫物件名稱（例如 `root_agent`）。
- `class_methods` (`list[dict]`)：定義代理程式公開方法的字典清單。每個字典包含 `name`、`api_mode` 與選用的 `parameters` 欄位。如需自訂代理程式方法的詳細資訊，請參閱[列出支援的操作](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-a-custom-agent.md.txt#supported-operations)。
- `requirements_file` (`str`)：選用：相對於 `git_source.dir`（若未設定 `dir`，則為存放區根目錄）的 pip 需求檔案路徑。預設為 `requirements.txt`。

部署需要幾分鐘，期間下列步驟會在背景執行：

1. Agent Runtime 服務會在指定的修訂版本複製存放區。
2. 服務會從 `requirements_file` 安裝相依性（若檔案存在）。
3. 服務會使用指定的 `entrypoint_module` 與 `entrypoint_object` 啟動代理程式應用程式。


部署延遲取決於安裝所需套件的總時間。部署完成後，`remote_agent` 對應在 Agent Platform 上運行的您的代理程式，可以被查詢或刪除。


`remote_agent` 物件對應 [`AgentRuntime`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.types.AgentRuntime) 類別，其中包含下列內容：

- [`remote_agent.api_resource`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.types.ReasoningEngine)，包含已部署代理程式的資訊。您也可以呼叫 `remote_agent.operation_schemas()` 回傳 `remote_agent` 支援的操作清單。詳情請參閱[支援的操作](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent.md.txt#supported-operations)。
- [`remote_agent.api_client`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.runtimes.Runtimes)，可進行同步服務互動。
- [`remote_agent.async_api_client`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.runtimes.AsyncRuntimes)，可進行非同步服務互動。

### 原始檔案


若要從原始檔案在 Agent Platform 上部署，請使用 `client.runtimes.create`，在設定字典中提供 `source_packages`、`entrypoint_module`、`entrypoint_object` 與 `class_methods`，以及其他[選用設定](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent.md.txt#configure-agent)。使用此方法，您不需要傳遞代理程式物件或 Cloud Storage 值區。


此部署方法僅能搭配 Python 使用。

```python
# Example file structure:
# /agent_directory
#     ├── agent.py
#     ├── requirements.txt

# Example agent_directory/agent.py:
# class MyAgent:
#     def ask(self, question: str) -> str:
#         return f"Answer to {question}"
# root_agent = MyAgent()

remote_agent = client.runtimes.create(
    config={
        "source_packages": source_packages,             # Required.
        "entrypoint_module": entrypoint_module,         # Required.
        "entrypoint_object": entrypoint_object,         # Required.
        "class_methods": class_methods,                 # Required.
        "requirements_file": requirements_file,         # Optional.
        "display_name": display_name,                   # Optional.
        "description": description,                     # Optional.
        "labels": labels,                               # Optional.
        "env_vars": env_vars,                           # Optional.
        "build_options": build_options,                 # Optional.
        "identity_type": identity_type,                 # Optional.
        "service_account": service_account,             # Optional.
        "min_instances": min_instances,                 # Optional.
        "max_instances": max_instances,                 # Optional.
        "resource_limits": resource_limits,             # Optional.
        "container_concurrency": container_concurrency, # Optional
        "encryption_spec": encryption_spec,             # Optional.
        "agent_framework": agent_framework,             # Optional.
    },
)
```

內嵌原始碼部署的參數如下：

- `source_packages` (`list[str]`)：要包含在部署中的本機檔案或目錄路徑清單。`source_packages` 中檔案與目錄的總大小不應超過 8MB。
- `entrypoint_module` (`str`)：包含代理程式進入點的完整 Python 模組名稱（例如 `agent_dir.agent`）。
- `entrypoint_object` (`str`)：`entrypoint_module` 內代表代理程式應用程式的可呼叫物件名稱（例如 `root_agent`）。
- `class_methods` (`list[dict]`)：定義代理程式公開方法的字典清單。每個字典包含 `name`、`api_mode` 與選用的 `parameters` 欄位。如需自訂代理程式方法的詳細資訊，請參閱[列出支援的操作](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-a-custom-agent.md.txt#supported-operations)。

  例如：

  ```python
  class_methods = [
      {
          "name": "method_name",
          "api_mode": "",  # Options: "", "async", "async_stream", "stream", "bidi_stream"
          "parameters": {
              "type": "object",
              "properties": {
                  "param1": {"type": "string", "description": "Description of param1"},
                  "param2": {"type": "integer"}
              },
              "required": ["param1"]
          }
      }
  ]
  ```
- `requirements_file` (`str`)：選用：`source_packages` 中指定路徑內的 pip 需求檔案路徑。預設為封裝原始碼根目錄的 `requirements.txt`。

部署需要幾分鐘，期間下列步驟會在背景執行：

1. Agent Platform SDK 會建立 `source_packages` 中指定路徑的 `tar.gz` 封存。
2. 此封存會經過編碼，直接傳送至 Agent Platform API。
3. Agent Runtime 服務會接收封存、將其解開、從 `requirements_file` 安裝相依性（若有提供），並使用指定的 `entrypoint_module` 與 `entrypoint_object` 啟動代理程式應用程式。


部署延遲取決於安裝所需套件的總時間。部署完成後，`remote_agent` 對應在 Agent Platform 上運行的 `local_agent` 執行個體，可以被查詢或刪除。


`remote_agent` 物件對應 [`AgentRuntime`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.types.AgentRuntime) 類別，其中包含下列內容：

- [`remote_agent.api_resource`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.types.ReasoningEngine)，包含已部署代理程式的資訊。您也可以呼叫 `remote_agent.operation_schemas()` 回傳 `remote_agent` 支援的操作清單。詳情請參閱[支援的操作](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent.md.txt#supported-operations)。
- [`remote_agent.api_client`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.runtimes.Runtimes)，可進行同步服務互動。
- [`remote_agent.async_api_client`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.runtimes.AsyncRuntimes)，可進行非同步服務互動。

### Dockerfile


從 Dockerfile 在 Agent Platform 上部署，方法與從原始檔案部署類似，不同之處在於您在原始檔案中包含 `Dockerfile`，並在設定中指定 `image_spec`，而非 `entrypoint_module`、`entrypoint_object` 與 `requirements_file`。由 Dockerfile 建置的容器必須在通訊埠 `8080` 上於 `0.0.0.0` 監聽 HTTP 請求，並遵守 [runtime contract](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/runtime-contract.md.txt)。


此部署方法可搭配任何語言使用。


首先，在專案目錄的根目錄建立一個 `Dockerfile`，安裝相依性並在 `0.0.0.0:8080` 上啟動您的 HTTP 伺服器：

#### Python

```docker
FROM python:3.13-slim
WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8080

# Start an ADK API server or custom FastAPI server on 0.0.0.0:8080:
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8080"]
```

#### Go

```docker
FROM golang:1.24 AS builder
WORKDIR /app

COPY go.mod go.sum ./
RUN go mod download

COPY . .
RUN CGO_ENABLED=0 GOOS=linux GOARCH=amd64 go build -o /app/server .

FROM gcr.io/distroless/static-debian12
WORKDIR /app
COPY --from=builder /app/server /app/server

EXPOSE 8080

# For an ADK Go agent using the built-in launcher:
# CMD ["/app/server", "web", "-host", "0.0.0.0", "-port", "8080", "agentengine"]
# For a custom Go HTTP server listening on 0.0.0.0:8080:
CMD ["/app/server"]
```

#### TypeScript

```docker
FROM node:22-slim
WORKDIR /app

COPY package*.json ./
RUN npm ci

COPY . .
RUN npm run build

EXPOSE 8080

# For an ADK TypeScript agent (with @google/adk-devtools in package.json):
# CMD ["npx", "adk", "api_server", "/app/agents/my_agent", "--host=0.0.0.0", "--port=8080"]
# For a custom Node.js HTTP server listening on 0.0.0.0:8080:
CMD ["node", "dist/index.js"]
```

#### Java

```docker
FROM maven:3.9-eclipse-temurin-17
WORKDIR /app

COPY pom.xml .
COPY src ./src
RUN mvn package -DskipTests

EXPOSE 8080

# For an ADK Java agent using AdkWebServer (set --server.address=0.0.0.0):
# CMD ["sh", "-c", "mvn exec:java -Dexec.mainClass=com.google.adk.web.AdkWebServer -Dexec.args='--server.address=0.0.0.0 --server.port=${PORT:-8080} --adk.agents.source-dir=.'"]
# For a packaged Java HTTP server JAR listening on 0.0.0.0:8080:
CMD ["java", "-jar", "target/app.jar"]
```


若您的容器實作了 [runtime contract](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/runtime-contract.md.txt) 路由端點（`/api/reasoning_engine` 與 `/api/stream_reasoning_engine`，ADK Go 的 `agentengine` 啟動器也會公開這些端點），請在 [`class_methods`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/runtime-contract.md.txt#class-methods)（或 REST 中的 `spec.classMethods`）中宣告支援的操作，讓您可以透過標準的 `query` 與 `streamQuery` 請求呼叫代理程式。若您的容器運行 ADK API 伺服器（例如 TypeScript 的 `npx adk api_server` 或 Java 的 `AdkWebServer`），請透過[底層 API 代理](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-an-agent.md.txt#use_deployed_agents_through_their_underlying_api)（`/api/run` 與 `/api/run_sse`）呼叫其 `/run` 與 `/run_sse` 端點。


接著，使用 Agent Platform SDK、REST API 或 [Terraform](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-terraform.md.txt#deploy-dockerfile)，從您的本機原始檔案與 `Dockerfile` 部署代理程式：

#### Agent Platform SDK

```python
# Example file structure:
# /current_directory
#     ├── agent.py
#     ├── main.py
#     ├── requirements.txt
#     ├── Dockerfile
#
# For other languages, pass your project's source files and Dockerfile in source_packages:
#   Go:         ["main.go", "go.mod", "go.sum", "Dockerfile"]
#   TypeScript: ["src", "package.json", "package-lock.json", "tsconfig.json", "Dockerfile"]
#   Java:       ["src", "pom.xml", "Dockerfile"]

remote_agent = client.runtimes.create(
    config={
        "source_packages": [
            "agent.py",
            "main.py",
            "requirements.txt",
            "Dockerfile",
        ],
        "image_spec": {},  # tells Agent Runtime to use the Dockerfile
        # Optional: declare class_methods if your container implements /api/reasoning_engine or /api/stream_reasoning_engine
        # "class_methods": class_methods,
        # Other optional configs
        "display_name": "Dockerfile agent",
    }
)
```


部署延遲取決於建置容器映像檔與安裝所需套件的總時間。部署完成後，`remote_agent` 對應在 Agent Platform 上運行的您的代理程式，可以被查詢或刪除。


`remote_agent` 物件對應 [`AgentRuntime`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.types.AgentRuntime) 類別，其中包含下列內容：

- [`remote_agent.api_resource`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.types.ReasoningEngine)，包含已部署代理程式的資訊。您也可以呼叫 `remote_agent.operation_schemas()` 回傳 `remote_agent` 支援的操作清單。詳情請參閱[支援的操作](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent.md.txt#supported-operations)。
- [`remote_agent.api_client`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.runtimes.Runtimes)，可進行同步服務互動。
- [`remote_agent.async_api_client`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.runtimes.AsyncRuntimes)，可進行非同步服務互動。

#### REST


將您的 `Dockerfile` 與應用程式原始檔案封裝在 `.tar.gz` 封存的根層級（最大 8 MB），對封存進行 base64 編碼，並將 `POST` 請求傳送至 [`reasoningEngines.create`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.reasoningEngines/create.md.txt) 方法：

```bash
# Package your Dockerfile and source files at the root of a tar.gz archive
# (replace main.py and requirements.txt with your project's source files):
tar -czf /tmp/source.tar.gz Dockerfile main.py requirements.txt

curl -X POST \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines" \
  -d "{
    \"displayName\": \"Dockerfile agent\",
    \"spec\": {
      \"sourceCodeSpec\": {
        \"inlineSource\": {
          \"sourceArchive\": \"$(base64 < /tmp/source.tar.gz | tr -d '\n')\"
        },
        \"imageSpec\": {}
      }
    }
  }"
```


此請求會回傳一個長時間執行的 [`Operation`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.operations.md.txt)，在容器建置與部署完成後，解析為已部署的 [`ReasoningEngine`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.reasoningEngines.md.txt#ReasoningEngine) 資源。

### 容器映像檔


若要從容器映像檔部署，請先依[自備容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/setup.md.txt#byoc) 的設定說明，建置您的映像檔並推送至 Artifact Registry。若您使用 Agent Platform SDK 建立 Agent Platform 執行個體，請確保安裝的 `google-cloud-aiplatform` 版本符合 `>=1.144`。容器映像檔必須在通訊埠 `8080` 上於 `0.0.0.0` 監聽 HTTP 請求，並遵守 [runtime contract](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/runtime-contract.md.txt)。


此部署方法可搭配任何語言使用。


下列範例顯示用於建置在 `0.0.0.0:8080` 上監聽之容器映像檔的 `Dockerfile`：

#### Python

```docker
FROM python:3.13-slim
WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8080

# Start an ADK API server or custom FastAPI server on 0.0.0.0:8080:
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8080"]
```

#### Go

```docker
FROM golang:1.24 AS builder
WORKDIR /app

COPY go.mod go.sum ./
RUN go mod download

COPY . .
RUN CGO_ENABLED=0 GOOS=linux GOARCH=amd64 go build -o /app/server .

FROM gcr.io/distroless/static-debian12
WORKDIR /app
COPY --from=builder /app/server /app/server

EXPOSE 8080

# For an ADK Go agent using the built-in launcher:
# CMD ["/app/server", "web", "-host", "0.0.0.0", "-port", "8080", "agentengine"]
# For a custom Go HTTP server listening on 0.0.0.0:8080:
CMD ["/app/server"]
```

#### TypeScript

```docker
FROM node:22-slim
WORKDIR /app

COPY package*.json ./
RUN npm ci

COPY . .
RUN npm run build

EXPOSE 8080

# For an ADK TypeScript agent (with @google/adk-devtools in package.json):
# CMD ["npx", "adk", "api_server", "/app/agents/my_agent", "--host=0.0.0.0", "--port=8080"]
# For a custom Node.js HTTP server listening on 0.0.0.0:8080:
CMD ["node", "dist/index.js"]
```

#### Java

```docker
FROM maven:3.9-eclipse-temurin-17
WORKDIR /app

COPY pom.xml .
COPY src ./src
RUN mvn package -DskipTests

EXPOSE 8080

# For an ADK Java agent using AdkWebServer (set --server.address=0.0.0.0):
# CMD ["sh", "-c", "mvn exec:java -Dexec.mainClass=com.google.adk.web.AdkWebServer -Dexec.args='--server.address=0.0.0.0 --server.port=${PORT:-8080} --adk.agents.source-dir=.'"]
# For a packaged Java HTTP server JAR listening on 0.0.0.0:8080:
CMD ["java", "-jar", "target/app.jar"]
```


若您的容器實作了 [runtime contract](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/runtime-contract.md.txt) 路由端點（`/api/reasoning_engine` 與 `/api/stream_reasoning_engine`，ADK Go 的 `agentengine` 啟動器也會公開這些端點），請在 [`class_methods`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/runtime-contract.md.txt#class-methods)（或 REST 中的 `spec.classMethods`）中宣告支援的操作，讓您可以透過標準的 `query` 與 `streamQuery` 請求呼叫代理程式。若您的容器運行 ADK API 伺服器（例如 TypeScript 的 `npx adk api_server` 或 Java 的 `AdkWebServer`），請透過[底層 API 代理](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-an-agent.md.txt#use_deployed_agents_through_their_underlying_api)（`/api/run` 與 `/api/run_sse`）呼叫其 `/run` 與 `/run_sse` 端點。


在建置容器映像檔並推送至 Artifact Registry 後，使用 Agent Platform SDK、REST API 或 [Terraform](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-terraform.md.txt#deploy-byoc-agent) 部署代理程式：

#### Agent Platform SDK

```python
remote_agent = client.runtimes.create(
    config={
        "container_spec": {
            "image_uri": "CONTAINER_IMAGE_URI",
        },
        # Optional: declare class_methods if your container implements /api/reasoning_engine or /api/stream_reasoning_engine
        # "class_methods": class_methods,
        # Other optional configs
        "display_name": "Container image agent",
    },
)
```


其中 `CONTAINER_IMAGE_URI` 對應 Artifact Registry 中容器映像檔的 URI（例如 `us-central1-docker.pkg.dev/my-project/my-repo/my-image:tag`）。


部署完成後，`remote_agent` 對應在 Agent Platform 上運行的您的代理程式，可以被查詢或刪除。


`remote_agent` 物件對應 [`AgentRuntime`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.types.AgentRuntime) 類別，其中包含下列內容：

- [`remote_agent.api_resource`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.types.ReasoningEngine)，包含已部署代理程式的資訊。您也可以呼叫 `remote_agent.operation_schemas()` 回傳 `remote_agent` 支援的操作清單。詳情請參閱[支援的操作](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent.md.txt#supported-operations)。
- [`remote_agent.api_client`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.runtimes.Runtimes)，可進行同步服務互動。
- [`remote_agent.async_api_client`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.runtimes.AsyncRuntimes)，可進行非同步服務互動。

#### REST


將 `POST` 請求傳送至 [`reasoningEngines.create`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.reasoningEngines/create.md.txt) 方法：

```bash
curl -X POST \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines" \
  -d '{
    "displayName": "Container image agent",
    "spec": {
      "containerSpec": {
        "imageUri": "CONTAINER_IMAGE_URI"
      }
    }
  }'
```


其中 `CONTAINER_IMAGE_URI` 對應 Artifact Registry 中容器映像檔的 URI（例如 `us-central1-docker.pkg.dev/my-project/my-repo/my-image:tag`）。此請求會回傳一個長時間執行的 [`Operation`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.operations.md.txt)，在部署完成後，解析為已部署的 [`ReasoningEngine`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.reasoningEngines.md.txt#ReasoningEngine) 資源。

### Agent Platform SDK


若要在 Agent Platform 上部署代理程式，請使用 `client.runtimes.create` 傳入 `local_agent` 物件以及任何[選用設定](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent.md.txt#configure-agent)：

```python
remote_agent = client.runtimes.create(
    agent=local_agent,                                  # Optional.
    config={
        "requirements": requirements,                   # Optional.
        "extra_packages": extra_packages,               # Optional.
        "gcs_dir_name": gcs_dir_name,                   # Optional.
        "display_name": display_name,                   # Optional.
        "description": description,                     # Optional.
        "labels": labels,                               # Optional.
        "env_vars": env_vars,                           # Optional.
        "build_options": build_options,                 # Optional.
        "identity_type": identity_type,                 # Optional.
        "service_account": service_account,             # Optional.
        "min_instances": min_instances,                 # Optional.
        "max_instances": max_instances,                 # Optional.
        "resource_limits": resource_limits,             # Optional.
        "container_concurrency": container_concurrency, # Optional
        "encryption_spec": encryption_spec,             # Optional.
        "agent_framework": agent_framework,             # Optional.
    },
)
```


部署需要幾分鐘，期間下列步驟會在背景執行：

1. 在本機產生由下列成品組成的套件：
   - `*.pkl`，對應 local_agent 的 pickle 檔案。
   - `requirements.txt`，包含[套件需求](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent.md.txt#package-requirements) 的文字檔案。
   - `dependencies.tar.gz`，包含任何[額外套件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent.md.txt#extra-packages) 的 tar 檔案。
2. 套件會上傳至 Cloud Storage（位於對應的[資料夾](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent.md.txt#gcs-directory)下），用於暫存成品。
3. 各成品的 Cloud Storage URI 會在 [PackageSpec](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.reasoningEngines.md.txt#PackageSpec) 中指定。
4. Agent Runtime 服務會接收請求，並在後端建置容器並啟動 HTTP 伺服器。


部署延遲取決於安裝所需套件的總時間。部署完成後，`remote_agent` 對應在 Agent Platform 上運行的 `local_agent` 執行個體，可以被查詢或刪除。


`remote_agent` 物件對應 [`AgentRuntime`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.types.AgentRuntime) 類別，其中包含下列內容：

- [`remote_agent.api_resource`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.types.ReasoningEngine)，包含已部署代理程式的資訊。您也可以呼叫 `remote_agent.operation_schemas()` 回傳 `remote_agent` 支援的操作清單。詳情請參閱[支援的操作](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent.md.txt#supported-operations)。
- [`remote_agent.api_client`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.runtimes.Runtimes)，可進行同步服務互動。
- [`remote_agent.async_api_client`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.runtimes.AsyncRuntimes)，可進行非同步服務互動。

## 選用：取得代理程式資源 ID

每個已部署的代理程式都有唯一識別碼。您可以執行下列指令，取得已部署代理程式的資源名稱：

```python
remote_agent.api_resource.name
```

回應應類似下列字串：

```python
"projects/PROJECT_NUMBER/locations/LOCATION/reasoningEngines/RESOURCE_ID"
```

其中

- `PROJECT_ID` 是已部署代理程式運行所在的 Google Cloud [專案 ID](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/setup.md.txt#project)。

- `LOCATION` 是已部署代理程式運行所在的[區域](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/agent-locations.md.txt#supported-regions-agent-engine)。

- `RESOURCE_ID` 是已部署代理程式作為 [`reasoningEngine` 資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.reasoningEngines.md.txt) 的 ID。

## 選用：列出支援的操作

每個已部署的代理程式都有支援操作清單。您可以使用 [`AgentRuntime.operation_schemas`](https://docs.cloud.google.com/python/docs/reference/agentplatform/latest/agentplatform.types.AgentRuntime#agentplatform__types_AgentRuntime_operation_schemas) 取得已部署代理程式支援的操作清單：

```python
remote_agent.operation_schemas()
```

每個操作的結構描述都是一個字典，記錄您可以呼叫之代理程式方法的資訊。支援操作的集合取決於您用來開發代理程式的框架：

- [Agent Development Kit (ADK)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-an-adk-agent.md.txt#supported-operations)
- [Agent2Agent](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-an-a2a-agent.md.txt#supported-operations)
- [LangChain](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-a-langchain-agent.md.txt#supported-operations)
- [LangGraph](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-a-langgraph-agent.md.txt#supported-operations)
- [AG2](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-an-ag2-agent.md.txt#supported-operations)
- [LlamaIndex](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-a-llamaindex-agent.md.txt#supported-operations)
- [Custom](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-a-custom-agent.md.txt#query-operations)

## 選用：授予已部署代理程式權限

若已部署的代理程式需要被授予任何額外權限，請依[為您的代理程式設定身分與權限](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/setup.md.txt#identity-and-permissions)中的說明進行。

## 選用：以企業基礎架構部署代理程式

若要以包含安全與治理層的完整環境部署您的代理程式，請複製並自訂下列 Application Design Center 範本：

- [Simple Agent Platform](https://docs.cloud.google.com/application-design-center/docs/simple-agent-platform.md.txt)。
- [Agent Platform with governance](https://docs.cloud.google.com/application-design-center/docs/agent-platform-with-governance.md.txt)。

## 後續步驟

指南

### [管理已部署的代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/manage-deployed-agents.md.txt)


瞭解如何管理已部署至 Agent Platform 受管理執行階段的代理程式。

指南

### [使用代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-an-agent.md.txt)


搭配 Agent Platform Runtime 使用代理程式。
