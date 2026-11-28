---
title: "自訂容器"
original_title: "Custom Containers"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sandbox/custom-containers"
lastmod: "2026-11-20T00:25:09+00:00"
---

標準沙箱提供一組預先定義的程式庫，為程式碼執行與電腦使用等特定工作提供開箱即用的解決方案。
對於需要特定依附元件、程式庫、自訂工具或專門資料平面介面的代理程式工作負載，您可以提供自己的容器映像檔（也稱為自備容器，bring your own container 或 BYOC）。這項功能可讓您在沙箱環境的安全範圍內執行自訂工作負載。

## 事前準備

設定您的專案、映像檔存放區與權限。

### 設定容器映像檔

1. **建構容器映像檔**：建立包含自訂環境的 Docker 映像檔。為確保與 Gemini Enterprise Agent Platform 沙箱相容，您的自訂映像檔必須符合下列要求：

   - **OS**：以 Linux 為基礎（例如 Debian 或 Ubuntu）。
   - **Runner**：必須包含相容的 runner 或進入點，讓 Gemini Enterprise Agent Platform 能用來執行指令。
   - **Security**：不得要求 root 權限或存取受限制的系統資源，因為映像檔將在安全、隔離的沙箱中執行。
2. **將映像檔新增至 Artifact Registry**：將映像檔新增至 Google Cloud Artifact Registry，讓 Agent Platform 能存取。佈建沙箱時，請提供 Artifact Registry 映像檔 URI。

### 設定權限

如要允許 Agent Sandbox 從 Artifact Registry 拉取您的自訂容器映像檔，請將包含該映像檔的存放區上的 **[Artifact Registry Reader](https://docs.cloud.google.com/artifact-registry/docs/access-control.md.txt#roles)** (`roles/artifactregistry.reader`) 角色授予 Agent Sandbox 服務代理程式：

- **Agent Sandbox 服務代理程式**：`service-PROJECT_NUMBER@gcp-sa-vertex-sandbox.iam.gserviceaccount.com`

將 `PROJECT_NUMBER` 替換為您專案的專案編號。

如需授予角色的詳情，請參閱[將權限授予服務代理程式](https://docs.cloud.google.com/iam/docs/create-service-agents)。

### 建立 Agent Platform 執行個體

如果您還沒有 Agent Platform 執行個體，請建立一個。

```python
import agentplatform
client = agentplatform.Client(
    project='PROJECT_ID',
    location='LOCATION',
    http_options={
        "api_version": "v1beta1",
    }
)
remote_agent = client.runtimes.create()
remote_agent_name = remote_agent.api_resource.name
```

請替換下列內容：

- `PROJECT_ID`：您的 Google Cloud 專案 ID。
- `LOCATION`：Agent Platform 執行個體所在的 Google Cloud 區域。請參閱[支援的區域](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/agent-locations.md.txt)。

## 建立自訂容器沙箱

如要建立自訂容器沙箱，您首先要建立沙箱範本 (`SandboxEnvironmentTemplate`)。建立範本後，Agent Platform 會建立與該範本相關聯的預熱集區，以提供更快、更可靠的啟動時間。

如要建立範本，請定義 `SandboxEnvironmentTemplate` 資源，指定自訂容器的設定：

- **容器映像檔**：託管於 Artifact Registry 的預先建構自訂映像檔 URI。
- **連接埠**：要從容器公開的網路連接埠。

### 建立範本

```python
# Create a custom sandbox template
templates_client = client.sandboxes.templates

operation = templates_client.create(
    name=remote_agent_name,
    display_name="DISPLAY_NAME",
    config={
        "custom_container_environment": {
            "custom_container_spec": {
                "image_uri": "IMAGE_LOCATION"
            },
            "resources": {
                "requests": {
                    "cpu": "1",
                    "memory": "500Mi"
                },
                "limits": {
                    "cpu": "1",
                    "memory": "500Mi"
                }
            },
            "ports": [
                {
                    "port": PORT_NUMBER,
                    "protocol": "TCP"
                }
            ]
        },
        "egress_control_config": {
            "internet_access": True
        }
    }
)
template_name = operation.response.name
print(f"Template created: {template_name}")
```

### 建立沙箱

定義範本後，您可以參照範本資源名稱，佈建新的沙箱環境。

```python
# Provision a sandbox referencing the template
create_operation = client.sandboxes.create(
    name=remote_agent_name,
    config={
        "sandbox_environment_template": template_name,
        "display_name": "DISPLAY_NAME"
    }
)
sandbox = create_operation.response
print(f"Sandbox environment provisioned: {sandbox.name}")
```

## 後續步驟

- 瞭解如何[管理您的沙箱](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sandbox/manage-sandboxes.md.txt)。
- 瞭解如何[管理沙箱範本](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sandbox/manage-templates.md.txt)。
