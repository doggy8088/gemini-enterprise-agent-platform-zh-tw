---
title: "共同責任"
original_title: "Shared Responsibility"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/shared-responsibility"
lastmod: "2026-11-20T00:25:30+00:00"
---

安全性是共同責任。Gemini Enterprise Agent Platform 會保護您用來建置、訓練及部署自有模型的可擴充基礎架構，並提供工具與安全性控制項，協助您保護資料、程式碼與模型。

Google 在提供 Gemini Enterprise Agent Platform 時的安全性與合規責任包括以下項目：

- **保護基礎架構**：Google 負責為其服務提供安全的基礎架構，包括資料中心的實體安全、網路安全與應用程式安全。這包括符合適用的業界標準與法規。

- **保護平台**：Google 負責保護其平台，包括管理存取控制、監控安全性事件，以及回應安全性事件。Google 也會提供工具，讓客戶管理自己的安全性設定與組態。

- **維持合規**：Google 會維持符合相關的資料保護法律與法規。

  - 進一步瞭解 [Google Cloud 合規](https://cloud.google.com/compliance)。

客戶的安全性責任包括以下項目：

- **使用最新版的 Gemini Enterprise Agent Platform 容器與 VM 映像檔**：Gemini Enterprise Agent Platform 提供預先建置的容器與 VM 映像檔，以簡化其服務的使用。Google 負責在發現弱點時建立這些映像檔的新版本。您有責任確保已正確設定服務以使用最新版本，或手動升級至最新版本。

  - 進一步瞭解 [Gemini Enterprise Agent Platform 框架支援政策](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/framework-support-policy.md.txt)。
- **管理存取控制**：您有責任管理自己資料與服務的存取控制，包括管理使用者存取、驗證與授權控制項，以及保護自己的應用程式與資料。

  - 進一步瞭解 [使用 IAM 進行 Gemini Enterprise Agent Platform 存取控制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/access-control.md.txt)。
- **保護應用程式**：您有責任保護在 Gemini Enterprise Agent Platform 上執行的自有應用程式，包括實作安全的編碼實務，並定期測試弱點。

  - 進一步瞭解 [客戶自行管理的加密金鑰](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/cmek.md.txt)。

  - 進一步瞭解 [網路](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/vpc-peering.md.txt) 與 [VPC Service Controls](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/vpc-service-controls.md.txt)。

- **監控安全性事件**：您有責任監控自己的應用程式是否發生安全性事件，並視需要向 Google 通報事件。

  - 進一步瞭解 [Cloud Monitoring](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/monitoring-metrics.md.txt) 與 [稽核記錄](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/audit-logging.md.txt)。
- **遵守適用於您使用案例的法律與法規**：對於您的業務安全性與法規要求，以及這些要求如何適用於您對 Gemini Enterprise Agent Platform 的使用，您才是專家。

## 後續步驟

- 進一步瞭解 [Google Cloud 的共同責任](https://docs.cloud.google.com/architecture/framework/security/shared-responsibility-shared-fate.md.txt)。
