---
title: "身分委派架構"
original_title: "Identity Delegation Architecture"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/identity-delegation-architecture"
lastmod: "2026-12-04T00:47:42+00:00"
---

為了在人類使用者、自主工作負載與外部工具之間強制執行信任邊界，且不依賴服務帳戶模擬，Agent Identity 採用三重身分委派框架。此框架在您的環境中區分並協調三種不同的身分情境：

- **使用者身分：** 發起請求的最終使用者身分，透過標準 OAuth 2.0 或 OpenID Connect (OIDC)，以 Google Identity 或聯合的工作團隊身分識別提供者 (IdP) 進行驗證。
- **代理程式身分：** 已部署代理程式專屬、經密碼學證明的 [SPIFFE 身分](https://docs.cloud.google.com/iam/docs/agent-identity-overview#spiffe-identity) 與自動佈建的 X.509 憑證，代表代理程式以自身權限行事。
- **委派身分：** 當代理程式代表發起請求的人類使用者行事時，結合而成的權限情境，使用由 [Agent Identity auth manager](https://docs.cloud.google.com/iam/docs/auth-manager-overview.md.txt) 仲介、具範圍限制的三方 OAuth (3LO) 憑證。

下圖說明使用者身分、代理程式身分與委派身分如何跨越輸入、執行階段與輸出信任邊界互動：

![身分委派架構圖，對應使用者身分、代理程式身分與委派身分跨越輸入、執行階段與輸出信任邊界的關係。](https://docs.cloud.google.com/static/iam/img/agent-identity-delegation-arch.svg)

在此架構中，使用者身分在輸入階段建立呼叫端情境，代理程式身分在執行階段邊界內驗證工作負載，而當代理程式代表使用者存取下游服務時，委派身分則結合雙方的權限。

## 身分如何跨越信任邊界傳播

當請求跨越這些信任邊界時，平台會評估並傳播每一層身分：

1. **用戶端至代理程式的輸入邊界（使用者身分）：** 人類使用者以 OAuth 2.0 或 OIDC token 向用戶端應用程式驗證身分。當流量透過 Agent Gateway（處於 `CLIENT_TO_AGENT` 輸入模式）進入時，附加在 Agent Gateway 上的授權政策會驗證使用者身分，確認該使用者有權呼叫目標代理程式，並將已驗證的使用者情境轉送至執行階段。
2. **代理程式執行階段與憑證仲介（代理程式身分）：** 在隔離的執行階段環境內，代理程式以自身的 SPIFFE 代理程式身分運作，並持有每 24 小時自動輪替的 X.509 憑證。當代理程式需要下游工具的憑證時，會以其代理程式身分向 Agent Identity auth manager 驗證身分。
3. **自主輸出路徑（代理程式身分）：** 當代理程式以自身權限呼叫 Google Cloud API 或機器對機器端點時，會使用由相互 TLS (mTLS) 與 Demonstrating Proof of Possession (DPoP) 強制執行的憑證綁定 token、OIDC ID token，或來自 auth manager 的雙方 OAuth (2LO) 憑證進行驗證。IAM 允許與拒絕政策、Principal Access Boundary (PAB) 政策以及 Context-Aware Access 政策，都會嚴格以代理程式身分評估請求。代理程式以自身已驗證的主體（`principal://agents.global...`）身分行事，不會模擬任何使用者或服務帳戶。
4. **使用者委派輸出路徑（委派身分）：** 當代理程式代表人類使用者呼叫使用者範圍的 Model Context Protocol (MCP) 伺服器或第三方 API 時，auth manager 會仲介一個經同意的三方 OAuth 使用者 token，代表委派身分。輸出呼叫同時受代理程式的輸出政策、委派使用者的權限以及經同意的 OAuth 範圍所規範，稽核記錄則同時記錄代理程式身分與使用者身分。原始使用者憑證與重新整理 token 絕不會暴露給代理程式模型或應用程式碼，代理程式也絕不會承擔使用者的帳戶憑證。

## 身分層級比較

下表彙整三個身分層級如何規範存取與稽核能力：

| 身分層級 | 主體與憑證類型 | 信任邊界與政策執行 | 稽核記錄歸屬 |
|---|---|---|---|
| **使用者身分** | 發起請求的最終使用者（Google 帳戶或工作團隊身分主體），以 OAuth 2.0 或 OIDC token 驗證身分。 | **用戶端至代理程式（輸入）：** Agent Gateway 授權政策驗證使用者是否能呼叫代理程式並啟動工作階段。 | 將人類使用者身分記錄為呼叫代理程式端點的呼叫端。 |
| **代理程式身分** | 自主代理程式工作負載（代理程式身分主體），以 SPIFFE X.509 憑證（mTLS 與 DPoP）、OIDC ID token，或來自 auth manager 的雙方 OAuth 憑證或 API 金鑰驗證身分。 | **代理程式至任意位置（輸出）：** IAM 允許、拒絕、Principal Access Boundary 與 Context-Aware Access 政策，強制規範代理程式以自身權限能連向哪些 Google Cloud 資源、驗證提供者與外部端點。 | 將代理程式專屬的 SPIFFE 主體記錄為執行身分。 |
| **委派身分** | 代理程式身分代表經同意的人類使用者（Google 帳戶或工作團隊身分主體）行事，使用由 Agent Identity auth manager 仲介、具範圍限制的三方 OAuth 存取 token。 | **代理程式至任意位置（輸出）：** 強制執行最小權限交集——呼叫必須同時滿足代理程式的對外治理政策，以及委派使用者的權限與經同意的 OAuth 範圍。 | 記錄雙重歸屬，同時擷取代理程式的 SPIFFE 身分與委派的人類使用者。 |

## 何時使用各權限模型

請根據代理程式是執行自主系統工作，還是回應個別使用者的互動式請求，選擇權限模型：

- **代理程式自身權限：** 當代理程式在沒有作用中使用者工作階段的情況下獨立執行時，請使用此模型。常見工作負載包括排程背景維護、事件驅動資料擷取、主動式基礎架構監控、自動化工單分類，以及系統對系統同步。
- **使用者委派權限：** 當代理程式擔任互動式助理，執行個別使用者請求且範圍限於該使用者的工作時，請使用此模型。常見工作包括擷取個人電子郵件、搜尋私人文件、更新指派給使用者的 Jira 問題、建立日曆活動，以及查詢使用者存放區。

## 後續步驟

- 進一步瞭解 [Agent Identity 總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/agent-identity-overview.md.txt)。

- 進一步瞭解[在 Agent Runtime 中使用代理程式身分](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/agent-identity.md.txt)。

- 進一步瞭解 [Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/agent-gateway-overview.md.txt)。
