---
title: "存取控制"
original_title: "Access control"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/access-control"
lastmod: "2026-11-20T00:25:09+00:00"
---

如要使用 Gemini Enterprise Agent Platform 上的生成式 AI 功能，專案中的主體（例如使用者、群組與
[服務帳戶](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/access-control.md.txt#service-agents)）
必須獲授適當的 IAM 角色。您也可以建立自訂角色，將使用者自訂的權限組合授予
主體。本頁說明適用的 IAM 角色，以及每個作業所需的
特定權限，讓您據此建立自訂角色。

## 預先定義的角色

您可以將下列任一預先定義的角色授予專案中的使用者或群組，讓他們存取
Gemini Enterprise Agent Platform 上的生成式 AI 功能：

- [Agent Platform Administrator (`roles/aiplatform.admin`)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/access-control.md.txt#aiplatform.admin)
- [Agent Platform User (`roles/aiplatform.user`)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/access-control.md.txt#aiplatform.user)

如要進一步瞭解 Gemini Enterprise Agent Platform 的 IAM 角色，請參閱
[Gemini Enterprise Agent Platform 以 IAM 進行存取控制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/access-control.md.txt)。

## 權限

下表將生成式 AI 作業對應到該作業所需的權限。若您需要精細的存取控制，可以參考
這些對應關係來建立自訂角色。

| Operation | Permissions needed |
|---|---|
| Make prompt requests | - `aiplatform.endpoints.predict` |
| Save, view, update, and delete prompts in Vertex AI Studio | - `aiplatform.datasets.create` - `aiplatform.datasets.update` - `aiplatform.datasets.delete` - `aiplatform.datasets.list` - `aiplatform.datasets.get` |
| Model tuning | - `aiplatform.pipelineJobs.*` - `aiplatform.customJobs.*` - `aiplatform.datasets.export` - `aiplatform.datasets.get` - `aiplatform.models.upload` - `aiplatform.models.get` - `aiplatform.endpoints.create` - `aiplatform.endpoints.get` - `aiplatform.endpoints.deploy` - `aiplatform.metadataStores.get` - `storage.objects.create` - `storage.objects.update` - `storage.objects.get` - `storage.objects.list` |

如要進一步瞭解 Gemini Enterprise Agent Platform 的 IAM 權限，請參閱
[IAM 權限](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/iam-permissions.md.txt)。

## 後續步驟

Guide

### [Enable Data Access audit logs](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/enable-audit-logs.md.txt)


在 Agent Platform 中啟用資料存取稽核記錄，監控模型端點的使用情況。

Guide

### [Control access with IAM](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/access-control.md.txt)


瞭解如何使用 Identity and Access Management (IAM) 管理 Agent Platform 資源的存取。

Overview

### [Introduction to tuning](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start/get-started-with-gemini-3.md.txt)


瞭解如何透過提供包含一組特定下游任務範例的訓練資料集來微調模型。

Overview

### [Responsible AI](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/responsible-ai.md.txt)


瞭解生成式 AI 的部分限制，以及使用生成式 AI 的建議做法。
