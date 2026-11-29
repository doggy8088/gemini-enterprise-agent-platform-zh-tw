---
title: "使用自訂限制條件"
original_title: "Use custom constraints"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/use-custom-constraints"
lastmod: "2026-11-20T00:25:09+00:00"
---

> [!WARNING]
>
> **Preview**
>
>
> This product or feature is
>
> subject to the "Pre-GA Offerings Terms" in the General Service Terms section
> of the [Service Specific
> Terms](https://docs.cloud.google.com/terms/service-terms#1).
>
> Pre-GA products and features are available "as is" and might have limited support.
>
> For more information, see the
> [launch stage descriptions](https://cloud.google.com/products/#product-launch-stages).

<br />

本頁說明如何使用 Organization Policy Service 自訂限制條件，限制下列 Google Cloud 資源的特定作業：

- `aiplatform.googleapis.com/PipelineJob`

如需進一步瞭解 Organization Policy，請參閱[自訂機構政策](https://docs.cloud.google.com/organization-policy/overview.md.txt#custom-organization-policies)。

## 關於機構政策與限制條件

Google Cloud Organization Policy Service 可讓您以集中式、程式化的方式，控管機構的資源。身為[機構政策管理員](https://docs.cloud.google.com/iam/docs/roles-permissions/orgpolicy.md.txt#orgpolicy.policyAdmin)，您可以定義機構政策，也就是一組稱為*限制條件*的限制，適用於 Google Cloud 資源及其在 [Google Cloud 資源階層](https://docs.cloud.google.com/resource-manager/docs/cloud-platform-resource-hierarchy.md.txt)中的子系資源。您可以在機構、資料夾或專案層級強制執行機構政策。

Organization Policy 為各種 Google Cloud 服務提供內建的[代管限制條件](https://docs.cloud.google.com/organization-policy/reference/org-policy-constraints.md.txt)。不過，如果您想對機構政策中受限制的特定欄位進行更細緻、可自訂的控管，也可以建立*自訂限制條件*，並在機構政策中使用這些自訂限制條件。

### 政策繼承

根據預設，機構政策會由強制執行政策的資源子系繼承。例如，如果您在資料夾上強制執行政策，Google Cloud 會對該資料夾中的所有專案強制執行該政策。如需進一步瞭解此行為以及如何變更，請參閱[階層評估規則](https://docs.cloud.google.com/organization-policy/hierarchy-evaluation.md.txt#disallow_inheritance)。

### 優點


您可以使用自訂機構政策，允許或拒絕對 Gemini Enterprise Agent Platform Pipelines 資源的特定作業。例如，如果建立 `PipelineJob` 資源時指定的範本 URI 未能滿足機構政策設定的自訂限制條件驗證，請求就會失敗，並向呼叫端傳回錯誤。


## 限制


自訂機構政策不會對[使用排程器 API 排程的管線執行](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/schedule-pipeline-run.md.txt)強制執行。

## 開始之前

1. **設定專案**

1. [取得機構資源 ID。](https://docs.cloud.google.com/resource-manager/docs/creating-managing-organization.md.txt#retrieving_your_organization_id)
2. [定義並編譯管線](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/build-pipeline.md.txt)，以便用來測試自訂限制條件。

<br />

### 必要角色


如要取得管理機構政策所需的權限，請要求管理員授予您下列 IAM 角色：

- 管理機構政策：[Organization Policy Administrator](https://docs.cloud.google.com/iam/docs/roles-permissions/orgpolicy.md.txt#orgpolicy.policyAdmin)（`roles/orgpolicy.policyAdmin`），套用於機構資源
- 建立或更新機器學習管線：[Agent Platform Administrator](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/access-control.md.txt#aiplatform.admin)（`roles/aiplatform.admin`）或 [Agent Platform User](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/access-control.md.txt#aiplatform.user)（`roles/aiplatform.user`），套用於專案資源


如需進一步瞭解如何授予角色，請參閱[管理專案、資料夾與機構的存取權](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access.md.txt)。


您也可以透過[自訂角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles)或其他[預先定義角色](https://docs.cloud.google.com/iam/docs/roles-overview#predefined)取得所需權限。

## Gemini Enterprise Agent Platform Pipelines 支援的資源

下表列出您可以在自訂限制條件中參照的 Gemini Enterprise Agent Platform Pipelines 資源。


| Resource | Field |
|---|---|
| aiplatform.googleapis.com/PipelineJob | `resource.displayName` |
| aiplatform.googleapis.com/PipelineJob | `resource.encryptionSpec.kmsKeyName` |
| aiplatform.googleapis.com/PipelineJob | `resource.network` |
| aiplatform.googleapis.com/PipelineJob | `resource.pipelineSpec` |
| aiplatform.googleapis.com/PipelineJob | `resource.preflightValidations` |
| aiplatform.googleapis.com/PipelineJob | `resource.pscInterfaceConfig.dnsPeeringConfigs.domain` |
| aiplatform.googleapis.com/PipelineJob | `resource.pscInterfaceConfig.dnsPeeringConfigs.targetNetwork` |
| aiplatform.googleapis.com/PipelineJob | `resource.pscInterfaceConfig.dnsPeeringConfigs.targetProject` |
| aiplatform.googleapis.com/PipelineJob | `resource.pscInterfaceConfig.networkAttachment` |
| aiplatform.googleapis.com/PipelineJob | `resource.reservedIpRanges` |
| aiplatform.googleapis.com/PipelineJob | `resource.runtimeConfig.failurePolicy` |
| aiplatform.googleapis.com/PipelineJob | `resource.runtimeConfig.gcsOutputDirectory` |
| aiplatform.googleapis.com/PipelineJob | `resource.runtimeConfig.inputArtifacts[*].artifactId` |
| aiplatform.googleapis.com/PipelineJob | `resource.runtimeConfig.parameterValues[*].boolValue` |
| aiplatform.googleapis.com/PipelineJob | `resource.runtimeConfig.parameterValues[*].listValue.values` |
| aiplatform.googleapis.com/PipelineJob | `resource.runtimeConfig.parameterValues[*].nullValue` |
| aiplatform.googleapis.com/PipelineJob | `resource.runtimeConfig.parameterValues[*].numberValue` |
| aiplatform.googleapis.com/PipelineJob | `resource.runtimeConfig.parameterValues[*].stringValue` |
| aiplatform.googleapis.com/PipelineJob | `resource.runtimeConfig.parameterValues[*].structValue` |
| aiplatform.googleapis.com/PipelineJob | `resource.serviceAccount` |
| aiplatform.googleapis.com/PipelineJob | `resource.templateUri` |

<br />

## 設定自訂限制條件

自訂限制條件是在 YAML 檔案中，依據強制執行機構政策的服務所支援的資源、方法、條件與動作來定義。自訂限制條件的條件是使用 [Common Expression Language (CEL)](https://github.com/google/cel-spec/blob/master/doc/intro.md) 定義。如需進一步瞭解如何使用 CEL 在自訂限制條件中建立條件，請參閱[建立與管理自訂限制條件](https://docs.cloud.google.com/organization-policy/create-custom-constraints.md.txt#common_expression_language)中的 CEL 一節。

### 控制台


如要建立自訂限制條件，請執行下列操作：

1. 在 Google Cloud 控制台中，前往 **Organization policies** 頁面。

   [Go to Organization policies](https://console.cloud.google.com/iam-admin/orgpolicies)
2. 從專案挑選器中，選取您要設定機構政策的專案。
3. 按一下 **Custom constraint**。
4. 在 **Display name** 方塊中，輸入限制條件的人類可讀名稱。此名稱會用於錯誤訊息，也可用於識別與偵錯。請勿在顯示名稱中使用個人識別資訊 (PII) 或機密資料，因為此名稱可能會顯示在錯誤訊息中。此欄位最多可包含 200 個字元。
5. 在 **Constraint ID** 方塊中，輸入您要為新自訂限制條件使用的 ID。自訂限制條件只能包含字母（包括大寫與小寫）或數字，例如 `custom.denyPipelineTemplate`。此欄位最多可包含 70 個字元，不計前置字元（`custom.`），例如 `organizations/123456789/customConstraints/custom`。請勿在限制條件 ID 中包含 PII 或機密資料，因為它可能會顯示在錯誤訊息中。
6. 在 **Description** 方塊中，輸入限制條件的人類可讀說明。當違反政策時，此說明會做為錯誤訊息使用。請說明政策違規發生的原因以及如何解決政策違規。請勿在說明中包含 PII 或機密資料，因為它可能會顯示在錯誤訊息中。此欄位最多可包含 2000 個字元。
7. 在 **Resource type** 方塊中，選取包含您要限制的物件與欄位的 Google Cloud REST 資源名稱，例如 `container.googleapis.com/Cluster`。大多數資源類型最多支援 20 個自訂限制條件。如果您嘗試建立更多自訂限制條件，作業就會失敗。
8. 此限制條件只能對 REST `CREATE` 方法強制執行。
9. 如要查看各項服務支援的方法，請在[支援自訂限制條件的服務](https://docs.cloud.google.com/organization-policy/reference/custom-constraint-supported-services.md.txt)中找到該服務。
10. 如要定義條件，請按一下 **Edit condition**。
    1. 在 **Add condition** 面板中，建立參照受支援服務資源的 CEL 條件，例如 `resource.autopilot.enabled == false`。此欄位最多可包含 1,500 個字元。如需瞭解 CEL 的用法詳情，請參閱 [Common Expression Language](https://docs.cloud.google.com/resource-manager/docs/organization-policy/creating-managing-custom-constraints#common_expression_language)。如需進一步瞭解可在自訂限制條件中使用的服務資源，請參閱[自訂限制條件支援的服務](https://docs.cloud.google.com/resource-manager/docs/organization-policy/custom-constraint-supported-services)。
    2. 按一下 **Save**。
11. 在 **Action** 下方，選取條件符合時要允許或拒絕所評估的方法。
12. 拒絕動作表示，如果條件評估為 true，建立或更新資源的作業會遭到封鎖。
13. 允許動作表示，只有在條件評估為 true 時，才允許建立或更新資源的作業。除條件中明確列出的情況外，其他所有情況都會遭到封鎖。
14. 按一下 **Create constraint**。
15. 在每個欄位都輸入值後，此自訂限制條件的對等 YAML 設定會顯示在右側。

### gcloud

1. 如要建立自訂限制條件，請使用下列格式建立 YAML 檔案：

```yaml
name: organizations/ORGANIZATION_ID/customConstraints/CONSTRAINT_NAME
resourceTypes: RESOURCE_NAME
methodTypes:
  - CREATE
condition: "CONDITION"
actionType: ACTION
displayName: DISPLAY_NAME
description: DESCRIPTION
```
2. 請替換下列項目：
   - `ORGANIZATION_ID`：您的機構 ID，例如 `123456789`。
   - `CONSTRAINT_NAME`：您要為新自訂限制條件使用的名稱。自訂限制條件只能包含字母（包括大寫與小寫）或數字，例如 `custom.denyPipelineTemplate`。此欄位最多可包含 70 個字元，不計前置字元（`custom.`）--- 例如 `organizations/123456789/customConstraints/custom`。請勿在限制條件 ID 中包含 PII 或機密資料，因為它可能會顯示在錯誤訊息中。
   - `RESOURCE_NAME`：包含您要限制的物件與欄位的 Google Cloud 資源完整名稱。例如 `aiplatform.googleapis.com/PipelineJob/resource.templateUri`。大多數資源類型最多支援 20 個自訂限制條件。如果您嘗試建立更多自訂限制條件，作業就會失敗。
   - `methodTypes`：限制條件強制執行的 REST 方法。只能是 `CREATE`。
   - 如要查看各項服務支援的方法，請在[支援自訂限制條件的服務](https://docs.cloud.google.com/organization-policy/reference/custom-constraint-supported-services.md.txt)中找到該服務。
   - `CONDITION`：針對受支援服務資源的表示法所撰寫的 [CEL 條件](https://docs.cloud.google.com/resource-manager/docs/organization-policy/creating-managing-custom-constraints#common_expression_language)。此欄位最多可包含 1,500 個字元。例如 `` `"resource.templateUri.contains("test")"` ``。
   - 如需進一步瞭解可用來撰寫條件的資源，請參閱[支援的資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/use-custom-constraints.md.txt#supported_resources)。
   - `ACTION`：如果符合 `condition`，要採取的動作。可能的值為 `ALLOW` 與 `DENY`。
   - 允許動作表示，如果條件評估為 true，就允許建立或更新資源的作業。這也表示，除條件中明確列出的情況外，其他所有情況都會遭到封鎖。
   - 拒絕動作表示，如果條件評估為 true，就會封鎖建立或更新資源的作業。
   - `DISPLAY_NAME`：限制條件的人類可讀名稱。此名稱會用於錯誤訊息，也可用於識別與偵錯。請勿在顯示名稱中使用 PII 或機密資料，因為此名稱可能會顯示在錯誤訊息中。此欄位最多可包含 200 個字元。
   - `DESCRIPTION`：限制條件的人類友善說明，違反政策時會顯示為錯誤訊息。此欄位最多可包含 2000 個字元。
3. 建立新自訂限制條件的 YAML 檔案後，您必須設定該檔案，使其可供機構中的機構政策使用。如要設定自訂限制條件，請使用 [`gcloud org-policies set-custom-constraint`](https://docs.cloud.google.com/sdk/gcloud/reference/org-policies/set-custom-constraint) 指令：

```bash
gcloud org-policies set-custom-constraint CONSTRAINT_PATH
```
4. 請將 `CONSTRAINT_PATH` 替換為自訂限制條件檔案的完整路徑。例如 `/home/user/customconstraint.yaml`。
5. 此作業完成後，您的自訂限制條件會出現在 Google Cloud 機構政策清單中，做為機構政策使用。
6. 如要確認自訂限制條件存在，請使用 [`gcloud org-policies list-custom-constraints`](https://docs.cloud.google.com/sdk/gcloud/reference/org-policies/list-custom-constraints) 指令：

```bash
gcloud org-policies list-custom-constraints --organization=ORGANIZATION_ID
```
7. 請將 `ORGANIZATION_ID` 替換為機構資源的 ID。
8. 如需進一步瞭解，請參閱[查看機構政策](https://docs.cloud.google.com/resource-manager/docs/organization-policy/creating-managing-policies#viewing_organization_policies)。

## 強制執行自訂機構政策

您可以建立參照限制條件的機構政策，並將該機構政策套用至 Google Cloud 資源，以強制執行限制條件。

### 控制台

1. 在 Google Cloud 控制台中，前往 **Organization policies** 頁面。

   [Go to Organization policies](https://console.cloud.google.com/iam-admin/orgpolicies)
2. 從專案挑選器中，選取您要設定機構政策的專案。
3. 在 **Organization policies** 頁面的清單中，選取您的限制條件，以查看該限制條件的 **Policy details** 頁面。
4. 如要為此資源設定機構政策，請按一下 **Manage policy**。
5. 在 **Edit policy** 頁面上，選取 **Override parent's policy**。
6. 按一下 **Add a rule**。
7. 在 **Enforcement** 區段中，選取是否強制執行此機構政策。
8. 選用：如果要讓機構政策以標籤為條件，請按一下 **Add condition**。請注意，如果您在機構政策中加入條件規則，必須至少加入一條無條件規則，否則無法儲存政策。如需進一步瞭解，請參閱[使用標籤限定機構政策範圍](https://docs.cloud.google.com/organization-policy/scope-policies.md.txt)。
9. 按一下 **Test changes**，模擬機構政策的效果。如需進一步瞭解，請參閱[使用 Policy Simulator 測試機構政策變更](https://docs.cloud.google.com/policy-intelligence/docs/test-organization-policies.md.txt)。
10. 如要在試執行模式下強制執行機構政策，請按一下 **Set dry run policy**。如需進一步瞭解，請參閱[測試機構政策](https://docs.cloud.google.com/organization-policy/test-policies.md.txt)。
11. 確認試執行模式下的機構政策如預期運作後，請按一下 **Set policy** 設定正式政策。

### gcloud

1. 如要建立具有布林規則的機構政策，請建立參照限制條件的政策 YAML 檔案：

```yaml
name: projects/PROJECT_ID/policies/CONSTRAINT_NAME
spec:
  rules:
  - enforce: true

dryRunSpec:
  rules:
  - enforce: true
```
2. 請替換下列項目：
   - `PROJECT_ID`：您要對其強制執行限制條件的專案。
   - `CONSTRAINT_NAME`：您為自訂限制條件定義的名稱。例如 `custom.denyPipelineTemplate`。
3. 如要使用 `dryRunSpec` 旗標，在[試執行模式](https://docs.cloud.google.com/organization-policy/test-policies.md.txt)下強制執行機構政策，請執行下列指令：

```bash
gcloud org-policies set-policy POLICY_PATH --update-mask=dryRunSpec
```
4. 請將 `POLICY_PATH` 替換為機構政策 YAML 檔案的完整路徑。政策最多需要 15 分鐘才會生效。
5. 確認試執行模式下的機構政策如預期運作後，請使用 `org-policies set-policy` 指令與 `spec` 旗標設定正式政策：

```bash
gcloud org-policies set-policy POLICY_PATH --update-mask=spec
```
6. 請將 `POLICY_PATH` 替換為機構政策 YAML 檔案的完整路徑。政策最多需要 15 分鐘才會生效。

## 測試自訂機構政策


下列範例會建立自訂限制條件與政策，不允許透過指定含有「test」的範本 URI 來建立管線執行。

開始之前，您必須知道下列資訊：

- 您的機構 ID
- 專案 ID

### 建立限制條件

1. 將下列檔案儲存為 `constraint-validate-pipeline-template-uri.yaml`：

   ```yaml
   name: organizations/ORGANIZATION_ID/customConstraints/custom.denyPipelineTemplate
   resourceTypes:
   - resource.templateUri
   methodTypes:
     - CREATE
     condition: `"resource.templateUri.contains("test")"`
     actionType: DENY
     displayName: Deny pipeline runs if the template URI contains 'test'
     description: Deny the creation of a new pipeline run if it's based on a template URI containing 'test'
   ```

   這項定義的限制條件是，管線範本 URI 不得包含 `test`。
   1. 套用限制條件：

      ```bash
      gcloud org-policies set-custom-constraint ~/constraint-validate-pipeline-template-uri.yaml
      ```
   2. 確認限制條件存在：

      ```bash
      gcloud org-policies list-custom-constraints --organization=ORGANIZATION_ID
      ```

      輸出內容類似下列：

          CUSTOM_CONSTRAINT                          ACTION_TYPE  METHOD_TYPES   RESOURCE_TYPES          DISPLAY_NAME
          custom.denyPipelineTemplate                DENY         CREATE         resource.templateUri    Deny pipeline runs if the template URI contains 'test'
          ...

### 建立政策

1. 將下列檔案儲存為 `policy-validate-pipeline-template-uri.yaml`：

   ```yaml
     name: projects/PROJECT_ID/policies/custom.denyPipelineTemplate
     spec:
       rules:
       - enforce: true
   ```

   請將 `PROJECT_ID` 替換為您的專案 ID。
2. 套用政策：

   ```bash
     gcloud org-policies set-policy ~/policy-validate-pipeline-template-uri.yaml
   ```
3. 確認政策存在：

   ```bash
     gcloud org-policies list --project=PROJECT_ID
   ```

   輸出內容類似下列：

         CONSTRAINT                    LIST_POLICY    BOOLEAN_POLICY    ETAG
         custom.denyPipelineTemplate   -              SET               COCsm5QGENiXi2E=

   套用政策後，請等待約兩分鐘，讓 Google Cloud 開始強制執行政策。

### 測試政策

嘗試使用含有 `test` 的範本 URI 建立機器學習管線。

### REST

如要建立 [`PipelineJob`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.pipelineJobs.md.txt#PipelineJob) 資源，請使用 [`pipelineJobs/create`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.pipelineJobs/create.md.txt) 方法傳送 `POST` 請求。


使用任何請求資料之前，請先進行下列替換：

- <var translate="no">LOCATION</var>：您要建立管線執行的區域。如需進一步瞭解 Agent Platform Pipelines 支援的區域，請參閱 [Gemini Enterprise Agent Platform Pipelines 位置指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt#feature-availability)。
- <var translate="no">PROJECT_ID</var>：您要建立管線執行的 Google Cloud 專案。
- <var translate="no">DISPLAY_NAME</var>：管線執行的名稱。此名稱會顯示在 Google Cloud 控制台中。


HTTP 方法與網址：

```
POST https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/pipelineJobs
```


請求 JSON 主體：

```
{
  "displayName":"DISPLAY_NAME",
  "templateUri":"test_pipeline_template.json"
}

```

如要傳送請求，請選擇下列其中一個選項：

#### curl

> [!NOTE]
> **注意：**下列指令假設您已使用 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 執行 `gcloud` CLI 的使用者帳戶登入，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)（會自動為您登入 `gcloud` CLI）。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來檢查目前使用中的帳戶。


將請求主體儲存為名為 `request.json` 的檔案，並執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/pipelineJobs"
```

#### PowerShell

> [!NOTE]
> **注意：**下列指令假設您已使用 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 執行 `gcloud` CLI 的使用者帳戶登入。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來檢查目前使用中的帳戶。


將請求主體儲存為名為 `request.json` 的檔案，並執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/pipelineJobs" | Select-Object -Expand Content
```

您應該會收到類似下列的 JSON 回應：

```
{
  "error": {
    "code": 400,
    "message": "Operation denied by org policy on resource 'projects/PROJECT_ID/locations/LOCATION': [\"customConstraints/custom.denyPipelineTemplate\": \"Deny the creation of a new pipeline run if it's based on a template URI containing 'test'\"]",
    "status": "FAILED_PRECONDITION",
    "details": [
      {
        "@type": "type.googleapis.com/google.rpc.ErrorInfo",
        "reason": "CUSTOM_ORG_POLICY_VIOLATION",
        "domain": "googleapis.com",
        "metadata": {
          "service": "aiplatform.googleapis.com",
          "customConstraints": "customConstraints/custom.denyPipelineTemplate"
        }
      }
    ]
  }
}
```

## 後續步驟

- 進一步瞭解 [Organization Policy Service](https://docs.cloud.google.com/organization-policy/overview.md.txt)。
- 進一步瞭解如何[建立與管理機構政策](https://docs.cloud.google.com/organization-policy/create-organization-policies.md.txt)。
- 查看代管[機構政策限制條件](https://docs.cloud.google.com/organization-policy/reference/org-policy-constraints.md.txt)的完整清單。
