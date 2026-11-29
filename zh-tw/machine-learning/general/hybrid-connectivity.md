---
title: "混合式連線"
original_title: "Hybrid connectivity"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/hybrid-connectivity"
lastmod: "2026-11-20T00:25:09+00:00"
---

本文件首先概述如何擴展以[私人服務存取](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/private-services-access.md.txt)部署的 Agent Platform 服務的連通範圍。

接著簡要討論將服務部署至 [Private Service Connect 端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/psc-endpoints.md.txt) 的動機，以備這種方式更符合您的需求。

由於私人服務存取會將 Agent Platform 服務託管在與您的網路對等互連的代管網路中，在閱讀本文件其餘內容之前，請先確保您已熟悉 [VPC 對等互連](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/vpc-peering.md.txt) 的內容。

依預設，對等互連設定僅允許對等互連的 Agent Platform 網路連線至您本機子網路中的端點。匯出自訂路徑可讓生產者網路連線至*您的*網路具有靜態或動態路徑的其他網路。

由於[不支援傳遞性對等互連](https://docs.cloud.google.com/vpc/docs/vpc-peering.md.txt#transit-network)，即使啟用了「匯出自訂路徑」，來自 Agent Platform 的連線也無法連線至與您的網路直接對等互連的其他網路中的端點。在下圖所示的範例中，封包可以穿越對等互連連線 #1，但無法穿越對等互連連線 #2。

![With transitive peering](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/general/images/transitive-peering.png)

如要讓 Agent Platform 能連線至使用者網路 #2，請如下圖所示，以 VPN #2 取代對等互連連線 #2。

![Without transitive peering](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/general/images/no-transitive-peering.png)

在對等互連連線 #1 中啟用自訂路徑，可讓來自 Agent Platform 網路的 IP 封包連線至使用者網路 #2。

如要讓來自使用者網路 #2 的回應封包能路由回 Agent Platform 網路，使用者網路 #2 的路由表中也需要存在回程路徑。VPN 路徑是透過 Cloud Router 上的 Border Gateway Protocol (BGP) 交換的，我們可以在使用者 #1 中[自訂 BGP 設定](https://docs.cloud.google.com/network-connectivity/docs/router/how-to/advertising-custom-ip.md.txt)，向其對等端使用者網路 #2 廣播一條前往 Agent Platform 網路範圍 `10.1.0.0/16` 的路徑。

請注意，您可以編輯 VPN #1 BGP 設定的兩端，讓地端網路與 Agent Platform 網路能互相學習對方的路徑。由於並未嘗試透過*連續的*對等互連連線傳輸來自 Agent Platform 網路的正向路徑封包或回應封包（就任何單一網路而言），這些轉送嘗試都不會被明確封鎖。

## 設定從 Agent Platform 到網際網路的連線

如果啟動工作負載時未指定網路，該工作負載會在獨立的 Google 代管生產者專案中執行。

如果指定了網路，該工作負載會在與消費者專案對等互連的生產者專案中執行。

依預設，Agent Platform 網路有自己的網際網路路徑，生產者網路也有自己的預設網際網路路徑。

如要強制生產者網路的出站連線改經您的網路路由，您可以啟用[對等互連的 VPC Service Controls](https://docs.cloud.google.com/sdk/gcloud/reference/beta/services/vpc-peerings/enable-vpc-service-controls)。請注意，這與 [VPC Service Controls](https://docs.cloud.google.com/vpc-service-controls/docs/overview.md.txt) 是不同的設定。

為對等互連啟用 VPC Service Controls 會在 Agent Platform 網路中造成下列變更：

- 刪除預設的網際網路路徑。
- 建立一條目的地為 `199.36.153.4/30`、以下一個躍點為預設網際網路閘道的路徑。
- 為 `*.googleapis.com` 建立 Cloud DNS 代管私人區域，並備有適當記錄，將主機名稱對應至這四個位址之一。
- 授權該區域供 `servicenetworking` VPC 網路使用。

完成此變更後，您可以從您的網路匯出預設路徑，確保前往網際網路的出站連線會經由您的 VPC 網路路由。此變更也讓您可以對來自 Agent Platform 的出站流量套用任何所需的政策。

> [!NOTE]
> **注意：** 由於為對等互連啟用 VPC Service Controls 會刪除生產者專案中的預設路徑，工作負載不會有外部 IP 位址。這表示這些連線必須經由您 VPC 網路中的 NAT 執行個體或 Web Proxy 路由，才能存取網際網路。

您可以執行下列指令，查詢對等互連的 VPC Service Controls 狀態；

    gcloud services vpc-peerings get-vpc-service-controls \
      --network YOUR_NETWORK

如果該設定已啟用，會傳回 `enabled: true`；如果已停用，則傳回空清單（`{}`）。

### 搭配 VPC Service Controls 使用

如果為工作負載指定了網路，且啟用了 [VPC Service Controls](https://docs.cloud.google.com/vpc-service-controls/docs/overview.md.txt)，該工作負載會在與消費者專案對等互連、且受與消費者網路相同政策約束的生產者網路中執行。

如果這些政策封鎖出站流量，該工作負載同樣無法連線至網際網路。在這種情況下，您必須依照上一節的步驟，強制工作負載的出站流量通過您 VPC 網路中的 NAT 執行個體。

## 使用 Proxy 設定從 Agent Platform 出發的連線

另一種控制 Agent Platform 出站 IP 的模式，是強制工作負載的出站連線通過由您控制的 Web Proxy。這也能讓您檢查出站連線是否符合規範。

不過，使用第三方 Proxy 會迫使使用者管理 Proxy 的憑證，以處理驗證方面的問題。此外，這些 Proxy 提供的加密套件清單，可能與 Agent Platform SDK 與 API 所預期的沒有交集。

Google Cloud 現在提供 [Secure Web Proxy](https://docs.cloud.google.com/secure-web-proxy/docs/overview.md.txt) 來支援這種模式。您現在可以依照[部署 Secure Web Proxy 執行個體](https://docs.cloud.google.com/secure-web-proxy/docs/quickstart.md.txt)快速入門指南操作，並調整您的工作負載，改用它進行出站連線。這些連線看起來會像是源自 Proxy 的來源 IP 位址。

> [!NOTE]
> **注意：** 管線元件需要 [KFP 程式庫](https://pypi.org/project/kfp/) 才能啟動。

如果元件映像中尚未安裝 KFP 程式庫，管線會在執行任何您可能已指定 Proxy 的程式碼*之前*，嘗試安裝它。

如果管線依賴 Proxy 才能從網際網路安裝套件，這次嘗試將會失敗，您可能會看到類似下列的錯誤：

    Could not find a version that satisfies the requirement kfp==2.7.0

在這種無法於執行程式碼前安裝 KFP 的情況下，您必須使用已預先安裝 KFP 的映像。

您可以將 KFP 加入任何基礎映像，並推送至您的存放區。

下列 Dockerfile 範例將 KFP 加入 `python:3.8` 基礎映像。

    FROM python:3.8
    RUN pip install kfp==2.7.0

接著您可以設定管線的 `@component` 使用這個映像：

    @component(base_image="$PATH_TO_YOUR_REPOSITORY:YOUR_IMAGE")

管線元件開始執行後，您的程式碼就能自由地透過 Proxy 安裝其他套件。下列範例使用位於 `https://10.10.10.10:443` 的 Proxy 安裝 `numpy`。

    import subprocess
    subprocess.call(['pip', 'install', '--proxy', 'https://10.10.10.10:443', 'numpy'])`

## 設定 API 存取的許可清單

對於 Gemini Enterprise Agent Platform 工作負載與 Google API 之間的交易，您必須允許工作負載存取 Google API 使用的 IP 範圍。為此，您可以執行提供的[傳回預設網域 IP 位址的指令碼](https://docs.cloud.google.com/vpc/docs/access-apis-external-ip.md.txt#ip-addr-defaults)。

## 透過 Private Service Connect 提供混合式連線

以[私人服務存取](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/private-services-access.md.txt)部署 Agent Platform 服務有若干限制。

- 您可能需要為每個工作負載[保留大批私人 IP 位址集區](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/using-private-ip.md.txt#reserving-ip-ranges)，同時避免與您的 VPC 位址發生衝突。
  - 即使初始設定正確，平行執行多個工作負載仍可能造成 [RANGES_EXHAUSTED](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/troubleshooting.md.txt?component=any#ranges_exhausted_ranges_not_reserved)。
- 網路部署與疑難排解的複雜度：
  - 由於不支援傳遞性對等互連，您需要部署複雜的因應措施，才能在與您的 VPC 網路對等互連的不同網路之間建立連線。
  - 生產者環境中路由表的狀態並非一目了然。由於您無法存取租戶專案，若不經過大量測試，往往難以判斷 Agent Platform 工作負載實際能連線至哪些目標。

另一種模式是將這些服務部署至 [Private Service Connect 端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/psc-endpoints.md.txt)。

- 該服務在您的 VPC 網路內只消耗單一 IP 位址，讓您可以保留私人位址空間供自己使用。
- 由於 Agent Platform 服務 IP 位於您自己的網路中，[建立並執行連線測試](https://docs.cloud.google.com/network-intelligence-center/docs/connectivity-tests/how-to/running-connectivity-tests.md.txt)以評估它與您環境中其他位置之間的連通性會更簡單。
