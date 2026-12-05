---
title: "Agent Identity 總覽"
original_title: "Agent Identity Overview"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/agent-identity-overview"
lastmod: "2026-12-04T00:47:31+00:00"
---

Agent Identity 為每個代理程式提供以 [SPIFFE 標準](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/agent-identity-overview.md.txt#spiffe-identity)為基礎、經過強力證明（attested）的加密身分。透過 Agent Identity，您的代理程式可以安全地向 MCP 伺服器、雲端資源、端點及其他代理程式驗證身分，無論是代表自身行事，或是代表終端使用者行事。Agent Identity 使用[代理程式自身的憑證](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/agent-identity-overview.md.txt#agent-credentials)與 [Agent Identity 驗證管理工具](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/agent-identity-overview.md.txt#agent-auth-manager)。您可以使用驗證管理工具建立並管理*驗證提供者*（auth providers），也就是用來取得、管理與保護 API 金鑰、OAuth 用戶端 ID、OAuth 用戶端密鑰，以及委派的終端使用者 OAuth token 的特定設定。

Agent Identity 與 [Agent Registry](https://docs.cloud.google.com/agent-registry/overview.md.txt) 及 [Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/agent-gateway-overview.md.txt) 協同運作，協助保護並治理 AI 代理程式。Agent Identity 負責佈建加密身分並管理憑證，Agent Registry 負責編目您環境中的工具與目的地，Agent Gateway 則在代理程式呼叫這些目的地時強制執行存取政策並檢查網路流量。

下列服務支援 Agent Identity：

- [Gemini Enterprise Agent Platform Runtime](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/agent-identity.md.txt)（*Agent Runtime*）
- [Gemini Enterprise](https://docs.cloud.google.com/gemini/enterprise/docs.md.txt)
- [Cloud Run](https://docs.cloud.google.com/run/docs/ai/agent-platform-features.md.txt)
- [Google Kubernetes Engine](https://docs.cloud.google.com/kubernetes-engine/security/about-agent-identity.md.txt)

## Agent Identity 與服務帳戶的差異

與[服務帳戶](https://docs.cloud.google.com/iam/docs/service-account-overview.md.txt)不同，代理程式身分預設不會由多個工作負載共用、無法被模擬（impersonated），也不允許開發人員產生長效的服務帳戶金鑰。為 Google Cloud 產生的存取 token 會以加密方式繫結至代理程式獨一無二的 X.509 憑證，防止 token 遭竊。

傳統服務帳戶負責驗證確定性的後端工作負載，而 AI 代理程式的行為則像*數位工作者*，會動態推理、呼叫外部工具，並自主行事或代表使用者行事。Agent Identity 不依賴共用憑證或服務帳戶模擬，而是為每個代理程式指派專屬主體，透過 [Agent Identity 驗證管理工具](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/agent-identity-overview.md.txt#agent-auth-manager)仲介使用者委派的 OAuth token，並在稽核記錄中同時記錄代理程式與委派的使用者。如需詳細比較，請參閱[比較 Agent Identity 與服務帳戶](https://docs.cloud.google.com/iam/docs/compare-agent-identity-service-accounts.md.txt)。

## 驗證模型

為了向各種工具與服務驗證身分，Agent Identity 支援多種驗證模型。代理程式使用的模型取決於目標資源提供的驗證方式，以及代理程式是依自身權限行事，還是代表終端使用者行事。

| 權限 | 驗證方式 | 目標資源 | 使用情境與解決方案 |
|---|---|---|---|
| **使用者委派權限** | OAuth 2.0（三方） | 外部工具與服務 | 當代理程式代表特定使用者行事時（例如存取使用者的 Jira 任務或 GitHub 存放區）。您在 Agent Identity 驗證管理工具中設定三方 OAuth 驗證提供者，以管理使用者同意與 token。詳情請參閱[使用驗證管理工具透過三方 OAuth 驗證](https://docs.cloud.google.com/iam/docs/auth-with-3lo-v2.md.txt)。 |
| **代理程式自身權限** | 雲端身分（Agent Identity） | Google Cloud 服務 | 當託管於 Google Cloud 的代理程式需要以自身身分存取其他 Google Cloud 服務時。詳情請參閱[使用代理程式自身身分向 Google Cloud 驗證](https://docs.cloud.google.com/iam/docs/auth-agent-own-identity.md.txt)。 |
| **代理程式自身權限** | 雲端身分（OIDC ID token） | 外部工具與服務 | 當託管於 Google Cloud 的代理程式需要以自身身分與 OpenID Connect（OIDC）身分聯盟，向外部後端、自訂 API 或第三方雲端平台驗證身分時。詳情請參閱[使用代理程式自身身分向外部服務驗證](https://docs.cloud.google.com/iam/docs/auth-agent-own-identity-external.md.txt)。 |
| **代理程式自身權限** | OAuth 2.0（雙方） | 外部工具與服務 | 建議用於與支援 OAuth 的外部服務進行機器對機器驗證。您在 Agent Identity 驗證管理工具中設定雙方 OAuth 驗證提供者，以處理用戶端憑證與存取 token。詳情請參閱[使用驗證管理工具透過雙方 OAuth 驗證](https://docs.cloud.google.com/iam/docs/auth-with-2lo-v2.md.txt)。 |
| **代理程式自身權限** | API 金鑰 | 外部工具與服務 | 適用於需要加密金鑰或密碼進行驗證的外部服務。您在 Agent Identity 驗證管理工具中設定 API 金鑰驗證提供者，協助安全地儲存與管理金鑰。詳情請參閱[使用驗證管理工具透過 API 金鑰驗證](https://docs.cloud.google.com/iam/docs/auth-with-api-key-v2.md.txt)。 |
| **代理程式自身權限** | HTTP 基本驗證 | 外部工具與服務 | 使用明文密碼。此方法**不建議使用**。您可以比照 API 金鑰的方式儲存密碼。詳情請參閱[使用驗證管理工具透過 API 金鑰驗證](https://docs.cloud.google.com/iam/docs/auth-with-api-key-v2.md.txt)。 |

## 身分委派架構

為了在人類使用者、自主工作負載與外部工具之間強制執行信任邊界，而不依賴服務帳戶模擬，Agent Identity 採用三重身分委派架構。此架構在您的環境中區分並協調三種不同的身分情境：

- **使用者身分：** 發起操作的終端使用者身分，透過標準 OAuth 2.0 或 OpenID Connect（OIDC），以 Google Identity 或聯盟的工作團隊身分提供者（IdP）驗證。
- **代理程式身分：** 已部署代理程式獨一無二、經加密證明的 [SPIFFE 身分](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/agent-identity-overview.md.txt#spiffe-identity)與自動佈建的 X.509 憑證，代表代理程式依自身權限行事。
- **委派身分：** 當代理程式使用由 [Agent Identity 驗證管理工具](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/agent-identity-overview.md.txt#agent-auth-manager)仲介、具範圍限制的三方 OAuth（3LO）憑證，代表發起操作的人類使用者行事時的合併權限情境。

下圖說明使用者身分、代理程式身分與委派身分如何跨越輸入（ingress）、執行階段與輸出（egress）信任邊界互動：

![身分委派架構圖，呈現使用者身分、代理程式身分與委派身分跨越輸入、執行階段與輸出信任邊界的對應關係。](https://docs.cloud.google.com/static/iam/img/agent-identity-delegation-arch.svg)

如需瞭解平台如何跨越信任邊界評估與傳播每一層身分，請參閱[身分委派架構](https://docs.cloud.google.com/iam/docs/identity-delegation-architecture)。

## 核心元件

Agent Identity 包含數個關鍵元件，共同協助提供安全的驗證與授權。

### 以 SPIFFE 為基礎的身分

每個代理程式都會獲派一個獨一無二的身分字串，即 SPIFFE ID，其基礎為 [SPIFFE 標準](https://spiffe.io/)。此身分經過強力證明、與代理程式的生命週期綁定，並直接對應到代理程式託管所在的資源 URI。

身分格式如下：
> `spiffe://TRUST_DOMAIN/resources/SERVICE/RESOURCE_PATH`

例如：

- `spiffe://agents.global.org-123456789012.system.id.goog/resources/aiplatform/projects/9876543210/locations/us-central1/reasoningEngines/my-test-agent`

當代理程式身分用於 IAM 允許政策時，主體（principal）識別碼格式如下：
> `principal://TRUST_DOMAIN/resources/SERVICE/RESOURCE_PATH`

範例：

- **Vertex AI Agent Engine（組織）：** `principal://agents.global.org-123456789012.system.id.goog/resources/aiplatform/projects/9876543210/locations/us-central1/reasoningEngines/my-test-agent`
- **Vertex AI Agent Engine（無組織的專案）：** `principal://agents.global.proj-9876543210.system.id.goog/resources/aiplatform/projects/9876543210/locations/us-central1/reasoningEngines/my-test-agent`
- **Gemini Enterprise：** `principal://agents.global.org-123456789012.system.id.goog/resources/discoveryengine/projects/9876543210/locations/global/collections/default_collection/engines/my-test-agent`

這些識別碼使用下列元素：

- `TRUST_DOMAIN`：您資源階層的信任網域：
  - 組織內的專案：`agents.global.org-ORGANIZATION_ID.system.id.goog`
  - 無組織的專案：`agents.global.proj-PROJECT_NUMBER.system.id.goog`
- `SERVICE`：Google Cloud 服務的簡稱（例如 `aiplatform` 或 `discoveryengine`）。
- `RESOURCE_PATH`：託管代理程式之資源的完整路徑。

由於代理程式本身即是主體，您可以直接將權限授予此識別碼，以控制代理程式可存取的資源。

#### 身分與權限生命週期

您必須自行管理代理程式身分的 IAM 繫結。刪除代理程式並不會移除參照其主體的 IAM 繫結。這些繫結會以未啟用授權的形式留在您的政策中，您必須在代理程式除役時手動移除。

代理程式的身分源自託管它的資源 ID，例如 `reasoningEngines` 資源 ID。如果您刪除代理程式並部署替代品，即使顯示名稱、程式碼與設定完全相同，新代理程式也會取得新的資源 ID，進而產生新的主體識別碼。參照先前身分的既有 IAM 繫結不會套用到新主體。您必須將必要角色授予新主體。

### 代理程式憑證

代理程式憑證提供代理程式身分的加密證明。系統支援 X.509 憑證、Google Cloud 存取 token 與 OIDC ID token。X.509 憑證會自動佈建並在代理程式上管理，以支援更強的驗證。

這些 X.509 憑證向上鏈結至 Google 管理的根憑證授權單位（CA）。您可以在下列端點查看公開的預設 CA 憑證：

- **所有區域**：`https://www.gstatic.com/gcp_default_ca_certs/default_ca_certs.pem`（[所有區域的預設 CA 憑證](https://www.gstatic.com/gcp_default_ca_certs/default_ca_certs.pem)）
- **個別區域**：`https://www.gstatic.com/gcp_default_ca_certs/REGION/public_cert.pem`，適用於[支援的區域](https://docs.cloud.google.com/iam/docs/agent-identity-locations.md.txt)（例如 [`us-east1` 的預設 CA 憑證](https://www.gstatic.com/gcp_default_ca_certs/us-east1/public_cert.pem)）

預設情況下，代理程式身分在直接與 Google Cloud API 通訊時，會使用帶有 X.509 憑證的雙向 TLS（mTLS）。當代理程式跨越 Agent Gateway 互動時，也會使用持有證明示範（Demonstrating Proof of Possession，DPoP），建立雙重繫結的憑證，實現端對端安全。這種雙重繫結意味著代理程式使用 mTLS 進行對閘道的第一方存取，並使用 DPoP 進行閘道之外的互動。

### Agent Identity 驗證管理工具

Agent Identity 驗證管理工具是集中式的憑證保管庫與驗證仲介，簡化代理程式的對外工具驗證。它讓代理程式能使用 API 金鑰或 OAuth 用戶端 ID 與密鑰驗證身分，或透過 OAuth 委派、使用終端使用者存取 token 代表使用者行事。在驗證管理工具中，您可以設定驗證提供者，定義特定第三方應用程式的驗證類型與憑證。

Agent Identity 驗證管理工具的存取由 IAM 治理，代理程式使用自身的 Agent SPIFFE ID 向驗證管理工具驗證身分。所有終端使用者存取事件也可歸因於代理程式的 SPIFFE ID，便於治理。

Agent Identity 驗證管理工具可自動化 OAuth 憑證取得流程，例如開啟對話框讓使用者登入並同意。它也提供終端使用者存取的可見性，並允許撤銷存取權，確保對使用者委派權限有更好的治理。

詳情請參閱 [Agent Identity 驗證管理工具總覽](https://docs.cloud.google.com/iam/docs/auth-manager-overview)。

### 安全性與治理

Agent Identity 與 Google 的政策系統全面整合，例如 IAM、主體存取邊界（Principal Access Boundary，PAB）與 VPC Service Controls，可強化安全性與治理。它也整合稽核記錄，確保問責性，並在代理程式以自身身分行事及代表終端使用者行事時，都提供清晰的稽核記錄。

- **情境感知存取（Context-Aware Access）：** 預設情況下，一項 Google 管理的情境感知存取政策會透過強制執行 mTLS 與 DPoP token 繫結，協助保護[代理程式憑證](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/agent-identity-overview.md.txt#agent-credentials)。這種做法確保與憑證繫結的 token 無法在其受信任的執行環境之外被重播使用。
- **IAM 整合：** 支援標準 IAM 允許政策與拒絕政策。
- **主體存取邊界（PAB）：** 主體存取邊界政策會限制代理程式可存取的資源，無論代理程式擁有其他任何權限。套用至代理程式身分的主體存取邊界政策，會在對外（egress）呼叫時一併評估。受主體存取邊界政策約束的代理程式身分，只能存取這些政策中指定的資源，將代理程式嚴格隔離在其指定的邊界內。
- **VPC Service Controls：** 支援周邊防護與主體使用：
  - **周邊防護：** 您可以將 Agent Identity API（`agentidentity.googleapis.com`）與 Agent Identity Credentials API（`agentidentitycredentials.googleapis.com`）加入服務周邊，協助控制對這些 API 的存取。若要在服務周邊內使用這些 API，用戶端必須透過受限 VIP（`restricted.googleapis.com`）路由請求。
  - **輸入與輸出規則：** 支援在[輸入與輸出規則](https://docs.cloud.google.com/vpc-service-controls/docs/ingress-egress-rules.md.txt)中將代理程式身分作為主體使用，以允許存取受服務周邊保護的資源。

## Agent Identity 的運作方式

Agent Identity 透過旨在強化安全性的工作流程，驗證並授權代理程式的操作：

1. **身分指派**：當您部署代理程式時，Google Cloud 會為其指派獨一無二的 SPIFFE 身分與 X.509 憑證。每張 X.509 憑證的有效期為 24 小時，Google Cloud 會自動保持其為最新狀態，以維持安全性。
2. **憑證取得**：代理程式取得憑證的方法取決於其試圖存取的對象。以下為部分範例：
   - **存取 Google Cloud 服務**：代理程式請求一個繫結的存取 token。此 token 以加密方式繫結至代理程式獨一無二的 X.509 憑證，協助防止 token 遭竊。詳情請參閱[安全性與治理](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/agent-identity-overview.md.txt#security-governance)。
   - **存取外部工具**：若要以自身身分直接向外部服務驗證，代理程式會請求 OIDC ID token。若要從驗證提供者擷取儲存的憑證（例如 API 金鑰或 OAuth token），代理程式會使用 Agent Identity 驗證管理工具，該工具同時支援**使用者委派權限**與**代理程式自身權限**。

## Agent Identity 的效益

相較於標準服務帳戶，Agent Identity 提升了安全性。

- **強力隔離：** 與服務帳戶不同，代理程式身分預設不會由多個工作負載共用、無法被模擬，也不允許開發人員產生長效的服務帳戶金鑰。
- **憑證安全：** 預設的[情境感知存取政策](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/agent-identity-overview.md.txt#security-governance)讓繫結的 token 無法被重播使用，協助防範 token 遭竊與帳戶遭接管。
- **最小權限作法：** 提供每個代理程式專屬的身分，而非共用服務帳戶，消除權限過大的代理程式。
- **減少摩擦：** 自動化複雜的 OAuth 流程並管理 API 金鑰，讓工具整合更簡單。
- **提升可觀測性：** 提供清晰的稽核記錄。當代理程式代表使用者行事時，記錄會同時顯示代理程式與使用者的身分。

## 限制

- **Cloud Storage 舊版 bucket 角色：** 您無法將舊版 bucket 角色（例如 `storage.legacyBucketReader`）授予代理程式身分。

## 適用於跨雲端 Kubernetes 工作負載的 Agent Identity

對於在 Google Kubernetes Engine（GKE）以外的 Kubernetes 叢集上執行的代理程式，例如 Amazon Elastic Kubernetes Service（Amazon EKS）、Azure Kubernetes Service（AKS）或 Red Hat OpenShift，您可以使用 [Agent Gateway for cross-cloud](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/governance/agent-gateway-cross-cloud/overview)（有限預覽版）搭配 Workload Identity Federation。您的 Pod 會投射 Kubernetes Service Account（KSA）OpenID Connect（OIDC）token，並透過 Workload Identity Federation 將其交換為 Google Cloud Agent Identity token。設定說明請參閱[為 Agent Gateway for cross-cloud 設定 Workload Identity Federation](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/governance/agent-gateway-cross-cloud/setup#configure-identity-federation)與[附加投射的 KSA OIDC token](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/governance/agent-gateway-cross-cloud/deploy-agents#attach-projected-tokens)。

## 後續步驟

- 瞭解如何[比較 Agent Identity 與服務帳戶](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/compare-agent-identity-service-accounts.md.txt)。

- 進一步瞭解[身分委派架構](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/identity-delegation-architecture.md.txt)。

- 進一步瞭解[搭配 Agent Runtime 使用代理程式身分](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/agent-identity.md.txt)。

- 進一步瞭解[管理代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/manage-deployed-agents.md.txt)。
