---
title: "設定 VPC 連線"
original_title: "Set Up VPC Connectivity"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-vpc-connectivity"
lastmod: "2026-12-04T00:47:36+00:00"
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

Agent Gateway 在 Google 代管的環境中執行。如要讓代理程式私下存取資料庫、企業工具或內部部署系統等內部資源，而不將其暴露於公開網際網路，您可以建立私人 VPC 連線。

如要將 Agent Gateway 連線至您的 VPC 網路，請在網路中的專用子網路內建立 Private Service Connect 網路連結。接著定義參照此網路連結的 Agent Gateway 連線範本（`AgentConnectivityTemplate`），並將範本套用至您的閘道。

當您以連線範本部署 Agent Gateway 執行個體時，Google 會佈建 Private Service Connect 介面，將閘道連線至您的網路連結。代理程式的對外流量會透過此介面流入您的 VPC 網路，使用從網路連結子網路分配的來源 IP 位址。這項設定可讓您現有的 VPC 路由規則、防火牆政策、Cloud NAT 閘道與 VPC Service Controls 服務邊界，治理並保護代理程式的所有輸出流量。

### VPC 輸出模式

連線範本中的 `vpcEgress` 設定會控制代理程式的哪些對外流量會透過網路連結路由至您的 VPC 網路，以及哪些流量會直接透過 Google 代管的網路路徑離開。

視您機構的安全狀態與路由需求而定，您可以設定下列兩種輸出模式之一：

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

### 私人 DNS 解析與流量路由

Agent Gateway 預設使用公開遞迴 DNS 解析網域名稱。如果您的代理程式需要存取 VPC 網路中以私域名稱託管的內部工作負載、私人工具或 Google API（例如 `corp.internal.` 或 PSC 端點），您可以在連線範本中設定 Cloud DNS 對等互連。

當您設定 Cloud DNS 對等互連時，DNS 解析與對外封包路由會各自獨立運作：

