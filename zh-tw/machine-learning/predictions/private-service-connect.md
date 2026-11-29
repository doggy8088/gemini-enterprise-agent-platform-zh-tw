---
title: "Private Service Connect"
original_title: "Private Service Connect"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/private-service-connect"
lastmod: "2026-11-20T00:25:16+00:00"
---

本頁資訊適用於自訂訓練模型與
AutoML 模型。如需瞭解 Model Garden 部署方式，請參閱
[在 Model Garden 中使用模型](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/model-garden/use-models#deploy_a_model_to_a_private_endpoint)。

Private Service Connect 可讓您部署自訂訓練的
Gemini Enterprise Agent Platform 模型，並在不需要公開 IP 位址、公開網際網路存取權或
明確對等的內部 IP 位址範圍的情況下，安全地向多個取用端專案與 VPC 網路
提供線上推論服務。

建議您在符合下列需求的線上推論使用情境中使用 Private Service Connect：

- 需要私密且安全的連線
- 需要低延遲
- 不需要公開存取

> [!NOTE]
> **注意：** 微調的 Gemini 模型只能部署至共用公開端點，不能部署至 Private Service Connect 端點。

Private Service Connect 會使用您
VPC 網路中的轉送規則，將流量單向傳送至
Agent Platform 線上推論服務。轉送規則會連接至
[服務附加元件](https://docs.cloud.google.com/vpc/docs/private-service-connect.md.txt#service-attachments)，
將 Agent Platform 服務公開給您的 VPC 網路。
如需更多資訊，請參閱[透過
Private Service Connect 存取 Agent Platform 服務簡介](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/psc-endpoints)。
如要進一步瞭解如何設定 Private Service Connect，請參閱
Virtual Private Cloud (VPC) 文件中的
[Private Service Connect 總覽](https://docs.cloud.google.com/vpc/docs/private-service-connect.md.txt)。

專用私密端點同時支援 HTTP 與 gRPC 通訊協定。對於 gRPC
請求，必須加入 x-vertex-ai-endpoint-id 標頭，才能正確
識別端點。支援下列 API：

- Predict
- RawPredict
- StreamRawPredict
- Chat Completion（僅限 Model Garden）

您可以使用 Agent Platform Python SDK 將線上推論請求傳送至專用私密端點。詳情請參閱
[取得線上推論](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/private-service-connect.md.txt#get-online-inferences)。

## 必要的角色


如要取得建立 Private Service Connect 端點所需
的權限，

請要求管理員在您的專案上授予您
[Agent Platform 使用者](https://docs.cloud.google.com/iam/docs/roles-permissions/aiplatform.md.txt#aiplatform.user)（`roles/aiplatform.user`）IAM 角色。


如需瞭解如何授予角色，請參閱[管理專案、資料夾與機構的存取權](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access.md.txt)。


這個預先定義的角色包含
`aiplatform.endpoints.create`
權限，
建立 Private Service Connect 端點
需要此權限。


您或許也可以透過[自訂角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles.md.txt)或
其他[預先定義的角色](https://docs.cloud.google.com/iam/docs/roles-overview.md.txt#predefined)取得
這項權限。

如需瞭解 Gemini Enterprise Agent Platform 角色與權限的相關資訊，請參閱
[使用 IAM 進行 Agent Platform 存取控制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/access-control.md.txt)與
[Gemini Enterprise Agent Platform IAM 權限](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/iam-permissions.md.txt)。

## 建立線上推論端點

請使用下列其中一種方法建立啟用
Private Service Connect 的線上推論端點。

Private Service Connect 端點的預設請求逾時為 10 分鐘。
在 Agent Platform Python SDK 中，您可以選擇指定不同的請求
逾時，方法是指定新的
[`inference_timeout`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints.md.txt#ClientConnectionConfig)
值，如下列範例所示。逾時值上限為
3600 秒（1 小時）。

### Console

1. 在 Google Cloud console 的 Agent Platform 中，前往
   **線上預測**頁面。

   [前往線上預測](https://console.cloud.google.com/agent-platform/online-prediction/endpoints)
2. 按一下**建立**。

3. 提供端點的顯示名稱。

4. 選取**私密**。

5. 選取 **Private Service Connect**。

6. 按一下**選取專案 ID**。

7. 選取要加入端點許可清單的專案。

8. 按一下**繼續**。

9. 選擇您的模型規格。如需更多資訊，請參閱
   [將模型部署至端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/deployment.md.txt)。

10. 按一下**建立**以建立端點並將模型部署至端點。

11. 記下回應中的端點 ID。

### API

<br />

<br />


### REST


在代入任何請求資料之前，
請先進行下列替換：

- <var translate="no">`VERTEX_AI_PROJECT_ID`</var>：建立線上預測端點的 Google Cloud 專案 ID。
- <var translate="no">`REGION`</var>：您使用 Gemini Enterprise Agent Platform 的區域。
- <var translate="no">`VERTEX_AI_ENDPOINT_NAME`</var>：線上預測端點的顯示名稱。
- <var translate="no">`ALLOWED_PROJECTS`</var>：以逗號分隔的 Google Cloud 專案 ID 清單，每個 ID 都以引號括住，例如 `["PROJECTID1", "PROJECTID2"]`。如果某個專案不在此清單中，您將無法從該專案向 Agent Platform 端點傳送預測請求。請務必將 <var translate="no">VERTEX_AI_PROJECT_ID</var> 加入此清單，這樣您才能從端點所在的同一個專案呼叫端點。
- <var translate="no">INFERENCE_TIMEOUT_SECS</var>：（選用）選用 `inferenceTimeout` 欄位中的秒數。


HTTP 方法與網址：

```
POST https://REGION-aiplatform.googleapis.com/v1/projects/VERTEX_AI_PROJECT_ID/locations/REGION/endpoints
```


請求 JSON 主體：

```
{
  "displayName": "VERTEX_AI_ENDPOINT_NAME",
  "privateServiceConnectConfig": {
    "enablePrivateServiceConnect": true,
    "projectAllowlist": ["ALLOWED_PROJECTS"]
  },
  "clientConnectionConfig": {
    "inferenceTimeout": "INFERENCE_TIMEOUT_SECSs"
  }
}
```

如要傳送請求，請展開下列其中一個選項：

#### curl (Linux, macOS, or Cloud Shell)

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 登入 `gcloud` CLI，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)（會自動為您登入 `gcloud` CLI）。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來查看目前啟用的帳戶。


請將請求主體儲存為名為 `request.json` 的檔案，
然後執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://REGION-aiplatform.googleapis.com/v1/projects/VERTEX_AI_PROJECT_ID/locations/REGION/endpoints"
```

#### PowerShell (Windows)

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來查看目前啟用的帳戶。


請將請求主體儲存為名為 `request.json` 的檔案，
然後執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://REGION-aiplatform.googleapis.com/v1/projects/VERTEX_AI_PROJECT_ID/locations/REGION/endpoints" | Select-Object -Expand Content
```

您應該會收到類似下列的 JSON 回應：

```
{
  "name": "projects/VERTEX_AI_PROJECT_NUMBER/locations/REGION/endpoints/ENDPOINT_ID/operations/OPERATION_ID",
  "metadata": {
    "@type": "type.googleapis.com/google.cloud.aiplatform.v1.CreateEndpointOperationMetadata",
    "genericMetadata": {
      "createTime": "2020-11-05T17:45:42.812656Z",
      "updateTime": "2020-11-05T17:45:42.812656Z"
    }
  }
}
```
記下 `ENDPOINT_ID`。

### Python


開始嘗試此範例之前，請先依照
[使用用戶端程式庫的 Agent Platform 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries)
中的 Python 設定指示操作。


如要向 Agent Platform 進行驗證，請設定應用程式預設憑證。
如需更多資訊，請參閱

[為本機開發環境設定驗證](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt)。

請進行下列替換：

- <var translate="no">`VERTEX_AI_PROJECT_ID`</var>：建立線上推論端點的 Google Cloud 專案 ID
- <var translate="no">`REGION`</var>：您使用 Gemini Enterprise Agent Platform 的區域
- <var translate="no">`VERTEX_AI_ENDPOINT_NAME`</var>：線上推論端點的顯示名稱
- <var translate="no">`ALLOWED_PROJECTS`</var>：以逗號分隔的 Google Cloud 專案 ID 清單，每個 ID 都以引號括住。例如 `["PROJECTID1", "PROJECTID2"]`。如果某個專案不在此清單中，您將無法從該專案向 Agent Platform 端點傳送推論請求。請務必將 <var translate="no">VERTEX_AI_PROJECT_ID</var> 加入此清單，這樣您才能從端點所在的同一個專案呼叫端點。
- <var translate="no">`INFERENCE_TIMEOUT_SECS`</var>：（選用）選用 [`inference_timeout`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.Endpoint.md.txt#google_cloud_aiplatform_Endpoint_create) 值中的秒數。

```python
PROJECT_ID = "VERTEX_AI_PROJECT_ID"
REGION = "REGION"
VERTEX_AI_ENDPOINT_NAME = "VERTEX_AI_ENDPOINT_NAME"
INFERENCE_TIMEOUT_SECS = "INFERENCE_TIMEOUT_SECS"

from google.cloud import aiplatform

aiplatform.init(project=PROJECT_ID, location=REGION)

# Create the forwarding rule in the consumer project
psc_endpoint = aiplatform.PrivateEndpoint.create(
display_name=VERTEX_AI_ENDPOINT_NAME,
project=PROJECT_ID,
location=REGION,
private_service_connect_config=aiplatform.PrivateEndpoint.PrivateServiceConnectConfig(
    project_allowlist=["ALLOWED_PROJECTS"],
    ),
inference_timeout=INFERENCE_TIMEOUT_SECS,
)
```

記下傳回的端點 URI 結尾處的 <var translate="no">`ENDPOINT_ID`</var>：

```python
INFO:google.cloud.aiplatform.models:To use this PrivateEndpoint in another session:
INFO:google.cloud.aiplatform.models:endpoint = aiplatform.PrivateEndpoint('projects/VERTEX_AI_PROJECT_ID/locations/REGION/endpoints/ENDPOINT_ID')
```

<br />

<br />

## 使用 PSC 自動化建立線上推論端點

線上推論與
[服務連線自動化](https://docs.cloud.google.com/vpc/docs/about-service-connectivity-automation.md.txt)
整合，可讓您使用 PSC 自動化設定推論端點。這項功能可自動建立 PSC 端點，簡化
流程，對於缺乏在專案中建立轉送規則等網路資源權限的 ML 開發人員尤其有幫助。

首先，您的網路管理員必須建立[服務連線
政策](https://docs.cloud.google.com/vpc/docs/about-service-connection-policies)。這項政策是每個專案與網路的一次性
設定，可讓
Gemini Enterprise Agent Platform（服務類別 `gcp-vertexai`）在您的專案與網路中產生 PSC 端點。

接著，您可以使用 PSC 自動化設定建立端點，然後
部署模型。部署完成後，相關的 PSC 端點
資訊可在端點中找到。

### 限制

- PSC 自動化設定適用每區域 500 個端點的上限。
- 當端點上沒有已部署或正在部署的模型時，PSC 自動化結果會遭到清除。清理後再次部署模型時，新的自動化結果會使用不同的 IP 位址與轉送規則。

### 建立服務連線政策

您必須是網路管理員才能建立
[服務連線政策](https://docs.cloud.google.com/vpc/docs/about-service-connection-policies.md.txt)。
服務連線政策是讓 Agent Platform
在您的網路中建立 PSC 端點的必要條件。如果沒有有效的政策，自動化
會失敗並傳回 `CONNECTION_POLICY_MISSING` 錯誤。

1. 建立您的服務連線政策。

   - <var translate="no">POLICY_NAME</var>：您為政策指定的名稱。
   - <var translate="no">PROJECT_ID</var>：您建立 Gemini Enterprise Agent Platform 資源的服務專案 ID。

   - <var translate="no">VPC_PROJECT</var>：用戶端 VPC 所在的專案 ID。
     對於單一 VPC 設定，此值與 `$PROJECT` 相同。對於
     共用 VPC 設定，此值為 VPC 主專案。

   - <var translate="no">NETWORK_NAME</var>：要部署至的網路名稱。

   - <var translate="no">REGION</var>：網路的區域。

   - <var translate="no">PSC_SUBNETS</var>：要使用的 Private Service Connect
     子網路。

   ```bash
   gcloud network-connectivity service-connection-policies create POLICY_NAME \
       --project=VPC_PROJECT \
       --network=projects/PROJECT_ID/global/networks/NETWORK_NAME \
       --service-class=gcp-vertexai --region=REGION --subnets=PSC_SUBNETS
   ```
2. 查看您的服務連線政策。

   ```
   gcloud network-connectivity service-connection-policies list \
       --project=VPC_PROJECT --region=REGION
   ```

   對於單一 VPC 設定，範例如下：

   ```
       gcloud network-connectivity service-connection-policies create test-policy \
           --network=default \
           --project=YOUR_PROJECT_ID \
           --region=us-central1 \
           --service-class=gcp-vertexai \
           --subnets=default \
           --psc-connection-limit=500 \
           --description=test
   ```

### 使用 PSC 自動化設定建立線上推論端點

在 `PSCAutomationConfig` 中，請確認 `projectId` 位於
許可清單中。

### REST


在代入任何請求資料之前，
請先進行下列替換：

- <var translate="no">REGION</var>：您使用 Agent Platform 的區域。
- <var translate="no">VERTEX_AI_PROJECT_ID</var>：建立線上推論端點的 Google Cloud 專案 ID。
- <var translate="no">VERTEX_AI_ENDPOINT_NAME</var>：線上預測端點的顯示名稱。
- <var translate="no">NETWORK_NAME</var>：完整資源名稱，包含專案 ID，而非專案編號。


HTTP 方法與網址：

```
POST https://REGION-aiplatform.googleapis.com/v1/projects/VERTEX_AI_PROJECT_ID/locations/REGION/endpoints
```


請求 JSON 主體：

```
{
  {
    displayName: "VERTEX_AI_ENDPOINT_NAME",
    privateServiceConnectConfig: {
      enablePrivateServiceConnect: true,
      projectAllowlist: ["VERTEX_AI_PROJECT_ID"],
      pscAutomationConfigs: [
        { "project_id": "VERTEX_AI_PROJECT_ID", "network": "projects/VERTEX_AI_PROJECT_ID/global/networks/NETWORK_NAME" },
      ],
    },
  },
```

如要傳送請求，請展開下列其中一個選項：

#### curl (Linux, macOS, or Cloud Shell)

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 登入 `gcloud` CLI，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)（會自動為您登入 `gcloud` CLI）。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來查看目前啟用的帳戶。


請將請求主體儲存為名為 `request.json` 的檔案，
然後執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://REGION-aiplatform.googleapis.com/v1/projects/VERTEX_AI_PROJECT_ID/locations/REGION/endpoints"
```

#### PowerShell (Windows)

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來查看目前啟用的帳戶。


請將請求主體儲存為名為 `request.json` 的檔案，
然後執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://REGION-aiplatform.googleapis.com/v1/projects/VERTEX_AI_PROJECT_ID/locations/REGION/endpoints" | Select-Object -Expand Content
```

您應該會收到類似下列的 JSON 回應：

```
{
  "name": "projects/VERTEX_AI_PROJECT_NUMBER/locations/REGION/endpoints/ENDPOINT_ID/operations/OPERATION_ID",
  "metadata": {
    "@type": "type.googleapis.com/google.cloud.aiplatform.v1.CreateEndpointOperationMetadata",
    "genericMetadata": {
      "createTime": "2020-11-05T17:45:42.812656Z",
      "updateTime": "2020-11-05T17:45:42.812656Z"
    }
  }
}
```
記下 `ENDPOINT_ID`。

### Python


開始嘗試此範例之前，請先依照
[使用用戶端程式庫的 Agent Platform 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries)
中的 Python 設定指示操作。


如要向 Agent Platform 進行驗證，請設定應用程式預設憑證。
如需更多資訊，請參閱

[為本機開發環境設定驗證](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt)。

請進行下列替換：

- <var translate="no">`VERTEX_AI_PROJECT_ID`</var>：建立線上推論端點的 Google Cloud 專案 ID
- <var translate="no">`REGION`</var>：您使用 Gemini Enterprise Agent Platform 的區域
- <var translate="no">`VERTEX_AI_ENDPOINT_NAME`</var>：線上推論端點的顯示名稱
- <var translate="no">`NETWORK_NAME`</var>：完整資源名稱，包含專案 ID，而非專案編號。

```python
PROJECT_ID = "VERTEX_AI_PROJECT_ID"
REGION = "REGION"
VERTEX_AI_ENDPOINT_NAME = "VERTEX_AI_ENDPOINT_NAME"

from google.cloud import aiplatform

aiplatform.init(project=PROJECT_ID, location=REGION)

config =
aiplatform.compat.types.service_networking.PrivateServiceConnectConfig(
        enable_private_service_connect=True,
        project_allowlist="VERTEX_AI_PROJECT_ID"
        psc_automation_configs=[
            aiplatform.compat.types.service_networking.PSCAutomationConfig(
                project_id="VERTEX_AI_PROJECT_ID"
network=projects/"VERTEX_AI_PROJECT_ID"/global/networks/"NETWORK_NAME",
            )
        ]
    )
psc_endpoint = aiplatform.PrivateEndpoint.create(
     display_name="VERTEX_AI_ENDPOINT_NAME"
     private_service_connect_config=config,
)

```

## 部署模型

建立啟用
Private Service Connect 的線上推論端點後，請按照
[將模型部署至端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/deployment.md.txt#deploy_a_model_to_an_endpoint)
中概述的步驟將模型部署至端點。

## 手動建立 PSC 端點

如要手動將 VPC 網路連接至線上推論端點，
您必須取得服務附加元件 URI、建立轉送規則，
並取得內部 IP 位址。

### 取得服務附加元件 URI

部署模型時，系統會為線上
推論端點建立服務附加元件。此服務附加元件代表
公開給您 VPC 網路的
Agent Platform 線上推論服務。請執行
[`gcloud ai endpoints describe` 指令](https://docs.cloud.google.com/sdk/gcloud/reference/ai/endpoints/describe.md.txt)
來取得服務附加元件 URI。

1. 僅從端點詳細資料中列出 `serviceAttachment` 值：

   ```bash
   gcloud ai endpoints describe ENDPOINT_ID \
   --project=VERTEX_AI_PROJECT_ID \
   --region=REGION \
   | grep -i serviceAttachment
   ```

   請進行下列替換：
   - <var translate="no">`ENDPOINT_ID`</var>：您的線上推論端點 ID
   - <var translate="no">`VERTEX_AI_PROJECT_ID`</var>：建立線上推論端點的 Google Cloud 專案 ID
   - <var translate="no">`REGION`</var>：此請求的區域

   輸出內容類似下列：

       serviceAttachment: projects/ac74a9f84c2e5f2a1-tp/regions/us-central1/serviceAttachments/gkedpm-c6e6a854a634dc99472bb802f503c1

2. 記下 `serviceAttachment` 欄位中的整個字串。這是
   服務附加元件 URI。

### 建立轉送規則

您可以保留內部 IP 位址，並
使用該位址[建立轉送規則](https://docs.cloud.google.com/vpc/docs/configure-private-service-connect-services.md.txt#create-endpoint)。如要建立轉送規則，您需要
前一個步驟中的服務附加元件 URI。

1. 如要為轉送規則保留內部 IP 位址，請使用
   [`gcloud compute addresses create` 指令](https://docs.cloud.google.com/sdk/gcloud/reference/compute/addresses/create.md.txt)：

   ```bash
   gcloud compute addresses create ADDRESS_NAME \
   --project=VPC_PROJECT_ID \
   --region=REGION \
   --subnet=SUBNETWORK \
   --addresses=INTERNAL_IP_ADDRESS
   ```

   請進行下列替換：
   - <var translate="no">`ADDRESS_NAME`</var>：內部 IP 位址的名稱
   - <var translate="no">`VPC_PROJECT_ID`</var>：代管 VPC 網路的 Google Cloud 專案 ID。如果您的線上推論端點與 Private Service Connect 轉送規則代管在同一個專案中，請將此參數設為 `VERTEX_AI_PROJECT_ID`。
   - <var translate="no">`REGION`</var>：要建立 Private Service Connect 轉送規則的 Google Cloud 區域
   - <var translate="no">`SUBNETWORK`</var>：包含 IP 位址的 VPC 子網路名稱
   - <var translate="no">`INTERNAL_IP_ADDRESS`</var>：要
     保留的內部 IP 位址。此參數為選用。

     - 如果指定此參數，IP 位址必須位於子網路的主要 IP 位址範圍內。IP 位址可以是 [RFC 1918](https://datatracker.ietf.org/doc/html/rfc1918) 位址，或是使用非 RFC 範圍的子網路。
     - 如果省略此參數，系統會自動配置內部 IP 位址。
     - 如需更多資訊，請參閱[保留新的靜態內部 IPv4 或 IPv6 位址](https://docs.cloud.google.com/vpc/docs/reserve-static-internal-ip-address.md.txt#reservenewip)。
2. 如要確認 IP 位址已保留，請使用
   [`gcloud compute addresses list` 指令](https://docs.cloud.google.com/sdk/gcloud/reference/compute/addresses/list.md.txt)：

   ```bash
   gcloud compute addresses list --filter="name=(ADDRESS_NAME)" \
   --project=VPC_PROJECT_ID
   ```

   在回應中，確認 IP 位址出現 `RESERVED` 狀態。
3. 如要建立轉送規則並將其指向
   線上推論服務附加元件，請使用
   [`gcloud compute forwarding-rules create` 指令](https://docs.cloud.google.com/sdk/gcloud/reference/compute/forwarding-rules/create.md.txt)：

   ```bash
   gcloud compute forwarding-rules create PSC_FORWARDING_RULE_NAME \
       --address=ADDRESS_NAME \
       --project=VPC_PROJECT_ID \
       --region=REGION \
       --network=VPC_NETWORK_NAME \
       --target-service-attachment=SERVICE_ATTACHMENT_URI
   ```

   請進行下列替換：
   - <var translate="no">`PSC_FORWARDING_RULE_NAME`</var>：轉送規則的名稱
   - <var translate="no">`VPC_NETWORK_NAME`</var>：要建立端點的 VPC 網路名稱
   - <var translate="no">`SERVICE_ATTACHMENT_URI`</var>：您先前記下的服務附加元件
4. 如要確認服務附加元件接受端點，請使用
   [`gcloud compute forwarding-rules describe` 指令](https://docs.cloud.google.com/sdk/gcloud/reference/compute/forwarding-rules/describe.md.txt)：

   ```bash
   gcloud compute forwarding-rules describe PSC_FORWARDING_RULE_NAME \
   --project=VPC_PROJECT_ID \
   --region=REGION
   ```

   在回應中，確認 `pscConnectionStatus` 欄位中出現 `ACCEPTED` 狀態。

### 取得內部 IP 位址

如果您在建立轉送規則時未指定 `INTERNAL_IP_ADDRESS` 的值，可以使用
[`gcloud compute forwarding-rules describe` 指令](https://docs.cloud.google.com/sdk/gcloud/reference/compute/forwarding-rules/describe.md.txt)
取得自動配置的位址：

```bash
gcloud compute forwarding-rules describe PSC_FORWARDING_RULE_NAME \
--project=VERTEX_AI_PROJECT_ID \
--region=REGION \
| grep -i IPAddress
```

請進行下列替換：

- <var translate="no">`VERTEX_AI_PROJECT_ID`</var>：您的專案 ID
- <var translate="no">`REGION`</var>：此請求的區域名稱

## 選用：從 PSC 自動化結果取得 PSC 端點

您可以從推論
端點取得產生的 IP 位址與轉送規則。範例如下：

```bash
"privateServiceConnectConfig": {
  "enablePrivateServiceConnect": true,
  "projectAllowlist": [
    "your-project-id",
  ],
  "pscAutomationConfigs": [
    {
      "projectId": "your-project-id",
      "network": "projects/your-project-id/global/networks/default",
      "ipAddress": "10.128.15.209",
      "forwardingRule": "https://www.googleapis.com/compute/v1/projects/your-project-id/regions/us-central1/forwardingRules/sca-auto-fr-47b0d6a4-eaff-444b-95e6-e4dc1d10101e",
      "state": "PSC_AUTOMATION_STATE_SUCCESSFUL"
    },
  ]
}
```

以下是一些錯誤處理詳細資訊。

- 自動化失敗不會影響模型部署的結果。
- 作業的成功或失敗會以狀態表示。
  - 如果成功，系統會顯示 IP 位址與轉送規則。
  - 如果不成功，系統會顯示錯誤訊息。
- 當端點上沒有已部署或正在部署的模型時，自動化設定會遭到移除。這會導致稍後部署模型時 IP 位址與轉送規則變更。
- 失敗的自動化不會復原。如果失敗，您仍可手動建立 PSC 端點，請參閱[手動建立 PSC 端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/private-service-connect.md.txt#create-psc-endpoint-manually)。

## 取得線上推論

從啟用 Private Service Connect 的端點取得線上推論
與從公開端點[取得線上推論](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/get-online-predictions.md.txt)
類似，但有下列注意事項：

- 請求必須從建立線上推論端點時在 `projectAllowlist` 中指定的專案傳送。
- 如果未啟用[全域存取](https://cloud.google.com/blog/products/networking/access-managed-services-globally-with-private-service-connect)，請求必須從相同區域傳送。
- 由於 Private Service Connect 端點使用的內部 IP 位址僅可在您的 VPC 網路內路由，因此您無法直接從公開或外部網路（例如未連線的本機開發人員電腦或預設 Cloud Shell 工作階段）傳送請求。如要從本機或外部網路傳送請求，請使用下列其中一種方法，將流量路由至取用端 VPC 網路：
  - 設定混合式網路連線，例如 Cloud VPN 或 Cloud Interconnect，且該連線終止於與端點相同的 VPC 網路。如需混合式路由、DNS、子網路公告與防火牆需求，請參閱[從混合式網路存取端點](https://docs.cloud.google.com/vpc/docs/configure-private-service-connect-services.md.txt#on-premises)與[部署注意事項](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/psc-endpoints.md.txt#deployment-considerations)。
  - 透過部署在取用端 VPC 網路內的中繼 Proxy 或堡壘主機（例如 Compute Engine VM 執行個體）路由請求。
  - 設定具有 [Private Service Connect Network Endpoint Group (NEG) 後端](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/private-service-connect.md.txt#custom-certificate-support-tls)的外部區域應用程式負載平衡器。
- 有兩個開啟的連接埠：443（使用自我簽署憑證的 TLS）與 80（不使用 TLS）。兩個連接埠都支援 HTTP 與 gRPC。所有流量都保留在您的私密網路中，不會經過公開網際網路。
- 最佳做法是使用從 Gemini Enterprise Agent Platform 線上推論取得的自我簽署憑證來使用 HTTPS，或部署您自己的自我簽署憑證。
- 如要取得推論，必須使用端點的
  靜態 IP 位址建立連線，除非已為內部 IP 位址建立 DNS 記錄。
  例如，請將
  [`predict`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints/predict.md.txt) 請求傳送至
  下列端點：

      http://INTERNAL_IP_ADDRESS/v1/projects/VERTEX_AI_PROJECT_ID/locations/REGION/endpoints/ENDPOINT_ID:predict

  將 <var translate="no">`INTERNAL_IP_ADDRESS`</var> 替換為您
  先前保留的內部 IP 位址。
- 對於 gRPC 請求：
  為了確保 gRPC 請求能正確識別端點，必須
  加入標頭 `x-vertex-ai-endpoint-id`。這是必要的，因為 gRPC 通訊的請求路徑中不會傳達端點
  資訊。

### 為內部 IP 位址建立 DNS 記錄

建議您建立 DNS 記錄，這樣就能從端點取得線上推論，
而不需要指定內部 IP 位址。

如需更多資訊，請參閱
[設定 DNS 的其他方式](https://docs.cloud.google.com/vpc/docs/configure-private-service-connect-services.md.txt#other-dns)。

1. 使用
   [`gcloud dns managed-zones create` 指令](https://docs.cloud.google.com/sdk/gcloud/reference/dns/managed-zones/create)建立私密 DNS 區域。此區域與建立轉送規則所在的 VPC 網路相關聯。

   ```bash
   DNS_NAME_SUFFIX="prediction.p.vertexai.goog."  # DNS names have "." at the end.
   gcloud dns managed-zones create ZONE_NAME \
   --project=VPC_PROJECT_ID \
   --dns-name=$DNS_NAME_SUFFIX \
   --networks=VPC_NETWORK_NAME \
   --visibility=private \
   --description="A DNS zone for Agent Platform endpoints using Private Service Connect."

   ```

   請進行下列替換：
   - <var translate="no">`ZONE_NAME`</var>：DNS 區域的名稱
2. 如要
   在區域中建立 DNS 記錄，請使用
   [`gcloud dns record-sets create` 指令](https://docs.cloud.google.com/sdk/gcloud/reference/dns/record-sets/create)：

   ```bash
   DNS_NAME=ENDPOINT_ID-REGION-VERTEX_AI_PROJECT_NUMBER.$DNS_NAME_SUFFIX
   gcloud dns record-sets create $DNS_NAME \
   --rrdatas=INTERNAL_IP_ADDRESS \
   --zone=ZONE_NAME \
   --type=A \
   --ttl=60 \
   --project=VPC_PROJECT_ID
   ```

   請進行下列替換：
   - <var translate="no">`VERTEX_AI_PROJECT_NUMBER`</var>：您的 `VERTEX_AI_PROJECT_ID` 專案的專案編號。您可以在 Google Cloud console 中找到此專案編號。如需更多資訊，請參閱[識別專案](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifying_projects)。
   - <var translate="no">`INTERNAL_IP_ADDRESS`</var>：您的線上推論端點的內部 IP 位址

   現在，您可以將 [`predict`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints/predict.md.txt) 請求傳送至：

   ```console
   http://ENDPOINT_ID-REGION-VERTEX_AI_PROJECT_NUMBER.prediction.p.vertexai.goog/v1/projects/VERTEX_AI_PROJECT_ID/locations/REGION/endpoints/ENDPOINT_ID:predict
   ```

## 傳輸層安全性 (TLS) 憑證支援

Gemini Enterprise Agent Platform 線上推論使用自我簽署憑證來保護安全。
由於此憑證未經受信任的 CA（憑證授權單位）簽署，
嘗試建立 HTTPS 連線的用戶端必須明確
設定為信任此憑證。從
Gemini Enterprise Agent Platform 線上推論端點取得的自我簽署憑證效期為 10 年。由於此
憑證並非特定於某個端點，單一憑證可
用於所有信任存放區整合。以下為與 Gemini Enterprise Agent Platform 線上推論建立 HTTPS 連線所需的
高階步驟：

1. **設定 DNS**：自我簽署憑證包含主體
   別名 (SAN) `*.prediction.p.vertexai.goog`。您必須在網路中建立符合此格式的 DNS
   記錄。

   如需實作詳細資訊，請參閱
   [為內部 IP 位址建立 DNS 記錄](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/private-service-connect.md.txt#create-dns-record)。
2. **建立用戶端信任**：用戶端必須下載自我簽署
   憑證，並將其加入本機信任存放區。

3. **建立 HTTPS 連線**：與 Gemini Enterprise Agent Platform 線上推論建立 HTTPS 連線需要使用完整網域名稱
   (FQDN)。這是必要的，因為服務使用萬用字元 SSL
   憑證，其效期適用於 `*.prediction.p.vertexai.goog` 網域。

下列步驟示範如何下載 Gemini Enterprise Agent Platform 線上
推論憑證，並將其加入 Debian 式 Linux
系統（例如 Debian 11 與 Ubuntu）上的本機信任存放區。

1. 更新作業系統套件並安裝 OpenSSL：

   ```bash
   sudo apt update && sudo apt install openssl
   ```
2. 在主目錄中執行下列指令，下載
   Gemini Enterprise Agent Platform 線上推論憑證，並將其儲存為目前目錄中名為
   `vertex_certificate.crt` 的檔案。請進行下列
   替換：

   - <var translate="no">ENDPOINT_ID</var>：已部署模型端點的 ID
   - <var translate="no">REGION</var>：端點所在的區域
   - <var translate="no">VERTEX_AI_PROJECT_NUMBER</var>：專案的專案編號。您可以在 Google Cloud console 中找到此專案編號。如需更多資訊，請參閱[識別專案](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifying_projects)。

   ```bash
   openssl s_client -showcerts -connect \
   ENDPOINT_ID-REGION-VERTEX_AI_PROJECT_NUMBER.prediction.p.vertexai.goog:443 </dev/null | \
   openssl x509 -outform pem -out vertex_certificate.crt

   ```
3. 將憑證移至系統信任存放區：

   ```bash
   sudo mv vertex_certificate.crt /usr/local/share/ca-certificates
   ```
4. 更新憑證管理員的受信任 CA 清單。您應該會看到
   輸出確認已加入一個憑證。

   ```bash
   sudo update-ca-certificates
   ```
5. 將 `predict` 請求傳送至下列網址，並進行下列替換：

   - <var translate="no">INTERNAL_IP_ADDRESS</var>：您的線上推論端點的內部 IP 位址
   - <var translate="no">VERTEX_AI_PROJECT_ID</var>：專案的專案 ID

   ```bash
   https://ENDPOINT_ID-REGION-VERTEX_AI_PROJECT_NUMBER.prediction.p.vertexai.goog/v1/projects/VERTEX_AI_PROJECT_ID/locations/REGION/endpoints/ENDPOINT_ID:predict
   ```

## 自訂憑證支援 TLS

對於需要精確控制 Gemini Enterprise Agent Platform 線上推論端點憑證管理與
輪替的機構，您可以使用客戶自行管理的憑證，搭配外部或內部區域 Google Cloud
應用程式負載平衡器 (HTTPS)。

以下是高階部署步驟：

1. 以下列其中一種方式建立憑證：

   - **產生自我簽署憑證（或使用您的 CA）以供自訂網域使用。** 自訂網域不需要遵循特定格式。
   - **使用 [Certificate Manager](https://docs.cloud.google.com/certificate-manager/docs/overview.md.txt) 取得
     Google 代管憑證。** Google 代管憑證對支援的網域名稱長度有限制。如需更多資訊，請參閱[Google 代管憑證的網域名稱長度限制](https://docs.cloud.google.com/certificate-manager/docs/quotas.md.txt#domain_name_length_limitations_for_google-managed_certificates)。
2. 部署區域應用程式負載平衡器 (HTTPS)：

   - 將[負載平衡器](https://docs.cloud.google.com/load-balancing/docs/l7-internal.md.txt)設定為在其 HTTPS 前端使用您的客戶自行管理憑證。
   - 將後端服務設為 [Private Service Connect (PSC) Network Endpoint Group (NEG)](https://docs.cloud.google.com/vpc/docs/access-apis-managed-services-private-service-connect-backends.md.txt#neg-published-service)。此 NEG 會指向 Gemini Enterprise Agent Platform 模型端點的服務附加元件已發布服務。
3. 設定 DNS：

   - 在 DNS 區域中加入 A 記錄。區域可以是公開或私密。
   - 此記錄必須將您的完整自訂網域（例如 `example.com`）對應至區域應用程式負載平衡器的 IP 位址。
4. 更新本機信任存放區：

   - 用戶端若要驗證伺服器，必須將應用程式負載平衡器的憑證（或其簽發 CA）匯入本機信任存放區。

現在，您可以將 predict 請求傳送至完整自訂網域：

```bash
https://example.com/v1/projects/VERTEX_AI_PROJECT_ID/locations/REGION/endpoints/ENDPOINT_ID:predict
```

## 取得線上推論的範例

下列各節提供使用 Python 傳送
[predict](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.PrivateEndpoint.md.txt#google_cloud_aiplatform_PrivateEndpoint_predict)
請求的範例。

### 第一個範例

```python
psc_endpoint = aiplatform.PrivateEndpoint("projects/VERTEX_AI_PROJECT_ID/locations/REGION/endpoints/ENDPOINT_ID")
REQUEST_FILE = "PATH_TO_INPUT_FILE"
import json

import urllib3

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

with open(REQUEST_FILE) as json_file:
    data = json.load(json_file)
    response = psc_endpoint.predict(
        instances=data["instances"], endpoint_override=INTERNAL_IP_ADDRESS
    )
print(response)
```

將 <var translate="no">`PATH_TO_INPUT_FILE`</var> 替換為包含請求輸入內容的 JSON 檔案路徑。

### 第二個範例

```python
import json
import requests
import urllib3
import google.auth.transport.requests

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

REQUEST_FILE = "PATH_TO_INPUT_FILE"

# Programmatically get credentials and generate an access token
creds, project = google.auth.default()
auth_req = google.auth.transport.requests.Request()
creds.refresh(auth_req)
access_token = creds.token
# Note: the credential lives for 1 hour by default
# After expiration, it must be refreshed
# See https://cloud.google.com/docs/authentication/token-types#access-tokens
# for token lifetimes.

with open(REQUEST_FILE) as json_file:
    data = json.load(json_file)
    url = "https://INTERNAL_IP_ADDRESS/v1/projects/VERTEX_AI_PROJECT_ID/locations/REGION/endpoints/ENDPOINT_ID:predict"
    headers = {
      "Content-Type": "application/json",
      "Authorization": f"Bearer {access_token}"  # Add access token to headers
    }
    payload = {
      "instances": data["instances"],
    }

response = requests.post(url, headers=headers, json=payload, verify=False)

print(response.json())
```

### 第三個範例

下列範例說明如何使用 Python 將
[predict](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.PrivateEndpoint.md.txt#google_cloud_aiplatform_PrivateEndpoint_predict)
請求傳送至 DNS 區域：

```python
REQUEST_FILE = "PATH_TO_INPUT_FILE"
import json

import urllib3

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

with open(REQUEST_FILE) as json_file:
    data = json.load(json_file)
    response = psc_endpoint.predict(
        instances=data["instances"], endpoint_override=DNS_NAME
    )
print(response)
```

將 <var translate="no">`DNS_NAME`</var> 替換為您在
`gcloud dns record-sets create` 指令中指定的 DNS 名稱。

## 最佳做法

部署新端點時，服務附加元件可能會更新。在進行推論
呼叫之前，請務必檢查服務附加元件與 PSC 端點狀態。以下是相關最佳做法：

- 如果端點沒有處於作用中的部署，Gemini Enterprise Agent Platform 可能會刪除服務附加元件並重新建立。當服務附加元件重新建立時，請確認 PSC 端點處於連線狀態（方法是重新建立轉送規則）。
- 當端點有處於作用中的已部署模型時，服務附加元件不會變更。如要保留服務附加元件，請建立流量分配，並在取消部署先前版本之前，逐漸將流量遷移至新模型版本。
- Gemini Enterprise Agent Platform 每個服務附加元件允許最多 1,000 個連線。
- 轉送規則也有配額限制。詳情請參閱 [Cloud Load Balancing 配額與限制](https://docs.cloud.google.com/load-balancing/docs/quotas.md.txt#forwarding_rules)。

## 限制

啟用 Private Service Connect 的 Agent Platform 端點
有下列限制：

- 不支援部署微調的 Gemini 模型。
- 不支援從端點內進行私密輸出。由於 Private Service Connect 轉送規則是單向的，因此無法在容器內存取其他私密 Google Cloud 工作負載。
- 端點的 `projectAllowlist` 值無法變更。
- 不支援 Vertex Explainable AI。
- 刪除端點之前，必須先從該端點取消部署模型。
- 如果所有模型都取消部署超過 10 分鐘，服務附加元件可能會遭到刪除。請檢查 [Private Service Connect 連線狀態](https://docs.cloud.google.com/python/docs/reference/compute/latest/google.cloud.compute_v1.types.ForwardingRule.PscConnectionStatus.md.txt)；如果是 `CLOSED`，請重新建立轉送規則。
- 刪除端點後，最長 7 天內無法重複使用該端點名稱。
- 一個專案在其 Private Service Connect 設定中最多可以有 10 個不同的 `projectAllowlist` 值。

## 後續步驟

- [將模型部署至端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/deployment.md.txt)
- [取得線上推論](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/get-online-predictions.md.txt)
