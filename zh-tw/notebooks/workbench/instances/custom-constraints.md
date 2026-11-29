---
title: "自訂限制條件"
original_title: "Custom constraints"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/custom-constraints"
lastmod: "2026-11-20T00:25:38+00:00"
---

<br />


本頁說明如何使用 Organization Policy Service 自訂限制條件，限制
對下列 Google Cloud 資源的特定作業：

- `notebooks.googleapis.com/Instance`

如要進一步瞭解 Organization Policy，請參閱
[Custom organization policies](https://docs.cloud.google.com/organization-policy/overview.md.txt#custom-organization-policies).

## 關於組織政策與限制條件

Google Cloud Organization Policy Service 讓您能集中、以程式化方式
控管組織的資源。身為
[組織政策管理員](https://docs.cloud.google.com/iam/docs/roles-permissions/orgpolicy.md.txt#orgpolicy.policyAdmin)，您可以定義組織
政策，這是一組稱為 *限制條件* 的限制，適用於
Google Cloud 資源以及這些資源在
[Google Cloud 資源階層](https://docs.cloud.google.com/resource-manager/docs/cloud-platform-resource-hierarchy.md.txt)中的子資源。您可以在組織、資料夾或專案層級強制執行組織
政策。

Organization Policy 為各種 Google Cloud 服務提供內建的[受管理限制條件](https://docs.cloud.google.com/organization-policy/reference/org-policy-constraints.md.txt)
。然而，如果您想要對組織政策中受限制的特定欄位進行更細緻、
可自訂的控管，您也可以建立 *自訂限制條件*，並在組織政策中使用這些
自訂限制條件。

### 政策繼承

依預設，組織政策會由您強制執行政策的資源的
子資源繼承。例如，如果您在某個資料夾上強制執行政策，
Google Cloud 會對該資料夾中的所有專案強制執行該政策。如要進一步瞭解這項行為以及如何變更，請參閱
[Hierarchy evaluation rules](https://docs.cloud.google.com/organization-policy/hierarchy-evaluation.md.txt#disallow_inheritance).

### 優點


您可以使用自訂組織政策，允許或拒絕 Gemini Enterprise Agent Platform Workbench 執行個體的特定
設定。例如，您可以要求所有新執行個體都啟用 Shielded VM 功能、限制可使用的機器類型，或要求執行個體沒有外部 IP
位址。如果建立或更新 Agent Platform Workbench 執行個體的要求不符合組織政策所設定的自訂限制條件，該要求會失敗，並向呼叫端傳回錯誤。

## 限制


如同所有組織政策限制條件，政策變更不會追溯套用至現有資源。

- 新政策不會影響現有 Agent Platform Workbench 執行個體的設定。
- 即使現有執行個體的設定含有不合規的值，仍維持有效，除非該執行個體已更新。

## 事前準備

1. 確保您知道自己的[組織 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-organization.md.txt#retrieving_your_organization_id)。

### 必要角色


如要取得
管理自訂組織政策所需的權限，

請要求管理員在組織資源上授予您
[Organization Policy Administrator](https://docs.cloud.google.com/iam/docs/roles-permissions/orgpolicy.md.txt#orgpolicy.policyAdmin) (`roles/orgpolicy.policyAdmin`) IAM 角色。


如要進一步瞭解如何授予角色，請參閱 [Manage access to projects, folders, and organizations](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access.md.txt)。


您也可能可以透過 [自訂
角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles)或其他 [預先定義的
角色](https://docs.cloud.google.com/iam/docs/roles-overview#predefined)取得必要的權限。

## Gemini Enterprise Agent Platform Workbench 支援的資源


下表列出您可以在自訂限制條件中參照的
`notebooks.googleapis.com/Instance` 資源欄位。

> [!NOTE]
> **注意：** `resource.gceSetup.systemMetadata` 欄位是 `map<string, string>`，僅公開一組精選的 Workbench 系統中繼資料鍵允許清單。您需逐一參照每個鍵，例如 `resource.gceSetup.systemMetadata["idle-timeout-seconds"]`。只有這些系統中繼資料鍵可以受自訂限制條件管控；原始 `resource.gceSetup.metadata` 欄位不適用於自訂限制條件。如需支援的 Workbench 系統中繼資料鍵清單，請參閱 [管理中繼資料](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/manage-metadata.md.txt#keys)。

| Resource | Field |
|---|---|
| `notebooks.googleapis.com/Instance` | `resource.disableProxyAccess` |
| `notebooks.googleapis.com/Instance` | `resource.enableDeletionProtection` |
| `notebooks.googleapis.com/Instance` | `resource.enableManagedEuc` |
| `notebooks.googleapis.com/Instance` | `resource.enableThirdPartyIdentity` |
| `notebooks.googleapis.com/Instance` | `resource.gceSetup.acceleratorConfigs.coreCount` |
| `notebooks.googleapis.com/Instance` | `resource.gceSetup.acceleratorConfigs.type` |
| `notebooks.googleapis.com/Instance` | `resource.gceSetup.bootDisk.diskEncryption` |
| `notebooks.googleapis.com/Instance` | `resource.gceSetup.bootDisk.diskSizeGb` |
| `notebooks.googleapis.com/Instance` | `resource.gceSetup.bootDisk.kmsKey` |
| `notebooks.googleapis.com/Instance` | `resource.gceSetup.confidentialInstanceConfig.confidentialInstanceType` |
| `notebooks.googleapis.com/Instance` | `resource.gceSetup.containerImage.repository` |
| `notebooks.googleapis.com/Instance` | `resource.gceSetup.containerImage.tag` |
| `notebooks.googleapis.com/Instance` | `resource.gceSetup.dataDisks.diskEncryption` |
| `notebooks.googleapis.com/Instance` | `resource.gceSetup.dataDisks.diskSizeGb` |
| `notebooks.googleapis.com/Instance` | `resource.gceSetup.dataDisks.kmsKey` |
| `notebooks.googleapis.com/Instance` | `resource.gceSetup.disablePublicIp` |
| `notebooks.googleapis.com/Instance` | `resource.gceSetup.enableIpForwarding` |
| `notebooks.googleapis.com/Instance` | `resource.gceSetup.gpuDriverConfig.customGpuDriverPath` |
| `notebooks.googleapis.com/Instance` | `resource.gceSetup.gpuDriverConfig.enableGpuDriver` |
| `notebooks.googleapis.com/Instance` | `resource.gceSetup.machineType` |
| `notebooks.googleapis.com/Instance` | `resource.gceSetup.minCpuPlatform` |
| `notebooks.googleapis.com/Instance` | `resource.gceSetup.networkInterfaces.accessConfigs.externalIp` |
| `notebooks.googleapis.com/Instance` | `resource.gceSetup.networkInterfaces.network` |
| `notebooks.googleapis.com/Instance` | `resource.gceSetup.networkInterfaces.nicType` |
| `notebooks.googleapis.com/Instance` | `resource.gceSetup.networkInterfaces.subnet` |
| `notebooks.googleapis.com/Instance` | `resource.gceSetup.reservationAffinity.consumeReservationType` |
| `notebooks.googleapis.com/Instance` | `resource.gceSetup.reservationAffinity.key` |
| `notebooks.googleapis.com/Instance` | `resource.gceSetup.reservationAffinity.values` |
| `notebooks.googleapis.com/Instance` | `resource.gceSetup.serviceAccounts.email` |
| `notebooks.googleapis.com/Instance` | `resource.gceSetup.shieldedInstanceConfig.enableIntegrityMonitoring` |
| `notebooks.googleapis.com/Instance` | `resource.gceSetup.shieldedInstanceConfig.enableSecureBoot` |
| `notebooks.googleapis.com/Instance` | `resource.gceSetup.shieldedInstanceConfig.enableVtpm` |
| `notebooks.googleapis.com/Instance` | `resource.gceSetup.systemMetadata` |

<br />

## 設定自訂限制條件

自訂限制條件在 YAML 檔案中定義，內容包括您要強制執行組織政策的服務所支援的資源、方法、
條件與動作。自訂限制條件的條件使用
[Common Expression Language (CEL)](https://github.com/google/cel-spec/blob/master/doc/intro.md) 定義。如要進一步瞭解如何使用 CEL 在自訂限制條件中建構
條件，請參閱 [Creating and managing custom constraints](https://docs.cloud.google.com/organization-policy/create-custom-constraints.md.txt#common_expression_language) 的 CEL 一節。

### Console


如要建立自訂限制條件，請執行下列步驟：

1. 在 Google Cloud 主控台中，前往 **Organization policies** 頁面。

   [Go to Organization policies](https://console.cloud.google.com/iam-admin/orgpolicies)
2. 從專案挑選器中，選取您要設定組織政策的專案。
3. 點按 **Custom constraint**。
4. 在 **Display name** 方塊中，輸入限制條件的易讀名稱。這個名稱會用於錯誤訊息中，也可用於識別與偵錯。請勿在顯示名稱中使用個人識別資訊 (PII) 或敏感資料，因為這個名稱可能會出現在錯誤訊息中。這個欄位最多可包含 200 個字元。
5. 在 **Constraint ID** 方塊中，輸入您要為新自訂限制條件使用的 ID。自訂限制條件只能包含字母（包括大小寫）或數字，例如 `custom.restrictWorkbenchMachineType`。這個欄位最多可包含 70 個字元，不含前置字串 (`custom.`)，例如 `organizations/123456789/customConstraints/custom`。請勿在限制條件 ID 中包含 PII 或敏感資料，因為它可能會出現在錯誤訊息中。
6. 在 **Description** 方塊中，輸入限制條件的易讀說明。當政策遭到違反時，這個說明會用作錯誤訊息。請包含政策違反發生的原因以及如何解決政策違反的詳細資訊。請勿在說明中包含 PII 或敏感資料，因為它可能會出現在錯誤訊息中。這個欄位最多可包含 2000 個字元。
7. 在 **Resource type** 方塊中，選取包含您要限制的物件與欄位的 Google Cloud REST 資源名稱——例如 `container.googleapis.com/Cluster`。大多數資源類型最多支援 20 個自訂限制條件。如果您嘗試建立更多自訂限制條件，作業將失敗。
8. 在 **Enforcement method** 下，選取要對 REST `CREATE` 方法強制執行限制條件，或同時對 `CREATE` 與 `UPDATE` 方法強制執行。如果您以 `UPDATE` 方法對違反限制條件的資源強制執行限制條件，對該資源的變更將被組織政策封鎖，除非該變更能解決違反情事。
9. 如要查看每個服務支援的方法，請在 [Services that support custom constraints](https://docs.cloud.google.com/organization-policy/reference/custom-constraint-supported-services.md.txt) 中找到該服務。
10. 如要定義條件，請點按 **Edit condition**。
    1. 在 **Add condition** 面板中，建立一個參照受支援服務資源的 CEL 條件，例如 `resource.autopilot.enabled == false`。這個欄位最多可包含 1,500 個字元。如需 CEL 使用方式的詳細資訊，請參閱 [Common Expression Language](https://docs.cloud.google.com/resource-manager/docs/organization-policy/creating-managing-custom-constraints#common_expression_language)。如要進一步瞭解您可以在自訂限制條件中使用的服務資源，請參閱 [Custom constraint supported services](https://docs.cloud.google.com/resource-manager/docs/organization-policy/custom-constraint-supported-services)。
    2. 點按 **Save**。
11. 在 **Action** 下，選取條件符合時要允許還是拒絕所評估的方法。
12. 拒絕動作表示，如果條件評估為 true，建立或更新資源的作業將被封鎖。
13. 允許動作表示，只有在條件評估為 true 時，才允許建立或更新資源的作業。除了條件中明確列出的情況外，其他所有情況都會被封鎖。
14. 點按 **Create constraint**。
15. 當您在每個欄位中都輸入了值之後，這個自訂限制條件的等價 YAML 設定會出現在右側。

### gcloud

1. 如要建立自訂限制條件，請使用下列格式建立 YAML 檔案：

```yaml
name: organizations/ORGANIZATION_ID/customConstraints/CONSTRAINT_NAME
resourceTypes: RESOURCE_NAME
methodTypes:
  - CREATE
  - UPDATE 
condition: "CONDITION"
actionType: ACTION
displayName: DISPLAY_NAME
description: DESCRIPTION
```
2. 將下列項目替換：
   - `ORGANIZATION_ID`：您的組織 ID，例如 `123456789`。
   - `CONSTRAINT_NAME`：您要為新自訂限制條件使用的名稱。自訂限制條件只能包含字母（包括大小寫）或數字，例如 `custom.restrictWorkbenchMachineType`。這個欄位最多可包含 70 個字元，不含前置字串 (`custom.`)——例如 `organizations/123456789/customConstraints/custom`。請勿在限制條件 ID 中包含 PII 或敏感資料，因為它可能會出現在錯誤訊息中。
   - `RESOURCE_NAME`：包含您要限制的物件與欄位的 Google Cloud 資源完整名稱。例如 `notebooks.googleapis.com/Instance`。大多數資源類型最多支援 20 個自訂限制條件。如果您嘗試建立更多自訂限制條件，作業將失敗。
   - `methodTypes`：限制條件強制執行的 REST 方法。可以是 `CREATE`，或同時是 `CREATE` 與 `UPDATE`。如果您以 `UPDATE` 方法對違反限制條件的資源強制執行限制條件，對該資源的變更將被組織政策封鎖，除非該變更能解決違反情事。
   - 如要查看支援的方法，請在 [Services that support custom constraints](https://docs.cloud.google.com/organization-policy/reference/custom-constraint-supported-services.md.txt) 中找到該服務。
   - `CONDITION`：針對受支援服務資源的表示法撰寫的 [CEL 條件](https://docs.cloud.google.com/resource-manager/docs/organization-policy/creating-managing-custom-constraints#common_expression_language)。這個欄位最多可包含 1,500 個字元。例如 `"resource.gceSetup.machineType.startsWith('n1-standard-')"`。
   - 如要進一步瞭解可用於撰寫條件的資源，請參閱 [Supported resources](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/custom-constraints.md.txt#supported_resources)。
   - `ACTION`：`condition` 符合時要採取的動作。可能的值為 `ALLOW` 與 `DENY`。
   - 允許動作表示，如果條件評估為 true，允許建立或更新資源的作業。這也表示，除了條件中明確列出的情況外，其他所有情況都會被封鎖。
   - 拒絕動作表示，如果條件評估為 true，建立或更新資源的作業將被封鎖。
   - `DISPLAY_NAME`：限制條件的易讀名稱。這個名稱會用於錯誤訊息中，也可用於識別與偵錯。請勿在顯示名稱中包含 PII 或敏感資料，因為它可能會出現在錯誤訊息中。這個欄位最多可包含 200 個字元。
   - `DESCRIPTION`：限制條件的易讀說明，在政策遭到違反時顯示為錯誤訊息。這個欄位最多可包含 2000 個字元。
3. 建立新自訂限制條件的 YAML 檔案後，您必須進行設定，讓它可以在組織的組織政策中使用。如要設定自訂限制條件，請使用 [`gcloud org-policies set-custom-constraint`](https://docs.cloud.google.com/sdk/gcloud/reference/org-policies/set-custom-constraint) 指令：

```bash
gcloud org-policies set-custom-constraint CONSTRAINT_PATH
```
4. 將 `CONSTRAINT_PATH` 替換為您的自訂限制條件檔案的完整路徑。例如 `/home/user/customconstraint.yaml`。
5. 這項作業完成後，您的自訂限制條件就會出現在 Google Cloud 組織政策清單中，成為可用的組織政策。
6. 如要驗證自訂限制條件是否存在，請使用 [`gcloud org-policies list-custom-constraints`](https://docs.cloud.google.com/sdk/gcloud/reference/org-policies/list-custom-constraints) 指令：

```bash
gcloud org-policies list-custom-constraints --organization=ORGANIZATION_ID
```
7. 將 `ORGANIZATION_ID` 替換為您的組織資源 ID。
8. 如要進一步瞭解，請參閱 [Viewing organization policies](https://docs.cloud.google.com/resource-manager/docs/organization-policy/creating-managing-policies#viewing_organization_policies)。

## 強制執行自訂組織政策

您可以建立參照限制條件的組織政策，然後將該組織政策套用至 Google Cloud 資源，藉此強制執行限制條件。

### Console

1. 在 Google Cloud 主控台中，前往 **Organization policies** 頁面。

   [Go to Organization policies](https://console.cloud.google.com/iam-admin/orgpolicies)
2. 從專案挑選器中，選取您要設定組織政策的專案。
3. 從 **Organization policies** 頁面的清單中，選取您的限制條件，查看該限制條件的 **Policy details** 頁面。
4. 如要為這個資源設定組織政策，請點按 **Manage policy**。
5. 在 **Edit policy** 頁面上，選取 **Override parent's policy**。
6. 點按 **Add a rule**。
7. 在 **Enforcement** 一節中，選取是否強制執行這個組織政策。
8. 選用：如要讓組織政策以標籤為條件，請點按 **Add condition**。請注意，如果您為組織政策新增條件式規則，您必須至少新增一條無條件規則，否則政策無法儲存。如要進一步瞭解，請參閱 [Scope organization policies with tags](https://docs.cloud.google.com/organization-policy/scope-policies.md.txt)。
9. 點按 **Test changes**，模擬組織政策的效果。如要進一步瞭解，請參閱 [Test organization policy changes with Policy Simulator](https://docs.cloud.google.com/policy-intelligence/docs/test-organization-policies.md.txt)。
10. 如要以試運行模式強制執行組織政策，請點按 **Set dry run policy**。如要進一步瞭解，請參閱 [Test organization policies](https://docs.cloud.google.com/organization-policy/test-policies.md.txt)。
11. 確認試運行模式的組織政策如預期運作後，點按 **Set policy** 設定正式政策。

### gcloud

1. 如要建立具有布林規則的組織政策，請建立參照該限制條件的政策 YAML 檔案：

```yaml
name: projects/PROJECT_ID/policies/CONSTRAINT_NAME
spec:
  rules:
  - enforce: true

dryRunSpec:
  rules:
  - enforce: true
```
2. 將下列項目替換：
   - `PROJECT_ID`：您要強制執行限制條件的專案。
   - `CONSTRAINT_NAME`：您為自訂限制條件定義的名稱。例如 `custom.restrictWorkbenchMachineType`。
3. 如要以[試運行模式](https://docs.cloud.google.com/organization-policy/test-policies.md.txt)強制執行組織政策，請使用 `dryRunSpec` 旗標執行下列指令：

```bash
gcloud org-policies set-policy POLICY_PATH --update-mask=dryRunSpec
```
4. 將 `POLICY_PATH` 替換為您的組織政策 YAML 檔案的完整路徑。政策最多需要 15 分鐘才會生效。
5. 確認試運行模式的組織政策如預期運作後，使用 `org-policies set-policy` 指令與 `spec` 旗標設定正式政策：

```bash
gcloud org-policies set-policy POLICY_PATH --update-mask=spec
```
6. 將 `POLICY_PATH` 替換為您的組織政策 YAML 檔案的完整路徑。政策最多需要 15 分鐘才會生效。

## 測試自訂組織政策


下列範例建立一個自訂限制條件與政策，要求在特定專案中的所有新 Agent Platform Workbench 執行個體使用 `n1-standard` 系列的機器類型。

開始之前，您必須知道下列資訊：

- 您的組織 ID
- 專案 ID

### 建立限制條件

1. 將下列檔案儲存為 `constraint-restrict-machine-type.yaml`：

   ```yaml
   name: organizations/ORGANIZATION_ID/customConstraints/custom.restrictWorkbenchMachineType
   resourceTypes:
   - notebooks.googleapis.com/Instance
   methodTypes:
   - CREATE
   - UPDATE
   condition: "resource.gceSetup.machineType.startsWith('n1-standard-')"
   actionType: ALLOW
   displayName: Restrict Workbench instance machine types
   description: Workbench instances must use an n1-standard machine type.
   ```

   這會定義一項限制條件：每個新建或更新的執行個體都必須使用 `n1-standard` 系列的機器類型，否則操作會遭到拒絕。
2. 套用限制條件：

   ```bash
   gcloud org-policies set-custom-constraint ~/constraint-restrict-machine-type.yaml
   ```
3. 驗證限制條件是否存在：

   ```bash
   gcloud org-policies list-custom-constraints --organization=ORGANIZATION_ID
   ```

   輸出與下列內容相似：

       CUSTOM_CONSTRAINT                       ACTION_TYPE  METHOD_TYPES   RESOURCE_TYPES                     DISPLAY_NAME
       custom.restrictWorkbenchMachineType     ALLOW        CREATE,UPDATE  notebooks.googleapis.com/Instance  Restrict Workbench instance machine types
       ...

### 建立政策

1. 將下列檔案儲存為 `policy-restrict-machine-type.yaml`：

   ```yaml
   name: projects/PROJECT_ID/policies/custom.restrictWorkbenchMachineType
   spec:
     rules:
     - enforce: true
   ```

   將 `PROJECT_ID` 替換為您的專案 ID。
2. 套用政策：

   ```bash
   gcloud org-policies set-policy ~/policy-restrict-machine-type.yaml
   ```
3. 驗證政策是否存在：

   ```bash
   gcloud org-policies list --project=PROJECT_ID
   ```

   輸出與下列內容相似：

       CONSTRAINT                             LIST_POLICY  BOOLEAN_POLICY  ETAG
       custom.restrictWorkbenchMachineType    -            SET             COCsm5QGENiXi2E=

套用政策後，請等待約兩分鐘，讓 Google Cloud 開始強制執行政策。

### 測試政策

嘗試在專案中使用不在 `n1-standard` 系列中的機器類型建立 Agent Platform Workbench 執行個體：

```bash
gcloud workbench instances create INSTANCE_NAME \
    --project=PROJECT_ID \
    --location=LOCATION \
    --machine-type=e2-standard-4
```

系統會拒絕這項操作，輸出與下列內容相似：

```
ERROR: (gcloud.workbench.instances.create) Could not fetch resource:
– Operation denied by custom org policies: [customConstraints/custom.restrictWorkbenchMachineType]: Workbench instances must use an n1-standard machine type.
```

## 常見用途的自訂組織政策範例

下表提供一些常見自訂限制條件的語法範例。

| Description | Constraint syntax |
|---|---|
| Restrict machine types for Agent Platform Workbench instances | ```yaml name: organizations/ORGANIZATION_ID/customConstraints/custom.restrictWorkbenchMachineType resourceTypes: - notebooks.googleapis.com/Instance methodTypes: - CREATE - UPDATE condition: "resource.gceSetup.machineType.startsWith('n1-standard-')" actionType: ALLOW displayName: Restrict Workbench instance machine types description: Workbench instances must use an n1-standard machine type. ``` |
| Require Secure Boot on Agent Platform Workbench instances | ```yaml name: organizations/ORGANIZATION_ID/customConstraints/custom.workbenchRequireSecureBoot resourceTypes: - notebooks.googleapis.com/Instance methodTypes: - CREATE - UPDATE condition: "resource.gceSetup.shieldedInstanceConfig.enableSecureBoot == true" actionType: ALLOW displayName: Require Secure Boot on Workbench instances description: All Workbench instances must have Secure Boot enabled. ``` |
| Require vTPM and integrity monitoring on Agent Platform Workbench instances | ```yaml name: organizations/ORGANIZATION_ID/customConstraints/custom.workbenchRequireShieldedVm resourceTypes: - notebooks.googleapis.com/Instance methodTypes: - CREATE - UPDATE condition: "resource.gceSetup.shieldedInstanceConfig.enableVtpm == true && resource.gceSetup.shieldedInstanceConfig.enableIntegrityMonitoring == true" actionType: ALLOW displayName: Require vTPM and integrity monitoring description: All Workbench instances must have vTPM and integrity monitoring enabled. ``` |
| Require that Agent Platform Workbench instances don't have an external IP address | ```yaml name: organizations/ORGANIZATION_ID/customConstraints/custom.workbenchDisablePublicIp resourceTypes: - notebooks.googleapis.com/Instance methodTypes: - CREATE - UPDATE condition: "resource.gceSetup.disablePublicIp == true" actionType: ALLOW displayName: Disable external IP on Workbench instances description: Workbench instances must not have an external IP address. ``` |
| Require file downloads to be disabled on Agent Platform Workbench instances | ```yaml name: organizations/ORGANIZATION_ID/customConstraints/custom.workbenchDisableDownloads resourceTypes: - notebooks.googleapis.com/Instance methodTypes: - CREATE - UPDATE condition: "'notebook-disable-downloads' in resource.gceSetup.systemMetadata && resource.gceSetup.systemMetadata['notebook-disable-downloads'] == 'true'" actionType: ALLOW displayName: Disable file downloads on Workbench instances description: Workbench instances must have JupyterLab file downloads disabled. ``` |
| Require idle shutdown to be enabled on Agent Platform Workbench instances | ```yaml name: organizations/ORGANIZATION_ID/customConstraints/custom.workbenchRequireIdleShutdown resourceTypes: - notebooks.googleapis.com/Instance methodTypes: - CREATE - UPDATE condition: "'idle-timeout-seconds' in resource.gceSetup.systemMetadata && int(resource.gceSetup.systemMetadata['idle-timeout-seconds']) > 0" actionType: ALLOW displayName: Require idle shutdown on Workbench instances description: Workbench instances must have idle shutdown enabled. ``` |

## 後續步驟

- 進一步瞭解 [Organization Policy Service](https://docs.cloud.google.com/organization-policy/overview.md.txt)。
- 進一步瞭解如何[建立與管理組織政策](https://docs.cloud.google.com/organization-policy/create-organization-policies.md.txt)。
- 查看受管理的[組織政策限制條件](https://docs.cloud.google.com/organization-policy/reference/org-policy-constraints.md.txt)完整清單。