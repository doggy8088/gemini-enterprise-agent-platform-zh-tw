---
title: "稽核記錄"
original_title: "Audit Logging"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/audit-logging"
lastmod: "2026-11-20T00:25:38+00:00"
---

本文件說明 Gemini Enterprise Agent Platform 作為
[Cloud Audit Logs](https://docs.cloud.google.com/logging/docs/audit.md.txt) 一部分所建立的稽核記錄。

## 總覽

Google Cloud 服務會寫入稽核記錄，協助您在自己的 Google Cloud 資源中回答「誰
在何處、何時做了什麼？」這類問題。

您的 Google Cloud 專案只包含直接位於該 Google Cloud 專案內的資源的稽核記錄。其他 Google Cloud 資源，
例如資料夾、機構與帳單帳戶，則包含該實體本身的稽核記錄。

如需 Cloud Audit Logs 的一般總覽，請參閱
[Cloud Audit Logs 總覽](https://docs.cloud.google.com/logging/docs/audit.md.txt)。如需更深入瞭解
稽核記錄格式，請參閱
[瞭解稽核記錄](https://docs.cloud.google.com/logging/docs/audit/understanding-audit-logs.md.txt)。

## 可用的稽核記錄

Agent Platform 提供下列類型的稽核記錄：

-
  管理員活動稽核記錄


  包含寫入中繼資料或設定
  資訊的「管理員寫入」作業。


  您無法停用管理員活動稽核記錄。
-
  資料存取稽核記錄


  包含讀取中繼資料或設定
  資訊的「管理員讀取」作業。

  也包含讀取或寫入使用者提供資料的
  「資料讀取」與「資料寫入」作業。


  如要接收資料存取稽核記錄，您必須
  [明確啟用](https://docs.cloud.google.com/logging/docs/audit/configure-data-access.md.txt#config-console-enable)它們。
-
  系統事件稽核記錄


  標示會修改
  資源設定的自動化 Google Cloud 動作。


  您無法停用系統事件稽核記錄。

如需稽核記錄類型的完整說明，請參閱
[稽核記錄類型](https://docs.cloud.google.com/logging/docs/audit.md.txt#types)。

## 受稽核的作業

下表摘要說明 Agent Platform 中哪些 API 作業對應哪種稽核記錄
類型：


| 稽核記錄類別 | Agent Platform 作業 |
|---|---|
| Admin Activity audit logs | batchPredictionJobs.cancel batchPredictionJobs.create batchPredictionJobs.delete customJobs.cancel customJobs.create customJobs.delete dataLabelingJobs.cancel dataLabelingJobs.create dataLabelingJobs.delete datasets.create datasets.delete datasets.export datasets.import datasets.patch endpoints.create endpoints.delete endpoints.deployModel endpoints.patch endpoints.undeployModel featurestores.create featurestores.delete featurestores.patch featurestores.setIamPolicy featurestores.entityTypes.create featurestores.entityTypes.delete featurestores.entityTypes.patch featurestores.entityTypes.setIamPolicy featurestores.entityTypes.features.batchCreate featurestores.entityTypes.features.create featurestores.entityTypes.features.delete featurestores.entityTypes.features.patch hyperparameterTuningJobs.cancel hyperparameterTuningJobs.create hyperparameterTuningJobs.delete indexEndpoints.create indexEndpoints.delete indexEndpoints.deployIndex indexEndpoints.mutateDeployedIndex indexEndpoints.patch indexEndpoints.undeployIndex memories.create memories.delete memories.generate memories.purge memories.update memoryRevisions.rollback metadataStores.create metadataStores.delete metadataStores.artifacts.create metadataStores.artifacts.delete metadataStores.artifacts.patch metadataStores.artifacts.purge metadataStores.contexts.addContextArtifactsAndExecutions metadataStores.contexts.addContextChildren metadataStores.contexts.create metadataStores.contexts.delete metadataStores.contexts.patch metadataStores.contexts.purge metadataStores.executions.addExecutionEvents metadataStores.executions.create metadataStores.executions.delete metadataStores.executions.patch metadataStores.executions.purge metadataStores.metadataSchemas.create migratableResources.batchMigrate modelDeploymentMonitoringJobs.create modelDeploymentMonitoringJobs.delete modelDeploymentMonitoringJobs.patch modelDeploymentMonitoringJobs.pause modelDeploymentMonitoringJobs.resume modelDevelopmentClusters.create modelDevelopmentClusters.delete modelDevelopmentClusters.get modelDevelopmentClusters.list modelDevelopmentClusters.update models.delete models.deleteVersion models.export models.mergeVersionAliases models.patch models.upload models.evaluations.import models.evaluations.slices.batchImport modelMonitors.create modelMonitors.delete modelMonitors.update modelMonitoringJobs.create modelMonitoringJobs.delete operations.cancel pipelineJobs.cancel pipelineJobs.create pipelineJobs.delete ragCorpora.create ragCorpora.delete ragEngineConfigs.update sandboxEnvironments.create sandboxEnvironments.delete sandboxEnvironments.snapshot sandboxEnvironmentSnapshots.delete sandboxEnvironmentTemplates.create sandboxEnvironmentTemplates.delete schedules.create schedules.delete schedules.update specialistPools.create specialistPools.delete specialistPools.patch studies.create studies.delete studies.trials.addTrialMeasurement studies.trials.complete studies.trials.create studies.trials.delete studies.trials.stop studies.trials.suggest tensorboards.create tensorboards.delete tensorboards.patch tensorboards.experiments.create tensorboards.experiments.delete tensorboards.experiments.patch tensorboards.experiments.write tensorboards.experiments.runs.batchCreate tensorboards.experiments.runs.create tensorboards.experiments.runs.delete tensorboards.experiments.runs.patch tensorboards.experiments.runs.write tensorboards.experiments.runs.timeSeries.batchCreate tensorboards.experiments.runs.timeSeries.create tensorboards.experiments.runs.timeSeries.delete tensorboards.experiments.runs.timeSeries.patch trainingPipelines.cancel trainingPipelines.create trainingPipelines.delete tuningJobs.cancel tuningJobs.create deploymentResourcePool.create deploymentResourcePool.delete semanticGovernancePolicies.create semanticGovernancePolicies.update semanticGovernancePolicies.delete |
| Data Access (ADMIN_READ) audit logs | batchPredictionJobs.get batchPredictionJobs.list customJobs.get customJobs.list dataLabelingJobs.get dataLabelingJobs.list datasets.get datasets.list datasets.annotationSpecs.get datasets.annotations.list datasets.savedQueries.list endpoints.get endpoints.list featurestores.get featurestores.getIamPolicy featurestores.list featurestores.searchFeatures featurestores.entityTypes.get featurestores.entityTypes.getIamPolicy featurestores.entityTypes.list featurestores.entityTypes.features.get featurestores.entityTypes.features.list hyperparameterTuningJobs.get hyperparameterTuningJobs.list indexEndpoints.get indexEndpoints.list indexes.get indexes.delete memories.get memories.list memoryRevisions.get memoryRevisions.list metadataStores.get metadataStores.list metadataStores.artifacts.get metadataStores.artifacts.list metadataStores.artifacts.queryArtifactLineageSubgraph metadataStores.contexts.get metadataStores.contexts.list metadataStores.contexts.queryContextLineageSubgraph metadataStores.executions.get metadataStores.executions.list metadataStores.executions.queryExecutionInputsAndOutputs metadataStores.metadataSchemas.get metadataStores.metadataSchemas.list migratableResources.search modelDeploymentMonitoringJobs.get modelDeploymentMonitoringJobs.list models.get models.list models.listVersions models.evaluations.get models.evaluations.list models.evaluations.slices.get models.evaluations.slices.list modelMonitors.get modelMonitors.list modelMonitoringJobs.get modelMonitoringJobs.list pipelineJobs.get pipelineJobs.list ragCorpora.get ragCorpora.list ragEngineConfigs.get sandboxEnvironments.get sandboxEnvironments.list sandboxEnvironmentSnapshots.get sandboxEnvironmentSnapshots.list sandboxEnvironmentTemplates.get sandboxEnvironmentTemplates.list schedules.get schedules.list specialistPools.get specialistPools.list studies.get studies.list studies.lookup studies.trials.checkTrialEarlyStoppingState studies.trials.get studies.trials.list studies.trials.listOptimalTrials tensorboards.get tensorboards.list tensorboards.experiments.get tensorboards.experiments.list tensorboards.experiments.runs.get tensorboards.experiments.runs.list tensorboards.experiments.runs.timeSeries.batchRead tensorboards.experiments.runs.timeSeries.exportTensorboardTimeSeries tensorboards.experiments.runs.timeSeries.get tensorboards.experiments.runs.timeSeries.list tensorboards.experiments.runs.timeSeries.read tensorboards.experiments.runs.timeSeries.readBlobData trainingPipelines.get trainingPipelines.list tuningJobs.get tuningJobs.list deploymentResourcePool.get deploymentResourcePool.list deploymentResourcePool.queryDeployedModels semanticGovernancePolicies.list semanticGovernancePolicies.get |
| Data Access (DATA_READ) audit logs | datasets.dataItems.list endpoints.chatCompletions endpoints.computeTokens endpoints.countTokens endpoints.directPredict endpoints.directRawPredict endpoints.explain endpoints.fetchPredictOperation endpoints.generateContent endpoints.invoke endpoints.predict endpoints.predictLongRunning endpoints.rawPredict endpoints.serverStreamingPredict endpoints.streamDirectPredict endpoints.streamDirectRawPredict endpoints.streamGenerateContent endpoints.streamRawPredict featurestores.batchReadFeatureValues featurestores.entityTypes.exportFeatureValues featurestores.entityTypes.readFeatureValues featurestores.entityTypes.streamingReadFeatureValues indexEndpoints.findNeighbors memories.retrieve modelDeploymentMonitoringJobs.searchModelDeploymentMonitoringStatsAnomalies modelMonitors.searchModelMonitoringAlerts modelMonitors.searchModelMonitoringStats onlineEvaluators.get onlineEvaluators.list publishers.models.batchEmbedContents publishers.models.computeTokens publishers.models.countTokens publishers.models.embedContent publishers.models.fetchPredictOperation publishers.models.generateContent publishers.models.predict publishers.models.predictLongRunning publishers.models.rawPredict publishers.models.serverStreamingPredict publishers.models.streamGenerateContent publishers.models.streamRawPredict ragFiles.get ragFiles.list sessions.get sessions.list sessionEvents.list |
| Data Access (DATA_WRITE) audit logs | featurestores.entityTypes.importFeatureValues indexes.create indexes.patch indexes.removeDatapoints indexes.upsertDatapoints onlineEvaluators.create onlineEvaluators.update onlineEvaluators.delete ragFiles.delete ragFiles.import ragFiles.upload sandboxEnvironments.execute sessions.create sessions.update sessions.delete sessionEvents.append |
| System Event audit logs | InstanceVerification.LogEvidence |

<br />

## 稽核記錄格式

稽核記錄條目包含下列物件：

- 記錄條目本身，屬於 [`LogEntry`](https://docs.cloud.google.com/logging/docs/reference/v2/rest/v2/LogEntry.md.txt) 類型的物件。
  實用的欄位包括下列各項：

  - `logName` 包含資源 ID 與稽核記錄類型。資源可以是專案、資料夾、機構或帳單帳戶。
  - `resource` 包含受稽核作業的目標。
  - `timeStamp` 包含受稽核作業的時間。
  - `protoPayload` 包含受稽核的資訊。
- 稽核記錄資料，是保存在記錄條目 `protoPayload` 欄位中的
  [`AuditLog`](https://docs.cloud.google.com/logging/docs/reference/audit/auditlog/rest/Shared.Types/AuditLog.md.txt) 物件。

  - `@type` 欄位設定為 `\"type.googleapis.com/google.cloud.audit.AuditLog\"`。
  - `serviceName` 欄位標示寫入稽核記錄的服務。此欄位的格式因服務而異。
- 選用的服務專屬稽核資訊，是服務專屬的
  物件。在較早的整合中，此物件保存在 `AuditLog` 物件的 `serviceData`
  欄位；較新的整合則使用 `metadata` 欄位。

如需這些物件中的其他欄位，以及如何解讀它們，請查看
[瞭解稽核記錄](https://docs.cloud.google.com/logging/docs/audit/understanding-audit-logs.md.txt)。

### 記錄名稱


Cloud Audit Logs 記錄名稱包含資源識別碼，標示
擁有稽核記錄的 Google Cloud 專案或其他 Google Cloud 實體，
以及該記錄包含的是管理員活動、資料存取、政策拒絕
還是系統事件稽核記錄資料。

以下是稽核記錄名稱，包括資源
識別碼的變數：

```
   projects/PROJECT_ID/logs/cloudaudit.googleapis.com%2Factivity
   projects/PROJECT_ID/logs/cloudaudit.googleapis.com%2Fdata_access
   projects/PROJECT_ID/logs/cloudaudit.googleapis.com%2Fsystem_event
   projects/PROJECT_ID/logs/cloudaudit.googleapis.com%2Fpolicy

   folders/FOLDER_ID/logs/cloudaudit.googleapis.com%2Factivity
   folders/FOLDER_ID/logs/cloudaudit.googleapis.com%2Fdata_access
   folders/FOLDER_ID/logs/cloudaudit.googleapis.com%2Fsystem_event
   folders/FOLDER_ID/logs/cloudaudit.googleapis.com%2Fpolicy

   billingAccounts/BILLING_ACCOUNT_ID/logs/cloudaudit.googleapis.com%2Factivity
   billingAccounts/BILLING_ACCOUNT_ID/logs/cloudaudit.googleapis.com%2Fdata_access
   billingAccounts/BILLING_ACCOUNT_ID/logs/cloudaudit.googleapis.com%2Fsystem_event
   billingAccounts/BILLING_ACCOUNT_ID/logs/cloudaudit.googleapis.com%2Fpolicy

   organizations/ORGANIZATION_ID/logs/cloudaudit.googleapis.com%2Factivity
   organizations/ORGANIZATION_ID/logs/cloudaudit.googleapis.com%2Fdata_access
   organizations/ORGANIZATION_ID/logs/cloudaudit.googleapis.com%2Fsystem_event
   organizations/ORGANIZATION_ID/logs/cloudaudit.googleapis.com%2Fpolicy
```

> [!NOTE]
> **注意：** 記錄名稱中 `/logs/` 之後的部分必須經過 URL 編碼。斜線字元 `/` 必須寫成 `%2F`。

### 服務名稱


Agent Platform 稽核記錄使用服務名稱
`aiplatform.googleapis.com`。

如需所有 Cloud Logging API 服務名稱及其對應
受監控資源類型的清單，請參閱
[將服務對應至資源](https://docs.cloud.google.com/logging/docs/api/v2/resource-list.md.txt#service-names)。

### 資源類型


Agent Platform 稽核記錄對所有稽核記錄都使用資源類型
`audited_resource`。

如需所有 Cloud Logging 受監控資源類型與說明
資訊的清單，請參閱
[受監控的資源類型](https://docs.cloud.google.com/logging/docs/api/v2/resource-list.md.txt#resource-types)。

### 呼叫端身分

呼叫端的 IP 位址保存在 [`AuditLog`](https://docs.cloud.google.com/logging/docs/reference/audit/auditlog/rest/Shared.Types/AuditLog.md.txt) 物件的 `RequestMetadata.caller_ip` 欄位中。記錄功能可能會遮蔽某些
呼叫端身分與 IP 位址。

如需稽核記錄中哪些資訊會被遮蔽的相關資訊，請參閱
[稽核記錄中的呼叫端身分](https://docs.cloud.google.com/logging/docs/audit.md.txt#user-id)。

## 啟用稽核記錄

系統事件稽核記錄一律啟用；您無法停用它們。

管理員活動稽核記錄一律啟用；您無法停用它們。

資料存取稽核記錄預設為停用，除非
明確啟用，否則不會寫入（例外是 BigQuery 的資料存取稽核記錄，
無法停用）。

如需啟用部分或全部資料存取稽核記錄的資訊，請參閱
[啟用資料存取稽核記錄](https://docs.cloud.google.com/logging/docs/audit/configure-data-access.md.txt)。

## 權限與角色

[IAM](https://docs.cloud.google.com/iam/docs.md.txt) 權限與角色決定您
存取 Google Cloud 資源中稽核記錄資料的能力。

在決定哪些
[Logging 專屬權限與角色](https://docs.cloud.google.com/logging/docs/access-control.md.txt#permissions_and_roles)
適用於您的使用案例時，請考量下列事項：

- Logs Viewer 角色（`roles/logging.viewer`）讓您擁有唯讀存取權，可存取
  管理員活動、政策拒絕與系統事件稽核記錄。如果您只有
  此角色，就無法查看位於
  `_Default` 值區中的資料存取稽核記錄。

- Private Logs Viewer 角色`(roles/logging.privateLogViewer`) 包含
  `roles/logging.viewer` 中的權限，另外還能讀取
  `_Default` 值區中的資料存取稽核記錄。

  請注意，如果這些私人記錄儲存在使用者定義的值區中，那麼任何
  有權讀取這些值區中記錄的使用者，都可以讀取私人
  記錄。如需記錄值區的詳細資訊，請參閱
  [路由與儲存總覽](https://docs.cloud.google.com/logging/docs/routing/overview.md.txt)。

如需適用於稽核記錄資料的 IAM 權限與角色的詳細資訊，請參閱
[使用 IAM 進行存取控制](https://docs.cloud.google.com/logging/docs/access-control.md.txt)。

## 查看記錄

您可以查詢所有稽核記錄，也可以依稽核記錄名稱查詢記錄。稽核記錄名稱包含
您要查看其稽核記錄資訊的 Google Cloud 專案、資料夾、帳單帳戶或
機構的[資源識別碼](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifying_projects)。
您的查詢可以指定已建立索引的 [`LogEntry`](https://docs.cloud.google.com/logging/docs/reference/v2/rest/v2/LogEntry.md.txt) 欄位。
如需查詢記錄的詳細資訊，請參閱
[在 Logs Explorer 中建構查詢](https://docs.cloud.google.com/logging/docs/view/building-queries.md.txt)

Logs Explorer 可讓您查看並篩選個別記錄條目。如果您想
使用 SQL 分析記錄條目群組，請使用 **Log Analytics**
頁面。詳情請參閱：

- [在 Observability Analytics 中查詢及查看記錄](https://docs.cloud.google.com/logging/docs/analyze/query-and-view.md.txt)。
- [安全性深入分析的範例查詢](https://docs.cloud.google.com/logging/docs/analyze/analyze-audit-logs.md.txt)。
- [將查詢結果製成圖表](https://docs.cloud.google.com/logging/docs/analyze/charts.md.txt)。

大多數稽核記錄都可以在 Cloud Logging 中，使用
Google Cloud 主控台、Google Cloud CLI 或 Logging API 查看。
不過，與帳單相關的稽核記錄只能使用
Google Cloud CLI 或 Logging API。

### Console

在 Google Cloud 主控台中，您可以使用 Logs Explorer
擷取 Google Cloud 專案、資料夾
或機構的稽核記錄條目：

1. 在 Google Cloud 主控台中，前往

   **Logs Explorer** 頁面：

   [前往 **Logs Explorer**](https://console.cloud.google.com/logs/query)

   <br />

   如果您使用搜尋列尋找此頁面，請選取副標題為
   **Logging** 的結果。
2. 選取現有的 Google Cloud 專案、資料夾或機構。

3. 如要顯示所有稽核記錄，請將下列任一查詢輸入
   查詢編輯器欄位，然後按一下「**Run query**」：

   ```
   logName:"cloudaudit.googleapis.com"
   ```

   ```
   protoPayload."@type"="type.googleapis.com/google.cloud.audit.AuditLog"
   ```
4. 如要顯示特定資源與稽核記錄類型的稽核記錄，
   請在「**Query builder**」窗格中進行下列操作：

   - 在「**Resource type**」中，選取您要查看其
     稽核記錄的 Google Cloud 資源。

   - 在「**Log name**」中，選取您要查看的稽核記錄類型：

     - 管理員活動稽核記錄請選取「**activity**」。
     - 資料存取稽核記錄請選取「**data_access**」。
     - 系統事件稽核記錄請選取「**system_event**」。
     - 政策拒絕稽核記錄請選取「**policy**」。
   - 按一下「**Run query**」。

   如果您看不到這些選項，表示該 Google Cloud 專案、資料夾或
   機構中沒有該類型的任何稽核記錄。

   如果您在 Logs Explorer 中查看記錄時遇到問題，請參閱
   [疑難排解](https://docs.cloud.google.com/logging/docs/view/logs-explorer-interface.md.txt#troubleshooting)
   資訊。

   如需使用 Logs Explorer 查詢的詳細資訊，請參閱
   [在 Logs Explorer 中建構查詢](https://docs.cloud.google.com/logging/docs/view/building-queries.md.txt)。

### gcloud

Google Cloud CLI 提供 Logging API 的指令列介面。在每個記錄
名稱中提供有效的資源識別碼。舉例來說，如果您的查詢包含 <var translate="no">PROJECT_ID</var>，那麼
您提供的專案識別碼必須參照目前選取的
Google Cloud 專案。

如要讀取 Google Cloud 專案層級的稽核記錄條目，請執行
下列指令：

```
gcloud logging read "logName : projects/PROJECT_ID/logs/cloudaudit.googleapis.com" \
    --project=PROJECT_ID
```

如要讀取資料夾層級的稽核記錄條目，請執行下列指令：

```
gcloud logging read "logName : folders/FOLDER_ID/logs/cloudaudit.googleapis.com" \
    --folder=FOLDER_ID
```

如要讀取機構層級的稽核記錄條目，請執行
下列指令：

```
gcloud logging read "logName : organizations/ORGANIZATION_ID/logs/cloudaudit.googleapis.com" \
    --organization=ORGANIZATION_ID
```

如要讀取 Cloud Billing 帳戶層級的稽核記錄條目，請執行下列指令：

```
gcloud logging read "logName : billingAccounts/BILLING_ACCOUNT_ID/logs/cloudaudit.googleapis.com" \
    --billing-account=BILLING_ACCOUNT_ID
```

在指令中加入 [`--freshness` 旗標](https://docs.cloud.google.com/sdk/gcloud/reference/logging/read.md.txt#--freshness)，
即可讀取超過 1 天的記錄。

如需使用 gcloud CLI 的詳細資訊，請參閱
[`gcloud logging read`](https://docs.cloud.google.com/sdk/gcloud/reference/logging/read.md.txt)。

### REST

建構查詢時，請在每個記錄名稱中提供有效的資源識別碼。舉例來說，如果您的查詢包含 <var translate="no">PROJECT_ID</var>，
那麼您提供的專案識別碼必須參照目前選取的 Google Cloud 專案。

舉例來說，如要使用 Logging API 查看專案層級的
稽核記錄條目，請進行下列操作：

1. 前往 [`entries.list`](https://docs.cloud.google.com/logging/docs/reference/v2/rest/v2/entries/list.md.txt) 方法文件中的「**Try this API**」區段。

2. 將下列內容放入「**Try this
   API**」表單的「**Request body**」部分。按一下這個[預先填入的表單](https://docs.cloud.google.com/logging/docs/reference/v2/rest/v2/entries/list.md.txt?apix_params=%7B%22resource%22:%7B%22resourceNames%22:%5B%22projects/%5BPROJECT_ID%5D%22%5D,%22pageSize%22:5,%22filter%22:%22logName%3D(projects/%5BPROJECT_ID%5D/logs/cloudaudit.googleapis.com%252Factivity+OR+projects/%5BPROJECT_ID%5D/logs/cloudaudit.googleapis.com%252Fsystem_events+OR+projects/%5BPROJECT_ID%5D/logs/cloudaudit.googleapis.com%252Fdata_access)%22%7D%7D)
   會自動填入請求主體，但您需要在每個記錄名稱中提供有效的
   <var translate="no">PROJECT_ID</var>。

   ```
   {
     "resourceNames": [
       "projects/PROJECT_ID"
     ],
     "pageSize": 5,
     "filter": "logName : projects/PROJECT_ID/logs/cloudaudit.googleapis.com"
   }
   ```
3. 按一下「**Execute**」。

## 路由稽核記錄

您可以將[稽核記錄路由](https://docs.cloud.google.com/logging/docs/routing/overview.md.txt)至支援的
目的地，方式與路由其他類型記錄相同。以下是
您可能想路由稽核記錄的一些原因：

- 如要將稽核記錄保留更長的時間，或使用更強大的
  搜尋功能，您可以將稽核記錄的副本路由至
  Cloud Storage、BigQuery 或 Pub/Sub。使用
  Pub/Sub，您可以路由至其他應用程式、其他
  存放庫與第三方。

- 如要跨整個機構管理稽核記錄，您可以建立
  [匯總接收器](https://docs.cloud.google.com/logging/docs/export/aggregated_sinks.md.txt)，將
  機構中任何或所有 Google Cloud 專案的記錄路由出去。

<!-- -->

- 如果您啟用的資料存取稽核記錄讓 Google Cloud 專案超出記錄配額，您可以建立接收器，將資料存取稽核記錄從 Logging 中排除。

如需路由記錄的操作說明，請參閱
[將記錄路由至支援的目的地](https://docs.cloud.google.com/logging/docs/export/configure_export_v2.md.txt)。

## 定價

如需定價的詳細資訊，請參閱
[Google Cloud Observability 定價](https://cloud.google.com/products/observability/pricing) 頁面中的 Cloud Logging 區段。
