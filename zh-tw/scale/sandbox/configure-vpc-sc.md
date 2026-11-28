---
title: "設定 VPC Service Controls"
original_title: "Configure VPC SC"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sandbox/configure-vpc-sc"
lastmod: "2026-11-20T00:25:16+00:00"
---

使用 [Private Service Connect](https://docs.cloud.google.com/vpc/docs/private-service-connect.md.txt) (PSC-E / PSC-I) 控制 Agent Platform 沙箱的私人輸入與網際網路輸出。這些控制可讓沙箱在周界內或無周界的情況下，符合 [VPC Service Controls](https://docs.cloud.google.com/vpc-service-controls/docs/overview.md.txt) 的要求。

> [!NOTE]
> **注意：** 如需瞭解 VPC Service Controls 如何適用於更廣泛的 Agent Runtime 與其他 Agent Platform 服務，請參閱[搭配 Agent Platform 使用 VPC Service Controls](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/vpc-service-controls)。

## 總覽

[VPC Service Controls](https://docs.cloud.google.com/vpc-service-controls/docs/overview.md.txt) 可讓您定義服務周界，隔離 Google Cloud 資源，以降低資料外洩的風險。Gemini Enterprise Agent Platform 沙箱為您的代理程式提供安全、隔離的運算環境，可執行不受信任的程式碼、驅動網頁瀏覽器（電腦使用），或執行自訂容器映像檔。沙箱會公開互動式資料平面並進行對外呼叫，因此以兩種 Private Service Connect 控制加以治理：私人輸入 (PSC-E) 與輸出控制 (PSC-I)。

當您在周界內執行沙箱時，下列內容會受到保護並留在您的邊界之內：

- 代理程式在沙箱工作階段期間讀取或寫入的資料（沙箱磁碟上的檔案、記憶體內狀態）。
- 沙箱[快照](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sandbox/manage-snapshots.md.txt)，可擷取磁碟與記憶體內狀態，並自動儲存在 Cloud Storage 值區中。
- 與沙箱資料平面交換的請求與回應（例如電腦使用指令與螢幕截圖）。
- 從 Artifact Registry 拉取的自訂容器映像檔。
- 沙箱對 Google API 發出的呼叫（例如 Cloud Storage 或 Agent Platform）。

您也可以在沒有 VPC Service Controls 周界的情況下設定輸入與輸出控制，因為讓沙箱符合 VPC Service Controls 要求的正是 PSC-E（私人輸入）與 PSC-I（輸出）。如要在沒有 VPC Service Controls 周界的情況下設定輸入與輸出，請跳至[使用 Private Service Connect 介面 (PSC-I) 控制沙箱輸出](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sandbox/configure-vpc-sc.md.txt#control-egress)。

## 限制與注意事項

為沙箱設定 VPC Service Controls 與 Private Service Connect 時，請留意下列限制與安全邊界：

- **沒有內建的沙箱網域允許清單**：沙箱與 `SandboxEnvironmentTemplate` 資源沒有內建的網域允許清單欄位。在 `egress_control_config` 上啟用 `internet_access: True` 且未設定 `network_attachment`，會授予對公開 IP 位址不受限制的對外存取（`0.0.0.0/0`，不含私人 RFC 1918 範圍與 `169.254.0.0/16` 中繼資料範圍）。如要依網域名稱 (FQDN)、URL 或 IP 位址限制對外連線，您必須使用 Private Service Connect 介面 (`network_attachment`) 將沙箱輸出橋接至您的 VPC，並在 VPC 中使用 Cloud Next Generation Firewall (Cloud NGFW) 或 Secure Web Proxy (Secure Web Proxy) 強制執行篩選。
- **私人輸入僅限單一消費者專案**：私人輸入 (PSC-E) 最多只能為一個消費者專案啟用，且該專案必須與沙箱執行所在的同一個使用者專案。
- **DNS 解析與防通道**：當輸出橋接至您的 VPC 時，僅支援透過 Cloud DNS 對等互連 (`dns_peering_configs`) 的私人名稱解析；公開 DNS 轉送已停用，以防止 DNS 通道外洩。
- **Cloud Audit Logs 與網路威脅檢查**：Cloud Audit Logs 會記錄控制平面生命週期呼叫與資料平面執行 RPC（`ExecuteSandboxEnvironment`、`BidiExecuteSandboxEnvironment` 與 `AuthorizeSandboxEnvironmentAccess`），但受 VPC Service Controls 保護的資源無法提供請求與回應酬載記錄。容器內個別子程序與網路通訊端不會記錄在 Cloud Audit Logs 中；如要檢查對外連線並偵測網路威脅，請在 VPC 中啟用 VPC Flow Logs、Cloud NGFW 規則記錄、Cloud DNS 查詢記錄與 Secure Web Proxy 記錄。
- **沙箱內隔離身分**：沙箱內的程式碼以無特權的租戶身分執行，在您的專案上沒有任何 Identity and Access Management (IAM) 角色，不會繼承父代理程式的 [Agent Identity](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/agent-identity.md.txt) 或服務帳戶，也無法向 Compute Engine 中繼資料伺服器 (`169.254.169.254:80`) 查詢憑證。詳情請參閱[執行身分與憑證邊界](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sandbox.md.txt#execution-identity)。
- **周界存取層級**：除非呼叫者符合周界上的存取層級，否則會拒絕來自周界外的程式化與主控台存取。

## 事前準備

為沙箱設定 VPC Service Controls 或 Private Service Connect 之前，請先完成下列先決條件：

- 建立或找出包含您專案的 VPC Service Controls [服務周界](https://docs.cloud.google.com/vpc-service-controls/docs/create-service-perimeters.md.txt)。為了讓沙箱受到 VPC Service Controls 周界保護，您的 Google Cloud 專案必須在您建立沙箱之前就位於周界內。
- 在專案中啟用 Agent Platform API (`aiplatform.googleapis.com`)。
- 在執行沙箱的區域中備有 VPC 網路。
- 確認您具備所需角色：
  - 周界的 [Access Context Manager 管理員](https://docs.cloud.google.com/vpc-service-controls/docs/access-control.md.txt#required_roles)角色
  - 擁有網路連結專案中的 Compute Network Admin (`roles/compute.networkAdmin`)。

## 將 Agent Platform 新增至服務周界

將 Agent Platform API 新增至 VPC Service Controls 周界的受限制服務清單。這會保護 Agent Platform（包括沙箱控制平面），並封鎖對該 API 的公開網際網路存取，除非呼叫者位於[存取層級](https://docs.cloud.google.com/vpc-service-controls/docs/use-access-levels.md.txt)上。

1. 在 Google Cloud 主控台中開啟 **VPC Service Controls**，並編輯您的周界。
2. 在**受限制的服務**下，新增 **Agent Platform API** (`aiplatform.googleapis.com`)。
3. 確保沙箱使用的依附元件位於同一個周界中，通常是 **Cloud Storage** (`storage.googleapis.com`) 與 **Artifact Registry** (`artifactregistry.googleapis.com`，用於自訂容器映像檔）。快照儲存會自動為您處理。
4. 如要恢復周界外受信任使用者（例如您的公司網路）的存取權，請將存取層級附加至周界。

## 選用：設定 Google API 的私人存取

在 VPC Service Controls 周界內，沙箱會透過受限制的虛擬 IP 位址 (VIP) 私下連線至 Google API。從您自己的 VPC 與地端網路，也請使用受限制的 VIP，讓請求永遠不會經過公開網際網路：

- 將 `*.googleapis.com` 路由至受限制的 VIP `199.36.153.4/30`，並在呼叫 Google API 的子網路上啟用 [Private Google Access](https://docs.cloud.google.com/vpc/docs/private-google-access.md.txt)。
- 為 `googleapis.com`（如果您會拉取映像檔，也包括 `pkg.dev` / `gcr.io`）建立 Cloud DNS 私人區域，解析至受限制的 VIP。

> [!NOTE]
> **注意：** 如果您使用 Private Service Connect 存取 Google API，可以定義自訂端點 IP 與 DNS 名稱。請參閱[設定 Private Service Connect 以存取 Google API](https://docs.cloud.google.com/vpc/docs/configure-private-service-connect-apis.md.txt)。

## 使用 Private Service Connect 介面 (PSC-I) 控制沙箱輸出

由於沙箱不包含內建的網域允許清單設定，只要您需要允許清單對外網域 (FQDN)、篩選 URL，或讓沙箱連線至私人服務，請使用 Private Service Connect 介面 (PSC-I)。PSC-I 會將所有沙箱輸出橋接至您的 VPC，讓您能以自己的 VPC 安全控制治理並記錄該流量，無論您的專案是否位於 VPC Service Controls 周界內。

本步驟中的每個資源，都建立在擁有沙箱的使用者專案中，或其共用 VPC 主機專案中。輸出會導向您在範本上設定的單一 VPC 網路與網路連結。

### 建立網路連結

為沙箱建立網路連結：

```bash
# A dedicated subnet for the PSC interface (minimum /28)
gcloud compute networks subnets create sandbox-psc-subnet \
    --network=YOUR_VPC \
    --range=10.0.0.0/28 \
    --region=REGION

# The network attachment the sandbox connects into
gcloud compute networks network-attachments create sandbox-egress-na \
    --region=REGION \
    --connection-preference=ACCEPT_AUTOMATIC \
    --subnets=sandbox-psc-subnet
```

### 從沙箱範本參照連結

在 `SandboxEnvironmentTemplate` 上設定輸出欄位，讓沙箱透過您的 VPC 路由輸出：

```python
from vertexai import Client

client = Client(project="PROJECT_ID", location="REGION",
                http_options={"api_version": "v1beta1"})

templates = client.agent_engines.sandboxes.templates
op = templates.create(
    name=agent_instance_name,
    display_name="cu-vpcsc-template",
    config={
        "custom_container_environment": {
            "custom_container_spec": {"image_uri": "IMAGE_URI"},
            "ports": [{"port": 8080, "protocol": "TCP"}],
        },
        "egress_control_config": {
            "internet_access": True, # Enables outbound access from the sandbox. With VPC-SC, that traffic is bridged into your VPC.
            "customer_vpc_network":
                "projects/PROJECT_ID/global/networks/YOUR_VPC", # The VPC network in your project that egress is bridged into. Checked by VPC-SC at creation time.
            "network_attachment":
                "projects/PROJECT_ID/regions/REGION/networkAttachments/sandbox-egress-na", # The network attachment that accepts the sandbox's PSC interface.
        },
    },
)
```

PSC 介面會建立通往您 VPC 的私人路徑，當 `internet_access` 啟用時，平台會自動將沙箱的輸出導向該介面。

如要設定並治理離開 VPC 的路徑，請決定您需要網際網路輸出還是僅私人輸出：

- [**網際網路輸出：**](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sandbox/configure-vpc-sc.md.txt#set-up-internet-egress) 如需網際網路輸出，必須使用 Cloud NAT，並使用 Cloud Next Generation Firewall (Cloud NGFW) 規則或 Secure Web Proxy 進行目的地控制。
- [**僅私人輸出**](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sandbox/configure-vpc-sc.md.txt#setup-private-egress)（連線至 VPC 或地端服務，不連網際網路）：不需要 Cloud NAT。您只需要路由、防火牆規則與 DNS 對等互連。

#### 設定網際網路輸出並治理目的地

沙箱以內部 (RFC 1918) 位址進入您的 VPC，因此需要 [Cloud NAT](https://docs.cloud.google.com/nat/docs/overview.md.txt) 才能連線至網際網路。如果您的目的地依來源 IP 允許清單控管，請保留靜態輸出 IP。

```bash
# Reserve a static egress IP (optional, for destination-side allow-listing)
gcloud compute addresses create sandbox-egress-ip --region=REGION

# Cloud Router + NAT for the region, scoped to the PSC subnet
gcloud compute routers create sandbox-egress-router \
    --network=YOUR_VPC --region=REGION

gcloud compute routers nats create sandbox-egress-nat \
    --router=sandbox-egress-router --region=REGION \
    --nat-external-ip-pool=sandbox-egress-ip \
    --nat-custom-subnet-ip-ranges=sandbox-psc-subnet
```

如要限制沙箱流量經過 VPC 時可連線的目的地，請選擇您需要的控制層級：

- [**Cloud NGFW**](https://docs.cloud.google.com/firewall/docs/about-firewalls.md.txt)（網路層）：全域網路防火牆政策，包含允許規則（支援 FQDN 物件）以及對其他所有流量的預設拒絕：

  ```bash
  gcloud compute network-firewall-policies create sandbox-egress-policy --global

  # Allow only the destinations your agent needs (by FQDN)
  gcloud compute network-firewall-policies rules create 1000 \
      --firewall-policy=sandbox-egress-policy --global-firewall-policy \
      --direction=EGRESS --action=allow --layer4-configs=tcp:443 \
      --dest-fqdns=api.partner.example.com

  # Default-deny the rest of egress
  gcloud compute network-firewall-policies rules create 65000 \
      --firewall-policy=sandbox-egress-policy --global-firewall-policy \
      --direction=EGRESS --action=deny --layer4-configs=all \
      --dest-ip-ranges=0.0.0.0/0

  gcloud compute network-firewall-policies associations create \
      --firewall-policy=sandbox-egress-policy --global-firewall-policy \
      --network=YOUR_VPC
  ```
- [**Secure Web Proxy**](https://docs.cloud.google.com/secure-web-proxy/docs/overview.md.txt)（應用程式／L7）：在 VPC 中部署 Secure Web Proxy 作為輸出檢查點，實現具 TLS 感知、依 URL 的政策，並將 PSC 子網路的輸出路由經過它。

> [!NOTE]
> **注意：** 如要監控對外連線並偵測沙箱內潛在的威脅或資料外洩企圖，請在允許與拒絕規則上啟用 [Firewall Rules Logging](https://docs.cloud.google.com/firewall/docs/using-firewall-rules-logging) (`--enable-logging`)、在 `sandbox-psc-subnet` 上啟用 [VPC Flow Logs](https://docs.cloud.google.com/vpc/docs/flow-logs.md.txt)，並在 Secure Web Proxy 中啟用存取記錄。

#### 設定僅私人輸出

如果沙箱只需要 VPC 或地端的私人服務，請確保 VPC 有通往目的地的路由，以來自 PSC 子網路 (`10.0.0.0/28`) 的輸出防火牆規則允許它，並[透過 DNS 對等互連解析服務名稱](https://docs.cloud.google.com/dns/docs/zones/zones-overview.md.txt#peering_zones)。

### 設定 DNS 對等互連

讓沙箱透過您的 VPC 進行名稱解析，而不是使用公開解析器（這也能封鎖 DNS 通道外洩）。在 VPC 中建立包含沙箱所需記錄的 Cloud DNS 私人區域，然後設定 [DNS 對等互連](https://docs.cloud.google.com/dns/docs/zones/zones-overview.md.txt#peering_zones)，讓沙箱從該區域解析名稱。

### 授予服務代理程式存取權（共用 VPC）

如果網路連結位於與沙箱執行專案不同的專案（專案 A 與專案 B），請將專案 B 的 Agent Platform 服務代理程式在專案 A 上的 Compute Network User 角色授予它：

```bash
# Agent Platform service agent of the project that runs the sandbox
service-PROJECT_NUMBER@gcp-sa-aiplatform.iam.gserviceaccount.com

# On the project that owns the network attachment
gcloud projects add-iam-policy-binding NETWORK_PROJECT_ID \
    --member="serviceAccount:service-PROJECT_NUMBER@gcp-sa-aiplatform.iam.gserviceaccount.com" \
    --role="roles/compute.networkUser"
```

請替換下列內容：

- `PROJECT_NUMBER`：執行沙箱之專案的專案編號。
- `NETWORK_PROJECT_ID`：擁有網路連結之專案的 ID。

## 使用 Private Service Connect (PSC-E) 啟用私人輸入

互動式工作負載會公開用戶端必須連線的資料平面。請透過 VPC 中的私人 Private Service Connect 端點 (PSC-E) 連線至該資料平面，而不是透過公開網際網路。

### 宣告允許的消費者專案

在範本上設定輸入設定，指定允許連線的消費者專案。只有沙箱執行所在的同一個使用者專案，才能對沙箱 VPC 進行私人輸入。

從該同一個專案的 VPC 連線至沙箱：

```python
config = {
    # ...custom_container_environment, egress_control_config...
    "ingress_control_config": {
        "private_service_connect_config": {
            # Must be the same project the sandbox runs in.
            "enable_private_service_connect": True,
        }
    },
}
```

### 在 VPC 中建立 PSC 端點

建立沙箱後，從其連線資訊讀取服務連結：

```python
# The sandbox returns a service attachment to connect to
service_attachment = sandbox.connection_info.service_attachment
```

接著，保留內部 IP 位址，並在 VPC 中建立以該服務連結為目標的轉送規則 (PSC 端點)：

```bash
# Reserve an internal IP and create the PSC endpoint
gcloud compute addresses create sandbox-ingress-ip \
    --region=REGION --subnet=YOUR_SUBNET

gcloud compute forwarding-rules create sandbox-ingress-ep \
    --region=REGION \
    --network=YOUR_VPC \
    --address=sandbox-ingress-ip \
    --target-service-attachment=SERVICE_ATTACHMENT_URI
```

該專案 VPC 中（或可透過它連線）的用戶端，現在可透過端點的私人 IP 連線至沙箱（例如透過沙箱 WebSocket 或 CDP 連接埠連線的用戶端）。

## 後續步驟

如要繼續設定並保護您的沙箱，請參閱下列資源：

- 閱讀[沙箱總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sandbox.md.txt)與[自訂容器 (BYOC)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sandbox/custom-containers.md.txt)。
- 瞭解 [Private Service Connect 介面如何與 Agent Runtime 搭配運作](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/private-service-connect-interface.md.txt)。
- 查看 [VPC Service Controls 疑難排解](https://docs.cloud.google.com/vpc-service-controls/docs/troubleshooting.md.txt)。
- 依照 [Agent Engine PSC 介面程式碼研究室](https://codelabs.developers.google.com/agent-engine-psc-interface-private) 進行端對端輸出逐步操作。
