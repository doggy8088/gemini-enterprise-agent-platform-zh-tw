---
title: "Cloud Run 上的 Agent Gateway 總覽"
original_title: "Cloud Run Overview"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/cloud-run-overview"
lastmod: "2026-12-04T00:47:20+00:00"
---

> [!WARNING]
>
> **Limited Preview for Agent Gateway on
> Cloud Run**
>
>
> This feature is subject to the "Pre-GA Offerings Terms" in the General
> Service Terms section of the
> [Service Specific Terms](https://cloud.google.com/terms/service-terms#1).
> Pre-GA features are available "as is" and might have limited support. For
> more information, see the
> [launch stage descriptions](https://cloud.google.com/products/#product-launch-stages).
>
>
> This feature is in Limited Preview and is available only to projects on an
> allowlist. To request early access,
> [sign up here for the preview](https://docs.google.com/forms/d/e/1FAIpQLSeUpnNRtYQjLRblii-KoUbJJ7DjEV6fvQAfO21IAXgVSqFjpw/viewform).

Agent Gateway 將 Gemini Enterprise Agent Platform
的治理能力延伸至您在 Cloud Run 上建構與部署的 AI 代理程式。只要
將 Cloud Run 服務的輸出請求，透過以
[Secure Web Proxy](https://docs.cloud.google.com/secure-web-proxy/docs/overview.md.txt) 為後端的 Agent Gateway 路由，您就能強制執行統一的存取
政策、檢查提示詞與工具酬載的內容安全性，並擷取
記錄與追蹤，且無需變更代理程式應用程式程式碼。

如需完整的逐步設定說明，請參閱 Cloud Run 文件中的
[使用 Agent Gateway 治理代理程式](https://docs.cloud.google.com/run/docs/securing/agent-gateway-cloud-run.md.txt)。

## 優點

將 Agent Gateway 與 Cloud Run 搭配使用，可為您的代理程式工作負載
提供下列功能：

- 根據每個服務的加密 [Agent Identity](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/agent-identity-overview.md.txt)，對 Model Context Protocol (MCP) 伺服器、工具與外部端點的輸出呼叫強制執行最小權限存取規則。
- 透過 [Service Extensions](https://docs.cloud.google.com/service-extensions/docs/overview.md.txt) 擴充功能繫結附加 [Model Armor](https://docs.cloud.google.com/model-armor/overview.md.txt) 範本，掃描提示詞與回應中的提示詞注入、越獄與機敏資料外洩。
- 使用 Cloud Run [ambient networking](https://docs.cloud.google.com/run/docs/configuring/ambient-networking.md.txt) 與 [Direct VPC egress](https://docs.cloud.google.com/run/docs/configuring/vpc-direct-vpc.md.txt) 路由輸出容器流量，無需在代理程式框架中建置自訂 Proxy 邏輯。
- 將閘道代管在與 Cloud Run 服務相同的 Google Cloud 專案中，或使用 Shared VPC 在多個服務專案之間共用中央閘道。
- 在 Cloud Logging 與 Cloud Trace 中監控政策決策、MCP 工具呼叫與請求延遲。

## 關鍵元件

Cloud Run 的 Agent Gateway 部署
結合了下列元件：

- **[Cloud Run ambient networking](https://docs.cloud.google.com/run/docs/configuring/ambient-networking.md.txt)**：在您的代理程式容器旁執行 Google 受管理的 Envoy sidecar，攔截輸出連線並透過 mTLS 轉送。
- **[Secure Web Proxy](https://docs.cloud.google.com/secure-web-proxy/docs/deploy-swp-as-agent-gateway.md.txt)**：在您的 Virtual Private Cloud (VPC) 網路內執行，作為輸出政策強制執行點，執行 TLS 檢查並評估授權規則與擴充功能繫結。
- **[Agent Identity 與 Agent Registry](https://docs.cloud.google.com/run/docs/ai/agent-platform-features.md.txt)**：為您的 Cloud Run 代理程式指派與工作負載繫結的 SPIFFE 身分，並在組織的中央清冊中註冊代理程式、MCP 伺服器與工具。
- **[Identity-Aware Proxy (IAP) 與 Identity and Access Management (IAM) Unified Access Policies](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/iam-overview-uap.md.txt)**：評估特定的 Cloud Run 代理程式身分是否有權呼叫目標 MCP 伺服器、工具或端點。
- **[擴充功能繫結](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/extension-bindings-overview.md.txt)**：將 IAP 與 Model Armor 繫結至您的 Agent Gateway 資源，以評估輸出請求與回應。

## 運作方式

當您以 `--ambient-networking`、
`--vpc-egress=all`、`--functional-type=agent` 與
`--identity-type=agent-identity` 部署 Cloud Run 服務時，Cloud Run 會佈建
ambient Envoy sidecar，並為該服務指派 Agent Identity 主體。

您會建立 Network Services API `EgressRouting` 政策，將輸出流量
從 Cloud Run 服務導向與您的 Agent Gateway 資源
關聯的 Secure Web Proxy 執行個體。
ambient sidecar 會透過 Direct VPC egress，經由攜帶代理程式身分至 Secure Web Proxy 的
mTLS `CONNECT` 通道，傳送輸出連線。

Secure Web Proxy 會使用來自 Certificate Authority Service 或您私有 PKI 的憑證授權單位
終止輸出 TLS 工作階段，評估 MCP 方法與模型端點的 `ALLOW`
授權政策，並在將核准的請求轉送至目的地之前，透過擴充功能繫結呼叫
IAP 與 Model Armor。

## 支援的區域

您可以在下列區域使用 Cloud Run 上的 Agent Gateway：

- `europe-west1`
- `us-central1`

## 後續步驟

- 在 [使用 Agent Gateway 治理代理程式](https://docs.cloud.google.com/run/docs/securing/agent-gateway-cloud-run.md.txt) 中，為單一專案或 Shared VPC 部署設定輸出治理。
- 在 [排解 Agent Gateway 疑難](https://docs.cloud.google.com/run/docs/securing/troubleshoot-agent-gateway) 中，診斷路由、xDS 權限、TLS 檢查與政策錯誤。
- 在 [為 Cloud Run 設定 Agent Platform 功能](https://docs.cloud.google.com/run/docs/ai/agent-platform-features.md.txt) 中，瞭解 Agent Identity 與自動註冊。
- 在 [將 Secure Web Proxy 部署為 Agent Gateway](https://docs.cloud.google.com/secure-web-proxy/docs/deploy-swp-as-agent-gateway.md.txt) 中，設定底層 Proxy 資源。
- 在 [監控 Agent Gateway 流量](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/monitor-agent-gateway.md.txt) 中，查看跨執行階段的遙測資料。
