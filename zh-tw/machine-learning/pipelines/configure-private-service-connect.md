---
title: "設定 Private Service Connect"
original_title: "Configure Private Service Connect"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/configure-private-service-connect"
lastmod: "2026-11-20T00:25:38+00:00"
---

您可以使用 *Private Service Connect 介面*為管線執行設定私人連線。Google 建議使用
Gemini Enterprise Agent Platform Private Service Connect 進行私人連線，
因為它能降低 IP 耗盡的機率，並支援遞移對等互連。

Gemini Enterprise Agent Platform Pipelines 會使用底層的
Private Service Connect 介面基礎架構進行訓練，
將連線詳細資料傳遞給自訂訓練工作。如要進一步瞭解
將 Private Service Connect 介面搭配自訂訓練使用時的限制與定價，請參閱
[將 Private Service Connect 介面用於 Gemini Enterprise Agent Platform Training](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/psc-i-egress.md.txt)。

## 限制

Private Service Connect 介面不支援
外部 IP 位址。

## 定價

Private Service Connect 介面的定價說明，請參閱
[所有網路定價](https://cloud.google.com/vpc/network-pricing)頁面。

## 事前準備

如要將 Private Service Connect 介面搭配
Agent Platform Pipelines 使用，您必須先
[為 Gemini Enterprise Agent Platform 資源設定 Private Service Connect 介面](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/vpc-psc-i-setup.md.txt)。

## 使用 Private Service Connect 介面建立管線執行

如要建立管線執行，您必須先建立管線規格。管線規格
是將已編譯的管線定義轉換後建立的記憶體內物件。

### 建立管線規格

請按照下列指示，建立可用於建立管線執行的記憶體內管線規格：

1. 定義管線並將其編譯為 YAML 檔案。如要進一步瞭解
   如何定義及編譯管線，請參閱[建立管線](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/build-pipeline.md.txt)。

2. 使用下列程式碼範例，將已編譯的管線 YAML 檔案
   轉換為記憶體內管線規格。

   ```python
   import yaml
   with open("COMPILED_PIPELINE_PATH", "r") as stream:
     try:
       pipeline_spec = yaml.safe_load(stream)
       print(pipeline_spec)
     except yaml.YAMLError as exc:
       print(exc)
   ```

   請將 <var translate="no">COMPILED_PIPELINE_PATH</var> 替換為已編譯管線
   YAML 檔案的本機路徑。

### 建立管線執行

請使用下列範例，透過
Private Service Connect 介面建立管線執行：

### Python

如要使用
Agent Platform SDK for Python，透過
Private Service Connect 介面建立管線執行，請使用
`aiplatform_v1/services/pipeline_service` 定義來設定執行。

```python
# Import aiplatform and the appropriate API version v1
from google.cloud import aiplatform, aiplatform_v1

# Initialize the Vertex SDK using PROJECT_ID and LOCATION
aiplatform.init(project="PROJECT_ID", location="LOCATION")

# Create the API endpoint
client_options = {
"api_endpoint": f"LOCATION-aiplatform.googleapis.com"
}

# Initialize the PipelineServiceClient
client = aiplatform_v1.PipelineServiceClient(client_options=client_options)

PSCI_INTERFACE_CONFIG = {
    "network_attachment": "NETWORK_ATTACHMENT_NAME",
    "dns_peering_configs": [
      {
        "domain": "DNS_DOMAIN",
        "target_project": "TARGET_PROJECT",
        "target_network": "TARGET_NETWORK"
      }
    ]
}

# Construct the request
request = aiplatform_v1.CreatePipelineJobRequest(
parent=f"projects/PROJECT_ID/locations/LOCATION",
pipeline_job=aiplatform_v1.PipelineJob(
    display_name="DISPLAY_NAME",
    pipeline_spec=PIPELINE_SPEC,
    runtime_config=aiplatform_v1.PipelineJob.RuntimeConfig(
        gcs_output_directory="OUTPUT_DIRECTORY",
    ),
    psc_interface_config=aiplatform_v1.PscInterfaceConfig(
        PSCI_INTERFACE_CONFIG
    ),
)

# Make the API call
response = client.create_pipeline_job(request=request)

# Print the response
print(response)
```

請替換下列值：

- <var translate="no">PROJECT_ID</var>：您要建立管線執行的專案 ID。
- <var translate="no">LOCATION</var>：您要建立管線執行的區域。
- <var translate="no">DISPLAY_NAME</var>：管線工作的名稱。顯示名稱長度上限為 128 個 UTF-8 字元。
- <var translate="no">PIPELINE_SPEC</var>：您在[建立管線規格](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/configure-private-service-connect.md.txt#create-spec)中建立的管線規格。
- <var translate="no">OUTPUT_DIRECTORY</var>：用於儲存輸出構件的 Cloud Storage 值區 URI。此路徑是管線的根輸出目錄，用於產生輸出構件的路徑。
- <var translate="no">NETWORK_ATTACHMENT_NAME</var>：要附加到 `PipelineJob` 資源的 Compute Engine 網路附件名稱。如要取得網路附件，您必須已完成[事前準備](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/configure-private-service-connect.md.txt#before-you-begin)一節中的步驟。如要進一步瞭解網路附件，請參閱[設定 VPC 網路、子網路和網路附件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/vpc-psc-i-setup.md.txt#set_up_a_network_subnet_and_network_attachment)。
- <var translate="no">DNS_DOMAIN</var>：您在設定私人 DNS 對等互連時建立的私人 Cloud DNS 區域的 DNS 名稱。
- <var translate="no">TARGET_PROJECT</var>：代管 VPC 網路的專案。
- <var translate="no">TARGET_NETWORK</var>：VPC 網路名稱。

### REST


如要建立管線執行，請使用
[pipelineJobs.create](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.pipelineJobs/create.md.txt)
方法傳送 `POST` 要求。


使用任何請求資料之前，
請先進行下列替換：

- <var translate="no">PROJECT_ID</var>：您要建立管線執行的專案 ID。
- <var translate="no">LOCATION</var>：您要建立管線執行的區域。
- <var translate="no">DISPLAY_NAME</var>：管線工作的名稱。顯示名稱長度上限為 128 個 UTF-8 字元。
- <var translate="no">PIPELINE_SPEC</var>：您在[建立管線規格](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/configure-private-service-connect.md.txt#create-spec)中建立的管線規格。
- <var translate="no">OUTPUT_DIRECTORY</var>：用於儲存輸出構件的 Cloud Storage 值區 URI。此路徑是管線的根輸出目錄，用於產生輸出構件的路徑。
- <var translate="no">NETWORK_ATTACHMENT_NAME</var>：要附加到 `PipelineJob` 資源的 Compute Engine 網路附件名稱。如要取得網路附件，您必須已完成[事前準備](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/configure-private-service-connect.md.txt#before-you-begin)一節中的步驟。如要進一步瞭解網路附件，請參閱[設定 VPC 網路、子網路和網路附件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/vpc-psc-i-setup.md.txt#set_up_a_network_subnet_and_network_attachment)。
- <var translate="no">DNS_DOMAIN</var>：您在設定私人 DNS 對等互連時建立的私人 Cloud DNS 區域的 DNS 名稱。
- <var translate="no">TARGET_PROJECT</var>：代管 VPC 網路的專案。
- <var translate="no">TARGET_NETWORK</var>：VPC 網路名稱。


HTTP 方法和網址：

```
POST https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/pipelineJobs
```


要求 JSON 內文：

```
{
  "display_name": "DISPLAY_NAME",
  "pipeline_spec": "PIPELINE_SPEC",
  "runtime_config": {
       "gcs_output_directory": "OUTPUT_DIRECTORY",
   },
   "psc_interface_config": {
      "network_attachment": "NETWORK_ATTACHMENT_NAME",
      "dns_peering_configs": [
      {
        "domain": "DNS_DOMAIN",
        "target_project": "TARGET_PROJECT",
        "target_network": "TARGET_NETWORK"
      }
    ]
  }
}
```

如要傳送要求，請選擇下列其中一個選項：

#### curl

> [!NOTE]
> **注意：**下列指令假設您已使用使用者帳戶登入 `gcloud` CLI，方式是執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) ，或是使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)，它會自動為您登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 查看目前有效的帳戶。


請將要求內文儲存在名為 `request.json` 的檔案中，
然後執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/pipelineJobs"
```

#### PowerShell

> [!NOTE]
> **注意：**下列指令假設您已使用使用者帳戶登入 `gcloud` CLI，方式是執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 查看目前有效的帳戶。


請將要求內文儲存在名為 `request.json` 的檔案中，
然後執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/pipelineJobs" | Select-Object -Expand Content
```

您應該會看到類似下列的輸出。<var translate="no">PIPELINE_JOB_ID</var> 代表管線執行的 ID，<var translate="no">SERVICE_ACCOUNT_NAME</var> 代表用於執行管線的服務帳戶。

```
{
  "name": "projects/PROJECT_ID/locations/LOCATION/pipelineJobs/PIPELINE_JOB_ID",
  "displayName": "DISPLAY_NAME",
  "createTime": "20xx-01-01T00:00:00.000000Z",
  "updateTime": "20xx-01-01T00:00:00.000000Z",
  "pipelineSpec": PIPELINE_SPEC,
  "state": "PIPELINE_STATE_PENDING",
  "labels": {
    "vertex-ai-pipelines-run-billing-id": "VERTEX_AI_PIPELINES_RUN_BILLING_ID"
  },
  "runtimeConfig": {
    "gcsOutputDirectory": "OUTPUT_DIRECTORY"
  },
  "serviceAccount": "SERVICE_ACCOUNT_NAME"
  "pscInterfaceConfig": {
    "networkAttachment": "NETWORK_ATTACHMENT_NAME",
    "dnsPeeringConfigs": [
      {
        "domain": "DNS_DOMAIN",
        "targetProject": "TARGET_PROJECT",
        "targetNetwork": "TARGET_NETWORK"
      }
    ]
  }
}
```

<br />
