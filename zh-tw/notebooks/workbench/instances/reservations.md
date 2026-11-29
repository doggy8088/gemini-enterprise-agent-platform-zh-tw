---
title: "在 Agent Platform Workbench 執行個體中使用預留項目"
original_title: "Use reservations with Agent Platform Workbench instances"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/reservations"
lastmod: "2026-11-20T00:25:16+00:00"
---

# 在 Agent Platform Workbench 執行個體中使用預留項目

本文件說明如何使用
[Compute Engine 預留項目](https://docs.cloud.google.com/compute/docs/instances/reservations-overview.md.txt)
以高度確保您的 Gemini Enterprise Agent Platform Workbench 執行個體有
足夠的虛擬機器 (VM) 資源可供執行。

預留項目是 Compute Engine 的功能。它們有助於確保
您在需要時，能取得資源來建立具備相同硬體
（記憶體和 vCPU）及選用資源（GPU 和本機 SSD 磁碟）的 VM。

建立預留項目時，Compute Engine 會驗證
指定區域中是否有可用的請求容量。如果有，
Compute Engine 會預留資源、建立預留項目，並發生下列情況：

- 預留的資源會立即供您使用，並
  持續可用，直到您刪除預留項目為止。

- 在刪除預留項目之前，您須按與執行中 VM 相同的隨選費率支付
  預留資源的費用，包括任何適用的折扣。使用預留項目期間，VM 不會因資源而產生重複
  費用，因為預留資源的費用已計入預留項目帳單。如需瞭解詳情，
  請參閱 [Compute Engine 區域資源的預留項目](https://docs.cloud.google.com/compute/docs/instances/reservations-overview)。

## 限制與需求

使用 Agent Platform Workbench 執行個體取用預留項目時，
Compute Engine 預留項目的所有限制皆適用。請參閱 [預留項目的運作方式](https://docs.cloud.google.com/compute/docs/instances/reservations-overview#how-reservations-work)。

此外，在 Agent Platform Workbench 執行個體使用預留項目時，
下列限制與需求亦適用：

- 您的預留項目必須是下列其中一種：

  - 與您的 Agent Platform Workbench 執行個體位於同一專案。
  - 與您的 Agent Platform Workbench 執行個體所在專案共用。
- 預留項目的 VM 屬性必須與您的
  Agent Platform Workbench 執行個體完全相符，才能取用預留項目。例如，
  如果預留項目指定 `e2-standard-8` 機器類型，
  則 Agent Platform Workbench 執行個體也必須使用 `e2-standard-8` 機器類型，才能取用該
  預留項目。請參閱
  [需求](https://docs.cloud.google.com/compute/docs/instances/reservations-overview.md.txt#requirements)。

## 事前準備

1. 檢閱預留項目的 [需求](https://docs.cloud.google.com/compute/docs/instances/reservations-overview.md.txt#requirements) 與 [限制](https://docs.cloud.google.com/compute/docs/instances/reservations-overview.md.txt#restrictions)。
2. 檢閱共用預留項目的 [配額需求](https://docs.cloud.google.com/compute/docs/instances/reservations-overview#requirements-shared-reservations) 與 [限制](https://docs.cloud.google.com/compute/docs/instances/reservations-overview.md.txt#restrictions-shared-reservations)。

<br />

### 必要角色


若要取得在 Agent Platform Workbench 執行個體使用預留項目所需的權限，

請要求管理員授予您專案上的下列 IAM 角色：

- [Compute Admin](https://docs.cloud.google.com/iam/docs/roles-permissions/compute.md.txt#compute.admin) (`roles/compute.admin`)
- [Notebooks Admin](https://docs.cloud.google.com/iam/docs/roles-permissions/notebooks.md.txt#notebooks.admin) (`roles/notebooks.admin`)


如需授予角色的更多資訊，請參閱 [管理專案、資料夾和機構的存取權](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access.md.txt)。


您也可能可以透過 [自訂角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles) 或其他 [預先定義的角色](https://docs.cloud.google.com/iam/docs/roles-overview#predefined) 取得所需權限。

## 建立預留項目

建立 Compute Engine 預留項目。預留項目可以是單一專案
預留項目或共用預留項目，也可以是隨選預留項目
或未來預留項目。如需瞭解詳情，請參閱
[選擇預留項目類型](https://docs.cloud.google.com/compute/docs/instances/choose-reservation-type.md.txt)。

> [!CAUTION]
> **注意：** 如果您想在預留項目結束後繼續使用 Agent Platform Workbench 執行個體，請使用隨選預留項目。請避免取用未來預留項目，因為當未來預留項目到達結束時間時，Compute Engine 會自動刪除執行個體的底層 VM，包括其資料磁碟。您的 Agent Platform Workbench 執行個體會停止運作，且不再產生任何費用。若要從 Agent Platform Workbench 執行個體清單中移除該執行個體，您必須刪除該執行個體。

## 使用預留項目建立新執行個體

若要建立取用預留項目的 Agent Platform Workbench 執行個體，
您可以使用 Google Cloud 主控台或 REST API。

### 主控台

若要建立取用預留項目的 Agent Platform Workbench 執行個體，
請執行下列步驟：

1. 在 Google Cloud 主控台中，前往 **執行個體** 頁面。

   [前往「執行個體」](https://console.cloud.google.com/agent-platform/workbench/instances?project)
2. 按一下 **建立新的**。

3. 在 **新增執行個體** 對話方塊中，按一下 **進階選項**。

4. 在 **建立執行個體** 對話方塊的 **機器類型** 部分，
   選取與預留項目相符的機器類型和 GPU 設定。

5. 在 **CPU 平台與 GPU** 下方，於 **預留項目** 選單中選取
   要取用的預留項目。

6. 按一下 **建立**。

   Agent Platform Workbench 會建立執行個體並自動啟動。
   當執行個體可供使用時，Agent Platform Workbench
   會啟用 **開啟 JupyterLab** 連結。


### REST


在使用下列任何請求資料之前，
請先完成以下替換：

- `PROJECT_ID`：您的專案 ID
- `LOCATION`：執行個體所在的區域
- `INSTANCE_NAME`：執行個體的名稱
- `MACHINE_TYPE`：執行個體的機器類型
- `RESERVATION_TYPE`：預留項目的類型；必須是 `RESERVATION_ANY` 或 `RESERVATION_SPECIFIC`
- `RESERVATION_NAME`：使用 `RESERVATION_SPECIFIC` 類型時，預留項目的名稱
  - 對於同一專案中的預留項目，您可以使用預留項目 ID。
  - 對於不同專案中的預留項目，您必須使用完整的預留項目路徑。例如：`projects/PROJECT_ID/reservations/RESERVATION_NAME`。


HTTP 方法與網址：

```
POST https://notebooks.googleapis.com/v2/projects/PROJECT_ID/locations/LOCATION/instances?instanceId=INSTANCE_NAME
```


請求 JSON 主體：

```
{
  "gce_setup": {
    "machine_type": "MACHINE_TYPE",
    "reservation_affinity": {
      "consume_reservation_type": "RESERVATION_TYPE",
      "key": "compute.googleapis.com/reservation-name",
      "values": ["RESERVATION_NAME"]
    }
  }
}
```

若要傳送請求，請選擇下列其中一個選項：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶登入 `gcloud` CLI，登入方式為執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) ，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)（會自動為您登入 `gcloud` CLI）。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，
然後執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://notebooks.googleapis.com/v2/projects/PROJECT_ID/locations/LOCATION/instances?instanceId=INSTANCE_NAME"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶登入 `gcloud` CLI，登入方式為執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，
然後執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://notebooks.googleapis.com/v2/projects/PROJECT_ID/locations/LOCATION/instances?instanceId=INSTANCE_NAME" | Select-Object -Expand Content
```
如果成功，回應主體會包含 [Operation](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/Shared.Types/ListOperationsResponse.md.txt#Operation) 的執行個體。

如需瞭解詳情，請參閱 [`projects.locations.instances.create` REST API 文件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances/create)。


<br />

## 停止使用預留項目

若要停止使用預留項目，您可以
[刪除預留項目](https://docs.cloud.google.com/compute/docs/instances/reservations-delete.md.txt)。

如果您想繼續將預留項目用於其他資源，但
不希望現有的 Agent Platform Workbench 執行個體使用該預留項目，
您必須刪除該執行個體。

## 計費

使用 Compute Engine 預留項目時，系統會向您收取
下列費用：

- Compute Engine 資源，包括任何適用的
  承諾使用折扣 (CUD)，按 Compute Engine 定價計費。這些
  費用的 SKU 上標有 `goog-vertex-ai-product: workbench-instances` 標籤。
  請參閱 [Compute Engine 定價](https://cloud.google.com/compute/all-pricing)。

- Agent Platform Workbench 管理費用，另計於您的
  基礎架構用量之外。請參閱
  [Agent Platform Workbench 定價](https://cloud.google.com/gemini-enterprise-agent-platform/generative-ai/pricing#notebooks)。

## 疑難排解

如要瞭解診斷及解決與在 Agent Platform Workbench 執行個體使用
預留項目相關錯誤的方法，請參閱 [疑難排解 Agent Platform Workbench 執行個體](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/troubleshooting-workbench#reservations-instances)。

## 後續步驟

- 如要進一步瞭解 Compute Engine 預留項目，請參閱 [Compute Engine 區域資源的預留項目](https://docs.cloud.google.com/compute/docs/instances/reservations-overview)。
