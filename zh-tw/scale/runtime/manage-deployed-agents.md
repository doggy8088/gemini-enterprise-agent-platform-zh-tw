---
title: "管理已部署的代理程式"
original_title: "Manage deployed agents"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/manage-deployed-agents"
lastmod: "2026-11-20T00:25:09+00:00"
---

Agent Runtime 可讓您管理已部署至平台的代理程式。您可以使用主控台、SDK 或 REST API 列出、取得、更新與刪除已部署的代理程式。

<br />

本文說明如何在 Agent Platform 上管理已部署的代理程式。
如果您要部署新的代理程式，請參閱
[部署代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent.md.txt)。

## 列出已部署的代理程式

列出指定專案與位置的所有已部署代理程式：

### Console

1. 在 Google Cloud 主控台中，前往 Agent Platform 的 **Deployments**（部署）頁面。  

   [前往 Deployments](https://console.cloud.google.com/agent-platform/runtimes)

屬於所選專案的已部署代理程式會出現在清單中
（沒有已部署執行階段的獨立 Memory Bank 執行個體會出現在 **Memory Bank** 頁面）。您可以使用 **Filter**（篩選）欄位，依您指定的欄來篩選清單。

### Agent Platform SDK

```python
import agentplatform

client = agentplatform.Client(  # For service interactions via client.runtimes
    project="PROJECT_ID",
    location="LOCATION",
)

for agent in client.runtimes.list():
    print(agent)
```

若要依 `display_name` 篩選清單：

```python
for agent in client.runtimes.list(
    config={
        "filter": 'display_name="DISPLAY_NAME"',
    },
):
    print(agent)
```

### REST

呼叫 [`reasoningEngines.list`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.reasoningEngines/list.md.txt) 方法。


使用任何請求資料之前，
請先進行下列替換：

- `PROJECT_ID`：您的 GCP 專案 ID
- `LOCATION`：支援的區域


HTTP 方法與 URL：

```
GET https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines
```

若要傳送請求，請展開下列其中一個選項：

#### curl（Linux、macOS 或 Cloud Shell）

> [!NOTE]
> **注意：** 下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以您的使用者帳戶登入 `gcloud` CLI，或使用會自動為您登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


執行下列指令：

```
curl -X GET \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines"
```

#### PowerShell（Windows）

> [!NOTE]
> **注意：** 下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method GET `
    -Headers $headers `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines" | Select-Object -Expand Content
```

您應該會收到成功狀態碼（2xx）與空白回應。

<br />

## 取得已部署的代理程式

每個已部署的代理程式都有唯一的 `RESOURCE_ID` 識別碼。
詳情請參閱[部署代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent.md.txt)。

### Console

1. 在 Google Cloud 主控台中，前往 Agent Platform 的 **Deployments**（部署）頁面。  

   [前往 Deployments](https://console.cloud.google.com/agent-platform/runtimes)

   屬於所選專案的已部署代理程式會出現在清單中。您可以使用 **Filter**（篩選）欄位，依您指定的欄來篩選清單。
2. 點選指定代理程式的名稱。該代理程式的 **Metrics**（指標）頁面隨即開啟。

3. 選用：若要查看代理程式的部署詳情，點選 **Deployment details**（部署詳情）。**Deployment details** 窗格隨即開啟。若要關閉窗格，點選 **Done**（完成）。

4. 選用：若要查看代理程式的 `query` 與 `streamQuery` URL，點選 **API URLs**。**API URLs** 窗格隨即開啟。若要關閉窗格，點選 **Done**（完成）。

### Agent Platform SDK

下列程式碼可讓您取得特定的已部署代理程式：

```python
import agentplatform

client = agentplatform.Client(  # For service interactions via client.runtimes
    project="PROJECT_ID",
    location="LOCATION",
)

remote_agent = client.runtimes.get(
    name="projects/PROJECT_ID_OR_NUMBER/locations/LOCATION/reasoningEngines/RESOURCE_ID"
)
```

### REST

呼叫 [`reasoningEngines.get`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.reasoningEngines/get.md.txt) 方法。


使用任何請求資料之前，
請先進行下列替換：

- `PROJECT_ID`：您的 GCP 專案 ID
- `LOCATION`：支援的區域
- `RESOURCE_ID`：已部署代理程式的資源 ID


HTTP 方法與 URL：

```
GET https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID
```

若要傳送請求，請展開下列其中一個選項：

#### curl（Linux、macOS 或 Cloud Shell）

> [!NOTE]
> **注意：** 下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以您的使用者帳戶登入 `gcloud` CLI，或使用會自動為您登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


執行下列指令：

```
curl -X GET \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID"
```

#### PowerShell（Windows）

> [!NOTE]
> **注意：** 下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method GET `
    -Headers $headers `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID" | Select-Object -Expand Content
```

您應該會收到成功狀態碼（2xx）與空白回應。

<br />

## 更新已部署的代理程式

您可以同時更新已部署代理程式的一或多個欄位，
但至少必須指定一個要更新的欄位。

您可以更新已部署代理程式的非版本化或版本化欄位。如果您更新版本化欄位，將會建立新的修訂版本。如需版本化欄位與管理修訂版本的詳細資訊，請參閱[管理修訂版本與流量](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/manage-revisions-and-traffic.md.txt)。

更新已部署代理程式所需的時間取決於所執行的更新，
但一般而言介於數秒到數分鐘之間。

### Console

1. 在 Google Cloud 主控台中，前往 Agent Platform 的 **Deployments**（部署）頁面。  

   [前往 Deployments](https://console.cloud.google.com/agent-platform/runtimes)
2. 對於您指定的代理程式，點選 **more actions**（更多動作）選單（）。

3. 點選 **Edit**（編輯）。該代理程式的 **Edit** 窗格隨即開啟。

4. 編輯代理程式的 **Display name**（顯示名稱）或 **Description**（說明）。

5. 點選 **Save**（儲存）。

### Agent Platform SDK

若要將已部署的代理程式（對應 `RESOURCE_NAME`）
更新為更新後的代理程式（對應 `UPDATED_AGENT`）：

```python
import agentplatform

client = agentplatform.Client(  # For service interactions via client.runtimes
    project="PROJECT_ID",
    location="LOCATION",
)

client.runtimes.update(
    name=RESOURCE_NAME,                    # Required.
    agent=UPDATED_AGENT,                   # Optional.
    config={                                                # Optional.
        "requirements": REQUIREMENTS,      # Optional.
        "display_name": "DISPLAY_NAME",    # Optional.
        "description": "DESCRIPTION",      # Optional.
        "extra_packages": EXTRA_PACKAGES,  # Optional.
    },
)
```

這些引數與[部署代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent.md.txt)時相同。

### REST

呼叫 [`reasoningEngines.patch`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.reasoningEngines/patch.md.txt) 方法，並提供 `update_mask` 來指定要更新的欄位。


使用任何請求資料之前，
請先進行下列替換：

- `PROJECT_ID`：您的 GCP 專案 ID
- `LOCATION`：支援的區域
- `RESOURCE_ID`：已部署代理程式的資源 ID
- `update_mask`：以逗號分隔的待更新欄位清單


HTTP 方法與 URL：

```
PATCH https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID?update_mask="display_name,description"
```


請求 JSON 主體：

```
{
"displayName": "DISPLAY_NAME",
"description": "DESCRIPTION"
}
```

若要傳送請求，請展開下列其中一個選項：

#### curl（Linux、macOS 或 Cloud Shell）

> [!NOTE]
> **注意：** 下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以您的使用者帳戶登入 `gcloud` CLI，或使用會自動為您登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，
並執行下列指令：

```
curl -X PATCH \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID?update_mask="display_name,description""
```

#### PowerShell（Windows）

> [!NOTE]
> **注意：** 下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，
並執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method PATCH `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID?update_mask="display_name,description"" | Select-Object -Expand Content
```

您應該會收到成功狀態碼（2xx）與空白回應。

<br />

## 為已部署的代理程式設定遙測

如果您在代理程式開發期間[啟用了追蹤](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/tracing.md.txt#write-traces)，
您可以使用 Google Cloud 主控台為已部署的代理程式設定
遙測。

為已啟用遙測的已部署代理程式設定遙測：

1. 在 Google Cloud 主控台中，前往 Agent Platform 的 **Deployments**（部署）頁面。  

   [前往 Deployments](https://console.cloud.google.com/agent-platform/runtimes)

   屬於所選專案的 Agent Platform 執行個體會出現在清單中。您可以使用 **Filter**（篩選）欄位，依您指定的欄來篩選清單。
2. 找到您的 Agent Platform 執行個體所在的列。在 **Telemetry
   configuration**（遙測設定）欄下，點選 **Configure**（設定）。**Service configuration**（服務設定）
   面板隨即開啟。

3. 您可以進行下列設定：

   - **Observability**（可觀測性）：您可以設定下列項目：

     - **Enable instrumentation of OpenTelemetry traces and logs**（啟用 OpenTelemetry 追蹤與記錄的檢測）：若要填充代理程式
       可觀測性資訊主頁與追蹤頁面，將切換開關切換至開啟
       位置。

     - **Enable logging of prompt inputs and response outputs**（啟用提示詞輸入與回應輸出的記錄）：若要收集並
       儲存使用者提示詞與回應的完整內容，將切換開關切換至開啟
       位置。

     如果您的代理程式已停用遙測收集，您需要重新部署
     代理程式，並將 Vertex AI SDK 版本更新至 `>= 1.126.1`，
     才能查看 **Observability** 的設定選項。
   - **Containers**（容器）：為已部署的代理程式設定容器設定：

     - **Scaling**（擴充）：輸入 **Minimum number of instances**（執行個體數量下限）與 **Maximum number
       of instances**（執行個體數量上限）。

     - **Resources**（資源）：為每個容器選取 **Memory**（記憶體）與 **CPU** 的限制。

     - **Container concurrency**（容器並行數）：輸入 **Minimum number of instances**（執行個體數量下限），以設定
       每個容器與代理程式伺服器的並行數。建議值
       為 (2 \* CPU + 1)，預設值為 9。

   - **Access and Permissions**（存取權與權限）：點選 **Manage Permissions in IAM**（在 IAM 中管理權限），管理
     關聯服務帳戶上的代理程式權限。

   - **Deployment details**（部署詳情）：查看代理程式的部署詳情，包括
     **Resource name**（資源名稱）與 **Display name**（顯示名稱）。

   - **Memory bank**：查看並編輯
     [Memory Bank](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank/setup.md.txt#configure-console)
     的 **Generation**（生成）、**Retrieval**（擷取）與 **Retention**（保留）設定。
     編輯需要 `aiplatform.reasoningEngines.update` 權限；
     沒有此權限時，這些設定為唯讀。

4. 點選 **Update**（更新）或 **Close**（關閉）。

## 查看已部署代理程式的指標

對於已部署的代理程式，您可以使用主控台查看代理程式的指標：

1. 在 Google Cloud 主控台中，前往 Agent Platform 的 **Deployments**（部署）頁面。  

   [前往 Deployments](https://console.cloud.google.com/agent-platform/runtimes)

   屬於所選專案的已部署代理程式會出現在清單中。您可以使用 **Filter**（篩選）欄位，依您指定的欄來篩選清單。
2. 點選您代理程式的名稱。所選代理程式的 **Dashboard**（資訊主頁）隨即顯示。

3. 選取下列其中一個 **Dashboard** 分頁：

   - **Overview**（總覽）：查看代理程式指標的摘要資訊主頁，包括
     代理程式延遲、代理程式請求數與代理程式錯誤率。

   - **Models**（模型）：查看代理程式模型的指標資訊主頁，包括
     模型呼叫次數、模型錯誤率與模型 token 用量。

   - **Tools**（工具）：查看代理程式工具的指標資訊主頁，包括
     工具呼叫次數、工具錯誤率與工具延遲。

   - **Usage**（用量）：查看代理程式用量的指標資訊主頁，包括
     依輸入與輸出區分的 token 用量、容器 CPU 配置與容器
     記憶體配置。

   - **Logs**（記錄）：如果您已為代理程式[啟用
     Cloud Logging](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/logging)，可在此查看
     代理程式的記錄。

![Gemini Enterprise Agent Platform 資訊主頁](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/images/agent-engine-dashboard.png)

## 緊急停止與存取權撤銷

當已部署的代理程式出現非預期行為、異常的工具使用，或
涉及安全事件時，您可以終止或重新路由執行階段執行個體來停止其活動，或透過
Agent Gateway 與 Identity and Access Management (IAM) 中的政策控制撤銷其下游存取權。

由於執行階段操作與政策更新的強制執行模式與
傳播時間窗不同，請選擇符合您事件回應
時間要求的控制方式。

### 緊急停止機制與傳播時間

下表比較可用來停止代理程式或
撤銷其存取權的機制、它們對使用中流量的影響，以及預期的
傳播時間：

| 機制 | 對使用中流量與工作階段的影響 | 典型傳播時間 |
|---|---|---|
| **刪除已部署的代理程式**（[`runtimes.delete` 或 `reasoningEngines.delete`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/manage-deployed-agents.md.txt#delete)） | 終止所有執行階段容器執行個體，停止使用中的叫用與串流工作階段（`streamQuery`），並永久使代理程式的 SPIFFE 身分（`principal://...`）失效。 | 刪除操作完成後立即生效（通常為數秒到數分鐘）。 |
| **重新路由修訂版本流量或封存修訂版本**（[`trafficSplitManual` 或 `agent_gateway_config`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/manage-revisions-and-traffic.md.txt#configure-traffic)） | 將傳送至根代理程式端點的流量 100% 移轉至已知的良好使用中修訂版本，或在更新 `spec.deployment_spec.agent_gateway_config` 時封存現有修訂版本。直接向特定使用中修訂版本資源路徑發出的請求會持續，直到該修訂版本被封存或刪除。 | 更新操作完成需數秒到數分鐘。 |
| **在 Agent Gateway 的 Unified Access Policies (UAPs) 中套用拒絕規則**（[`iamEnforcementMode: "ENFORCE"`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap.md.txt)） | 封鎖經由 Agent Gateway 路由的向外工具呼叫、Model Context Protocol (MCP) 請求與代理程式對代理程式呼叫，同時讓執行階段容器保持運作以供檢查。在新的授權檢查時評估；除非重新授權，否則不會強制終止開啟中的串流連線。 | 最終一致：通常在 2 分鐘內生效，但全域傳播可能需要 7 分鐘或更久。群組或 `principalSet` 成員資格更新可能需要數分鐘到數小時才能同步。 |
| **套用 IAM 拒絕政策、撤銷 IAM 角色，或繫結 Principal Access Boundary 政策** | 封鎖代理程式身分或附加的服務帳戶呼叫 Google Cloud API 與資源。在每個 API 請求時評估；不會終止執行階段容器本身。 | 最終一致：通常在 2 分鐘內生效，最長可達 7 分鐘或更久（請參閱[存取權變更傳播](https://docs.cloud.google.com/iam/docs/access-change-propagation.md.txt)）。 |

### 執行緊急停止

若要立即停止已遭入侵或行為異常的代理程式，並防止進一步的
下游動作，請完成下列步驟：

1. **停止使用中的執行階段執行或隔離流量**：
   - **完全終止（緊急停止開關）**：若要立即停止所有執行中的容器並使代理程式的 SPIFFE 身分失效，請使用 Google Cloud 主控台、在 Agent Platform SDK 中使用 `client.runtimes.delete(name="RESOURCE_NAME", force=True)`，或使用 [`reasoningEngines.delete`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.reasoningEngines/delete.md.txt) REST 方法[刪除已部署的代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/manage-deployed-agents.md.txt#delete)。
   - **不刪除代理程式的流量回退**：若要在停止流向故障修訂版本的同時保留代理程式資源與其身分，請以 `trafficSplitManual` 更新代理程式，將根流量的 100% 路由至已知的良好修訂版本，或更新 `spec.deployment_spec.agent_gateway_config` 來封存既有的修訂版本。如果呼叫方直接叫用修訂版本資源路徑，請刪除或封存該特定修訂版本。操作說明請參閱[管理修訂版本與流量](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/manage-revisions-and-traffic.md.txt#configure-traffic)。
2. **撤銷下游工具與資源存取權**：
   - 若要封鎖經由 Agent Gateway 的向外工具與 MCP 伺服器呼叫，請為代理程式的 `principal://` 或 `principalSet://` 識別碼在繫結至閘道的 UAP 中加入 `DENY` 規則，並確認 `iamEnforcementMode` 已設為 `"ENFORCE"`。操作說明請參閱[設定 IAM 政策以治理代理程式存取](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap.md.txt)。
   - 若要封鎖直接的 Google Cloud API 呼叫，請撤銷授予代理程式身分或其自訂服務帳戶的 IAM 角色，或附加 [IAM 拒絕政策](https://docs.cloud.google.com/iam/docs/deny-overview.md.txt)或 [Principal Access Boundary 政策](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/agent-identity.md.txt#restrict-access-pab)。
3. **考量傳播時間窗並驗證遏制成效**：
   - 當代理程式正在積極執行非預期的工具呼叫時，不要只依賴 IAM 或 UAP 政策更新。政策變更需要 2 到 7 分鐘（`principalSet` 更新則更久）才能全域傳播。請務必將政策撤銷與執行階段刪除或修訂版本流量重新路由搭配使用，以達到立即停止的效果。
   - 透過查詢 Cloud Logging 中的 `is_agentic=true` 與 `networkservices.googleapis.com/gateway_requests` 拒絕記錄，確認代理程式活動已停止。如需記錄擷取與安全發現延遲的詳情，請參閱[稽核代理程式動作](https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/observability/overview.md.txt#auditing-agent-actions)與[監控通過 Agent Gateway 的流量](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/monitor-agent-gateway.md.txt#propagation-and-log-latency)。

## 刪除已部署的代理程式

從 Agent Runtime 託管執行階段刪除已部署的代理程式。刪除
代理程式執行階段會使其代理程式身分失效。任何授予該主體權限的 IAM
Unified Access Policy (UAP)
仍會在其規則中保留該已失效的主體。此外，政策繫結
仍保持有效。若要移除已失效的主體，請更新
UAP，將該主體從其規則中移除。如果
政策不再包含任何使用中的主體，請刪除政策繫結。

### Console

1. 在 Google Cloud 主控台中，前往 Agent Platform 的 **Deployments**（部署）頁面。  

   [前往 Deployments](https://console.cloud.google.com/agent-platform/runtimes)
2. 對於您指定的代理程式，點選 **more actions**（更多動作）選單（）。

3. 點選 **Delete**（刪除）。

4. 點選 **Delete agent**（刪除代理程式）。

### Agent Platform SDK

如果您已經有[已部署代理程式的現有執行個體](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/manage-deployed-agents.md.txt#get)
（即 `remote_agent`），您可以執行下列指令：

```python
remote_agent.delete(
    force=True, # Optional, if the agent has resources (e.g. sessions, memory)
)
```

或者，您可以呼叫 `runtimes.delete()`，以下列方式刪除對應
`RESOURCE_NAME` 的已部署代理程式：

```python
import agentplatform

client = agentplatform.Client(  # For service interactions via client.runtimes
    project="PROJECT_ID",
    location="LOCATION",
)

client.runtimes.delete(
    name=RESOURCE_NAME,
    force=True, # Optional, if the agent has resources (e.g. sessions, memory)
)
```

### REST

呼叫 [`reasoningEngines.delete`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.reasoningEngines/delete.md.txt) 方法。


使用任何請求資料之前，
請先進行下列替換：

- `PROJECT_ID`：您的 GCP 專案 ID
- `LOCATION`：支援的區域
- `RESOURCE_ID`：已部署代理程式的資源 ID


HTTP 方法與 URL：

```
DELETE https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID
```

若要傳送請求，請展開下列其中一個選項：

#### curl（Linux、macOS 或 Cloud Shell）

> [!NOTE]
> **注意：** 下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以您的使用者帳戶登入 `gcloud` CLI，或使用會自動為您登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


執行下列指令：

```
curl -X DELETE \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID"
```

#### PowerShell（Windows）

> [!NOTE]
> **注意：** 下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method DELETE `
    -Headers $headers `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID" | Select-Object -Expand Content
```

您應該會收到成功狀態碼（2xx）與空白回應。

<br />

## 後續步驟

Guide

### [使用代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-an-agent.md.txt)


透過 Agent Platform Runtime 使用代理程式。
