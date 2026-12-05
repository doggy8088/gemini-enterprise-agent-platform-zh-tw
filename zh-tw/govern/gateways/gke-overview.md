---
title: "GKE 總覽"
original_title: "GKE Overview"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/gke-overview"
lastmod: "2026-12-04T00:47:31+00:00"
---

> [!WARNING]
>
> **Preview**
>
>
> This product or feature is
>
> subject to the "Pre-GA Offerings Terms" in the General Service Terms section
> of the [Service Specific
> Terms](https://docs.cloud.google.com/terms/service-terms#1).
>
> Pre-GA products and features are available "as is" and might have limited support.
>
> For more information, see the
> [launch stage descriptions](https://cloud.google.com/products/#product-launch-stages).

當您在 Google Kubernetes Engine (GKE) 上部署自主 AI 代理程式時，這些工作負載會連線至外部資源，例如 Model Context Protocol (MCP) 伺服器、SaaS API 以及其他代理程式。

由於 AI 代理程式會根據使用者提示詞動態決定執行路徑，其網路相依關係會即時變化。Agent Gateway 提供集中式治理模型，用於保護、管理與監控這類動態的代理程式流量。

本文件適用對象為負責管理與保護 GKE 基礎架構的平台工程師，以及在 GKE 上建構與部署 AI 代理程式的開發人員。

## 為什麼要使用 Agent Gateway？

Agent Gateway for GKE 提供一致的使用者體驗，用於治理託管於 GKE 的代理程式，並在整個機群的所有代理程式互動中集中強制執行治理與存取政策。

- **套用語意脈絡：** 落實零信任原則。Gateway 不再侷限於防火牆規則，而是將每次互動的語意脈絡、意圖與酬載內容（提示詞／回應）一併納入考量。
- **複合授權：** 解決「身分必要性」問題。安全模型可處理複合授權，強制執行同時驗證代理程式身分（程式碼是否可信？）與使用者身分（該使用者是否具有權限？）的政策，適用於代理程式代表使用者行事的情境。
- **AI 防護措施：** 為保護工作負載免於提示詞注入、越獄與資料外洩，Gateway 與 Google Cloud Model Armor 整合。透過 Extension bindings，您可以將請求與回應淨化範本附加至 Gateway，在酬載抵達代理程式或外部目標之前先行評估。
- **自動化加密：** Gateway 運用無 sidecar 的 GKE ambient proxy 與其他網路服務，自動完成 Gateway 與代理程式工作負載之間的 mTLS 交握、TLS 終止與檢查，無需修改程式碼，也無需自訂憑證管理。
- **開箱即用的可觀測性：** 受治理的代理程式會自動呈現豐富的遙測資料，包括工作階段追蹤，附互動式瀑布式追蹤圖，顯示執行路徑、堆疊追蹤、屬性，以及逐步的輸入與輸出。

## 核心概念

瞭解下列概念與產品，是使用 GKE 上的 Agent Gateway 的基礎：

- **[GKE ambient
  proxy](https://docs.cloud.google.com/kubernetes-engine/docs/how-to/prepare-ambient-networking)：** 無 sidecar 的服務網格資料平面，可簡化 GKE 網路。您可以用它自動化雙向 TLS (mTLS)，並攔截代理程式的輸出流量。
- **[Secure Web Proxy (SWP)](https://docs.cloud.google.com/secure-web-proxy/docs/overview.md.txt)：** 透明的正向 Proxy，用於對代理程式的輸出流量強制執行安全政策並執行 TLS 檢查。
- **[GKE
  Gateway](https://docs.cloud.google.com/kubernetes-engine/docs/concepts/gateway-api)：** Kubernetes Gateway API 的 GKE 實作，用於為輸入的用戶端至代理程式流量佈建 Application Load Balancer。
- **[Model Armor](https://docs.cloud.google.com/security-command-center/docs/model-armor-overview)：** AI 安全服務，用於淨化傳入的提示詞與傳出的回應，防範提示詞注入與資料外洩。
- **[Identity-Aware Proxy (IAP)](https://docs.cloud.google.com/iap/docs/concepts-overview.md.txt)：** 建立集中式授權層的服務，在此用於對經由 Secure Web Proxy 輸出的流量強制執行存取政策。
- **[Agent Identity](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/agent-identity-overview.md.txt)：** 指派給代理程式、與工作負載綁定的安全 SPIFFE ID，用於驗證與存取控制。
- **[Agent Registry](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/agent-registry.md.txt)：** 組織內所有已核准代理程式、Model Context Protocol (MCP) 伺服器與工具的中央目錄。
- **[Extension
  binding](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/extension-bindings-overview)：** 用於將可自訂的授權與內容安全擴充功能（例如 Model Armor）附加至 Agent Gateway 以評估酬載的機制。

## 運作方式

您可以將 Agent Gateway 與 Google Cloud 網路服務組合使用，以兩個方向保護代理式互動流程。

- **用於受治理的代理程式對外存取的 Agent Gateway（代理程式至任意位置）：** 將代理程式的輸出請求安全地路由至外部服務、工具與其他代理程式。您可以設定 GKE ambient proxy，攔截流量並將其重新導向至 Google Cloud Secure Web Proxy (SWP)。SWP 會強制執行您的安全政策、執行 TLS 檢查，並讓您將存取決策委派給 Google Cloud Identity-Aware Proxy (IAP) (IAP) 或自訂擴充功能。
- **用於受治理的用戶端存取的 Agent Gateway（用戶端至代理程式或 MCP 伺服器）：** 管理外部用戶端與 Google 託管服務如何與您在 GKE 叢集中的代理程式互動。您可以佈建標準的 Google Cloud Application Load Balancer (GKE Gateway)，並使用 Kubernetes 自訂資源套用全方位的防護措施。您可以使用 `GCPAuthzPolicy` 強制執行身分、中繼資料與 MCP 工具 RBAC 控制，並使用 `GCPExtensionBinding` 進行酬載評估與委派式防護措施（例如 Model Armor）。

## 支援的版本與區域

您的叢集必須執行 GKE 1.37.2-gke.1042000 以上版本，該版本可在 Rapid 發布管道取得。

此外，Agent Gateway for GKE 僅可在下列區域使用：

- `europe-west1`
- `us-central1`

## 何時使用 Agent Gateway

如果您要在 GKE 叢集上部署 AI 代理程式，且需要達成下列任一目標，就適合使用 Agent Gateway：

- 保護並治理代理程式與使用者、其他代理程式，以及外部工具與服務的互動方式。
- 維持嚴格的安全態勢，同時不拖慢開發人員的速度。
- 監控代理程式的效能、行為與健康狀態。
- 自動化複雜的網路工作，包括雙向 TLS (mTLS) 與 TLS 檢查。
- 套用 AI 專屬的防護措施，例如提示詞淨化。

## 必要條件與需求

在設定用於受治理的用戶端存取或受治理的代理程式對外存取的 Agent Gateway 之前，請先完成下列必要條件：

1. 啟用必要的 API：

   ```bash
   gcloud services enable \
       agentregistry.googleapis.com \
       certificatemanager.googleapis.com \
       gkehub.googleapis.com \
       iap.googleapis.com \
       modelarmor.googleapis.com \
       networksecurity.googleapis.com \
       networkservices.googleapis.com \
       privateca.googleapis.com \
       serviceextensions.googleapis.com
   ```
2. 建立一個已設定 ambient networking 的新 GKE 叢集。
   您的叢集必須執行 GKE 1.37.2-gke.1042000 以上版本，該版本可在 Rapid 發布管道取得。

   如要建立已啟用所有必要功能的 Standard 叢集，請執行下列指令：

   ```bash
   gcloud beta container clusters create CLUSTER_NAME \
       --machine-type=e2-standard-4 \
       --enable-ambient-networking \
       --enable-dataplane-v2 \
       --enable-fleet \
       --gateway-api=standard \
       --location=LOCATION \
       --release-channel=rapid \
       --workload-pool=PROJECT_ID.svc.id.goog
   ```

   請替換下列項目：
   - `CLUSTER_NAME`：您的叢集名稱。
   - `LOCATION`：您的叢集所在區域或可用區。
   - `PROJECT_ID`：您的 Google Cloud 專案 ID。
3. 設定 `kubectl` 以與您的叢集通訊：

   ```bash
   gcloud container clusters get-credentials CLUSTER_NAME \
       --location=LOCATION
   ```

   請替換下列項目：
   - `CLUSTER_NAME`：您的叢集名稱。
   - `LOCATION`：您的叢集所在區域或可用區。

## 後續步驟

- 如要向 Agent Registry 註冊您的代理程式，請參閱[註冊 GKE 託管的代理程式](https://docs.cloud.google.com/agent-registry/register-agents.md.txt)。
- 如要保護並治理代理程式的輸出流量，請參閱[在 GKE 上設定用於受治理的代理程式對外存取的 Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-gke-egress)。
- 如要保護並治理代理程式的輸入流量，請參閱[在 GKE 上設定用於受治理的用戶端存取的 Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-gke-ingress)。
- 如要監控代理程式的流量與行為，請參閱[監控 Agent Gateway 流量](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/monitor-agent-gateway.md.txt)。
