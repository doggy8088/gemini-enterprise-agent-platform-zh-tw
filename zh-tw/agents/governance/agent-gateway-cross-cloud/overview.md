---
title: "總覽"
original_title: "Overview"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/governance/agent-gateway-cross-cloud/overview"
lastmod: "2026-11-20T00:24:58+00:00"
---

> [!WARNING]
>
> **Preview**
>
>
> This feature is
>
> subject to the "Pre-GA Offerings Terms" in the General Service Terms section of the
> [Service Specific
> Terms](https://docs.cloud.google.com/terms/service-terms#1).
>
> Pre-GA features are available "as is" and might have limited support.
>
> For more information, see the
> [launch stage descriptions](https://cloud.google.com/products/#product-launch-stages).

> [!NOTE]
> **申請存取權：** Agent Gateway for cross-cloud 目前為有限預覽版。如要使用這項功能，請填寫[存取權申請表單](https://docs.google.com/forms/d/e/1FAIpQLSeUpnNRtYQjLRblii-KoUbJJ7DjEV6fvQAfO21IAXgVSqFjpw/viewform)。

Agent Gateway for cross-cloud 將 Gemini Enterprise Agent Platform 的治理能力延伸至 Google Kubernetes Engine (GKE) 之外、任何符合雲端原生運算基金會 (CNCF) 標準的 Kubernetes 叢集。範例包括內部部署的 Red Hat OpenShift 叢集、裸機環境中的叢集，以及第三方雲端中的叢集，例如 Amazon Elastic Kubernetes Service (Amazon EKS) 與 Azure Kubernetes Service (AKS)。

Agent Gateway for cross-cloud 採用解耦的三平面架構：

- **SaaS 管理平面**：由 Google Cloud 代管的中央平面，提供 [Agent Registry](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/agent-registry.md.txt)、[Model Armor](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/configure-model-armor.md.txt)、[Identity-Aware Proxy (IAP)](https://docs.cloud.google.com/iap/docs/concepts-overview.md.txt)、[Workload Identity Federation](https://docs.cloud.google.com/iam/docs/workload-identity-federation-with-kubernetes.md.txt) 與 [Google Cloud Observability](https://docs.cloud.google.com/stackdriver/docs.md.txt)。
- **跨雲端控制平面**：全域共同擁有的 xDS 控制平面，以及叢集內的控制器 (`agent-governance-cross-cloud-controller`)。控制器會監看您叢集中的服務、工作負載與自訂資源，並將其與 Google Cloud 同步，以進行代理程式註冊與閘道設定。
- **衛星資料平面**：專用的 Envoy Proxy ([Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/agent-gateway-overview.md.txt) for cross-cloud Proxy)，由您在自己的 Kubernetes 命名空間中管理。每個 Proxy 都會搭配 Agent Identity Runtime (AIR) sidecar 執行，由 sidecar 為 Proxy 仲介工作負載身分與憑證。

## 共同責任模式

Agent Gateway for cross-cloud 能與您現有的網路堆疊整合，無需汰換目前的基礎架構。這種方式兼具彈性與集中式治理。

- **Google 的責任**：Google 負責管理 SaaS 管理平面與跨雲端控制平面的路由設定。Google 也提供標準 Helm chart，用於部署 Agent Gateway for cross-cloud Proxy 與衛星元件。
- **您的責任**：您須負責 Google Cloud 之外的叢集與網路設定，包括下列工作：

  - 使用您現有的服務網格或網路堆疊，將流量轉送至 Agent Gateway for cross-cloud Proxy。
  - 注入 Kubernetes Service Account (KSA) token 以進行身分聯盟。
  - 確保叢集內的控制平面與資料平面元件能對外連線至 Google Cloud API。詳情請參閱[允許對外連線至 Google API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/governance/agent-gateway-cross-cloud/setup.md.txt#allow-egress)。
  - 保護您的 Google Cloud 專案與已註冊的叢集資源，避免遭到意外刪除。

## 以身分為先的零信任

Agent Gateway for cross-cloud 強制執行以身分為先的零信任政策。您在 Google Cloud 中集中定義 Model Armor 與 IAP 政策，再由您叢集中的 Proxy 針對每個請求執行這些政策。

## 定價

在有限預覽期間，Agent Gateway for cross-cloud 免費提供。不過，與 Agent Gateway for cross-cloud 搭配設定的其他 Google Cloud 產品（例如 Model Armor、Cloud Logging 與 Cloud Trace）仍依其標準費率計費。詳情請參閱下列定價頁面：

- [Model Armor 定價](https://cloud.google.com/security-command-center/pricing#model-armor-pricing)
- [Cloud Logging 與 Cloud Trace 定價](https://cloud.google.com/stackdriver/pricing)

## 已知問題

Agent Gateway for cross-cloud 在有限預覽期間有下列已知問題：

- **故障開放行為**：當 Proxy 無法連線至 Google Cloud，或繫結參照了不存在的 Model Armor 範本時，擴充功能繫結上的 `failOpen: true` 設定不會生效。詳情請參閱[設定 Model Armor](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/governance/agent-gateway-cross-cloud/enforce-policies.md.txt#configure-model-armor)。
- **閘道就緒狀態**：閘道可能會在實際開始於通訊埠 `8443` 接受連線前最多兩分鐘，就回報已就緒。詳情請參閱[建立閘道](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/governance/agent-gateway-cross-cloud/setup.md.txt#create-gateway)。
- **Agent Registry URL 唯一性**：叢集內服務 URL 在註冊至同一個專案的所有叢集之間必須唯一。詳情請參閱[為工作負載加上標籤以自動註冊](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/governance/agent-gateway-cross-cloud/deploy-agents.md.txt#annotate-workloads)。

## 後續步驟

- [設定 Agent Gateway for cross-cloud](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/governance/agent-gateway-cross-cloud/setup.md.txt)
- [部署並註冊跨雲端代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/governance/agent-gateway-cross-cloud/deploy-agents.md.txt)
- [強制執行跨雲端治理政策](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/governance/agent-gateway-cross-cloud/enforce-policies.md.txt)
- [設定跨雲端代理程式可觀測性](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/governance/agent-gateway-cross-cloud/observability.md.txt)
