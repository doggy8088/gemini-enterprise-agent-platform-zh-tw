---
title: "使用 API 管理工作階段"
original_title: "Manage Sessions with API"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sessions/manage-with-api"
lastmod: "2026-11-20T00:25:38+00:00"
---

本節說明如何使用 Agent Platform Sessions，透過 Google Cloud 主控台或直接呼叫 API 來管理工作階段。如果您不想使用 ADK 代理程式來管理工作階段，可以使用 Google Cloud 主控台或直接呼叫 API。

如要使用 ADK 代理程式管理工作階段，請參閱[使用 Agent Development Kit（ADK）管理工作階段](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sessions/manage-with-adk.md.txt)。

## 建立 Agent Runtime 執行個體

如要存取 Agent Platform Sessions，您首先需要使用 Agent Runtime 執行個體。您不需要部署任何程式碼就能開始使用 Sessions。如果您先前已使用過 Agent Runtime，建立 Agent Runtime 執行個體只需幾秒鐘，且不需要部署程式碼。如果這是您第一次使用 Agent Runtime，可能需要較長的時間。

如果您還沒有現有的 Agent Runtime 執行個體，請使用下列程式碼建立一個：

```python
import agentplatform

client = agentplatform.Client(
  project="PROJECT_ID",
  location="LOCATION"
)
# If you don't have an Agent Runtime instance already, create an instance.
remote_agent = client.runtimes.create()

# Optionally, print out the Agent Runtime resource name. You will need the
# resource name to interact with Sessions later on.
print(remote_agent.api_resource.name)
```

請替換下列內容：

- <var translate="no">PROJECT_ID</var>：您的專案 ID。
- <var translate="no">LOCATION</var>：您的區域。Sessions 支援的區域請參閱[支援的區域](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/agent-locations.md.txt)。

### 多區域、全球與企業安全選項

Sessions 支援區域、多區域（`us` 與 `eu`）與全球（`global`）端點。選擇位置並建立執行個體時，請留意下列安全與加密要求：

