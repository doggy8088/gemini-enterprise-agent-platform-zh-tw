---
title: "VPC PSC-I 設定"
original_title: "VPC PSC-I Setup"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/vpc-psc-i-setup"
lastmod: "2026-12-04T00:47:20+00:00"
---

本指南說明如何為 Gemini Enterprise Agent Platform 資源設定
[Private Service Connect 介面](https://docs.cloud.google.com/vpc/docs/about-private-service-connect-interfaces.md.txt)。

您可以為 Gemini Enterprise Agent Platform 中的特定資源設定 Private Service Connect 介面連線，包括：

- [Ray on Vertex AI](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/open-source/ray/create-cluster.md.txt#enable-psc-i)
- [自訂訓練](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/psc-i-egress.md.txt)
- [Gemini Enterprise Agent Platform Pipelines](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/configure-private-service-connect.md.txt)
- [Agent Runtime](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/agent-engine/deploy#psc-i)

與 [VPC 對等互連](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/vpc-peering.md.txt)
連線不同，Private Service Connect 介面連線是
可遞移的。這在

網路中需要較少的 IP 位址。這讓您在連線至 Google Cloud 專案中的其他
VPC 網路與地端環境時有更大的彈性。

本指南適用於熟悉 Google Cloud 網路概念的網路管理員。

## 目標

本指南涵蓋下列工作：

- 設定網路、子網路與網路附件。
- 將防火牆規則新增至您的 Google Cloud 網路主機專案。
- 建立 Agent Platform 資源，指定要使用 Private Service Connect 介面的網路附件。

## 開始之前

請使用下列說明建立或選取 Google Cloud 專案，
並將其設定為可搭配 Gemini Enterprise Agent Platform 與
Private Service Connect 使用。

1. 如果您不是專案擁有者，且沒有 [專案 IAM 管理員 (`roles/resourcemanager.projectIamAdmin`)](https://docs.cloud.google.com/resource-manager/docs/access-control-proj.md.txt#resourcemanager.projectIamAdmin) 角色，請要求擁有者授予您 [Compute Network Admin
   (`roles/compute.networkAdmin`)](https://docs.cloud.google.com/compute/docs/access/iam#compute.networkAdmin) 角色來管理網路資源。如果您只是在現有 VPC 網路中建立網路附件，您也可以改用包含 `compute.networkAttachments.create` 權限的自訂角色。
2. 將所需的角色指派給 [AI Platform Service Agent](https://docs.cloud.google.com/iam/docs/service-agents.md.txt#ai-platform-service-agent)。如需瞭解在不同情境中應授予哪些角色，請參閱本文件的 [Gemini Enterprise Agent Platform 服務代理程式所需角色](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/vpc-psc-i-setup.md.txt#service-agent-required-role) 一節。

## 設定 VPC 網路與子網路

> [!NOTE]
> **注意：**如果您已有現有的 VPC 網路，請確認子網路 IPv4 範圍位於[有效的 RFC 1918 範圍](https://docs.cloud.google.com/vpc/docs/subnets.md.txt#valid-ranges)內，然後前往[建立網路附件一節](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/vpc-psc-i-setup.md.txt#create-network-attachment)。

如果您沒有現有網路，請依照設定步驟建立新的 VPC 網路。

1. [建立 VPC 網路：](https://docs.cloud.google.com/vpc/docs/create-modify-vpc-networks.md.txt#gcloud_1)

   ```bash
   gcloud compute networks create NETWORK \
       --subnet-mode=custom
   ```

   將 <var translate="no">NETWORK</var> 替換為 VPC 網路的名稱。
2. [建立子網路：](https://docs.cloud.google.com/vpc/docs/create-modify-vpc-networks.md.txt#add-subnets)

   ```bash
   gcloud compute networks subnets create SUBNET_NAME \
       --network=NETWORK \
       --range=PRIMARY_RANGE \
       --region=REGION
   ```

   替換下列項目：
   - <var translate="no">SUBNET_NAME</var>：子網路的名稱。
   - <var translate="no">PRIMARY_RANGE</var>：新子網路的主要 IPv4 範圍，
     採用 CIDR 標記法。

     以下是 Agent Platform 的 IP 需求與限制：
     - Agent Platform 建議使用 `/28` 子網路。
     - 網路附件的子網路支援 RFC 1918 與非 RFC 1918 位址，但 100.64.0.0/20 與 240.0.0.0/4 子網路除外。
     - Agent Platform 只能連線至可從指定網路路由的 RFC 1918 IP 位址範圍。
     - Agent Platform 無法連線至私人使用的公開 IP 位址或下列非 RFC 1918 範圍：

       - `100.64.0.0/20`
       - `192.0.0.0/24`
       - `192.0.2.0/24`
       - `198.18.0.0/15`
       - `198.51.100.0/24`
       - `203.0.113.0/24`
       - `240.0.0.0/4`

     如需更多資訊，請參閱
     [IPv4 子網路範圍](https://docs.cloud.google.com/vpc/docs/subnets.md.txt#manually_created_subnet_ip_ranges)。
   - <var translate="no">REGION</var>：建立新子網路所在的 Google Cloud 區域。

## 建立網路附件

在 Shared VPC 部署中，請在主機專案中建立用於網路
附件的子網路，然後在服務專案中建立
Private Service Connect 網路附件。

下列範例說明如何
[建立會自動接受連線的網路附件](https://docs.cloud.google.com/vpc/docs/create-manage-network-attachments.md.txt)。

```bash
   gcloud compute network-attachments create NETWORK_ATTACHMENT_NAME \
       --region=REGION \
       --connection-preference=ACCEPT_AUTOMATIC \
       --subnets=SUBNET_NAME
```

將 <var translate="no">NETWORK_ATTACHMENT_NAME</var> 替換為網路附件的名稱。

如果網路附件是在與服務專案不同的專案中建立的，呼叫 Gemini Enterprise 時需要傳遞完整的網路附件路徑。

## Gemini Enterprise Agent Platform 服務代理程式所需角色

[Gemini Enterprise Agent Platform 服務代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/access-control.md.txt#service-agents)（AI Platform Service Agent）需要特定的 IAM 角色，才能管理網路資源並促進 Private Service Connect（Private Service Connect）介面連線。

視您的網路設定而定，請將下列角色授予服務代理程式（`service-PROJECT_NUMBER@gcp-sa-aiplatform.iam.gserviceaccount.com`）：

1. **Compute Network Admin (`roles/compute.networkAdmin`)**

   在建立網路附件的專案中，您必須將 `roles/compute.networkAdmin` 角色授予服務代理程式。如果您不想授予 `roles/compute.networkAdmin` 角色，可以建立包含下列權限的[自訂角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles.md.txt)並授予服務代理程式：
   - `compute.networkAttachments.get`
   - `compute.networkAttachments.update`
   - `compute.regionOperations.get`
2. **Compute Network User (`roles/compute.networkUser`)**

   如果您使用 [Shared VPC](https://docs.cloud.google.com/vpc/docs/provisioning-shared-vpc.md.txt#setting_up)，且在服務專案中建立網路附件，請將 `roles/compute.networkUser` 角色授予位於服務專案中的服務代理程式，並套用至 VPC 主機專案。

   如果網路附件所在的專案與您部署 Agent Platform 資源的專案不同（例如位於 Shared VPC 主機專案中），請將 `roles/compute.networkUser` 角色授予部署資源的專案的服務代理程式，並套用至包含網路附件的專案。如果您不想授予 `roles/compute.networkUser` 角色，可以建立具有 `compute.networkAttachments.get` 權限的[自訂角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles.md.txt)，並在包含網路附件的專案中將其授予該服務代理程式。
3. **DNS Peer (`roles/dns.peer`)**

   如要讓 Agent Platform 受管訓練或 Agent Runtime 等資源能夠解析私人 DNS 記錄，請將 `roles/dns.peer` 角色授予服務代理程式。請在您使用這些服務的專案中授予此角色。如果使用 Shared VPC，您也必須在 VPC 主機專案中將 `roles/dns.peer` 角色授予服務代理程式。

## 設定防火牆規則

系統會在

套用 [輸入防火牆規則](https://docs.cloud.google.com/firewall/docs/firewalls.md.txt)，
以啟用與 Private Service Connect 介面網路附件子網路的通訊，
連線來源為運算與地端端點。

設定防火牆規則是選用的。不過，我們建議您按照下列範例設定
常見的防火牆規則。

1. 建立允許在 TCP 通訊埠 22 上進行 SSH 存取的防火牆規則：

   ```bash
   gcloud compute firewall-rules create NETWORK-firewall1 \
       --network NETWORK \
       --allow tcp:22
   ```
2. 建立允許在 TCP 通訊埠 443 上進行 HTTPS 流量的防火牆規則：

   ```bash
   gcloud compute firewall-rules create NETWORK-firewall2 \
       --network NETWORK \
       --allow tcp:443
   ```
3. 建立允許 ICMP 流量（例如 ping 請求）的防火牆規則：

   ```bash
   gcloud compute firewall-rules create NETWORK-firewall3 \
       --network NETWORK \
       --allow icmp
   ```

## 設定私人 DNS 對等互連

如要讓設定 Private Service Connect 介面的 Agent Platform 受管訓練工作或 Agent Runtime 代理程式能夠解析客戶管理的 Cloud DNS 區域中的私人 DNS 記錄，您可以在設定或部署資源時指定網路附件並建立私人 DNS 對等互連。

您可以透過在 `psc_interface_config` 下的 `dns_peering_configs` 欄位中指定目標網路與網域名稱尾碼來設定 DNS 對等互連：

- **`dns_peering_configs`**：DNS 對等互連設定清單：
  - **`domain`**：私人 Cloud DNS 區域的 DNS 名稱。
  - **`target_project`**：代管 VPC 網路的專案。它可以與建立網路附件的專案不同。
  - **`target_network`**：目標專案中建立 DNS 對等互連的 VPC 網路名稱。

例如，在 Python 中建立資源時，您可以按照下列方式設定私人 DNS 對等互連：

```python
psc_interface_config = {
    "network_attachment": "NETWORK_ATTACHMENT",
    "dns_peering_configs": [
        {
            "domain": "DOMAIN_SUFFIX",
            "target_project": "TARGET_PROJECT",
            "target_network": "TARGET_NETWORK",
        },
    ],
}
```

替換下列項目：

- <var translate="no">NETWORK_ATTACHMENT</var>：網路附件的名稱或完整路徑。例如 `projects/SERVICE_PROJECT/regions/REGION/networkAttachments/NETWORK_ATTACHMENT_NAME`。如果您在與使用 Agent Platform 的服務專案不同的專案中建立網路附件，必須傳遞網路附件的完整路徑。
- <var translate="no">DOMAIN_SUFFIX</var>：私人 Cloud DNS 區域的 DNS 名稱（例如 `example.com.`）。
- <var translate="no">TARGET_PROJECT</var>：代管 VPC 網路的專案。它可以與建立網路附件的專案不同。
- <var translate="no">TARGET_NETWORK</var>：目標專案中建立 DNS 對等互連的 VPC 網路名稱。

## 疑難排解

本節說明為 Gemini Enterprise Agent Platform 設定 Private Service Connect 時的一些常見問題。

使用 Shared VPC 設定 Agent Platform 時，請在
使用 Agent Platform 的服務專案中建立網路附件。
這種做法有助於避免某些錯誤訊息，例如：

    _Please make sure that the Agent Platform API is enabled for the
    project_，方法是確保
    在正確的專案中啟用必要的權限與 API。

## 後續步驟

- 瞭解如何為 [Ray on Vertex AI](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/open-source/ray/create-cluster.md.txt) 使用 Private Service Connect 介面輸出。
- 瞭解如何為[自訂訓練](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/psc-i-egress.md.txt)使用 Private Service Connect 介面輸出。
- 瞭解如何為 [Agent Platform Pipelines](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/configure-private-service-connect.md.txt) 使用 Private Service Connect 介面輸出。
- 瞭解如何為 [Agent Runtime](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/agent-engine/deploy#psc-i) 使用 Private Service Connect 介面輸出。
