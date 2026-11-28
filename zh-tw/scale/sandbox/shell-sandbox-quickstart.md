---
title: "Shell 沙箱快速入門"
original_title: "Shell sandbox quickstart"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sandbox/shell-sandbox-quickstart"
lastmod: "2026-11-20T00:25:24+00:00"
---

*shell 沙箱*是附加在 Agent Platform 執行個體上的受代管隔離 Linux 容器。沙箱會執行您的代理程式送出的 shell 指令，並傳回 stdout、stderr 與結束代碼。您的自有基礎架構上不會執行任何東西，且容器會在沙箱刪除時一併銷毀。

當代理程式需要執行不受信任或自動產生的 shell 指令、安裝套件、操作檔案，或驅動指令列工具，而不想暴露您的環境時，請使用 shell 沙箱。

## 限制

- `send_command()` 與 `execute_code()` 無法與 shell 沙箱搭配使用。這些方法是以 [Code Execution 沙箱](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sandbox/code-execution-overview.md.txt)為目標，會送出 Python 酬載，而 shell 容器並不接受。請改用 `/exec` 搭配 shell 沙箱。

## 事前準備

設定您的專案與環境。

### 設定您的專案

<br />

### 取得必要角色

如要使用沙箱，您需要在專案上具備下列角色：

- Agent Platform User (`roles/aiplatform.user`)。

### 安裝程式庫

安裝包含 Agent Platform 模組的 SDK：

```bash
pip install "google-cloud-aiplatform[agent_engines]"
```

### 驗證

如要使用應用程式預設憑證進行驗證：

```bash
gcloud auth application-default login
```

## 建立 Agent Platform 執行個體

如要使用 shell 沙箱，請先建立 Agent Platform 執行個體。您不需要部署代理程式就能使用 shell 沙箱。在未部署的情況下，建立 Agent Platform 執行個體只需要幾秒鐘。

```python
import vertexai

client = vertexai.Client(project='PROJECT_ID', location='LOCATION')

agent_engine = client.agent_engines.create()
agent_engine_name = agent_engine.api_resource.name
```

請替換下列項目：

- `PROJECT_ID`：您的 Google Cloud 專案 ID。

- `LOCATION`：您的 Agent Platform 執行個體所在的 Google Cloud 區域。
  請參閱[支援的區域](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/agent-locations.md.txt)。

## 建立 shell 沙箱

建立沙箱時，您至少需要提供下列其中一項：

- 已設定環境的 `spec`（`shell_environment`）
- `config.sandbox_environment_template`（若未指定，會建立預設範本。詳情請參閱[在多個沙箱之間重用範本](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sandbox/manage-templates.md.txt#reuse-templates))
- `config.sandbox_environment_snapshot`

下列範例在沙箱規格中傳入 `shell_environment`：

```python
engine = (
    "projects/PROJECT_ID/locations/LOCATION"
    "/reasoningEngines/INSTANCE_ID"
)

operation = client.agent_engines.sandboxes.create(
    name=engine,
    spec={"shell_environment": {}},
    config={
        "display_name": "my-shell-sandbox",
        "wait_for_completion": True,
        "ttl": "3600s",
    },
)
sandbox = operation.response
print(sandbox.name, sandbox.state)
```

當沙箱就緒時，它會印出類似下列的回應：

```python
projects/.../sandboxEnvironments/1035360621853409280 SandboxState.STATE_RUNNING
```

沙箱通常約在 20 秒內達到 `STATE_RUNNING`。

## 執行指令

如要在沙箱中執行 shell 指令，請使用輔助函式 `execute_bash()`，它會將指令送到容器：

```python
result = client.sandboxes.execute_bash(
    name=sandbox.name,
    command="echo hello && whoami && pwd",
)
print(result)
```

該指令會傳回 `stdout`、`stderr`、`returncode` 與 `duration_ms`：

```json
{'stdout': 'hello\nappuser\n/workspace\n', 'stderr': '', 'returncode': 0, 'duration_ms': 8}
```

`execute_bash()` 會使用您自己的憑證進行驗證，因此您不需要服務帳戶或已簽署的 JWT。

選用：您可以明確設定 `cwd` 來選擇工作目錄，並設定 `timeout` 來限制指令可執行的時間。否則，沙箱會使用自己的預設值（`/workspace` 與沙箱的時間限制）：

```python
result = client.sandboxes.execute_bash(
    name=sandbox.name,
    command="pytest -q",
    cwd="/workspace/app",
    timeout=120,
)
```

如要判斷指令是否失敗，請檢查 `returncode` 與 `stderr`：

```python
result = client.sandboxes.execute_bash(
    name=sandbox.name,
    command="ls /nope",
)
print(result)
```

```json
{'stdout': '', 'stderr': "ls: cannot access '/nope': No such file or directory\n", 'returncode': 2, 'duration_ms': 5}
```

使用容器環境時，請留意下列事項：

- 指令以非特權使用者 `appuser` 的身分執行；沒有 `sudo`。
- 每個指令都在新的 shell 中執行，因此 `cd` 與 shell 變數不會在呼叫之間延續。請將它們串在同一個指令中，或將狀態寫入 `/workspace` 下的檔案。
- 除非範本有啟用，否則對外網際網路存取是關閉的。

## 清理

如要刪除沙箱並停止產生費用，請執行下列程式碼：

```python
client.agent_engines.sandboxes.delete(name=sandbox.name)
print("Sandbox deleted.")
```

## 後續步驟

- [管理沙箱](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sandbox/manage-sandboxes.md.txt)
- [管理沙箱範本](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sandbox/manage-templates.md.txt)
