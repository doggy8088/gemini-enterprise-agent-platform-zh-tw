---
title: "授予開放模型的存取權"
original_title: "Grant Access to Open Models"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/grant-access-open-models"
lastmod: "2026-11-20T00:25:38+00:00"
---

如要讓您能啟用開放模型並發出提示詞請求，Google Cloud
管理員必須[設定必要權限](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/grant-access-open-models.md.txt#set-permissions)，並[確認
機構政策允許使用必要的
API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/grant-access-open-models#set-organization-policy)。

## 設定使用開放模型所需的權限

使用開放模型需要以下角色與權限：

- 您必須擁有 Consumer Procurement Entitlement Manager
  Identity and Access Management (IAM) 角色。任何獲得此角色的人都可以
  在 Model Garden 中啟用開放模型。

- 您必須擁有 `aiplatform.endpoints.predict` 權限。此權限
  包含在 Agent Platform User IAM 角色中。如需更多
  資訊，請參閱 [Agent Platform User](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/access-control.md.txt#aiplatform.user)
  與[存取權控管](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/access-control.md.txt#permissions)。

### 主控台

1. 如要將 Consumer Procurement Entitlement Manager IAM
   角色授予使用者，請前往 **IAM** 頁面。

   [前往 IAM](https://console.cloud.google.com/projectselector/iam-admin/iam)
2. 在 **Principal** 欄中，找到您要為其
   啟用開放模型存取權的使用者[主體](https://docs.cloud.google.com/iam/docs/overview.md.txt#concepts_related_identity)，
   然後點選該列的
   **Edit principal**。

3. 在 **Edit access** 窗格中，點選
   **Add another role**。

4. 在 **Select a role** 中，選取 **Consumer Procurement Entitlement Manager**。

5. 在 **Edit access** 窗格中，點選
   **Add another role**。

6. 在 **Select a role** 中，選取 **Agent Platform User**。

7. 點選 **Save**。

### gcloud


1. 在 Google Cloud 主控台中啟用 Cloud Shell。

   [啟用 Cloud Shell](https://console.cloud.google.com/?cloudshell=true)
2. 授予在 Model Garden 中啟用開放模型所需的 Consumer Procurement Entitlement Manager 角色

   ```bash
   gcloud projects add-iam-policy-binding  PROJECT_ID \
   --member=PRINCIPAL --role=roles/consumerprocurement.entitlementManager
   ```
3. 授予 Agent Platform User 角色，該角色包含
   發出提示詞請求所需的 `aiplatform.endpoints.predict` 權限：

   ```bash
   gcloud projects add-iam-policy-binding  PROJECT_ID \
   --member=PRINCIPAL --role=roles/aiplatform.user
   ```

   將 `PRINCIPAL` 換成主體的
   識別碼。識別碼的格式為
   `user|group|serviceAccount:email` 或 `domain:domain`——
   例如 `user:cloudysanfrancisco@gmail.com`、
   `group:admins@example.com`、
   `serviceAccount:test123@example.domain.com` 或
   `domain:example.domain.com`。

   輸出是一份政策繫結清單，其中包含以下內容：

       -   members:
         -   user:PRINCIPAL
         role: roles/roles/consumerprocurement.entitlementManager

   如需更多資訊，請參閱
   [授予單一角色](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access.md.txt#grant-single-role)
   與
   [`gcloud projects add-iam-policy-binding`](https://docs.cloud.google.com/sdk/gcloud/reference/projects/add-iam-policy-binding)。

## 設定開放模型存取的機構政策

如要啟用開放模型，您的機構政策必須允許以下
API：Cloud Commerce Consumer Procurement API - `cloudcommerceconsumerprocurement.googleapis.com`

如果您的機構設定了機構政策來
[限制服務使用](https://docs.cloud.google.com/resource-manager/docs/organization-policy/restricting-resources)，
機構管理員必須透過
[設定機構政策](https://docs.cloud.google.com/resource-manager/docs/organization-policy/restricting-resources#setting_the_organization_policy)，
確認 `cloudcommerceconsumerprocurement.googleapis.com` 已獲允許。

此外，如果您有機構政策限制 Model Garden 中的模型使用，
該政策必須允許存取開放模型。如需更多
資訊，請參閱[控管模型
存取權](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/control-model-access)。

## 後續步驟

- 瞭解如何[呼叫開放模型的 MaaS API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/call-open-model-apis.md.txt)。
