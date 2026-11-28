---
title: "查看安全性發現"
original_title: "View Security Findings"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/view-security-findings"
lastmod: "2026-11-20T00:25:38+00:00"
---

使用 Gemini Enterprise Agent Platform 中的 **Security** 分頁標籤，監控您已部署的 AI 代理程式、協助評估其安全性狀態，並查看相關的安全性發現。

## 事前準備

如要使用 **Security** 分頁標籤，請確認您具備所需權限，且必要的 Security Command Center 功能已完成設定。

### 所需的角色


如要取得查看 **Security** 分頁標籤與發現所需的權限，

請管理員在您的機構或專案上授予您
下列 IAM 角色：

- [Security Center Admin Viewer](https://docs.cloud.google.com/iam/docs/roles-permissions/securitycenter.md.txt#securitycenter.adminViewer)（`roles/securitycenter.adminViewer`）
- [Logs Viewer](https://docs.cloud.google.com/iam/docs/roles-permissions/logging.md.txt#logging.viewer)（`roles/logging.viewer`）
- [Observability View Accessor](https://docs.cloud.google.com/iam/docs/roles-permissions/observability.md.txt#observability.viewAccessor)（`roles/observability.viewAccessor`）
- [Logs View Accessor](https://docs.cloud.google.com/iam/docs/roles-permissions/logging.md.txt#logging.viewAccessor)（`roles/logging.viewAccessor`）


如需進一步瞭解如何授予角色，請參閱[管理專案、資料夾和機構的存取權](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access.md.txt)。


這個預先定義的角色包含
`serviceusage.services.get`
權限，
這是查看 **Security** 分頁標籤與發現
所必需的。


您也可以透過[自訂角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles.md.txt)或其他[預先定義的角色](https://docs.cloud.google.com/iam/docs/roles-overview.md.txt#predefined)取得此權限。

或者，為了遵循最小權限原則，您可以建立一個只授予必要權限的自訂 IAM 角色。如需進一步資訊，請參閱[自訂角色](https://docs.cloud.google.com/security-command-center/docs/configure-ai-protection#custom-roles)。

### 設定 Security Command Center 功能

為了讓 **Security** 分頁標籤填入資訊，您必須將機構或專案接入 Security Command Center Premium 或 Enterprise，才能充分運用 AI Protection、Agent Platform Vulnerability Assessment 與攻擊路徑模擬等功能。如需進一步資訊，請參閱[啟用 Security Command Center 總覽](https://docs.cloud.google.com/security-command-center/docs/activate-scc-overview)。

請啟用並設定下列 Security Command Center 功能：

- **AI Protection**：在 Security Command Center 設定中啟用 AI Protection 服務。如需進一步資訊，請參閱[設定 AI Protection](https://docs.cloud.google.com/security-command-center/docs/configure-ai-protection.md.txt#enable-ai-protection)。
- **Agent Platform Vulnerability Assessment**：在 Security Command Center Premium 或 Enterprise 設定中啟用此服務，以識別專屬於 AI 代理程式的弱點。
- **Compliance monitoring**：確認您的機構或專案已啟用合規監控。對於具備 Security Command Center Premium 或 Enterprise 的機構與專案，合規監控預設為啟用，但在某些環境中可能已被明確停用。如需進一步資訊，請參閱[啟用 Compliance Manager](https://docs.cloud.google.com/security-command-center/docs/compliance-manager-enable.md.txt)。
- **Sensitive data discovery**：為 AI 資源啟用探索功能，以識別用於訓練或微調的資料集是否含有敏感資料。如需進一步資訊，請參閱[啟用探索](https://docs.cloud.google.com/security-command-center/docs/activate-sensitive-data-discovery)。
- **Model Armor**：在您的 Agent Gateway 執行個體上啟用 Model Armor，並至少設定一個範本。由於 Model Armor 小工具使用可觀測性區間來匯總資料，請確認您的代理程式執行階段已啟用 Cloud Trace。如果未偵測到相關的遙測資料，資訊主頁會將相關小工具隱藏在橫幅之後。如需進一步資訊，請參閱[設定 Model Armor](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/configure-model-armor#configure-model-armor-gateway)。
- **AI Discovery**：確認 AI Discovery 已設定完成，以填入 AI 資產清單資料，包括代理程式、模型與端點。如需進一步資訊，請參閱[設定 AI Discovery 服務](https://docs.cloud.google.com/security-command-center/docs/configure-ai-protection#config-ai-discovery)。
- **Attack path simulations**：如果您使用 Security Command Center Premium 或 Enterprise，攻擊路徑模擬預設為啟用，可協助您識別風險最高的發現。

## 存取 Security 分頁標籤

如要存取 **Security** 分頁標籤，請按照下列步驟操作：

1. 在 Google Cloud 控制台中，前往 **Agent Platform** 頁面。

   [前往 Security](https://console.cloud.google.com/agent-platform/security)
2. 選取您的專案。
3. 在導覽選單中，按一下 **Security**。

## 監控與管理 AI 安全性風險

使用 **Security** 分頁標籤執行關鍵安全性工作，並協助維護安全的 AI 環境。

### 分類與修復正式環境機群的風險

運用下列功能分類您的正式環境機群：

- **Monitor security health**：查看匯總的風險指標、合規狀態與作用中的威脅數量，以評估整體安全性狀態。
- **Investigate issues**：按一下任一指標，即可在 Security Command Center 中查看篩選後的發現清單，以便進一步調查。
- **Remediate findings**：對於受影響的 Google Cloud 資源是透過 Terraform 管理的受支援發現，使用 **Remediate with Gemini** 協助修復問題。對於其他發現，則使用引導式修復程式碼片段。

### 查看安全性狀態的摘要資訊

監控從 Security Command Center 匯總而來的專案範圍風險，以識別並處理弱點：

- **Prioritize risks**：使用 **AI risks by severity** 小工具，識別弱點、錯誤設定與[有毒組合](https://docs.cloud.google.com/security-command-center/docs/toxic-combinations-overview)。例如，此小工具可協助您識別下列情況：

  - 擁有高權限且資料已公開的代理程式
  - 代理程式執行階段的弱點發現（例如 Cloud Run 弱點）（Preview）
- **Monitor active threats**：使用 **AI threats** 小工具，查看針對 Agent Platform 控制平面與 Cloud Run 等代理程式執行階段的威脅偵測結果（Preview）。

- **Right-size agent access**：使用 **Agents with excessive permissions** 小工具，識別擁有過於寬泛角色的代理程式。

### 監控內容安全性與違規情形

如要瞭解如何透過 Model Armor 整合，追蹤已部署代理程式處理惡意輸入與敏感資料的方式，請參閱[監控內容安全性](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/monitor-content-security)。

### 接入並啟用進階安全性

如果您使用的是 Security Command Center Standard 層級，只需按一下即可開始 Security Command Center Premium 試用，取得更深入的可見度與攻擊路徑模擬功能。

### 評估個別資源的風險

針對機群中的特定元件執行精細的風險評估：

1. 在 Google Cloud 控制台中，前往代理程式、代理程式閘道或 Model Context Protocol（MCP）伺服器的詳細資料頁面。
2. 如要查看已篩選至該特定資源的風險、違規情形與探索圖表，請選取 **Security** 分頁標籤。

## Security 分頁標籤小工具

為了協助您管理 AI 安全性狀態，**Security** 分頁標籤包含下列小工具。

- **Top security findings**：查看整個 AI 環境中作用中安全性發現的匯總明細。此小工具會依發現類型，將您已部署代理程式的發現分類，協助您識別系統性風險。
- **AI risks by severity**：識別並排定最關鍵弱點、錯誤設定與[有毒組合](https://docs.cloud.google.com/security-command-center/docs/toxic-combinations-overview)的優先順序，例如權限過高且暴露於公開網際網路的代理程式。如要讓代理程式納入有毒組合的計算，您必須將其加入[高價值資源集](https://docs.cloud.google.com/security-command-center/docs/attack-exposure-learn.md.txt#high-value-resource-sets)，將其指定為高價值資源。此小工具會依嚴重程度與攻擊暴露分數為風險排名。系統會提供可行的指引，協助您安全地修補代理程式環境。代理程式執行階段（例如 Cloud Run）的弱點發現目前為（Preview）。
- **AI threats**：監控您的代理程式環境是否有作用中的即時安全性入侵。此小工具會醒目顯示針對 Gemini Enterprise Agent Platform 控制平面與 Cloud Run 等執行階段的重大與高嚴重程度威脅（Preview）。此小工具會追蹤惡意活動，例如異常的 IAM 授權、加密貨幣挖礦惡意軟體，或試圖橫向移動的遭入侵代理程式，讓您可以據此調查並回應。
- **Agents with excessive permissions**：識別被授予過於寬泛或不必要存取權的代理程式，以維持嚴格的最小權限安全性狀態。此小工具會列出特定的代理程式身分，並提供其未使用權限的詳細深入分析，讓您可以在不破壞功能的前提下調整其角色。
- **Compliance**：協助驗證您的 AI 部署是否符合業界安全標準。此小工具適用於具備 Security Command Center Premium 或 Enterprise 的專案層級，會依據預先定義的安全架構（包括擴充的 AI Essentials）監控您的環境，並提供目前合規狀態的高階檢視，協助您維持稽核就緒狀態與安全性衛生。
- **Content violations**：監控與管理整個 AI 環境中與內容相關的安全性問題。此小工具會匯總內容違規的發現，讓您能瞭解在機構或專案中偵測到的政策違規數量與類型。

  為了協助您識別惡意活動中潛在的激增或模式，此小工具包含 **Violations over time**（Preview），以歷史檢視呈現內容違規的趨勢。

## 後續步驟

Guide

### [使用 IAM 代理程式身分](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/agent-identity.md.txt)


瞭解如何使用 Identity Access Management（IAM）代理程式身分，透過 Agent Platform 提供安全性與存取管理功能。

Codelab

### [Codelab：保護跨雲端代理式 AI 應用程式](https://codelabs.developers.google.com/next26/aiinfra-learning-pod/screen1-securing-cross-cloud-agentic)


瞭解如何在 Securing Cross-Cloud Agentic AI Applications 程式碼實驗室中，保護您的代理式應用程式。

Overview

### [Agent Gateway 總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/agent-gateway-overview.md.txt)


取得 Agent Gateway 的總覽。

Overview

### [Policies 總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/overview.md.txt)


取得 Google Agent Platform 中 policies 的總覽。

Overview

### [Google Agent Platform 總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/overview.md.txt)


取得 Google Agent Platform 的總覽。
