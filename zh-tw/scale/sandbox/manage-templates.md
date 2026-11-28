---
title: "管理範本"
original_title: "Manage templates"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sandbox/manage-templates"
lastmod: "2026-11-20T00:24:58+00:00"
---

每個沙箱背後都有一個*沙箱環境範本*，用來描述要執行的容器映像檔。沙箱範本是[自訂容器沙箱](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sandbox/custom-containers.md.txt)的藍圖。本頁說明如何使用 Agent Platform SDK 管理沙箱範本的生命週期。您可以列出現有的範本、查看其詳細資訊，或在不再需要時將其刪除。

如要修改範本的設定（例如變更容器映像檔），請刪除現有的範本，並以更新後的設定建立新的範本。

## 事前準備

如要管理沙箱範本，您的專案必須具備下列角色：

- Agent Platform User (`roles/aiplatform.user`)

## 在多個沙箱之間重用範本

對於 Computer Use 與 shell 沙箱，如果您未指定範本，系統會為沙箱建立預設範本（`DEFAULT_CONTAINER_CATEGORY_COMPUTER_USE` 或 `DEFAULT_CONTAINER_CATEGORY_SHELL_SANDBOX`）。

每次未指定範本的 `create()` 呼叫，都會建立一個新的範本。刪除沙箱並不會刪除範本，因此您需要另外刪除範本。如果您建立了許多沙箱，建議您重用範本以節省資源。

建立範本：

```python
from agentplatform._genai import types

template_op = client.agent_engines.sandboxes.templates.create(
    name=instance_name,
    display_name="shell-sandbox-template",
    config=types.CreateSandboxEnvironmentTemplateConfig(
        default_container_environment=types.SandboxEnvironmentTemplateDefaultContainerEnvironment(
            default_container_category=types.DefaultContainerCategory.DEFAULT_CONTAINER_CATEGORY_SHELL_SANDBOX,
        ),
    ),
)
template = template_op.response.name
```

透過設定 `sandbox_environment_template`，將每個沙箱與該範本建立關聯：

```python
operation = client.sandboxes.create(
    name=instance_name,
    spec={"shell_environment": {}},
    config={
        "sandbox_environment_template": template,
        "wait_for_completion": True,
    },
)
```

## 列出範本

如要列出與 Agent Platform 執行個體相關聯的所有沙箱範本：

```python
import agentplatform

client = agentplatform.Client(project='PROJECT_ID', location='LOCATION')
instance_name = 'projects/PROJECT_ID/locations/LOCATION/reasoningEngines/INSTANCE_ID'

templates_response = client.sandboxes.templates.list(name=instance_name)

for template in templates_response.sandbox_environment_templates:
    print(template.name)
```

請替換下列項目：

- `PROJECT_ID`：您的 Google Cloud 專案 ID。
- `LOCATION`：您的 Agent Platform 執行個體所在的 Google Cloud 區域。請參閱[支援的區域](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/agent-locations.md.txt)。
- `INSTANCE_ID`：Agent Platform 執行個體 ID。

## 查看範本詳細資訊

如要查看特定沙箱範本的設定：

```python
template_name = 'projects/PROJECT_ID/locations/LOCATION/reasoningEngines/INSTANCE_ID/SandboxEnvironmentTemplate/TEMPLATE_ID'

template = client.sandboxes.templates.get(name=template_name)
print(template)
```

請替換下列項目：

- `PROJECT_ID`：您的 Google Cloud 專案 ID。
- `LOCATION`：您的 Agent Platform 執行個體所在的 Google Cloud 區域。請參閱[支援的區域](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/agent-locations.md.txt)。
- `INSTANCE_ID`：包含您的沙箱範本的 Agent Platform 執行個體 ID。
- `TEMPLATE_ID`：沙箱範本 ID。

## 查看沙箱的範本

如要查看與沙箱相關聯的沙箱範本，請執行下列程式碼：

```python
print(sandbox.sandbox_environment_template)
```

## 刪除範本

如要刪除沙箱範本：

```python
client.sandboxes.templates.delete(name=template_name)
print("Template deleted.")
```

> [!NOTE]
> **注意：** 停用範本的方式就是將其刪除。如果有暖池正在使用某個範本（表示該範本正在建立中），或有沙箱正在從該範本建立，您就無法刪除該範本。
