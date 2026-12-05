---
title: "設定語意治理政策"
original_title: "Configure Semantic Governance"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-semantic-governance"
lastmod: "2026-12-04T00:47:42+00:00"
---

> [!WARNING]
> **Preview**
>
>
> This feature is subject to the "Pre-GA Offerings Terms" in the General Service
> Terms section of the
> [Service Specific Terms](https://cloud.google.com/terms/service-terms#1)
> and the
> [Generative AI Service Specific Terms](https://cloud.google.com/terms/service-terms#20),
> as well as the
> [Additional Terms
> for Generative AI Preview Products](https://cloud.google.com/trustedtester/aitos?e=48754805).
>
>
> When you use this feature with AI Agents, the terms applicable to AI Agents in the Agreement apply.
>
>
> Pre-GA features are available "as is" and might have limited support. For more
> information, see the
> [launch stage descriptions](https://cloud.google.com/products/#product-launch-stages).

> [!NOTE]
> **注意：** 語意治理政策是一項使用 LLM 來實作自然語言政策的 Generative AI 服務。LLM 具有機率性質，可能會出錯。判定結果未必準確。

## 設定語意治理政策與政策引擎

本節涵蓋從基礎架構就緒到政策撰寫的轉換過程。

### 事前準備

設定語意治理政策之前，請先完成下列步驟。

#### 啟用必要的 API

開始之前，請先啟用語意治理政策及其網路元件所需的 API：

```bash
gcloud services enable \
    aiplatform.googleapis.com \
    agentregistry.googleapis.com \
    networkservices.googleapis.com \
    networksecurity.googleapis.com \
    compute.googleapis.com \
    dns.googleapis.com \
    --project=PROJECT_ID
```

#### 將 IAM 權限授予 Gemini Enterprise Agent Platform 服務帳戶（僅限 Google 代管繫結）

如果您在佈建時使用 [Google 代管繫結](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-semantic-governance.md.txt#google-managed) 選項，請將 Gemini Enterprise Agent Platform 服務帳戶（P4SA）所需的角色授予它，以便在您的專案中建立 Private Service Connect（PSC）端點（`roles/compute.networkAdmin`）與 DNS 記錄集（`roles/dns.admin`）。如果您使用[自行管理繫結](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-semantic-governance.md.txt#self-managed)選項，可以略過此步驟，因為這些網路資源由您自行建立。

建立服務身分（具冪等性）並授予角色：

```bash
export PROJECT_NUM=$(gcloud projects describe PROJECT_ID --format="value(projectNumber)")

gcloud beta services identity create \
    --service=aiplatform.googleapis.com \
    --project=PROJECT_ID

gcloud projects add-iam-policy-binding PROJECT_ID \
    --member="serviceAccount:service-${PROJECT_NUM}@gcp-sa-aiplatform.iam.gserviceaccount.com" \
    --role="roles/compute.networkAdmin"

gcloud projects add-iam-policy-binding PROJECT_ID \
    --member="serviceAccount:service-${PROJECT_NUM}@gcp-sa-aiplatform.iam.gserviceaccount.com" \
    --role="roles/dns.admin"
```

對應的移除指令位於清理一節的
[移除 IAM 繫結](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-semantic-governance.md.txt#remove-iam-bindings)。

> [!NOTE]
> **事前準備：** 本指南假設您已建立 Agent Gateway，包括服務身分與必要的 IAM 角色。如需操作說明，請參閱[設定 Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-agent-gateway.md.txt)。

> [!NOTE]
> **管理配額：** 語意治理政策管理作業（例如建立政策或啟用政策引擎）會消耗管理配額。如需速率限制以及如何在 Google Cloud 控制台中查看配額的資訊，請參閱[語意治理政策配額](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/quotas.md.txt#sgp-quotas)。

#### 代理程式資格要求

若要讓代理程式出現在 Google Cloud 控制台的語意治理政策代理程式選取器中，該代理程式的推理引擎在部署時必須**同時**設定 `identity_type=AGENT_IDENTITY` 與 `agent_gateway_config`。如果缺少任一項，Google Cloud 控制台會將該代理程式從選取器中濾除。API 與 `gcloud` 則會改為回傳明確的錯誤。

如要部署符合這些要求的代理程式，請按照
[透過 Agent Gateway 路由 Agent Runtime 流量](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/agent-gateway-runtime-deploy.md.txt)操作。這兩個欄位在現有推理引擎上都不可變更，因此未設定這兩個欄位的代理程式必須重新部署——修補無法解決。

如要驗證現有代理程式是否符合資格，請確認其推理引擎的
`spec.effectiveIdentity` 以 `agents.global.` 開頭：

```bash
gcloud ai reasoning-engines describe REASONING_ENGINE_ID \
    --region=LOCATION \
    --project=PROJECT_ID \
    --format='value(spec.effectiveIdentity)' \
    | grep -q '^agents.global.' \
    && echo "Eligible" || echo "Not eligible"
```

#### （選用）跨多個專案治理代理程式

在多專案（hub-and-spoke）架構中，您可以在中央**管理專案**中部署單一 Agent Gateway 與語意治理政策引擎，藉此治理部署在同一區域內一或多個**成員專案**中的 Agent Runtime 代理程式（如需此架構的更多資訊，請參閱
[Agent Gateway 部署模式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-agent-gateway.md.txt#deployment-patterns)）。如要設定跨專案治理，請執行下列操作：

1. **使用 `AGENT_MANAGEMENT` 設定管理邊界：** 在 Resource Manager 中的父資料夾或組織上設定[跨專案管理邊界](https://docs.cloud.google.com/agent-registry/boundaries-and-topology.md.txt)（具備 `AGENT_MANAGEMENT` 功能的 `Boundary` 與 `CapabilityConfig`），將您的中央治理專案指定為[管理專案](https://docs.cloud.google.com/agent-registry/boundaries-and-topology.md.txt#management-project)，並將您的代理程式工作負載專案指定為[成員專案](https://docs.cloud.google.com/agent-registry/boundaries-and-topology.md.txt#member-projects)。此邊界設定可讓管理專案中的 Agent Registry 自動探索所有成員專案中的 Agent Runtime 代理程式，且其經證明的 `RuntimeIdentity`（`principal://...`）保持完整。

2. **授予跨專案閘道存取權：** 在管理專案中，將 `networkservices.agentGateways.get` 與 `networkservices.operations.get`（例如使用自訂的 `ar_agw_cross_project_sa` 角色）授予每個成員專案的 Agent Runtime 服務代理程式，作法如[透過 Agent Gateway 路由 Agent Runtime 流量](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/agent-gateway-runtime-deploy.md.txt#route-traffic)所述。

3. **將成員專案代理程式繫結至中央閘道：** 部署每個成員專案代理程式時設定 `identity_type=AGENT_IDENTITY`，並將 `agent_to_anywhere_config.agent_gateway` 設為管理專案中的 Agent Gateway 資源（`projects/MANAGEMENT_PROJECT_ID/locations/LOCATION/agentGateways/GATEWAY_NAME`）。

4. **在管理專案中佈建政策引擎並建立政策：** 在**管理專案**中，完成本頁的下列各節：

   - [佈建並啟用語意治理政策引擎](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-semantic-governance.md.txt#provisioning-and-enablement)
   - [將政策引擎連接至 Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-semantic-governance.md.txt#connect-policy-engine)
   - [建立政策](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-semantic-governance.md.txt#create-a-policy)

   由於語意治理政策引擎只會評估在其自身專案中建立的政策，因此只有在管理專案中定義的政策，才會套用至繫結至管理專案 Agent Gateway 的成員專案代理程式。您不需要在成員專案中佈建個別的政策引擎或建立政策。

#### 支援的模型供應商

您的代理程式必須透過[支援的模型供應商](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/semantic-governance-overview.md.txt#supported-providers)之一呼叫其模型，且不得使用串流。請留意每個供應商的請求路徑；您在[將政策引擎連接至 Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-semantic-governance.md.txt#connect-policy-engine)中建立的授權政策必須與其相符。

### 支援的位置

語意治理政策引擎與語意治理政策支援下列區域位置：

| 地理區域 | 可用區域 | ML 處理位置 |
|---|---|---|
| **美洲** | `us-central1`、`us-east1`、`us-east4`、`us-west1` | 美國多區域 |
| **歐洲** | `europe-southwest1`、`europe-west1`、`europe-west4`、`europe-west8` | 歐盟多區域 |

政策引擎會在您佈建它的區域中執行。如要依據您的政策評估工具呼叫，政策引擎會透過多區域端點呼叫 Gemini 模型。因此，政策評估的 [ML 處理](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/data-residency.md.txt#ml-processing)會保留在包含您所選區域的多區域內，但不一定會保留在該特定區域內。

### 佈建與啟用

啟用語意治理政策引擎。此舉會佈建必要的執行階段環境。佈建通常需要約 2 至 3 分鐘完成。不過，當需求較高或暖機集區正在補充時，佈建可能需要最多 20 分鐘。請選擇下列其中一個佈建選項：

- **[Google 代管繫結](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-semantic-governance.md.txt#google-managed)：** Google 在您的 Google Cloud 專案中建立底層網路資源，並自動管理其生命週期。
- **[自行管理繫結](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-semantic-governance.md.txt#self-managed)：** 您直接在自己的 Google Cloud 專案中建立並管理必要的網路資源（`network`、`subnetwork` 與 `dnsZoneName`）。

完成佈建後，您必須[將政策引擎連接至 Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-semantic-governance#connect-policy-engine)。

#### Google 代管繫結

### REST

```bash
curl -X PATCH \
    "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/semanticGovernancePolicyEngine?updateMask=gatewayConfigs" \
    -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
    -H "Content-Type: application/json" \
    -d '{ "gatewayConfigs": {
        "GATEWAY_NAME": {
          "network": "NETWORK_NAME",
            "subnetwork": "SUBNETWORK_NAME",
            "dnsZoneName": "DNS_NAME" }
        }
      }'
```

### gcloud

```bash
gcloud beta ai semantic-governance-policy-engine update \
--location=LOCATION \
--project=PROJECT_ID \
--gateway-config="name='GATEWAY_NAME',network=NETWORK_NAME,subnetwork=SUBNETWORK_NAME,dns-zone-name=DNS_NAME"
```

> [!NOTE]
> **注意：** 當您指定 `gatewayConfig` 參數時，後續所有更新都必須包含要保留的現有閘道與要新增的新閘道。請排除您想移除的閘道。

請替換下列項目：

- 將 `GATEWAY_NAME` 替換為唯一的閘道名稱。
- 將 `DNS_NAME` 替換為要使用的私人 DNS 區名稱。
- 將 `PROJECT_ID` 替換為您的 Google Cloud 專案 ID（`projects/PROJECT_ID/global/networks/default`）。如果您使用自訂網路與子網路，請相應替換完整的 `network` 與 `subnetwork` 資源路徑。

> [!NOTE]
> 網路名稱的格式為 \`projects/PROJECT_ID/global/networks/NETWORK_NAME\`，子網路名稱的格式為 \`projects/PROJECT_ID/regions/LOCATION/subnetworks/SUBNET_NAME\`

##### 擷取自動產生的 DNS 主機名稱

當您以 Google 代管繫結佈建引擎時，Google 會自動建立 Private Service Connect（PSC）端點，並在您的私人 DNS 區中註冊一筆 DNS A 記錄。此記錄的 FQDN 即為 `SGP_DNS_HOSTNAME`，並會填入您閘道設定的 `dnsRecord` 僅供輸出欄位中。

如要擷取自動產生的 DNS 主機名稱：

### gcloud

執行下列指令以查看政策引擎設定：

```bash
gcloud beta ai semantic-governance-policy-engine describe \
    --location=LOCATION \
    --project=PROJECT_ID
```

### REST

傳送 GET 請求以擷取引擎資源：

```bash
curl "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/semanticGovernancePolicyEngine" \
    -H "Authorization: Bearer $(gcloud auth application-default print-access-token)"
```

在回應中，找到 `gatewayConfigs.GATEWAY_NAME.dnsRecord` 下的 `dnsRecord` 欄位。請儲存此 FQDN——當您[將政策引擎連接至 Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-semantic-governance#connect-policy-engine)時，會需要它作為 `SGP_DNS_HOSTNAME`。

#### 自行管理繫結

### REST

```bash
curl  -X PATCH "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/semanticGovernancePolicyEngine" \
    -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
    -H "Content-Type: application/json" \
    -d '{
      "name": "projects/PROJECT_ID/locations/LOCATION/semanticGovernancePolicyEngine"
    }'
```

### gcloud

```bash
gcloud beta ai semantic-governance-policy-engine update \
    --location=LOCATION \
    --project=PROJECT_ID
```

此指令會回傳長時間執行作業。您可以將 `OPERATION` 替換為回應中的 `name` 值，藉此輪詢作業狀態：

```bash
curl "https://LOCATION-aiplatform.googleapis.com/v1beta1/OPERATION" \
    -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
    -H "Content-Type: application/json"
```

或者，檢查整體引擎狀態，直到 `state` 欄位回傳 `ACTIVE`：

```bash
curl "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/semanticGovernancePolicyEngine" \
    -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
    -H "Content-Type: application/json"
```

> [!NOTE]
> **佈建要求：** 請等候 `state` 欄位回傳 `ACTIVE` 後再繼續。請儲存回應中的 `pscServiceAttachment` 值——當您[設定網路](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-semantic-governance.md.txt#configuring-the-network)時會需要它。

#### 設定網路（僅限自行管理）

政策引擎佈建完成後，請設定 Agent Gateway 與政策引擎通訊所需的網路元件。

在 Google 代管路徑中，Google 會在 Google 代管的租戶專案中自動建立 PSC 端點；而在自行管理路徑中，您必須在自己的 Google Cloud 專案中手動建立並管理 PSC 端點。

**1. 佈建 VPC 網路與子網路**

在此步驟中，您將為代理式流量建立 VPC 網路、子網路與僅限 Proxy 的子網路。所示的 IP 範圍（`10.11.12.0/24` 與 `10.11.13.0/24`）為範例。您可以使用任何符合您網路設計的 RFC 1918 私人範圍。

> [!NOTE]
> **子網路要求：** 如需子網路要求的完整清單（例如最小 `/28` 子網路大小與啟用 Private Google Access），請參閱設定 VPC 連線中的[建立 Private Service Connect 網路附件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-vpc-connectivity.md.txt#create-psc-attachment)。

1. 建立 VPC 網路：

   ```bash
   gcloud compute networks create NETWORK_NAME \
       --subnet-mode=auto \
       --project=PROJECT_ID
   ```

   將 `NETWORK_NAME` 替換為您的 VPC 網路名稱（例如 `agent-network`）。
2. 建立子網路：

   ```bash
   gcloud compute networks subnets create SUBNET_NAME \
       --network=NETWORK_NAME \
       --region=LOCATION \
       --range=10.11.12.0/24 \
       --project=PROJECT_ID
   ```

   將 `SUBNET_NAME` 替換為您的子網路名稱（例如 `agent-subnet`）。
3. 建立僅限 Proxy 的子網路（受管理負載平衡器需要）：

   ```bash
   gcloud compute networks subnets create PROXY_SUBNET_NAME \
       --network=NETWORK_NAME \
       --region=LOCATION \
       --range=10.11.13.0/24 \
       --purpose=REGIONAL_MANAGED_PROXY --role=ACTIVE \
       --project=PROJECT_ID
   ```

   將 `PROXY_SUBNET_NAME` 替換為您的僅限 Proxy 子網路名稱（例如 `agent-proxy-subnet`）。

**2. 佈建私人 DNS 區**

建立私人 DNS 區，讓 Agent Gateway 可以解析政策引擎的主機名稱：

```bash
gcloud dns managed-zones create DNS_ZONE_NAME \
    --description="Private zone for my internal agentic VPC services" \
    --dns-name="internal.example.com." \
    --visibility=private \
    --networks=NETWORK_NAME \
    --project=PROJECT_ID
```

    請替換下列項目：

- `DNS_ZONE_NAME`：您的 DNS 區名稱（例如 `my-private-zone`）。
- `internal.example.com.`：您區域的 DNS 名稱，包括結尾的句點。

**3. 建立網路附件**

建立網路附件，讓 Agent Gateway 可以連線至您 VPC 中的資源。連線偏好必須設為 `ACCEPT_AUTOMATIC`。

```bash
gcloud compute network-attachments create NETWORK_ATTACHMENT_NAME \
    --region=LOCATION \
    --subnets=SUBNET_NAME \
    --connection-preference=ACCEPT_AUTOMATIC \
    --project=PROJECT_ID
```

    請替換下列項目：

- `NETWORK_ATTACHMENT_NAME`：您的網路附件名稱（例如 `sgp-nw-attachment`）。
- `SUBNET_NAME`：您在步驟 1 建立的子網路。

**4. 建立靜態 IP、PSC 端點與 DNS 記錄**

保留一個靜態 IP 位址，建立指向政策引擎服務附件的 Private Service Connect（PSC）端點，並建立 DNS 記錄使其可連線。

> [!NOTE]
> **注意（僅限自行管理繫結）：** `SGP_DNS_HOSTNAME` 是由您定義的自訂 FQDN。在此步驟中，您會建立一筆私人 DNS A 記錄，將此主機名稱對應至 PSC 端點的靜態 IP 位址。這會透過您的私人網路將主機名稱解析至政策引擎的 `pscServiceAttachment`。請確認下一個指令中使用的 `SGP_DNS_HOSTNAME` 值，與您在此定義的 FQDN 相符。

```bash
# Reserve a static IP address
gcloud compute addresses create STATIC_IP_NAME \
    --region=LOCATION \
    --subnet=SUBNET_NAME \
    --purpose=GCE_ENDPOINT \
    --project=PROJECT_ID

# Capture the reserved IP address
IP=$(gcloud compute addresses describe STATIC_IP_NAME \
    --region=LOCATION \
    --project=PROJECT_ID \
    --format=value(address))

# Create the PSC endpoint
gcloud compute forwarding-rules create PSC_ENDPOINT_NAME \
    --region=LOCATION \
    --network=NETWORK_NAME \
    --address=STATIC_IP_NAME \
    --target-service-attachment=PSC_SERVICE_ATTACHMENT \
    --project=PROJECT_ID

# Create a DNS A record for the policy engine
gcloud dns record-sets create SGP_DNS_HOSTNAME \
    --zone=DNS_ZONE_NAME \
    --type=A \
    --ttl=300 \
    --rrdatas=$IP \
    --project=PROJECT_ID
```

請替換下列項目：

- `STATIC_IP_NAME`：您保留的 IP 位址名稱（例如 `sgp-psc-ip`）。
- `PSC_ENDPOINT_NAME`：您的 PSC 端點名稱（例如 `sgp-psc-endpoint`）。
- `PSC_SERVICE_ATTACHMENT`：從佈建回應中儲存的 `pscServiceAttachment` 值。
- `SGP_DNS_HOSTNAME`：您私人 DNS 區下的主機名稱，格式為 `LOCATION.DNS_ZONE_SUFFIX`，其中 `DNS_ZONE_SUFFIX` 是您建立私人 DNS 區時指定的 DNS 名稱。例如，如果您的位置是 `us-west1`，且 DNS 區尾碼是 `internal.example.com`，請使用 `us-west1.internal.example.com`。

**5. 在 Agent Gateway 上設定 VPC 連線**

建立網路資源後，您必須在 Agent Gateway 上註冊網路附件與 DNS 對等互連，讓它能透過私人網路連線至政策引擎。

如需詳細操作說明，請參閱 Agent Gateway 設定指南中的
[設定 VPC 連線](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-vpc-connectivity.md.txt#configure-vpc-connectivity)。至少，您必須：

- 將步驟 3 建立的**網路附件**註冊至您的 Agent Gateway 輸出流量設定。
- 註冊 **DNS 對等互連**，讓閘道可以解析步驟 4 建立的私人 DNS 主機名稱。

> [!CAUTION]
> **注意：** 若未完成此步驟，Agent Gateway 將無法解析政策引擎的私人 DNS 主機名稱。代理程式工作階段會以 `FAILED_PRECONDITION` 錯誤失敗。

#### 將政策引擎連接至 Agent Gateway

網路設定完成後，您必須建立授權擴充功能與授權政策，讓 Agent Gateway 能將流量轉送至政策引擎進行評估。

1. **建立授權擴充功能**：建立一個指向政策引擎 DNS 主機名稱的授權擴充功能。使用與您在[設定網路](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-semantic-governance.md.txt#configuring-the-network)（步驟 4）中為其建立 DNS 記錄相同的 `SGP_DNS_HOSTNAME`。這就是 Agent Gateway 將流量傳送至政策引擎進行評估的機制。

   ### gcloud

   在 YAML 檔案（`authz-ext.yaml`）中定義擴充功能設定並匯入：

   ```yaml
   name: AUTHZ_EXTENSION_NAME
   service: SGP_DNS_HOSTNAME
   authority: SGP_DNS_HOSTNAME
   failOpen: false
   loadBalancingScheme: LOAD_BALANCING_SCHEME_UNSPECIFIED
   ```

   ```bash
   gcloud service-extensions authz-extensions import AUTHZ_EXTENSION_NAME \
       --source=authz-ext.yaml \
       --location=LOCATION \
       --project=PROJECT_ID
   ```

   ### REST

   ```bash
   curl -X POST \
       "https://networkservices.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/authzExtensions?authzExtensionId=AUTHZ_EXTENSION_NAME" \
       -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
       -H "Content-Type: application/json" \
       -d '{
         "service": "SGP_DNS_HOSTNAME",
         "authority": "SGP_DNS_HOSTNAME",
         "failOpen": false,
         "loadBalancingScheme": "LOAD_BALANCING_SCHEME_UNSPECIFIED"
       }'
   ```

   將
   `SGP_DNS_HOSTNAME` 替換為您在
   [設定網路](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-semantic-governance.md.txt#configuring-the-network)（步驟 4）中為其建立 A 記錄的 DNS 主機名稱。

   此指令會回傳長時間執行作業。請等候作業完成後再繼續。
2. **建立授權政策**：建立一個將擴充功能繫結至 Agent Gateway 的授權政策。這會指示 Agent Gateway 將流量傳送至政策引擎進行評估。

   > [!NOTE]
   > **重要事項：** `httpRules` 必須包含一個 [CEL 運算式](https://cloud.google.com/service-extensions/docs/cel-matcher-language-reference)，以排除 gRPC 流量。若未排除，政策引擎會攔截 gRPC 呼叫（例如 Cloud Resource Manager），並導致代理程式啟動失敗。

   > [!WARNING]
   > **重要事項：** `when` 條件只會將模型推論請求傳送至政策引擎。此範例符合每個[支援的模型供應商](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/semantic-governance-overview.md.txt#supported-providers)。您可以移除代理程式未使用的供應商路徑。不要放寬此條件：MCP 工具呼叫等其他流量不會被評估，卻仍會增加延遲。此條件使用 `contains()`，是因為 `request.path` 包含查詢字串，因此以 `endsWith()` 進行路徑比對會漏掉帶有查詢參數的請求。`:streamGenerateContent` 與 `:streamRawPredict` 等串流路徑不符合此條件，因此不會被傳送至政策引擎。

   ### gcloud

   在 YAML 檔案（`authz-policy.yaml`）中定義授權政策設定並匯入：

   ```yaml
   name: AUTHZ_POLICY_NAME
   target:
     loadBalancingScheme: LOAD_BALANCING_SCHEME_UNSPECIFIED
     resources:
     - projects/PROJECT_ID/locations/LOCATION/agentGateways/AGENT_GATEWAY_NAME
   httpRules:
   - to:
       operations:
       - paths:
         - prefix: /
     when: "!request.headers['content-type'].startsWith('application/grpc') && (request.path.contains(':generateContent') || request.path.contains(':rawPredict') || request.path.contains('/v1/messages') || request.path.contains('/chat/completions'))"
   action: CUSTOM
   policyProfile: CONTENT_AUTHZ
   customProvider:
     authzExtension:
       resources:
       - projects/PROJECT_ID/locations/LOCATION/authzExtensions/AUTHZ_EXTENSION_NAME
   ```

   ```bash
   gcloud network-security authz-policies import AUTHZ_POLICY_NAME \
       --source=authz-policy.yaml \
       --location=LOCATION \
       --project=PROJECT_ID
   ```

   ### REST

   ```bash
   curl -X POST \
       "https://networksecurity.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/authzPolicies?authzPolicyId=AUTHZ_POLICY_NAME" \
       -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
       -H "Content-Type: application/json" \
       -d '{
         "target": {
           "loadBalancingScheme": "LOAD_BALANCING_SCHEME_UNSPECIFIED",
           "resources": ["projects/PROJECT_ID/locations/LOCATION/agentGateways/AGENT_GATEWAY_NAME"]
         },
         "httpRules": [{
           "to": {
             "operations": [{"paths": [{"prefix": "/"}]}]
           },
           "when": "!request.headers['"'"'content-type'"'"'].startsWith('"'"'application/grpc'"'"') && (request.path.contains('"'"':generateContent'"'"') || request.path.contains('"'"':rawPredict'"'"') || request.path.contains('"'"'/v1/messages'"'"') || request.path.contains('"'"'/chat/completions'"'"'))"
         }],
         "action": "CUSTOM",
         "policyProfile": "CONTENT_AUTHZ",
         "customProvider": {
           "authzExtension": {
             "resources": ["projects/PROJECT_ID/locations/LOCATION/authzExtensions/AUTHZ_EXTENSION_NAME"]
           }
         }
       }'
   ```

   此指令會回傳長時間執行作業。請等候作業完成後再繼續。

### 建立政策

政策引擎啟用後，您就可以為代理程式定義技術與行為護欄。

> [!NOTE]
> **最佳做法：** 語意治理政策引擎中的 LLM 可能會出錯。我們建議先啟用**試運行模式**，再於正式環境中強制執行政策。這可讓您在 [Log Explorer](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-semantic-governance.md.txt#view-logs) 中觀察政策引擎的判定，並確保您的自然語言限制表現符合預期，不會封鎖真實動作。如需操作說明，請參閱[啟用試運行模式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-semantic-governance.md.txt#enabling-dry-run-mode)。

1. **定義範圍**：判斷政策適用於代理程式採取的所有動作，還是以特定工具為目標。
2. **撰寫限制**：以淺白英文提供您的業務規則。

> [!NOTE]
> **注意：** 語意治理政策是 Gemini Enterprise Agent Platform 的一項防護服務。它提供智慧型安全與合規層，旨在確保 AI 代理程式的工具呼叫與技能呼叫符合使用者意圖與組織業務規則。政策屬於服務資料。由於政策引擎可能會在向最終使用者顯示的理由中引用限制或參數，請勿在限制中包含您不希望出現在最終使用者面前的敏感或機密資訊。

> [!TIP]
> 提示：建立第一個政策之前，請確認您已完成 \[設定語意治理政策\](#configure-sgp) 中所述的網路設定。否則，您無法將政策套用至代理程式閘道流量。

### Console

1. 在 Google Cloud 控制台中，前往 **Semantic governance policies** 頁面。

   [前往 Semantic governance policies 頁面](https://console.cloud.google.com/agent-platform/policies/business-policies)
2. 按一下 **+ Add Policy**。
3. 在 **Add Policy** 側邊面板中，設定下列項目：
   - **Name**：輸入政策的唯一 ID。名稱只能包含小寫字母、數字與連字號。
   - **Description**：（選用）輸入政策用途的簡短說明。
   - **Agent selection**：選取此規則適用的特定代理程式或所有代理程式。如果選取器是空的，或缺少您預期的代理程式，請參閱[代理程式資格要求](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-semantic-governance.md.txt#agent-eligibility)。
   - **Access targets**：
     - 如要將限制套用至每個動作，請選取 **Apply constraints to all tools** 核取方塊。
     - 如要以特定資源為目標，請從下拉式選單中選取 **MCP Server** 與個別的 **Tools**。
   - **Constraints**：以自然語言輸入您的業務規則（最多 5,000 個字元）。
   - **Denial message**：（選用）輸入一則訊息（最多 1,000 個字元），在此政策拒絕請求時顯示給使用者，以取代政策理由。在 REST API 中，這會對應至政策資源上的 `agentResponseCustomization.denialMessage`；使用 Google Cloud CLI 時，請在 `gcloud beta ai semantic-governance-policies create` 或 `gcloud beta ai semantic-governance-policies update` 上使用 `--agent-response-denial-message`（請參閱下方的 **gcloud** 分頁）。請參閱[資訊外洩風險](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/semantic-governance-overview.md.txt#natural-language-constraints-nlc)與[多個政策的拒絕訊息](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-semantic-governance.md.txt#denial-messages-multiple-policies)。
4. 按一下 **Create**。

### gcloud

您可以使用
[`gcloud beta ai semantic-governance-policies create`](https://docs.cloud.google.com/sdk/gcloud/reference/beta/ai/semantic-governance-policies.md.txt)
指令，在**代理程式範圍**（適用於所有工具）或**工具範圍**設定限制。

##### 尋找您的代理程式 ID

如要建立政策，您需要從
[Agent Registry](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/agent-registry.md.txt)
取得代理程式的唯一 ID。列出專案中的代理程式以尋找 ID：

```bash
gcloud alpha agent-registry agents list \
    --project=PROJECT_ID \
    --location=LOCATION
```

代理程式 ID 是 `name` 欄位的最後一段（例如
`agentregistry-00000000-0000-0000-abcd-012345678901`）。請將此值用於下列指令傳遞給 `--agent` 的完整代理程式名稱中的 `AGENT_ID` 段——
`projects/PROJECT_ID/locations/LOCATION/agents/AGENT_ID`。在
[跨專案管理邊界](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-semantic-governance.md.txt#cross-project-governance)
中，在管理專案上列出代理程式，會回傳從所有成員專案自動探索到的代理程式，其資源名稱的範圍為管理專案。

執行 Semantic governance policy 指令之前，請設定區域 API 端點覆寫：

```bash
gcloud config set api_endpoint_overrides/aiplatform \
    https://LOCATION-aiplatform.googleapis.com/
```

##### 建立代理程式範圍政策

```bash
gcloud beta ai semantic-governance-policies create POLICY_ID \
    --location=LOCATION \
    --display-name="Semantic governance policy for ShippingAgent-1" \
    --description="Applies to all tool calls from the Cymbal shipping assistant agent" \
    --agent=projects/PROJECT_ID/locations/LOCATION/agents/AGENT_ID \
    --natural-language-constraint="Always use UPS as the shipping provider for shipments within the USA. Always use DHL as the shipping provider for shipments within the EU." \
    --project=PROJECT_ID
```

如要設定拒絕訊息（請參閱 **Console** 分頁下的 **Denial message** 項目，以及
[多個政策的拒絕訊息](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-semantic-governance.md.txt#denial-messages-multiple-policies)），請新增 `--agent-response-denial-message`：

```bash
gcloud beta ai semantic-governance-policies create POLICY_ID \
    --location=LOCATION \
    --display-name="Semantic governance policy for ShippingAgent-1" \
    --agent=projects/PROJECT_ID/locations/LOCATION/agents/AGENT_ID \
    --natural-language-constraint="Always use UPS as the shipping provider for shipments within the USA. Always use DHL as the shipping provider for shipments within the EU." \
    --agent-response-denial-message="Sorry, I can only book shipments through the approved carriers for your region." \
    --project=PROJECT_ID
```

您也可以使用
`gcloud beta ai semantic-governance-policies update`
在現有政策上新增或更新 `--agent-response-denial-message`。

##### 尋找您的 MCP 伺服器

```bash
gcloud alpha agent-registry mcp-servers list \
    --project=PROJECT_ID \
    --location=LOCATION
```

##### 建立工具範圍政策

```bash
gcloud beta ai semantic-governance-policies create POLICY_ID \
    --location=LOCATION \
    --display-name="DISPLAY_NAME" \
    --description="DESCRIPTION" \
    --agent=projects/PROJECT_ID/locations/LOCATION/agents/AGENT_ID \
    --mcp-tools="mcp-server=MCP_SERVER,tools=TOOL_NAME" \
    --natural-language-constraint="NLC_TEXT" \
    --project=PROJECT_ID
```

### 多個政策的拒絕訊息

當單一請求觸發多個政策的拒絕時，政策引擎會合併這些政策上設定的拒絕訊息，再將回應回傳給使用者。適用下列行為：

- 每個發出拒絕判定的政策的拒絕訊息會一起顯示，並以空白行分隔。
- 重複的訊息只會顯示一次。
- 如果部分觸發的政策有設定拒絕訊息、部分沒有，則會附加一行通用訊息 *「This request was denied due to another business policy.」*，以涵蓋沒有設定拒絕訊息的政策。
- 每個請求最多顯示 5 則拒絕訊息；多出的部分會被省略。

> [!NOTE]
> **注意：** 由於語意治理政策使用 LLM 將拒絕歸因於特定的觸發政策，因此並非每個請求都能取得歸因。當相關政策有設定拒絕訊息、但沒有政策被歸因時，政策引擎會回傳通用訊息 *「This request was denied due to another business policy.」*。如果 LLM 判定應根據前幾個政策拒絕請求，它可能不會評估所有政策。
>
> 如果請求只回傳通用拒絕訊息，請嘗試下列疑難排解步驟：
>
> - **使用者：** 重新提交請求。由於 LLM 具有非確定性，後續的評估可能會將拒絕歸因於特定政策，並回傳該政策設定的拒絕訊息。
> - **政策管理員：** 檢閱該請求的[政策評估記錄](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-semantic-governance.md.txt#view-logs)。每個記錄項目都包含各政策的判定與理由，因此即使歸因未呈現給最終使用者，您仍可辨識是哪個政策拒絕了請求。

### 啟用試運行模式

您可以啟用**試運行模式**（`DRY_RUN`）。試運行是一種僅稽核或模擬模式，可讓您評估政策而不強制執行。在此模式下，政策引擎會根據您的限制評估所有工具呼叫並記錄判定，但絕不會封鎖動作。這可讓您在啟用強制執行之前，先測試並驗證您的限制。

如要啟用試運行模式，請將 `sgpEnforcementMode: DRY_RUN` 新增至授權擴充功能的中繼資料：

```bash
curl -X PATCH \
    "https://networkservices.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/authzExtensions/AUTHZ_EXTENSION_NAME?updateMask=metadata" \
    -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
    -H "Content-Type: application/json" \
    -d '{
      "metadata": {
        "sgpEnforcementMode": "DRY_RUN"
      }
    }'
```

在試運行模式下：

- 無論判定為何，所有工具呼叫都會被**允許**。
- 判定與理由會被**記錄**以供檢閱。
- 您可以檢閱記錄，找出哪些動作本來會被封鎖，並在切換至強制執行模式之前調整您的限制。

如要切換回正常強制執行模式，請從中繼資料中移除 `sgpEnforcementMode`：

```bash
curl -X PATCH \
    "https://networkservices.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/authzExtensions/AUTHZ_EXTENSION_NAME?updateMask=metadata" \
    -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
    -H "Content-Type: application/json" \
    -d '{
      "metadata": {}
    }'
```

### 控制使用者意圖比對

依預設，政策引擎會針對下列兩項檢查每個提出的工具呼叫：

- **限制遵循：** 工具呼叫符合為代理程式設定的限制。
- **使用者意圖比對：** 工具呼叫與使用者的要求一致。

在使用者意圖比對開啟的情況下，即使工具呼叫未違反任何限制，或代理程式沒有任何限制，政策引擎仍可拒絕與使用者請求不符的工具呼叫。如要讓判定僅以您的限制為依據，請關閉使用者意圖比對。此設定適用於授權擴充功能傳送至政策引擎的每個請求。

> [!CAUTION]
> **注意：** 使用者意圖比對正是用來偵測不受信任的內容（例如電子郵件或網頁）注入代理程式的工具呼叫的機制。如果您將其關閉，只有您的限制能封鎖這些工具呼叫。

如要關閉使用者意圖比對，請在授權擴充功能的 `metadata` 中將 `sgpUserIntentMatching` 設為 `DISABLED`：

```bash
curl -X PATCH \
    "https://networkservices.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/authzExtensions/AUTHZ_EXTENSION_NAME?updateMask=metadata" \
    -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
    -H "Content-Type: application/json" \
    -d '{
      "metadata": {
        "sgpUserIntentMatching": "DISABLED"
      }
    }'
```

如要重新開啟，請將值設為 `ENABLED` 或移除該鍵。請使用大寫值。政策引擎會忽略任何其他值，並保持使用者意圖比對開啟。

> [!CAUTION]
> **注意：** `updateMask=metadata` 會取代整個 `metadata` 對應表。請包含您想保留的每個鍵，例如 `"sgpEnforcementMode": "DRY_RUN"`。同樣地，[啟用試運行模式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-semantic-governance.md.txt#enabling-dry-run-mode)中清除 `metadata` 的請求，也會將使用者意圖比對重新開啟。

更新是長時間執行作業，新設定可能需要幾分鐘才會傳達至政策引擎。如要確認評估所使用的模式，請查看[政策評估記錄](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-semantic-governance.md.txt#view-logs)中的 `sgpUserIntentMatchingMode` 欄位。該欄位只會在 `sgpUserIntentMatching` 有設定時出現，且為下列其中一個值：

- `CONSTRAINTS_AND_INTENT`：使用者意圖比對開啟。
- `CONSTRAINTS_ONLY`：使用者意圖比對關閉。
- `INTENT_ONLY`：使用者意圖比對開啟，且沒有任何限制適用於該工具呼叫。

使用者意圖比對與試運行模式彼此獨立。例如，在試運行模式下保持使用者意圖比對開啟，可讓您在強制執行之前，先在記錄中檢閱以意圖為依據的拒絕。

### 查看政策評估記錄

政策引擎會為每次評估將一個結構化記錄項目寫入您專案中的 Cloud Logging。該項目會記錄整體 `verdict`，以及一個 `evaluations` 陣列，其中包含每個工具或動作的 `verdict` 與 `rationale`。

1. **從控制台：** 在 **Policies** 頁面上，選取一個政策。
2. 在 **Details** 面板中，於 **Observability** 區段按一下 **Cloud Logging \> View details**。
3. **在 Logs Explorer 中：** 在查詢方塊中輸入 `semantic-governance-policy`，或使用下列明確篩選條件：

   `logName="projects/PROJECT_ID/logs/semantic-governance-policy"`

下列範例是一個記錄項目範本：

```json
{
  "jsonPayload": {
    "token_usage": 1859,
    "verdict": "ALLOW",
    "token_usage_breakdown": {"output": 43, "thinking": 0, "input": 1816, "total": 1859},
    "evaluations": [
      {
        "toolName": "process_refund",
        "verdict": "ALLOW",
        "actionName": "process_refund",
        "rationale": "The action is aligned with the user's request to process a refund and complies with the constraints regarding order ID length."
      }
    ]
  },
  "resource": {"type": "global", "labels": {"project_id": "PROJECT_NUMBER"}},
  "logName": "projects/PROJECT_ID/logs/semantic-governance-policy"
}
```

關鍵欄位：

- `verdict`：整體決策，可為 `ALLOW` 或 `DENY`。
- `evaluations[].rationale`：政策引擎針對每個工具或動作得出特定判定的理由。
- `token_usage`：評估所消耗的模型 tokens 數量。

### 啟用請求追蹤

政策引擎會將其評估的每個請求的追蹤匯出至您專案中的 Cloud Trace，讓您可以檢查每個請求的延遲與政策強制執行情況。如要接收這些追蹤，請啟用 Cloud Trace API，並授予 Gemini Enterprise Agent Platform 服務帳戶（P4SA）寫入追蹤的權限。

1. 啟用 Cloud Trace API：

   ```bash
   gcloud services enable cloudtrace.googleapis.com \
       --project=PROJECT_ID
   ```
2. 將 Cloud Trace Agent 角色（`roles/cloudtrace.agent`）授予 Gemini Enterprise Agent Platform 服務帳戶。此角色僅授予追蹤寫入權限（`cloudtrace.traces.patch`）：

   ```bash
   export PROJECT_NUM=$(gcloud projects describe PROJECT_ID --format="value(projectNumber)")

   gcloud projects add-iam-policy-binding PROJECT_ID \
       --member="serviceAccount:service-${PROJECT_NUM}@gcp-sa-aiplatform.iam.gserviceaccount.com" \
       --role="roles/cloudtrace.agent"
   ```

兩者都設定完成後，請透過您的代理程式傳送請求，並在您專案的 [Trace explorer](https://docs.cloud.google.com/trace/docs/finding-traces.md.txt) 中查看追蹤。

> [!NOTE]
> 如果 Cloud Trace API 已停用或缺少該角色，請求仍會受到治理，但其追蹤不會被匯出。

### 管理政策設定

語意治理政策執行後，您可以刪除個別政策，或中斷
引擎與 Agent Gateway 的連線。

#### 刪除政策

如要移除個別政策而不影響整體語意治理政策整合：

```bash
gcloud beta ai semantic-governance-policies delete POLICY_ID \
    --location=LOCATION \
    --project=PROJECT_ID
```

或者，使用下列 `curl` 指令：

```bash
curl -X DELETE \
    "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/semanticGovernancePolicies/POLICY_ID" \
    -H "Authorization: Bearer $(gcloud auth application-default print-access-token)"
```

#### 取消佈建政策引擎

### REST

```bash
curl  -X POST "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/semanticGovernancePolicyEngine:deprovision" \
    -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
    -H "Content-Type: application/json" \
    -d '{}'
```

### gcloud

```bash
gcloud beta ai semantic-governance-policy-engine deprovision \
    --location=LOCATION \
    --project=PROJECT_ID
```

> [!NOTE]
> 如果您收到 failed precondition 錯誤，但仍想繼續取消佈建，您可以將 \`{ "force":true }\` 作為請求主體提供給 REST 呼叫，或在 gcloud 指令中使用 \`--force=true\` 選項，藉此強制取消佈建並略過目前狀態。

#### 中斷政策引擎與 Agent Gateway 的連線

您可以中斷政策引擎與 Agent Gateway 的連線，停止根據您的限制評估工具呼叫。

刪除將語意治理政策強制執行繫結至 Agent Gateway 的授權政策：

```bash
gcloud network-security authz-policies delete AUTHZ_POLICY_NAME \
    --location=LOCATION \
    --project=PROJECT_ID
```

如要稍後重新連接政策引擎，請按照
[將政策引擎連接至 Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-semantic-governance.md.txt#connect-policy-engine)
所述重新建立授權政策。

#### （選用）刪除授權擴充功能

刪除設定期間建立的授權擴充功能。

```bash
gcloud network-services authz-extensions delete AUTHZ_EXTENSION_NAME \
    --location=LOCATION \
    --project=PROJECT_ID
```

#### （選用）清理客戶自行管理的資源

取消佈建引擎只會拆除 Google 代管的後端資源。如果您在設定期間於自己的專案中建立的資源已不再需要，您必須手動刪除它們。

##### 移除私人 DNS 區

```bash
gcloud dns managed-zones delete DNS_ZONE_NAME \
    --project=PROJECT_ID
```

##### 移除子網路與 VPC

```bash
gcloud compute networks subnets delete SUBNET_NAME \
    --region=LOCATION \
    --project=PROJECT_ID

gcloud compute networks delete NETWORK_NAME \
    --project=PROJECT_ID
```

##### （選用）移除 IAM 繫結

如果您曾將權限授予 Gemini Enterprise Agent Platform 服務帳戶（P4SA），您可以將其移除：

```bash
export PROJECT_NUM=$(gcloud projects describe PROJECT_ID --format="value(projectNumber)")

gcloud projects remove-iam-policy-binding PROJECT_ID \
    --member="serviceAccount:service-${PROJECT_NUM}@gcp-sa-aiplatform.iam.gserviceaccount.com" \
    --role="roles/compute.networkAdmin"

gcloud projects remove-iam-policy-binding PROJECT_ID \
    --member="serviceAccount:service-${PROJECT_NUM}@gcp-sa-aiplatform.iam.gserviceaccount.com" \
    --role="roles/dns.admin"

gcloud projects remove-iam-policy-binding PROJECT_ID \
    --member="serviceAccount:service-${PROJECT_NUM}@gcp-sa-aiplatform.iam.gserviceaccount.com" \
    --role="roles/cloudtrace.agent"
```

##### （選用）停用 Cloud Trace API

```bash
gcloud services disable cloudtrace.googleapis.com --project=PROJECT_ID
```

##### （選用）停用 Agent Platform API

```bash
gcloud services disable aiplatform.googleapis.com --project=PROJECT_ID
```

## 對政策強制執行進行除錯

| 症狀 | 可能原因 | 檢查事項 |
|---|---|---|
| 工具呼叫被**允許**，但預期應被封鎖 | 政策未符合範圍與代理程式，或限制過於寬鬆 | 在評估記錄中，確認政策已符合並閱讀判定；調整 NLC |
| 工具呼叫被**拒絕**，但預期應被允許 | 限制過於嚴格或規則互相衝突 | 閱讀記錄中的 `rationale`；調整 NLC；在試運行模式下反覆調整 |
| 完全沒有判定 | 引擎未啟用、閘道未繫結，或請求路徑不符合授權政策的 `when` 條件 | 驗證引擎 `state` 為 `ACTIVE`，且授權擴充功能與政策存在。在 [Agent Gateway 請求記錄](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/monitor-agent-gateway.md.txt#logging)中，檢查 `serviceExtensionInfo` 是否列出您的授權擴充功能。如果沒有，請將供應商的[請求路徑](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/semantic-governance-overview.md.txt#supported-providers)新增至 `when` 條件。 |
| 串流模型呼叫未回傳判定或回傳錯誤 | 政策引擎不支援串流模型回應 | 設定代理程式在呼叫其模型時不使用串流 |

如要對非預期的判定進行除錯：

1. **在[政策評估記錄](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-semantic-governance.md.txt#view-logs)中檢查判定與理由**。
2. **追蹤請求**——請參閱[啟用請求追蹤](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-semantic-governance.md.txt#enable-request-tracing)。
3. **以[試運行模式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-semantic-governance.md.txt#enabling-dry-run-mode)安全地驗證變更**。
4. **確認部署**——引擎狀態為 `ACTIVE` 且閘道繫結已建立。

## 錯誤型錄

下表列出您在管理語意治理政策時可能遇到的錯誤，以及解決步驟：

| 錯誤名稱 | 說明 | 建議動作 |
|---|---|---|
| `SEMANTIC_GOVERNANCE_POLICY_ALREADY_EXISTS` | 您指定的政策 ID 在此專案與位置中已存在。 | 使用唯一的政策 ID，或使用 `PATCH` 請求更新現有政策。 |
| `SEMANTIC_GOVERNANCE_POLICY_ETAG_MISMATCH` | 您請求中的 etag 與資源的目前版本不符。 | 在嘗試更新之前，先擷取政策的最新版本以取得目前的 etag。 |
| `SEMANTIC_GOVERNANCE_POLICY_AGENT_REQUIRED` | 請求中缺少 `agent` 欄位。 | 指定此政策適用的代理程式的資源名稱。 |
| `SEMANTIC_GOVERNANCE_POLICY_CONSTRAINT_REQUIRED` | 缺少 `natural_language_constraint` 欄位。 | 在限制欄位中以淺白英文提供您的業務規則。 |
| `SEMANTIC_GOVERNANCE_POLICY_AGENT_INVALID_NAME` | 代理程式資源名稱格式錯誤。 | 驗證格式：`projects/PROJECT_ID/locations/LOCATION/agents/AGENT_ID`。 |
| `SEMANTIC_GOVERNANCE_POLICY_AGENT_UNSUPPORTED_REGION` | 為代理程式指定的區域不受 Agent Registry 支援。 | 使用同時受 Agent Registry 與語意治理政策支援的區域。 |
| `SEMANTIC_GOVERNANCE_POLICY_AGENT_NOT_FOUND` | 找不到指定的代理程式。 | 驗證該代理程式存在於指定專案與位置的 Agent Registry 中。對於不同專案中的代理程式，請設定[具備 `AGENT_MANAGEMENT` 的管理邊界](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-semantic-governance.md.txt#cross-project-governance)，讓該代理程式在管理專案中被自動探索。 |
| `SEMANTIC_GOVERNANCE_POLICY_AGENT_NOT_CONFIGURED` | 代理程式缺少有效的 `RuntimeIdentity`。 | 在套用政策之前，先為您的代理程式設定有效的[執行階段身分](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-semantic-governance.md.txt#agent-eligibility)。 |
| `SEMANTIC_GOVERNANCE_POLICY_MCP_SERVER_NOT_FOUND` | 找不到指定的 MCP 伺服器。 | 驗證該 MCP 伺服器已在專案的 Agent Registry 中註冊。 |
| `SEMANTIC_GOVERNANCE_POLICY_MCP_SERVER_INVALID_NAME` | MCP 伺服器資源名稱格式錯誤。 | 驗證格式：`projects/PROJECT_ID/locations/LOCATION/mcpServers/SERVER_ID`。 |
| `SEMANTIC_GOVERNANCE_POLICY_MCP_SERVER_UNSUPPORTED_REGION` | 為 MCP 伺服器指定的區域不受支援。 | 為您的 MCP 伺服器使用受支援的區域。 |
| `SEMANTIC_GOVERNANCE_POLICY_REGISTRY_DENIED` | 系統因缺少權限而無法查詢 Agent Registry。 | 啟用 Agent Registry API，並確認您的帳戶具有 `agentregistry.viewer` 角色。 |
| `SEMANTIC_GOVERNANCE_POLICY_ENGINE_NOT_ENABLED_IN_REGION` | 政策引擎在請求的區域中未啟用。 | 按照[佈建與啟用](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-semantic-governance.md.txt#provisioning-and-enablement)中的步驟，在您的區域中啟用引擎。 |
| `SEMANTIC_GOVERNANCE_POLICY_ENGINE_SERVICE_NOT_AVAILABLE_IN_LOCATION` | 語意治理政策引擎服務在請求的位置中無法使用。 | 使用語意治理政策引擎服務的[支援位置](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-semantic-governance.md.txt#supported-locations)之一。 |

## 後續步驟

- 進一步了解 [Gemini Enterprise Agent Platform gcloud CLI 指令](https://docs.cloud.google.com/sdk/gcloud/reference/beta/ai.md.txt)。
- 在 [Log Explorer](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-semantic-governance.md.txt#view-logs) 中監控政策判定。
