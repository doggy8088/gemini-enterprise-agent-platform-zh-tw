---
title: "Agent Registry"
original_title: "Agent Registry"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/agent-registry"
lastmod: "2026-11-20T00:25:38+00:00"
---

Agent Registry 是 Gemini Enterprise Agent Platform 中負責治理、探索與搜尋的核心樞紐，服務於您的 AI 生態系統。它提供統一的目錄，讓您能在整個組織內安全地儲存、探索與管理 Model Context Protocol（MCP）伺服器、工具、獨立技能（預覽版）與 AI 代理程式。

隨著 AI 工作負載規模擴大，將這些代理程式、MCP 伺服器、技能與端點集中到 Agent Registry，有助於解決 AI 部署常見的挑戰，例如工具存取分散、資料孤島與重複實作，同時維持安全性與存取控制。

## 進一步瞭解 Agent Registry

探索 Agent Registry 文件，瞭解如何整合與治理您的 AI 代理式元件。

### 探索與快速入門

- **[Agent Registry 總覽](https://docs.cloud.google.com/agent-registry/overview.md.txt)**：瞭解登錄服務的核心概念、架構與效益。
- **[設定 Agent Registry](https://docs.cloud.google.com/agent-registry/setup.md.txt)**：為您的專案啟用必要的 API 並設定 IAM 角色。

### 註冊您的代理式元件

- **[註冊代理程式](https://docs.cloud.google.com/agent-registry/register-agents.md.txt)**：從支援的執行環境自動註冊代理程式，或為自訂部署手動註冊。
- **[部署並註冊跨雲端代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/governance/agent-gateway-cross-cloud/deploy-agents)（有限預覽版）**：使用 [Agent Gateway for cross-cloud](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/governance/agent-gateway-cross-cloud/overview)，自動註冊在 Google Cloud 以外的 Kubernetes 叢集上執行的代理程式工作負載與 MCP 伺服器。
- **[註冊 MCP 伺服器](https://docs.cloud.google.com/agent-registry/register-mcp-servers.md.txt)**：讓遠端 MCP 伺服器與工具可供您的協調器探索使用。
- **[註冊端點](https://docs.cloud.google.com/agent-registry/register-endpoints.md.txt)**：定義目標目的地，集中治理您的代理程式可連線的外部 API 與服務。
- **[註冊技能](https://docs.cloud.google.com/agent-registry/register-skills.md.txt)（預覽版）**：集中治理、版本管理並分享組織內 AI 代理程式可執行的能力。

### 搜尋與驗證

- **[搜尋代理程式、工具與技能](https://docs.cloud.google.com/agent-registry/search-agents-and-tools.md.txt)**：執行關鍵字、前綴與語意搜尋，在整個組織中尋找特定能力。
- **[向工具與資源驗證身分](https://docs.cloud.google.com/agent-registry/authenticate-toolsets.md.txt)**：使用驗證管理工具與繫結，讓代理程式安全地向探索到的工具驗證身分。

### 組合與協調代理程式

- **[解析端點並建構協調器](https://docs.cloud.google.com/agent-registry/resolve-endpoints-and-build-orchestrators.md.txt)**：動態解析端點，並使用 Agent Development Kit（ADK）建構協調器代理程式。
- **[註冊自訂 ADK 代理程式](https://docs.cloud.google.com/agent-registry/register-custom-adk-agents.md.txt)**：在 Agent Registry 中公開並註冊自訂 ADK 代理程式。
- **[在 Agent Studio 中使用已註冊的 A2A 代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agent-studio/design-agents.md.txt)**：直接在 Agent Studio 中選取已註冊的 Agent2Agent（A2A）代理程式，設計多代理程式應用程式。

### 以 Terraform 宣告式治理登錄資源

- **[註冊跨專案與自訂代理程式](https://docs.cloud.google.com/agent-registry/manual-registration.md.txt#cross-project)**：在中央專案與工作負載專案之間佈建 `google_agent_registry_service` 資源。
- **[管理工具與驗證提供者繫結](https://docs.cloud.google.com/agent-registry/manage-bindings.md.txt#create)**：使用 `google_agent_registry_binding`，將來源代理程式連接到下游 MCP 伺服器、端點與驗證提供者。
- **[設定 IAM 輸出政策](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies.md.txt)**：使用 `google_iap_agent_registry_*` IAM 資源，將 `roles/iap.egressor` 存取權授予已註冊的代理程式、MCP 伺服器與端點。