- **客戶管理的加密金鑰（CMEK）**：如果您的 Sessions 執行個體設定為使用 `global` 端點（`location="global"`），就無法使用 CMEK，因為 Cloud Key Management Service（Cloud KMS）要求加密金鑰必須位於地理資料駐留邊界內。如要使用 Cloud KMS 金鑰加密工作階段資料，請在支援的區域或多區域位置（`us` 搭配 `us` 金鑰，或 `eu` 搭配 `europe` 金鑰）建立獨立的上層執行個體（不部署代理程式執行階段程式碼），並在建立上層執行個體時傳入 `encryption_spec`。同時在 Agent Runtime 上部署代理程式的執行個體，僅在單一區域位置支援 CMEK。詳情請參閱 [Sessions 的 CMEK](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sessions.md.txt#cmek)。
- **VPC Service Controls（VPC Service Controls）**：如要將 Sessions 資源保護在服務範圍內，或透過 Agent Gateway 路由工作階段流量，請參閱 [Sessions 的 VPC Service Controls](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sessions.md.txt#vpc-sc)。

## 列出工作階段

列出與您的 Agent Runtime 執行個體相關聯的工作階段。

### 主控台

對於已部署的代理程式，您可以使用 Google Cloud 主控台列出與代理程式相關聯的工作階段：

1. 在 Google Cloud 主控台中，前往 Agent Platform 的「**Deployments**」頁面。

   [前往 Deployments](https://console.cloud.google.com/agent-platform/runtimes)

   屬於所選專案的 Agent Engine 執行個體會出現在清單中。您可以使用「**篩選器**」欄位，依指定的欄來篩選清單。
2. 按一下您的 Agent Engine 執行個體名稱。

3. 按一下「**Sessions**」分頁。系統會依 ID 列出工作階段。

### Python

```python
for session in client.sessions.list(
    name=remote_agent.api_resource.name,  # Required
):
    print(session)

# To list sessions for a specific user:
for session in client.sessions.list(
    name=remote_agent.api_resource.name,  # Required
    config={"filter": "user_id=USER_ID"},
):
    print(session)
```

- <var translate="no">USER_ID</var>：自訂的使用者 ID，字元上限為 128。例如 `user-123`。

根據預設，`client.sessions.list` 會依建立時間遞減順序（`create_time desc`）傳回工作階段。這個預設順序可讓分頁在進行中的工作階段同時更新時保持穩定。Python SDK 不提供 `order_by` 選項。如要依其他欄位排序，請使用 REST API。

### REST


使用任何請求資料之前，請先完成下列替換：

- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：您的專案 ID。
- <var class="edit" scope="LOCATION" translate="no">LOCATION</var>：您建立 Agent Engine 執行個體的區域。
- <var class="edit" scope="AGENT_ENGINE_ID" translate="no">AGENT_ENGINE_ID</var>：您的 Agent Engine 執行個體的資源 ID。


HTTP 方法與 URL：

```
GET https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/AGENT_ENGINE_ID/sessions
```

如要傳送請求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **注意：**下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以您的使用者帳戶登入 `gcloud` CLI，或是使用會自動登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來檢查目前的有效帳戶。


執行下列指令：

```
curl -X GET \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/AGENT_ENGINE_ID/sessions"
```

#### PowerShell

> [!NOTE]
> **注意：**下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來檢查目前的有效帳戶。


執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method GET `
    -Headers $headers `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/AGENT_ENGINE_ID/sessions" | Select-Object -Expand Content
```

您應該會看到傳回的工作階段清單。

<br />

此外，如要列出特定使用者的工作階段，您可以加入查詢參數 `?filter=user_id=\"USER_ID\"`，其中 <var translate="no">USER_ID</var> 是您要查詢的使用者 ID。

如要排序傳回的工作階段，請加入查詢參數 `?orderBy=ORDER_BY`，其中 <var translate="no">ORDER_BY</var> 是 `create_time`、`update_time` 或 `display_name`。您可以附加 `%20desc` 表示遞減順序，例如 `?orderBy=create_time%20desc`。如果您省略 `orderBy`，API 會依 `create_time desc` 排序傳回工作階段。在同時有更新發生的情況下分頁瀏覽工作階段時，請使用 `create_time desc`，這樣更新就不會讓工作階段跨越分頁邊界移動。

## 建立工作階段

建立與使用者 ID 相關聯的工作階段。

### 主控台

對於已部署的代理程式，您可以使用 Google Cloud 主控台建立工作階段：

1. 在 Google Cloud 主控台中，前往 Agent Platform 的「**Deployments**」頁面。

   [前往 Deployments](https://console.cloud.google.com/agent-platform/runtimes)

   屬於所選專案的 Agent Engine 執行個體會出現在清單中。您可以使用「**篩選器**」欄位，依指定的欄來篩選清單。
2. 按一下您的 Agent Engine 執行個體名稱。

3. 按一下「**Playground**」分頁。

4. 按一下「**New session**」以建立新的工作階段。

### Python

```python
session = client.sessions.create(
    name=remote_agent.api_resource.name,  # Required
    user_id=USER_ID, # Required
    session_id=SESSION_ID,
)
```

其中 <var translate="no">USER_ID</var> 是您定義的使用者 ID。例如 `user-123`。

對於 <var translate="no">SESSION_ID</var>，請考量下列限制，以避免與系統產生的 ID 衝突：

- 如果第一個字元是字母，ID 最長可達 63 個字元。有效字元為小寫字母、數字與連字號（`[a-z0-9-]`）。最後一個字元必須是字母或數字
- 如果第一個字元是數字，ID 最長可達 9 個字元。有效字元為數字（`[0-9]`），且不得有前導零。

### REST


使用任何請求資料之前，請先完成下列替換：

- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：您的專案 ID。
- <var class="edit" scope="LOCATION" translate="no">LOCATION</var>：您建立 Agent Engine 執行個體的區域。
- <var class="edit" scope="AGENT_ENGINE_ID" translate="no">AGENT_ENGINE_ID</var>：您的 Agent Engine 執行個體的資源 ID。
- <var class="edit" scope="USER_ID" translate="no">USER_ID</var>：您定義的使用者 ID。例如 `sessions-agent`。
- <var class="edit" scope="SESSION_ID" translate="no">SESSION_ID</var>：您定義的工作階段 ID。例如 `my-custom-session`。

  為避免與系統產生的 ID 衝突，指定自訂工作階段 ID 時請遵循下列限制：
  - 如果第一個字元是字母，ID 最長可達 63 個字元。有效字元為小寫字母、數字與連字號（`\[a-z0-9-\]`）。最後一個字元必須是字母或數字。
  - 如果第一個字元是數字，ID 最長可達 9 個字元。有效字元為數字（`\[0-9\]`），且不得有前導零。


  HTTP 方法與 URL：

  ```
  POST https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/AGENT_ENGINE_ID/sessions
  ```


  請求 JSON 主體：

  ```
  {
    "userId": USER_ID
  }

  ```

  如要傳送請求，請選擇下列其中一種方式：

  #### curl

  > [!NOTE]
  > **注意：**下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以您的使用者帳戶登入 `gcloud` CLI，或是使用會自動登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來檢查目前的有效帳戶。


  將請求主體儲存在名為 `request.json` 的檔案中，並執行下列指令：

  ```
  curl -X POST \
       -H "Authorization: Bearer $(gcloud auth print-access-token)" \
       -H "Content-Type: application/json; charset=utf-8" \
       -d @request.json \
       "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/AGENT_ENGINE_ID/sessions"
  ```

  #### PowerShell

  > [!NOTE]
  > **注意：**下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來檢查目前的有效帳戶。


  將請求主體儲存在名為 `request.json` 的檔案中，並執行下列指令：

  ```
  $cred = gcloud auth print-access-token
  $headers = @{ "Authorization" = "Bearer $cred" }

  Invoke-WebRequest `
      -Method POST `
      -Headers $headers `
      -ContentType: "application/json; charset=utf-8" `
      -InFile request.json `
      -Uri "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/AGENT_ENGINE_ID/sessions" | Select-Object -Expand Content
  ```

  您應該會收到一個長時間執行的作業，可以透過查詢來檢查工作階段的建立狀態。

  <br />

### 設定工作階段的存留時間（TTL）

所有工作階段都必須有到期時間。您可以在建立或更新工作階段時定義這個到期時間。到期時間經過後，工作階段及其子事件會自動刪除。您可以直接設定到期時間（`expire_time`），或以秒為單位設定存留時間（`ttl`）。如果兩者都未指定，系統會套用預設的 365 天 TTL。

### 存留時間

如果您設定存留時間，伺服器會將新建立工作階段的到期時間計算為 `create_time + ttl`，已更新工作階段則計算為 `update_time + ttl`。

```python
client.sessions.create(
    name=remote_agent.api_resource.name,  # Required
    user_id=USER_ID, # Required
    config={
        # Session will be deleted 10 days after creation time.
        "ttl": f"{24 * 60 * 60 * 10}s"
    }
)
```

### 到期時間

```python
import datetime

client.sessions.create(
    name=remote_agent.api_resource.name,  # Required
    user_id=USER_ID, # Required
    config={
        # Session will be deleted at the provided time (10 days after current time).
        "expire_time": datetime.datetime.now(tz=datetime.timezone.utc) + datetime.timedelta(seconds=24 * 60 * 60 * 10),
    }
)
```

## 取得工作階段

取得與您的 Agent Platform 執行個體相關聯的特定工作階段。

### 主控台

對於已部署的代理程式，您可以使用 Google Cloud 主控台建立工作階段：

1. 在 Google Cloud 主控台中，前往 Agent Platform 的「**Deployments**」頁面。

   [前往 Deployments](https://console.cloud.google.com/agent-platform/runtimes)

   屬於所選專案的 Agent Engine 執行個體會出現在清單中。您可以使用「**篩選器**」欄位，依指定的欄來篩選清單。
2. 按一下您的 Agent Engine 執行個體名稱。

3. 按一下「**Playground**」分頁。

4. 按一下「**Sessions**」分頁。系統會依 ID 列出工作階段。

5. 按一下您要詳細檢視的工作階段。

### Python

```python
session = client.sessions.get(
    name='projects/PROJECT_ID/locations/LOCATION/reasoningEngines/AGENT_ENGINE_ID/sessions/SESSION_ID',  # Required
    user_id=USER_ID, # Required
)
# session.name will correspond to
#   'projects/PROJECT_ID/locations/LOCATION/reasoningEngines/AGENT_ENGINE_ID/sessions/SESSION_ID'
```

### REST


使用任何請求資料之前，請先完成下列替換：

- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：您的專案 ID。
- <var class="edit" scope="LOCATION" translate="no">LOCATION</var>：您建立 Agent Engine 執行個體的區域。
- <var class="edit" scope="AGENT_ENGINE_ID" translate="no">AGENT_ENGINE_ID</var>：您的 Agent Engine 執行個體的資源 ID。
- <var class="edit" scope="SESSION_ID" translate="no">SESSION_ID</var>：您要擷取的工作階段的資源 ID。您可以從建立工作階段時收到的回應中取得工作階段 ID。


HTTP 方法與 URL：

```
GET https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/AGENT_ENGINE_ID/sessions/SESSION_ID
```

如要傳送請求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **注意：**下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以您的使用者帳戶登入 `gcloud` CLI，或是使用會自動登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來檢查目前的有效帳戶。


執行下列指令：

```
curl -X GET \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/AGENT_ENGINE_ID/sessions/SESSION_ID"
```

#### PowerShell

> [!NOTE]
> **注意：**下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來檢查目前的有效帳戶。


執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method GET `
    -Headers $headers `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/AGENT_ENGINE_ID/sessions/SESSION_ID" | Select-Object -Expand Content
```

在回應中，您應該會看到您的工作階段相關資訊。

<br />

## 刪除工作階段

刪除與您的 Agent Platform 執行個體相關聯的工作階段。

### 主控台

對於已部署的代理程式，您可以使用 Google Cloud 主控台刪除與代理程式相關聯的工作階段：

1. 在 Google Cloud 主控台中，前往 Agent Platform 的「**Deployments**」頁面。

   [前往 Deployments](https://console.cloud.google.com/agent-platform/runtimes)

   屬於所選專案的 Agent Engine 執行個體會出現在清單中。您可以使用「**篩選器**」欄位，依指定的欄來篩選清單。
2. 按一下您的 Agent Engine 執行個體名稱。

3. 按一下「**Sessions**」分頁。系統會依 ID 列出工作階段。

4. 按一下您要刪除的工作階段的「**更多動作**」選單（）。

5. 按一下「**刪除**」。

6. 按一下「**刪除工作階段**」。

### Python

```python
client.sessions.delete(name=session.name)
```

### REST


使用任何請求資料之前，請先完成下列替換：

- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：您的專案 ID。
- <var class="edit" scope="LOCATION" translate="no">LOCATION</var>：您要建立 Example Store 執行個體的區域。
- <var class="edit" scope="AGENT_ENGINE_ID" translate="no">AGENT_ENGINE_ID</var>：您的 Agent Engine 執行個體的資源 ID。
- <var class="edit" scope="SESSION_ID" translate="no">SESSION_ID</var>：您要擷取的工作階段的資源 ID。


HTTP 方法與 URL：

```
DELETE https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/AGENT_ENGINE_ID/sessions/SESSION_ID
```

如要傳送請求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **注意：**下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以您的使用者帳戶登入 `gcloud` CLI，或是使用會自動登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來檢查目前的有效帳戶。


執行下列指令：

```
curl -X DELETE \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/AGENT_ENGINE_ID/sessions/SESSION_ID"
```

#### PowerShell

> [!NOTE]
> **注意：**下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來檢查目前的有效帳戶。


執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method DELETE `
    -Headers $headers `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/AGENT_ENGINE_ID/sessions/SESSION_ID" | Select-Object -Expand Content
```

您應該會收到成功的狀態碼（2xx）與空的回應。

<br />

## 列出工作階段中的事件

列出與您的 Agent Platform 執行個體相關聯的工作階段中的事件。

### 主控台

對於已部署的代理程式，您可以使用 Google Cloud 主控台建立工作階段：

1. 在 Google Cloud 主控台中，前往 Agent Platform 的「**Deployments**」頁面。

   [前往 Deployments](https://console.cloud.google.com/agent-platform/runtimes)

   屬於所選專案的 Agent Engine 執行個體會出現在清單中。您可以使用「**篩選器**」欄位，依指定的欄來篩選清單。
2. 按一下您的 Agent Engine 執行個體名稱。

3. 按一下「**Playground**」分頁。

4. 按一下「**Sessions**」分頁。系統會依 ID 列出工作階段。

5. 按一下您要詳細檢視的工作階段。

6. 按一下「**Events**」分頁，查看與工作階段相關聯的事件。

### Python

```python
for session_event in client.sessions.events.list(
    name=session.name,
):
    print(session_event)
```

### REST


使用任何請求資料之前，請先完成下列替換：

- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：您的專案 ID。
- <var class="edit" scope="LOCATION" translate="no">LOCATION</var>：您建立 Agent Engine 執行個體的區域。
- <var class="edit" scope="AGENT_ENGINE_ID" translate="no">AGENT_ENGINE_ID</var>：您的 Agent Engine 執行個體的資源 ID。
- <var class="edit" scope="SESSION_ID" translate="no">SESSION_ID</var>：您要擷取的工作階段的資源 ID。


HTTP 方法與 URL：

```
GET https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/AGENT_ENGINE_ID/sessions/SESSION_ID/events
```

如要傳送請求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **注意：**下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以您的使用者帳戶登入 `gcloud` CLI，或是使用會自動登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來檢查目前的有效帳戶。


執行下列指令：

```
curl -X GET \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/AGENT_ENGINE_ID/sessions/SESSION_ID/events"
```

#### PowerShell

> [!NOTE]
> **注意：**下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來檢查目前的有效帳戶。


執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method GET `
    -Headers $headers `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/AGENT_ENGINE_ID/sessions/SESSION_ID/events" | Select-Object -Expand Content
```

在回應中，您應該會看到與工作階段相關聯的事件清單。

<br />

## 將事件附加到工作階段

將事件附加到與 Agent Platform 執行個體相關聯的工作階段。

### 主控台

對於已部署的代理程式，您可以使用 Google Cloud 主控台建立工作階段：

1. 在 Google Cloud 主控台中，前往 Agent Platform 的「**Deployments**」頁面。

   [前往 Deployments](https://console.cloud.google.com/agent-platform/runtimes)

   屬於所選專案的 Agent Engine 執行個體會出現在清單中。您可以使用「**篩選器**」欄位，依指定的欄來篩選清單。
2. 按一下您的 Agent Engine 執行個體名稱。

3. 按一下「**Playground**」分頁。

4. 按一下「**Sessions**」分頁。系統會依 ID 列出工作階段。

5. 按一下您要詳細檢視的工作階段。

6. 按一下「**Events**」分頁，查看與工作階段相關聯的事件。

7. **輸入訊息**並按下 <kbd>Enter</kbd>，即可將新事件加入工作階段。

### Python

```python
import datetime

client.sessions.events.append(
    name=session.name,
    author="user",                                              # Required.
    invocation_id="1",                                          # Required.
    timestamp=datetime.datetime.now(tz=datetime.timezone.utc),  # Required.
    config={
        "content": {
            "role": "user",
            "parts": [{"text": "hello"}]
        },
    },
)
```

此外，您也可以使用 `raw_event` 欄位，在工作階段事件中加入任意資料。這對於與其他代理程式框架互通，或儲存自訂事件資料很有用。

```python
client.sessions.events.append(
    name=session.name,
    author="user",                                              # Required.
    invocation_id="1",                                          # Required.
    timestamp=datetime.datetime.now(tz=datetime.timezone.utc),  # Required.
    config={
        "raw_event": {
            "content": "hello",
            "custom_field": "custom_value"
        },
    },
)
```

### REST


使用任何請求資料之前，請先完成下列替換：

- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：您的專案 ID。
- <var class="edit" scope="LOCATION" translate="no">LOCATION</var>：您建立 Agent Engine 執行個體的區域。
- <var class="edit" scope="AGENT_ENGINE_ID" translate="no">AGENT_ENGINE_ID</var>：您的 Agent Engine 執行個體的資源 ID。
- <var class="edit" scope="USER_ID" translate="no">USER_ID</var>：您定義的使用者 ID。例如 `sessions-agent`。
- <var class="edit" scope="SESSION_ID" translate="no">SESSION_ID</var>：您定義的工作階段 ID。例如 `my-custom-session`。

  為避免與系統產生的 ID 衝突，指定自訂工作階段 ID 時請遵循下列限制：
  - 如果第一個字元是字母，ID 最長可達 63 個字元。有效字元為小寫字母、數字與連字號（`\[a-z0-9-\]`）。最後一個字元必須是字母或數字。
  - 如果第一個字元是數字，ID 最長可達 9 個字元。有效字元為數字（`\[0-9\]`），且不得有前導零。


  HTTP 方法與 URL：

  ```
  POST https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/AGENT_ENGINE_ID/sessions
  ```


  請求 JSON 主體：

  ```
  {
    "userId": USER_ID
  }

  ```

  如要傳送請求，請選擇下列其中一種方式：

  #### curl

  > [!NOTE]
  > **注意：**下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以您的使用者帳戶登入 `gcloud` CLI，或是使用會自動登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來檢查目前的有效帳戶。


  將請求主體儲存在名為 `request.json` 的檔案中，並執行下列指令：

  ```
  curl -X POST \
       -H "Authorization: Bearer $(gcloud auth print-access-token)" \
       -H "Content-Type: application/json; charset=utf-8" \
       -d @request.json \
       "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/AGENT_ENGINE_ID/sessions"
  ```

  #### PowerShell

  > [!NOTE]
  > **注意：**下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來檢查目前的有效帳戶。


  將請求主體儲存在名為 `request.json` 的檔案中，並執行下列指令：

  ```
  $cred = gcloud auth print-access-token
  $headers = @{ "Authorization" = "Bearer $cred" }

  Invoke-WebRequest `
      -Method POST `
      -Headers $headers `
      -ContentType: "application/json; charset=utf-8" `
      -InFile request.json `
      -Uri "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/AGENT_ENGINE_ID/sessions" | Select-Object -Expand Content
  ```

  您應該會收到一個長時間執行的作業，可以透過查詢來檢查工作階段的建立狀態。

  <br />

## 清理

如要清理本專案使用的所有資源，您可以刪除 Agent Platform 執行個體及其子資源：

```python
remote_agent.delete(force=True)
```