- **DNS 解析路徑（`dnsPeeringConfig.targetNetwork`）**：Agent Gateway 會使用 Cloud DNS 對等互連，將您設定的 `domains` 的 DNS 查詢轉送至目標 VPC 網路（`targetNetwork`）。視您的網路架構而定，您可以依據與網路連結子網路的相對關係，使用下列兩種選項之一設定 `targetNetwork`：

  - **相同 VPC 網路**：目標網路是包含網路連結子網路的同一個 VPC 網路。適用於獨立（單一專案）或 Shared VPC 部署。

  - **不同的 VPC 網路（例如中央 DNS 中樞）**：目標網路位於另一個專案，例如中央 DNS 中樞網路（繞過 spoke Cloud DNS）。適用於中樞-分支架構，您的機構在該架構中將 DNS 解析集中於專用的中樞專案，該專案與託管網路連結的分支網路分開。

  不論使用哪種選項，`targetNetwork` 都可以透過下列兩種方式之一解析 DNS 查詢：
  - **直接解析（一個對等互連躍點）**：`targetNetwork` 會使用權威私人區域、[跨專案繫結區域](https://docs.cloud.google.com/dns/docs/zones/cross-project-binding)，或已授權給 `targetNetwork` 的轉送區域來回答查詢。
  - **傳遞性 Cloud DNS 對等互連（兩個對等互連躍點）**：`targetNetwork` 會比對將查詢轉送至另一個 VPC 網路的 Cloud DNS 對等互連區域。由於 Agent Gateway 支援最多單一傳遞躍點的[傳遞性 DNS 對等互連](https://docs.cloud.google.com/dns/docs/zones/zones-overview#dns_peering_limitations_and_key_points)（最多兩個 Cloud DNS 對等互連躍點，橫跨三個 VPC 網路），因此從 Agent Gateway 到 `targetNetwork` 的對等互連會使用第一個躍點（躍點 1），而從 `targetNetwork` 到目的地網路的對等互連區域會使用第二個躍點（躍點 2）。目的地網路必須使用權威私人區域或轉送區域來回答查詢，且無法將查詢轉送至第三個對等互連躍點。
- **流量輸出路徑（`networkAttachment`）**：不論您在 `targetNetwork` 中指定哪個網路，對外封包都會進入 Private Service Connect 網路連結子網路所屬的 VPC 網路。如果目的地工作負載位於另一個網路（例如位於透過 VPC Network Peering 與 HA VPN 或 Cloud Interconnect（搭配 Cloud Router）連線的中央中樞後方），請確認 IP 路由與防火牆規則允許網路連結子網路與已解析的目的地 IP 位址之間的流量。

下表彙整在以 `ALL_TRAFFIC` 模式設定 VPC 連線時，不同目的地的 Cloud DNS 對等互連需求與流量路由行為：

| 流量目的地 | 是否需要 Cloud DNS 對等互連？ | DNS 解析 | 輸出路徑 |
|---|---|---|---|
| **私人 IP 服務**（RFC 1918／內部） | **是**（例如 `corp.internal.`） | 使用與目標 VPC 網路的 Cloud DNS 對等互連進行解析，可直接解析，或跨越一個傳遞性 Cloud DNS 對等互連躍點。 | 流量進入網路連結所屬的 VPC 網路，並沿著其路由前往內部或已對等互連的工作負載。 |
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

此外，如果您設定 DNS 對等互連，Agent Gateway 會使用 Agent Gateway 服務代理程式（`service-AGENT_GATEWAY_PROJECT_NUMBER@gcp-sa-agentgateway.iam.gserviceaccount.com`）驗證 DNS 對等互連設定（以及任何網路連結與其子網路）。請在您的專案上授予服務代理程式下列角色：

- Compute Network Viewer (`roles/compute.networkViewer`)
- DNS Reader (`roles/dns.reader`)

這些角色不會自動授予。僅有網路連結而沒有 DNS 對等互連時，不需要這些角色。

缺少這些角色時，建立或更新設定了 DNS 對等互連的閘道或代理程式連線範本，會在驗證時失敗並回傳 `INVALID_ARGUMENT` 錯誤，指名該服務代理程式與缺少的角色。

### 共用 VPC 或跨專案部署

在 [Shared VPC](https://docs.cloud.google.com/vpc/docs/shared-vpc.md.txt) 部署中，您可以在服務專案或主專案中佈建 Agent Gateway。如果您在主專案中佈建閘道（Shared VPC 網路、子網路與網路連結也位於該專案），則適用[獨立專案權限](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-vpc-connectivity.md.txt#standalone-project-permissions)（除非 `targetNetwork` 位於獨立的 DNS 中樞專案）。

如果您在服務專案中佈建 Agent Gateway，而 Shared VPC 網路、子網路、網路連結或私人 DNS 區域位於主專案（`HOST_PROJECT_ID`），或 `targetNetwork` 位於獨立的中央 DNS 中樞專案（`DNS_HUB_PROJECT_ID`），服務專案中的身分不會自動擁有驗證、附加或對等互連這些專案中網路與 DNS 資源的權限。除了[標準 Agent Gateway 權限](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-agent-gateway#required-roles)之外，請授予下列角色：

| 主體或身分 | 授予專案 | 必要 IAM 角色 | 用途 |
|---|---|---|---|
| **佈建身分^1^**（使用者帳戶或部署服務帳戶） | 主專案 (`HOST_PROJECT_ID`) | - Compute Network Viewer (`roles/compute.networkViewer`) - DNS Reader (`roles/dns.reader`) - Network Connectivity Regional Endpoint Admin (`roles/networkconnectivity.regionalEndpointAdmin`) - Network Connectivity Consumer Network Admin (`roles/networkconnectivity.consumerNetworkAdmin`) - 包含網路連結的專案上的 Compute Network Admin (`roles/compute.networkAdmin`)，用於 `compute.networkAttachments.use` 權限 | 讓佈建身分能查看主專案網路與私人 DNS 資源（例如在 Google Cloud 控制台中）、管理區域端點，並使用網路連結。在建立或更新閘道期間，驗證目標 VPC 網路、子網路、網路連結與私人 DNS 區域的是 Agent Gateway 服務代理程式，而非佈建身分。 |
| **網路連結建立者**（建立 PSC 連結的管理員） | 主專案 (`HOST_PROJECT_ID`) | - Compute Network User (`roles/compute.networkUser`) | 允許使用主專案中的 Shared VPC 子網路，建立 Private Service Connect 網路連結。 |
| **服務專案中的網路連結（建議）** ||||
| **Agent Gateway 服務代理程式^2^** | 主專案 (`HOST_PROJECT_ID`) | - Compute Network User (`roles/compute.networkUser`) - Compute Network Viewer (`roles/compute.networkViewer`)（使用 DNS 對等互連時） - DNS Reader (`roles/dns.reader`)（使用 DNS 對等互連時） - DNS Peer (`roles/dns.peer`)（使用 DNS 對等互連時） | 允許 Agent Gateway 服務代理程式使用主專案子網路進行網路連結、連接 Private Service Connect 介面以路由輸出流量、與主專案中的私人 Cloud DNS 區域對等互連，並讓服務代理程式在建立或更新閘道期間驗證目標 VPC 網路、子網路與私人 DNS 區域。 |
| **Agent Gateway 服務代理程式^2^** | 服務專案 (`AGENT_GATEWAY_PROJECT_ID`) | - Compute Network Viewer (`roles/compute.networkViewer`) | 讓服務代理程式在建立或更新閘道期間驗證 DNS 對等互連設定時，能讀取位於服務專案中的網路連結。服務代理程式的預設角色不包含 `compute.networkAttachments.get`。 |
| **主專案中的網路連結** ||||
| **Agent Gateway 服務代理程式^2^** | 主專案 (`HOST_PROJECT_ID`) | - Compute Network Admin (`roles/compute.networkAdmin`)，或具有下列權限的自訂角色： - `compute.networkAttachments.get` - `compute.networkAttachments.update` - `compute.regionOperations.get` - `compute.networks.get`（使用 DNS 對等互連時） - `compute.subnetworks.get`（使用 DNS 對等互連時） - DNS Reader (`roles/dns.reader`)（使用 DNS 對等互連時） - DNS Peer (`roles/dns.peer`)（使用 DNS 對等互連時） | 允許 Agent Gateway 服務代理程式更新主專案網路連結，以允許來自 Agent Gateway 租戶專案的連線、路由輸出流量、與主專案中的私人 Cloud DNS 區域對等互連，並讓服務代理程式在建立或更新閘道期間驗證目標 VPC 網路、子網路、網路連結與私人 DNS 區域。 |
| **跨專案 DNS 中樞拓撲（`targetNetwork` 位於獨立專案）** ||||
| **Agent Gateway 服務代理程式^2^** | DNS 中樞專案 (`DNS_HUB_PROJECT_ID`) | - Compute Network Viewer (`roles/compute.networkViewer`) - DNS Reader (`roles/dns.reader`) - DNS Peer (`roles/dns.peer`) | 讓 Agent Gateway 服務代理程式驗證中樞 VPC 網路及其私人 Cloud DNS 區域（包括對等互連躍點距離），並與中樞網路中的私人 Cloud DNS 區域對等互連。當 `targetNetwork` 位於獨立專案時，請將這些 DNS 角色授予中樞專案，而非獨立或主專案。設定步驟請參閱[設定 DNS 對等互連](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-vpc-connectivity.md.txt#set-up-dns-peering)。 |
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
> **重要：** 如果您現有的 Agent Gateway 在建立時未使用 Agent Gateway 連線範本，您必須刪除該閘道，並使用新的連線範本重新建立。

若要以連線範本部署 Agent Gateway，請完成下列各節中的步驟。

### 建立 Private Service Connect 網路連結

在您的目標 VPC 網路中建立 Private Service Connect 網路連結。

請確認您的網路連結符合下列需求：

- **連線偏好**：將網路連結設定為[自動接受連線](https://docs.cloud.google.com/vpc/docs/about-network-attachments.md.txt#connection-policies)（`--connection-preference=ACCEPT_AUTOMATIC`）。
- **VPC 網路 MTU 支援**：Agent Gateway 支援包含網路連結子網路的 VPC 網路，其[最大傳輸單位 (MTU)](https://docs.cloud.google.com/vpc/docs/mtu.md.txt)最高為 1,500 個位元組。如果該 VPC 網路使用較大的 MTU（例如巨型訊框），請[聯絡 Cloud Customer Care](https://docs.cloud.google.com/support/docs/customer-care-procedures.md.txt)，讓 Agent Gateway 供應者服務與您的自訂 VPC MTU 對齊。
- **子網路需求**：網路連結子網路請注意下列需求：
  - **子網路範圍**：網路連結子網路支援所有[有效範圍](https://docs.cloud.google.com/vpc/docs/subnets#valid-ranges)。
  - **子網路大小**：Agent Gateway 要求網路連結至少使用 `/28` 子網路。`/28` 子網路提供 12 個可用 IP 位址，足以供單一 Agent Gateway 執行個體使用。如果您打算將多個閘道連線至相同網路連結或子網路，請使用較大的子網路（例如 `/26` 或 `/24`），以避免 IP 位址耗盡。
  - **Private Google Access 需求**：您必須在託管網路連結的子網路上啟用 [Private Google Access](https://docs.cloud.google.com/vpc/docs/configure-private-google-access.md.txt)（`private_ip_google_access = true`）。
- **Shared VPC 部署**：對於 Shared VPC 部署，請參閱 [Shared VPC 部署拓撲](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-vpc-connectivity.md.txt#shared-vpc-topologies)。

請記下網路連結的完整資源 URI（例如 `projects/NETWORK_ATTACHMENT_PROJECT_NUMBER/regions/NETWORK_ATTACHMENT_REGION/networkAttachments/NETWORK_ATTACHMENT_NAME`）。您在後續步驟建立連線範本資源時會需要它。

### 選用：設定 DNS 對等互連

只有在您的代理程式需要解析私人內部網域名稱（例如 `corp.internal.`）或為 Google API 強制執行 VPC Service Controls（`googleapis.com.`）時，才需要完成本節。如果您要設定跨專案 DNS 對等互連，請閱讀[私人 DNS 解析與流量路由](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-vpc-connectivity#dns-resolution-traffic-routing)，並在[共用 VPC 或跨專案部署](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-vpc-connectivity#shared-vpc-permissions)中授予跨專案服務代理程式角色。

若要設定 DNS 對等互連，請執行下列步驟：

1. 選擇您的目標 VPC 網路（`targetNetwork`），也就是包含網路連結子網路的 VPC 網路，或中央 DNS 中樞等獨立網路，並使用下列其中一個選項設定私人 Cloud DNS 區域：

   - **在 `targetNetwork` 上直接解析（一個對等互連躍點）**：當 `targetNetwork` 在獨立、Shared VPC 或單一中樞部署中直接解析查詢時，請使用此選項。請為 `targetNetwork` 授權[私人代管區域](https://docs.cloud.google.com/dns/docs/zones#create-private-zone)（並[新增您的 DNS 記錄](https://docs.cloud.google.com/dns/docs/records#add-rrset)）或[轉送區域](https://docs.cloud.google.com/dns/docs/zones/forwarding-zones)，可位於與 `targetNetwork` 相同的專案，或使用[跨專案繫結](https://docs.cloud.google.com/dns/docs/zones/cross-project-binding.md.txt)位於獨立的 DNS 專案。
   - **從 `targetNetwork` 到另一個 VPC 網路的傳遞性對等互連（兩個對等互連躍點）**：當 `targetNetwork`（您已連結的網路或中央 DNS 中樞網路）將查詢轉送至託管或轉送 DNS 記錄的目的地 VPC 網路時，請使用此選項：

     1. 在目的地專案中，為目的地 VPC 網路授權[權威私人區域](https://docs.cloud.google.com/dns/docs/zones#create-private-zone)（並[新增您的 DNS 記錄](https://docs.cloud.google.com/dns/docs/records#add-rrset)）或[轉送區域](https://docs.cloud.google.com/dns/docs/zones/forwarding-zones)。
     2. 在 `targetNetwork` 專案中，確認 `targetNetwork` 沒有相同 DNS 名稱的衝突區域，然後[建立對等互連區域](https://docs.cloud.google.com/dns/docs/zones/peering-zones)，授權給 `targetNetwork` 使用，並以目的地 VPC 網路為目標（例如針對特定私人網域尾碼或根 `.` 網域）。

        > [!CAUTION]
        > **警告：** 根（`.`）對等互連區域會影響 `targetNetwork` 中的*每個*工作負載，不僅是 Agent Gateway。`targetNetwork` 中的所有 DNS 查詢，包括 Google Cloud API 名稱（`*.googleapis.com`），都會在目的地 VPC 網路的 DNS 檢視中解析。請確認目的地網路可以解析公開名稱，或將對等互連區域與連線範本 `domains` 清單的範圍，限制為特定私人網域尾碼，而非 `.`。

2. 收集下列資訊，以便在[部署 Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-vpc-connectivity.md.txt#deploy-agent-gateway)中設定連線範本：

   - **目標網路 URI（`targetNetwork`）**：記下目標 VPC 網路的完整資源 URI，格式如下：`projects/TARGET_VPC_PROJECT_ID/global/networks/TARGET_VPC_NETWORK_NAME`。視您的部署拓撲而定，`TARGET_VPC_PROJECT_ID` 是下列其中一個專案 ID：

     - `AGENT_GATEWAY_PROJECT_ID`：適用於 `targetNetwork` 位於相同專案的獨立部署。
     - `HOST_PROJECT_ID`：適用於 `targetNetwork` 為主網路的 Shared VPC 部署。
     - `DNS_HUB_PROJECT_ID`：適用於 `targetNetwork` 位於獨立中央 DNS 中樞專案的情況。
   - **網域名稱（`domains`）**：一或多個以結尾的點（`.`）結束的網域尾碼，例如 `corp.internal.`、`googleapis.com.` 或 `.`（將所有查詢轉送至 `targetNetwork` 中的根轉送區域或根對等互連區域時）。

     如需對等互連網域模式與驗證規則，請參閱 [DNS 對等互連網域模式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-vpc-connectivity.md.txt#dns-peering-domain-patterns)與[跨專案 DNS 區域與對等互連需求](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-vpc-connectivity.md.txt#dns-zone-type)。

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

使用您的 VPC 連線設定部署 Agent Gateway：

### 主控台

1. 在 Google Cloud 控制台中，前往 **Gateways** 頁面。

   [前往 Gateways](https://console.cloud.google.com/agent-platform/gateways)
2. 按一下 **Add gateway**。
3. 在 **Name** 欄位中，輸入閘道的名稱。
4. 在 **Region** 清單中，選取一個區域。
5. 在 **Deployment mode**，確認已選取 **Google-managed**。
6. **Agent registry** 欄位會自動填入與 Agent Gateway 區域相符的區域登錄的 URI。
7. 在 **Governed Access Path** 清單中，選取 **Agent-to-Anywhere (egress)**。
8. 在 **Access Authorization** 區段中，設定 Identity-Aware Proxy (IAP) 處理流量的方式：

   - 如要以試執行模式部署閘道，讓閘道允許所有流量通過，且僅產生[稽核記錄](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/monitor-agent-gateway.md.txt)，請選取 **Audit-only**。

   - 如要封鎖沒有明確 `Allow` IAM 政策的請求，請選取 **Enforce policies**。建議在正式環境中使用此選項。

   - 在 **Policy model**，選取 **Unified Access Policy**。

9. 選用：在 **AI Security** 區段中，設定其他安全性：

   1. 如要使用 Model Armor 保護 AI 模型互動，請將 **Enable Model Armor** 切換開關切換至開啟位置。
   2. 選取一個[範本](https://docs.cloud.google.com/model-armor/manage-templates.md.txt)，套用至傳入閘道的請求。
   3. 如要對回應使用不同的範本，請清除 **Use same template for requests and responses** 核取方塊，然後從清單中選取一個範本。
10. 在 **Connectivity template** 區段中，進行下列變更：

    1. 如要透過私人 VPC 網路路由閘道的對外流量，請將 **Route egress traffic through a VPC network** 切換開關切換至開啟位置，然後執行下列操作：

       1. 在 **Network attachment**，輸入您在目標 VPC 網路中建立的網路連結的完整 URI：`projects/TARGET_VPC_PROJECT_ID/regions/REGION/networkAttachments/ATTACHMENT_NAME`
       2. 在 **VPC egress**，選取下列其中一項：

          - **Private ranges only**：僅允許私人 IP 流量。
          - **All traffic**：允許私人與公開 IP 流量。此選項是 VPC Service Controls 合規的必要條件。
    2. 選用：如要設定 DNS 對等互連，請選取 **Enable DNS peering** 核取方塊，然後執行下列操作：

       1. 在 **Domains**，輸入一或多個用於 DNS 對等互連的網域尾碼。每個網域都必須以結尾的點（`.`）結束，例如 `corp.internal.` 或 `googleapis.com.`。
       2. 在 **Target network**，輸入您建立網路連結的目標 VPC 網路的完整 URI：`projects/TARGET_VPC_PROJECT_ID/global/networks/TARGET_VPC_NETWORK_NAME`。
    3. 選用：如要連線至使用私人 CA 或自我簽署憑證的目的地，請將 **Use a custom TLS trust config** 切換開關切換至開啟位置，然後執行下列操作：

       1. 在 **Trust config** 欄位中，輸入您稍早建立的信任設定的 URI，格式如下：`projects/AGENT_GATEWAY_PROJECT_NUMBER/locations/REGION/trustConfigs/TRUST_CONFIG_NAME`。
       2. 在 **Additional roots**，選取下列其中一項：

          - **Publicly trusted roots**：信任由 **Trust config** 設定驗證的憑證，以及所有公開信任的 CA。
          - **No additional roots**：僅信任由 **Trust config** 設定驗證的憑證。
11. 按一下 **Add Gateway**。

### gcloud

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
     > **注意：** `networkAttachment` 欄位在連線範本與 Agent Gateway 上設定後即不可變更。您無法透過改用不同的連線範本，來變更現有 Gateway 的網路連結。

   - `DOMAIN_NAME`：（選用）一或多個用於 DNS 對等互連的網域尾碼（例如 `corp.internal.`、`googleapis.com.` 或 `.`）。針對您要對等互連的每個網域尾碼，在 `domains` 下新增一個清單項目。每個值都必須以結尾的點（`.`）結束，且必須有對應的私人 Cloud DNS 代管區域已授權給目標網路使用。

     如需設定 `domains` 欄位的其他指引，請參閱 [DNS 對等互連網域模式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-vpc-connectivity.md.txt#dns-peering-domain-patterns)。
   - `targetNetwork`：（選用）用於 DNS 對等互連的目標 VPC 網路的完整資源 URI。視您的部署拓撲而定，這是包含網路連結子網路的 VPC 網路，或獨立 DNS 中樞專案中的 VPC 網路：

     - `TARGET_VPC_PROJECT_ID`：擁有目標 VPC 網路的專案的專案 ID：獨立部署為 `AGENT_GATEWAY_PROJECT_ID`、Shared VPC 主網路為 `HOST_PROJECT_ID`，獨立 DNS 中樞網路為 `DNS_HUB_PROJECT_ID`。請一律使用專案 ID（而非專案編號）指定 `targetNetwork`。
     - `TARGET_VPC_NETWORK_NAME`：目標 VPC 網路的名稱。
   - `VPC_EGRESS_MODE`：設定[輸出路由模式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-vpc-connectivity#how-it-works)。設為 `PRIVATE_RANGES_ONLY` 或 `ALL_TRAFFIC`。

   - `tlsConfig`：（選用）透過 HTTPS 連線至私人端點時，用於伺服器憑證驗證的 TLS 設定：

     - `TRUST_CONFIG_NAME`：包含您的私人 CA 憑證或信任錨點的 Certificate Manager `TrustConfig` 資源名稱。
     - `ADDITIONAL_ROOTS_OPTION`：指定除了自訂信任設定之外，是否也信任公開信任的 CA 根憑證：
     - 設為 `PUBLICLY_TRUSTED_ROOTS`（預設），同時信任由 `trustConfig` 參數驗證的憑證與所有公開信任的 CA。如果您的代理程式也會連線至 Google Cloud API（`*.googleapis.com`）或其他公開 HTTPS 端點，您必須將 `additionalRoots` 設為 `PUBLICLY_TRUSTED_ROOTS`；若未設定此項，Agent Gateway 不會信任 `googleapis.com` 的 Google 簽署憑證。
     - 設為 `NO_ADDITIONAL_ROOTS`，只信任由 `trustConfig` 參數驗證的憑證。

     > [!NOTE]
     > **注意：** `trustConfig` 欄位在連線範本上設定後即不可變更，且當連線範本已附加至 Gateway 時，Agent Gateway 不會自動套用 `tlsConfig` 的就地變更（例如更新 `additionalRoots`）。若要更新 TLS 設定，請參閱 [Updating VPC egress settings](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-vpc-connectivity#updating-egress-settings)。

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

- **更新 DNS 對等互連、VPC 輸出模式或 TLS 設定（`tlsConfig`）**：在連線範本上，`tlsConfig.trustConfig` 欄位設定後即不可變更，且對 `tlsConfig` 的就地更新（例如新增或變更 `additionalRoots`）不會被已附加的 Agent Gateway 套用。若要更新現有閘道上的 DNS 對等互連設定（包括將 `targetNetwork` 切換至不同的 VPC 網路或專案）、VPC 輸出模式或 `tlsConfig` 設定，請建立參照*相同* `networkAttachment`、但設定已更新的新連線範本，並執行 `gcloud network-services agent-gateways import`，將 Agent Gateway 指向新範本。此更新會就地完成，不需重新建立閘道或重新部署已連線的代理程式。

- **變更網路連結**：`networkAttachment` 本身在連線範本與 Agent Gateway 上設定後即不可變更。若要切換至不同的網路連結，您必須建立新的連線範本與新的 Agent Gateway。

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
- 對於 Shared VPC 與跨專案 DNS 中樞-分支部署，輸出與 DNS 解析路徑中的每個專案（包括擁有網路連結子網路的專案、擁有 `targetNetwork` 的專案，以及任何託管跨專案或已對等互連私人 Cloud DNS 區域的獨立專案）都必須與您部署 Agent Gateway 的專案位於相同服務邊界中。即使您在 Shared VPC 服務專案中建立網路連結，此規則仍適用，因為子網路與 VPC 網路仍屬於主專案。

### DNS 對等互連網域模式

本節說明網域解析模式，以及設定連線範本中 `domains` 欄位的選項。

**網域名稱設定**：請依據下列考量設定連線範本中的 `domains` 欄位：

- **私人內部網域**：若要解析託管於 VPC 網路中的私人內部服務（例如 `service.corp.internal`），請指定您的內部網域尾碼（例如 `corp.internal.`）。必須有相符的私人 Cloud DNS 代管區域（完全相符或父尾碼）已授權給目標 VPC 網路使用，或在距離目標 VPC 網路一個 DNS 對等互連躍點內可連線。

- **分割視野 DNS（具有 RFC 1918 IP 的公開網域）**：如果您使用公開 DNS 區域託管指向內部私人 IP 的記錄（例如 `mcp.example.com` 解析至 RFC 1918 位址，供 Certificate Manager 公開憑證使用），閘道會使用公開遞迴 DNS 自動解析這些記錄，不需要 DNS 對等互連。

- **使用 VPC Service Controls 的 Google Cloud API**：當 `ALL_TRAFFIC` 設定為強制執行 VPC Service Controls 時，Google API 請求必須解析至 `restricted.googleapis.com` IP 範圍（`199.36.153.4/30`）或內部 PSC 端點。請在您的 VPC 網路中建立私人 Cloud DNS 區域，將 `*.googleapis.com` 對應至 `restricted.googleapis.com`，並在連線範本的 `domains` 欄位中加入 `googleapis.com.`。

- **多網域解析模式**：如果您的部署需要解析多個私人網域尾碼，請選擇下列模式之一：

  - **對等互連多個個別網域**：在 `dnsPeeringConfig` 的 `domains` 欄位中指定網域尾碼清單（例如 `corp.internal.`、`prod.internal.` 與 `googleapis.com.`）。清單中的每個網域都必須以結尾的點（`.`）結束，且必須有相符的私人 Cloud DNS 代管區域已授權給目標 VPC 網路使用，或已與目標 VPC 網路對等互連。
  - **整合父尾碼（建議）**：將內部服務整合至共用的父網域尾碼之下（例如 `*.internal.` 或 `*.corp.internal.`），並將該父網域加入 `domains` 清單。
  - **以轉送或對等互連區域進行全域根對等互連**：在連線範本的 `domains` 欄位中加入 `"."`，並在目標 VPC 網路（`targetNetwork`）中設定下列其中一種根（`.`）區域：

    - Cloud DNS **私人轉送區域**，指向上游遞迴解析器（例如 `8.8.8.8` 或內部企業解析器），其中目標 VPC 網路中更具體的私人區域會依最長尾碼相符優先比對。
    - 中央 DNS 中樞網路中的 Cloud DNS **對等互連區域**（請參閱[設定 DNS 對等互連](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-vpc-connectivity.md.txt#set-up-dns-peering)），以第三個 VPC 網路為目標，該網路可解析內部私人區域與公開名稱。

    > [!CAUTION]
    > **警告：** 請勿為根網域（`.`）設定*權威*私人區域。權威根區域只會解析其中定義的記錄，對所有其他網域傳回 `NXDOMAIN`，這可能導致外部 SaaS 端點與 Google Cloud API 無法解析。

### 跨專案 DNS 區域與對等互連需求

連線範本的 `dnsPeeringConfig` 設定支援跨 VPC 網路與 Cloud DNS 區域專案的跨專案 DNS 拓撲：

- **跨專案 `targetNetwork`（與 `networkAttachment` 脫鉤）**：當 `targetNetwork` 位於與 Agent Gateway 不同的專案（例如 Shared VPC 主專案或中央 DNS 中樞專案）時，Agent Gateway 會使用 Agent Gateway 服務代理程式驗證目標網路及其區域。請依[共用 VPC 或跨專案部署](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-vpc-connectivity#shared-vpc-permissions)所述，在 `targetNetwork` 專案上授予必要的服務代理程式角色。
- **跨專案 DNS 區域繫結**：已授權給 `targetNetwork` 的私人 Cloud DNS 代管區域，可以位於擁有 `targetNetwork` 的專案，或使用[跨專案繫結](https://docs.cloud.google.com/dns/docs/zones/cross-project-binding)位於獨立的 DNS 專案。

  當私人區域位於 Agent Gateway 不會檢查的獨立專案（例如獨立的跨專案 DNS 繫結專案，或 Agent Gateway 服務代理程式缺少 `roles/dns.reader` 角色的第二躍點對等互連專案）時，Agent Gateway 會略過區域驗證並允許該設定。請確認您在 `domains` 中正確指定尾碼，因為這些專案中區域的網域拼寫錯誤不會在建立範本期間被發現，且會在執行階段以 `NXDOMAIN` 失敗。
- **支援的區域類型與兩個躍點的對等互連上限**：`domains` 中設定的每個網域，都可以透過下列任一受管理的區域類型，在 `targetNetwork` 中解析：

  - **權威私人區域**：解析直接在區域中定義的記錄。
  - **轉送區域**：將查詢轉送至設定的私人轉送目標或上游解析器。
  - **Cloud DNS 對等互連區域（第二個對等互連躍點）**：Cloud DNS 最多遵循[兩個對等互連躍點](https://docs.cloud.google.com/dns/docs/zones/zones-overview.md.txt#dns_peering_limitations_and_key_points)，而 Agent Gateway 受管理的對等互連區域到 `targetNetwork` 會使用第一個躍點。如果 `targetNetwork` 比對到以第三個 VPC 網路為目標的 Cloud DNS 對等互連區域（躍點 2），目的地網路必須使用**權威私人區域**或**轉送區域**回答查詢。將查詢透過另一個對等互連區域轉送至第四個網路（第三個對等互連躍點）或形成對等互連循環，會導致驗證失敗（或在執行階段無法解析）。

如果您的工作負載分支網路對等互連至中央 DNS 中樞，而中樞再對等互連至第三個專案，請將 `targetNetwork` 直接指向 DNS 中樞網路，以維持在兩個對等互連躍點之內。設定步驟請參閱[設定 DNS 對等互連](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-vpc-connectivity#set-up-dns-peering)。

### 使用 Google 群組擴展 Agent Runtime 服務專案

如果您將多個 Agent Runtime 服務專案連線至 Agent Gateway 主專案，並逐一授予每個服務代理程式跨專案存取權，您每新增一個專案，就必須更新主專案的 IAM 政策。在大規模部署中，隨著角色綁定增加，您也可能達到 [IAM 政策上限](https://docs.cloud.google.com/iam/quotas.md.txt#limits)。

若要避免每新增一個服務專案就更新主專案的 IAM 政策，您可以改透過單一 Google 安全群組管理存取權：

1. **建立安全群組**：[在 Google Admin 控制台](https://knowledge.workspace.google.com/admin/groups/control-access-to-sensitive-data-with-security-groups)中，或執行 [`gcloud identity groups create`](https://docs.cloud.google.com/sdk/gcloud/reference/identity/groups/create) 指令，[建立安全群組](https://docs.cloud.google.com/identity/docs/how-to/update-group-to-security-group)。

   > [!NOTE]
   > **注意：** 如要將 [service
   > agents](https://docs.cloud.google.com/iam/docs/service-account-types#service-agents) 加入 Google 群組，您必須為該群組開啟 [external
   > members](https://support.google.com/a/answer/167097#zippy=%2Ccan-external-users-participate-in-groups) 選項。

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
