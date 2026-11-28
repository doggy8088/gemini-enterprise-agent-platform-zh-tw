---
title: "政策總覽"
original_title: "Overview UAP"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/overview-uap"
lastmod: "2026-11-20T00:25:30+00:00"
---

您可以定義、套用及管理治理代理程式互動的政策。

透過 **Policies** 頁面，您可以進行下列事項：

- [使用 Identity and Access Management (IAM) 政策治理代理程式通訊](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/iam-overview-uap.md.txt)。

- [使用語意治理政策，治理代理程式與 MCP 伺服器及其他工具之間的流量](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/semantic-governance-overview.md.txt)。

## 使用 IAM 政策治理代理程式通訊

您可以建立 IAM 統一存取政策（Unified Access Policies，UAP），供 Agent Gateway 用來更安全地治理您的代理程式與目標資源之間的代理程式通訊，目標資源包括其他代理程式、MCP 伺服器與端點。Agent Gateway 使用 Identity-Aware Proxy (IAP) 強制執行這些政策。

如需 Agent Gateway 的 IAM 政策詳細資訊，請參閱 [IAM UAP 總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/iam-overview-uap)。如需建立 IAM UAP，請參閱[建立 IAM UAP](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap.md.txt)。

## 使用語意治理政策

語意治理政策提供以自然語言為基礎的安全與合規層，協助確保 AI 代理程式的工具呼叫同時符合使用者意圖與組織的業務限制。IAM 等安全機制是靜態的，而語意治理政策則透過讓管理員使用自然語言限制（NLC）定義安全與業務規則，來處理大型語言模型（LLM）的非確定性本質。

如需進一步了解語意治理政策，請參閱[語意治理政策總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/semantic-governance-overview.md.txt)。如需設定語意治理政策，請參閱[設定語意治理政策](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-semantic-governance.md.txt)。

## 後續步驟

Codelab

### [Codelab：保護跨雲端代理式 AI 應用程式](https://codelabs.developers.google.com/next26/aiinfra-learning-pod/screen1-securing-cross-cloud-agentic)


了解如何在 Securing Cross-Cloud Agentic AI Applications codelab 中保護您的代理式應用程式。

總覽

### [Agent Gateway 總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/agent-gateway-overview.md.txt)


取得 Agent Gateway 的總覽。

指南

### [安全控制項](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/security-controls.md.txt)


了解 Google Agent Platform 的安全控制項。
