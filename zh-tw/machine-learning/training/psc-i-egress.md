---
title: "PSC-I 輸出"
original_title: "PSC-I egress"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/psc-i-egress"
lastmod: "2026-11-20T00:25:24+00:00"
---

建議使用 Private Service Connect 介面進行私人連線，因為它可以降低 IP 位址耗盡的機率，並允許遞移對等互連。

Private Service Connect 介面支援 Agent Platform 自訂工作與永續性資源。

## 總覽

Agent Platform 自訂工作與永續性資源皆支援 Private Service Connect 介面。如要使用 Private Service Connect 介面，您需要在使用者專案中設定 VPC 網路、子網路和網路連結。請參閱[設定 Private Service Connect 介面](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/vpc-psc-i-setup.md.txt)。建立自訂工作或永續性資源時，必須在請求中加入網路連結名稱，才能啟用 Private Service Connect 介面。

## Gemini Enterprise Agent Platform 透過 Private Service Connect 輸出連線至其他網路

Gemini Enterprise Agent Platform 已整合 Private Service Connect 支援的輸出網路連線功能（請參閱[連線至其他網路中的工作負載](https://docs.cloud.google.com/vpc/docs/about-private-service-connect-interfaces.md.txt#other-networks)），其架構行為如下。

### 連線至 Google API 與僅限內部的服務

Gemini Enterprise Agent Platform 將流量傳送至 Google API 時，會在產生者環境內部進行本機解析，不會使用消費者 VPC 網路的 Private Google Access 設定或路由。

*注意：*

- VPC 身分要求：由於本機解析會略過消費者 VPC 網路路徑，流量不會帶有您的 VPC 網路身分。這會導致對僅限內部 Google 服務（例如設定為內部輸入的 Cloud Run 服務）的請求失敗，並傳回 404 或 403 錯誤。
- Private Service Connect 端點解決方案：如要以私人方式連線至這些內部服務，您必須在 VPC 網路中為 Google API 設定 Private Service Connect 端點。
- DNS 設定：您必須確保服務網域（例如 \*.run.app）解析為 Private Service Connect 端點的內部 IP 位址，以確保流量維持在純私人路徑上。

### 網際網路輸出與 Cloud NAT

根據預設，Gemini Enterprise Agent Platform 會使用 Google 代管的網際網路閘道處理輸出流量，而非使用您 VPC 網路的路由。只有當專案屬於 VPC Service Controls 邊界的一部分時，才會使用消費者的 Cloud NAT 閘道進行輸出。

這個邊界會封鎖預設的網際網路存取，強制流量通過 Private Service Connect 介面以及 VPC 網路的路由規則。如果您未使用 VPC Service Controls，輸出網際網路流量將完全略過您的 VPC 網路和 Cloud NAT 閘道。

## 限制事項

如需瞭解 Private Service Connect 介面的功能與限制，請參閱[透過 Private Service Connect 介面存取 Gemini Enterprise Agent Platform 服務簡介](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/psc-interfaces.md.txt#limitations)。

## 定價

Private Service Connect 介面的定價說明於[所有網路定價](https://cloud.google.com/vpc/network-pricing)頁面的「Using a Private Service Connect interface for access to a producer or consumer VPC network」一節中。

## 開始之前

請在您的使用者專案中[設定 Private Service Connect 介面適用的資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/vpc-psc-i-setup.md.txt)。

## 使用 Private Service Connect 介面建立無伺服器訓練工作

您可以使用 Agent Platform SDK for Python 或 REST API，建立具備 Private Service Connect 介面的無伺服器訓練工作。

### Python

如要使用 Agent Platform SDK for Python 建立具備 PSC-I 的無伺服器訓練工作，請使用 [`aiplatform_v1/services/job_service`](https://github.com/googleapis/python-aiplatform/tree/main/google/cloud/aiplatform_v1/services/job_service) 定義來設定工作。

### Python

    from google.cloud import aiplatform


    def create_custom_job_psci_sample(
        project: str,
        location: str,
        bucket: str,
        display_name: str,
        machine_type: str,
        replica_count: int,
        image_uri: str,
        network_attachment: str,
        domain: str,
        target_project: str,
        target_network: str,
    ):
        """Custom training job sample with PSC Interface Config."""
        aiplatform.init(project=project, location=location, staging_bucket=bucket)

        worker_pool_specs = [{
            "machine_spec": {
                "machine_type": machine_type,
            },
            "replica_count": replica_count,
            "container_spec": {
                "image_uri": image_uri,
                "command": [],
                "args": [],
            },
        }]
        psc_interface_config = {
            "network_attachment": network_attachment,
            "dns_peering_configs": [
                {
                    "domain": domain,
                    "target_project": target_project,
                    "target_network": target_network,
                },
            ],
        }
        job = aiplatform.CustomJob(
            display_name=display_name,
            worker_pool_specs=worker_pool_specs,
        )

        job.run(psc_interface_config=psc_interface_config)

- `project`：。您可以在 Google Cloud 控制台[歡迎](https://console.cloud.google.com/welcome)頁面找到這些 ID。
- `location`：請參閱[可用位置清單](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations)。
- `bucket`：將 `bucket` 換成您可以存取的儲存桶名稱。
- `display_name`：永續性資源的顯示名稱。
- `machine_type`：[指定運算資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/configure-compute.md.txt#specify)。
- `replica_count`：每個試驗要使用的 worker 副本數量。
- `service_attachment`：服務連結資源的名稱。如果已啟用 Private Service Connect，系統會填入此值。
- `image_uri`：含有訓練程式碼的 Docker 容器映像檔 URI。瞭解如何[建立自訂容器映像檔](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-custom-container)。
- `network_attachment`：您在設定 [Private Service Connect](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/psc-i-egress.md.txt) 資源時建立的網路連結名稱或完整路徑。
- `domain`：您在設定私人 DNS 對等互連時建立的私人 Cloud DNS 區域的 DNS 名稱。
- `target_project`：代管 VPC 網路的專案。
- `target_network`：VPC 網路名稱。

### REST

如要建立無伺服器訓練工作，請使用 [customJobs.create](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.customJobs/create.md.txt) 方法傳送 POST 請求。

使用任何請求資料之前，請先進行以下替換：

- <var translate="no">LOCATION</var>：容器或 Python 套件將要執行的區域。
- <var translate="no">PROJECT_ID</var>：您的[專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)。。
- <var translate="no">JOB_NAME</var>：`CustomJob` 的顯示名稱。
- <var translate="no">REPLICA_COUNT</var>：要使用的 worker 副本數量。在大多數情況下，請為您的[第一個 worker 集區](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-custom-job#configure_distributed_training)將此值設為 `1`。
- 如果您的訓練應用程式在自訂容器中執行，請指定以下內容：
  - <var translate="no">IMAGE_URI</var>：含有訓練程式碼的 Docker 容器映像檔 URI。瞭解如何[建立自訂容器映像檔](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-custom-container)。
  - <var translate="no">NETWORK_ATTACHMENT</var>：您在[設定 Private Service Connect 介面](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/vpc-psc-i-setup.md.txt)時建立的網路連結名稱或完整路徑。
  - 如果您需要私人 DNS 對等互連，`dns_peering_configs` 欄位為必填。在這個清單中，每個項目包含：
    - <var translate="no">DOMAIN_SUFFIX</var>：您在設定私人 DNS 對等互連時建立的私人 Cloud DNS 區域的 DNS 名稱。
    - <var translate="no">TARGET_PROJECT</var>：代管 VPC 網路的專案。
    - <var translate="no">TARGET_NETWORK</var>：VPC 網路名稱。

HTTP 方法與網址：

```
POST https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/customJobs
```

請求 JSON 主體：

```
"display_name": JOB_NAME,
"job_spec": {
    "worker_pool_specs": [
      {
        "machine_spec": {
          "machine_type": "n2-standard-4",
        },
        "replica_count": REPLICA_COUNT,
        "container_spec": {
          "image_uri": IMAGE_URI,
        },
      },
    ],
    "psc_interface_config": {
      "network_attachment": NETWORK_ATTACHMENT,
      "dns_peering_configs": [
         {
          "domain": DOMAIN_SUFFIX,
          "target_project": TARGET_PROJECT,
          "target_network": TARGET_NETWORK
         }
      ],
    },
    "enable_web_access": 1
}
```

如要傳送請求，請選擇下列其中一個選項：

#### curl

> [!NOTE]
> **注意：**下列指令假設您已使用使用者帳戶登入 `gcloud` CLI，方式是執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)（Cloud Shell 會自動讓您登入 `gcloud` CLI）。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt)，查看目前使用中的帳戶。

將請求主體儲存至名為 `request.json` 的檔案，然後執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/customJobs"
```

#### PowerShell

> [!NOTE]
> **注意：**下列指令假設您已使用使用者帳戶登入 `gcloud` CLI，方式是執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt)，查看目前使用中的帳戶。

將請求主體儲存至名為 `request.json` 的檔案，然後執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/customJobs" | Select-Object -Expand Content
```

您應該會收到類似以下的 JSON 回應：

#### 回應

```
{
  "name": "projects/PROJECT_ID/locations/LOCATION/customJobs/JOB_ID",
  "displayName": "JOB_NAME",
  "jobSpec": {
    "workerPoolSpecs": [
      {
        "machineSpec": {
          "machineType": "MACHINE_TYPE"
        },
        "replicaCount": "REPLICA_COUNT",
        "diskSpec": DISK_SPEC,
        "containerSpec": {
          "imageUri": "IMAGE_URI"
        }
      }
    ],
    "enableWebAccess": True,
    "pscInterfaceConfig": {
      "networkAttachment": "NETWORK_ATTACHMENT"
      "dns_peering_configs": [
        {
          "domain": "DOMAIN_SUFFIX",
          "targetProject": "TARGET_PROJECT",
          "targetNetwork": "TARGET_NETWORK"
        }
]
    }
  },
  "state": "JOB_STATE_PENDING",
  "createTime": "CREATE_TIME",
  "updateTime": "UPDATE_TIME"
}
```
