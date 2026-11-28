---
title: "Computer Use 快速入門"
original_title: "Computer Use Quickstart"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sandbox/computer-use-quickstart"
lastmod: "2026-11-20T00:25:09+00:00"
---

本頁示範如何直接呼叫 API，建立並使用 Agent Platform Computer Use 沙箱環境。
在本快速入門中，您將執行下列工作：

- 建立 Agent Platform 執行個體以存取沙箱。
- 建立 Computer Use 沙箱。
- 為沙箱產生存取 token。
- 傳送請求以檢查狀態。
- 清除資源。

## 事前準備

設定您的專案與環境。

### 設定專案

<br />

### 取得所需角色

如要使用沙箱並產生 token，您需要下列角色：

- 專案上的 Agent Platform User (`roles/aiplatform.user`)。
- 用於產生 token 的服務帳戶上的 Service Account Token Creator (`roles/iam.serviceAccountTokenCreator`)。
- 用於產生 token 的服務帳戶也必須具備專案上的 Agent Platform User (`roles/aiplatform.user`) 角色。

### 安裝程式庫

安裝 Agent Platform SDK：

```bash
pip install google-cloud-agentplatform>=2.0.1
```

## 建立 Agent Platform 執行個體

如要使用沙箱，請先建立 Agent Platform 執行個體。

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
- `LOCATION`：執行個體所在的區域（例如 `us-central1`）。

如要使用客戶自行管理加密金鑰 (CMEK) 加密沙箱資料，您必須在建立 Agent Platform 執行個體時設定 CMEK。詳情請參閱[設定客戶自行管理加密金鑰 (CMEK)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sandbox/configure-cmek.md.txt)。

## 建立 Computer Use 範本

建立沙箱範本，供您建立 Computer Use 沙箱時使用。

```python
# Create a default Computer Use sandbox template
templates_client = client.sandboxes.templates
tmplt_operation = templates_client.create(
    name=remote_agent_name,
    display_name='DISPLAY_NAME',
    config={
        "default_container_environment": {
            "default_container_category": "DEFAULT_CONTAINER_CATEGORY_COMPUTER_USE",
        },
        "egress_control_config": {
            "internet_access": True,
        },
    },
)
template_name = tmplt_operation.response.name
print(f"Created template: {template_name}")
```

## 建立 Computer Use 沙箱

從範本建立沙箱環境。

> [!NOTE]
> **注意：** 沙箱預設在 2 小時後到期。您可以在建立沙箱時設定 `ttl` 欄位，自訂沙箱的存續時間。

```python
# Create a sandbox environment referencing the template.
# To customize the lifetime, set `ttl` to a duration string in seconds (for example, "3600s" for 1 hour).
create_operation = client.sandboxes.create(
    name=remote_agent_name,
    config={
        "sandbox_environment_template": template_name,
        "display_name": 'DISPLAY_NAME',
        "ttl": "3600s",  # Optional. Overrides the default 2-hour sandbox lifetime.
    }
)
sandbox = create_operation.response
print(f"Created sandbox environment: {sandbox.name}")
print(f"Sandbox will expire at: {sandbox.expire_time}")
```

## 產生存取 token

如要與沙箱互動，請使用服務帳戶產生 JSON web token (JWT) 存取 token。

```python
service_account_email = "SERVICE_ACCOUNT_EMAIL"
access_token = client.sandboxes.generate_access_token(
    service_account_email=service_account_email,
)
```

將 `SERVICE_ACCOUNT_EMAIL` 替換為具備 Service Account Token Creator 角色的服務帳戶電子郵件地址。

## 將請求傳送至沙箱

將 HTTP GET 請求傳送至沙箱 API 伺服器，以檢查其狀態。

```python
response = client.sandboxes.send_command(
    http_method="GET",
    access_token=access_token,
    sandbox_environment=sandbox
)
print(f"Sandbox response: {response.body}")
```

傳送 HTTP POST 請求，導覽至特定頁面。

```python
data = {"command": "Page.navigate", "params": {"url": "https://example.com"}}

response = client.sandboxes.send_command(
    http_method="POST",
    path="cdp",
    access_token=access_token,
    request_dict=data,
    sandbox_environment=sandbox
)
```

下表列出您可以傳送至沙箱的其他方法與路徑：

| Method | Path | Description |
|---|---|---|
| GET | / | 取得沙箱健康狀態檢查 |
| POST | /tabs | 建立新分頁並傳回其詳細資訊。 |
| GET | /tabs | 列出所有已開啟分頁的詳細資訊。 |
| POST | /tabs/{tab_id}/activate | 將分頁設為使用中並帶至前景。 |
| DELETE | /tabs/{tab_id} | 關閉特定分頁。 |
| GET | /cdp_ws_endpoint | 傳回 CDP WebSocket 端點路徑。 |
| POST | /cdp | 在使用中的分頁上執行 CDP 指令。 |
| POST | /cdps | 在使用中的分頁上執行多個 CDP 指令。 |

如需支援的 CDP 指令與格式詳情，請參閱 [CDP 網站](https://chromedevtools.github.io/devtools-protocol/)。

## 清除

如要避免產生費用，請刪除在本快速入門中建立的資源。

```python
client.sandboxes.delete(name=sandbox.name)
remote_agent.delete()
```

## 後續步驟

- [Computer Use 沙箱總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sandbox/computer-use.md.txt)
- [設定 VPC Service Controls](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sandbox/configure-vpc-sc.md.txt)
- [設定客戶自行管理加密金鑰 (CMEK)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sandbox/configure-cmek.md.txt)
