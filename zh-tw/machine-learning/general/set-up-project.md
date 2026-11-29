---
title: "設定專案"
original_title: "Set Up Project"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/set-up-project"
lastmod: "2026-11-20T00:25:16+00:00"
---

本頁提供範例，說明如何為使用 Gemini Enterprise Agent Platform 的團隊設定專案。本頁假設您
已熟悉 Identity and Access Management（IAM）的概念，例如政策、
角色、權限與主體，相關說明請見
[使用 IAM 進行 Agent Platform 存取控制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/access-control.md.txt)
與[存取管理相關概念](https://docs.cloud.google.com/iam/docs/overview#concepts_related_to_access_management)。

這些範例供一般情況參考。請考量團隊的
具體需求，並據此調整專案的設定方式。

## 總覽

Agent Platform 使用 IAM 管理資源的存取權限。規劃資源的存取控制時，請考量
以下事項：

- 您可以在專案層級或資源層級管理存取權限。
  專案層級的存取權限適用於該專案中的所有資源。
  特定資源的存取權限只適用於該資源。

- 您可以將 IAM 角色指派給主體來授予存取權限。
  系統提供預先定義的角色，讓存取權限的設定更容易，
  但建議使用自訂角色，因為自訂角色由您自行建立，可以
  將其存取權限限制在真正需要的權限範圍內。

如要進一步瞭解存取控制，請參閱[使用 IAM 進行 Agent Platform 存取控制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/access-control)。

## 單一專案，資料與 Agent Platform 資源共用存取權限

在這個範例中，團隊共用一個專案，其中包含他們的資料
與 Agent Platform 資源。

如果團隊的資料、容器與其他
Agent Platform 資源可以在專案的所有使用者之間共用，您可以採用這種方式設定專案。

您專案的 IAM 允許政策可能類似
以下內容：

```json
{
  "version": 1,
  "etag": "BwWKmjvelug=",
  "bindings": [
    {
      "role": "roles/aiplatform.user",
      "members": [
        "user:USER1_EMAIL_ADDRESS",
        "user:USER2_EMAIL_ADDRESS"
      ]
    },
    {
      "role": "roles/storage.admin",
      "members": [
        "user:USER1_EMAIL_ADDRESS",
        "user:USER2_EMAIL_ADDRESS"
      ]
    },
    {
      "role": "roles/aiplatform.serviceAgent",
      "members": [
        "user:service-PROJECT_NUMBER@gcp-sa-aiplatform-cc.iam.gserviceaccount.com"
      ]
    }
  ]
}
```

> [!NOTE]
> **Note:** 專案編號是您專案的唯一識別碼。請參閱[尋找專案名稱、編號與
> ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects#identifying_projects)。

以這種方式設定專案，能讓團隊更容易協作
訓練模型、對程式碼除錯、部署模型，以及觀察端點。
所有使用者看到的都是相同的資源，也能用相同的資料進行訓練。
Agent Platform 資源在單一專案內運作，因此您
不需要授予專案外部資源的存取權限。配額
由整個團隊共用。

如要為團隊的專案設定存取控制，
請參閱[管理專案、資料夾與機構的存取權限](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access)。

## 將資料與 Agent Platform 資源分開

在這個範例中，團隊的資料位於與
Agent Platform 資源不同的專案中。

在下列情況下，您可能會採用這種方式設定專案：

- 團隊的資料太難移至與您的
  Agent Platform 資源相同的專案。

- 團隊的資料需要對可存取者進行特定管控。

在這些情況下，建議您為資料建立一個專案，並為
Agent Platform 資源建立另一個專案。團隊的開發人員
共用包含 Agent Platform 資源的專案。
他們使用 Agent Platform 資源來存取與處理
儲存在另一個專案中的資料。資料管理員透過服務代理程式或
自訂服務帳戶，授予 Agent Platform 資源存取權限。

例如，您可以透過類似以下內容的允許政策，授予預設的 Agent Platform 服務代理程式
存取 Cloud Storage 值區的權限：

```json
{
  "version": 1,
  "etag": "BwWKmjvelug=",
  "bindings": [
    {
      "role": "roles/storage.objectViewer",
      "members": [
        "user:service-PROJECT_NUMBER@gcp-sa-aiplatform-cc.iam.gserviceaccount.com",
        "user:service-PROJECT_NUMBER@gcp-sa-aiplatform.iam.gserviceaccount.com"
      ]
    }
  ]
}
```

建立 Agent Platform 資源時，請盡可能指定一個服務帳戶作為資源身分，並使用該服務帳戶
管理存取控制。這樣更容易授予特定資源
存取資料的權限，也更容易長期管理權限。

例如，您可以透過類似以下內容的政策，授予服務帳戶
存取 BigQuery 的權限：

```json
{
  "version": 1,
  "etag": "BwWKmjvelug=",
  "bindings": [
    {
      "role": "roles/bigquery.user",
      "members": [
        "user:SERVICE_ACCOUNT_NAME@PROJECT_NUMBER.iam.gserviceaccount.com"
      ]
    }
  ]
}
```

如要為服務帳戶設定存取控制，請參閱
[管理服務帳戶的存取權限](https://docs.cloud.google.com/iam/docs/manage-access-service-accounts.md.txt)。

在包含 Agent Platform 資源的專案中，管理員
可以將指定服務帳戶的 Service Account User 角色
（`roles/iam.serviceAccountUser`）授予使用者，讓使用者能存取資料。

## 在額外的獨立專案中隔離較不受信任的程式碼


模型、預測容器與訓練容器都是程式碼。將
較不受信任的程式碼與敏感模型和資料隔離開來非常重要。請將端點與訓練階段部署
在各自專屬的專案中，使用權限非常有限的專用服務帳戶，
並使用 VPC Service Controls 將它們隔離，降低授予這類
容器與模型的存取權限所造成的影響。

## 後續步驟

- 如要進一步瞭解如何使用自訂服務帳戶控制特定資源的存取權限，請參閱[使用自訂服務帳戶](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/custom-service-account.md.txt)。
