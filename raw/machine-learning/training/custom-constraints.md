<br />

This page shows you how to use Organization Policy Service custom constraints to restrict
specific operations on the following Google Cloud resources:

- `aiplatform.googleapis.com/CustomJob`
- `aiplatform.googleapis.com/HyperparameterTuningJob`
- `aiplatform.googleapis.com/NasJob`

To learn more about Organization Policy, see
[Custom organization policies](https://docs.cloud.google.com/organization-policy/overview.md.txt#custom-organization-policies).

## About organization policies and constraints

The Google Cloud Organization Policy Service gives you centralized, programmatic
control over your organization's resources. As the
[organization policy administrator](https://docs.cloud.google.com/iam/docs/roles-permissions/orgpolicy.md.txt#orgpolicy.policyAdmin), you can define an organization
policy, which is a set of restrictions called *constraints* that apply to
Google Cloud resources and descendants of those resources in the
[Google Cloud resource hierarchy](https://docs.cloud.google.com/resource-manager/docs/cloud-platform-resource-hierarchy.md.txt). You can enforce organization
policies at the organization, folder, or project level.

Organization Policy provides built-in [managed constraints](https://docs.cloud.google.com/organization-policy/reference/org-policy-constraints.md.txt)
for various Google Cloud services. However, if you want more granular,
customizable control over the specific fields that are restricted in your
organization policies, you can also create *custom constraints* and use those
custom constraints in an organization policy.

### Policy inheritance

By default, organization policies are inherited by the descendants of the
resources on which you enforce the policy. For example, if you enforce a policy
on a folder, Google Cloud enforces the policy on all projects in the
folder. To learn more about this behavior and how to change it, refer to
[Hierarchy evaluation rules](https://docs.cloud.google.com/organization-policy/hierarchy-evaluation.md.txt#disallow_inheritance).

### Benefits


You can use custom organization policies to allow or deny specific values
for Agent Platform training resources. For example, if a request to create
a Gemini Enterprise Agent Platform serverless training job fails to satisfy custom constraint
validation as set by your organization policy, the request fails
and an error is returned to the caller.

## Limitations


Like all organization policy constraints, policy changes don't apply
retroactively to existing resources.

- A new policy doesn't impact existing resource configurations.
- An existing resource configuration remains valid, unless you change a value in its configuration from a compliant to a non-compliant value.

## Before you begin

1. Ensure that you know your [organization ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-organization.md.txt#retrieving_your_organization_id).

### Required roles


To get the permissions that
you need to manage custom organization policies,

ask your administrator to grant you the
[Organization Policy Administrator](https://docs.cloud.google.com/iam/docs/roles-permissions/orgpolicy.md.txt#orgpolicy.policyAdmin) (`roles/orgpolicy.policyAdmin`) IAM role on the organization resource.


For more information about granting roles, see [Manage access to projects, folders, and organizations](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access.md.txt).


You might also be able to get
the required permissions through [custom
roles](https://docs.cloud.google.com/iam/docs/creating-custom-roles) or other [predefined
roles](https://docs.cloud.google.com/iam/docs/roles-overview#predefined).

## Gemini Enterprise Agent Platform supported resources

The following table lists the Gemini Enterprise Agent Platform resources that you can reference in custom constraints.


| Resource | Field |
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

## Set up a custom constraint

A custom constraint is defined in a YAML file by the resources, methods,
conditions, and actions that are supported by the service on which you are
enforcing the organization policy. Conditions for your custom constraints are
defined using
[Common Expression Language (CEL)](https://github.com/google/cel-spec/blob/master/doc/intro.md). For more information about how to build
conditions in custom constraints using CEL, see the CEL section of
[Creating and managing custom constraints](https://docs.cloud.google.com/organization-policy/create-custom-constraints.md.txt#common_expression_language).

### Console


To create a custom constraint, do the following:

1. In the Google Cloud console, go to the **Organization policies** page.

   [Go to Organization policies](https://console.cloud.google.com/iam-admin/orgpolicies)
2. From the project picker, select the project that you want to set the organization policy for.
3. Click **Custom constraint**.
4. In the **Display name** box, enter a human-readable name for the constraint. This name is used in error messages and can be used for identification and debugging. Don't use personally identifiable information (PII) or sensitive data in display names because this name could be exposed in error messages. This field can contain up to 200 characters.
5. In the **Constraint ID** box, enter the ID that you want for your new custom constraint. A custom constraint can only contain letters (including upper and lowercase) or numbers, for example `custom.restrictMachineType`. This field can contain up to 70 characters, not counting the prefix (`custom.`), for example, `organizations/123456789/customConstraints/custom`. Don't include PII or sensitive data in your constraint ID, because it could be exposed in error messages.
6. In the **Description** box, enter a human-readable description of the constraint. This description is used as an error message when the policy is violated. Include details about why the policy violation occurred and how to resolve the policy violation. Don't include PII or sensitive data in your description, because it could be exposed in error messages. This field can contain up to 2000 characters.
7. In the **Resource type** box, select the name of the Google Cloud REST resource containing the object and field that you want to restrict---for example, `container.googleapis.com/Cluster`. Most resource types support up to 20 custom constraints. If you attempt to create more custom constraints, the operation fails.
8. Under **Enforcement method** , select whether to enforce the constraint on a REST `CREATE` method or both `CREATE` and `UPDATE` methods. If you enforce the constraint with the `UPDATE` method on a resource that violates the constraint, changes to that resource are blocked by the organization policy unless the change resolves the violation.
9. To see supported methods for each service, find the service in [Services that support custom constraints](https://docs.cloud.google.com/organization-policy/reference/custom-constraint-supported-services.md.txt).
10. To define a condition, click **Edit condition**.
    1. In the **Add condition** panel, create a CEL condition that refers to a supported service resource, for example, `resource.autopilot.enabled == false`. This field can contain up to 1,500 characters. For details about CEL usage, see [Common Expression Language](https://docs.cloud.google.com/resource-manager/docs/organization-policy/creating-managing-custom-constraints#common_expression_language). For more information about the service resources you can use in your custom constraints, see [Custom constraint supported services](https://docs.cloud.google.com/resource-manager/docs/organization-policy/custom-constraint-supported-services).
    2. Click **Save**.
11. Under **Action**, select whether to allow or deny the evaluated method if the condition is met.
12. The deny action means that the operation to create or update the resource is blocked if the condition evaluates to true.
13. The allow action means that the operation to create or update the resource is permitted only if the condition evaluates to true. Every other case except those explicitly listed in the condition is blocked.
14. Click **Create constraint**.
15. When you have entered a value into each field, the equivalent YAML configuration for this custom constraint appears on the right.

### gcloud

1. To create a custom constraint, create a YAML file using the following format:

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
2. Replace the following:
   - `ORGANIZATION_ID`: your organization ID, such as `123456789`.
   - `CONSTRAINT_NAME`: the name that you want for your new custom constraint. A custom constraint can only contain letters (including upper and lowercase) or numbers, for example, `custom.restrictMachineType`. This field can contain up to 70 characters, not counting the prefix (`custom.`)--- for example, `organizations/123456789/customConstraints/custom`. Don't include PII or sensitive data in your constraint ID, because it could be exposed in error messages.
   - `RESOURCE_NAME`: the fully qualified name of the Google Cloud resource containing the object and field that you want to restrict. For example, `aiplatform.googleapis.com/CustomJob`. Most resource types support up to 20 custom constraints. If you attempt to create more custom constraints, the operation fails.
   - `methodTypes`: the REST methods that the constraint is enforced on. Can be `CREATE` or both `CREATE` and `UPDATE`. If you enforce the constraint with the `UPDATE` method on a resource that violates the constraint, changes to that resource are blocked by the organization policy unless the change resolves the violation.
   - To see the supported methods for each service, find the service in [Services that support custom constraints](https://docs.cloud.google.com/organization-policy/reference/custom-constraint-supported-services.md.txt).
   - `CONDITION`: a [CEL condition](https://docs.cloud.google.com/resource-manager/docs/organization-policy/creating-managing-custom-constraints#common_expression_language) that is written against a representation of a supported service resource. This field can contain up to 1,500 characters. For example, `"resource.jobSpec.workerPoolSpecs.exists(spec, spec.machineSpec.machineType != \"n1-standard-4\")"`.
   - For more information about the resources available to write conditions against, see [Supported resources](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/custom-constraints.md.txt#supported_resources).
   - `ACTION`: the action to take if the `condition` is met. Possible values are `ALLOW` and `DENY`.
   - The allow action means that if the condition evaluates to true, the operation to create or update the resource is permitted. This also means that every other case except the one explicitly listed in the condition is blocked.
   - The deny action means that if the condition evaluates to true, the operation to create or update the resource is blocked.
   - `DISPLAY_NAME`: a human-readable name for the constraint. This name is used in error messages and can be used for identification and debugging. Don't use PII or sensitive data in display names because this name could be exposed in error messages. This field can contain up to 200 characters.
   - `DESCRIPTION`: a human-friendly description of the constraint to display as an error message when the policy is violated. This field can contain up to 2000 characters.
3. After you have created the YAML file for a new custom constraint, you must set it up to make it available for organization policies in your organization. To set up a custom constraint, use the [`gcloud org-policies set-custom-constraint`](https://docs.cloud.google.com/sdk/gcloud/reference/org-policies/set-custom-constraint) command:

```bash
gcloud org-policies set-custom-constraint CONSTRAINT_PATH
```
4. Replace `CONSTRAINT_PATH` with the full path to your custom constraint file. For example, `/home/user/customconstraint.yaml`.
5. After this operation is complete, your custom constraints are available as organization policies in your list of Google Cloud organization policies.
6. To verify that the custom constraint exists, use the [`gcloud org-policies list-custom-constraints`](https://docs.cloud.google.com/sdk/gcloud/reference/org-policies/list-custom-constraints) command:

```bash
gcloud org-policies list-custom-constraints --organization=ORGANIZATION_ID
```
7. Replace `ORGANIZATION_ID` with the ID of your organization resource.
8. For more information, see [Viewing organization policies](https://docs.cloud.google.com/resource-manager/docs/organization-policy/creating-managing-policies#viewing_organization_policies).

## Enforce a custom organization policy

You can enforce a constraint by creating an organization policy that references it, and then applying that organization policy to a Google Cloud resource.

### Console

1. In the Google Cloud console, go to the **Organization policies** page.

   [Go to Organization policies](https://console.cloud.google.com/iam-admin/orgpolicies)
2. From the project picker, select the project that you want to set the organization policy for.
3. From the list on the **Organization policies** page, select your constraint to view the **Policy details** page for that constraint.
4. To configure the organization policy for this resource, click **Manage policy**.
5. On the **Edit policy** page, select **Override parent's policy**.
6. Click **Add a rule**.
7. In the **Enforcement** section, select whether this organization policy is enforced or not.
8. Optional: To make the organization policy conditional on a tag, click **Add condition** . Note that if you add a conditional rule to an organization policy, you must add at least one unconditional rule or the policy cannot be saved. For more information, see [Scope organization policies with tags](https://docs.cloud.google.com/organization-policy/scope-policies.md.txt).
9. Click **Test changes** to simulate the effect of the organization policy. For more information, see [Test organization policy changes with Policy Simulator](https://docs.cloud.google.com/policy-intelligence/docs/test-organization-policies.md.txt).
10. To enforce the organization policy in dry-run mode, click **Set dry run policy** . For more information, see [Test organization policies](https://docs.cloud.google.com/organization-policy/test-policies.md.txt).
11. After you verify that the organization policy in dry-run mode works as intended, set the live policy by clicking **Set policy**.

### gcloud

1. To create an organization policy with boolean rules, create a policy YAML file that references the constraint:

```yaml
name: projects/PROJECT_ID/policies/CONSTRAINT_NAME
spec:
  rules:
  - enforce: true

dryRunSpec:
  rules:
  - enforce: true
```
2. Replace the following:
   - `PROJECT_ID`: the project that you want to enforce your constraint on.
   - `CONSTRAINT_NAME`: the name you defined for your custom constraint. For example, `custom.restrictMachineType`.
3. To enforce the organization policy in [dry-run mode](https://docs.cloud.google.com/organization-policy/test-policies.md.txt), run the following command with the `dryRunSpec` flag:

```bash
gcloud org-policies set-policy POLICY_PATH --update-mask=dryRunSpec
```
4. Replace `POLICY_PATH` with the full path to your organization policy YAML file. The policy requires up to 15 minutes to take effect.
5. After you verify that the organization policy in dry-run mode works as intended, set the live policy with the `org-policies set-policy` command and the `spec` flag:

```bash
gcloud org-policies set-policy POLICY_PATH --update-mask=spec
```
6. Replace `POLICY_PATH` with the full path to your organization policy YAML file. The policy requires up to 15 minutes to take effect.

## Test the custom organization policy


The following example creates a custom constraint and policy that restricts the machine type.

Before you begin, you must know the following:

- Your organization ID
- A project ID

### Create the constraint

1. Save the following file as `constraint-custom-job.yaml`:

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

   This defines a constraint where every new serverless training
   job must use the `n1-standard-4` machine type. If a
   serverless training job doesn't use this machine type,
   its creation is denied.
2. Apply the constraint:

   ```bash
   gcloud org-policies set-custom-constraint ~/constraint-custom-job.yaml
   ```
3. Verify that the constraint exists:

   ```bash
   gcloud org-policies list-custom-constraints --organization=ORGANIZATION_ID
   ```

   The output is similar to the following:

       CUSTOM_CONSTRAINT                            ACTION_TYPE  METHOD_TYPES   RESOURCE_TYPES                                     DISPLAY_NAME
       custom.restrictMachineType                   DENY         CREATE         aiplatform.googleapis.com/CustomJob                Restrict machine type custom training jobs
       ...

### Create the policy

1. Save the following file as `policy-deny-custom-job.yaml`:

   ```yaml
   name: projects/PROJECT_ID/policies/custom.restrictMachineType
   spec:
     rules:
     - enforce: true
   ```

   Replace `PROJECT_ID` with your project ID.
2. Apply the policy:

   ```bash
   gcloud org-policies set-policy ~/policy-deny-custom-job.yaml
   ```
3. Verify that the policy exists:

   ```bash
   gcloud org-policies list --project=PROJECT_ID
   ```

   The output is similar to the following:

       CONSTRAINT                          LIST_POLICY  BOOLEAN_POLICY        ETAG
       custom.restrictMachineType          -            SET                   CLj9zMIGEIiS3K4D-

After you apply the policy, wait about two minutes for Google Cloud to
start enforcing the policy.

### Test the policy

Try to create a serverless training job with restricted
machine type:

```bash
gcloud ai custom-jobs create \
  --region=LOCATION \
  --display-name=JOB_NAME \
  --worker-pool-spec=machine-type=n1-standard-8,replica-count=REPLICA_COUNT,container-image-uri=CUSTOM_CONTAINER_IMAGE_URI
```

The output is the following:

    Operation denied by org policy on resource 'projects/PROJECT_ID/locations/LOCATION': ["customConstraints/custom.restrictMachineType": "All new custom training jobs must use n1-standard-4 machines."]

## Example custom organization policies for common use cases

This table provides syntax examples for some common custom constraints.

| Description | Constraint syntax |
|---|---|
| Restrict machine type for Agent Platform custom training jobs | ```yaml name: organizations/ORGANIZATION_ID/customConstraints/custom.restrictMachineType resourceTypes: - aiplatform.googleapis.com/CustomJob methodTypes: - CREATE condition: "resource.jobSpec.workerPoolSpecs.exists(spec, spec.machineSpec.machineType != "n1-standard-4")" actionType: DENY displayName: Restrict machine type custom training jobs description: All new custom training jobs must use n1-standard-4 machines. ``` |

## What's next

- Learn more about [Organization Policy Service](https://docs.cloud.google.com/organization-policy/overview.md.txt).
- Learn more about how to [create and manage organization policies](https://docs.cloud.google.com/organization-policy/create-organization-policies.md.txt).
- See the full list of managed [organization policy constraints](https://docs.cloud.google.com/organization-policy/reference/org-policy-constraints.md.txt).