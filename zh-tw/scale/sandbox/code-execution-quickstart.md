---
title: "程式碼執行快速入門"
original_title: "Code Execution quickstart"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sandbox/code-execution-quickstart"
lastmod: "2026-11-20T00:25:30+00:00"
---

本頁示範如何直接呼叫 Code Execution 的 API，在隔離的沙箱環境中執行不受信任的程式碼。當您不想讓代理程式框架代為協調呼叫，或想將 Code Execution 與其他代理程式框架整合時，直接呼叫 API 會很有用。

在本快速入門中，您將執行下列工作：

- 建立 Agent Platform 執行個體以存取 Code Execution
- 建立 Code Execution 沙箱
- （選用）列出與取得沙箱
- 在沙箱中執行程式碼
- 使用同一個沙箱執行更多程式碼。請注意，沙箱會自動維持其狀態。
- 清理資源

如需搭配 Agent Development Kit (ADK) 使用 Code Execution 的詳細資訊，請參閱 [Code Execution tool](https://google.github.io/adk-docs/tools/google-cloud/code-exec-agent-engine/)。

## 事前準備

設定您的專案與環境。

### 設定您的專案

<br />

> [!NOTE]
> **注意：** 若要啟用 API，您需要 `serviceusage.services.enable` 權限。如果您沒有這項權限，請管理員授予您 Service Usage Admin（`roles/serviceusage.serviceUsageAdmin`）角色。

### 取得必要角色


若要取得使用 Vertex AI Agent Engine 所需的權限，

請管理員在您的專案上授予您
[Agent Platform User](https://docs.cloud.google.com/iam/docs/roles-permissions/aiplatform.md.txt#aiplatform.user)（`roles/aiplatform.user`）IAM 角色。


如需授予角色的詳細資訊，請參閱[管理專案、資料夾與組織的存取權](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access.md.txt)。


您也可能可以透過[自訂
角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles)或其他[預先定義的
角色](https://docs.cloud.google.com/iam/docs/roles-overview#predefined)取得必要權限。

### 設定您的環境

本節假設您已[設定 Python 開發環境](https://docs.cloud.google.com/python/docs/setup.md.txt)，
或正在使用具備 Python 開發環境的 runtime（例如 Colab）。

### 安裝程式庫

安裝 Agent Platform SDK：

```bash
  pip install google-cloud-agentplatform>=2.0.1
```

### 驗證

若要進行驗證：

### Local shell

```python
gcloud init
gcloud auth application-default login
```

### Colab

```python
from google.colab import auth

auth.authenticate_user()
```

## 建立 Agent Platform 執行個體

若要使用 Code Execution，請先建立 Agent Platform
執行個體。您不需要部署代理程式就能使用 Code Execution。
在未部署的情況下，建立 Agent Platform 執行個體應該只需要幾秒鐘。

```python
import agentplatform
from agentplatform import types

client = agentplatform.Client(project=PROJECT_ID, location=LOCATION)

remote_agent = client.runtimes.create()
remote_agent_name = remote_agent.api_resource.name
```

請替換下列內容：

- <var translate="no">PROJECT_ID</var>：您的 Google Cloud 專案 ID。

- <var translate="no">LOCATION</var>：您的 Agent Platform 執行個體所在的 Google Cloud 區域。
  請參閱[支援的區域](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/agent-locations.md.txt)。

## 建立沙箱

建立用於程式碼執行的沙箱。

```python
operation = client.sandboxes.create(
    spec={"code_execution_environment": {}},
    name=remote_agent_name,
    config=types.CreateRuntimeSandboxConfig(display_name=SANDBOX_DISPLAY_NAME)
)

sandbox_name = operation.response.name
```

請替換下列內容：

- `SANDBOX_DISPLAY_NAME`：程式碼執行沙箱環境的易讀名稱。

您也可以設定沙箱的相關選項，例如程式語言與機器設定：

```python
operation = client.sandboxes.create(
   spec={
       "code_execution_environment": {
            "code_language": "LANGUAGE_JAVASCRIPT",
            "machine_config": "MACHINE_CONFIG_VCPU4_RAM4GIB"
        }
   },
   name='projects/PROJECT_ID/locations/LOCATION/reasoningEngines/INSTANCE_ID',
   config=types.CreateRuntimeSandboxConfig(
       display_name=sandbox_display_name, ttl="3600s"),
)
```

請替換下列內容：

- <var translate="no">PROJECT_ID</var>：您的 Google Cloud 專案 ID。

- <var translate="no">LOCATION</var>：您的 Agent Platform
  執行個體所在的 Google Cloud 區域。請參閱[支援的區域](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/agent-locations.md.txt)。

- <var translate="no">INSTANCE_ID</var>：您的 Agent Platform 執行個體的 ID。

僅支援 `LANGUAGE_PYTHON` 與 `LANGUAGE_JAVASCRIPT`。如果未指定 `machine_config`，預設設定為 2 vCPU 與 1.5 GB RAM。如果您指定 `MACHINE_CONFIG_VCPU4_RAM4GIB`，沙箱將具有 4 vCPU 與 4GB RAM。

## （選用）列出與取得沙箱

列出與指定 Agent Engine 執行個體相關聯的所有沙箱：

```python
sandboxes = client.sandboxes.list(name=remote_agent_name)

for sandbox in sandboxes:
    pprint.pprint(sandbox)
```

以下是範例輸出：

```python
SandboxEnvironment(
  create_time=datetime.datetime(2025, 9, 7, 3, 42, 17, 93656, tzinfo=TzInfo(UTC)),
  display_name='test_sandbox',
  name=SANDBOX_NAME,
  spec=SandboxEnvironmentSpec(
    code_execution_environment=SandboxEnvironmentSpecCodeExecutionEnvironment()
  ),
  state=<State.STATE_RUNNING: 'STATE_RUNNING'>,
  update_time=datetime.datetime(2025, 9, 7, 3, 42, 17, 93656, tzinfo=TzInfo(UTC))
)
```

若要取得現有的沙箱：

```python
sandbox = client.sandboxes.get(name=sandbox_name)

pprint.pprint(sandbox)
```

以下是範例輸出：

```python
SandboxEnvironment(
  create_time=datetime.datetime(2025, 9, 7, 3, 42, 17, 93656, tzinfo=TzInfo(UTC)),
  display_name='test_sandbox',
  name=SANDBOX_NAME,
  spec=SandboxEnvironmentSpec(
    code_execution_environment=SandboxEnvironmentSpecCodeExecutionEnvironment()
  ),
  state=<State.STATE_RUNNING: 'STATE_RUNNING'>,
  update_time=datetime.datetime(2025, 9, 7, 3, 42, 17, 93656, tzinfo=TzInfo(UTC))
)
```

## 在沙箱中執行程式碼

若要執行程式碼，請呼叫 `execute_code`：

```python
my_code = """
with open("input.txt", "r") as input:
   with open("output.txt", "w") as output:
       for line in input:
           print(line)
           output.write(line)
"""
input_data = {
   "code": my_code,
   "files": [{
       "name": "input.txt",
       "content": b"Hello, world!"
   }]
}


response = client.sandboxes.execute_code(
   name = sandbox_name,
   input_data = input_data
)
```

以下是範例輸出：

```python
ExecuteSandboxEnvironmentResponse(
  outputs=[
    Chunk(
      data=b'{
        "msg_err":"",
        "msg_out":"",
      }',
      mime_type='application/json',
    ),
    chunk(
data=b"hello world!",
        mime_type="text/plain"
        attributes={
          "file_name":"output.txt"
        }
    )
  ]
)
```

請注意下列事項：

- `execute_code` 會重設沙箱的存留時間（TTL）。
- 輸出為原始位元組。
- 每個請求或回應最多可包含 100MB 的檔案。

## 在沙箱中執行更多程式碼

若要示範沙箱會維持其狀態，請在同一個沙箱中執行更多程式碼：

```python
python_code = """
with open("output2.txt", "w") as output:
    for line in lines:
        output.write(line + "World\n")
"""
input_data = {"code": python_code}

response = client.sandboxes.execute_code(
    name = sandbox_name,
    input_data = input_data
)

pprint.pprint(response)
```

以下是範例輸出：

```python
ExecuteSandboxEnvironmentResponse(
  outputs=[
    Chunk(
      data=b'{
        "msg_err":"",
        "msg_out":"",
      }',
      mime_type='application/json',
    ),
    chunk(
      data=b"hello world!",
        mime_type="text/plain"
        attributes={
          "file_name":"output2.txt"
        }
    )

  ]
)
```

回應包含一個需要解碼的檔案。以下是解碼輸出的範例：

```python
import base64
import json

if response.outputs[0].mime_type=="application/json":
    json_output = json.loads(response.outputs[0].data.decode("utf-8"))
    output_file_content = json_output.get("output_files")[0].get("content")
    print(output_file_content.b64decode(output_file_content))
```

以下是範例輸出：

```python
b'HelloWorld\n'
```

## 清理資源

若要清理本快速入門建立的資源，請刪除您的沙箱與
Agent Platform 執行個體。

```python
client.sandboxes.delete(name=sandbox_name)
remote_agent.delete()
```

## 後續步驟

- [Code Execution 疑難排解](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/code-execution.md.txt)
