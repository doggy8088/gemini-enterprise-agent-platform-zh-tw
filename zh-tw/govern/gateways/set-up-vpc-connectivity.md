---
title: "設定 VPC 連線"
original_title: "Set Up VPC Connectivity"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-vpc-connectivity"
lastmod: "2026-11-20T23:55:12+00:00"
---

本文件引導您在部署 Agent Gateway 時設定 VPC 連線，使其能與您機構中的 VPC 網路私下通訊。

設定 VPC 連線可讓您做到下列事項：

- **強制執行 VPC 輸出流量**：使用 `PRIVATE_RANGES_ONLY` 或 `ALL_TRAFFIC` 模式，將源自代理程式的流量經由 Private Service Connect 網路連結路由至您的 VPC 網路。
- **靜態來源 IP 位址範圍**：輸出流量使用您的 Private Service Connect 網路連結子網路的私人 IP 位址範圍作為來源 IP 位址。此靜態來源 IP 範圍可讓您為 VPC 網路設定防火牆政策，以治理來自閘道的流量。
- **自訂 DNS 解析**：使用 Cloud DNS 對等互連，直接從代理程式解析內部私域名稱與外部網域名稱。
- **邊界安全**：使用 VPC Service Controls 服務邊界保護代理程式通訊。
- **私人或自我簽署憑證驗證**：連線至使用私人 CA 或自我簽署憑證的目的地。

若要設定 VPC 連線，您會建立 *Agent Gateway 連線範本*（`AgentConnectivityTemplate`），在其中定義並管理 Agent Gateway 執行個體的輸出網路設定。

## VPC 連線的運作方式

當您以連線範本部署 Agent Gateway 時，閘道會使用 Private Service Connect 介面，將對外代理程式流量路由至您指定的 VPC 網路。

### VPC 輸出模式

您可以使用連線範本中的 `vpcEgress` 設定，設定閘道如何透過網路連結路由流量。

- **前往私人 IP 位址範圍的流量（`PRIVATE_RANGES_ONLY`）**：僅將目的地為私人 IP 位址範圍的流量路由至您的 VPC 網路。對外流量只有在目的地 IP 位址落入下列範圍之一時，才會路由至您的 VPC 網路：

  - **RFC 1918**：`10.0.0.0/8`、`172.16.0.0/12`、`192.168.0.0/16`
  - **RFC 6598**：`100.64.0.0/10`
  - **Class E**：`240.0.0.0/4`
  - **`private.googleapis.com`**：`199.36.153.8/30`
  - **`restricted.googleapis.com`**：`199.36.153.4/30`
  - **Google API 的 PSC 端點**：如果您在 VPC 網路中使用內部私人 IP 位址，為 Google API 部署自訂 Private Service Connect 端點，前往此端點的流量會透過您的 VPC 網路路由。請確認連線範本中已設定 Cloud DNS 對等互連，讓 Agent Gateway 能正確地將 Google API 網域解析至您的內部 PSC 端點 IP 位址。

  對標準公開 Google API 的請求會使用 Private Google Access 自動處理，而連往網際網路的流量則直接透過 Agent Gateway 路由，不經過您的 VPC 網路。
