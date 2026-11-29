---
title: "網路"
original_title: "Networking"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/training-clusters/networking"
lastmod: "2026-11-20T00:25:38+00:00"
---

如果您對 Gemini Enterprise Agent Platform 訓練叢集感興趣，請聯絡您的業務代表以取得存取權。

Gemini Enterprise Agent Platform 訓練叢集是一項代管的 Google Cloud 服務，會佈建為您 VPC 內的 [Compute Engine 執行個體](https://docs.cloud.google.com/compute/docs/instances.md.txt)。這種部署模式可讓服務安全地連線至您 VPC 內的其他工作負載、Google 代管服務或多雲網路。

## 網路 MTU 要求

如要為訓練基礎架構實現最佳網路效能，您必須設定 VPC 網路的最大傳輸單元（MTU）。

### 建議的 MTU 設定

建議的 MTU 值取決於叢集中的 GPU 機器類型：

- 對於 A3 Ultra 和 A4 節點：請使用 8896 的 MTU。
- 對於 A3 Mega 節點：請使用 8244 的 MTU。

> [!IMPORTANT]
> **重要：**MTU 是整個網路的設定。您選取的值會套用至該 VPC 內的所有 VM 執行個體，並可能影響現有的工作負載。如需套用這項設定的指引，請參閱[Shared VPC](https://docs.cloud.google.com/vpc/docs/shared-vpc.md.txt)。

您可以建立新的 VPC，或使用現有的 VPC。

## 在新 VPC 中部署訓練叢集（建議做法）

建議的做法是將訓練叢集部署到新的、預先設定好的 VPC 網路中。這可確保系統自動套用正確的 MTU 設定，並避免影響現有的工作負載。

在新 VPC 中部署訓練叢集主要有兩個步驟：

1. 建立 VPC 網路：[建立新的 VPC 網路](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/training-clusters/networking.md.txt#new-vpc)。如要啟用巨型訊框，請將其 MTU 設為 8896。

2. 部署叢集：將訓練叢集部署到這個新設定的網路中。

按照這個順序，叢集的 VM 執行個體在初次啟動時會自動繼承正確的 MTU 設定。

> [!NOTE]
> **注意：**如果您在叢集已經執行後才變更 VPC 的 MTU，新設定不會自動生效。您必須重新啟動叢集的 VM 執行個體，強制它們採用新的網路 MTU。

### 建立並設定新的 VPC


1. 建立 VPC 網路。如要啟用巨型訊框，請將 <var translate="no">NETWORK_MTU</var> 設為 8896。

   ```
       # create VPC network
       gcloud compute networks create NETWORK \
         --project=PROJECT_ID \
         --subnet-mode=custom \
         --mtu=NETWORK_MTU
       
   ```
2. 建立要用來部署訓練叢集的子網路，並根據您的環境需求更新範圍。在這個範例中，訓練叢集部署使用 192.168.0.0/19 子網路。

   ```
       # create VPC subnet
       gcloud compute networks subnets create SUBNETWORK \
         --project=PROJECT_ID \
         --network=NETWORK \
         --region=REGION \
         --enable-private-ip-google-access \
         --range=192.168.0.0/19
       
   ```
3. 建立允許透過 IAP 以 SSH 連線至訓練叢集的防火牆規則。

   ```
       gcloud compute firewall-rules create allow-ssh-ingress-from-iap \
       --direction=INGRESS   --action=allow   --rules=tcp:22 \
       --source-ranges=35.235.240.0/20 --network NETWORK
       
   ```
4. 建立允許所有通訊埠和通訊協定連入訓練叢集子網路的輸入防火牆規則。

   ```
      gcloud compute --project=PROJECT_ID firewall-rules create allow-internal \
      --direction=INGRESS --priority=1000 --network=NETWORK \
      --action=ALLOW --rules=tcp:1-65535,udp:1-65535,icmp \
      --source-ranges=192.168.0.0/19 --enable-logging
      
   ```

## 在現有 VPC 中部署訓練叢集

如果您要將訓練叢集部署到已有 Cloud Storage 執行個體的現有網路中，強烈建議您使用巨型訊框（MTU 8896）以確保最佳效能。開始之前，請確認[您現有 VM 上的作業系統和應用程式可以支援這項變更](https://docs.cloud.google.com/vpc/docs/mtu#vms-and-mtu-settings)。

實作巨型訊框需要更新 VPC 的 MTU，必須在排定的維護時段內進行，以免造成網路不穩定。

唯一安全的做法是先停止該網路中所有執行中的 VM 執行個體。在 VM 仍處於活動狀態時變更 MTU，會導致設定不一致和連線不穩定。

停止所有 VM 後，您可以繼續執行下列步驟：

1. 將網路的 MTU 變更為您選取的設定（例如 8896）。
2. 網路更新完成後，重新啟動所有 VM。
3. 手動更新非 Linux VM。請注意，僅重新啟動對所有作業系統來說並不足夠。雖然使用公開 Linux 映像檔的 VM 會自動採用新的 MTU，但對於所有 Windows VM，以及不使用 DHCP 進行 MTU 設定的自訂映像檔 VM，您必須在作業系統內手動更新 MTU 設定。

其他要求：

- 在用來部署叢集的子網路中啟用 Private Google Access。
- 建立輸入防火牆規則，授予 IAP 存取叢集的權限。
- 建立輸入防火牆規則，允許所有流量進入叢集。

## 後續步驟

使用正確的 MTU 設定和防火牆規則準備好 VPC 網路後，接下來的步驟是建立並保護訓練叢集。

- 驗證您的網路設定：建立叢集之前，請執行[連線測試](https://docs.cloud.google.com/network-intelligence-center/docs/connectivity-tests/how-to/running-connectivity-tests.md.txt)，驗證您的 VPC 網路和 MTU 設定，尤其是在您修改了現有 VPC 的情況下。
- 使用服務範圍保護叢集：如要強化資料安全性，請使用 VPC Service Controls，在 Gemini Enterprise Agent Platform 資源周圍建立服務範圍。這有助於防止資料外洩。
  - [瞭解搭配 Gemini Enterprise Agent Platform 使用的 VPC Service Controls](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/vpc-service-controls.md.txt)
- 從混合式或多雲環境連線：如要從內部部署資料中心或公有雲存取訓練叢集，請使用 Google Cloud 提供的混合式連線選項。
  - [瞭解 Cloud VPN](https://docs.cloud.google.com/network-connectivity/docs/vpn/concepts/overview.md.txt)
  - [瞭解 Cloud Interconnect](https://docs.cloud.google.com/network-connectivity/docs/interconnect/concepts/overview.md.txt)
