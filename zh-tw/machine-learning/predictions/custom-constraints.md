---
title: "自訂限制條件"
original_title: "Custom constraints"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/custom-constraints"
lastmod: "2026-11-20T00:25:30+00:00"
---

[機構政策限制條件](https://docs.cloud.google.com/resource-manager/docs/organization-policy/org-policy-constraints)包含一般限制條件的相關資訊。

<br />

本頁說明如何使用 Organization Policy Service 自訂限制條件，來限制下列 Google Cloud 資源上的特定操作：

- `aiplatform.googleapis.com/Endpoint`
- `aiplatform.googleapis.com/DeploymentResourcePool`
- `aiplatform.googleapis.com/ReasoningEngine`

如要進一步瞭解 Organization Policy，請參閱[自訂機構政策](https://docs.cloud.google.com/organization-policy/overview.md.txt#custom-organization-policies)。

## 關於機構政策與限制條件

Google Cloud Organization Policy Service 讓您可以集中、以程式設計方式控管機構的資源。身為[機構政策管理員](https://docs.cloud.google.com/iam/docs/roles-permissions/orgpolicy.md.txt#orgpolicy.policyAdmin)，您可以定義機構政策，也就是一組稱為「限制條件」（*constraints*）的限制，適用於 Google Cloud 資源及其在 [Google Cloud 資源階層](https://docs.cloud.google.com/resource-manager/docs/cloud-platform-resource-hierarchy.md.txt)中的子系資源。您可以在機構、資料夾或專案層級強制執行機構政策。

Organization Policy 為各種 Google Cloud 服務提供內建的[代管限制條件](https://docs.cloud.google.com/organization-policy/reference/org-policy-constraints.md.txt)。不過，如果您想針對機構政策中受限制的特定欄位進行更細緻、可自訂的控管，也可以建立*自訂限制條件*，並在機構政策中使用這些自訂限制條件。

### 政策繼承

根據預設，機構政策會由強制執行政策的資源的子系資源繼承。例如，如果您在資料夾上強制執行政策，Google Cloud 會對該資料夾中的所有專案強制執行政策。如要進一步瞭解這種行為以及如何變更，請參閱[階層評估規則](https://docs.cloud.google.com/organization-policy/hierarchy-evaluation.md.txt#disallow_inheritance)。

### 優點


您可以使用自訂機構政策，允許或拒絕線上推論資源的特定值。例如，如果建立線上推論端點的請求不符合機構政策所設定的自訂限制條件驗證，請求會失敗，並向呼叫者傳回錯誤。

## 限制


與所有機構政策限制條件一樣，政策變更不會溯及既往地套用至現有資源。

- 新政策不會影響現有的資源設定。
- 現有的資源設定仍維持有效，除非您將其設定中的某個值從合規值變更為不合規值。

## 開始之前

1. 請確認您知道自己的[機構 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-organization.md.txt#retrieving_your_organization_id)。

### 必要角色


如要取得管理自訂機構政策所需的權限，請要求管理員在機構資源上授予您 [Organization Policy Administrator](https://docs.cloud.google.com/iam/docs/roles-permissions/orgpolicy.md.txt#orgpolicy.policyAdmin)（`roles/orgpolicy.policyAdmin`）IAM 角色。


如要進一步瞭解如何授予角色，請參閱[管理專案、資料夾與機構的存取權](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access.md.txt)。


您或許也可以透過[自訂角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles)或其他[預先定義的角色](https://docs.cloud.google.com/iam/docs/roles-overview#predefined)取得所需權限。

## Gemini Enterprise Agent Platform 支援的資源

下表列出您可以在自訂限制條件中參照的 Gemini Enterprise Agent Platform 資源。


| 資源 | 欄位 |
|---|---|
| aiplatform.googleapis.com/DeploymentResourcePool | `resource.dedicatedResources.machineSpec.acceleratorCount` |
| aiplatform.googleapis.com/DeploymentResourcePool | `resource.dedicatedResources.machineSpec.acceleratorType` |
| aiplatform.googleapis.com/DeploymentResourcePool | `resource.dedicatedResources.machineSpec.gpuPartitionSize` |
| aiplatform.googleapis.com/DeploymentResourcePool | `resource.dedicatedResources.machineSpec.machineType` |
| aiplatform.googleapis.com/DeploymentResourcePool | `resource.dedicatedResources.machineSpec.reservationAffinity.key` |
| aiplatform.googleapis.com/DeploymentResourcePool | `resource.dedicatedResources.machineSpec.reservationAffinity.reservationAffinityType` |
| aiplatform.googleapis.com/DeploymentResourcePool | `resource.dedicatedResources.machineSpec.reservationAffinity.values` |
| aiplatform.googleapis.com/DeploymentResourcePool | `resource.dedicatedResources.machineSpec.tpuTopology` |
| aiplatform.googleapis.com/DeploymentResourcePool | `resource.dedicatedResources.minReplicaCount` |
| aiplatform.googleapis.com/DeploymentResourcePool | `resource.dedicatedResources.spot` |
| aiplatform.googleapis.com/DeploymentResourcePool | `resource.disableContainerLogging` |
| aiplatform.googleapis.com/DeploymentResourcePool | `resource.encryptionSpec.kmsKeyName` |
| aiplatform.googleapis.com/DeploymentResourcePool | `resource.serviceAccount` |
| aiplatform.googleapis.com/Endpoint | `resource.clientConnectionConfig.inferenceTimeout` |
| aiplatform.googleapis.com/Endpoint | `resource.dedicatedEndpointEnabled` |
| aiplatform.googleapis.com/Endpoint | `resource.deployedModels.automaticResources.maxReplicaCount` |
| aiplatform.googleapis.com/Endpoint | `resource.deployedModels.automaticResources.minReplicaCount` |
| aiplatform.googleapis.com/Endpoint | `resource.deployedModels.dedicatedResources.machineSpec.acceleratorCount` |
| aiplatform.googleapis.com/Endpoint | `resource.deployedModels.dedicatedResources.machineSpec.acceleratorType` |
| aiplatform.googleapis.com/Endpoint | `resource.deployedModels.dedicatedResources.machineSpec.gpuPartitionSize` |
| aiplatform.googleapis.com/Endpoint | `resource.deployedModels.dedicatedResources.machineSpec.machineType` |
| aiplatform.googleapis.com/Endpoint | `resource.deployedModels.dedicatedResources.machineSpec.reservationAffinity.key` |
| aiplatform.googleapis.com/Endpoint | `resource.deployedModels.dedicatedResources.machineSpec.reservationAffinity.reservationAffinityType` |
| aiplatform.googleapis.com/Endpoint | `resource.deployedModels.dedicatedResources.machineSpec.reservationAffinity.values` |
| aiplatform.googleapis.com/Endpoint | `resource.deployedModels.dedicatedResources.machineSpec.tpuTopology` |
| aiplatform.googleapis.com/Endpoint | `resource.deployedModels.dedicatedResources.minReplicaCount` |
| aiplatform.googleapis.com/Endpoint | `resource.deployedModels.dedicatedResources.spot` |
| aiplatform.googleapis.com/Endpoint | `resource.deployedModels.displayName` |
| aiplatform.googleapis.com/Endpoint | `resource.deployedModels.enableAccessLogging` |
| aiplatform.googleapis.com/Endpoint | `resource.deployedModels.gdcConnectedModel` |
| aiplatform.googleapis.com/Endpoint | `resource.deployedModels.model` |
| aiplatform.googleapis.com/Endpoint | `resource.description` |
| aiplatform.googleapis.com/Endpoint | `resource.displayName` |
| aiplatform.googleapis.com/Endpoint | `resource.encryptionSpec.kmsKeyName` |
| aiplatform.googleapis.com/Endpoint | `resource.genAiAdvancedFeaturesConfig.ragConfig.enableRag` |
| aiplatform.googleapis.com/Endpoint | `resource.name` |
| aiplatform.googleapis.com/Endpoint | `resource.network` |
| aiplatform.googleapis.com/Endpoint | `resource.predictRequestResponseLoggingConfig.bigqueryDestination.outputUri` |
| aiplatform.googleapis.com/Endpoint | `resource.predictRequestResponseLoggingConfig.enabled` |
| aiplatform.googleapis.com/Endpoint | `resource.predictRequestResponseLoggingConfig.samplingRate` |
| aiplatform.googleapis.com/Endpoint | `resource.privateServiceConnectConfig.enablePrivateServiceConnect` |
| aiplatform.googleapis.com/Endpoint | `resource.privateServiceConnectConfig.projectAllowlist` |
| aiplatform.googleapis.com/Endpoint | `resource.privateServiceConnectConfig.pscAutomationConfigs.network` |
| aiplatform.googleapis.com/Endpoint | `resource.privateServiceConnectConfig.pscAutomationConfigs.projectId` |
| aiplatform.googleapis.com/Endpoint | `resource.publisherModelConfig.claudeFeatureConfig.advancedAiEnabled` |
| aiplatform.googleapis.com/Endpoint | `resource.publisherModelConfig.claudeFeatureConfig.cyberVerificationProgramEnabled` |
| aiplatform.googleapis.com/Endpoint | `resource.publisherModelConfig.dataSharingEnabledProvider` |
| aiplatform.googleapis.com/Endpoint | `resource.trafficSplit` |
| aiplatform.googleapis.com/ReasoningEngine | `resource.contextSpec.memoryBankConfig.disableMemoryRevisions` |
| aiplatform.googleapis.com/ReasoningEngine | `resource.contextSpec.memoryBankConfig.generationConfig.model` |
| aiplatform.googleapis.com/ReasoningEngine | `resource.contextSpec.memoryBankConfig.similaritySearchConfig.embeddingModel` |
| aiplatform.googleapis.com/ReasoningEngine | `resource.contextSpec.memoryBankConfig.ttlConfig.defaultTtl` |
| aiplatform.googleapis.com/ReasoningEngine | `resource.contextSpec.memoryBankConfig.ttlConfig.granularTtlConfig.createTtl` |
| aiplatform.googleapis.com/ReasoningEngine | `resource.contextSpec.memoryBankConfig.ttlConfig.granularTtlConfig.generateCreatedTtl` |
| aiplatform.googleapis.com/ReasoningEngine | `resource.contextSpec.memoryBankConfig.ttlConfig.granularTtlConfig.generateUpdatedTtl` |
| aiplatform.googleapis.com/ReasoningEngine | `resource.contextSpec.memoryBankConfig.ttlConfig.memoryRevisionDefaultTtl` |
| aiplatform.googleapis.com/ReasoningEngine | `resource.description` |
| aiplatform.googleapis.com/ReasoningEngine | `resource.displayName` |
| aiplatform.googleapis.com/ReasoningEngine | `resource.encryptionSpec.kmsKeyName` |
| aiplatform.googleapis.com/ReasoningEngine | `resource.spec.agentFramework` |
| aiplatform.googleapis.com/ReasoningEngine | `resource.spec.classMethods` |
| aiplatform.googleapis.com/ReasoningEngine | `resource.spec.deploymentSpec.agentGatewayConfig.agentToAnywhereConfig.agentGateway` |
| aiplatform.googleapis.com/ReasoningEngine | `resource.spec.deploymentSpec.agentGatewayConfig.clientToAgentConfig.agentGateway` |
| aiplatform.googleapis.com/ReasoningEngine | `resource.spec.deploymentSpec.containerConcurrency` |
| aiplatform.googleapis.com/ReasoningEngine | `resource.spec.deploymentSpec.env.name` |
| aiplatform.googleapis.com/ReasoningEngine | `resource.spec.deploymentSpec.env.value` |
| aiplatform.googleapis.com/ReasoningEngine | `resource.spec.deploymentSpec.maxInstances` |
| aiplatform.googleapis.com/ReasoningEngine | `resource.spec.deploymentSpec.minInstances` |
| aiplatform.googleapis.com/ReasoningEngine | `resource.spec.deploymentSpec.pscInterfaceConfig.dnsPeeringConfigs.domain` |
| aiplatform.googleapis.com/ReasoningEngine | `resource.spec.deploymentSpec.pscInterfaceConfig.dnsPeeringConfigs.targetNetwork` |
| aiplatform.googleapis.com/ReasoningEngine | `resource.spec.deploymentSpec.pscInterfaceConfig.dnsPeeringConfigs.targetProject` |
| aiplatform.googleapis.com/ReasoningEngine | `resource.spec.deploymentSpec.pscInterfaceConfig.networkAttachment` |
| aiplatform.googleapis.com/ReasoningEngine | `resource.spec.deploymentSpec.resourceLimits` |
| aiplatform.googleapis.com/ReasoningEngine | `resource.spec.deploymentSpec.secretEnv.name` |
| aiplatform.googleapis.com/ReasoningEngine | `resource.spec.deploymentSpec.secretEnv.secretRef.secret` |
| aiplatform.googleapis.com/ReasoningEngine | `resource.spec.deploymentSpec.secretEnv.secretRef.version` |
| aiplatform.googleapis.com/ReasoningEngine | `resource.spec.identityType` |
| aiplatform.googleapis.com/ReasoningEngine | `resource.spec.packageSpec.dependencyFilesGcsUri` |
| aiplatform.googleapis.com/ReasoningEngine | `resource.spec.packageSpec.pickleObjectGcsUri` |
| aiplatform.googleapis.com/ReasoningEngine | `resource.spec.packageSpec.pythonVersion` |
| aiplatform.googleapis.com/ReasoningEngine | `resource.spec.packageSpec.requirementsGcsUri` |
| aiplatform.googleapis.com/ReasoningEngine | `resource.spec.serviceAccount` |
| aiplatform.googleapis.com/ReasoningEngine | `resource.spec.sourceCodeSpec.developerConnectSource.config.dir` |
| aiplatform.googleapis.com/ReasoningEngine | `resource.spec.sourceCodeSpec.developerConnectSource.config.gitRepositoryLink` |
| aiplatform.googleapis.com/ReasoningEngine | `resource.spec.sourceCodeSpec.developerConnectSource.config.revision` |
| aiplatform.googleapis.com/ReasoningEngine | `resource.spec.sourceCodeSpec.imageSpec.buildArgs` |
| aiplatform.googleapis.com/ReasoningEngine | `resource.spec.sourceCodeSpec.pythonSpec.entrypointModule` |
| aiplatform.googleapis.com/ReasoningEngine | `resource.spec.sourceCodeSpec.pythonSpec.entrypointObject` |
| aiplatform.googleapis.com/ReasoningEngine | `resource.spec.sourceCodeSpec.pythonSpec.requirementsFile` |
| aiplatform.googleapis.com/ReasoningEngine | `resource.spec.sourceCodeSpec.pythonSpec.version` |

<br />

## 設定自訂限制條件

自訂限制條件是在 YAML 檔案中，依據您要強制執行機構政策的服務所支援的資源、方法、條件與動作來定義。自訂限制條件的條件是使用 [Common Expression Language (CEL)](https://github.com/google/cel-spec/blob/master/doc/intro.md) 定義。如要進一步瞭解如何使用 CEL 在自訂限制條件中建立條件，請參閱[建立及管理自訂限制條件](https://docs.cloud.google.com/organization-policy/create-custom-constraints.md.txt#common_expression_language)的 CEL 一節。

### 控制台


如要建立自訂限制條件，請執行下列操作：

1. 在 Google Cloud 控制台中，前往「**機構政策**」頁面。

   [前往「機構政策」](https://console.cloud.google.com/iam-admin/orgpolicies)
2. 從專案挑選器中，選取您要為其設定機構政策的專案。
3. 按一下「**自訂限制條件**」。
4. 在「**顯示名稱**」方塊中，輸入限制條件的人類可讀名稱。這個名稱會用於錯誤訊息中，也可用於識別與除錯。請勿在顯示名稱中使用個人識別資訊 (PII) 或敏感資料，因為這個名稱可能會在錯誤訊息中曝光。這個欄位最多可包含 200 個字元。
5. 在「**限制條件 ID**」方塊中，輸入您要為新自訂限制條件使用的 ID。自訂限制條件只能包含字母（包括大寫與小寫）或數字，例如 `custom.restrictKmsKey`。這個欄位最多可包含 70 個字元，不計前置詞（`custom.`），例如 `organizations/123456789/customConstraints/custom`。請勿在限制條件 ID 中包含 PII 或敏感資料，因為它可能會在錯誤訊息中曝光。
6. 在「**說明**」方塊中，輸入限制條件的人類可讀說明。這份說明會在違反政策時用作錯誤訊息。請提供政策違規發生的原因以及如何解決政策違規的詳細資訊。請勿在說明中包含 PII 或敏感資料，因為它可能會在錯誤訊息中曝光。這個欄位最多可包含 2000 個字元。
7. 在「**資源類型**」方塊中，選取包含您要限制的物件與欄位的 Google Cloud REST 資源名稱，例如 `container.googleapis.com/Cluster`。大多數資源類型最多支援 20 個自訂限制條件。如果您嘗試建立更多自訂限制條件，操作會失敗。
8. 在「**強制執行方法**」下方，選取要在 REST `CREATE` 方法上強制執行限制條件，或同時在 `CREATE` 與 `UPDATE` 方法上強制執行。如果您使用 `UPDATE` 方法對違反限制條件的資源強制執行限制條件，除非變更能解決違規問題，否則機構政策會封鎖對該資源的變更。
9. 如要查看每項服務支援的方法，請在[支援自訂限制條件的服務](https://docs.cloud.google.com/organization-policy/reference/custom-constraint-supported-services.md.txt)中找到該服務。
10. 如要定義條件，請按一下「**編輯條件**」。
    1. 在「**新增條件**」面板中，建立參照受支援服務資源的 CEL 條件，例如 `resource.autopilot.enabled == false`。這個欄位最多可包含 1,500 個字元。如要進一步瞭解 CEL 的用法，請參閱 [Common Expression Language](https://docs.cloud.google.com/resource-manager/docs/organization-policy/creating-managing-custom-constraints#common_expression_language)。如要進一步瞭解可在自訂限制條件中使用的服務資源，請參閱[自訂限制條件支援的服務](https://docs.cloud.google.com/resource-manager/docs/organization-policy/custom-constraint-supported-services)。
    2. 按一下「**儲存**」。
11. 在「**動作**」下方，選取條件成立時要允許或拒絕受評估的方法。
12. 拒絕動作表示，如果條件評估為 true，建立或更新資源的操作會遭到封鎖。
13. 允許動作表示，只有在條件評估為 true 時，才允許建立或更新資源的操作。除條件中明確列出的情況外，其他所有情況都會遭到封鎖。
14. 按一下「**建立限制條件**」。
15. 在每個欄位中輸入值後，這個自訂限制條件的等效 YAML 設定會顯示在右側。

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
2. 替換下列內容：
   - `ORGANIZATION_ID`：您的機構 ID，例如 `123456789`。
   - `CONSTRAINT_NAME`：您要為新自訂限制條件使用的名稱。自訂限制條件只能包含字母（包括大寫與小寫）或數字，例如 `custom.restrictKmsKey`。這個欄位最多可包含 70 個字元，不計前置詞（`custom.`），例如 `organizations/123456789/customConstraints/custom`。請勿在限制條件 ID 中包含 PII 或敏感資料，因為它可能會在錯誤訊息中曝光。
   - `RESOURCE_NAME`：包含您要限制的物件與欄位的 Google Cloud 資源的完整名稱。例如 `aiplatform.googleapis.com/Endpoint`。大多數資源類型最多支援 20 個自訂限制條件。如果您嘗試建立更多自訂限制條件，操作會失敗。
   - `methodTypes`：強制執行限制條件的 REST 方法。可以是 `CREATE`，或同時為 `CREATE` 與 `UPDATE`。如果您使用 `UPDATE` 方法對違反限制條件的資源強制執行限制條件，除非變更能解決違規問題，否則機構政策會封鎖對該資源的變更。
   - 如要查看每項服務支援的方法，請在[支援自訂限制條件的服務](https://docs.cloud.google.com/organization-policy/reference/custom-constraint-supported-services.md.txt)中找到該服務。
   - `CONDITION`：針對受支援服務資源的表示法所撰寫的 [CEL 條件](https://docs.cloud.google.com/resource-manager/docs/organization-policy/creating-managing-custom-constraints#common_expression_language)。這個欄位最多可包含 1,500 個字元。例如 `"resource.encryptionSpec.kmsKeyName == \"\""`。
   - 如要進一步瞭解可用於撰寫條件的資源，請參閱[支援的資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/custom-constraints.md.txt#supported_resources)。
   - `ACTION`：如果 `condition` 成立時要採取的動作。可能的值為 `ALLOW` 與 `DENY`。
   - 允許動作表示，如果條件評估為 true，就允許建立或更新資源的操作。這也表示，除條件中明確列出的情況外，其他所有情況都會遭到封鎖。
   - 拒絕動作表示，如果條件評估為 true，建立或更新資源的操作會遭到封鎖。
   - `DISPLAY_NAME`：限制條件的人類可讀名稱。這個名稱會用於錯誤訊息中，也可用於識別與除錯。請勿在顯示名稱中使用 PII 或敏感資料，因為這個名稱可能會在錯誤訊息中曝光。這個欄位最多可包含 200 個字元。
   - `DESCRIPTION`：限制條件的人類友善說明，會在違反政策時顯示為錯誤訊息。這個欄位最多可包含 2000 個字元。
3. 建立新自訂限制條件的 YAML 檔案後，您必須加以設定，使其可供機構中的機構政策使用。如要設定自訂限制條件，請使用 [`gcloud org-policies set-custom-constraint`](https://docs.cloud.google.com/sdk/gcloud/reference/org-policies/set-custom-constraint) 指令：

```bash
gcloud org-policies set-custom-constraint CONSTRAINT_PATH
```
4. 將 `CONSTRAINT_PATH` 替換為自訂限制條件檔案的完整路徑。例如 `/home/user/customconstraint.yaml`。
5. 這項操作完成後，您的自訂限制條件會以機構政策的形式出現在 Google Cloud 機構政策清單中。
6. 如要驗證自訂限制條件是否存在，請使用 [`gcloud org-policies list-custom-constraints`](https://docs.cloud.google.com/sdk/gcloud/reference/org-policies/list-custom-constraints) 指令：

```bash
gcloud org-policies list-custom-constraints --organization=ORGANIZATION_ID
```
7. 將 `ORGANIZATION_ID` 替換為機構資源的 ID。
8. 詳情請參閱[查看機構政策](https://docs.cloud.google.com/resource-manager/docs/organization-policy/creating-managing-policies#viewing_organization_policies)。

## 強制執行自訂機構政策

您可以建立參照限制條件的機構政策，再將該機構政策套用至 Google Cloud 資源，以強制執行限制條件。

### 控制台

1. 在 Google Cloud 控制台中，前往「**機構政策**」頁面。

   [前往「機構政策」](https://console.cloud.google.com/iam-admin/orgpolicies)
2. 從專案挑選器中，選取您要為其設定機構政策的專案。
3. 在「**機構政策**」頁面的清單中，選取您的限制條件，以查看該限制條件的「**政策詳細資訊**」頁面。
4. 如要設定這個資源的機構政策，請按一下「**管理政策**」。
5. 在「**編輯政策**」頁面上，選取「**覆寫父項政策**」。
6. 按一下「**新增規則**」。
7. 在「**強制執行**」部分，選取是否強制執行這個機構政策。
8. 選用：如要讓機構政策以標記為條件，請按一下「**新增條件**」。請注意，如果您在機構政策中加入條件式規則，必須至少加入一條無條件規則，否則無法儲存政策。詳情請參閱[使用標記設定機構政策的範圍](https://docs.cloud.google.com/organization-policy/scope-policies.md.txt)。
9. 按一下「**測試變更**」，以模擬機構政策的效果。詳情請參閱[使用 Policy Simulator 測試機構政策變更](https://docs.cloud.google.com/policy-intelligence/docs/test-organization-policies.md.txt)。
10. 如要在試執行模式下強制執行機構政策，請按一下「**設定試執行政策**」。詳情請參閱[測試機構政策](https://docs.cloud.google.com/organization-policy/test-policies.md.txt)。
11. 驗證試執行模式下的機構政策如預期運作後，請按一下「**設定政策**」來設定正式政策。

### gcloud

1. 如要建立含有布林規則的機構政策，請建立參照該限制條件的政策 YAML 檔案：

```yaml
name: projects/PROJECT_ID/policies/CONSTRAINT_NAME
spec:
  rules:
  - enforce: true

dryRunSpec:
  rules:
  - enforce: true
```
2. 替換下列內容：
   - `PROJECT_ID`：您要對其強制執行限制條件的專案。
   - `CONSTRAINT_NAME`：您為自訂限制條件定義的名稱。例如 `custom.restrictKmsKey`。
3. 如要在[試執行模式](https://docs.cloud.google.com/organization-policy/test-policies.md.txt)下強制執行機構政策，請使用 `dryRunSpec` 旗標執行下列指令：

```bash
gcloud org-policies set-policy POLICY_PATH --update-mask=dryRunSpec
```
4. 將 `POLICY_PATH` 替換為機構政策 YAML 檔案的完整路徑。政策最多需要 15 分鐘才會生效。
5. 驗證試執行模式下的機構政策如預期運作後，請使用 `org-policies set-policy` 指令搭配 `spec` 旗標來設定正式政策：

```bash
gcloud org-policies set-policy POLICY_PATH --update-mask=spec
```
6. 將 `POLICY_PATH` 替換為機構政策 YAML 檔案的完整路徑。政策最多需要 15 分鐘才會生效。

## 測試自訂機構政策


下列範例會建立自訂限制條件與政策，用來封鎖建立未具備 Cloud Key Management Service 金鑰的端點。

開始之前，您必須知道下列資訊：

- 您的機構 ID
- 一個專案 ID

### 建立限制條件

1. 將下列檔案儲存為 `constraint-endpoint.yaml`：

   ```yaml
   name: organizations/ORGANIZATION_ID/customConstraints/custom.restrictKmsKey
   resourceTypes:
   - aiplatform.googleapis.com/Endpoint
   methodTypes:
   - CREATE
   condition: "resource.encryptionSpec.kmsKeyName == \"\""
   actionType: DENY
   displayName: Deny endpoint without a kms key
   description: All new endpoints must have a KMS key.
   ```

   這項定義表示，對於每個新端點，如果未提供 Cloud KMS 金鑰，端點建立作業會遭到拒絕。
2. 套用限制條件：

   ```bash
   gcloud org-policies set-custom-constraint ~/constraint-endpoint.yaml
   ```
3. 驗證限制條件是否存在：

   ```bash
   gcloud org-policies list-custom-constraints --organization=ORGANIZATION_ID
   ```

   輸出內容類似如下：

       CUSTOM_CONSTRAINT                            ACTION_TYPE  METHOD_TYPES   RESOURCE_TYPES                                     DISPLAY_NAME
       custom.restrictKmsKey                        DENY         CREATE         aiplatform.googleapis.com/Endpoint                 Deny endpoint without a kms key
       ...

### 建立政策

1. 將下列檔案儲存為 `policy-deny-endpoint.yaml`：

   ```yaml
   name: projects/PROJECT_ID/policies/custom.restrictKmsKey
   spec:
     rules:
     - enforce: true
   ```

   將 `PROJECT_ID` 替換為您的專案 ID。
2. 套用政策：

   ```bash
   gcloud org-policies set-policy ~/policy-deny-endpoint.yaml
   ```
3. 驗證政策是否存在：

   ```bash
   gcloud org-policies list --project=PROJECT_ID
   ```

   輸出內容類似如下：

       CONSTRAINT                          LIST_POLICY  BOOLEAN_POLICY        ETAG
       custom.restrictKmsKey               -            SET                   CIzywsIGEKji2J8C-

套用政策後，請等待約兩分鐘，讓 Google Cloud 開始強制執行政策。

### 測試政策

嘗試在未提供 Cloud KMS 金鑰的情況下建立線上推論端點：

```bash
gcloud ai endpoints create \
    --region=LOCATION \
    --display-name=ENDPOINT_NAME
```

輸出內容如下：

    Operation denied by org policy on resource: ["customConstraints/custom.restrictKmsKey": "All new endpoints must have a KMS key."]

## 常見使用案例的自訂機構政策範例

下表提供一些常見自訂限制條件的語法範例。

| 說明 | 限制條件語法 |
|---|---|
| 限制線上推論端點的 Cloud KMS 金鑰 | ```yaml name: organizations/ORGANIZATION_ID/customConstraints/custom. restrictKmsKey resourceTypes: - aiplatform.googleapis.com/Endpoint methodTypes: - CREATE condition: "resource.encryptionSpec.kmsKeyName == """ actionType: DENY displayName: Deny endpoint without a kms key description: All new endpoints must have a KMS key. ``` |

## 後續步驟

- 進一步瞭解 [Organization Policy Service](https://docs.cloud.google.com/organization-policy/overview.md.txt)。
- 進一步瞭解如何[建立及管理機構政策](https://docs.cloud.google.com/organization-policy/create-organization-policies.md.txt)。
- 查看代管[機構政策限制條件](https://docs.cloud.google.com/organization-policy/reference/org-policy-constraints.md.txt)的完整清單。