- **前往所有 IP 位址範圍的流量（`ALL_TRAFFIC`）**：將源自代理程式的所有對外流量都透過您的 VPC 網路路由，包括公開網際網路、外部 SaaS API 與非 RFC 1918 位址。

  - **路由與安全**：由於此設定會將所有對外流量路由至您的 VPC，您須負責管理其路由與安全。請確認您的 VPC 網路具有預設路由（`0.0.0.0/0`），可將此流量轉送至您的對外閘道或安全設備（例如下一個躍點防火牆或 Cloud Interconnect 介面）。
  - **公開網際網路輸出**：Agent Gateway 會將對外流量送入您的 VPC 網路，再由其透過 Private Service Connect 網路連結子網路上的 [Cloud NAT 閘道](https://docs.cloud.google.com/nat/docs/overview)連往公開網際網路。如果您為 Cloud NAT 閘道指派[靜態外部 IP 位址](https://docs.cloud.google.com/nat/docs/ports-and-addresses#addresses)，遠端服務就能依據這些來源 IP 位址，將代理程式的輸出流量加入許可清單。
  - **VPC Service Controls**：輸出模式必須設為 `ALL_TRAFFIC`，才能支援 VPC Service Controls 服務邊界。

### DNS 解析與流量路由

Agent Gateway 預設使用公開遞迴 DNS 解析網域名稱。如果您的代理程式需要存取 VPC 網路中以私域名稱託管的內部工作負載、私人工具或 Google API（例如 `corp.internal.` 或 PSC 端點），您可以設定 Cloud DNS 對等互連，將 DNS 查詢轉送至您網路的私人 Cloud DNS 代管區域。

下表彙整在以 `ALL_TRAFFIC` 模式設定 VPC 連線時，不同目的地的 Cloud DNS 對等互連需求與流量路由行為：

| 流量目的地 | 是否需要 Cloud DNS 對等互連？ | DNS 解析 | 輸出路徑 |
|---|---|---|---|
| **私人 IP 服務**（RFC 1918／內部） | **是**（例如 `corp.internal.`） | 使用與目標 VPC 網路的私人 Cloud DNS 代管區域的 Cloud DNS 對等互連進行解析。 | 流量透過網路連結進入您的 VPC 網路，以連線至內部工作負載。 |
| **具有私人 IP 的公開主機名稱**（分割視野 DNS） | **否** | 在閘道 Proxy 使用標準公開遞迴 DNS 解析，不需要 Cloud DNS 對等互連。 | 流量透過網路連結進入您的 VPC 網路，以連線至內部工作負載。 |
| **公開網際網路與 SaaS API**（外部網域） | **否** | 在閘道 Proxy 使用標準公開遞迴 DNS 解析，不需要 Cloud DNS 對等互連。 | 流量透過網路連結進入您的 VPC 網路，並使用子網路上設定的 Cloud NAT 連往公開網際網路。 |
| **Google Cloud API**（標準，未使用 VPC Service Controls） | **否** | 在閘道 Proxy 使用標準公開遞迴 DNS 解析，不需要 Cloud DNS 對等互連。 | 流量透過網路連結進入您的 VPC 網路，並使用子網路上啟用的 Private Google Access 私下路由，不使用 Cloud NAT 或 DNS 對等互連。 |
| **Google Cloud API**（使用 VPC Service Controls） | **是**（針對 `googleapis.com.`） | 使用私人 Cloud DNS 區域，解析至受限制的 Google API 範圍（`199.36.153.4/30`）或內部 Private Service Connect 端點。 | 流量透過網路連結進入您的 VPC 網路，以強制執行 VPC Service Controls 邊界安全規則^[1](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-vpc-connectivity.md.txt#vpcsc-note)^。 |
[**Table:** DNS resolution and traffic routing in `ALL_TRAFFIC` mode]

^1^ If requests fail with VPC Service Controls violations such as
`NETWORK_NOT_IN_SAME_SERVICE_PERIMETER` or
`SECURITY_POLICY_VIOLATED` on `compute.googleapis.com` or
`dns.googleapis.com` that reference the host project, verify that the
host project is in the same perimeter as the gateway project.

### TLS 憑證需求

透過 HTTPS 路由輸出流量時，Agent Gateway 會在 TLS 交握期間驗證目的地伺服器的 TLS 憑證鏈。HTTPS 連線的憑證需求，取決於目標端點使用的是公開信任的 Certificate Authority (CA)，還是私人／自我簽署 CA。

- **公開 CA**：Agent Gateway 預設信任由[公開信任的 Certificate Authority (CA)](https://docs.cloud.google.com/load-balancing/docs/backend-authenticated-tls-backend-mtls#public-roots-of-trust)核發、且符合標準[伺服器憑證需求](https://docs.cloud.google.com/load-balancing/docs/backend-authenticated-tls-backend-mtls#certificate-requirements)（包括與目標主機名稱相符的 Subject Alternative Name (SAN)）的憑證。

- **私人 CA 與自我簽署憑證**：如果您的目標目的地（VPC 網路中的代理程式、工具或 MCP 伺服器）使用私人 CA 或內部 PKI，您可以使用連線範本中的 `tlsConfig` 設定，設定自訂信任錨點。

  透過參照 Certificate Manager 的 `TrustConfig` 資源，您可以設定 Agent Gateway 只信任特定的私人 CA，或將私人根 CA 與公開信任的 CA（`PUBLICLY_TRUSTED_ROOTS`）結合使用。這可同時為公開與私人端點建立信任。

  如果您的代理程式連線至 Google Cloud API（`*.googleapis.com`）或其他公開 HTTPS 端點，您必須將 `additionalRoots` 設為 `PUBLICLY_TRUSTED_ROOTS`；若未設定此項，Agent Gateway 不會信任 `googleapis.com` 的 Google 簽署憑證。

  使用 `tlsConfig` 時請注意下列限制：
  - 使用 `trustConfig` 將流量路由至使用私人 CA 的目的地時，您必須手動輪替 PEM 檔案。目前不支援使用密鑰管理工具（例如 [Google Cloud 的 Secret Manager](https://docs.cloud.google.com/secret-manager/docs/overview)）自動輪替 PEM 檔案。
  - `trustConfig` 欄位在連線範本上設定後即不可變更，且 Agent Gateway 不會自動套用對已附加連線範本的 `tlsConfig` 所做的變更（例如更新 `additionalRoots`）。如需更新 TLS 設定的說明，請參閱[更新 VPC 輸出設定](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-vpc-connectivity#updating-egress-settings)。

如果 Agent Gateway 無法[驗證憑證鏈](https://docs.cloud.google.com/load-balancing/docs/backend-authenticated-tls-backend-mtls#validation-steps)，連線就會失敗。

## 必要角色與權限

若要為 Agent Gateway 設定 VPC 連線，請確認用於佈建的身分與閘道服務代理程式具有必要角色。

### 獨立專案部署

在閘道、網路連結與 VPC 網路位於相同專案的獨立專案中，適用標準 Agent Gateway 權限。詳情請參閱[必要權限](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-agent-gateway.md.txt#required-roles)。

如果您設定網路連結，建立或更新閘道或代理程式連線範本的身分（您的使用者帳戶或部署服務帳戶），還必須在網路連結上擁有 `compute.networkAttachments.use` 權限，例如透過包含網路連結的專案上的 Compute Network Admin 角色（`roles/compute.networkAdmin`）取得。Compute Network User 並不足夠。缺少此權限時，請求會失敗並回傳指名該網路連結的 `PERMISSION_DENIED` 錯誤。

此外，如果您設定 DNS 對等互連，Agent Gateway 會使用 Agent Gateway 服務代理程式（`service-AGENT_GATEWAY_PROJECT_NUMBER@gcp-sa-agentgateway.iam.gserviceaccount.com`）驗證 DNS 對等互連設定（以及任何網路連結與其子網路）。請在包含目標 VPC 網路、網路連結與私人 DNS 區域的專案上（在獨立部署中即為您自己的專案），授予服務代理程式下列角色：

- Compute Network Viewer (`roles/compute.networkViewer`)
- DNS Reader (`roles/dns.reader`)

這些角色不會自動授予。僅有網路連結而沒有 DNS 對等互連時，不需要這些角色。

缺少這些角色時，建立或更新設定了 DNS 對等互連的閘道或代理程式連線範本，會在驗證時失敗並回傳 `INVALID_ARGUMENT` 錯誤，指名該服務代理程式與缺少的角色。

### 共用 VPC 或跨專案部署

在 [Shared VPC](https://docs.cloud.google.com/vpc/docs/shared-vpc.md.txt) 部署中，您可以在服務專案或主專案中佈建 Agent Gateway。如果您在主專案中佈建閘道（Shared VPC 網路、子網路與網路連結也位於該專案），則適用[獨立專案權限](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-vpc-connectivity.md.txt#standalone-project-permissions)。

如果您在服務專案中佈建 Agent Gateway，而目標 VPC 網路、網路連結或私人 DNS 區域位於主專案（`TARGET_VPC_PROJECT_ID`），服務專案中的身分不會自動擁有驗證、附加或對等互連主專案中網路與 DNS 資源的權限。除了[標準 Agent Gateway 權限](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-agent-gateway#required-roles)之外，請在主專案上授予下列角色：

| 主體或身分 | 授予專案 | 必要 IAM 角色 | 用途 |
|---|---|---|---|
| **佈建身分^1^**（使用者帳戶或部署服務帳戶） | 主專案 (<var translate="no">TARGET_VPC_PROJECT_ID</var>) | - Compute Network Viewer (`roles/compute.networkViewer`) - DNS Reader (`roles/dns.reader`) - Network Connectivity Regional Endpoint Admin (`roles/networkconnectivity.regionalEndpointAdmin`) - Network Connectivity Consumer Network Admin (`roles/networkconnectivity.consumerNetworkAdmin`) - 包含網路連結的專案上的 Compute Network Admin (`roles/compute.networkAdmin`)，用於 `compute.networkAttachments.use` 權限 | 讓佈建身分能查看主專案網路與私人 DNS 資源（例如在 Google Cloud 控制台中）、管理區域端點，並使用網路連結。在建立或更新閘道期間，驗證目標 VPC 網路、子網路、網路連結與私人 DNS 區域的是 Agent Gateway 服務代理程式，而非佈建身分。 |
| **網路連結建立者**（建立 PSC 連結的管理員） | 主專案 (<var translate="no">TARGET_VPC_PROJECT_ID</var>) | - Compute Network User (`roles/compute.networkUser`) | 允許使用主專案中的 Shared VPC 子網路，建立 Private Service Connect 網路連結。 |
| **服務專案中的網路連結（建議）** ||||
| **Agent Gateway 服務代理程式^2^** | 主專案 (<var translate="no">TARGET_VPC_PROJECT_ID</var>) | - Compute Network User (`roles/compute.networkUser`) - Compute Network Viewer (`roles/compute.networkViewer`) - DNS Reader (`roles/dns.reader`) - DNS peer (`roles/dns.peer`) | 允許 Agent Gateway 服務代理程式使用主專案子網路進行網路連結、連接 Private Service Connect 介面以路由輸出流量、與主專案中的私人 Cloud DNS 區域對等互連，並讓服務代理程式在建立或更新閘道期間驗證目標 VPC 網路、子網路與私人 DNS 區域。 |
| **Agent Gateway 服務代理程式^2^** | 服務專案 (<var translate="no">AGENT_GATEWAY_PROJECT_ID</var>) | - Compute Network Viewer (`roles/compute.networkViewer`) | 讓服務代理程式在建立或更新閘道期間驗證 DNS 對等互連設定時，能讀取位於服務專案中的網路連結。服務代理程式的預設角色不包含 `compute.networkAttachments.get`。 |
| **主專案中的網路連結** ||||
| **Agent Gateway 服務代理程式^2^** | 主專案 (<var translate="no">TARGET_VPC_PROJECT_ID</var>) | - Compute Network Admin (`roles/compute.networkAdmin`)，或具有下列權限的自訂角色： - `compute.networkAttachments.get` - `compute.networkAttachments.update` - `compute.regionOperations.get` - Compute Network Viewer (`roles/compute.networkViewer`) - DNS Reader (`roles/dns.reader`) - DNS peer (`roles/dns.peer`) | 允許 Agent Gateway 服務代理程式更新主專案網路連結，以允許來自 Agent Gateway 租戶專案的連線、路由輸出流量、與主專案中的私人 Cloud DNS 區域對等互連，並讓服務代理程式在建立或更新閘道期間驗證目標 VPC 網路、子網路、網路連結與私人 DNS 區域。 |
[**Table:** Permissions needed for Shared VPC and cross-project deployments]

^1^ For the provisioning identity, basic project-level roles such as
Viewer (`roles/viewer`) or Editor (`roles/editor`) on the
host project are also sufficient.

^2^ The Agent Gateway Service Agent is formatted as:
`service-AGENT_GATEWAY_PROJECT_NUMBER@gcp-sa-agentgateway.iam.gserviceaccount.com`, where
`AGENT_GATEWAY_PROJECT_NUMBER` is the project
number of the project where you provision the Agent Gateway. For
Shared VPC deployments, this project can be either a service project or
the host project.

如果您將多個 Agent Runtime 服務專案連線至 Agent Gateway 主專案，您還必須在閘道專案上，授予每個 Agent Runtime 服務代理程式跨專案存取權。對於大規模部署，請參閱[使用 Google 群組擴展 Agent Runtime 服務專案](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-vpc-connectivity#scale-runtime-service-projects)。

## 設定 VPC 連線

> [!IMPORTANT]
> **Important:** If you have an existing Agent Gateway that was created without an Agent Gateway connectivity template, you must delete the gateway and recreate it with a new connectivity template.

若要以連線範本部署 Agent Gateway，請完成下列各節中的步驟。

### 建立 Private Service Connect 網路連結

在您的目標 VPC 網路中建立 Private Service Connect 網路連結。

請確認您的網路連結符合下列需求：

- **連線偏好**：將網路連結設定為[自動接受連線](https://docs.cloud.google.com/vpc/docs/about-network-attachments.md.txt#connection-policies)（`--connection-preference=ACCEPT_AUTOMATIC`）。
- **相同 VPC 網路需求**：網路連結子網路與為 DNS 對等互連設定的目標網路（`targetNetwork`）*必須位於完全相同的 VPC 網路中*。如果網路連結的子網路屬於與 DNS 對等互連目標網路不同的網路，設定驗證就會失敗。
- **VPC 網路 MTU 支援**：Agent Gateway 支援包含網路連結子網路的 VPC 網路，其[最大傳輸單位 (MTU)](https://docs.cloud.google.com/vpc/docs/mtu.md.txt)最高為 1,500 個位元組。如果該 VPC 網路使用較大的 MTU（例如巨型訊框），請[聯絡 Cloud Customer Care](https://docs.cloud.google.com/support/docs/customer-care-procedures.md.txt)，讓 Agent Gateway 供應者服務與您的自訂 VPC MTU 對齊。
- **子網路需求**：網路連結子網路請注意下列需求：
  - **子網路範圍**：網路連結子網路支援所有[有效範圍](https://docs.cloud.google.com/vpc/docs/subnets#valid-ranges)。
  - **子網路大小**：Agent Gateway 要求網路連結至少使用 `/28` 子網路。`/28` 子網路提供 12 個可用 IP 位址，足以供單一 Agent Gateway 執行個體使用。如果您打算將多個閘道連線至相同網路連結或子網路，請使用較大的子網路（例如 `/26` 或 `/24`），以避免 IP 位址耗盡。
  - **Private Google Access 需求**：您必須在託管網路連結的子網路上啟用 [Private Google Access](https://docs.cloud.google.com/vpc/docs/configure-private-google-access.md.txt)（`private_ip_google_access = true`）。
- **Shared VPC 部署**：對於 Shared VPC 部署，請參閱 [Shared VPC 部署拓撲](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-vpc-connectivity.md.txt#shared-vpc-topologies)。

請記下網路連結的完整資源 URI（例如 `projects/NETWORK_ATTACHMENT_PROJECT_NUMBER/regions/NETWORK_ATTACHMENT_REGION/networkAttachments/NETWORK_ATTACHMENT_NAME`）。您在後續步驟建立連線範本資源時會需要它。

### 選用：設定 DNS 對等互連

DNS 對等互連可讓 Agent Gateway 使用您 VPC 網路中 Cloud DNS 私人代管區域的記錄來解析 DNS 名稱。只有當您的代理程式需要解析私人內部網域名稱（例如 `corp.internal.`），或為 Google API 強制執行 VPC Service Controls（`googleapis.com.`）時，才需要 DNS 對等互連。公開網際網路網域，或未使用 VPC Service Controls 的標準 Google API，則不需要 DNS 對等互連。

Agent Gateway 僅支援最多單一傳遞躍點的[傳遞性 DNS 對等互連](https://docs.cloud.google.com/dns/docs/zones/zones-overview#dns_peering_limitations_and_key_points)，也就是最多三個 VPC 網路。例如，`vpc-net-a`（Agent Gateway 租戶網路）可以對等互連至 `vpc-net-b`（已連結的網路），而 `vpc-net-b` 再對等互連至 `vpc-net-c`（遠端網路），以跨越整條鏈解析 DNS 查詢。

若要設定 DNS 對等互連，請執行下列步驟：

1. 在您的目標 VPC 網路中[設定私人 DNS 區域](https://docs.cloud.google.com/dns/docs/zones/zones-overview.md.txt)。若要為私人 DNS 區域新增 DNS 記錄，請參閱[新增資源記錄集](https://docs.cloud.google.com/dns/docs/records.md.txt#add-rrset)。

2. 收集下列資訊，以設定連線範本啟用對等互連：

   - **目標網路 URI（`targetNetwork`）**：記下目標 VPC 網路的完整資源 URI，格式如下：`projects/TARGET_VPC_PROJECT_ID/global/networks/TARGET_VPC_NETWORK_NAME`。目標網路永遠是*包含網路連結所參照子網路*的 VPC 網路。如果目標網路是 Shared VPC 網路，請務必使用對應的 Shared VPC 主專案 ID。

   - **網域名稱**：一或多個用於 DNS 對等互連的網域尾碼。每個網域都必須以結尾的點（`.`）結束（例如 `corp.internal.` 或 `googleapis.com.`）。

     如需設定 `domains` 欄位的其他指引，請參閱 [DNS 對等互連網域模式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-vpc-connectivity.md.txt#dns-peering-domain-patterns)。對於 Shared VPC 等跨專案部署，請參閱[跨專案 DNS 區域與對等互連需求](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-vpc-connectivity.md.txt#dns-zone-type)。

### 選用：設定 TLS 信任設定

如果您的目標目的地使用私人 CA 或自我簽署憑證，您需要在 Certificate Manager 中建立 `TrustConfig` 資源。`TrustConfig` 資源定義 Agent Gateway 用來驗證 TLS 連線的信任錨點與憑證。

1. 以 PEM 格式準備您的憑證檔案：

   - **信任存放區**：PEM 格式的根或中繼 CA 憑證。Agent Gateway 信任信任鏈通往這些 CA 憑證之一的任何伺服器憑證。*信任存放區必須至少包含一個根或中繼 CA 憑證。*
   - **許可清單憑證（選用）**：您要明確信任的 PEM 格式伺服器憑證，例如自我簽署憑證。
2. 執行下列指令建立 `TrustConfig` 資源。`TrustConfig` 必須建立在與 Agent Gateway 與連線範本相同的專案與區域中。

   ```
   gcloud certificate-manager trust-configs create TRUST_CONFIG_NAME \
       --location=LOCATION \
       --trust-store="trust-anchors=ROOT_CERT_FILE" \
       --allowlisted-certificates=ALLOWLISTED_CERT_FILE
   ```

   請替換下列項目：
   - `TRUST_CONFIG_NAME`：`TrustConfig` 資源的名稱。
   - `LOCATION`：信任設定所在的區域（例如 `europe-west1`）。此值必須與 Agent Gateway 與連線範本位於相同區域。
   - `ROOT_CERT_FILE`：您的 PEM 編碼根或中繼 CA 憑證的路徑。
   - `ALLOWLISTED_CERT_FILE`：（選用）您要明確信任的 PEM 編碼憑證的路徑。如果您不使用許可清單憑證，請省略此旗標。

   如需管理信任設定的更多資訊，請參閱[建立與管理信任設定](https://docs.cloud.google.com/certificate-manager/docs/trust-configs)。

### 部署 Agent Gateway

1. **建立連線範本設定檔**：

   建立名為 `agw-connectivity-template.yaml` 的 YAML 檔案：

   ```yaml
   name: projects/AGENT_GATEWAY_PROJECT_NUMBER/locations/LOCATION/agentConnectivityTemplates/CONNECTIVITY_TEMPLATE_NAME
   accessPath: AGENT_TO_ANYWHERE
   deploymentModel: CENTRALIZED
   egressNetworkConfig:
     networkAttachment: projects/NETWORK_ATTACHMENT_PROJECT_NUMBER/regions/NETWORK_ATTACHMENT_REGION/networkAttachments/NETWORK_ATTACHMENT_NAME
     dnsPeeringConfig:
       domains:
         - DOMAIN_NAME
       targetNetwork: projects/TARGET_VPC_PROJECT_ID/global/networks/TARGET_VPC_NETWORK_NAME
     vpcEgress: VPC_EGRESS_MODE
     tlsConfig:
       trustConfig: projects/AGENT_GATEWAY_PROJECT_NUMBER/locations/LOCATION/trustConfigs/TRUST_CONFIG_NAME
       additionalRoots: ADDITIONAL_ROOTS_OPTION
   ```

   請替換下列項目：
   - `AGENT_GATEWAY_PROJECT_NUMBER`：您佈建 Agent Gateway 的 Google Cloud 專案的專案編號。若要取得專案編號，請執行：`gcloud projects describe PROJECT_ID --format="value(projectNumber)"`。

   - `LOCATION`：連線範本所在的區域（例如 `europe-west1`）。

   - `CONNECTIVITY_TEMPLATE_NAME`：連線範本資源的名稱。

   - `accessPath`：連線範本的[受治理存取路徑](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-agent-gateway#choose-mode)。設為 `AGENT_TO_ANYWHERE`（連線範本僅支援輸出閘道）。

   - `deploymentModel`：閘道的部署模型。設為 `CENTRALIZED`。

   - `networkAttachment`：Private Service Connect 網路連結的完整資源 URI：

     - `NETWORK_ATTACHMENT_PROJECT_NUMBER`：您建立網路連結的專案的專案編號。此專案可能與 Agent Gateway 專案相同；或者，如果您在 Shared VPC 服務專案中佈建 Agent Gateway，並在 Shared VPC 主專案中建立網路連結，則為不同專案。
     - `NETWORK_ATTACHMENT_REGION`：包含網路連結的區域。
     - `NETWORK_ATTACHMENT_NAME`：網路連結名稱。

     > [!NOTE]
     > **Note:** The `networkAttachment` field is immutable once configured on both the connectivity template and the Agent Gateway. You can't change the network attachment of an existing gateway by switching to a different connectivity template.

   - `DOMAIN_NAME`：（選用）一或多個用於 DNS 對等互連的網域尾碼（例如 `corp.internal.`、`googleapis.com.` 或 `.`）。針對您要對等互連的每個網域尾碼，在 `domains` 下新增一個清單項目。每個值都必須以結尾的點（`.`）結束，且必須有對應的私人 Cloud DNS 代管區域已授權給目標網路使用。

     如需設定 `domains` 欄位的其他指引，請參閱 [DNS 對等互連網域模式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-vpc-connectivity.md.txt#dns-peering-domain-patterns)。
   - `targetNetwork`：（選用）用於 DNS 對等互連的目標 VPC 網路的完整資源 URI。目標網路永遠是包含網路連結所參照子網路的 VPC 網路：

     - `TARGET_VPC_PROJECT_ID`：擁有目標 VPC 網路的專案的專案 ID。如果包含網路連結所參照子網路的網路是 Shared VPC 網路，則 `TARGET_VPC_PROJECT_ID` 為 Shared VPC 主專案 ID。請一律使用專案 ID（而非專案編號）指定 `targetNetwork`。
     - `TARGET_VPC_NETWORK_NAME`：目標 VPC 網路的名稱。
   - `VPC_EGRESS_MODE`：設定[輸出路由模式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-vpc-connectivity#how-it-works)。設為 `PRIVATE_RANGES_ONLY` 或 `ALL_TRAFFIC`。

   - `tlsConfig`：（選用）透過 HTTPS 連線至私人端點時，用於伺服器憑證驗證的 TLS 設定：

     - `TRUST_CONFIG_NAME`：包含您的私人 CA 憑證或信任錨點的 Certificate Manager `TrustConfig` 資源名稱。
     - `ADDITIONAL_ROOTS_OPTION`：指定除了自訂信任設定之外，是否也信任公開信任的 CA 根憑證：
     - 設為 `PUBLICLY_TRUSTED_ROOTS`（預設），同時信任由 `trustConfig` 參數驗證的憑證與所有公開信任的 CA。如果您的代理程式也會連線至 Google Cloud API（`*.googleapis.com`）或其他公開 HTTPS 端點，您必須將 `additionalRoots` 設為 `PUBLICLY_TRUSTED_ROOTS`；若未設定此項，Agent Gateway 不會信任 `googleapis.com` 的 Google 簽署憑證。
     - 設為 `NO_ADDITIONAL_ROOTS`，只信任由 `trustConfig` 參數驗證的憑證。

     > [!NOTE]
     > **Note:** The `trustConfig` field is immutable once configured on a connectivity template, and Agent Gateway doesn't automatically pick up in-place changes to `tlsConfig` (such as updating `additionalRoots`) while the connectivity template is attached to a gateway. To update TLS settings, see [Updating
     > VPC egress settings](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-vpc-connectivity#updating-egress-settings).

2. **建立連線範本**：

   執行下列指令建立連線範本：

   ```
   gcloud network-services agent-connectivity-templates import CONNECTIVITY_TEMPLATE_NAME \
       --source="agw-connectivity-template.yaml" \
       --location=LOCATION
   ```

   請替換下列項目：
   - `CONNECTIVITY_TEMPLATE_NAME`：連線範本資源的名稱。
   - `LOCATION`：您要建立連線範本資源的位置。例如 `europe-west1`。
3. **定義 Agent Gateway 資源**：

   建立閘道 YAML 設定檔（例如 `my-agent-gateway-vpc-egress.yaml`），參照連線範本，以定義處於 `AGENT_TO_ANYWHERE` 模式的新 Agent Gateway 資源：

   ```yaml
   name: AGENT_GATEWAY_NAME
   protocols:
     - MCP
   googleManaged:
     governedAccessPath: AGENT_TO_ANYWHERE
   agentConnectivityTemplate: projects/AGENT_GATEWAY_PROJECT_NUMBER/locations/LOCATION/agentConnectivityTemplates/CONNECTIVITY_TEMPLATE_NAME
   registries:
     - AGENT_REGISTRY_PATH
   ```

   請替換下列項目：
   - `AGENT_GATEWAY_NAME`：Agent Gateway 資源的名稱。

   - `AGENT_GATEWAY_PROJECT_NUMBER`：您佈建 Agent Gateway 與連線範本的 Google Cloud 專案的專案編號。對於 Shared VPC 部署，此專案可以是服務專案或主專案。若要取得專案編號，請執行：`gcloud projects describe PROJECT_ID --format="value(projectNumber)"`。

   - `LOCATION`：連線範本的位置（例如 `europe-west1`）。

   - `CONNECTIVITY_TEMPLATE_NAME`：連線範本資源的名稱。

     - `AGENT_REGISTRY_PATH`：與閘道位於相同專案與區域的區域 Agent Registry 執行個體路徑，格式為 `//agentregistry.googleapis.com/projects/PROJECT_ID/locations/LOCATION`。如需指引，請參閱[規劃您的 Agent Gateway 部署](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-agent-gateway#plan-agw)。
4. **匯入並部署 Agent Gateway**：

   執行下列指令，依據 YAML 規格建立 Agent Gateway 資源：

   ```
   gcloud network-services agent-gateways import AGENT_GATEWAY_NAME \
       --source="my-agent-gateway-vpc-egress.yaml" \
       --location=LOCATION
   ```

   將 `LOCATION` 換成您要建立 Agent Gateway 資源的位置。例如 `europe-west1`。

## 架構與網路考量

本節提供以 VPC 連線部署 Agent Gateway 的架構指引與進階網路模式。

### 更新 VPC 輸出設定

連線範本在被 Agent Gateway 參照期間無法就地修改，且 Agent Gateway 不會自動套用對已附加連線範本所做的變更：

- **更新 DNS 對等互連、VPC 輸出模式或 TLS 設定（`tlsConfig`）**：在連線範本上，`tlsConfig.trustConfig` 欄位設定後即不可變更，且對 `tlsConfig` 的就地更新（例如新增或變更 `additionalRoots`）不會被已附加的 Agent Gateway 套用。若要更新現有閘道上的 DNS 對等互連設定、VPC 輸出模式或 `tlsConfig` 設定，請建立使用*相同* `networkAttachment`、但設定已更新的新連線範本，並更新 Agent Gateway 以參照新範本（或解除綁定後重新綁定連線範本）。

- **變更網路連結**：`networkAttachment` 本身在連線範本與 Agent Gateway 上設定後即不可變更。若要切換至不同的網路連結（或目標 VPC 網路），您必須建立新的連線範本與新的 Agent Gateway。

### Shared VPC 部署拓撲

在 [Shared VPC](https://docs.cloud.google.com/vpc/docs/shared-vpc.md.txt) 架構中，您可以在服務專案或主專案中佈建 Agent Gateway。當您在服務專案中佈建 Agent Gateway 時，可以在服務專案（建議）或主專案中建立網路連結：

- **建議：網路連結位於服務專案**：
  1. 在主專案中[建立子網路](https://docs.cloud.google.com/vpc/docs/create-modify-vpc-networks.md.txt#add-subnets)。
  2. 在服務專案中[建立網路連結](https://docs.cloud.google.com/vpc/docs/create-manage-network-attachments.md.txt#create-network-attachments)，參照主專案的子網路。
- **網路連結位於主專案**：
  1. 在主專案中[建立子網路](https://docs.cloud.google.com/vpc/docs/create-modify-vpc-networks.md.txt#add-subnets)。
  2. 在主專案中[建立網路連結](https://docs.cloud.google.com/vpc/docs/create-manage-network-attachments.md.txt#create-network-attachments)。

### VPC Service Controls 合規

若要為代理程式通訊強制執行 VPC Service Controls 邊界，請確認下列事項：

- 在連線範本中將 `vpcEgress` 設為 `ALL_TRAFFIC`。

- 將 Google API 請求導向 `restricted.googleapis.com` IP 範圍（`199.36.153.4/30`），或導向 Google API 的內部 Private Service Connect 端點。

- 為 `googleapis.com` 設定 DNS 解析。在您的 VPC 網路中建立私人 Cloud DNS 區域，將 `*.googleapis.com` 對應至 `restricted.googleapis.com`，並在連線範本的 `domains` 欄位中加入 `googleapis.com.`。

  如需 DNS 設定的更多詳情，請參閱 Private Google Access 文件中的[為 googleapis.com 設定 DNS](https://docs.cloud.google.com/vpc/docs/configure-private-google-access#dns-config-google-apis)。
- 對於 Shared VPC 部署，擁有網路連結子網路與 `dnsPeeringConfig.targetNetwork` 的主專案，必須與您部署 Agent Gateway 的專案位於相同服務邊界中。即使您在服務專案中建立網路連結，此規則仍適用，因為子網路與 VPC 網路仍屬於主專案。如果您的私人 DNS 區域託管在獨立的 DNS 專案中，也請將該專案納入邊界。

### DNS 對等互連網域模式

本節說明網域解析模式，以及設定連線範本中 `domains` 欄位的選項。

**網域名稱設定**：請依據下列考量設定連線範本中的 `domains` 欄位：

- **私人內部網域**：若要解析託管於 VPC 網路中的私人內部服務（例如 `service.corp.internal`），請指定您的內部網域尾碼（例如 `corp.internal.`）。此網域必須有完全相符的私人 Cloud DNS 代管區域，已授權給目標 VPC 網路使用。

- **分割視野 DNS（具有 RFC 1918 IP 的公開網域）**：如果您使用公開 DNS 區域託管指向內部私人 IP 的記錄（例如 `mcp.example.com` 解析至 RFC 1918 位址，供 Certificate Manager 公開憑證使用），閘道會使用公開遞迴 DNS 自動解析這些記錄，不需要 DNS 對等互連。

- **使用 VPC Service Controls 的 Google Cloud API**：當 `ALL_TRAFFIC` 設定為強制執行 VPC Service Controls 時，Google API 請求必須解析至 `restricted.googleapis.com` IP 範圍（`199.36.153.4/30`）或內部 PSC 端點。請在您的 VPC 網路中建立私人 Cloud DNS 區域，將 `*.googleapis.com` 對應至 `restricted.googleapis.com`，並在連線範本的 `domains` 欄位中加入 `googleapis.com.`。

- **多網域解析模式**：如果您的部署需要解析多個私人網域尾碼，請選擇下列模式之一：

  - **對等互連多個個別網域**：在 `dnsPeeringConfig` 的 `domains` 欄位中指定網域尾碼清單（例如 `corp.internal.`、`prod.internal.` 與 `googleapis.com.`）。清單中的每個網域都必須以結尾的點（`.`）結束，且必須有對應的私人 Cloud DNS 代管區域已授權給目標 VPC 網路使用。
  - **整合父尾碼（建議）**：將內部服務整合至共用的父網域尾碼之下（例如 `*.internal.` 或 `*.corp.internal.`），並將該父網域加入 `domains` 清單。
  - **以私人轉送區域進行全域根對等互連**：在連線範本的 `domains` 欄位中加入 `"."`，並在您的 VPC 網路中為根網域（`.`）設定 Cloud DNS **私人轉送區域**，指向的上游遞迴解析器（例如 `8.8.8.8` 或內部企業解析器）。您 VPC 中更具體的私人區域會依最長尾碼相符優先比對，未相符的公開查詢則透過上游轉送器解析。

    > [!CAUTION]
    > **Caution:** Avoid configuring an *authoritative* private zone for the root domain (`.`). An authoritative root zone only resolves records defined within it and returns `NXDOMAIN` for all other domains, which can prevent external SaaS endpoints and Google Cloud APIs from resolving.

### 跨專案 DNS 區域與對等互連需求

連線範本的 `dnsPeeringConfig` 設定不支援直接的跨專案 Cloud DNS 對等互連。當您匯入連線範本時，如果 `networkAttachment` 所參照的子網路屬於與 `targetNetwork` 不同的 VPC 網路，或您依賴來自服務專案或外部專案的跨專案 DNS 區域綁定，驗證就會失敗。

該網域的代管區域必須建立在擁有 `targetNetwork` 的*主專案*中。代管區域可以是下列任一區域類型：

- **權威私人區域**
- **轉送區域**
- **Cloud DNS 對等互連區域**：必須與主專案 VPC 網路建立關聯，並以目的地 VPC 網路為目標。目的地 VPC 必須使用權威私人區域直接解析查詢。將查詢轉送至另一個 DNS 對等互連區域（鏈結）不受支援，且會導致 `NXDOMAIN` 錯誤。

### 使用 Google 群組擴展 Agent Runtime 服務專案

如果您將多個 Agent Runtime 服務專案連線至 Agent Gateway 主專案，並逐一授予每個服務代理程式跨專案存取權，您每新增一個專案，就必須更新主專案的 IAM 政策。在大規模部署中，隨著角色綁定增加，您也可能達到 [IAM 政策上限](https://docs.cloud.google.com/iam/quotas.md.txt#limits)。

若要避免每新增一個服務專案就更新主專案的 IAM 政策，您可以改透過單一 Google 安全群組管理存取權：

1. **建立安全群組**：[在 Google Admin 控制台](https://knowledge.workspace.google.com/admin/groups/control-access-to-sensitive-data-with-security-groups)中，或執行 [`gcloud identity groups create`](https://docs.cloud.google.com/sdk/gcloud/reference/identity/groups/create) 指令，[建立安全群組](https://docs.cloud.google.com/identity/docs/how-to/update-group-to-security-group)。

   > [!NOTE]
   > **Note:** To add [service
   > agents](https://docs.cloud.google.com/iam/docs/service-account-types#service-agents) to a Google group, you must turn on the [external
   > members](https://support.google.com/a/answer/167097#zippy=%2Ccan-external-users-participate-in-groups) option for the group.

2. **授予群組 Agent Gateway 主專案的存取權**：將群組綁定至 `AGENT_GATEWAY_PROJECT_ID` 上的 Network Services Viewer 角色（`roles/networkservices.viewer`）：

   ```
   gcloud projects add-iam-policy-binding AGENT_GATEWAY_PROJECT_ID \
       --member="group:GROUP_EMAIL" \
       --role="roles/networkservices.viewer"
   ```

   請替換下列項目：
   - `AGENT_GATEWAY_PROJECT_ID`：Agent Gateway 主專案的專案 ID。
   - `GROUP_EMAIL`：您的安全群組的電子郵件地址（例如 `agw-cross-project-runtime@example.com`）。
3. **將每個服務專案的 Agent Runtime 服務代理程式加入群組**：針對每個 Agent Runtime 服務專案，執行 [`gcloud identity groups memberships add`](https://docs.cloud.google.com/sdk/gcloud/reference/identity/groups/memberships/add) 指令，將其服務代理程式加入安全群組，如下所示：

   ```
   gcloud identity groups memberships add \
       --group-email="GROUP_EMAIL" \
       --member-email="service-AGENT_RUNTIME_PROJECT_NUMBER@gcp-sa-aiplatform.iam.gserviceaccount.com"
   ```

   將 `AGENT_RUNTIME_PROJECT_NUMBER` 換成 Agent Runtime 服務專案的專案編號。

## 後續步驟

Guide

### [透過 Agent Gateway 路由 Agent Runtime 流量](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/agent-gateway-runtime-deploy.md.txt)


瞭解如何透過 Agent Gateway 路由 Agent Runtime 流量，以獲得安全且受治理的連線。

Codelab

### [Codelab: Govern agentic workloads with Agent Platform](https://codelabs.developers.google.com/cloudnet-agent-gateway)


瞭解如何使用 Gemini Enterprise Agent Platform 上的 Agent Gateway 治理代理式工作負載。

Codelab

### [Codelab: Agent Gateway egress from Agent Runtime to VPC networks](https://codelabs.developers.google.com/agw-cuj-arun-egress-vpc)


瞭解 Agent Gateway 如何為存取 VPC 網路中目的地的 AI 代理程式進行輸出治理。

Guide

### [委派 Agent Gateway 的授權](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/delegate-authorization.md.txt)


瞭解如何將 Agent Gateway 的授權委派給 IAP、Model Armor 或您自己的自訂授權服務。

Guide

### [管理 Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/manage-agent-gateways.md.txt)


瞭解如何查看、更新、解除關聯與刪除 Agent Gateway 資源。

Guide

### [監控 Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/monitor-agent-gateway.md.txt)


瞭解如何監控 Agent Gateway。

Guide

### [透過 Agent Gateway 路由 Gemini Enterprise 流量](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/agent-gateway-ge-deploy.md.txt)


瞭解如何透過 Agent Gateway 路由 Gemini Enterprise 流量。
