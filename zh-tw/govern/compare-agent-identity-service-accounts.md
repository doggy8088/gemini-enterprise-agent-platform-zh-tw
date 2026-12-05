---
title: "比較 Agent Identity 與服務帳戶"
original_title: "Compare Agent Identity and service accounts"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/compare-agent-identity-service-accounts"
lastmod: "2026-12-04T00:47:13+00:00"
---

傳統雲端工作負載通常依賴[服務帳戶](https://docs.cloud.google.com/iam/docs/service-account-overview.md.txt)來驗證確定性應用程式、批次工作與後端服務的身分。生成式 AI 代理程式帶來了截然不同的安全性與治理需求，因為它們的行為更像*數位工作者*，而非靜態工作負載。

代理程式可以規劃、動態推理、執行多步驟工作流程，並依自身權限或代表人類使用者呼叫外部工具。若為代理程式重複使用共用、長效的服務帳戶憑證，會提高憑證外洩、工作負載權限過大與稽核軌跡不明確的風險。

[Agent Identity](https://docs.cloud.google.com/iam/docs/agent-identity-overview.md.txt) 為每個代理程式佈建專屬、與生命週期綁定的加密身分。下表比較標準服務帳戶與代理程式身分：

| 特性 | 服務帳戶 | 代理程式身分（Agent Identity） |
|---|---|---|
| 身分模型 | 共用的工作負載身分，經常在多個執行個體或微服務之間重複使用。 | 為每個已部署的代理程式佈建的獨一無二、經加密證明的 [SPIFFE ID](https://docs.cloud.google.com/iam/docs/agent-identity-overview.md.txt#spiffe-identity)。 |
| 工作負載角色 | 為確定性後端服務、背景批次處理與伺服器對伺服器 API 而設計。 | 為執行推理、多輪對話與外部工具執行的自主代理程式而設計。 |
| 憑證安全 | 依賴 bearer token 或可下載、長效的服務帳戶金鑰，可能遭攔截或外洩。 | 使用短效、與憑證繫結的 token，針對 Google Cloud API 受情境感知存取政策保護，針對外部服務則使用 OpenID Connect（OIDC）ID token，防止 token 在受信任的執行環境之外被重播使用。 |
| 人類使用者委派 | 經常依賴[服務帳戶模擬](https://docs.cloud.google.com/iam/docs/service-account-impersonation.md.txt)，授予廣泛權限，且可能在稽核軌跡中遮蔽發起操作的使用者。 | 透過 [Agent Identity 驗證管理工具](https://docs.cloud.google.com/iam/docs/auth-manager-overview.md.txt)仲介的三方 OAuth（3LO），使用明確的使用者委派權限。避免模擬，並保留使用者的身分。 |
| 工具憑證仲介 | 應用程式直接在應用程式程式碼、環境變數或機密保管庫中管理 API 金鑰、用戶端密鑰與第三方 token。 | Agent Identity 驗證管理工具負責儲存並仲介 API 金鑰與 OAuth token，[Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/agent-gateway-overview.md.txt) 則強制執行對外存取政策，讓原始密鑰與重新整理 token 不進入模型執行環境。 |
| 可稽核性與治理 | 稽核記錄以服務帳戶作為主體，需要人工比對才能判斷是哪位使用者或哪個請求發起了操作。 | 稽核記錄針對自主操作記錄代理程式獨一無二的 SPIFFE 身分，針對委派操作則擷取雙重歸因，同時記錄代理程式身分與委派的使用者。 |
| 存取邊界 | 將 Identity and Access Management（IAM）角色授予共用服務帳戶，涵蓋所有附加或模擬該帳戶的工作負載。 | 透過將 IAM 角色授予每個特定的代理程式身分來強制執行最小權限，並與主體存取邊界（PAB）政策及 [Agent Registry](https://docs.cloud.google.com/agent-registry/overview.md.txt) 整合。 |

## 後續步驟

- 進一步瞭解 [Agent Identity 總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/agent-identity-overview.md.txt)。

- 進一步瞭解[身分委派架構](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/identity-delegation-architecture.md.txt)。

- 進一步瞭解[服務帳戶](https://docs.cloud.google.com/iam/docs/service-account-overview.md.txt)。

- 進一步瞭解 [Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/agent-gateway-overview.md.txt)。
