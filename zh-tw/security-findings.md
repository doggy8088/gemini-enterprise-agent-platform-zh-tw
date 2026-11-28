---
title: "安全性發現項目"
original_title: "Security Findings"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/security-findings"
lastmod: "2026-11-20T00:25:30+00:00"
---

為了協助您維持強健的安全態勢並識別代理程式面臨的潛在威脅，Gemini Enterprise Agent Platform 與 Security Command Center 整合以進行威脅偵測，透過 Model Armor 為 AI 代理程式提供專門防護，並透過 Cloud Audit Logs 提供 Identity and Access Management 政策變更的稽核軌跡。本頁說明如何查看與您的代理程式相關的安全性與稽核發現項目。

## 在 Security Command Center 中查看威脅偵測結果

Security Command Center 是 Google Cloud 集中式的漏洞與威脅通報服務。Agent Platform 與 Security Command Center 整合，提供與您的代理程式相關的威脅偵測、政策違規與異常行為發現項目。

Security Command Center 採用多層式方法進行威脅偵測，結合以記錄為基礎、無代理程式與執行階段偵測器，監控您的雲端資源，並近乎即時地偵測潛在惡意活動。偵測到威脅時，Security Command Center 會產生一筆發現項目。您可以在 Google Cloud 主控台的 Security Command Center 儀表板中查看這些發現項目。

如需 Security Command Center 威脅偵測的更多資訊，請參閱 [Security Command Center 中的威脅偵測](https://docs.cloud.google.com/security-command-center/docs/overview-threats.md.txt)。

## 查看 Model Armor 記錄

Model Armor 是 Google Cloud 的一項服務，透過篩查 LLM 提示詞與回應來提升 AI 應用程式的安全性與安全性。它有助於防範惡意輸入、驗證內容安全性、保護機密資料，並協助您維持合規及執行 AI 安全與安全性政策。

當 Model Armor 在您代理程式的提示詞或回應中偵測到政策違規或惡意內容時，會記錄這些事件。您可以查看 Model Armor 記錄，瞭解代理程式的使用方式，並識別試圖濫用代理程式的行為。

如需 Model Armor 的更多資訊，請參閱 [Model Armor 總覽](https://docs.cloud.google.com/model-armor/overview.md.txt)。

## 稽核 Identity and Access Management 政策變更

您可以使用 Cloud Audit Logs 追蹤 Agent Platform 資源的 Identity and Access Management 政策變更。Identity and Access Management 政策變更（例如為使用者或服務帳戶授予或撤銷角色）都會記錄在稽核記錄中。這些記錄提供稽核軌跡，記載變更者、變更時間與變更內容。查看這些記錄有助於調查未經授權的存取，或確保符合組織的政策。

如需稽核 Identity and Access Management 變更的更多資訊，請參閱 [Identity and Access Management 稽核記錄](https://docs.cloud.google.com/iam/docs/audit-logging.md.txt)。
