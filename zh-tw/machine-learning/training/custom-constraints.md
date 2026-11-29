---
title: "自訂限制條件"
original_title: "Custom constraints"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/custom-constraints"
lastmod: "2026-11-20T00:25:30+00:00"
---

<br />

本頁說明如何使用 Organization Policy Service 自訂限制條件，限制下列 Google Cloud 資源的特定操作：

- `aiplatform.googleapis.com/CustomJob`
- `aiplatform.googleapis.com/HyperparameterTuningJob`
- `aiplatform.googleapis.com/NasJob`

如要進一步瞭解 Organization Policy，請參閱
[自訂組織政策](https://docs.cloud.google.com/organization-policy/overview.md.txt#custom-organization-policies)。

## 關於組織政策與限制條件

Google Cloud Organization Policy Service 可讓您對組織的資源進行集中式、程式化的控管。身為
[組織政策管理員](https://docs.cloud.google.com/iam/docs/roles-permissions/orgpolicy.md.txt#orgpolicy.policyAdmin)，您可以定義組織政策，也就是一組稱為*限制條件*的限制，適用於 Google Cloud 資源及其在
[Google Cloud 資源階層](https://docs.cloud.google.com/resource-manager/docs/cloud-platform-resource-hierarchy.md.txt)中的子系資源。您可以在組織、資料夾或專案層級強制執行組織政策。

Organization Policy 為各種 Google Cloud 服務提供內建的[受管理限制條件](https://docs.cloud.google.com/organization-policy/reference/org-policy-constraints.md.txt)。不過，如果您希望對組織政策中受限制的特定欄位有更細緻、可自訂的控管，也可以建立*自訂限制條件*，並在組織政策中使用這些自訂限制條件。

### 政策繼承

根據預設，組織政策會由強制執行政策的資源的子系資源繼承。例如，如果您在資料夾上強制執行政策，Google Cloud 會對該資料夾中的所有專案強制執行政策。如要進一步瞭解此行為以及如何變更此行為，請參閱
[階層評估規則](https://docs.cloud.google.com/organization-policy/hierarchy-evaluation.md.txt#disallow_inheritance)。

### 優點


您可以使用自訂組織政策，允許或拒絕 Agent Platform 訓練資源的特定值。例如，如果建立 Gemini Enterprise Agent Platform 無伺服器訓練工作的請求未能滿足組織政策所設定的自訂限制條件驗證，該請求會失敗，並向呼叫者傳回錯誤。

## 限制


如同所有組織政策限制條件，政策變更不會溯及既往地套用至現有資源。

- 新政策不會影響現有的資源設定。
- 現有資源設定仍然有效，除非您將其設定中的某個值從合規改為不合規的值。

## 事前準備

1. 請確認您知道自己的[組織 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-organization.md.txt#retrieving_your_organization_id)。

### 必要角色


如要取得管理自訂組織政策所需的權限，

請要求管理員授予您組織資源上的
[Organization Policy Administrator](https://docs.cloud.google.com/iam/docs/roles-permissions/orgpolicy.md.txt#orgpolicy.policyAdmin)（`roles/orgpolicy.policyAdmin`）IAM 角色。


如需瞭解授予角色的詳細資訊，請參閱[管理專案、資料夾與組織的存取權](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access.md.txt)。


您或許也可以透過[自訂角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles)或其他[預先定義角色](https://docs.cloud.google.com/iam/docs/roles-overview#predefined)取得所需權限。

## Gemini Enterprise Agent Platform 支援的資源

下表列出您可以在自訂限制條件中參照的 Gemini Enterprise Agent Platform 資源。


| Resource | Field |
|---|---|
|---|---|
| aiplatform.googleapis.com/CustomJob | `resource.displayName` |
| aiplatform.googleapis.com/CustomJob | `resource.encryptionSpec.kmsKeyName` |
| aiplatform.googleapis.com/CustomJob | `resource.jobSpec.baseOutputDirectory.outputUriPrefix` |
| aiplatform.googleapis.com/CustomJob | `resource.jobSpec.enableDashboardAccess` |
| aiplatform.googleapis.com/CustomJob | `resource.jobSpec.enableWebAccess` |
| aiplatform.googleapis.com/CustomJob | `resource.jobSpec.experiment` |
| aiplatform.googleapis.com/CustomJob | `resource.jobSpec.experimentRun` |
| aiplatform.googleapis.com/CustomJob | `resource.jobSpec.models` |
| aiplatform.googleapis.com/CustomJob | `resource.jobSpec.network` |
| aiplatform.googleapis.com/CustomJob | `resource.jobSpec.persistentResourceId` |
| aiplatform.googleapis.com/CustomJob | `resource.jobSpec.protectedArtifactLocationId` |
| aiplatform.googleapis.com/CustomJob | `resource.jobSpec.pscInterfaceConfig.dnsPeeringConfigs.domain` |
| aiplatform.googleapis.com/CustomJob | `resource.jobSpec.pscInterfaceConfig.dnsPeeringConfigs.targetNetwork` |
| aiplatform.googleapis.com/CustomJob | `resource.jobSpec.pscInterfaceConfig.dnsPeeringConfigs.targetProject` |
| aiplatform.googleapis.com/CustomJob | `resource.jobSpec.pscInterfaceConfig.networkAttachment` |
| aiplatform.googleapis.com/CustomJob | `resource.jobSpec.reservedIpRanges` |
| aiplatform.googleapis.com/CustomJob | `resource.jobSpec.scheduling.disableRetries` |
| aiplatform.googleapis.com/CustomJob | `resource.jobSpec.scheduling.maxWaitDuration` |
| aiplatform.googleapis.com/CustomJob | `resource.jobSpec.scheduling.restartJobOnWorkerRestart` |
| aiplatform.googleapis.com/CustomJob | `resource.jobSpec.scheduling.strategy` |
| aiplatform.googleapis.com/CustomJob | `resource.jobSpec.scheduling.timeout` |
| aiplatform.googleapis.com/CustomJob | `resource.jobSpec.serviceAccount` |
| aiplatform.googleapis.com/CustomJob | `resource.jobSpec.tensorboard` |
| aiplatform.googleapis.com/CustomJob | `resource.jobSpec.workerPoolSpecs.containerSpec.args` |
| aiplatform.googleapis.com/CustomJob | `resource.jobSpec.workerPoolSpecs.containerSpec.command` |
| aiplatform.googleapis.com/CustomJob | `resource.jobSpec.workerPoolSpecs.containerSpec.imageUri` |
| aiplatform.googleapis.com/CustomJob | `resource.jobSpec.workerPoolSpecs.diskSpec.bootDiskSizeGb` |
| aiplatform.googleapis.com/CustomJob | `resource.jobSpec.workerPoolSpecs.diskSpec.bootDiskType` |
| aiplatform.googleapis.com/CustomJob | `resource.jobSpec.workerPoolSpecs.lustreMounts.filesystem` |
| aiplatform.googleapis.com/CustomJob | `resource.jobSpec.workerPoolSpecs.lustreMounts.instanceIp` |
| aiplatform.googleapis.com/CustomJob | `resource.jobSpec.workerPoolSpecs.lustreMounts.volumeHandle` |
| aiplatform.googleapis.com/CustomJob | `resource.jobSpec.workerPoolSpecs.machineSpec.acceleratorCount` |
| aiplatform.googleapis.com/CustomJob | `resource.jobSpec.workerPoolSpecs.machineSpec.acceleratorType` |
| aiplatform.googleapis.com/CustomJob | `resource.jobSpec.workerPoolSpecs.machineSpec.gpuPartitionSize` |
| aiplatform.googleapis.com/CustomJob | `resource.jobSpec.workerPoolSpecs.machineSpec.machineType` |
| aiplatform.googleapis.com/CustomJob | `resource.jobSpec.workerPoolSpecs.machineSpec.reservationAffinity.key` |
| aiplatform.googleapis.com/CustomJob | `resource.jobSpec.workerPoolSpecs.machineSpec.reservationAffinity.reservationAffinityType` |
| aiplatform.googleapis.com/CustomJob | `resource.jobSpec.workerPoolSpecs.machineSpec.reservationAffinity.values` |
| aiplatform.googleapis.com/CustomJob | `resource.jobSpec.workerPoolSpecs.machineSpec.tpuTopology` |
| aiplatform.googleapis.com/CustomJob | `resource.jobSpec.workerPoolSpecs.nfsMounts.mountPoint` |
| aiplatform.googleapis.com/CustomJob | `resource.jobSpec.workerPoolSpecs.nfsMounts.path` |
| aiplatform.googleapis.com/CustomJob | `resource.jobSpec.workerPoolSpecs.nfsMounts.server` |
| aiplatform.googleapis.com/CustomJob | `resource.jobSpec.workerPoolSpecs.pythonPackageSpec.args` |
| aiplatform.googleapis.com/CustomJob | `resource.jobSpec.workerPoolSpecs.pythonPackageSpec.executorImageUri` |
| aiplatform.googleapis.com/CustomJob | `resource.jobSpec.workerPoolSpecs.pythonPackageSpec.packageUris` |
| aiplatform.googleapis.com/CustomJob | `resource.jobSpec.workerPoolSpecs.pythonPackageSpec.pythonModule` |
| aiplatform.googleapis.com/CustomJob | `resource.jobSpec.workerPoolSpecs.replicaCount` |
| aiplatform.googleapis.com/HyperparameterTuningJob | `resource.displayName` |
| aiplatform.googleapis.com/HyperparameterTuningJob | `resource.encryptionSpec.kmsKeyName` |
| aiplatform.googleapis.com/HyperparameterTuningJob | `resource.maxFailedTrialCount` |
| aiplatform.googleapis.com/HyperparameterTuningJob | `resource.maxTrialCount` |
| aiplatform.googleapis.com/HyperparameterTuningJob | `resource.parallelTrialCount` |
| aiplatform.googleapis.com/HyperparameterTuningJob | `resource.studySpec.algorithm` |
| aiplatform.googleapis.com/HyperparameterTuningJob | `resource.studySpec.convexAutomatedStoppingSpec.learningRateParameterName` |
| aiplatform.googleapis.com/HyperparameterTuningJob | `resource.studySpec.convexAutomatedStoppingSpec.maxStepCount` |
| aiplatform.googleapis.com/HyperparameterTuningJob | `resource.studySpec.convexAutomatedStoppingSpec.minMeasurementCount` |
| aiplatform.googleapis.com/HyperparameterTuningJob | `resource.studySpec.convexAutomatedStoppingSpec.minStepCount` |
| aiplatform.googleapis.com/HyperparameterTuningJob | `resource.studySpec.convexAutomatedStoppingSpec.updateAllStoppedTrials` |
| aiplatform.googleapis.com/HyperparameterTuningJob | `resource.studySpec.convexAutomatedStoppingSpec.useElapsedDuration` |
| aiplatform.googleapis.com/HyperparameterTuningJob | `resource.studySpec.decayCurveStoppingSpec.useElapsedDuration` |
| aiplatform.googleapis.com/HyperparameterTuningJob | `resource.studySpec.measurementSelectionType` |
| aiplatform.googleapis.com/HyperparameterTuningJob | `resource.studySpec.medianAutomatedStoppingSpec.useElapsedDuration` |
| aiplatform.googleapis.com/HyperparameterTuningJob | `resource.studySpec.metrics.goal` |
| aiplatform.googleapis.com/HyperparameterTuningJob | `resource.studySpec.metrics.metricId` |
| aiplatform.googleapis.com/HyperparameterTuningJob | `resource.studySpec.metrics.safetyConfig.desiredMinSafeTrialsFraction` |
| aiplatform.googleapis.com/HyperparameterTuningJob | `resource.studySpec.metrics.safetyConfig.safetyThreshold` |
| aiplatform.googleapis.com/HyperparameterTuningJob | `resource.studySpec.observationNoise` |
| aiplatform.googleapis.com/HyperparameterTuningJob | `resource.studySpec.parameters.categoricalValueSpec.defaultValue` |
| aiplatform.googleapis.com/HyperparameterTuningJob | `resource.studySpec.parameters.categoricalValueSpec.values` |
| aiplatform.googleapis.com/HyperparameterTuningJob | `resource.studySpec.parameters.conditionalParameterSpecs.parentCategoricalValues.values` |
| aiplatform.googleapis.com/HyperparameterTuningJob | `resource.studySpec.parameters.conditionalParameterSpecs.parentDiscreteValues.values` |
| aiplatform.googleapis.com/HyperparameterTuningJob | `resource.studySpec.parameters.conditionalParameterSpecs.parentIntValues.values` |
| aiplatform.googleapis.com/HyperparameterTuningJob | `resource.studySpec.parameters.discreteValueSpec.defaultValue` |
| aiplatform.googleapis.com/HyperparameterTuningJob | `resource.studySpec.parameters.discreteValueSpec.values` |
| aiplatform.googleapis.com/HyperparameterTuningJob | `resource.studySpec.parameters.doubleValueSpec.defaultValue` |
| aiplatform.googleapis.com/HyperparameterTuningJob | `resource.studySpec.parameters.doubleValueSpec.maxValue` |
| aiplatform.googleapis.com/HyperparameterTuningJob | `resource.studySpec.parameters.doubleValueSpec.minValue` |
| aiplatform.googleapis.com/HyperparameterTuningJob | `resource.studySpec.parameters.integerValueSpec.defaultValue` |
| aiplatform.googleapis.com/HyperparameterTuningJob | `resource.studySpec.parameters.integerValueSpec.maxValue` |
| aiplatform.googleapis.com/HyperparameterTuningJob | `resource.studySpec.parameters.integerValueSpec.minValue` |
| aiplatform.googleapis.com/HyperparameterTuningJob | `resource.studySpec.parameters.parameterId` |
| aiplatform.googleapis.com/HyperparameterTuningJob | `resource.studySpec.parameters.scaleType` |
| aiplatform.googleapis.com/HyperparameterTuningJob | `resource.studySpec.studyStoppingConfig.maxDurationNoProgress` |
| aiplatform.googleapis.com/HyperparameterTuningJob | `resource.studySpec.studyStoppingConfig.maximumRuntimeConstraint.endTime` |
| aiplatform.googleapis.com/HyperparameterTuningJob | `resource.studySpec.studyStoppingConfig.maximumRuntimeConstraint.maxDuration` |
| aiplatform.googleapis.com/HyperparameterTuningJob | `resource.studySpec.studyStoppingConfig.maxNumTrials` |
| aiplatform.googleapis.com/HyperparameterTuningJob | `resource.studySpec.studyStoppingConfig.maxNumTrialsNoProgress` |
| aiplatform.googleapis.com/HyperparameterTuningJob | `resource.studySpec.studyStoppingConfig.minimumRuntimeConstraint.endTime` |
| aiplatform.googleapis.com/HyperparameterTuningJob | `resource.studySpec.studyStoppingConfig.minimumRuntimeConstraint.maxDuration` |
| aiplatform.googleapis.com/HyperparameterTuningJob | `resource.studySpec.studyStoppingConfig.minNumTrials` |
| aiplatform.googleapis.com/HyperparameterTuningJob | `resource.studySpec.studyStoppingConfig.shouldStopAsap` |
| aiplatform.googleapis.com/HyperparameterTuningJob | `resource.trialJobSpec.baseOutputDirectory.outputUriPrefix` |
| aiplatform.googleapis.com/HyperparameterTuningJob | `resource.trialJobSpec.enableDashboardAccess` |
| aiplatform.googleapis.com/HyperparameterTuningJob | `resource.trialJobSpec.enableWebAccess` |
| aiplatform.googleapis.com/HyperparameterTuningJob | `resource.trialJobSpec.experiment` |
| aiplatform.googleapis.com/HyperparameterTuningJob | `resource.trialJobSpec.experimentRun` |
| aiplatform.googleapis.com/HyperparameterTuningJob | `resource.trialJobSpec.models` |
| aiplatform.googleapis.com/HyperparameterTuningJob | `resource.trialJobSpec.network` |
| aiplatform.googleapis.com/HyperparameterTuningJob | `resource.trialJobSpec.persistentResourceId` |
| aiplatform.googleapis.com/HyperparameterTuningJob | `resource.trialJobSpec.protectedArtifactLocationId` |
| aiplatform.googleapis.com/HyperparameterTuningJob | `resource.trialJobSpec.pscInterfaceConfig.dnsPeeringConfigs.domain` |
| aiplatform.googleapis.com/HyperparameterTuningJob | `resource.trialJobSpec.pscInterfaceConfig.dnsPeeringConfigs.targetNetwork` |
| aiplatform.googleapis.com/HyperparameterTuningJob | `resource.trialJobSpec.pscInterfaceConfig.dnsPeeringConfigs.targetProject` |
| aiplatform.googleapis.com/HyperparameterTuningJob | `resource.trialJobSpec.pscInterfaceConfig.networkAttachment` |
| aiplatform.googleapis.com/HyperparameterTuningJob | `resource.trialJobSpec.reservedIpRanges` |
| aiplatform.googleapis.com/HyperparameterTuningJob | `resource.trialJobSpec.scheduling.disableRetries` |
| aiplatform.googleapis.com/HyperparameterTuningJob | `resource.trialJobSpec.scheduling.maxWaitDuration` |
| aiplatform.googleapis.com/HyperparameterTuningJob | `resource.trialJobSpec.scheduling.restartJobOnWorkerRestart` |
| aiplatform.googleapis.com/HyperparameterTuningJob | `resource.trialJobSpec.scheduling.strategy` |
| aiplatform.googleapis.com/HyperparameterTuningJob | `resource.trialJobSpec.scheduling.timeout` |
| aiplatform.googleapis.com/HyperparameterTuningJob | `resource.trialJobSpec.serviceAccount` |
| aiplatform.googleapis.com/HyperparameterTuningJob | `resource.trialJobSpec.tensorboard` |
| aiplatform.googleapis.com/HyperparameterTuningJob | `resource.trialJobSpec.workerPoolSpecs.containerSpec.args` |
| aiplatform.googleapis.com/HyperparameterTuningJob | `resource.trialJobSpec.workerPoolSpecs.containerSpec.command` |
| aiplatform.googleapis.com/HyperparameterTuningJob | `resource.trialJobSpec.workerPoolSpecs.containerSpec.imageUri` |
| aiplatform.googleapis.com/HyperparameterTuningJob | `resource.trialJobSpec.workerPoolSpecs.diskSpec.bootDiskSizeGb` |
| aiplatform.googleapis.com/HyperparameterTuningJob | `resource.trialJobSpec.workerPoolSpecs.diskSpec.bootDiskType` |
| aiplatform.googleapis.com/HyperparameterTuningJob | `resource.trialJobSpec.workerPoolSpecs.lustreMounts.filesystem` |
| aiplatform.googleapis.com/HyperparameterTuningJob | `resource.trialJobSpec.workerPoolSpecs.lustreMounts.instanceIp` |
| aiplatform.googleapis.com/HyperparameterTuningJob | `resource.trialJobSpec.workerPoolSpecs.lustreMounts.volumeHandle` |
| aiplatform.googleapis.com/HyperparameterTuningJob | `resource.trialJobSpec.workerPoolSpecs.machineSpec.acceleratorCount` |
| aiplatform.googleapis.com/HyperparameterTuningJob | `resource.trialJobSpec.workerPoolSpecs.machineSpec.acceleratorType` |
| aiplatform.googleapis.com/HyperparameterTuningJob | `resource.trialJobSpec.workerPoolSpecs.machineSpec.gpuPartitionSize` |
| aiplatform.googleapis.com/HyperparameterTuningJob | `resource.trialJobSpec.workerPoolSpecs.machineSpec.machineType` |
| aiplatform.googleapis.com/HyperparameterTuningJob | `resource.trialJobSpec.workerPoolSpecs.machineSpec.reservationAffinity.key` |
| aiplatform.googleapis.com/HyperparameterTuningJob | `resource.trialJobSpec.workerPoolSpecs.machineSpec.reservationAffinity.reservationAffinityType` |
| aiplatform.googleapis.com/HyperparameterTuningJob | `resource.trialJobSpec.workerPoolSpecs.machineSpec.reservationAffinity.values` |
| aiplatform.googleapis.com/HyperparameterTuningJob | `resource.trialJobSpec.workerPoolSpecs.machineSpec.tpuTopology` |
| aiplatform.googleapis.com/HyperparameterTuningJob | `resource.trialJobSpec.workerPoolSpecs.nfsMounts.mountPoint` |
| aiplatform.googleapis.com/HyperparameterTuningJob | `resource.trialJobSpec.workerPoolSpecs.nfsMounts.path` |
| aiplatform.googleapis.com/HyperparameterTuningJob | `resource.trialJobSpec.workerPoolSpecs.nfsMounts.server` |
| aiplatform.googleapis.com/HyperparameterTuningJob | `resource.trialJobSpec.workerPoolSpecs.pythonPackageSpec.args` |
| aiplatform.googleapis.com/HyperparameterTuningJob | `resource.trialJobSpec.workerPoolSpecs.pythonPackageSpec.executorImageUri` |
| aiplatform.googleapis.com/HyperparameterTuningJob | `resource.trialJobSpec.workerPoolSpecs.pythonPackageSpec.packageUris` |
| aiplatform.googleapis.com/HyperparameterTuningJob | `resource.trialJobSpec.workerPoolSpecs.pythonPackageSpec.pythonModule` |
| aiplatform.googleapis.com/HyperparameterTuningJob | `resource.trialJobSpec.workerPoolSpecs.replicaCount` |
| aiplatform.googleapis.com/NasJob | `resource.displayName` |
| aiplatform.googleapis.com/NasJob | `resource.encryptionSpec.kmsKeyName` |
| aiplatform.googleapis.com/NasJob | `resource.nasJobSpec.multiTrialAlgorithmSpec.metric.goal` |
| aiplatform.googleapis.com/NasJob | `resource.nasJobSpec.multiTrialAlgorithmSpec.metric.metricId` |
| aiplatform.googleapis.com/NasJob | `resource.nasJobSpec.multiTrialAlgorithmSpec.multiTrialAlgorithm` |
| aiplatform.googleapis.com/NasJob | `resource.nasJobSpec.multiTrialAlgorithmSpec.searchTrialSpec.maxFailedTrialCount` |
| aiplatform.googleapis.com/NasJob | `resource.nasJobSpec.multiTrialAlgorithmSpec.searchTrialSpec.maxParallelTrialCount` |
| aiplatform.googleapis.com/NasJob | `resource.nasJobSpec.multiTrialAlgorithmSpec.searchTrialSpec.maxTrialCount` |
| aiplatform.googleapis.com/NasJob | `resource.nasJobSpec.multiTrialAlgorithmSpec.searchTrialSpec.searchTrialJobSpec.baseOutputDirectory.outputUriPrefix` |
| aiplatform.googleapis.com/NasJob | `resource.nasJobSpec.multiTrialAlgorithmSpec.searchTrialSpec.searchTrialJobSpec.enableDashboardAccess` |
| aiplatform.googleapis.com/NasJob | `resource.nasJobSpec.multiTrialAlgorithmSpec.searchTrialSpec.searchTrialJobSpec.enableWebAccess` |
| aiplatform.googleapis.com/NasJob | `resource.nasJobSpec.multiTrialAlgorithmSpec.searchTrialSpec.searchTrialJobSpec.experiment` |
| aiplatform.googleapis.com/NasJob | `resource.nasJobSpec.multiTrialAlgorithmSpec.searchTrialSpec.searchTrialJobSpec.experimentRun` |
| aiplatform.googleapis.com/NasJob | `resource.nasJobSpec.multiTrialAlgorithmSpec.searchTrialSpec.searchTrialJobSpec.models` |
| aiplatform.googleapis.com/NasJob | `resource.nasJobSpec.multiTrialAlgorithmSpec.searchTrialSpec.searchTrialJobSpec.network` |
| aiplatform.googleapis.com/NasJob | `resource.nasJobSpec.multiTrialAlgorithmSpec.searchTrialSpec.searchTrialJobSpec.persistentResourceId` |
| aiplatform.googleapis.com/NasJob | `resource.nasJobSpec.multiTrialAlgorithmSpec.searchTrialSpec.searchTrialJobSpec.protectedArtifactLocationId` |
| aiplatform.googleapis.com/NasJob | `resource.nasJobSpec.multiTrialAlgorithmSpec.searchTrialSpec.searchTrialJobSpec.pscInterfaceConfig.dnsPeeringConfigs.domain` |
| aiplatform.googleapis.com/NasJob | `resource.nasJobSpec.multiTrialAlgorithmSpec.searchTrialSpec.searchTrialJobSpec.pscInterfaceConfig.dnsPeeringConfigs.targetNetwork` |
| aiplatform.googleapis.com/NasJob | `resource.nasJobSpec.multiTrialAlgorithmSpec.searchTrialSpec.searchTrialJobSpec.pscInterfaceConfig.dnsPeeringConfigs.targetProject` |
| aiplatform.googleapis.com/NasJob | `resource.nasJobSpec.multiTrialAlgorithmSpec.searchTrialSpec.searchTrialJobSpec.pscInterfaceConfig.networkAttachment` |
| aiplatform.googleapis.com/NasJob | `resource.nasJobSpec.multiTrialAlgorithmSpec.searchTrialSpec.searchTrialJobSpec.reservedIpRanges` |
| aiplatform.googleapis.com/NasJob | `resource.nasJobSpec.multiTrialAlgorithmSpec.searchTrialSpec.searchTrialJobSpec.scheduling.disableRetries` |
| aiplatform.googleapis.com/NasJob | `resource.nasJobSpec.multiTrialAlgorithmSpec.searchTrialSpec.searchTrialJobSpec.scheduling.maxWaitDuration` |
| aiplatform.googleapis.com/NasJob | `resource.nasJobSpec.multiTrialAlgorithmSpec.searchTrialSpec.searchTrialJobSpec.scheduling.restartJobOnWorkerRestart` |
| aiplatform.googleapis.com/NasJob | `resource.nasJobSpec.multiTrialAlgorithmSpec.searchTrialSpec.searchTrialJobSpec.scheduling.strategy` |
| aiplatform.googleapis.com/NasJob | `resource.nasJobSpec.multiTrialAlgorithmSpec.searchTrialSpec.searchTrialJobSpec.scheduling.timeout` |
| aiplatform.googleapis.com/NasJob | `resource.nasJobSpec.multiTrialAlgorithmSpec.searchTrialSpec.searchTrialJobSpec.serviceAccount` |
| aiplatform.googleapis.com/NasJob | `resource.nasJobSpec.multiTrialAlgorithmSpec.searchTrialSpec.searchTrialJobSpec.tensorboard` |
| aiplatform.googleapis.com/NasJob | `resource.nasJobSpec.multiTrialAlgorithmSpec.searchTrialSpec.searchTrialJobSpec.workerPoolSpecs.containerSpec.args` |
| aiplatform.googleapis.com/NasJob | `resource.nasJobSpec.multiTrialAlgorithmSpec.searchTrialSpec.searchTrialJobSpec.workerPoolSpecs.containerSpec.command` |
| aiplatform.googleapis.com/NasJob | `resource.nasJobSpec.multiTrialAlgorithmSpec.searchTrialSpec.searchTrialJobSpec.workerPoolSpecs.containerSpec.imageUri` |
| aiplatform.googleapis.com/NasJob | `resource.nasJobSpec.multiTrialAlgorithmSpec.searchTrialSpec.searchTrialJobSpec.workerPoolSpecs.diskSpec.bootDiskSizeGb` |
| aiplatform.googleapis.com/NasJob | `resource.nasJobSpec.multiTrialAlgorithmSpec.searchTrialSpec.searchTrialJobSpec.workerPoolSpecs.diskSpec.bootDiskType` |
| aiplatform.googleapis.com/NasJob | `resource.nasJobSpec.multiTrialAlgorithmSpec.searchTrialSpec.searchTrialJobSpec.workerPoolSpecs.lustreMounts.filesystem` |
| aiplatform.googleapis.com/NasJob | `resource.nasJobSpec.multiTrialAlgorithmSpec.searchTrialSpec.searchTrialJobSpec.workerPoolSpecs.lustreMounts.instanceIp` |
| aiplatform.googleapis.com/NasJob | `resource.nasJobSpec.multiTrialAlgorithmSpec.searchTrialSpec.searchTrialJobSpec.workerPoolSpecs.lustreMounts.volumeHandle` |
| aiplatform.googleapis.com/NasJob | `resource.nasJobSpec.multiTrialAlgorithmSpec.searchTrialSpec.searchTrialJobSpec.workerPoolSpecs.machineSpec.acceleratorCount` |
| aiplatform.googleapis.com/NasJob | `resource.nasJobSpec.multiTrialAlgorithmSpec.searchTrialSpec.searchTrialJobSpec.workerPoolSpecs.machineSpec.acceleratorType` |
| aiplatform.googleapis.com/NasJob | `resource.nasJobSpec.multiTrialAlgorithmSpec.searchTrialSpec.searchTrialJobSpec.workerPoolSpecs.machineSpec.gpuPartitionSize` |
| aiplatform.googleapis.com/NasJob | `resource.nasJobSpec.multiTrialAlgorithmSpec.searchTrialSpec.searchTrialJobSpec.workerPoolSpecs.machineSpec.machineType` |
| aiplatform.googleapis.com/NasJob | `resource.nasJobSpec.multiTrialAlgorithmSpec.searchTrialSpec.searchTrialJobSpec.workerPoolSpecs.machineSpec.reservationAffinity.key` |
| aiplatform.googleapis.com/NasJob | `resource.nasJobSpec.multiTrialAlgorithmSpec.searchTrialSpec.searchTrialJobSpec.workerPoolSpecs.machineSpec.reservationAffinity.reservationAffinityType` |
| aiplatform.googleapis.com/NasJob | `resource.nasJobSpec.multiTrialAlgorithmSpec.searchTrialSpec.searchTrialJobSpec.workerPoolSpecs.machineSpec.reservationAffinity.values` |
| aiplatform.googleapis.com/NasJob | `resource.nasJobSpec.multiTrialAlgorithmSpec.searchTrialSpec.searchTrialJobSpec.workerPoolSpecs.machineSpec.tpuTopology` |
| aiplatform.googleapis.com/NasJob | `resource.nasJobSpec.multiTrialAlgorithmSpec.searchTrialSpec.searchTrialJobSpec.workerPoolSpecs.nfsMounts.mountPoint` |
| aiplatform.googleapis.com/NasJob | `resource.nasJobSpec.multiTrialAlgorithmSpec.searchTrialSpec.searchTrialJobSpec.workerPoolSpecs.nfsMounts.path` |
| aiplatform.googleapis.com/NasJob | `resource.nasJobSpec.multiTrialAlgorithmSpec.searchTrialSpec.searchTrialJobSpec.workerPoolSpecs.nfsMounts.server` |
| aiplatform.googleapis.com/NasJob | `resource.nasJobSpec.multiTrialAlgorithmSpec.searchTrialSpec.searchTrialJobSpec.workerPoolSpecs.pythonPackageSpec.args` |
| aiplatform.googleapis.com/NasJob | `resource.nasJobSpec.multiTrialAlgorithmSpec.searchTrialSpec.searchTrialJobSpec.workerPoolSpecs.pythonPackageSpec.executorImageUri` |
| aiplatform.googleapis.com/NasJob | `resource.nasJobSpec.multiTrialAlgorithmSpec.searchTrialSpec.searchTrialJobSpec.workerPoolSpecs.pythonPackageSpec.packageUris` |
| aiplatform.googleapis.com/NasJob | `resource.nasJobSpec.multiTrialAlgorithmSpec.searchTrialSpec.searchTrialJobSpec.workerPoolSpecs.pythonPackageSpec.pythonModule` |
| aiplatform.googleapis.com/NasJob | `resource.nasJobSpec.multiTrialAlgorithmSpec.searchTrialSpec.searchTrialJobSpec.workerPoolSpecs.replicaCount` |
| aiplatform.googleapis.com/NasJob | `resource.nasJobSpec.multiTrialAlgorithmSpec.trainTrialSpec.frequency` |
| aiplatform.googleapis.com/NasJob | `resource.nasJobSpec.multiTrialAlgorithmSpec.trainTrialSpec.maxParallelTrialCount` |
| aiplatform.googleapis.com/NasJob | `resource.nasJobSpec.multiTrialAlgorithmSpec.trainTrialSpec.trainTrialJobSpec.baseOutputDirectory.outputUriPrefix` |
| aiplatform.googleapis.com/NasJob | `resource.nasJobSpec.multiTrialAlgorithmSpec.trainTrialSpec.trainTrialJobSpec.enableDashboardAccess` |
| aiplatform.googleapis.com/NasJob | `resource.nasJobSpec.multiTrialAlgorithmSpec.trainTrialSpec.trainTrialJobSpec.enableWebAccess` |
| aiplatform.googleapis.com/NasJob | `resource.nasJobSpec.multiTrialAlgorithmSpec.trainTrialSpec.trainTrialJobSpec.experiment` |
| aiplatform.googleapis.com/NasJob | `resource.nasJobSpec.multiTrialAlgorithmSpec.trainTrialSpec.trainTrialJobSpec.experimentRun` |
| aiplatform.googleapis.com/NasJob | `resource.nasJobSpec.multiTrialAlgorithmSpec.trainTrialSpec.trainTrialJobSpec.models` |
| aiplatform.googleapis.com/NasJob | `resource.nasJobSpec.multiTrialAlgorithmSpec.trainTrialSpec.trainTrialJobSpec.network` |
| aiplatform.googleapis.com/NasJob | `resource.nasJobSpec.multiTrialAlgorithmSpec.trainTrialSpec.trainTrialJobSpec.persistentResourceId` |
| aiplatform.googleapis.com/NasJob | `resource.nasJobSpec.multiTrialAlgorithmSpec.trainTrialSpec.trainTrialJobSpec.protectedArtifactLocationId` |
| aiplatform.googleapis.com/NasJob | `resource.nasJobSpec.multiTrialAlgorithmSpec.trainTrialSpec.trainTrialJobSpec.pscInterfaceConfig.dnsPeeringConfigs.domain` |
| aiplatform.googleapis.com/NasJob | `resource.nasJobSpec.multiTrialAlgorithmSpec.trainTrialSpec.trainTrialJobSpec.pscInterfaceConfig.dnsPeeringConfigs.targetNetwork` |
| aiplatform.googleapis.com/NasJob | `resource.nasJobSpec.multiTrialAlgorithmSpec.trainTrialSpec.trainTrialJobSpec.pscInterfaceConfig.dnsPeeringConfigs.targetProject` |
| aiplatform.googleapis.com/NasJob | `resource.nasJobSpec.multiTrialAlgorithmSpec.trainTrialSpec.trainTrialJobSpec.pscInterfaceConfig.networkAttachment` |
| aiplatform.googleapis.com/NasJob | `resource.nasJobSpec.multiTrialAlgorithmSpec.trainTrialSpec.trainTrialJobSpec.reservedIpRanges` |
| aiplatform.googleapis.com/NasJob | `resource.nasJobSpec.multiTrialAlgorithmSpec.trainTrialSpec.trainTrialJobSpec.scheduling.disableRetries` |
| aiplatform.googleapis.com/NasJob | `resource.nasJobSpec.multiTrialAlgorithmSpec.trainTrialSpec.trainTrialJobSpec.scheduling.maxWaitDuration` |
| aiplatform.googleapis.com/NasJob | `resource.nasJobSpec.multiTrialAlgorithmSpec.trainTrialSpec.trainTrialJobSpec.scheduling.restartJobOnWorkerRestart` |
| aiplatform.googleapis.com/NasJob | `resource.nasJobSpec.multiTrialAlgorithmSpec.trainTrialSpec.trainTrialJobSpec.scheduling.strategy` |
| aiplatform.googleapis.com/NasJob | `resource.nasJobSpec.multiTrialAlgorithmSpec.trainTrialSpec.trainTrialJobSpec.scheduling.timeout` |
| aiplatform.googleapis.com/NasJob | `resource.nasJobSpec.multiTrialAlgorithmSpec.trainTrialSpec.trainTrialJobSpec.serviceAccount` |
| aiplatform.googleapis.com/NasJob | `resource.nasJobSpec.multiTrialAlgorithmSpec.trainTrialSpec.trainTrialJobSpec.tensorboard` |
| aiplatform.googleapis.com/NasJob | `resource.nasJobSpec.multiTrialAlgorithmSpec.trainTrialSpec.trainTrialJobSpec.workerPoolSpecs.containerSpec.args` |
| aiplatform.googleapis.com/NasJob | `resource.nasJobSpec.multiTrialAlgorithmSpec.trainTrialSpec.trainTrialJobSpec.workerPoolSpecs.containerSpec.command` |
| aiplatform.googleapis.com/NasJob | `resource.nasJobSpec.multiTrialAlgorithmSpec.trainTrialSpec.trainTrialJobSpec.workerPoolSpecs.containerSpec.imageUri` |
| aiplatform.googleapis.com/NasJob | `resource.nasJobSpec.multiTrialAlgorithmSpec.trainTrialSpec.trainTrialJobSpec.workerPoolSpecs.diskSpec.bootDiskSizeGb` |
| aiplatform.googleapis.com/NasJob | `resource.nasJobSpec.multiTrialAlgorithmSpec.trainTrialSpec.trainTrialJobSpec.workerPoolSpecs.diskSpec.bootDiskType` |
| aiplatform.googleapis.com/NasJob | `resource.nasJobSpec.multiTrialAlgorithmSpec.trainTrialSpec.trainTrialJobSpec.workerPoolSpecs.lustreMounts.filesystem` |
| aiplatform.googleapis.com/NasJob | `resource.nasJobSpec.multiTrialAlgorithmSpec.trainTrialSpec.trainTrialJobSpec.workerPoolSpecs.lustreMounts.instanceIp` |
| aiplatform.googleapis.com/NasJob | `resource.nasJobSpec.multiTrialAlgorithmSpec.trainTrialSpec.trainTrialJobSpec.workerPoolSpecs.lustreMounts.volumeHandle` |
| aiplatform.googleapis.com/NasJob | `resource.nasJobSpec.multiTrialAlgorithmSpec.trainTrialSpec.trainTrialJobSpec.workerPoolSpecs.machineSpec.acceleratorCount` |
| aiplatform.googleapis.com/NasJob | `resource.nasJobSpec.multiTrialAlgorithmSpec.trainTrialSpec.trainTrialJobSpec.workerPoolSpecs.machineSpec.acceleratorType` |
| aiplatform.googleapis.com/NasJob | `resource.nasJobSpec.multiTrialAlgorithmSpec.trainTrialSpec.trainTrialJobSpec.workerPoolSpecs.machineSpec.gpuPartitionSize` |
| aiplatform.googleapis.com/NasJob | `resource.nasJobSpec.multiTrialAlgorithmSpec.trainTrialSpec.trainTrialJobSpec.workerPoolSpecs.machineSpec.machineType` |
| aiplatform.googleapis.com/NasJob | `resource.nasJobSpec.multiTrialAlgorithmSpec.trainTrialSpec.trainTrialJobSpec.workerPoolSpecs.machineSpec.reservationAffinity.key` |
| aiplatform.googleapis.com/NasJob | `resource.nasJobSpec.multiTrialAlgorithmSpec.trainTrialSpec.trainTrialJobSpec.workerPoolSpecs.machineSpec.reservationAffinity.reservationAffinityType` |
| aiplatform.googleapis.com/NasJob | `resource.nasJobSpec.multiTrialAlgorithmSpec.trainTrialSpec.trainTrialJobSpec.workerPoolSpecs.machineSpec.reservationAffinity.values` |
| aiplatform.googleapis.com/NasJob | `resource.nasJobSpec.multiTrialAlgorithmSpec.trainTrialSpec.trainTrialJobSpec.workerPoolSpecs.machineSpec.tpuTopology` |
| aiplatform.googleapis.com/NasJob | `resource.nasJobSpec.multiTrialAlgorithmSpec.trainTrialSpec.trainTrialJobSpec.workerPoolSpecs.nfsMounts.mountPoint` |
| aiplatform.googleapis.com/NasJob | `resource.nasJobSpec.multiTrialAlgorithmSpec.trainTrialSpec.trainTrialJobSpec.workerPoolSpecs.nfsMounts.path` |
| aiplatform.googleapis.com/NasJob | `resource.nasJobSpec.multiTrialAlgorithmSpec.trainTrialSpec.trainTrialJobSpec.workerPoolSpecs.nfsMounts.server` |
| aiplatform.googleapis.com/NasJob | `resource.nasJobSpec.multiTrialAlgorithmSpec.trainTrialSpec.trainTrialJobSpec.workerPoolSpecs.pythonPackageSpec.args` |
| aiplatform.googleapis.com/NasJob | `resource.nasJobSpec.multiTrialAlgorithmSpec.trainTrialSpec.trainTrialJobSpec.workerPoolSpecs.pythonPackageSpec.executorImageUri` |
| aiplatform.googleapis.com/NasJob | `resource.nasJobSpec.multiTrialAlgorithmSpec.trainTrialSpec.trainTrialJobSpec.workerPoolSpecs.pythonPackageSpec.packageUris` |
| aiplatform.googleapis.com/NasJob | `resource.nasJobSpec.multiTrialAlgorithmSpec.trainTrialSpec.trainTrialJobSpec.workerPoolSpecs.pythonPackageSpec.pythonModule` |
| aiplatform.googleapis.com/NasJob | `resource.nasJobSpec.multiTrialAlgorithmSpec.trainTrialSpec.trainTrialJobSpec.workerPoolSpecs.replicaCount` |
| aiplatform.googleapis.com/NasJob | `resource.nasJobSpec.resumeNasJobId` |
| aiplatform.googleapis.com/NasJob | `resource.nasJobSpec.searchSpaceSpec` |

<br />

## 設定自訂限制條件

自訂限制條件是在 YAML 檔案中，依據您要強制執行組織政策的服務所支援的資源、方法、條件與動作來定義。自訂限制條件的條件是使用
[Common Expression Language (CEL)](https://github.com/google/cel-spec/blob/master/doc/intro.md) 來定義。如需瞭解如何使用 CEL 在自訂限制條件中建構條件，請參閱
[建立與管理自訂限制條件](https://docs.cloud.google.com/organization-policy/create-custom-constraints.md.txt#common_expression_language)中的 CEL 一節。

### 控制台


如要建立自訂限制條件，請執行下列操作：

1. 在 Google Cloud 控制台中，前往「**組織政策**」頁面。

   [前往「組織政策」](https://console.cloud.google.com/iam-admin/orgpolicies)
2. 從專案挑選器中，選取您要設定組織政策的專案。
3. 按一下「**自訂限制條件**」。
4. 在「**顯示名稱**」方塊中，輸入限制條件的人類可讀名稱。此名稱會用於錯誤訊息中，也可用於識別與除錯。請勿在顯示名稱中使用個人識別資訊 (PII) 或敏感資料，因為此名稱可能會顯示在錯誤訊息中。此欄位最多可包含 200 個字元。
5. 在「**限制條件 ID**」方塊中，輸入您要為新自訂限制條件使用的 ID。自訂限制條件只能包含字母（包括大小寫）或數字，例如 `custom.restrictMachineType`。此欄位最多可包含 70 個字元，不含前置字串（`custom.`），例如 `organizations/123456789/customConstraints/custom`。請勿在限制條件 ID 中包含 PII 或敏感資料，因為它可能會顯示在錯誤訊息中。
6. 在「**說明**」方塊中，輸入限制條件的人類可讀說明。當違反政策時，此說明會用做錯誤訊息。請加入違反政策的原因與解決方式等詳細資訊。請勿在說明中包含 PII 或敏感資料，因為它可能會顯示在錯誤訊息中。此欄位最多可包含 2000 個字元。
7. 在「**資源類型**」方塊中，選取包含您要限制的物件與欄位的 Google Cloud REST 資源名稱，例如 `container.googleapis.com/Cluster`。大多數資源類型最多支援 20 個自訂限制條件。如果您嘗試建立更多自訂限制條件，操作會失敗。
8. 在「**強制執行方法**」下方，選取要在 REST `CREATE` 方法上強制執行限制條件，或同時在 `CREATE` 與 `UPDATE` 方法上強制執行。如果您對違反限制條件的資源使用 `UPDATE` 方法強制執行限制條件，除非變更能解決違規問題，否則該資源的變更會遭到組織政策封鎖。
9. 如要查看每個服務支援的方法，請在[支援自訂限制條件的服務](https://docs.cloud.google.com/organization-policy/reference/custom-constraint-supported-services.md.txt)中找到該服務。
10. 如要定義條件，請按一下「**編輯條件**」。
    1. 在「**新增條件**」面板中，建立參照受支援服務資源的 CEL 條件，例如 `resource.autopilot.enabled == false`。此欄位最多可包含 1,500 個字元。如需瞭解 CEL 的用法，請參閱 [Common Expression Language](https://docs.cloud.google.com/resource-manager/docs/organization-policy/creating-managing-custom-constraints#common_expression_language)。如需瞭解可在自訂限制條件中使用的服務資源，請參閱[自訂限制條件支援的服務](https://docs.cloud.google.com/resource-manager/docs/organization-policy/custom-constraint-supported-services)。
    2. 按一下「**儲存**」。
11. 在「**動作**」下方，選取條件成立時要允許或拒絕已評估的方法。
12. 拒絕動作表示，如果條件評估為 true，建立或更新資源的操作會遭到封鎖。
13. 允許動作表示，只有在條件評估為 true 時，才允許建立或更新資源的操作。除了條件中明確列出的情況之外，其他所有情況都會遭到封鎖。
14. 按一下「**建立限制條件**」。
15. 在每個欄位都輸入值後，此自訂限制條件的對等 YAML 設定會顯示在右側。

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
2. 請替換下列項目：
   - `ORGANIZATION_ID`：您的組織 ID，例如 `123456789`。
   - `CONSTRAINT_NAME`：您要為新自訂限制條件使用的名稱。自訂限制條件只能包含字母（包括大小寫）或數字，例如 `custom.restrictMachineType`。此欄位最多可包含 70 個字元，不含前置字串（`custom.`）--- 例如 `organizations/123456789/customConstraints/custom`。請勿在限制條件 ID 中包含 PII 或敏感資料，因為它可能會顯示在錯誤訊息中。
   - `RESOURCE_NAME`：包含您要限制的物件與欄位的 Google Cloud 資源的完整名稱。例如 `aiplatform.googleapis.com/CustomJob`。大多數資源類型最多支援 20 個自訂限制條件。如果您嘗試建立更多自訂限制條件，操作會失敗。
   - `methodTypes`：強制執行限制條件的 REST 方法。可以是 `CREATE`，或同時為 `CREATE` 與 `UPDATE`。如果您對違反限制條件的資源使用 `UPDATE` 方法強制執行限制條件，除非變更能解決違規問題，否則該資源的變更會遭到組織政策封鎖。
   - 如要查看每個服務支援的方法，請在[支援自訂限制條件的服務](https://docs.cloud.google.com/organization-policy/reference/custom-constraint-supported-services.md.txt)中找到該服務。
   - `CONDITION`：針對受支援服務資源的表示法所撰寫的 [CEL 條件](https://docs.cloud.google.com/resource-manager/docs/organization-policy/creating-managing-custom-constraints#common_expression_language)。此欄位最多可包含 1,500 個字元。例如 `"resource.jobSpec.workerPoolSpecs.exists(spec, spec.machineSpec.machineType != \"n1-standard-4\")"`。
   - 如需瞭解可供撰寫條件的資源，請參閱[支援的資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/custom-constraints.md.txt#supported_resources)。
   - `ACTION`：如果滿足 `condition`，要採取的動作。可能的值為 `ALLOW` 與 `DENY`。
   - 允許動作表示，如果條件評估為 true，則允許建立或更新資源的操作。這也表示，除了條件中明確列出的情況之外，其他所有情況都會遭到封鎖。
   - 拒絕動作表示，如果條件評估為 true，則封鎖建立或更新資源的操作。
   - `DISPLAY_NAME`：限制條件的人類可讀名稱。此名稱會用於錯誤訊息中，也可用於識別與除錯。請勿在顯示名稱中使用 PII 或敏感資料，因為此名稱可能會顯示在錯誤訊息中。此欄位最多可包含 200 個字元。
   - `DESCRIPTION`：當違反政策時，要顯示為錯誤訊息的限制條件的人類友善說明。此欄位最多可包含 2000 個字元。
3. 為新的自訂限制條件建立 YAML 檔案後，必須加以設定，才能在組織的組織政策中使用。如要設定自訂限制條件，請使用 [`gcloud org-policies set-custom-constraint`](https://docs.cloud.google.com/sdk/gcloud/reference/org-policies/set-custom-constraint) 指令：

```bash
gcloud org-policies set-custom-constraint CONSTRAINT_PATH
```
4. 請將 `CONSTRAINT_PATH` 替換為自訂限制條件檔案的完整路徑。例如 `/home/user/customconstraint.yaml`。
5. 此操作完成後，您的自訂限制條件便可做為組織政策，在 Google Cloud 組織政策清單中使用。
6. 如要確認自訂限制條件存在，請使用 [`gcloud org-policies list-custom-constraints`](https://docs.cloud.google.com/sdk/gcloud/reference/org-policies/list-custom-constraints) 指令：

```bash
gcloud org-policies list-custom-constraints --organization=ORGANIZATION_ID
```
7. 請將 `ORGANIZATION_ID` 替換為組織資源的 ID。
8. 如需瞭解詳情，請參閱[查看組織政策](https://docs.cloud.google.com/resource-manager/docs/organization-policy/creating-managing-policies#viewing_organization_policies)。

## 強制執行自訂組織政策

您可以建立參照限制條件的組織政策，並將該組織政策套用至 Google Cloud 資源，以強制執行限制條件。

### 控制台

1. 在 Google Cloud 控制台中，前往「**組織政策**」頁面。

   [前往「組織政策」](https://console.cloud.google.com/iam-admin/orgpolicies)
2. 從專案挑選器中，選取您要設定組織政策的專案。
3. 從「**組織政策**」頁面上的清單中，選取您的限制條件，以查看該限制條件的「**政策詳細資料**」頁面。
4. 如要為此資源設定組織政策，請按一下「**管理政策**」。
5. 在「**編輯政策**」頁面上，選取「**覆寫父項政策**」。
6. 按一下「**新增規則**」。
7. 在「**強制執行**」區段中，選取是否強制執行此組織政策。
8. 選用：如果要讓組織政策以標記為條件，請按一下「**新增條件**」。請注意，如果您在組織政策中新增條件式規則，必須至少新增一條無條件規則，否則政策無法儲存。如需瞭解詳情，請參閱[使用標記設定組織政策範圍](https://docs.cloud.google.com/organization-policy/scope-policies.md.txt)。
9. 按一下「**測試變更**」，以模擬組織政策的效果。如需瞭解詳情，請參閱[使用 Policy Simulator 測試組織政策變更](https://docs.cloud.google.com/policy-intelligence/docs/test-organization-policies.md.txt)。
10. 如要在試運行模式中強制執行組織政策，請按一下「**設定試運行政策**」。如需瞭解詳情，請參閱[測試組織政策](https://docs.cloud.google.com/organization-policy/test-policies.md.txt)。
11. 在確認試運行模式中的組織政策如預期運作後，請按一下「**設定政策**」以設定正式政策。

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
2. 請替換下列項目：
   - `PROJECT_ID`：您要強制執行限制條件的專案。
   - `CONSTRAINT_NAME`：您為自訂限制條件定義的名稱。例如 `custom.restrictMachineType`。
3. 如要在[試運行模式](https://docs.cloud.google.com/organization-policy/test-policies.md.txt)中強制執行組織政策，請使用 `dryRunSpec` 旗標執行下列指令：

```bash
gcloud org-policies set-policy POLICY_PATH --update-mask=dryRunSpec
```
4. 請將 `POLICY_PATH` 替換為組織政策 YAML 檔案的完整路徑。政策最多需要 15 分鐘才會生效。
5. 在確認試運行模式中的組織政策如預期運作後，請使用 `org-policies set-policy` 指令與 `spec` 旗標設定正式政策：

```bash
gcloud org-policies set-policy POLICY_PATH --update-mask=spec
```
6. 請將 `POLICY_PATH` 替換為組織政策 YAML 檔案的完整路徑。政策最多需要 15 分鐘才會生效。

## 測試自訂組織政策


下列範例會建立自訂限制條件與政策，以限制機器類型。

在開始之前，您必須知道下列資訊：

- 您的組織 ID
- 專案 ID

### 建立限制條件

1. 將下列檔案儲存為 `constraint-custom-job.yaml`：

   ```yaml
   name: organizations/ORGANIZATION_ID/customConstraints/custom.restrictMachineType
   resourceTypes:
   - aiplatform.googleapis.com/CustomJob
   methodTypes:
   - CREATE
   condition: "resource.jobSpec.workerPoolSpecs.exists(spec, spec.machineSpec.machineType != \"n1-standard-4\")"
   actionType: DENY
   displayName: Restrict machine type custom training jobs
   description: All new custom training jobs must use n1-standard-4 machines.
   ```

   這會定義一個限制條件：每個新的無伺服器訓練工作都必須使用 `n1-standard-4` 機器類型。如果無伺服器訓練工作未使用此機器類型，則會拒絕建立該工作。
2. 套用限制條件：

   ```bash
   gcloud org-policies set-custom-constraint ~/constraint-custom-job.yaml
   ```
3. 確認限制條件存在：

   ```bash
   gcloud org-policies list-custom-constraints --organization=ORGANIZATION_ID
   ```

   輸出內容類似下列：

       CUSTOM_CONSTRAINT                            ACTION_TYPE  METHOD_TYPES   RESOURCE_TYPES                                     DISPLAY_NAME
       custom.restrictMachineType                   DENY         CREATE         aiplatform.googleapis.com/CustomJob                Restrict machine type custom training jobs
       ...

### 建立政策

1. 將下列檔案儲存為 `policy-deny-custom-job.yaml`：

   ```yaml
   name: projects/PROJECT_ID/policies/custom.restrictMachineType
   spec:
     rules:
     - enforce: true
   ```

   請將 `PROJECT_ID` 替換為您的專案 ID。
2. 套用政策：

   ```bash
   gcloud org-policies set-policy ~/policy-deny-custom-job.yaml
   ```
3. 確認政策存在：

   ```bash
   gcloud org-policies list --project=PROJECT_ID
   ```

   輸出內容類似下列：

       CONSTRAINT                          LIST_POLICY  BOOLEAN_POLICY        ETAG
       custom.restrictMachineType          -            SET                   CLj9zMIGEIiS3K4D-

套用政策後，請等待約兩分鐘，Google Cloud 才會開始強制執行政策。

### 測試政策

嘗試建立使用受限制機器類型的無伺服器訓練工作：

```bash
gcloud ai custom-jobs create \
  --region=LOCATION \
  --display-name=JOB_NAME \
  --worker-pool-spec=machine-type=n1-standard-8,replica-count=REPLICA_COUNT,container-image-uri=CUSTOM_CONTAINER_IMAGE_URI
```

輸出內容如下：

    Operation denied by org policy on resource 'projects/PROJECT_ID/locations/LOCATION': ["customConstraints/custom.restrictMachineType": "All new custom training jobs must use n1-standard-4 machines."]

## 常見使用情境的自訂組織政策範例

此表格提供一些常見自訂限制條件的語法範例。

| 說明 | 限制條件語法 |
|---|---|
| 限制 Agent Platform 自訂訓練工作的機器類型 | ```yaml name: organizations/ORGANIZATION_ID/customConstraints/custom.restrictMachineType resourceTypes: - aiplatform.googleapis.com/CustomJob methodTypes: - CREATE condition: "resource.jobSpec.workerPoolSpecs.exists(spec, spec.machineSpec.machineType != "n1-standard-4")" actionType: DENY displayName: Restrict machine type custom training jobs description: All new custom training jobs must use n1-standard-4 machines. ``` |

## 後續步驟

- 進一步瞭解 [Organization Policy Service](https://docs.cloud.google.com/organization-policy/overview.md.txt)。
- 進一步瞭解如何[建立與管理組織政策](https://docs.cloud.google.com/organization-policy/create-organization-policies.md.txt)。
- 查看受管理的[組織政策限制條件](https://docs.cloud.google.com/organization-policy/reference/org-policy-constraints.md.txt)完整清單。
