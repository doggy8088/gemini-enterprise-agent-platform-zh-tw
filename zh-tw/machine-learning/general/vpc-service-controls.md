---
title: "VPC Service Controls"
original_title: "VPC Service Controls"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/vpc-service-controls"
lastmod: "2026-11-20T00:25:30+00:00"
---

[VPC Service Controls](https://docs.cloud.google.com/vpc-service-controls/docs/overview.md.txt) 可以協助您降低
Gemini Enterprise Agent Platform 資料外洩的風險。請使用
VPC Service Controls 建立*服務邊界*，以保護您指定的
資源與資料。例如，當您使用 VPC Service Controls 保護 Agent Platform 時，下列
成品無法離開您的服務邊界：

- AutoML 模型或自訂模型的訓練資料
- 您建立的模型
- 您在 Agent Platform 上使用 Neural Architecture Search 搜尋到的模型
- 線上推論的請求
- 批次推論請求的結果
- Gemini 模型

## 控制 Google API 的存取

如
[從地端環境與多雲存取 Gemini Enterprise Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/netsec-overview.md.txt#access-methods)中所述，Agent Platform API
包含多種存取方式，包括公開網際網路、
適用於 Google API 的 Private Service Connect，以及 Private Google Access。

### 公開存取

根據預設，這些公開 API 可從網際網路連線；不過，
使用時需要 IAM 權限。適用於 Google API 的 Private Service Connect 與 Private Google Access 等功能
可促進透過混合式網路架構進行私人
通訊，但不會消除 Agent Platform API 的公開
網際網路存取能力。

如要建立對 API 存取的精細控制，並明確限制公開
網際網路曝露，實作 VPC Service Controls 就變得不可或缺。
當您建立 VPC Service Controls（VPC-SC）邊界，並將
Gemini Enterprise 納入其受保護的服務時，所有對您
Agent Platform 執行個體的公開網際網路存取都會自動遭到封鎖。因此，
嘗試以程式化方式或使用
Google Cloud 控制台存取 Agent Platform 服務的使用者會遭到拒絕，除非他們已納入允許清單。

如要恢復邊界外部授權來源（例如公司辦公室的使用者）的存取，請參閱
[允許從 VPC Service Controls 邊界外部存取受保護資源的公開端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/vpcsc-public-endpoint.md.txt#select_the_access_level)，瞭解部署
操作說明。

### 私人存取

需要將公開 Google API 限制為私人存取的機構
可以將 VPC Service Controls 與適用於
Google API 的 Private Service Connect（VPC Service Controls 組合）或 Private Google Access 搭配使用。
當部署在混合式網路上與 Google Cloud 內部時，兩種
選項都能讓地端環境私人存取 Google API。
不過，適用於 Google API 的 Private Service Connect 還能
彈性定義自訂 IP 位址與 DNS 端點名稱。

最佳做法是使用受限制的虛擬 IP（VIP），搭配
適用於 Google API 的 Private Service Connect 或 Private Google Access，
為 Google Cloud 服務的請求提供私人網路路由，而無需
將請求曝露於網際網路。受限制的 VIP 支援所有
VPC Service Controls 可保護、且需要考量地端環境與 VPC 網路的
API。以下是一些範例：

- [允許從 VPC Service Controls 邊界外部的私人端點跨雲存取受保護的資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/vpc-psc-i-multicloud-access.md.txt)
- [瞭解如何使用客戶 PSC Google APIs 端點](https://docs.cloud.google.com/vpc/docs/configure-private-service-connect-apis.md.txt#using-endpoints)（VPC 網路範例）
- [地端網路範例](https://docs.cloud.google.com/vpc-service-controls/docs/private-connectivity.md.txt#on-premises_network_example)

## 透過私人服務存取控制 API 存取

下列透過私人服務存取部署的 Agent Platform API
在實施於受 VPC Service Controls 保護的環境中時，需要額外的網路設定：

- Vector Search（索引查詢）
- 自訂訓練（資料平面）
- Agent Platform Pipelines
- 私人線上預測端點

例如，Agent Platform Pipelines 是 Google 代管（生產者）的
服務，部署於單一租戶專案與 VPC 網路中，
能夠根據消費者需求擴充支援的服務。
生產者與消費者網路之間的通訊是透過
VPC 網路對等互連建立的，但網際網路輸出除外，該輸出會透過
生產者網路路由。

在生產者網路中，存在一條允許網際網路輸出的預設路由，
此外還可不受限制地存取 Google API。更新生產者
網路以支援受限制的 VIP，需要啟用
[VPC Service Controls for peerings](https://docs.cloud.google.com/sdk/gcloud/reference/services/vpc-peerings/enable-vpc-service-controls)，
該功能會對部署於服務網路生產者網路中的所有
[支援服務](https://docs.cloud.google.com/vpc/docs/private-services-access.md.txt#private-services-supported-services)
執行下列動作：

- 移除 IPv4 預設路由（目的地 `0.0.0.0/0`，下一個躍點為預設網際網路閘道）。
- 建立 Cloud DNS 代管的私人區域，並授權這些區域供服務生產者 VPC 網路使用。這些區域包括 `googleapis.com`、`pkg.dev`、`gcr.io`，以及與 VPC Service Controls 相容的 Google API 與服務所需的其他網域或主機名稱。
- 區域中的記錄資料會將所有主機名稱解析為 `199.36.153.4`、`199.36.153.5`、`199.36.153.6` 與 `199.36.153.7`。

另一種從生產者網路移除預設路由、且不影響現有 Google 代管服務的方法，是使用
[透過 Cloud Interconnect 的 HA VPN](https://cloud.google.com/architecture/ccn-distributed-apps-design/connectivity#inter-vpc-connectivity-for-centralized-services)，
包含下列步驟：

1. 部署服務 VPC 網路，並透過 HA VPN 連線至消費者 VPC 網路。
2. 在服務 VPC 網路中部署 Google 代管服務。
3. 啟用 [VPC Service Controls for peerings](https://docs.cloud.google.com/sdk/gcloud/reference/services/vpc-peerings/enable-vpc-service-controls)。
4. 如果代管服務需要連線至地端環境，請從 Cloud Router 廣告私人服務存取子網路，作為[自訂路由廣告](https://docs.cloud.google.com/network-connectivity/docs/router/how-to/advertising-custom-ip.md.txt)。
5. 使用[匯出自訂路由](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/vpc-peering.md.txt#export-custom-routes)選項，更新服務網路 VPC 網路對等互連。

## 適用於生成式 AI 微調管道的 VPC Service Controls 支援

下列模型的微調管道提供 VPC Service Controls 支援：

- `Gemini 2.5` 系列[模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/supervised-tuning.md.txt#supported_models)。
- `text-bison for PaLM 2`
- `BERT`
- `T5`
- `textembedding-gecko` 系列模型。

## 將 VPC Service Controls 與 Gemini Enterprise Agent Platform Pipelines 搭配使用

服務邊界會封鎖 Agent Platform 對網際網路上第三方
API 與
服務的存取。如果您使用 [Google Cloud Pipeline 元件或建立自己的自訂管道元件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/introduction.md.txt#pipeline-component)來搭配
Agent Platform Pipelines，您無法從公開的
[Python Package Index（PyPI）登錄檔](https://pypi.org/)安裝 PyPI 相依性。相反地，您必須
執行下列其中一項操作：

- [使用自訂容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/vpc-service-controls.md.txt#use-custom-containers)。
- [從
  Artifact Registry 存放區安裝套件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/vpc-service-controls#install-packages-ar-repo)。

### 使用自訂容器

作為正式軟體最佳做法，元件作者應使用
容器化的 Python 元件，並將相依性建置到容器
映像中，如此一來在管道執行期間就不需要即時安裝。一種做法如下：

1. 使用 Kubeflow Pipelines SDK 與其他預先安裝的套件，建置您自己的容器映像。例如，您可以使用 `us-docker.pkg.dev/vertex-ai/training/tf-cpu.2-17:latest` 作為映像的基底層，並新增額外圖層，在容器建置時安裝套件。
2. 更新元件定義程式碼，將 `base_image` 路徑與
   `install_kfp_package` 旗標設為 `False`。此旗標會指示 KFP 編譯器
   不要將 pip install kfp 指令注入容器命令列，
   因為 Kubeflow Pipelines SDK 套件已安裝於映像中。
   例如：

   ```python
   @component(
       base_image='gcr.io/deeplearning-platform-release/tf-cpu.2-17',
       install_kfp_package=False,
   )
   def my_component(...):
       ...
   ```

### 從 Artifact Registry 存放區安裝套件

或者，您可以在專案中建立 Artifact Registry 存放區、
將 Python 套件存放在其中，並按照本節所述設定您的 Agent Platform
環境以從其中安裝。如需更多資訊，請參閱
[管理 Python 套件](https://docs.cloud.google.com/artifact-registry/docs/python/manage-packages.md.txt#additional_information)。

#### 設定角色與權限

1. Agent Platform 環境的服務帳戶必須具備 `iam.serviceAccountUser` 角色。
2. 如果您從專案網路中的存放區安裝自訂 PyPI 套件，且此存放區沒有公開 IP 位址：
   1. 將存取此存放區的權限指派給環境的服務帳戶。
   2. 確認專案中已設定與此存放區的連線。

#### 建立存放區

1. 在專案中[建立 VPC 模式的 Artifact Registry 存放區](https://docs.cloud.google.com/artifact-registry/docs/securing-with-vpc-sc.md.txt#ar-vpc)。
2. 將所需的 Python 套件存放在存放區中。

#### 設定 Agent Platform 環境以從存放區安裝

如要從一或多個 Artifact Registry 存放區安裝自訂 PyPI 套件，
請對 `@dsl.component` 進行類似下列的呼叫：

```python
@dsl.component(packages_to_install=["tensorflow"],
pip_index_urls=['https://us-central1-python.pkg.dev/mygcpproject1/pypi-repo1/simple', 'https://us-central1-python.pkg.dev/mygcpproject2/pypi-repo2/simple'],)
def hello_world(text: str) -> str:
    import my_package
    import tensorflow

    return my_package.hello_world(text)
```

## 將 VPC Service Controls 與 PSC Interface 搭配使用

下列透過私人服務連線介面部署的 Agent Platform API
在實施於受 VPC Service Controls 保護的環境中時，
需要額外的網路設定：

- 自訂訓練（資料平面）
- Agent Platform Pipelines
- 私人線上推論端點
- Agent Runtime

Agent Platform 生產者服務存取公開
網際網路的能力，取決於專案的安全性設定，具體而言，取決於
您是否使用 VPC Service Controls：

- **未使用 VPC Service Controls**：代管
  Agent Platform 的 Google 代管租戶會保留預設的網際網路存取權。此輸出
  流量會直接從生產者服務執行的安全 Google 代管環境輸出。
  此行為的例外是
  Agent Runtime，它不提供網際網路輸出。
  相反地，您需要部署一台具有 RFC 1918 位址的 Proxy VM，
  以便輸出至網際網路。

- **使用 VPC Service Controls**：當您的專案被 VPC Service Controls
  （VPC-SC）邊界包圍時，代管
  Agent Platform 的 Google 代管環境的預設網際網路存取權會遭到封鎖。這項
  限制是一項安全措施，旨在防止資料外洩。如要
  讓 Agent Platform 在此情境下存取公開網際網路，
  您必須明確設定安全的輸出路徑，將流量透過您的 VPC 網路路由。

建議的方法包括：

1. 在 VPC 邊界內的 RFC 1918 子網路中部署 Proxy 伺服器。
2. 建立 Cloud NAT 閘道，讓 Proxy VM 能夠連線至網際網路。
3. 在執行階段環境中定義 Proxy 伺服器（IP 位址或 FQDN）。

這項工作沒有規定或偏好的網路 Proxy。您可以使用
任何合適的解決方案。範例包括：
[Squid proxy](http://www.squid-cache.org/)、
[HAProxy](https://www.haproxy.com/)、
[Envoy](https://www.envoyproxy.io/) 與
[TinyProxy](https://tinyproxy.github.io/)。

## 建立服務邊界

如需建立服務邊界的總覽，請參閱 VPC Service Controls 文件中的[建立服務
邊界](https://docs.cloud.google.com/vpc-service-controls/docs/create-service-perimeters)。

### 將受限制的服務新增至您的邊界

建立服務邊界時，建議您納入所有
受限制的服務，作為
[安全性最佳做法](https://docs.cloud.google.com/vpc-service-controls/docs/enable.md.txt)。這種全面的
做法有助於將潛在弱點與未經授權的存取降至最低。
不過，在某些情境下，貴機構可能有特定的
需求，著重於保護 Gemini Enterprise Agent Platform 及其互連的
API。在這種情況下，您可以靈活地選取並納入僅
營運所需的特定 Agent Platform API。

您可以納入服務邊界的 Agent Platform API 包括下列項目：

- [Gemini Enterprise Agent Platform](https://docs.cloud.google.com/vpc-service-controls/docs/supported-products.md.txt#table_agent_platform) 支援下列服務與功能：
  - 批次推論
  - 資料集
  - Agent Platform Feature Store（Bigtable 線上服務）
  - Agent Platform Feature Store（最佳化線上服務）([已淘汰](https://docs.cloud.google.com/vertex-ai/docs/deprecations.md.txt))
  - Gemini Enterprise Agent Platform 上的生成式 AI（Gemini）
  - Model Registry
  - 線上推論
  - 開放模型微調
  - 語意治理政策
  - 語意治理政策引擎
  - Vector Search（索引建立）
  - Vector Search（索引查詢）
  - 自訂訓練（控制平面）
  - 自訂訓練（資料平面）
  - Agent Platform Pipelines
  - 私人線上推論端點
  - Colab Enterprise
  - Agent Runtime
  - 受管訓練叢集
  - Agent Platform 沙箱
- [Notebooks API](https://docs.cloud.google.com/vpc-service-controls/docs/supported-products.md.txt#table_notebooks) 支援下列服務：
  - Gemini Enterprise Agent Platform Workbench

## 限制

使用 VPC Service Controls 時，適用下列限制：

- URL 內容即時擷取功能會針對 VPC-SC 專案停用，以封鎖資料外洩。
- 針對資料標籤，您必須將標籤人員的 IP 位址新增至[存取層級](https://docs.cloud.google.com/vpc-service-controls/docs/use-access-levels.md.txt)。
- 針對 Google Cloud Pipeline 元件，元件會啟動容器，檢查其基底映像是否符合所有需求。KFP 套件，以及 `packages_to_install` 引數中列出的任何套件，都是容器的需求。如果基底映像（無論是提供的還是自訂的）中尚未存在任何指定的需求，元件會嘗試從 [Python Package Index（PyPI）](https://pypi.org/) 下載它們。由於服務邊界會封鎖 Gemini Enterprise Agent Platform 對網際網路上第三方 API 與服務的存取，下載會失敗並顯示 `Connection to pypi.org timed out`。如需避免此錯誤的方法，請參閱[將 VPC Service Controls 與 Agent Platform Pipelines 搭配使用](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/vpc-service-controls.md.txt#vpcsc-agent-platform-pipelines)。
- 將 VPC Service Controls 與 Agent Platform Workbench 中的自訂核心搭配使用時，您必須改為設定 DNS 對等互連，將 `*.notebooks.googleusercontent.com` 的請求傳送至子網路 199.36.153.8/30（`private.googleapis.com`），而非 199.36.153.4/30（`restricted.googleapis.com`）。
- 將 VPC Service Controls 與 Gemini Enterprise Agent Platform 推論搭配使用時，必須在專案加入服務邊界後建立端點。如果端點是在專案不屬於服務邊界時建立的，之後該專案加入服務邊界，則嘗試將模型部署至該端點將會失敗。如果端點是[共用公開端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/choose-endpoint-type.md.txt)，則傳送請求至該端點也會失敗。同樣地，如果端點是在專案屬於服務邊界時建立的，之後專案被移除，嘗試將模型部署至端點也會失敗。
- 將 VPC Service Controls 與 Agent Runtime 搭配使用時，專案必須在部署代理程式之前屬於服務邊界。如果代理程式是在專案加入邊界之前部署的，代理程式不會受到 VPC Service Controls 保護，並會繼續擁有公開網際網路存取權。
- Model Garden 一鍵式公開（專用端點）部署在 VPC-SC 環境中不受支援。請改用支援 VPC Service Controls 的[私人端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/choose-endpoint-type.md.txt)。如需更多資訊，請參閱[將模型部署至私人端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-garden/use-models.md.txt#deploy_a_model_to_a_private_endpoint)。
- [請求與回應記錄](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/request-response-logging.md.txt)無法搭配 VPC Service Controls 使用。

## 後續步驟

- 觀看 [VPC Service Controls：如何在共用 VPC 中區隔您的雲端專案](https://www.youtube.com/watch?v=ASR7xF5jAys)影片。
- 觀看 [如何在 VPC Service Controls 中使用試行模式](https://www.youtube.com/watch?v=_l-ei3ZlgWc)影片。
- 觀看 [VPC Service Controls：支援私人 IP 以建立精細存取控制](https://youtu.be/5MmVyXtQji8)影片。
- 深入瞭解 [VPC Service Controls](https://docs.cloud.google.com/vpc-service-controls/docs/overview.md.txt)。
- 深入瞭解 [VPC Service Controls 所需角色](https://docs.cloud.google.com/vpc-service-controls/docs/access-control.md.txt#required_roles)。
- 瞭解 [VPC Service Controls 問題疑難排解](https://docs.cloud.google.com/vpc-service-controls/docs/troubleshooting.md.txt)。
- 瞭解 [部署 Proxy VM 以從客戶 VPC 存取網際網路](https://codelabs.developers.google.com/agent-engine-psc-interface-private#0)。
