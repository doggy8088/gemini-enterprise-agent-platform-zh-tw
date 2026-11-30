---
title: "管理修訂版本與流量"
original_title: "Manage revisions and traffic"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/manage-revisions-and-traffic"
lastmod: "2026-11-20T00:25:09+00:00"
---

> [!WARNING]
> **Preview**
>
>
> This feature is subject to the "Pre-GA Offerings Terms" in the General Service Terms section of the [Service Specific Terms](https://cloud.google.com/terms/service-terms#1) Pre-GA features are available "as is" and might have limited support. For more information, see the [launch stage descriptions](https://cloud.google.com/products#product-launch-stages).
>
>
> When you use this feature with AI Agents, the terms applicable to AI Agents in the Agreement apply.

在 Gemini Enterprise Agent Platform 中，您可以為代理程式建立不可變的版本，也就是*修訂版本*（revision）。接著，您可以在不同的使用中修訂版本之間分配流量。流量分配可讓您測試新的修訂版本並逐步提高其流量，也能基於其他目的在修訂版本之間分配流量。

建立修訂版本的功能永遠處於啟用狀態，您不需要開啟
此功能。如需建立修訂版本的資訊，請參閱
[修訂版本與狀態](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/manage-revisions-and-traffic.md.txt#revisions_and_states)。

如果您尚未建立任何修訂版本，您需要先
建立修訂版本，才能如本頁所述查看修訂版本並設定它們之間的流量。

目前，修訂版本與流量分配可透過
[v1beta1 API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1.md.txt) 使用。

本頁說明如何管理代理程式修訂版本與流量分配。

## 修訂版本與狀態

修訂版本是代理程式的快照。當您建立代理程式或更新其[版本化欄位](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/manage-revisions-and-traffic.md.txt#versioned_and_unversioned_fields)時，系統會建立該代理程式的不可變修訂版本。當修訂版本可供查詢時，其狀態為 **Active**（使用中）。請注意，視[流量設定](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/manage-revisions-and-traffic.md.txt#configure-traffic)而定，它不一定會收到任何查詢。當修訂版本被封存時，它會永久停止提供流量且無法還原。封存的修訂版本僅保留供歷史參考。

您可以使用修訂版本的資源名稱來識別它，資源名稱可透過[列出代理程式修訂版本](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/manage-revisions-and-traffic.md.txt#list_agent_revisions)找到。

## 修訂版本上限

> [!IMPORTANT]
> **重要：** Gemini Enterprise Agent Platform 強制規定每個專案每個區域最多 6,000 個修訂版本（`aiplatform.googleapis.com/agent_engine_revisions_per_project_per_region`），每個代理程式最多 950 個修訂版本（`aiplatform.googleapis.com/agent_engine_revisions_per_agent`）。這些上限無法調整。依預設，Gemini Enterprise Agent Platform 會自動移除較舊的修訂版本，協助您維持在這些上限之內。不過，如果沒有足夠符合資格可刪除的修訂版本（例如所有修訂版本都在提供流量），建立新修訂版本的嘗試就會失敗。您也可以手動刪除修訂版本。詳情請參閱[管理修訂版本清理](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/manage-revisions-and-traffic.md.txt#cleanup)。

封存的修訂版本不再占用修訂版本名額。變更 Agent Gateway 繫結會封存每一個既有的修訂版本（請參閱 [Agent Gateway 與修訂版本](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/manage-revisions-and-traffic.md.txt#agent-gateway)），因此變更繫結會釋放配額而非消耗配額。封存的修訂版本仍可刪除。

## 版本化與非版本化欄位

本節列出已部署代理程式的 [ReasoningEngineSpec](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.reasoningEngines.md.txt#ReasoningEngineSpec) 定義中，您可以更新以建立代理程式修訂版本的欄位。

當您更新*版本化欄位*時，系統會建立新的修訂版本。

當您更新*非版本化欄位*，或代理程式定義中*版本化欄位*以外的欄位時，代理程式會在其所有修訂版本中一併更新。

以下是*版本化欄位*：

- [PackageSpec](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.reasoningEngines.md.txt#PackageSpec)
  - `pickleObjectGcsUri`
  - `dependencyFilesGcsUri`
  - `requirementsGcsUri`
  - `pythonVersion`
- [DeploymentSpec](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.reasoningEngines.md.txt#DeploymentSpec)
  - `env[]`
  - `secretEnv[]`
  - `firstPartyImageOverride`
  - `agentServerMode`
  - `pscInterfaceConfig`
  - `minInstances`
  - `maxInstances`
  - `resourceLimits`
  - `containerConcurrency`
- `classMethods[]`
- `agentFramework`
- [SourceCodeSpec](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.reasoningEngines.md.txt#SourceCodeSpec)
  - `source`
  - `languageSpec`
- `identityType`
- `agentCard[]`

## 列出代理程式修訂版本

您可以列出已部署代理程式的所有修訂版本。

若要尋找您代理程式的資源 ID，請參閱[取得代理程式資源 ID](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent.md.txt#resource-identifier)。

### Console

1. 在 Agent Platform 中，前往 **Govern \> Deployments**（治理 \> 部署）。

   [前往 Deployments](https://console.cloud.google.com/agent-platform/runtimes)
2. 點選代理程式的名稱。

3. 選取 **Revisions**（修訂版本）分頁。

4. 頁面頂端會顯示修訂版本的下列資訊：

   1. **Split mode**（分配模式）：可以是「Manual」（手動）或「Latest」（最新）。詳情請參閱「管理流向修訂版本的流量」。
   2. **Active revisions**（使用中修訂版本）：使用中修訂版本的數量與修訂版本總數的比較。
   3. **Latest revision**（最新修訂版本）：最新修訂版本的名稱，以及其接收的流量百分比。
   4. **Primary revision**（主要修訂版本）：主要修訂版本的名稱，它接收大部分流量。
5. 清單會顯示該代理程式的所有修訂版本，並包含下列資訊：

   1. **Name**（名稱）：修訂版本名稱或編號。
   2. **State**（狀態）：修訂版本的狀態。
   3. **Traffic**（流量）：路由至該修訂版本的流量百分比。
   4. **Created**（建立時間）：修訂版本建立的日期與時間。

### Agent Platform SDK

下列程式碼列出指定已部署代理程式的修訂版本記錄。若要列出修訂版本，您必須識別您代理程式的唯一[資源 ID](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent.md.txt#resource-identifier)。

```python
import agentplatform

client = agentplatform.Client(
    project="PROJECT_ID",
    location="LOCATION",
    http_options={"api_version": "v1beta1"},
)

revisions = client.runtimes.revisions.list(
    name="projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID"
)

for revision in revisions:
    print(revision)
```

請將程式碼中的下列變數替換掉：

- `PROJECT_ID`：您的 Google Cloud 專案 ID
- `LOCATION`：支援的區域
- `RESOURCE_ID`：已部署代理程式的資源 ID

<br />

### REST

呼叫 [`reasoningEngineRuntimeRevisions.list`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.runtimeRevisions/list.md.txt) 方法。


使用任何請求資料之前，
請先進行下列替換：

- `PROJECT_ID`：您的 Google Cloud 專案 ID
- `LOCATION`：支援的區域
- `RESOURCE_ID`：已部署代理程式的資源 ID。


HTTP 方法與 URL：

```
GET https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID/runtimeRevisions
```

若要傳送請求，請展開下列其中一個選項：

#### curl（Linux、macOS 或 Cloud Shell）

> [!NOTE]
> **注意：** 下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以您的使用者帳戶登入 `gcloud` CLI，或使用會自動為您登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


執行下列指令：

```
curl -X GET \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID/runtimeRevisions"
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
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID/runtimeRevisions" | Select-Object -Expand Content
```

您應該會收到類似下列的 JSON 回應：

```
{
  "reasoningEngineRuntimeRevisions": [
      {
        "name": "projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID/runtimeRevisions/REVISION_ID",
        "spec": {
          // Revision-specific config attributes (e.g., package specs, requirements)
        },
        "createTime": "2026-05-01T13:26:01Z",
        "state": "ACTIVE"
      }...
    ]
}
```

<br />

## 取得修訂版本的詳情

您可以擷取特定修訂版本的詳情。

### Console

1. 前往 **Govern \> Deployments**（治理 \> 部署）。

   [前往 Deployments](https://console.cloud.google.com/agent-platform/runtimes)
2. 點選代理程式的名稱。

3. 前往 **Revisions**（修訂版本）分頁。

4. 在修訂版本詳情頁面上，點選 **Revision name**（修訂版本名稱）。

5. 此畫面會顯示修訂版本的相關資訊，包括建立時間與狀態。

### Agent Platform SDK

下列程式碼擷取指定已部署代理程式修訂版本的資源詳情：

```python
import agentplatform

client = agentplatform.Client(
    project="PROJECT_ID",
    location="LOCATION",
    http_options={"api_version": "v1beta1"},
)

revision = client.runtimes.revisions.get(
    name="projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID/runtimeRevisions/REVISION_ID"
)

print(revision)
```

請將程式碼中的下列變數替換掉：

- `PROJECT_ID`：您的 Google Cloud 專案 ID
- `LOCATION`：支援的區域
- `RESOURCE_ID`：已部署代理程式的資源 ID
- `REVISION_ID`：特定執行階段修訂版本的唯一 ID

<br />

### REST

呼叫 [`reasoningEngineRuntimeRevisions.get`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.runtimeRevisions/get.md.txt) 方法。


使用任何請求資料之前，
請先進行下列替換：

- `PROJECT_ID`：您的 Google Cloud 專案 ID
- `LOCATION`：支援的區域
- `RESOURCE_ID`：已部署代理程式的資源 ID
- `REVISION_ID`：特定執行階段修訂版本的唯一 ID


HTTP 方法與 URL：

```
GET https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID/runtimeRevisions/REVISION_ID
```

若要傳送請求，請展開下列其中一個選項：

#### curl（Linux、macOS 或 Cloud Shell）

> [!NOTE]
> **注意：** 下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以您的使用者帳戶登入 `gcloud` CLI，或使用會自動為您登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


執行下列指令：

```
curl -X GET \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID/runtimeRevisions/REVISION_ID"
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
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID/runtimeRevisions/REVISION_ID" | Select-Object -Expand Content
```

您應該會收到類似下列的 JSON 回應：

```
{
  "name": "projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID/runtimeRevisions/REVISION_ID",
  "spec": {
    // Revision-specific config attributes (e.g., package specs, requirements)
  },
  "createTime": "2026-05-06T13:05:24Z",
  "state": "ACTIVE"
}
```

<br />

## 設定修訂版本之間的流量分配

您可以管理流量在使用中修訂版本之間的分配方式。請注意，只有導向根 `reasoningEngine` 資源的查詢才會進行流量分配。明確將查詢導向特定修訂版本資源路徑，會繞過流量規則。

流量透過下列兩種方法之一分配：

- **依百分比**：依百分比設定時，指定百分比的流量會流向每個代理程式修訂版本。指定的每個百分比都必須是整數。百分比總和必須等於 100%。即使嚴格來說只有 1 個使用中的修訂版本，您仍可設定流量分配（100% 重新導向至該修訂版本）。
- **流向最新修訂版本**：所有流量都導向最新修訂版本。當新的代理程式修訂版本建立時，流量會自動導向該新修訂版本。

手動分配只能以使用中的修訂版本為目標。指定已封存的修訂版本會傳回 `FAILED_PRECONDITION`：

    Traffic target revision {revision} is not an active revision of this Agent Engine. Update traffic_config to reference only active revisions.

### Console

若要設定流量管理：

1. 前往 **Govern \> Deployments**（治理 \> 部署）。

   [前往 Deployments](https://console.cloud.google.com/agent-platform/runtimes)
2. 點選代理程式的名稱。

3. 前往 **Revisions**（修訂版本）分頁。

4. 在修訂版本詳情頁面上，點選 **Manage traffic**（管理流量）。

5. 在 **Split mode**（分配模式）下，選取下列其中一個選項：

   1. **Manual**（手動）：指定流向每個修訂版本的流量百分比。
   2. **Always latest**（永遠最新）：在此情況下，100% 的流量流向最新（最近建立）的修訂版本。
6. 選取 **Save**（儲存）以儲存您的變更。

### Agent Platform SDK

下列程式碼示範如何設定依百分比的流量分配。

```python
import agentplatform

client = agentplatform.Client(
    project="PROJECT_ID",
    location="LOCATION",
    http_options={"api_version": "v1beta1"},
)

client.runtimes.update(
    name="projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID",
    config={
        "traffic_config": {
            "trafficSplitManual": {
                "targets": [
                    {
                        "runtimeRevisionName": "projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID/runtimeRevisions/REVISION_ID_1",
                        "percent": 50,
                    },
                    {
                        "runtimeRevisionName": "projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID/runtimeRevisions/REVISION_ID_2",
                        "percent": 50,
                    },
                ]
            }
        }
    },
)
```

請將程式碼中的下列變數替換掉：

- `PROJECT_ID`：您的 Google Cloud 專案 ID
- `LOCATION`：支援的區域
- `RESOURCE_ID`：已部署代理程式的資源 ID
- `REVISION_ID_1`：第一個修訂版本的修訂版本 ID
- `REVISION_ID_2`：第二個修訂版本的修訂版本 ID

<br />

### REST

若要設定流量永遠流向最新修訂版本（預設），請以 `traffic_config` 欄位更新 `ReasoningEngine` 資源，並指定 `trafficSplitAlwaysLatest`：

```json
{
  "trafficConfig": {
    "trafficSplitAlwaysLatest": {}
  }
}
```

若要在代理程式的執行階段修訂版本之間分配流量，請以 `traffic_config` 欄位更新 `ReasoningEngine` 資源，並提供流量目標清單及其各自的百分比。下列範例示範如何跨兩個修訂版本設定手動分配。


使用任何請求資料之前，
請先進行下列替換：

- `PROJECT_ID`：您的 Google Cloud 專案 ID
- `LOCATION`：支援的區域
- `RESOURCE_ID`：已部署代理程式的資源 ID
- `REVISION_ID_1`：第一個修訂版本的修訂版本 ID
- `REVISION_ID_2`：第二個修訂版本的修訂版本 ID
- `TRAFFIC_PERCENTAGE_1`：您希望第一個修訂版本的流量百分比
- `TRAFFIC_PERCENTAGE_2`：您希望第二個修訂版本的流量百分比


HTTP 方法與 URL：

```
PATCH https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID?update_mask=traffic_config
```


請求 JSON 主體：

```
{
  "trafficConfig": {
    "trafficSplitManual": {
      "targets": [
          {
            "runtimeRevisionName": "projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID/runtimeRevisions/REVISION_ID_1",
            "percent": TRAFFIC_PERCENTAGE_1
          },
          {
            "runtimeRevisionName": "projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID/runtimeRevisions/REVISION_ID_2",
            "percent": TRAFFIC_PERCENTAGE_2
          }
        ]
      }
    }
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
     "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID?update_mask=traffic_config"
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
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID?update_mask=traffic_config" | Select-Object -Expand Content
```
此請求會啟動長時間執行的操作（LRO）。起初，您會收到標準的操作回應。設定變更完成後，回應會顯示 `done` 並重述您的設定。

```
{
  "name": "projects/PROJECT_ID/locations/LOCATION/operations/OPERATION_ID",
  "done": false
}
```

<br />

## 查詢特定修訂版本

您可以透過 SDK 或 API 查詢特定修訂版本。修訂版本必須處於使用中狀態才能查詢。直接向特定修訂版本發出的查詢會繞過流量分配規則。

> [!NOTE]
> **注意：** 擁有查詢特定修訂版本的權限（\`reasoningEngineRuntimeRevisions.query\`）並不必然授予查詢根代理程式本身的權限。

### Agent Platform SDK

下列程式碼查詢特定的使用中修訂版本：

```python
import agentplatform

client = agentplatform.Client(
    project="PROJECT_ID",
    location="LOCATION",
    http_options={"api_version": "v1beta1"},
)

revision = client.runtimes.revisions.get(
    name="projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID/runtimeRevisions/REVISION_ID"
)

response = revision.query(
    input={"your_input_key": "your_input_value"},
    config={"class_method": "your_class_method"},
)

print(response)
```

請將程式碼中的下列變數替換掉：

- `PROJECT_ID`：您的 Google Cloud 專案 ID
- `LOCATION`：支援的區域
- `RESOURCE_ID`：已部署代理程式的資源 ID
- `REVISION_ID`：特定執行階段修訂版本的唯一 ID

<br />

### REST

呼叫 [`reasoningEngineRuntimeRevisions.query`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.runtimeRevisions/query.md.txt) 方法。


使用任何請求資料之前，
請先進行下列替換：

- `PROJECT_ID`：您的 Google Cloud 專案 ID
- `LOCATION`：支援的區域
- `RESOURCE_ID`：已部署代理程式的資源 ID
- `REVISION_ID`：特定執行階段修訂版本的唯一 ID


HTTP 方法與 URL：

```
POST https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID/runtimeRevisions/REVISION_ID:query
```

若要傳送請求，請展開下列其中一個選項：

#### curl（Linux、macOS 或 Cloud Shell）

> [!NOTE]
> **注意：** 下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以您的使用者帳戶登入 `gcloud` CLI，或使用會自動為您登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，
並執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID/runtimeRevisions/REVISION_ID:query"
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
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID/runtimeRevisions/REVISION_ID:query" | Select-Object -Expand Content
```

<br />

## Agent Gateway 與修訂版本

在代理程式上附加、變更或卸除 Agent Gateway 繫結，會建立新的修訂版本，並**封存**變更前存在的每一個修訂版本。只有新修訂版本保持使用中。此操作不可逆；封存的修訂版本無法還原。

由於變更繫結會封存每一個現有修訂版本，因此只有在所有流量都已位於最新修訂版本時才允許變更。只要設定了任何手動分配，API 就會拒絕變更，即使該分配恰好將 100% 流量放在最新修訂版本上也一樣。拒絕會傳回 `FAILED_PRECONDITION`：

    Changing spec.deployment_spec.agent_gateway_config archives every existing runtime revision, so it is only allowed while all traffic is on the latest revision. Set traffic_config.traffic_split_always_latest, or clear traffic_config, before changing the Agent Gateway configuration.

若要變更使用手動流量分配的代理程式上的閘道：

1. 設定 `traffic_config.traffic_split_always_latest`（或清除 `traffic_config`），切換為永遠最新路由。請參閱[設定修訂版本之間的流量分配](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/manage-revisions-and-traffic.md.txt#configure-traffic)。
2. 變更 `spec.deployment_spec.agent_gateway_config`。這會建立新修訂版本並封存每一個先前的修訂版本。
3. 如果您再次需要手動分配，請以繫結變更後建立的修訂版本來建構。

封存的修訂版本仍可透過 API 存取，其完整的 [ReasoningEngineSpec](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.reasoningEngines.md.txt#ReasoningEngineSpec) 也會保留。若要建立與封存修訂版本等效的新修訂版本，請[取得封存修訂版本的詳情](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/manage-revisions-and-traffic.md.txt#get_the_details_of_a_revision)，並以相同的[版本化欄位](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/manage-revisions-and-traffic.md.txt#versioned_and_unversioned_fields)部署新的修訂版本。重複使用相同的容器映像檔 URI 可重現相同的執行階段；重複使用相同的原始碼位置與類別方法可重現相同的行為。

## 監控修訂版本

透過在記錄中以修訂版本編號作為中繼資料來追蹤，監控修訂版本的活動與問題。如需設定記錄的資訊，請參閱[設定記錄](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/logging.md.txt)。

## 建立新的代理程式修訂版本

若要建立新的修訂版本，您需要更新已部署代理程式的版本化欄位。操作說明請參閱[更新已部署的代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/manage-deployed-agents.md.txt#update)。

如果您更新[版本化欄位](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/manage-revisions-and-traffic.md.txt#versioned_and_unversioned_fields)，系統會自動建立新的修訂版本。如果您更新非版本化欄位，代理程式會在其所有現有修訂版本中更新，而不會建立新的修訂版本。

## 管理修訂版本清理

Gemini Enterprise Agent Platform 會自動移除舊的修訂版本，協助您維持在修訂版本上限之內。您也可以手動刪除修訂版本。

### 自動垃圾回收

依預設，Gemini Enterprise Agent Platform 為所有代理程式啟用自動垃圾回收。您無法停用它。垃圾回收只會在代理程式更新操作中執行；它不會作為背景工作執行。

- **執行時機：** 如果更新操作試圖超過設定的修訂版本上限，Gemini Enterprise Agent Platform 會在同一操作中先刪除最舊的符合資格修訂版本，然後再建立新修訂版本。如果您降低上限，Gemini Enterprise Agent Platform 會立即刪除足夠數量的最舊符合資格修訂版本，以符合新上限。
- **符合資格的修訂版本：** 修訂版本必須符合下列所有條件，才有資格被刪除：
  - 處於 `ACTIVE` 狀態。
  - 未包含在流量設定中（接收 0% 流量）。
- **失敗情況：** 如果沒有足夠符合資格的修訂版本來釋放空間，Gemini Enterprise Agent Platform 會以 `FAILED_PRECONDITION` 錯誤拒絕更新操作。它不會刪除任何修訂版本，也不會建立新的修訂版本。您必須先將修訂版本從流量設定中移除或提高上限，然後再重試。

#### 設定上限

上限由代理程式上的 `revision_garbage_collection_strategy.keep_n_latest.max_revisions` 欄位定義。您可以在建立代理程式時設定此欄位，或之後透過更新請求變更它。

- **新代理程式的預設值：** 100 個修訂版本。
- **現有代理程式的預設值：** 950 個修訂版本。
- **允許範圍：** 1 到 950。0 或更小的值會被拒絕。大於 950 的值會被拒絕，因為 950 是無法提高的硬性配額。

> [!WARNING]
> **警告：** 已刪除的修訂版本無法還原。

### 手動刪除

您可以透過刪除來手動移除代理程式修訂版本。您只能刪除
未在流量管理中處於使用中狀態的修訂版本，因為它們未被設定為
接收流量。請參閱
[設定修訂版本之間的流量分配](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/manage-revisions-and-traffic.md.txt#configure-traffic)，
瞭解如何設定修訂版本是否接收流量。

### Console

若要刪除代理程式的修訂版本：

1. 前往 **Govern \> Deployments**（治理 \> 部署）。

   [前往 Deployments](https://console.cloud.google.com/agent-platform/runtimes)
2. 點選代理程式的名稱。

3. 前往 **Revisions**（修訂版本）分頁。

4. 在修訂版本詳情頁面上，點選 **Revision name**（修訂版本名稱）。

5. 找到要移除的修訂版本所在的列。

6. 點選 **Delete**（刪除，垃圾桶）圖示。

7. 出現提示時，確認刪除該修訂版本。

### Agent Platform SDK

下列程式碼刪除指定的代理程式修訂版本：

```python
import agentplatform

client = agentplatform.Client(
    project="PROJECT_ID",
    location="LOCATION",
    http_options={"api_version": "v1beta1"},
)

client.runtimes.revisions.delete(
    name="projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID/runtimeRevisions/REVISION_ID"
)
```

請將程式碼中的下列變數替換掉：

- `PROJECT_ID`：您的 Google Cloud 專案 ID
- `LOCATION`：支援的區域
- `RESOURCE_ID`：已部署代理程式的資源 ID
- `REVISION_ID`：特定執行階段修訂版本的唯一 ID

<br />

### REST

呼叫 [`reasoningEngineRuntimeRevisions.delete`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.runtimeRevisions/delete.md.txt) 方法。


使用任何請求資料之前，
請先進行下列替換：

- `PROJECT_ID`：您的 Google Cloud 專案 ID
- `LOCATION`：支援的區域
- `RESOURCE_ID`：已部署代理程式的資源 ID
- `REVISION_ID`：特定執行階段修訂版本的唯一 ID


HTTP 方法與 URL：

```
DELETE https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID/runtimeRevisions/REVISION_ID
```

若要傳送請求，請展開下列其中一個選項：

#### curl（Linux、macOS 或 Cloud Shell）

> [!NOTE]
> **注意：** 下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以您的使用者帳戶登入 `gcloud` CLI，或使用會自動為您登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，
並執行下列指令：

```
curl -X DELETE \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID/runtimeRevisions/REVISION_ID"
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
    -Method DELETE `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID/runtimeRevisions/REVISION_ID" | Select-Object -Expand Content
```

<br />
