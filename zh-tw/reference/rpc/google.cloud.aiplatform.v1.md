---
title: "套件 google.cloud.aiplatform.v1"
original_title: "Package google.cloud.aiplatform.v1"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1"
lastmod: "2026-12-02T17:02:43+00:00"
---

## 索引

- `DataFoundryService` （介面）
- `DatasetService` （介面）
- `DeploymentResourcePoolService` （介面）
- `EndpointService` （介面）
- `EvaluationService` （介面）
- `FeatureOnlineStoreAdminService` （介面）
- `FeatureOnlineStoreService` （介面）
- `FeatureRegistryService` （介面）
- `FeaturestoreOnlineServingService` （介面）
- `FeaturestoreService` （介面）
- `GenAiCacheService` （介面）
- `GenAiTuningService` （介面）
- `IndexEndpointService` （介面）
- `IndexService` （介面）
- `JobService` （介面）
- `LlmBidiService` （介面）
- `LlmUtilityService` （介面）
- `MatchService` （介面）
- `MetadataService` （介面）
- `MigrationService` （介面）
- `ModelGardenService` （介面）
- `ModelService` （介面）
- `NotebookService` （介面）
- `PersistentResourceService` （介面）
- `PipelineService` （介面）
- `PredictionService` （介面）
- `ReasoningEngineExecutionService` （介面）
- `ReasoningEngineService` （介面）
- `SandboxEnvironmentExecutionService` （介面）
- `SandboxEnvironmentService` （介面）
- `ScheduleService` （介面）
- `SemanticGovernancePolicyEngineService` （介面）
- `SemanticGovernancePolicyService` （介面）
- `ServingProfileService` （介面）
- `SessionService` （介面）
- `SpecialistPoolService` （介面）
- `TensorboardService` （介面）
- `VertexRagDataService` （介面）
- `VertexRagService` （介面）
- `VizierService` （介面）
- `AcceleratorType` （列舉）
- `AddContextArtifactsAndExecutionsRequest` （訊息）
- `AddContextArtifactsAndExecutionsResponse` （訊息）
- `AddContextChildrenRequest` （訊息）
- `AddContextChildrenResponse` （訊息）
- `AddExecutionEventsRequest` （訊息）
- `AddExecutionEventsResponse` （訊息）
- `AddTrialMeasurementRequest` （訊息）
- `AgentResponseCustomization` （訊息）
- `AggregationOutput` （訊息）
- `AggregationResult` （訊息）
- `Annotation` （訊息）
- `AnnotationSpec` （訊息）
- `ApiAuth` （訊息）
- `ApiAuth.ApiKeyConfig` （訊息）
- `AppendEventRequest` （訊息）
- `AppendEventResponse` （訊息）
- `Artifact` （訊息）
- `Artifact.State` （列舉）
- `AskContextsRequest` （訊息）
- `AskContextsResponse` （訊息）
- `AssignNotebookRuntimeOperationMetadata` （訊息）
- `AssignNotebookRuntimeRequest` （訊息）
- `AsyncQueryReasoningEngineOperationMetadata` （訊息）
- `AsyncQueryReasoningEngineRequest` （訊息）
- `AsyncQueryReasoningEngineResponse` （訊息）
- `AsyncRetrieveContextsOperationMetadata` （訊息）
- `AsyncRetrieveContextsRequest` （訊息）
- `AsyncRetrieveContextsResponse` （訊息）
- `Attribution` （訊息）
- `AudioResponseFormat` （訊息）
- `AudioResponseFormat.MimeType` （列舉）
- `AugmentPromptRequest` （訊息）
- `AugmentPromptRequest.Model` （訊息）
- `AugmentPromptResponse` （訊息）
- `AuthorizeSandboxEnvironmentAccessRequest` （訊息）
- `AuthorizeSandboxEnvironmentAccessResponse` （訊息）
- `AutomaticResources` （訊息）
- `AutoraterConfig` （訊息）
- `AutoscalingMetricSpec` （訊息）
- `AvatarConfig` （訊息）
- `AvatarConfig.CustomizedAvatar` （訊息）
- `AvroSource` （訊息）
- `BatchCancelPipelineJobsOperationMetadata` （訊息）
- `BatchCancelPipelineJobsRequest` （訊息）
- `BatchCancelPipelineJobsResponse` （訊息）
- `BatchCreateFeaturesOperationMetadata` （訊息）
- `BatchCreateFeaturesRequest` （訊息）
- `BatchCreateFeaturesResponse` （訊息）
- `BatchCreateTensorboardRunsRequest` （訊息）
- `BatchCreateTensorboardRunsResponse` （訊息）
- `BatchCreateTensorboardTimeSeriesRequest` （訊息）
- `BatchCreateTensorboardTimeSeriesResponse` （訊息）
- `BatchDedicatedResources` （訊息）
- `BatchDeletePipelineJobsRequest` （訊息）
- `BatchDeletePipelineJobsResponse` （訊息）
- `BatchImportEvaluatedAnnotationsRequest` （訊息）
- `BatchImportEvaluatedAnnotationsResponse` （訊息）
- `BatchImportModelEvaluationSlicesRequest` （訊息）
- `BatchImportModelEvaluationSlicesResponse` （訊息）
- `BatchMigrateResourcesOperationMetadata` （訊息）
- `BatchMigrateResourcesOperationMetadata.PartialResult` （訊息）
- `BatchMigrateResourcesRequest` （訊息）
- `BatchMigrateResourcesResponse` （訊息）
- `BatchPredictionJob` （訊息）
- `BatchPredictionJob.InputConfig` （訊息）
- `BatchPredictionJob.InstanceConfig` （訊息）
- `BatchPredictionJob.OutputConfig` （訊息）
- `BatchPredictionJob.OutputInfo` （訊息）
- `BatchReadFeatureValuesOperationMetadata` （訊息）
- `BatchReadFeatureValuesRequest` （訊息）
- `BatchReadFeatureValuesRequest.EntityTypeSpec` （訊息）
- `BatchReadFeatureValuesRequest.PassThroughField` （訊息）
- `BatchReadFeatureValuesResponse` （訊息）
- `BatchReadTensorboardTimeSeriesDataRequest` （訊息）
- `BatchReadTensorboardTimeSeriesDataResponse` （訊息）
- `BidiGenerateContentClientContent` （訊息）
- `BidiGenerateContentClientMessage` （訊息）
- `BidiGenerateContentContextUpdate` （訊息）
- `BidiGenerateContentContextUpdate.Tools` （訊息）
- `BidiGenerateContentRealtimeInput` （訊息）
- `BidiGenerateContentRealtimeInput.ActivityEnd` （訊息）
- `BidiGenerateContentRealtimeInput.ActivityStart` （訊息）
- `BidiGenerateContentServerContent` （訊息）
- `BidiGenerateContentServerContent.InteractionStatus` （列舉）
- `BidiGenerateContentServerContent.SpeechState` （列舉）
- `BidiGenerateContentServerContent.Transcription` （訊息）
- `BidiGenerateContentServerContent.TurnCompleteReason` （列舉）
- `BidiGenerateContentServerMessage` （訊息）
- `BidiGenerateContentSetup` （訊息）
- `BidiGenerateContentSetup.AudioTranscriptionConfig` （訊息）
- `BidiGenerateContentSetup.AudioTranscriptionConfig.LanguageAuto` （訊息） **（已淘汰）**
- `BidiGenerateContentSetup.AudioTranscriptionConfig.LanguageHints` （訊息） **（已淘汰）**
- `BidiGenerateContentSetup.AudioTranscriptionConfig.Mode` （列舉）
- `BidiGenerateContentSetupComplete` （訊息）
- `BidiGenerateContentToolCall` （訊息）
- `BidiGenerateContentToolCallCancellation` （訊息）
- `BidiGenerateContentToolResponse` （訊息）
- `BidiInvokeReasoningEngineRequest` （訊息）
- `BigQueryDestination` （訊息）
- `BigQuerySource` （訊息）
- `BleuInput` （訊息）
- `BleuInstance` （訊息）
- `BleuMetricValue` （訊息）
- `BleuResults` （訊息）
- `BleuSpec` （訊息）
- `Blob` （訊息）
- `BlurBaselineConfig` （訊息）
- `BoolArray` （訊息）
- `CachedContent` （訊息）
- `CachedContent.UsageMetadata` （訊息）
- `CancelAsyncQueryReasoningEngineRequest` （訊息）
- `CancelAsyncQueryReasoningEngineResponse` （訊息）
- `CancelBatchPredictionJobRequest` （訊息）
- `CancelCustomJobRequest` （訊息）
- `CancelHyperparameterTuningJobRequest` （訊息）
- `CancelNasJobRequest` （訊息）
- `CancelPipelineJobRequest` （訊息）
- `CancelTrainingPipelineRequest` （訊息）
- `CancelTuningJobRequest` （訊息）
- `Candidate` （訊息）
- `Candidate.FinishReason` （列舉）
- `CheckTrialEarlyStoppingStateMetatdata` （訊息）
- `CheckTrialEarlyStoppingStateRequest` （訊息）
- `CheckTrialEarlyStoppingStateResponse` （訊息）
- `Checkpoint` （訊息）
- `Chunk` （訊息）
- `Citation` （訊息）
- `CitationMetadata` （訊息）
- `Claim` （訊息）
- `ClientConnectionConfig` （訊息）
- `CodeExecutionResult` （訊息）
- `CodeExecutionResult.Outcome` （列舉）
- `CoherenceInput` （訊息）
- `CoherenceInstance` （訊息）
- `CoherenceResult` （訊息）
- `CoherenceSpec` （訊息）
- `ColabImage` （訊息）
- `CometInput` （訊息）
- `CometInstance` （訊息）
- `CometResult` （訊息）
- `CometSpec` （訊息）
- `CometSpec.CometVersion` （列舉）
- `CompleteTrialRequest` （訊息）
- `CompletionStats` （訊息）
- `ComputationBasedMetricSpec` （訊息）
- `ComputationBasedMetricSpec.ComputationBasedMetricType` （列舉）
- `ComputeTokensRequest` （訊息）
- `ComputeTokensResponse` （訊息）
- `ContainerRegistryDestination` （訊息）
- `ContainerSpec` （訊息）
- `Content` （訊息）
- `ContentMap` （訊息）
- `ContentMap.Contents` （訊息）
- `Context` （訊息）
- `ContextWindowCompressionConfig` （訊息）
- `ContextWindowCompressionConfig.SlidingWindow` （訊息）
- `CopyModelOperationMetadata` （訊息）
- `CopyModelRequest` （訊息）
- `CopyModelResponse` （訊息）
- `CorpusStatus` （訊息）
- `CorpusStatus.State` （列舉）
- `CorroborateContentRequest` （訊息）
- `CorroborateContentRequest.Parameters` （訊息）
- `CorroborateContentResponse` （訊息）
- `CountTokensRequest` （訊息）
- `CountTokensResponse` （訊息）
- `CreateArtifactRequest` （訊息）
- `CreateBatchPredictionJobRequest` （訊息）
- `CreateCachedContentRequest` （訊息）
- `CreateContextRequest` （訊息）
- `CreateCustomJobRequest` （訊息）
- `CreateDatasetOperationMetadata` （訊息）
- `CreateDatasetRequest` （訊息）
- `CreateDatasetVersionOperationMetadata` （訊息）
- `CreateDatasetVersionRequest` （訊息）
- `CreateDeploymentResourcePoolOperationMetadata` （訊息）
- `CreateDeploymentResourcePoolRequest` （訊息）
- `CreateEndpointOperationMetadata` （訊息）
- `CreateEndpointRequest` （訊息）
- `CreateEntityTypeOperationMetadata` （訊息）
- `CreateEntityTypeRequest` （訊息）
- `CreateExecutionRequest` （訊息）
- `CreateFeatureGroupOperationMetadata` （訊息）
- `CreateFeatureGroupRequest` （訊息）
- `CreateFeatureOnlineStoreOperationMetadata` （訊息）
- `CreateFeatureOnlineStoreRequest` （訊息）
- `CreateFeatureOperationMetadata` （訊息）
- `CreateFeatureRequest` （訊息）
- `CreateFeatureViewOperationMetadata` （訊息）
- `CreateFeatureViewRequest` （訊息）
- `CreateFeaturestoreOperationMetadata` （訊息）
- `CreateFeaturestoreRequest` （訊息）
- `CreateHyperparameterTuningJobRequest` （訊息）
- `CreateIndexEndpointOperationMetadata` （訊息）
- `CreateIndexEndpointRequest` （訊息）
- `CreateIndexOperationMetadata` （訊息）
- `CreateIndexRequest` （訊息）
- `CreateMetadataSchemaRequest` （訊息）
- `CreateMetadataStoreOperationMetadata` （訊息）
- `CreateMetadataStoreRequest` （訊息）
- `CreateModelDeploymentMonitoringJobRequest` （訊息）
- `CreateNasJobRequest` （訊息）
- `CreateNotebookExecutionJobOperationMetadata` （訊息）
- `CreateNotebookExecutionJobRequest` （訊息）
- `CreateNotebookRuntimeTemplateOperationMetadata` （訊息）
- `CreateNotebookRuntimeTemplateRequest` （訊息）
- `CreatePersistentResourceOperationMetadata` （訊息）
- `CreatePersistentResourceRequest` （訊息）
- `CreatePipelineJobRequest` （訊息）
- `CreateRagCorpusOperationMetadata` （訊息）
- `CreateRagCorpusRequest` （訊息）
- `CreateReasoningEngineOperationMetadata` （訊息）
- `CreateReasoningEngineRequest` （訊息）
- `CreateRegistryFeatureOperationMetadata` （訊息）
- `CreateSandboxEnvironmentOperationMetadata` （訊息）
- `CreateSandboxEnvironmentRequest` （訊息）
- `CreateSandboxEnvironmentTemplateOperationMetadata` （訊息）
- `CreateSandboxEnvironmentTemplateRequest` （訊息）
- `CreateScheduleRequest` （訊息）
- `CreateSemanticGovernancePolicyOperationMetadata` （訊息）
- `CreateSemanticGovernancePolicyRequest` （訊息）
- `CreateServingProfileOperationMetadata` （訊息）
- `CreateServingProfileRequest` （訊息）
- `CreateSessionOperationMetadata` （訊息）
- `CreateSessionRequest` （訊息）
- `CreateSpecialistPoolOperationMetadata` （訊息）
- `CreateSpecialistPoolRequest` （訊息）
- `CreateStudyRequest` （訊息）
- `CreateTensorboardExperimentRequest` （訊息）
- `CreateTensorboardOperationMetadata` （訊息）
- `CreateTensorboardRequest` （訊息）
- `CreateTensorboardRunRequest` （訊息）
- `CreateTensorboardTimeSeriesRequest` （訊息）
- `CreateTrainingPipelineRequest` （訊息）
- `CreateTrialRequest` （訊息）
- `CreateTuningJobRequest` （訊息）
- `CsvDestination` （訊息）
- `CsvSource` （訊息）
- `CustomJob` （訊息）
- `CustomJobSpec` （訊息）
- `CustomOutput` （訊息）
- `CustomOutputFormatConfig` （訊息）
- `DataItem` （訊息）
- `DataItemView` （訊息）
- `Dataset` （訊息）
- `DatasetVersion` （訊息）
- `DedicatedResources` （訊息）
- `DeleteArtifactRequest` （訊息）
- `DeleteBatchPredictionJobRequest` （訊息）
- `DeleteCachedContentRequest` （訊息）
- `DeleteContextRequest` （訊息）
- `DeleteCustomJobRequest` （訊息）
- `DeleteDatasetRequest` （訊息）
- `DeleteDatasetVersionRequest` （訊息）
- `DeleteDeploymentResourcePoolRequest` （訊息）
- `DeleteEndpointRequest` （訊息）
- `DeleteEntityTypeRequest` （訊息）
- `DeleteExecutionRequest` （訊息）
- `DeleteFeatureGroupRequest` （訊息）
- `DeleteFeatureOnlineStoreRequest` （訊息）
- `DeleteFeatureRequest` （訊息）
- `DeleteFeatureValuesOperationMetadata` （訊息）
- `DeleteFeatureValuesRequest` （訊息）
- `DeleteFeatureValuesRequest.SelectEntity` （訊息）
- `DeleteFeatureValuesRequest.SelectTimeRangeAndFeature` （訊息）
- `DeleteFeatureValuesResponse` （訊息）
- `DeleteFeatureValuesResponse.SelectEntity` （訊息）
- `DeleteFeatureValuesResponse.SelectTimeRangeAndFeature` （訊息）
- `DeleteFeatureViewRequest` （訊息）
- `DeleteFeaturestoreRequest` （訊息）
- `DeleteHyperparameterTuningJobRequest` （訊息）
- `DeleteIndexEndpointRequest` （訊息）
- `DeleteIndexRequest` （訊息）
- `DeleteMetadataStoreOperationMetadata` （訊息）
- `DeleteMetadataStoreRequest` （訊息）
- `DeleteModelDeploymentMonitoringJobRequest` （訊息）
- `DeleteModelRequest` （訊息）
- `DeleteModelVersionRequest` （訊息）
- `DeleteNasJobRequest` （訊息）
- `DeleteNotebookExecutionJobRequest` （訊息）
- `DeleteNotebookRuntimeRequest` （訊息）
- `DeleteNotebookRuntimeTemplateRequest` （訊息）
- `DeleteOperationMetadata` （訊息）
- `DeletePersistentResourceRequest` （訊息）
- `DeletePipelineJobRequest` （訊息）
- `DeleteRagCorpusRequest` （訊息）
- `DeleteRagFileRequest` （訊息）
- `DeleteReasoningEngineRequest` （訊息）
- `DeleteResponseRequest` （訊息）
- `DeleteSandboxEnvironmentRequest` （訊息）
- `DeleteSandboxEnvironmentSnapshotRequest` （訊息）
- `DeleteSandboxEnvironmentTemplateRequest` （訊息）
- `DeleteSavedQueryRequest` （訊息）
- `DeleteScheduleRequest` （訊息）
- `DeleteSemanticGovernancePolicyOperationMetadata` （訊息）
- `DeleteSemanticGovernancePolicyRequest` （訊息）
- `DeleteServingProfileRequest` （訊息）
- `DeleteSessionRequest` （訊息）
- `DeleteSpecialistPoolRequest` （訊息）
- `DeleteStudyRequest` （訊息）
- `DeleteTensorboardExperimentRequest` （訊息）
- `DeleteTensorboardRequest` （訊息）
- `DeleteTensorboardRunRequest` （訊息）
- `DeleteTensorboardTimeSeriesRequest` （訊息）
- `DeleteTrainingPipelineRequest` （訊息）
- `DeleteTrialRequest` （訊息）
- `DenoiserConfig` （訊息）
- `DeployIndexOperationMetadata` （訊息）
- `DeployIndexRequest` （訊息）
- `DeployIndexResponse` （訊息）
- `DeployModelOperationMetadata` （訊息）
- `DeployModelRequest` （訊息）
- `DeployModelResponse` （訊息）
- `DeployOperationMetadata` （訊息）
- `DeployRequest` （訊息）
- `DeployRequest.DeployConfig` （訊息）
- `DeployRequest.EndpointConfig` （訊息）
- `DeployRequest.ModelConfig` （訊息）
- `DeployResponse` （訊息）
- `DeployedIndex` （訊息）
- `DeployedIndex.DeploymentTier` （列舉）
- `DeployedIndexAuthConfig` （訊息）
- `DeployedIndexAuthConfig.AuthProvider` （訊息）
- `DeployedIndexRef` （訊息）
- `DeployedModel` （訊息）
- `DeployedModel.Status` （訊息）
- `DeployedModelRef` （訊息）
- `DeploymentResourcePool` （訊息）
- `DeploymentStage` （列舉）
- `DeprovisionSemanticGovernancePolicyEngineOperationMetadata` （訊息）
- `DeprovisionSemanticGovernancePolicyEngineRequest` （訊息）
- `DestinationFeatureSetting` （訊息）
- `DirectPredictRequest` （訊息）
- `DirectPredictResponse` （訊息）
- `DirectRawPredictRequest` （訊息）
- `DirectRawPredictResponse` （訊息）
- `DirectUploadSource` （訊息）
- `DiskSpec` （訊息）
- `DnsPeeringConfig` （訊息）
- `DoubleArray` （訊息）
- `DynamicRetrievalConfig` （訊息）
- `DynamicRetrievalConfig.Mode` （列舉）
- `EmbedContentRequest` （訊息）
- `EmbedContentRequest.EmbedContentConfig` （訊息）
- `EmbedContentRequest.EmbeddingTaskType` （列舉）
- `EmbedContentResponse` （訊息）
- `EmbedContentResponse.Embedding` （訊息）
- `EncryptionSpec` （訊息）
- `Endpoint` （訊息）
- `EnterpriseWebSearch` （訊息）
- `EntityIdSelector` （訊息）
- `EntityType` （訊息）
- `EnvVar` （訊息）
- `ErrorAnalysisAnnotation` （訊息）
- `ErrorAnalysisAnnotation.AttributedItem` （訊息）
- `ErrorAnalysisAnnotation.QueryType` （列舉）
- `EvaluateDatasetResponse` （訊息）
- `EvaluateDatasetRun` （訊息）
- `EvaluateInstancesRequest` （訊息）
- `EvaluateInstancesResponse` （訊息）
- `EvaluatedAnnotation` （訊息）
- `EvaluatedAnnotation.EvaluatedAnnotationType` （列舉）
- `EvaluatedAnnotationExplanation` （訊息）
- `EvaluationConfig` （訊息）
- `EvaluationDataset` （訊息）
- `EvaluationParserConfig` （訊息）
- `EvaluationParserConfig.CustomCodeParserConfig` （訊息）
- `Event` （訊息）
- `Event.Type` （列舉）
- `EventActions` （訊息）
- `EventMetadata` （訊息）
- `ExactMatchInput` （訊息）
- `ExactMatchInstance` （訊息）
- `ExactMatchMetricValue` （訊息）
- `ExactMatchResults` （訊息）
- `ExactMatchSpec` （訊息）
- `Examples` （訊息）
- `Examples.ExampleGcsSource` （訊息）
- `Examples.ExampleGcsSource.DataFormat` （列舉）
- `ExamplesOverride` （訊息）
- `ExamplesOverride.DataFormat` （列舉）
- `ExamplesRestrictionsNamespace` （訊息）
- `ExecutableCode` （訊息）
- `ExecutableCode.Language` （列舉）
- `ExecuteCodeRequest` （訊息）
- `ExecuteCodeResponse` （訊息）
- `ExecuteSandboxEnvironmentRequest` （訊息）
- `ExecuteSandboxEnvironmentResponse` （訊息）
- `Execution` （訊息）
- `Execution.State` （列舉）
- `ExplainRequest` （訊息）
- `ExplainResponse` （訊息）
- `Explanation` （訊息）
- `ExplanationMetadata` （訊息）
- `ExplanationMetadata.InputMetadata` （訊息）
- `ExplanationMetadata.InputMetadata.Encoding` （列舉）
- `ExplanationMetadata.InputMetadata.FeatureValueDomain` （訊息）
- `ExplanationMetadata.InputMetadata.Visualization` （訊息）
- `ExplanationMetadata.InputMetadata.Visualization.ColorMap` （列舉）
- `ExplanationMetadata.InputMetadata.Visualization.OverlayType` （列舉）
- `ExplanationMetadata.InputMetadata.Visualization.Polarity` （列舉）
- `ExplanationMetadata.InputMetadata.Visualization.Type` （列舉）
- `ExplanationMetadata.OutputMetadata` （訊息）
- `ExplanationMetadataOverride` （訊息）
- `ExplanationMetadataOverride.InputMetadataOverride` （訊息）
- `ExplanationParameters` （訊息）
- `ExplanationSpec` （訊息）
- `ExplanationSpecOverride` （訊息）
- `ExportDataConfig` （訊息）
- `ExportDataConfig.ExportUse` （列舉）
- `ExportDataOperationMetadata` （訊息）
- `ExportDataRequest` （訊息）
- `ExportDataResponse` （訊息）
- `ExportFeatureValuesOperationMetadata` （訊息）
- `ExportFeatureValuesRequest` （訊息）
- `ExportFeatureValuesRequest.FullExport` （訊息）
- `ExportFeatureValuesRequest.SnapshotExport` （訊息）
- `ExportFeatureValuesResponse` （訊息）
- `ExportFilterSplit` （訊息）
- `ExportFractionSplit` （訊息）
- `ExportModelOperationMetadata` （訊息）
- `ExportModelOperationMetadata.OutputInfo` （訊息）
- `ExportModelRequest` （訊息）
- `ExportModelRequest.OutputConfig` （訊息）
- `ExportModelResponse` （訊息）
- `ExportTensorboardTimeSeriesDataRequest` （訊息）
- `ExportTensorboardTimeSeriesDataResponse` （訊息）
- `Fact` （訊息）
- `FasterDeploymentConfig` （訊息）
- `Feature` （訊息）
- `Feature.MonitoringStatsAnomaly` （訊息）
- `Feature.MonitoringStatsAnomaly.Objective` （列舉）
- `Feature.ValueType` （列舉）
- `FeatureGroup` （訊息）
- `FeatureGroup.BigQuery` （訊息）
- `FeatureGroup.BigQuery.TimeSeries` （訊息）
- `FeatureGroup.ServiceAgentType` （列舉）
- `FeatureNoiseSigma` （訊息）
- `FeatureNoiseSigma.NoiseSigmaForFeature` （訊息）
- `FeatureOnlineStore` （訊息）
- `FeatureOnlineStore.Bigtable` （訊息）
- `FeatureOnlineStore.Bigtable.AutoScaling` （訊息）
- `FeatureOnlineStore.Bigtable.BigtableMetadata` （訊息）
- `FeatureOnlineStore.DedicatedServingEndpoint` （訊息）
- `FeatureOnlineStore.Optimized` （訊息）
- `FeatureOnlineStore.State` （列舉）
- `FeatureSelector` （訊息）
- `FeatureStatsAnomaly` （訊息）
- `FeatureValue` （訊息）
- `FeatureValue.Metadata` （訊息）
- `FeatureValueDestination` （訊息）
- `FeatureValueList` （訊息）
- `FeatureView` （訊息）
- `FeatureView.BigQuerySource` （訊息）
- `FeatureView.BigtableMetadata` （訊息）
- `FeatureView.FeatureRegistrySource` （訊息）
- `FeatureView.FeatureRegistrySource.FeatureGroup` （訊息）
- `FeatureView.IndexConfig` （訊息）
- `FeatureView.IndexConfig.BruteForceConfig` （訊息）
- `FeatureView.IndexConfig.DistanceMeasureType` （列舉）
- `FeatureView.IndexConfig.TreeAHConfig` （訊息）
- `FeatureView.OptimizedConfig` （訊息）
- `FeatureView.ServiceAgentType` （列舉）
- `FeatureView.SyncConfig` （訊息）
- `FeatureView.VertexRagSource` （訊息）
- `FeatureViewDataFormat` （列舉）
- `FeatureViewDataKey` （訊息）
- `FeatureViewDataKey.CompositeKey` （訊息）
- `FeatureViewDirectWriteRequest` （訊息）
- `FeatureViewDirectWriteRequest.DataKeyAndFeatureValues` （訊息）
- `FeatureViewDirectWriteRequest.DataKeyAndFeatureValues.Feature` （訊息）
- `FeatureViewDirectWriteResponse` （訊息）
- `FeatureViewDirectWriteResponse.WriteResponse` （訊息）
- `FeatureViewSync` （訊息）
- `FeatureViewSync.SyncSummary` （訊息）
- `Featurestore` （訊息）
- `Featurestore.OnlineServingConfig` （訊息）
- `Featurestore.OnlineServingConfig.Scaling` （訊息）
- `Featurestore.State` （列舉）
- `FeaturestoreMonitoringConfig` （訊息）
- `FeaturestoreMonitoringConfig.ImportFeaturesAnalysis` （訊息）
- `FeaturestoreMonitoringConfig.ImportFeaturesAnalysis.Baseline` （列舉）
- `FeaturestoreMonitoringConfig.ImportFeaturesAnalysis.State` （列舉）
- `FeaturestoreMonitoringConfig.SnapshotAnalysis` （訊息）
- `FeaturestoreMonitoringConfig.ThresholdConfig` （訊息）
- `FetchFeatureValuesRequest` （訊息）
- `FetchFeatureValuesResponse` （訊息）
- `FetchFeatureValuesResponse.FeatureNameValuePairList` （訊息）
- `FetchFeatureValuesResponse.FeatureNameValuePairList.FeatureNameValuePair` （訊息）
- `FileData` （訊息）
- `FileStatus` （訊息）
- `FileStatus.State` （列舉）
- `FilterSplit` （訊息）
- `FluencyInput` （訊息）
- `FluencyInstance` （訊息）
- `FluencyResult` （訊息）
- `FluencySpec` （訊息）
- `FractionSplit` （訊息）
- `FulfillmentInput` （訊息）
- `FulfillmentInstance` （訊息）
- `FulfillmentResult` （訊息）
- `FulfillmentSpec` （訊息）
- `FunctionCall` （訊息）
- `FunctionCallingConfig` （訊息）
- `FunctionCallingConfig.Mode` （列舉）
- `FunctionDeclaration` （訊息）
- `FunctionResponse` （訊息）
- `FunctionResponseBlob` （訊息）
- `FunctionResponseFileData` （訊息）
- `FunctionResponsePart` （訊息）
- `FunctionResponsePart.MediaProcessing` （列舉）
- `GatewayConfig` （訊息）
- `GatewayConfig.State` （列舉）
- `GcsDestination` （訊息）
- `GcsSource` （訊息）
- `GenAiAdvancedFeaturesConfig` （訊息）
- `GenAiAdvancedFeaturesConfig.RagConfig` （訊息）
- `GenerateContentRequest` （訊息）
- `GenerateContentResponse` （訊息）
- `GenerateContentResponse.PromptFeedback` （訊息）
- `GenerateContentResponse.PromptFeedback.BlockedReason` （列舉）
- `GenerateContentResponse.UsageMetadata` （訊息）
- `GenerateContentResponse.UsageMetadata.TrafficType` （列舉）
- `GenerateFetchAccessTokenRequest` （訊息）
- `GenerateFetchAccessTokenResponse` （訊息）
- `GenerateSyntheticDataRequest` （訊息）
- `GenerateSyntheticDataResponse` （訊息）
- `GenerateVideoResponse` （訊息）
- `GenerationConfig` （訊息）
- `GenerationConfig.MediaResolution` （列舉）
- `GenerationConfig.Modality` （列舉）
- `GenerationConfig.RoutingConfig` （訊息）
- `GenerationConfig.RoutingConfig.AutoRoutingMode` （訊息）
- `GenerationConfig.RoutingConfig.AutoRoutingMode.ModelRoutingPreference` （列舉）
- `GenerationConfig.RoutingConfig.ManualRoutingMode` （訊息）
- `GenerationConfig.ThinkingConfig` （訊息）
- `GenerationConfig.ThinkingConfig.ThinkingLevel` （列舉）
- `GenericOperationMetadata` （訊息）
- `GenieSource` （訊息）
- `GetAnnotationSpecRequest` （訊息）
- `GetArtifactRequest` （訊息）
- `GetBatchPredictionJobRequest` （訊息）
- `GetCachedContentRequest` （訊息）
- `GetContextRequest` （訊息）
- `GetCustomJobRequest` （訊息）
- `GetDatasetRequest` （訊息）
- `GetDatasetVersionRequest` （訊息）
- `GetDeploymentResourcePoolRequest` （訊息）
- `GetEndpointRequest` （訊息）
- `GetEntityTypeRequest` （訊息）
- `GetExecutionRequest` （訊息）
- `GetFeatureGroupRequest` （訊息）
- `GetFeatureOnlineStoreRequest` （訊息）
- `GetFeatureRequest` （訊息）
- `GetFeatureViewRequest` （訊息）
- `GetFeatureViewSyncRequest` （訊息）
- `GetFeaturestoreRequest` （訊息）
- `GetHyperparameterTuningJobRequest` （訊息）
- `GetIndexEndpointRequest` （訊息）
- `GetIndexRequest` （訊息）
- `GetMetadataSchemaRequest` （訊息）
- `GetMetadataStoreRequest` （訊息）
- `GetModelDeploymentMonitoringJobRequest` （訊息）
- `GetModelEvaluationRequest` （訊息）
- `GetModelEvaluationSliceRequest` （訊息）
- `GetModelRequest` （訊息）
- `GetNasJobRequest` （訊息）
- `GetNasTrialDetailRequest` （訊息）
- `GetNotebookExecutionJobRequest` （訊息）
- `GetNotebookRuntimeRequest` （訊息）
- `GetNotebookRuntimeTemplateRequest` （訊息）
- `GetPersistentResourceRequest` （訊息）
- `GetPipelineJobRequest` （訊息）
- `GetPublisherModelRequest` （訊息）
- `GetRagCorpusRequest` （訊息）
- `GetRagEngineConfigRequest` （訊息）
- `GetRagFileRequest` （訊息）
- `GetReasoningEngineRequest` （訊息）
- `GetResponseRequest` （訊息）
- `GetSandboxEnvironmentRequest` （訊息）
- `GetSandboxEnvironmentSnapshotRequest` （訊息）
- `GetSandboxEnvironmentTemplateRequest` （訊息）
- `GetScheduleRequest` （訊息）
- `GetSemanticGovernancePolicyEngineRequest` （訊息）
- `GetSemanticGovernancePolicyRequest` （訊息）
- `GetServingProfileRequest` （訊息）
- `GetSessionRequest` （訊息）
- `GetSpecialistPoolRequest` （訊息）
- `GetStudyRequest` （訊息）
- `GetTensorboardExperimentRequest` （訊息）
- `GetTensorboardRequest` （訊息）
- `GetTensorboardRunRequest` （訊息）
- `GetTensorboardTimeSeriesRequest` （訊息）
- `GetTrainingPipelineRequest` （訊息）
- `GetTrialRequest` （訊息）
- `GetTuningJobRequest` （訊息）
- `GoAway` （訊息）
- `GoogleDriveSource` （訊息）
- `GoogleDriveSource.ResourceId` （訊息）
- `GoogleDriveSource.ResourceId.ResourceType` （列舉）
- `GoogleMaps` （訊息）
- `GoogleSearchRetrieval` （訊息）
- `GroundednessInput` （訊息）
- `GroundednessInstance` （訊息）
- `GroundednessResult` （訊息）
- `GroundednessSpec` （訊息）
- `GroundingChunk` （訊息）
- `GroundingChunk.Maps` （訊息）
- `GroundingChunk.Maps.PlaceAnswerSources` （訊息）
- `GroundingChunk.Maps.PlaceAnswerSources.ReviewSnippet` （訊息）
- `GroundingChunk.RetrievedContext` （訊息）
- `GroundingChunk.Web` （訊息）
- `GroundingMetadata` （訊息）
- `GroundingMetadata.SourceFlaggingUri` （訊息）
- `GroundingSupport` （訊息）
- `HarmCategory` （列舉）
- `HistoryConfig` （訊息）
- `HyperparameterTuningJob` （訊息）
- `IdMatcher` （訊息）
- `ImageConfig` （訊息）
- `ImageConfig.ImageOutputOptions` （訊息）
- `ImageConfig.PersonGeneration` （列舉）
- `ImageConfig.ProminentPeople` （列舉）
- `ImageResponseFormat` （訊息）
- `ImageResponseFormat.AspectRatio` （列舉）
- `ImageResponseFormat.ImageSize` （列舉）
- `ImageResponseFormat.MimeType` （列舉）
- `ImportDataConfig` （訊息）
- `ImportDataOperationMetadata` （訊息）
- `ImportDataRequest` （訊息）
- `ImportDataResponse` （訊息）
- `ImportFeatureValuesOperationMetadata` （訊息）
- `ImportFeatureValuesRequest` （訊息）
- `ImportFeatureValuesRequest.FeatureSpec` （訊息）
- `ImportFeatureValuesResponse` （訊息）
- `ImportModelEvaluationRequest` （訊息）
- `ImportRagFilesConfig` （訊息）
- `ImportRagFilesOperationMetadata` （訊息）
- `ImportRagFilesRequest` （訊息）
- `ImportRagFilesResponse` （訊息）
- `Index` （訊息）
- `Index.IndexUpdateMethod` （列舉）
- `IndexDatapoint` （訊息）
- `IndexDatapoint.CrowdingTag` （訊息）
- `IndexDatapoint.NumericRestriction` （訊息）
- `IndexDatapoint.NumericRestriction.Operator` （列舉）
- `IndexDatapoint.Restriction` （訊息）
- `IndexDatapoint.SparseEmbedding` （訊息）
- `IndexEndpoint` （訊息）
- `IndexPrivateEndpoints` （訊息）
- `IndexStats` （訊息）
- `InputDataConfig` （訊息）
- `Int64Array` （訊息）
- `IntegratedGradientsAttribution` （訊息）
- `InvokeReasoningEngineRequest` （訊息）
- `JiraSource` （訊息）
- `JiraSource.JiraQueries` （訊息）
- `JobState` （列舉）
- `KeepAliveProbe` （訊息）
- `KeepAliveProbe.HttpGet` （訊息）
- `LLMBasedMetricSpec` （訊息）
- `LargeModelReference` （訊息）
- `LineageSubgraph` （訊息）
- `ListAnnotationsRequest` （訊息）
- `ListAnnotationsResponse` （訊息）
- `ListArtifactsRequest` （訊息）
- `ListArtifactsResponse` （訊息）
- `ListBatchPredictionJobsRequest` （訊息）
- `ListBatchPredictionJobsResponse` （訊息）
- `ListCachedContentsRequest` （訊息）
- `ListCachedContentsResponse` （訊息）
- `ListContextsRequest` （訊息）
- `ListContextsResponse` （訊息）
- `ListCustomJobsRequest` （訊息）
- `ListCustomJobsResponse` （訊息）
- `ListDataItemsRequest` （訊息）
- `ListDataItemsResponse` （訊息）
- `ListDatasetVersionsRequest` （訊息）
- `ListDatasetVersionsResponse` （訊息）
- `ListDatasetsRequest` （訊息）
- `ListDatasetsResponse` （訊息）
- `ListDeploymentResourcePoolsRequest` （訊息）
- `ListDeploymentResourcePoolsResponse` （訊息）
- `ListEndpointsRequest` （訊息）
- `ListEndpointsResponse` （訊息）
- `ListEntityTypesRequest` （訊息）
- `ListEntityTypesResponse` （訊息）
- `ListEventsRequest` （訊息）
- `ListEventsResponse` （訊息）
- `ListExecutionsRequest` （訊息）
- `ListExecutionsResponse` （訊息）
- `ListFeatureGroupsRequest` （訊息）
- `ListFeatureGroupsResponse` （訊息）
- `ListFeatureOnlineStoresRequest` （訊息）
- `ListFeatureOnlineStoresResponse` （訊息）
- `ListFeatureViewSyncsRequest` （訊息）
- `ListFeatureViewSyncsResponse` （訊息）
- `ListFeatureViewsRequest` （訊息）
- `ListFeatureViewsResponse` （訊息）
- `ListFeaturesRequest` （訊息）
- `ListFeaturesResponse` （訊息）
- `ListFeaturestoresRequest` （訊息）
- `ListFeaturestoresResponse` （訊息）
- `ListHyperparameterTuningJobsRequest` （訊息）
- `ListHyperparameterTuningJobsResponse` （訊息）
- `ListIndexEndpointsRequest` （訊息）
- `ListIndexEndpointsResponse` （訊息）
- `ListIndexesRequest` （訊息）
- `ListIndexesResponse` （訊息）
- `ListMetadataSchemasRequest` （訊息）
- `ListMetadataSchemasResponse` （訊息）
- `ListMetadataStoresRequest` （訊息）
- `ListMetadataStoresResponse` （訊息）
- `ListModelDeploymentMonitoringJobsRequest` （訊息）
- `ListModelDeploymentMonitoringJobsResponse` （訊息）
- `ListModelEvaluationSlicesRequest` （訊息）
- `ListModelEvaluationSlicesResponse` （訊息）
- `ListModelEvaluationsRequest` （訊息）
- `ListModelEvaluationsResponse` （訊息）
- `ListModelVersionCheckpointsRequest` （訊息）
- `ListModelVersionCheckpointsResponse` （訊息）
- `ListModelVersionsRequest` （訊息）
- `ListModelVersionsResponse` （訊息）
- `ListModelsRequest` （訊息）
- `ListModelsResponse` （訊息）
- `ListNasJobsRequest` （訊息）
- `ListNasJobsResponse` （訊息）
- `ListNasTrialDetailsRequest` （訊息）
- `ListNasTrialDetailsResponse` （訊息）
- `ListNotebookExecutionJobsRequest` （訊息）
- `ListNotebookExecutionJobsResponse` （訊息）
- `ListNotebookRuntimeTemplatesRequest` （訊息）
- `ListNotebookRuntimeTemplatesResponse` （訊息）
- `ListNotebookRuntimesRequest` （訊息）
- `ListNotebookRuntimesResponse` （訊息）
- `ListOptimalTrialsRequest` （訊息）
- `ListOptimalTrialsResponse` （訊息）
- `ListPersistentResourcesRequest` （訊息）
- `ListPersistentResourcesResponse` （訊息）
- `ListPipelineJobsRequest` （訊息）
- `ListPipelineJobsResponse` （訊息）
- `ListRagCorporaRequest` （訊息）
- `ListRagCorporaResponse` （訊息）
- `ListRagFilesRequest` （訊息）
- `ListRagFilesResponse` （訊息）
- `ListReasoningEnginesRequest` （訊息）
- `ListReasoningEnginesResponse` （訊息）
- `ListSandboxEnvironmentSnapshotsRequest` （訊息）
- `ListSandboxEnvironmentSnapshotsResponse` （訊息）
- `ListSandboxEnvironmentTemplatesRequest` （訊息）
- `ListSandboxEnvironmentTemplatesResponse` （訊息）
- `ListSandboxEnvironmentsRequest` （訊息）
- `ListSandboxEnvironmentsResponse` （訊息）
- `ListSavedQueriesRequest` （訊息）
- `ListSavedQueriesResponse` （訊息）
- `ListSchedulesRequest` （訊息）
- `ListSchedulesResponse` （訊息）
- `ListSemanticGovernancePoliciesRequest` （訊息）
- `ListSemanticGovernancePoliciesResponse` （訊息）
- `ListServingProfilesRequest` （訊息）
- `ListServingProfilesResponse` （訊息）
- `ListSessionsRequest` （訊息）
- `ListSessionsResponse` （訊息）
- `ListSpecialistPoolsRequest` （訊息）
- `ListSpecialistPoolsResponse` （訊息）
- `ListStudiesRequest` （訊息）
- `ListStudiesResponse` （訊息）
- `ListTensorboardExperimentsRequest` （訊息）
- `ListTensorboardExperimentsResponse` （訊息）
- `ListTensorboardRunsRequest` （訊息）
- `ListTensorboardRunsResponse` （訊息）
- `ListTensorboardTimeSeriesRequest` （訊息）
- `ListTensorboardTimeSeriesResponse` （訊息）
- `ListTensorboardsRequest` （訊息）
- `ListTensorboardsResponse` （訊息）
- `ListTrainingPipelinesRequest` （訊息）
- `ListTrainingPipelinesResponse` （訊息）
- `ListTrialsRequest` （訊息）
- `ListTrialsResponse` （訊息）
- `ListTuningJobsRequest` （訊息）
- `ListTuningJobsResponse` （訊息）
- `LogprobsResult` （訊息）
- `LogprobsResult.Candidate` （訊息）
- `LogprobsResult.TopCandidates` （訊息）
- `LookupStudyRequest` （訊息）
- `LustreMount` （訊息）
- `MachineSpec` （訊息）
- `ManualBatchTuningParameters` （訊息）
- `Measurement` （訊息）
- `Measurement.Metric` （訊息）
- `MergeVersionAliasesRequest` （訊息）
- `Metadata` （訊息）
- `MetadataSchema` （訊息）
- `MetadataSchema.MetadataSchemaType` （列舉）
- `MetadataStore` （訊息）
- `MetadataStore.DataplexConfig` （訊息）
- `MetadataStore.MetadataStoreState` （訊息）
- `Metric` （訊息）
- `Metric.AggregationMetric` （列舉）
- `MetricResult` （訊息）
- `MetricxInput` （訊息）
- `MetricxInstance` （訊息）
- `MetricxResult` （訊息）
- `MetricxSpec` （訊息）
- `MetricxSpec.MetricxVersion` （列舉）
- `MigratableResource` （訊息）
- `MigratableResource.AutomlDataset` （訊息）
- `MigratableResource.AutomlModel` （訊息）
- `MigratableResource.DataLabelingDataset` （訊息）
- `MigratableResource.DataLabelingDataset.DataLabelingAnnotatedDataset` （訊息）
- `MigratableResource.MlEngineModelVersion` （訊息）
- `MigrateResourceRequest` （訊息）
- `MigrateResourceRequest.MigrateAutomlDatasetConfig` （訊息）
- `MigrateResourceRequest.MigrateAutomlModelConfig` （訊息）
- `MigrateResourceRequest.MigrateDataLabelingDatasetConfig` （訊息）
- `MigrateResourceRequest.MigrateDataLabelingDatasetConfig.MigrateDataLabelingAnnotatedDatasetConfig` （訊息）
- `MigrateResourceRequest.MigrateMlEngineModelVersionConfig` （訊息）
- `MigrateResourceResponse` （訊息）
- `Modality` （列舉）
- `ModalityTokenCount` （訊息）
- `Model` （訊息）
- `Model.BaseModelSource` （訊息）
- `Model.DataStats` （訊息）
- `Model.DeploymentResourcesType` （列舉）
- `Model.ExportFormat` （訊息）
- `Model.ExportFormat.ExportableContent` （列舉）
- `Model.OriginalModelInfo` （訊息）
- `ModelArmorConfig` （訊息）
- `ModelContainerSpec` （訊息）
- `ModelDeploymentMonitoringBigQueryTable` （訊息）
- `ModelDeploymentMonitoringBigQueryTable.LogSource` （列舉）
- `ModelDeploymentMonitoringBigQueryTable.LogType` （列舉）
- `ModelDeploymentMonitoringJob` （訊息）
- `ModelDeploymentMonitoringJob.LatestMonitoringPipelineMetadata` （訊息）
- `ModelDeploymentMonitoringJob.MonitoringScheduleState` （列舉）
- `ModelDeploymentMonitoringObjectiveConfig` （訊息）
- `ModelDeploymentMonitoringObjectiveType` （列舉）
- `ModelDeploymentMonitoringScheduleConfig` （訊息）
- `ModelEvaluation` （訊息）
- `ModelEvaluation.ModelEvaluationExplanationSpec` （訊息）
- `ModelEvaluationSlice` （訊息）
- `ModelEvaluationSlice.Slice` （訊息）
- `ModelEvaluationSlice.Slice.SliceSpec` （訊息）
- `ModelEvaluationSlice.Slice.SliceSpec.Range` （訊息）
- `ModelEvaluationSlice.Slice.SliceSpec.SliceConfig` （訊息）
- `ModelEvaluationSlice.Slice.SliceSpec.Value` （訊息）
- `ModelExplanation` （訊息）
- `ModelGardenSource` （訊息）
- `ModelMonitoringAlertConfig` （訊息）
- `ModelMonitoringAlertConfig.EmailAlertConfig` （訊息）
- `ModelMonitoringObjectiveConfig` （訊息）
- `ModelMonitoringObjectiveConfig.ExplanationConfig` （訊息）
- `ModelMonitoringObjectiveConfig.ExplanationConfig.ExplanationBaseline` （訊息）
- `ModelMonitoringObjectiveConfig.ExplanationConfig.ExplanationBaseline.PredictionFormat` （列舉）
- `ModelMonitoringObjectiveConfig.PredictionDriftDetectionConfig` （訊息）
- `ModelMonitoringObjectiveConfig.TrainingDataset` （訊息）
- `ModelMonitoringObjectiveConfig.TrainingPredictionSkewDetectionConfig` （訊息）
- `ModelMonitoringStatsAnomalies` （訊息）
- `ModelMonitoringStatsAnomalies.FeatureHistoricStatsAnomalies` （訊息）
- `ModelSourceInfo` （訊息）
- `ModelSourceInfo.ModelSourceType` （列舉）
- `ModelVersionCheckpoint` （訊息） **（已淘汰）**
- `MultiSpeakerVoiceConfig` （訊息）
- `MutateDeployedIndexOperationMetadata` （訊息）
- `MutateDeployedIndexRequest` （訊息）
- `MutateDeployedIndexResponse` （訊息）
- `MutateDeployedModelOperationMetadata` （訊息）
- `MutateDeployedModelRequest` （訊息）
- `MutateDeployedModelResponse` （訊息）
- `NasJob` （訊息）
- `NasJobOutput` （訊息）
- `NasJobOutput.MultiTrialJobOutput` （訊息）
- `NasJobSpec` （訊息）
- `NasJobSpec.MultiTrialAlgorithmSpec` （訊息）
- `NasJobSpec.MultiTrialAlgorithmSpec.MetricSpec` （訊息）
- `NasJobSpec.MultiTrialAlgorithmSpec.MetricSpec.GoalType` （列舉）
- `NasJobSpec.MultiTrialAlgorithmSpec.MultiTrialAlgorithm` （列舉）
- `NasJobSpec.MultiTrialAlgorithmSpec.SearchTrialSpec` （訊息）
- `NasJobSpec.MultiTrialAlgorithmSpec.TrainTrialSpec` （訊息）
- `NasTrial` （訊息）
- `NasTrial.State` （列舉）
- `NasTrialDetail` （訊息）
- `NearestNeighborQuery` （訊息）
- `NearestNeighborQuery.Embedding` （訊息）
- `NearestNeighborQuery.NumericFilter` （訊息）
- `NearestNeighborQuery.NumericFilter.Operator` （列舉）
- `NearestNeighborQuery.Parameters` （訊息）
- `NearestNeighborQuery.StringFilter` （訊息）
- `NearestNeighborSearchOperationMetadata` （訊息）
- `NearestNeighborSearchOperationMetadata.ContentValidationStats` （訊息）
- `NearestNeighborSearchOperationMetadata.RecordError` （訊息）
- `NearestNeighborSearchOperationMetadata.RecordError.RecordErrorType` （列舉）
- `NearestNeighbors` （訊息）
- `NearestNeighbors.Neighbor` （訊息）
- `Neighbor` （訊息）
- `NetworkSpec` （訊息）
- `NfsMount` （訊息）
- `NotebookEucConfig` （訊息）
- `NotebookExecutionJob` （訊息）
- `NotebookExecutionJob.CustomEnvironmentSpec` （訊息）
- `NotebookExecutionJob.DataformRepositorySource` （訊息）
- `NotebookExecutionJob.DirectNotebookSource` （訊息）
- `NotebookExecutionJob.GcsNotebookSource` （訊息）
- `NotebookExecutionJob.WorkbenchRuntime` （訊息）
- `NotebookExecutionJobView` （列舉）
- `NotebookIdleShutdownConfig` （訊息）
- `NotebookRuntime` （訊息）
- `NotebookRuntime.HealthState` （列舉）
- `NotebookRuntime.RuntimeState` （列舉）
- `NotebookRuntimeTemplate` （訊息）
- `NotebookRuntimeTemplateRef` （訊息）
- `NotebookRuntimeType` （列舉）
- `NotebookSoftwareConfig` （訊息）
- `OutputConfig` （訊息）
- `OutputFieldSpec` （訊息）
- `OutputFieldSpec.FieldType` （列舉）
- `OutputInfo` （訊息）
- `PSCAutomationConfig` （訊息）
- `PSCAutomationState` （列舉）
- `PairwiseChoice` （列舉）
- `PairwiseMetricInput` （訊息）
- `PairwiseMetricInstance` （訊息）
- `PairwiseMetricResult` （訊息）
- `PairwiseMetricSpec` （訊息）
- `PairwiseQuestionAnsweringQualityInput` （訊息）
- `PairwiseQuestionAnsweringQualityInstance` （訊息）
- `PairwiseQuestionAnsweringQualityResult` （訊息）
- `PairwiseQuestionAnsweringQualitySpec` （訊息）
- `PairwiseSummarizationQualityInput` （訊息）
- `PairwiseSummarizationQualityInstance` （訊息）
- `PairwiseSummarizationQualityResult` （訊息）
- `PairwiseSummarizationQualitySpec` （訊息）
- `Part` （訊息）
- `Part.MediaProcessing` （列舉）
- `Part.MediaResolution` （訊息）
- `Part.MediaResolution.Level` （列舉）
- `Part.ToolCall` （訊息）
- `Part.ToolResponse` （訊息）
- `PartialArg` （訊息）
- `PauseModelDeploymentMonitoringJobRequest` （訊息）
- `PauseSandboxEnvironmentOperationMetadata` （訊息）
- `PauseSandboxEnvironmentRequest` （訊息）
- `PauseScheduleRequest` （訊息）
- `PersistentDiskSpec` （訊息）
- `PersistentResource` （訊息）
- `PersistentResource.State` （列舉）
- `PipelineFailurePolicy` （列舉）
- `PipelineJob` （訊息）
- `PipelineJob.RuntimeConfig` （訊息）
- `PipelineJob.RuntimeConfig.InputArtifact` （訊息）
- `PipelineJobDetail` （訊息）
- `PipelineState` （列舉）
- `PipelineTaskDetail` （訊息）
- `PipelineTaskDetail.ArtifactList` （訊息）
- `PipelineTaskDetail.PipelineTaskStatus` （訊息）
- `PipelineTaskDetail.State` （列舉）
- `PipelineTaskExecutorDetail` （訊息）
- `PipelineTaskExecutorDetail.ContainerDetail` （訊息）
- `PipelineTaskExecutorDetail.CustomJobDetail` （訊息）
- `PipelineTemplateMetadata` （訊息）
- `PointwiseMetricInput` （訊息）
- `PointwiseMetricInstance` （訊息）
- `PointwiseMetricResult` （訊息）
- `PointwiseMetricSpec` （訊息）
- `Port` （訊息）
- `PostStartupScriptConfig` （訊息）
- `PostStartupScriptConfig.PostStartupScriptBehavior` （列舉）
- `PreTunedModel` （訊息）
- `PrebuiltVoiceConfig` （訊息）
- `PredefinedMetricSpec` （訊息）
- `PredefinedSplit` （訊息）
- `PredictRequest` （訊息）
- `PredictRequestResponseLoggingConfig` （訊息）
- `PredictResponse` （訊息）
- `PredictSchemata` （訊息）
- `Presets` （訊息）
- `Presets.Modality` （列舉）
- `Presets.Query` （列舉）
- `PrivateEndpoints` （訊息）
- `PrivateServiceConnectConfig` （訊息）
- `ProactivityConfig` （訊息）
- `Probe` （訊息）
- `Probe.ExecAction` （訊息）
- `Probe.GrpcAction` （訊息）
- `Probe.HttpGetAction` （訊息）
- `Probe.HttpHeader` （訊息）
- `Probe.TcpSocketAction` （訊息）
- `PscAutomatedEndpoints` （訊息）
- `PscInterfaceConfig` （訊息）
- `PublisherModel` （訊息）
- `PublisherModel.CallToAction` （訊息）
- `PublisherModel.CallToAction.Deploy` （訊息）
- `PublisherModel.CallToAction.Deploy.DeployMetadata` （訊息）
- `PublisherModel.CallToAction.DeployGke` （訊息）
- `PublisherModel.CallToAction.OpenFineTuningPipelines` （訊息）
- `PublisherModel.CallToAction.OpenNotebooks` （訊息）
- `PublisherModel.CallToAction.RegionalResourceReferences` （訊息）
- `PublisherModel.CallToAction.ViewRestApi` （訊息）
- `PublisherModel.Documentation` （訊息）
- `PublisherModel.LaunchStage` （列舉）
- `PublisherModel.OpenSourceCategory` （列舉）
- `PublisherModel.ResourceReference` （訊息）
- `PublisherModel.VersionState` （列舉）
- `PublisherModelView` （列舉）
- `PurgeArtifactsMetadata` （訊息）
- `PurgeArtifactsRequest` （訊息）
- `PurgeArtifactsResponse` （訊息）
- `PurgeContextsMetadata` （訊息）
- `PurgeContextsRequest` （訊息）
- `PurgeContextsResponse` （訊息）
- `PurgeExecutionsMetadata` （訊息）
- `PurgeExecutionsRequest` （訊息）
- `PurgeExecutionsResponse` （訊息）
- `PythonPackageSpec` （訊息）
- `QueryArtifactLineageSubgraphRequest` （訊息）
- `QueryContextLineageSubgraphRequest` （訊息）
- `QueryDeployedModelsRequest` （訊息）
- `QueryDeployedModelsResponse` （訊息）
- `QueryExecutionInputsAndOutputsRequest` （訊息）
- `QueryReasoningEngineRequest` （訊息）
- `QueryReasoningEngineResponse` （訊息）
- `QuestionAnsweringCorrectnessInput` （訊息）
- `QuestionAnsweringCorrectnessInstance` （訊息）
- `QuestionAnsweringCorrectnessResult` （訊息）
- `QuestionAnsweringCorrectnessSpec` （訊息）
- `QuestionAnsweringHelpfulnessInput` （訊息）
- `QuestionAnsweringHelpfulnessInstance` （訊息）
- `QuestionAnsweringHelpfulnessResult` （訊息）
- `QuestionAnsweringHelpfulnessSpec` （訊息）
- `QuestionAnsweringQualityInput` （訊息）
- `QuestionAnsweringQualityInstance` （訊息）
- `QuestionAnsweringQualityResult` （訊息）
- `QuestionAnsweringQualitySpec` （訊息）
- `QuestionAnsweringRelevanceInput` （訊息）
- `QuestionAnsweringRelevanceInstance` （訊息）
- `QuestionAnsweringRelevanceResult` （訊息）
- `QuestionAnsweringRelevanceSpec` （訊息）
- `RagChunk` （訊息）
- `RagChunk.PageSpan` （訊息）
- `RagContexts` （訊息）
- `RagContexts.Context` （訊息）
- `RagCorpus` （訊息）
- `RagEmbeddingModelConfig` （訊息）
- `RagEmbeddingModelConfig.VertexPredictionEndpoint` （訊息）
- `RagEngineConfig` （訊息）
- `RagFile` （訊息）
- `RagFileChunkingConfig` （訊息）
- `RagFileChunkingConfig.FixedLengthChunking` （訊息）
- `RagFileParsingConfig` （訊息）
- `RagFileParsingConfig.LayoutParser` （訊息）
- `RagFileParsingConfig.LlmParser` （訊息）
- `RagFileTransformationConfig` （訊息）
- `RagManagedDbConfig` （訊息）
- `RagManagedDbConfig.Basic` （訊息）
- `RagManagedDbConfig.Scaled` （訊息）
- `RagManagedDbConfig.Unprovisioned` （訊息）
- `RagQuery` （訊息）
- `RagRetrievalConfig` （訊息）
- `RagRetrievalConfig.Filter` （訊息）
- `RagRetrievalConfig.Ranking` （訊息）
- `RagRetrievalConfig.Ranking.LlmRanker` （訊息）
- `RagRetrievalConfig.Ranking.RankService` （訊息）
- `RagVectorDbConfig` （訊息）
- `RagVectorDbConfig.Pinecone` （訊息）
- `RagVectorDbConfig.RagManagedDb` （訊息）
- `RagVectorDbConfig.RagManagedDb.ANN` （訊息）
- `RagVectorDbConfig.RagManagedDb.KNN` （訊息）
- `RagVectorDbConfig.VertexVectorSearch` （訊息）
- `RawOutput` （訊息）
- `RawPredictRequest` （訊息）
- `RayLogsSpec` （訊息）
- `RayMetricSpec` （訊息）
- `RaySpec` （訊息）
- `ReadFeatureValuesRequest` （訊息）
- `ReadFeatureValuesResponse` （訊息）
- `ReadFeatureValuesResponse.EntityView` （訊息）
- `ReadFeatureValuesResponse.EntityView.Data` （訊息）
- `ReadFeatureValuesResponse.FeatureDescriptor` （訊息）
- `ReadFeatureValuesResponse.Header` （訊息）
- `ReadTensorboardBlobDataRequest` （訊息）
- `ReadTensorboardBlobDataResponse` （訊息）
- `ReadTensorboardSizeRequest` （訊息）
- `ReadTensorboardSizeResponse` （訊息）
- `ReadTensorboardTimeSeriesDataRequest` （訊息）
- `ReadTensorboardTimeSeriesDataResponse` （訊息）
- `ReadTensorboardUsageRequest` （訊息）
- `ReadTensorboardUsageResponse` （訊息）
- `ReadTensorboardUsageResponse.PerMonthUsageData` （訊息）
- `ReadTensorboardUsageResponse.PerUserUsageData` （訊息）
- `RealtimeInputConfig` （訊息）
- `RealtimeInputConfig.ActivityHandling` （列舉）
- `RealtimeInputConfig.AutomaticActivityDetection` （訊息）
- `RealtimeInputConfig.AutomaticActivityDetection.EndSensitivity` （列舉）
- `RealtimeInputConfig.AutomaticActivityDetection.StartSensitivity` （列舉）
- `RealtimeInputConfig.TurnCoverage` （列舉）
- `ReasoningEngine` （訊息）
- `ReasoningEngineSpec` （訊息）
- `ReasoningEngineSpec.ContainerSpec` （訊息）
- `ReasoningEngineSpec.DeploymentSpec` （訊息）
- `ReasoningEngineSpec.IdentityType` （列舉）
- `ReasoningEngineSpec.PackageSpec` （訊息）
- `ReasoningEngineSpec.SourceCodeSpec` （訊息）
- `ReasoningEngineSpec.SourceCodeSpec.AgentConfigSource` （訊息）
- `ReasoningEngineSpec.SourceCodeSpec.AgentConfigSource.AdkConfig` （訊息）
- `ReasoningEngineSpec.SourceCodeSpec.DeveloperConnectConfig` （訊息）
- `ReasoningEngineSpec.SourceCodeSpec.DeveloperConnectSource` （訊息）
- `ReasoningEngineSpec.SourceCodeSpec.ImageSpec` （訊息）
- `ReasoningEngineSpec.SourceCodeSpec.InlineSource` （訊息）
- `ReasoningEngineSpec.SourceCodeSpec.PythonSpec` （訊息）
- `RebaseTunedModelOperationMetadata` （訊息）
- `RebaseTunedModelRequest` （訊息）
- `RebootPersistentResourceOperationMetadata` （訊息）
- `RebootPersistentResourceRequest` （訊息）
- `RemoveContextChildrenRequest` （訊息）
- `RemoveContextChildrenResponse` （訊息）
- `RemoveDatapointsRequest` （訊息）
- `RemoveDatapointsResponse` （訊息）
- `ReplicatedVoiceConfig` （訊息）
- `ReservationAffinity` （訊息）
- `ReservationAffinity.Type` （列舉）
- `ResourcePool` （訊息）
- `ResourcePool.AutoscalingSpec` （訊息）
- `ResourceRuntime` （訊息）
- `ResourceRuntimeSpec` （訊息）
- `ResourcesConsumed` （訊息）
- `ResponseFormat` （訊息）
- `ResponseFormat.DeliveryMode` （列舉）
- `RestoreDatasetVersionOperationMetadata` （訊息）
- `RestoreDatasetVersionRequest` （訊息）
- `ResumeModelDeploymentMonitoringJobRequest` （訊息）
- `ResumeSandboxEnvironmentOperationMetadata` （訊息）
- `ResumeSandboxEnvironmentRequest` （訊息）
- `ResumeScheduleRequest` （訊息）
- `Retrieval` （訊息）
- `RetrievalConfig` （訊息）
- `RetrievalMetadata` （訊息）
- `RetrieveContextsRequest` （訊息）
- `RetrieveContextsRequest.VertexRagStore` （訊息）
- `RetrieveContextsRequest.VertexRagStore.RagResource` （訊息）
- `RetrieveContextsResponse` （訊息）
- `RougeInput` （訊息）
- `RougeInstance` （訊息）
- `RougeMetricValue` （訊息）
- `RougeResults` （訊息）
- `RougeSpec` （訊息）
- `SafetyInput` （訊息）
- `SafetyInstance` （訊息）
- `SafetyRating` （訊息）
- `SafetyRating.HarmProbability` （列舉）
- `SafetyRating.HarmSeverity` （列舉）
- `SafetyResult` （訊息）
- `SafetySetting` （訊息）
- `SafetySetting.HarmBlockMethod` （列舉）
- `SafetySetting.HarmBlockThreshold` （列舉）
- `SafetySpec` （訊息）
- `SampledShapleyAttribution` （訊息）
- `SamplingStrategy` （訊息）
- `SamplingStrategy.RandomSampleConfig` （訊息）
- `SandboxEnvironment` （訊息）
- `SandboxEnvironment.ConnectionInfo` （訊息）
- `SandboxEnvironment.State` （列舉）
- `SandboxEnvironmentSnapshot` （訊息）
- `SandboxEnvironmentSnapshot.PostSnapshotAction` （列舉）
- `SandboxEnvironmentSpec` （訊息）
- `SandboxEnvironmentSpec.CodeExecutionEnvironment` （訊息）
- `SandboxEnvironmentSpec.CodeExecutionEnvironment.Language` （列舉）
- `SandboxEnvironmentSpec.MachineConfig` （列舉）
- `SandboxEnvironmentSpec.ShellEnvironment` （訊息）
- `SandboxEnvironmentTemplate` （訊息）
- `SandboxEnvironmentTemplate.CustomContainerEnvironment` （訊息）
- `SandboxEnvironmentTemplate.CustomContainerSpec` （訊息）
- `SandboxEnvironmentTemplate.DefaultContainerEnvironment` （訊息）
- `SandboxEnvironmentTemplate.DefaultContainerEnvironment.DefaultContainerCategory` （列舉）
- `SandboxEnvironmentTemplate.EgressControlConfig` （訊息）
- `SandboxEnvironmentTemplate.EgressControlConfig.DnsPeeringConfig` （訊息）
- `SandboxEnvironmentTemplate.NetworkPort` （訊息）
- `SandboxEnvironmentTemplate.NetworkPort.Protocol` （列舉）
- `SandboxEnvironmentTemplate.ResourceRequirements` （訊息）
- `SandboxEnvironmentTemplate.State` （列舉）
- `SavedQuery` （訊息）
- `Scalar` （訊息）
- `Schedule` （訊息）
- `Schedule.RunResponse` （訊息）
- `Schedule.State` （列舉）
- `Scheduling` （訊息）
- `Scheduling.Strategy` （列舉）
- `Schema` （訊息）
- `SearchDataItemsRequest` （訊息）
- `SearchDataItemsRequest.OrderByAnnotation` （訊息）
- `SearchDataItemsResponse` （訊息）
- `SearchEntryPoint` （訊息）
- `SearchFeaturesRequest` （訊息）
- `SearchFeaturesResponse` （訊息）
- `SearchMigratableResourcesRequest` （訊息）
- `SearchMigratableResourcesResponse` （訊息）
- `SearchModelDeploymentMonitoringStatsAnomaliesRequest` （訊息）
- `SearchModelDeploymentMonitoringStatsAnomaliesRequest.StatsAnomaliesObjective` （訊息）
- `SearchModelDeploymentMonitoringStatsAnomaliesResponse` （訊息）
- `SearchNearestEntitiesRequest` （訊息）
- `SearchNearestEntitiesResponse` （訊息）
- `SecretEnvVar` （訊息）
- `SecretRef` （訊息）
- `Segment` （訊息）
- `SemanticGovernancePolicy` （訊息）
- `SemanticGovernancePolicy.McpTool` （訊息）
- `SemanticGovernancePolicyEngine` （訊息）
- `SemanticGovernancePolicyEngine.State` （列舉）
- `ServiceAccountSpec` （訊息）
- `ServingProfile` （訊息）
- `ServingProfile.CmekConfig` （訊息）
- `ServingProfile.ServingProfileScope` （列舉）
- `Session` （訊息）
- `SessionEvent` （訊息）
- `SessionResumptionConfig` （訊息）
- `SessionResumptionUpdate` （訊息）
- `SharePointSources` （訊息）
- `SharePointSources.SharePointSource` （訊息）
- `ShieldedVmConfig` （訊息）
- `SlackSource` （訊息）
- `SlackSource.SlackChannels` （訊息）
- `SlackSource.SlackChannels.SlackChannel` （訊息）
- `SmoothGradConfig` （訊息）
- `SnapshotSandboxEnvironmentOperationMetadata` （訊息）
- `SnapshotSandboxEnvironmentRequest` （訊息）
- `SpeakerVoiceConfig` （訊息）
- `SpecialistPool` （訊息）
- `SpeculativeDecodingSpec` （訊息）
- `SpeculativeDecodingSpec.DraftModelSpeculation` （訊息）
- `SpeculativeDecodingSpec.NgramSpeculation` （訊息）
- `SpeechConfig` （訊息）
- `StartNotebookRuntimeOperationMetadata` （訊息）
- `StartNotebookRuntimeRequest` （訊息）
- `StartNotebookRuntimeResponse` （訊息）
- `StopNotebookRuntimeOperationMetadata` （訊息）
- `StopNotebookRuntimeRequest` （訊息）
- `StopNotebookRuntimeResponse` （訊息）
- `StopTrialRequest` （訊息）
- `StratifiedSplit` （訊息）
- `StreamDirectPredictRequest` （訊息）
- `StreamDirectPredictResponse` （訊息）
- `StreamDirectRawPredictRequest` （訊息）
- `StreamDirectRawPredictResponse` （訊息）
- `StreamQueryReasoningEngineRequest` （訊息）
- `StreamRawPredictRequest` （訊息）
- `StreamingPredictRequest` （訊息）
- `StreamingPredictResponse` （訊息）
- `StreamingRawPredictRequest` （訊息）
- `StreamingRawPredictResponse` （訊息）
- `StreamingReadFeatureValuesRequest` （訊息）
- `StringArray` （訊息）
- `StructFieldValue` （訊息）
- `StructValue` （訊息）
- `Study` （訊息）
- `Study.State` （列舉）
- `StudySpec` （訊息）
- `StudySpec.Algorithm` （列舉）
- `StudySpec.ConvexAutomatedStoppingSpec` （訊息）
- `StudySpec.DecayCurveAutomatedStoppingSpec` （訊息）
- `StudySpec.MeasurementSelectionType` （列舉）
- `StudySpec.MedianAutomatedStoppingSpec` （訊息）
- `StudySpec.MetricSpec` （訊息）
- `StudySpec.MetricSpec.GoalType` （列舉）
- `StudySpec.MetricSpec.SafetyMetricConfig` （訊息）
- `StudySpec.ObservationNoise` （列舉）
- `StudySpec.ParameterSpec` （訊息）
- `StudySpec.ParameterSpec.CategoricalValueSpec` （訊息）
- `StudySpec.ParameterSpec.ConditionalParameterSpec` （訊息）
- `StudySpec.ParameterSpec.ConditionalParameterSpec.CategoricalValueCondition` （訊息）
- `StudySpec.ParameterSpec.ConditionalParameterSpec.DiscreteValueCondition` （訊息）
- `StudySpec.ParameterSpec.ConditionalParameterSpec.IntValueCondition` （訊息）
- `StudySpec.ParameterSpec.DiscreteValueSpec` （訊息）
- `StudySpec.ParameterSpec.DoubleValueSpec` （訊息）
- `StudySpec.ParameterSpec.IntegerValueSpec` （訊息）
- `StudySpec.ParameterSpec.ScaleType` （列舉）
- `StudySpec.StudyStoppingConfig` （訊息）
- `StudyTimeConstraint` （訊息）
- `SuggestTrialsMetadata` （訊息）
- `SuggestTrialsRequest` （訊息）
- `SuggestTrialsResponse` （訊息）
- `SummarizationHelpfulnessInput` （訊息）
- `SummarizationHelpfulnessInstance` （訊息）
- `SummarizationHelpfulnessResult` （訊息）
- `SummarizationHelpfulnessSpec` （訊息）
- `SummarizationQualityInput` （訊息）
- `SummarizationQualityInstance` （訊息）
- `SummarizationQualityResult` （訊息）
- `SummarizationQualitySpec` （訊息）
- `SummarizationVerbosityInput` （訊息）
- `SummarizationVerbosityInstance` （訊息）
- `SummarizationVerbosityResult` （訊息）
- `SummarizationVerbositySpec` （訊息）
- `SupervisedHyperParameters` （訊息）
- `SupervisedHyperParameters.AdapterSize` （列舉）
- `SupervisedTuningDataStats` （訊息）
- `SupervisedTuningDatasetDistribution` （訊息）
- `SupervisedTuningDatasetDistribution.DatasetBucket` （訊息）
- `SupervisedTuningSpec` （訊息）
- `SyncFeatureViewRequest` （訊息）
- `SyncFeatureViewResponse` （訊息）
- `SyntheticExample` （訊息）
- `SyntheticField` （訊息）
- `TFRecordDestination` （訊息）
- `TaskDescriptionStrategy` （訊息）
- `Tensor` （訊息）
- `Tensor.DataType` （列舉）
- `Tensorboard` （訊息）
- `TensorboardBlob` （訊息）
- `TensorboardBlobSequence` （訊息）
- `TensorboardExperiment` （訊息）
- `TensorboardRun` （訊息）
- `TensorboardTensor` （訊息）
- `TensorboardTimeSeries` （訊息）
- `TensorboardTimeSeries.Metadata` （訊息）
- `TensorboardTimeSeries.ValueType` （列舉）
- `TextResponseFormat` （訊息）
- `TextResponseFormat.MimeType` （列舉）
- `ThresholdConfig` （訊息）
- `TimeSeriesData` （訊息）
- `TimeSeriesDataPoint` （訊息）
- `TimestampSplit` （訊息）
- `TokensInfo` （訊息）
- `Tool` （訊息）
- `Tool.CodeExecution` （訊息）
- `Tool.ComputerUse` （訊息）
- `Tool.ComputerUse.Environment` （列舉）
- `Tool.ExaAiSearch` （訊息）
- `Tool.GoogleSearch` （訊息）
- `Tool.ParallelAiSearch` （訊息）
- `Tool.PhishBlockThreshold` （列舉）
- `ToolCall` （訊息）
- `ToolCallValidInput` （訊息）
- `ToolCallValidInstance` （訊息）
- `ToolCallValidMetricValue` （訊息）
- `ToolCallValidResults` （訊息）
- `ToolCallValidSpec` （訊息）
- `ToolConfig` （訊息）
- `ToolNameMatchInput` （訊息）
- `ToolNameMatchInstance` （訊息）
- `ToolNameMatchMetricValue` （訊息）
- `ToolNameMatchResults` （訊息）
- `ToolNameMatchSpec` （訊息）
- `ToolParameterKVMatchInput` （訊息）
- `ToolParameterKVMatchInstance` （訊息）
- `ToolParameterKVMatchMetricValue` （訊息）
- `ToolParameterKVMatchResults` （訊息）
- `ToolParameterKVMatchSpec` （訊息）
- `ToolParameterKeyMatchInput` （訊息）
- `ToolParameterKeyMatchInstance` （訊息）
- `ToolParameterKeyMatchMetricValue` （訊息）
- `ToolParameterKeyMatchResults` （訊息）
- `ToolParameterKeyMatchSpec` （訊息）
- `ToolType` （列舉）
- `TrainingPipeline` （訊息）
- `Trajectory` （訊息）
- `TrajectoryAnyOrderMatchInput` （訊息）
- `TrajectoryAnyOrderMatchInstance` （訊息）
- `TrajectoryAnyOrderMatchMetricValue` （訊息）
- `TrajectoryAnyOrderMatchResults` （訊息）
- `TrajectoryAnyOrderMatchSpec` （訊息）
- `TrajectoryExactMatchInput` （訊息）
- `TrajectoryExactMatchInstance` （訊息）
- `TrajectoryExactMatchMetricValue` （訊息）
- `TrajectoryExactMatchResults` （訊息）
- `TrajectoryExactMatchSpec` （訊息）
- `TrajectoryInOrderMatchInput` （訊息）
- `TrajectoryInOrderMatchInstance` （訊息）
- `TrajectoryInOrderMatchMetricValue` （訊息）
- `TrajectoryInOrderMatchResults` （訊息）
- `TrajectoryInOrderMatchSpec` （訊息）
- `TrajectoryPrecisionInput` （訊息）
- `TrajectoryPrecisionInstance` （訊息）
- `TrajectoryPrecisionMetricValue` （訊息）
- `TrajectoryPrecisionResults` （訊息）
- `TrajectoryPrecisionSpec` （訊息）
- `TrajectoryRecallInput` （訊息）
- `TrajectoryRecallInstance` （訊息）
- `TrajectoryRecallMetricValue` （訊息）
- `TrajectoryRecallResults` （訊息）
- `TrajectoryRecallSpec` （訊息）
- `TrajectorySingleToolUseInput` （訊息）
- `TrajectorySingleToolUseInstance` （訊息）
- `TrajectorySingleToolUseMetricValue` （訊息）
- `TrajectorySingleToolUseResults` （訊息）
- `TrajectorySingleToolUseSpec` （訊息）
- `Transcription` （訊息）
- `Trial` （訊息）
- `Trial.Parameter` （訊息）
- `Trial.State` （列舉）
- `TrialContext` （訊息）
- `TunedModel` （訊息）
- `TunedModelCheckpoint` （訊息）
- `TunedModelRef` （訊息）
- `TuningDataStats` （訊息）
- `TuningJob` （訊息）
- `Type` （列舉）
- `UndeployIndexOperationMetadata` （訊息）
- `UndeployIndexRequest` （訊息）
- `UndeployIndexResponse` （訊息）
- `UndeployModelOperationMetadata` （訊息）
- `UndeployModelRequest` （訊息）
- `UndeployModelResponse` （訊息）
- `UnmanagedContainerModel` （訊息）
- `UpdateArtifactRequest` （訊息）
- `UpdateCachedContentRequest` （訊息）
- `UpdateContextRequest` （訊息）
- `UpdateDatasetRequest` （訊息）
- `UpdateDatasetVersionRequest` （訊息）
- `UpdateDeploymentResourcePoolOperationMetadata` （訊息）
- `UpdateDeploymentResourcePoolRequest` （訊息）
- `UpdateEndpointLongRunningRequest` （訊息）
- `UpdateEndpointOperationMetadata` （訊息）
- `UpdateEndpointRequest` （訊息）
- `UpdateEntityTypeRequest` （訊息）
- `UpdateExecutionRequest` （訊息）
- `UpdateExplanationDatasetOperationMetadata` （訊息）
- `UpdateExplanationDatasetRequest` （訊息）
- `UpdateExplanationDatasetResponse` （訊息）
- `UpdateFeatureGroupOperationMetadata` （訊息）
- `UpdateFeatureGroupRequest` （訊息）
- `UpdateFeatureOnlineStoreOperationMetadata` （訊息）
- `UpdateFeatureOnlineStoreRequest` （訊息）
- `UpdateFeatureOperationMetadata` （訊息）
- `UpdateFeatureRequest` （訊息）
- `UpdateFeatureViewOperationMetadata` （訊息）
- `UpdateFeatureViewRequest` （訊息）
- `UpdateFeaturestoreOperationMetadata` （訊息）
- `UpdateFeaturestoreRequest` （訊息）
- `UpdateIndexEndpointRequest` （訊息）
- `UpdateIndexOperationMetadata` （訊息）
- `UpdateIndexRequest` （訊息）
- `UpdateModelDeploymentMonitoringJobOperationMetadata` （訊息）
- `UpdateModelDeploymentMonitoringJobRequest` （訊息）
- `UpdateModelRequest` （訊息）
- `UpdateNotebookRuntimeTemplateRequest` （訊息）
- `UpdatePersistentResourceOperationMetadata` （訊息）
- `UpdatePersistentResourceRequest` （訊息）
- `UpdateRagCorpusOperationMetadata` （訊息）
- `UpdateRagCorpusRequest` （訊息）
- `UpdateRagEngineConfigOperationMetadata` （訊息）
- `UpdateRagEngineConfigRequest` （訊息）
- `UpdateReasoningEngineOperationMetadata` （訊息）
- `UpdateReasoningEngineRequest` （訊息）
- `UpdateScheduleRequest` （訊息）
- `UpdateSemanticGovernancePolicyEngineOperationMetadata` （訊息）
- `UpdateSemanticGovernancePolicyEngineRequest` （訊息）
- `UpdateSemanticGovernancePolicyOperationMetadata` （訊息）
- `UpdateSemanticGovernancePolicyRequest` （訊息）
- `UpdateServingProfileRequest` （訊息）
- `UpdateSessionRequest` （訊息）
- `UpdateSpecialistPoolOperationMetadata` （訊息）
- `UpdateSpecialistPoolRequest` （訊息）
- `UpdateTensorboardExperimentRequest` （訊息）
- `UpdateTensorboardOperationMetadata` （訊息）
- `UpdateTensorboardRequest` （訊息）
- `UpdateTensorboardRunRequest` （訊息）
- `UpdateTensorboardTimeSeriesRequest` （訊息）
- `UpgradeNotebookRuntimeOperationMetadata` （訊息）
- `UpgradeNotebookRuntimeRequest` （訊息）
- `UpgradeNotebookRuntimeResponse` （訊息）
- `UploadModelOperationMetadata` （訊息）
- `UploadModelRequest` （訊息）
- `UploadModelResponse` （訊息）
- `UploadRagFileConfig` （訊息）
- `UpsertDatapointsRequest` （訊息）
- `UpsertDatapointsResponse` （訊息）
- `UrlContext` （訊息）
- `UrlContextMetadata` （訊息）
- `UrlMetadata` （訊息）
- `UrlMetadata.UrlRetrievalStatus` （列舉）
- `UsageMetadata` （訊息）
- `UsageMetadata.TrafficType` （列舉）
- `UserActionReference` （訊息）
- `Value` （訊息）
- `VertexAISearch` （訊息）
- `VertexAISearch.DataStoreSpec` （訊息）
- `VertexAiSearchConfig` （訊息）
- `VertexMultimodalDatasetDestination` （訊息）
- `VertexMultimodalDatasetSource` （訊息）
- `VertexRagStore` （訊息）
- `VertexRagStore.RagResource` （訊息）
- `VideoMetadata` （訊息）
- `VideoResponseFormat` （訊息）
- `VideoResponseFormat.AspectRatio` （列舉）
- `VoiceActivity` （訊息）
- `VoiceActivity.Type` （列舉）
- `VoiceConfig` （訊息）
- `WorkerPoolSpec` （訊息）
- `WriteFeatureValuesPayload` （訊息）
- `WriteFeatureValuesRequest` （訊息）
- `WriteFeatureValuesResponse` （訊息）
- `WriteTensorboardExperimentDataRequest` （訊息）
- `WriteTensorboardExperimentDataResponse` （訊息）
- `WriteTensorboardRunDataRequest` （訊息）
- `WriteTensorboardRunDataResponse` （訊息）
- `XraiAttribution` （訊息）

## DataFoundryService

用於產生及準備 Gen AI 評估資料集的服務。

| GenerateSyntheticData |
|---|
| `` rpc GenerateSyntheticData(`GenerateSyntheticDataRequest`) returns (`GenerateSyntheticDataResponse`) `` 根據描述產生合成（人工）資料 授權範圍：   需要以下其中一個 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` - `https://www.googleapis.com/auth/aiplatform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 |

## DatasetService

管理 Agent Platform Dataset 及其子資源的服務。

| CreateDataset |
|---|
| `` rpc CreateDataset(`CreateDatasetRequest`) returns (`Operation`) `` 建立資料集。 授權範圍：   需要以下其中一個 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` - `https://www.googleapis.com/auth/aiplatform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.datasets.create` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| CreateDatasetVersion |
|---|
| `` rpc CreateDatasetVersion(`CreateDatasetVersionRequest`) returns (`Operation`) `` 從 Dataset 建立版本。 授權範圍：   需要以下其中一個 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` - `https://www.googleapis.com/auth/aiplatform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.datasetVersions.create` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| DeleteDataset |
|---|
| `` rpc DeleteDataset(`DeleteDatasetRequest`) returns (`Operation`) `` 刪除資料集。 授權範圍：   需要以下其中一個 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` - `https://www.googleapis.com/auth/aiplatform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.datasets.delete` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| DeleteDatasetVersion |
|---|
| `` rpc DeleteDatasetVersion(`DeleteDatasetVersionRequest`) returns (`Operation`) `` 刪除 Dataset 版本。 授權範圍：   需要以下其中一個 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` - `https://www.googleapis.com/auth/aiplatform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.datasetVersions.delete` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| DeleteSavedQuery |
|---|
| `` rpc DeleteSavedQuery(`DeleteSavedQueryRequest`) returns (`Operation`) `` 刪除已儲存的查詢。 授權範圍：   需要以下其中一個 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` - `https://www.googleapis.com/auth/aiplatform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.datasets.delete` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| ExportData |
|---|
| `` rpc ExportData(`ExportDataRequest`) returns (`Operation`) `` 從資料集匯出資料。 授權範圍：   需要以下其中一個 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` - `https://www.googleapis.com/auth/aiplatform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.datasets.export` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| GetAnnotationSpec |
|---|
| `` rpc GetAnnotationSpec(`GetAnnotationSpecRequest`) returns (`AnnotationSpec`) `` 取得 AnnotationSpec 授權範圍：   需要以下其中一個 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` - `https://www.googleapis.com/auth/aiplatform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.annotationSpecs.get` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| GetDataset |
|---|
| `` rpc GetDataset(`GetDatasetRequest`) returns (`Dataset`) `` 取得資料集。 授權範圍：   需要以下其中一個 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` - `https://www.googleapis.com/auth/aiplatform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.datasets.get` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| GetDatasetVersion |
|---|
| `` rpc GetDatasetVersion(`GetDatasetVersionRequest`) returns (`DatasetVersion`) `` 取得 Dataset 版本。 授權範圍：   需要以下其中一個 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` - `https://www.googleapis.com/auth/aiplatform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.datasetVersions.get` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| ImportData |
|---|
| `` rpc ImportData(`ImportDataRequest`) returns (`Operation`) `` 將資料匯入資料集。 授權範圍：   需要以下其中一個 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` - `https://www.googleapis.com/auth/aiplatform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.datasets.import` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| ListAnnotations |
|---|
| `` rpc ListAnnotations(`ListAnnotationsRequest`) returns (`ListAnnotationsResponse`) `` 列出屬於某個資料項目的註解。 授權範圍：   需要以下其中一個 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` - `https://www.googleapis.com/auth/aiplatform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.annotations.list` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| ListDataItems |
|---|
| `` rpc ListDataItems(`ListDataItemsRequest`) returns (`ListDataItemsResponse`) `` 列出資料集中的 DataItem。 授權範圍：   需要以下其中一個 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` - `https://www.googleapis.com/auth/aiplatform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.dataItems.list` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| ListDatasetVersions |
|---|
| `` rpc ListDatasetVersions(`ListDatasetVersionsRequest`) returns (`ListDatasetVersionsResponse`) `` 列出 Dataset 中的 DatasetVersion。 授權範圍：   需要以下其中一個 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` - `https://www.googleapis.com/auth/aiplatform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.datasetVersions.list` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| ListDatasets |
|---|
| `` rpc ListDatasets(`ListDatasetsRequest`) returns (`ListDatasetsResponse`) `` 列出 Location 中的資料集。 授權範圍：   需要以下其中一個 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` - `https://www.googleapis.com/auth/aiplatform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.datasets.list` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| ListSavedQueries |
|---|
| `` rpc ListSavedQueries(`ListSavedQueriesRequest`) returns (`ListSavedQueriesResponse`) `` 列出資料集中的已儲存查詢。 授權範圍：   需要以下其中一個 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` - `https://www.googleapis.com/auth/aiplatform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.datasets.get` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| RestoreDatasetVersion |
|---|
| `` rpc RestoreDatasetVersion(`RestoreDatasetVersionRequest`) returns (`Operation`) `` 還原資料集版本。 授權範圍：   需要以下其中一個 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` - `https://www.googleapis.com/auth/aiplatform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.datasetVersions.restore` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| SearchDataItems |
|---|
| `` rpc SearchDataItems(`SearchDataItemsRequest`) returns (`SearchDataItemsResponse`) `` 搜尋 Dataset 中的 DataItem。 授權範圍：   需要以下其中一個 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` - `https://www.googleapis.com/auth/aiplatform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `dataset` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.dataItems.list` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| UpdateDataset |
|---|
| `` rpc UpdateDataset(`UpdateDatasetRequest`) returns (`Dataset`) `` 更新 Dataset。 授權範圍：   需要以下其中一個 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` - `https://www.googleapis.com/auth/aiplatform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.datasets.update` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| UpdateDatasetVersion |
|---|
| `` rpc UpdateDatasetVersion(`UpdateDatasetVersionRequest`) returns (`DatasetVersion`) `` 更新 DatasetVersion。 授權範圍：   需要以下其中一個 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` - `https://www.googleapis.com/auth/aiplatform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 |

## DeploymentResourcePoolService

管理 DeploymentResourcePool 資源的服務。

| CreateDeploymentResourcePool |
|---|
| `` rpc CreateDeploymentResourcePool(`CreateDeploymentResourcePoolRequest`) returns (`Operation`) `` 建立 DeploymentResourcePool。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.deploymentResourcePools.create` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| DeleteDeploymentResourcePool |
|---|
| `` rpc DeleteDeploymentResourcePool(`DeleteDeploymentResourcePoolRequest`) returns (`Operation`) `` 刪除 DeploymentResourcePool。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.deploymentResourcePools.delete` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| GetDeploymentResourcePool |
|---|
| `` rpc GetDeploymentResourcePool(`GetDeploymentResourcePoolRequest`) returns (`DeploymentResourcePool`) `` 取得 DeploymentResourcePool。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.deploymentResourcePools.get` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| ListDeploymentResourcePools |
|---|
| `` rpc ListDeploymentResourcePools(`ListDeploymentResourcePoolsRequest`) returns (`ListDeploymentResourcePoolsResponse`) `` 列出 Location 中的 DeploymentResourcePools。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.deploymentResourcePools.list` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| QueryDeployedModels |
|---|
| `` rpc QueryDeployedModels(`QueryDeployedModelsRequest`) returns (`QueryDeployedModelsResponse`) `` 列出已部署在這個 DeploymentResourcePool 上的 DeployedModels。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `deploymentResourcePool` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.deploymentResourcePools.queryDeployedModels` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| UpdateDeploymentResourcePool |
|---|
| `` rpc UpdateDeploymentResourcePool(`UpdateDeploymentResourcePoolRequest`) returns (`Operation`) `` 更新 DeploymentResourcePool。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.deploymentResourcePools.update` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

## EndpointService

用於管理 Agent Platform 端點的服務。

| CreateEndpoint |
|---|
| `` rpc CreateEndpoint(`CreateEndpointRequest`) returns (`Operation`) `` 建立 Endpoint。 授權範圍：   需要以下其中一個 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` - `https://www.googleapis.com/auth/aiplatform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.endpoints.create` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| DeleteEndpoint |
|---|
| `` rpc DeleteEndpoint(`DeleteEndpointRequest`) returns (`Operation`) `` 刪除 Endpoint。 授權範圍：   需要以下其中一個 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` - `https://www.googleapis.com/auth/aiplatform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.endpoints.delete` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| DeployModel |
|---|
| `` rpc DeployModel(`DeployModelRequest`) returns (`Operation`) `` 將 Model 部署至此 Endpoint，並在其中建立 DeployedModel。 授權範圍：   需要以下其中一個 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` - `https://www.googleapis.com/auth/aiplatform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `endpoint` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.endpoints.deploy` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| GetEndpoint |
|---|
| `` rpc GetEndpoint(`GetEndpointRequest`) returns (`Endpoint`) `` 取得 Endpoint。 授權範圍：   需要以下其中一個 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` - `https://www.googleapis.com/auth/aiplatform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.endpoints.get` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| ListEndpoints |
|---|
| `` rpc ListEndpoints(`ListEndpointsRequest`) returns (`ListEndpointsResponse`) `` 列出 Location 中的 Endpoints。 授權範圍：   需要以下其中一個 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` - `https://www.googleapis.com/auth/aiplatform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.endpoints.list` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| MutateDeployedModel |
|---|
| `` rpc MutateDeployedModel(`MutateDeployedModelRequest`) returns (`Operation`) `` 更新現有的已部署模型。 可更新欄位包括 `min_replica_count`、`max_replica_count`、`required_replica_count`、`autoscaling_metric_specs`、`disable_container_logging`（僅限 v1），以及 `enable_container_logging`（僅限 v1beta1）。 授權範圍：   需要以下其中一個 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` - `https://www.googleapis.com/auth/aiplatform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `endpoint` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.endpoints.deploy` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| UndeployModel |
|---|
| `` rpc UndeployModel(`UndeployModelRequest`) returns (`Operation`) `` 從 Endpoint 取消部署 Model，從中移除 DeployedModel，並釋放其正在使用的所有資源。 授權範圍：   需要以下其中一個 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` - `https://www.googleapis.com/auth/aiplatform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `endpoint` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.endpoints.undeploy` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| UpdateEndpoint |
|---|
| `` rpc UpdateEndpoint(`UpdateEndpointRequest`) returns (`Endpoint`) `` 更新 Endpoint。 授權範圍：   需要以下其中一個 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` - `https://www.googleapis.com/auth/aiplatform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.endpoints.update` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| UpdateEndpointLongRunning |
|---|
| `` rpc UpdateEndpointLongRunning(`UpdateEndpointLongRunningRequest`) returns (`Operation`) `` 以長時間執行的作業更新 Endpoint。 授權範圍：   需要以下其中一個 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` - `https://www.googleapis.com/auth/aiplatform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.endpoints.update` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

## EvaluationService

Agent Platform 線上評估服務。

| EvaluateInstances |
|---|
| `` rpc EvaluateInstances(`EvaluateInstancesRequest`) returns (`EvaluateInstancesResponse`) `` 根據指定的指標評估執行個體。 授權範圍：   需要以下其中一個 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` - `https://www.googleapis.com/auth/aiplatform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `location` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.locations.evaluateInstances` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

## FeatureOnlineStoreAdminService

負責處理 FeatureOnlineStore 資源的 CRUD 與 List 的服務。

| CreateFeatureOnlineStore |
|---|
| `` rpc CreateFeatureOnlineStore(`CreateFeatureOnlineStoreRequest`) returns (`Operation`) `` 在指定的專案與位置中建立新的 FeatureOnlineStore。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.featureOnlineStores.create` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| CreateFeatureView |
|---|
| `` rpc CreateFeatureView(`CreateFeatureViewRequest`) returns (`Operation`) `` 在指定的 FeatureOnlineStore 中建立新的 FeatureView。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.featureViews.create` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| DeleteFeatureOnlineStore |
|---|
| `` rpc DeleteFeatureOnlineStore(`DeleteFeatureOnlineStoreRequest`) returns (`Operation`) `` 刪除單一 FeatureOnlineStore。FeatureOnlineStore 不得包含任何 FeatureView。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.featureOnlineStores.delete` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| DeleteFeatureView |
|---|
| `` rpc DeleteFeatureView(`DeleteFeatureViewRequest`) returns (`Operation`) `` 刪除單一 FeatureView。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.featureViews.delete` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| GetFeatureOnlineStore |
|---|
| `` rpc GetFeatureOnlineStore(`GetFeatureOnlineStoreRequest`) returns (`FeatureOnlineStore`) `` 取得單一 FeatureOnlineStore 的詳細資料。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.featureOnlineStores.get` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| GetFeatureView |
|---|
| `` rpc GetFeatureView(`GetFeatureViewRequest`) returns (`FeatureView`) `` 取得單一 FeatureView 的詳細資料。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.featureViews.get` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| GetFeatureViewSync |
|---|
| `` rpc GetFeatureViewSync(`GetFeatureViewSyncRequest`) returns (`FeatureViewSync`) `` 取得單一 FeatureViewSync 的詳細資料。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.featureViewSyncs.get` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| ListFeatureOnlineStores |
|---|
| `` rpc ListFeatureOnlineStores(`ListFeatureOnlineStoresRequest`) returns (`ListFeatureOnlineStoresResponse`) `` 列出指定專案與位置中的 FeatureOnlineStore。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.featureOnlineStores.list` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| ListFeatureViewSyncs |
|---|
| `` rpc ListFeatureViewSyncs(`ListFeatureViewSyncsRequest`) returns (`ListFeatureViewSyncsResponse`) `` 列出指定 FeatureView 中的 FeatureViewSync。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.featureViewSyncs.list` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| ListFeatureViews |
|---|
| `` rpc ListFeatureViews(`ListFeatureViewsRequest`) returns (`ListFeatureViewsResponse`) `` 列出指定 FeatureOnlineStore 中的 FeatureView。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.featureViews.list` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| SyncFeatureView |
|---|
| `` rpc SyncFeatureView(`SyncFeatureViewRequest`) returns (`SyncFeatureViewResponse`) `` 觸發 FeatureView 的隨選同步。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `featureView` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.featureViews.sync` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| UpdateFeatureOnlineStore |
|---|
| `` rpc UpdateFeatureOnlineStore(`UpdateFeatureOnlineStoreRequest`) returns (`Operation`) `` 更新單一 FeatureOnlineStore 的參數。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.featureOnlineStores.update` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| UpdateFeatureView |
|---|
| `` rpc UpdateFeatureView(`UpdateFeatureViewRequest`) returns (`Operation`) `` 更新單一 FeatureView 的參數。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.featureViews.update` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

## FeatureOnlineStoreService

用於從線上商店擷取特徵值的服務。

| FeatureViewDirectWrite |
|---|
| `` rpc FeatureViewDirectWrite(`FeatureViewDirectWriteRequest`) returns (`FeatureViewDirectWriteResponse`) `` 可直接將特徵值寫入特徵檢視的雙向串流 RPC。請求與回應之間可能沒有一對一的對應關係，且回應可能會亂序傳回以降低延遲。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `featureView` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.featureViews.directWrite` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| FetchFeatureValues |
|---|
| `` rpc FetchFeatureValues(`FetchFeatureValuesRequest`) returns (`FetchFeatureValuesResponse`) `` 擷取 FeatureView 之下的特徵值。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `featureView` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.featureViews.fetchFeatureValues` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| GenerateFetchAccessToken |
|---|
| `` rpc GenerateFetchAccessToken(`GenerateFetchAccessTokenRequest`) returns (`GenerateFetchAccessTokenResponse`) `` 為指定特徵檢視產生存取 token 的 RPC。同一 FeatureOnlineStore 之下的 FeatureView 共用相同的存取 token。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `featureView` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.featureViews.fetchFeatureValues` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| SearchNearestEntities |
|---|
| `` rpc SearchNearestEntities(`SearchNearestEntitiesRequest`) returns (`SearchNearestEntitiesResponse`) `` 搜尋 FeatureView 下最接近的實體。搜尋僅適用於可建立索引的特徵檢視；如果特徵檢視無法建立索引，會傳回 Invalid argument 回應。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `featureView` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.featureViews.searchNearestEntities` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

## FeatureRegistryService

負責處理 FeatureRegistry 資源的 CRUD 與 List 的服務。

| BatchCreateFeatures |
|---|
| `` rpc BatchCreateFeatures(`BatchCreateFeaturesRequest`) returns (`Operation`) `` 在指定的 FeatureGroup 中建立一批特徵。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.features.create` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| CreateFeature |
|---|
| `` rpc CreateFeature(`CreateFeatureRequest`) returns (`Operation`) `` 在指定的 FeatureGroup 中建立新的特徵。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.features.create` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| CreateFeatureGroup |
|---|
| `` rpc CreateFeatureGroup(`CreateFeatureGroupRequest`) returns (`Operation`) `` 在指定的專案和位置建立新的 FeatureGroup。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.featureGroups.create` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| DeleteFeature |
|---|
| `` rpc DeleteFeature(`DeleteFeatureRequest`) returns (`Operation`) `` 刪除單一特徵。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.features.delete` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| DeleteFeatureGroup |
|---|
| `` rpc DeleteFeatureGroup(`DeleteFeatureGroupRequest`) returns (`Operation`) `` 刪除單一 FeatureGroup。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.featureGroups.delete` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| GetFeature |
|---|
| `` rpc GetFeature(`GetFeatureRequest`) returns (`Feature`) `` 取得單一特徵的詳細資料。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.features.get` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| GetFeatureGroup |
|---|
| `` rpc GetFeatureGroup(`GetFeatureGroupRequest`) returns (`FeatureGroup`) `` 取得單一 FeatureGroup 的詳細資料。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.featureGroups.get` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| ListFeatureGroups |
|---|
| `` rpc ListFeatureGroups(`ListFeatureGroupsRequest`) returns (`ListFeatureGroupsResponse`) `` 列出指定專案與位置中的 FeatureGroup。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.featureGroups.list` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| ListFeatures |
|---|
| `` rpc ListFeatures(`ListFeaturesRequest`) returns (`ListFeaturesResponse`) `` 列出指定 FeatureGroup 中的特徵。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.features.list` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| UpdateFeature |
|---|
| `` rpc UpdateFeature(`UpdateFeatureRequest`) returns (`Operation`) `` 更新單一特徵的參數。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.features.update` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| UpdateFeatureGroup |
|---|
| `` rpc UpdateFeatureGroup(`UpdateFeatureGroupRequest`) returns (`Operation`) `` 更新單一 FeatureGroup 的參數。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.featureGroups.update` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

## FeaturestoreOnlineServingService

用於提供線上特徵值的服務。

| ReadFeatureValues |
|---|
| `` rpc ReadFeatureValues(`ReadFeatureValuesRequest`) returns (`ReadFeatureValuesResponse`) `` 讀取 EntityType 中特定實體的特徵值。 若要讀取某個 EntityType 中多個實體的特徵值，請使用 StreamingReadFeatureValues。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `entityType` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.entityTypes.readFeatureValues` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| StreamingReadFeatureValues |
|---|
| `` rpc StreamingReadFeatureValues(`StreamingReadFeatureValuesRequest`) returns (`ReadFeatureValuesResponse`) `` 讀取多個實體的特徵值。 視其大小而定，不同實體的資料可能會分散在多個回應中。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `entityType` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.entityTypes.streamingReadFeatureValues` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| WriteFeatureValues |
|---|
| `` rpc WriteFeatureValues(`WriteFeatureValuesRequest`) returns (`WriteFeatureValuesResponse`) `` 寫入 EntityType 中一個或多個實體的特徵值。 特徵值會合併到現有實體（若有）。 要寫入的特徵值，其時間戳記必須落在線上儲存保留期間內。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `entityType` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.entityTypes.writeFeatureValues` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

## FeaturestoreService

負責處理 Featurestore 資源的 CRUD 與 List 的服務。

| BatchCreateFeatures |
|---|
| `` rpc BatchCreateFeatures(`BatchCreateFeaturesRequest`) returns (`Operation`) `` 在指定的 EntityType 中批次建立特徵。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.features.create` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| BatchReadFeatureValues |
|---|
| `` rpc BatchReadFeatureValues(`BatchReadFeatureValuesRequest`) returns (`Operation`) `` 從 Featurestore 批次讀取特徵值。 此 API 可批次讀取特徵值，批次中的每個讀取執行個體可讀取來自一或多個 EntityType 之實體的特徵值。 對每個讀取執行個體而言，其特徵值均保證在該執行個體的讀取時間戳記時具有時點正確性。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `featurestore` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.featurestores.batchReadFeatureValues` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| CreateEntityType |
|---|
| `` rpc CreateEntityType(`CreateEntityTypeRequest`) returns (`Operation`) `` 在指定的 Featurestore 中建立新的 EntityType。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.entityTypes.create` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| CreateFeature |
|---|
| `` rpc CreateFeature(`CreateFeatureRequest`) returns (`Operation`) `` 在指定的 EntityType 中建立新的特徵。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.features.create` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| CreateFeaturestore |
|---|
| `` rpc CreateFeaturestore(`CreateFeaturestoreRequest`) returns (`Operation`) `` 在指定的專案與位置建立新的 Featurestore。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.featurestores.create` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| DeleteEntityType |
|---|
| `` rpc DeleteEntityType(`DeleteEntityTypeRequest`) returns (`Operation`) `` 刪除單一 EntityType。EntityType 不得包含任何 Feature，否則必須將 `force` 設為 true，請求才會成功。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.entityTypes.delete` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| DeleteFeature |
|---|
| `` rpc DeleteFeature(`DeleteFeatureRequest`) returns (`Operation`) `` 刪除單一特徵。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.features.delete` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| DeleteFeatureValues |
|---|
| `` rpc DeleteFeatureValues(`DeleteFeatureValuesRequest`) returns (`Operation`) `` 從 Featurestore 刪除特徵值。 刪除進度會由傳回的作業追蹤。 在作業標示為成功完成後，已刪除的特徵值保證不會對後續讀取作業可見。 若刪除特徵值作業失敗，讀取和匯出所傳回的特徵值可能會不一致。 若需要一致性，呼叫端必須再次重試相同的刪除請求，並等到所傳回的新作業標示為成功完成。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `entityType` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.entityTypes.deleteFeatureValues` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| DeleteFeaturestore |
|---|
| `` rpc DeleteFeaturestore(`DeleteFeaturestoreRequest`) returns (`Operation`) `` 刪除單一 Featurestore。Featurestore 不得包含任何 EntityTypes，否則必須將 `force` 設為 true，請求才能成功。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.featurestores.delete` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| ExportFeatureValues |
|---|
| `` rpc ExportFeatureValues(`ExportFeatureValuesRequest`) returns (`Operation`) `` 從目標 EntityType 的所有實體匯出特徵值。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `entityType` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.entityTypes.exportFeatureValues` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| GetEntityType |
|---|
| `` rpc GetEntityType(`GetEntityTypeRequest`) returns (`EntityType`) `` 取得單一 EntityType 的詳細資訊。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.entityTypes.get` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| GetFeature |
|---|
| `` rpc GetFeature(`GetFeatureRequest`) returns (`Feature`) `` 取得單一特徵的詳細資料。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.features.get` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| GetFeaturestore |
|---|
| `` rpc GetFeaturestore(`GetFeaturestoreRequest`) returns (`Featurestore`) `` 取得單一 Featurestore 的詳細資料。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.featurestores.get` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| ImportFeatureValues |
|---|
| `` rpc ImportFeatureValues(`ImportFeatureValuesRequest`) returns (`Operation`) `` 從來源儲存空間將特徵值匯入 Featurestore。 匯入進度會由傳回的作業追蹤。 在作業標示為成功完成後，匯入的特徵保證會對後續讀取作業可見。 若匯入作業失敗，讀取和匯出所傳回的特徵值可能會不一致。 若需要一致性，呼叫端必須再次重試相同的匯入請求，並等到所傳回的新作業標示為成功完成。 也有一些情境是呼叫端可能造成不一致。- 匯入的來源資料包含相同實體 ID 與時間戳記的多個不同特徵值。- 來源在匯入期間遭到修改。 這包括新增、更新或移除來源資料和/或中繼資料。 更新中繼資料的範例包括但不限於變更儲存位置、儲存類別或保留政策。- 線上服務叢集資源配置不足。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `entityType` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.entityTypes.importFeatureValues` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| ListEntityTypes |
|---|
| `` rpc ListEntityTypes(`ListEntityTypesRequest`) returns (`ListEntityTypesResponse`) `` 列出指定 Featurestore 中的 EntityTypes。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.entityTypes.list` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| ListFeatures |
|---|
| `` rpc ListFeatures(`ListFeaturesRequest`) returns (`ListFeaturesResponse`) `` 列出指定 EntityType 中的 Features。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.features.list` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| ListFeaturestores |
|---|
| `` rpc ListFeaturestores(`ListFeaturestoresRequest`) returns (`ListFeaturestoresResponse`) `` 列出指定專案和位置中的 Featurestores。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.featurestores.list` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| SearchFeatures |
|---|
| `` rpc SearchFeatures(`SearchFeaturesRequest`) returns (`SearchFeaturesResponse`) `` 搜尋指定專案中符合查詢條件的特徵。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `location` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.features.list` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| UpdateEntityType |
|---|
| `` rpc UpdateEntityType(`UpdateEntityTypeRequest`) returns (`EntityType`) `` 更新單一 EntityType 的參數。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.entityTypes.update` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| UpdateFeature |
|---|
| `` rpc UpdateFeature(`UpdateFeatureRequest`) returns (`Feature`) `` 更新單一特徵的參數。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.features.update` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| UpdateFeaturestore |
|---|
| `` rpc UpdateFeaturestore(`UpdateFeaturestoreRequest`) returns (`Operation`) `` 更新單一 Featurestore 的參數。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.featurestores.update` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

## GenAiCacheService

用於管理 Agent Platform 的 CachedContent 資源的服務。

| CreateCachedContent |
|---|
| `` rpc CreateCachedContent(`CreateCachedContentRequest`) returns (`CachedContent`) `` 建立快取內容，此呼叫會在資料儲存空間中初始化快取內容，使用者須支付快取資料儲存空間的費用。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.cachedContents.create` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| DeleteCachedContent |
|---|
| `` rpc DeleteCachedContent(`DeleteCachedContentRequest`) returns (`Empty`) `` 刪除快取內容 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.cachedContents.delete` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| GetCachedContent |
|---|
| `` rpc GetCachedContent(`GetCachedContentRequest`) returns (`CachedContent`) `` 取得快取內容設定 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.cachedContents.get` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| ListCachedContents |
|---|
| `` rpc ListCachedContents(`ListCachedContentsRequest`) returns (`ListCachedContentsResponse`) `` 列出專案中的快取內容 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.cachedContents.list` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| UpdateCachedContent |
|---|
| `` rpc UpdateCachedContent(`UpdateCachedContentRequest`) returns (`CachedContent`) `` 更新快取內容設定。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.cachedContents.update` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

## GenAiTuningService

用於建立及管理 GenAI Tuning Jobs 的服務。

微調作業是採用基礎模型，並使用使用者提供的資料集進一步訓練該模型的流程。 此流程又稱為微調，會調整模型，使其在特定工作上表現得更好。 成功微調作業的結果是新的「已微調模型」，可部署並用於推論。

| CancelTuningJob |
|---|
| `` rpc CancelTuningJob(`CancelTuningJobRequest`) returns (`Empty`) `` 取消微調工作。 啟動非同步取消請求。 伺服器會盡最大努力取消作業，但不保證成功。 用戶端可使用 `GenAiTuningService.GetTuningJob` 或其他方法，檢查取消是否成功，或作業是否在取消後仍完成。 取消成功時，微調作業不會被刪除。 而是會將其狀態設為 `CANCELLED`，並將 `error` 設為狀態，且該狀態的 `google.rpc.Status.code` 為 1，對應至 `Code.CANCELLED`。 授權範圍：   需要以下其中一個 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` - `https://www.googleapis.com/auth/aiplatform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.tuningJobs.cancel` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| CreateTuningJob |
|---|
| `` rpc CreateTuningJob(`CreateTuningJobRequest`) returns (`TuningJob`) `` 建立微調工作。建立的微調工作隨後會執行，以開始模型微調程序。 授權範圍：   需要以下其中一個 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` - `https://www.googleapis.com/auth/aiplatform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.tuningJobs.create` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| GetTuningJob |
|---|
| `` rpc GetTuningJob(`GetTuningJobRequest`) returns (`TuningJob`) `` 取得微調工作。 授權範圍：   需要以下其中一個 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` - `https://www.googleapis.com/auth/aiplatform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.tuningJobs.get` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| ListTuningJobs |
|---|
| `` rpc ListTuningJobs(`ListTuningJobsRequest`) returns (`ListTuningJobsResponse`) `` 列出某個位置的微調工作。 授權範圍：   需要以下其中一個 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` - `https://www.googleapis.com/auth/aiplatform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.tuningJobs.list` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| RebaseTunedModel |
|---|
| `` rpc RebaseTunedModel(`RebaseTunedModelRequest`) returns (`Operation`) `` 重新建立已微調模型的基準。 rebase 作業會取用先前在基準模型版本上微調過的模型，並在新的基準模型版本上重新微調。 rebase 作業會建立新的微調作業和新的已微調模型。 授權範圍：   需要以下其中一個 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` - `https://www.googleapis.com/auth/aiplatform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.tuningJobs.create` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

## IndexEndpointService

用於管理 Agent Platform 的 IndexEndpoints 的服務。

| CreateIndexEndpoint |
|---|
| `` rpc CreateIndexEndpoint(`CreateIndexEndpointRequest`) returns (`Operation`) `` 建立 IndexEndpoint。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.indexEndpoints.create` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| DeleteIndexEndpoint |
|---|
| `` rpc DeleteIndexEndpoint(`DeleteIndexEndpointRequest`) returns (`Operation`) `` 刪除 IndexEndpoint。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.indexEndpoints.delete` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| DeployIndex |
|---|
| `` rpc DeployIndex(`DeployIndexRequest`) returns (`Operation`) `` 將 Index 部署至此 IndexEndpoint，並在其中建立 DeployedIndex。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `indexEndpoint` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.indexEndpoints.deploy` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| GetIndexEndpoint |
|---|
| `` rpc GetIndexEndpoint(`GetIndexEndpointRequest`) returns (`IndexEndpoint`) `` 取得 IndexEndpoint。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.indexEndpoints.get` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| ListIndexEndpoints |
|---|
| `` rpc ListIndexEndpoints(`ListIndexEndpointsRequest`) returns (`ListIndexEndpointsResponse`) `` 列出 Location 中的 IndexEndpoints。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.indexEndpoints.list` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| MutateDeployedIndex |
|---|
| `` rpc MutateDeployedIndex(`MutateDeployedIndexRequest`) returns (`Operation`) `` 更新 IndexEndpoint 下現有的 DeployedIndex。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `indexEndpoint` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.indexEndpoints.deploy` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| UndeployIndex |
|---|
| `` rpc UndeployIndex(`UndeployIndexRequest`) returns (`Operation`) `` 從 IndexEndpoint 取消部署 Index，從中移除 DeployedIndex，並釋放其使用的所有資源。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `indexEndpoint` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.indexEndpoints.undeploy` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| UpdateIndexEndpoint |
|---|
| `` rpc UpdateIndexEndpoint(`UpdateIndexEndpointRequest`) returns (`IndexEndpoint`) `` 更新 IndexEndpoint。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.indexEndpoints.update` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

## IndexService

用於建立及管理 Agent Platform 的 Index 資源的服務。

| CreateIndex |
|---|
| `` rpc CreateIndex(`CreateIndexRequest`) returns (`Operation`) `` 建立 Index。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.indexes.create` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| DeleteIndex |
|---|
| `` rpc DeleteIndex(`DeleteIndexRequest`) returns (`Operation`) `` 刪除 Index。 僅有在其所有 `DeployedIndexes` 都已取消部署後，才能刪除 Index。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.indexes.delete` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| GetIndex |
|---|
| `` rpc GetIndex(`GetIndexRequest`) returns (`Index`) `` 取得 Index。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.indexes.get` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| ListIndexes |
|---|
| `` rpc ListIndexes(`ListIndexesRequest`) returns (`ListIndexesResponse`) `` 列出某個 Location 中的 Index。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.indexes.list` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| RemoveDatapoints |
|---|
| `` rpc RemoveDatapoints(`RemoveDatapointsRequest`) returns (`RemoveDatapointsResponse`) `` 從 Index 移除 Datapoint。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `index` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.indexes.update` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| UpdateIndex |
|---|
| `` rpc UpdateIndex(`UpdateIndexRequest`) returns (`Operation`) `` 更新 Index。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.indexes.update` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| UpsertDatapoints |
|---|
| `` rpc UpsertDatapoints(`UpsertDatapointsRequest`) returns (`UpsertDatapointsResponse`) `` 將資料點新增至 Index 或更新 Index 中的資料點。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `index` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.indexes.update` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

## JobService

用於建立及管理 Agent Platform 作業的服務。

| CancelBatchPredictionJob |
|---|
| `` rpc CancelBatchPredictionJob(`CancelBatchPredictionJobRequest`) returns (`Empty`) `` 取消 BatchPredictionJob。 對 BatchPredictionJob 啟動非同步取消。 伺服器會盡最大努力取消作業，但不保證成功。 用戶端可使用 `JobService.GetBatchPredictionJob` 或其他方法，檢查取消是否成功，或作業是否在取消後仍完成。 取消成功時，BatchPredictionJob 不會被刪除；而是將其 `BatchPredictionJob.state` 設為 `CANCELLED`。 作業已輸出的任何檔案都不會被刪除。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.batchPredictionJobs.cancel` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| CancelCustomJob |
|---|
| `` rpc CancelCustomJob(`CancelCustomJobRequest`) returns (`Empty`) `` 取消 CustomJob。 對 CustomJob 啟動非同步取消。 伺服器會盡最大努力取消作業，但不保證成功。 用戶端可使用 `JobService.GetCustomJob` 或其他方法，檢查取消是否成功，或作業是否在取消後仍完成。 取消成功時，CustomJob 不會被刪除；而是會變成一個作業，其 `CustomJob.error` 值所含狀態的 `google.rpc.Status.code` 為 1，對應至 `Code.CANCELLED`，且 `CustomJob.state` 會設為 `CANCELLED`。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.customJobs.cancel` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| CancelHyperparameterTuningJob |
|---|
| `` rpc CancelHyperparameterTuningJob(`CancelHyperparameterTuningJobRequest`) returns (`Empty`) `` 取消 HyperparameterTuningJob。 對 HyperparameterTuningJob 啟動非同步取消。 伺服器會盡最大努力取消作業，但不保證成功。 用戶端可使用 `JobService.GetHyperparameterTuningJob` 或其他方法，檢查取消是否成功，或作業是否在取消後仍完成。 取消成功時，HyperparameterTuningJob 不會被刪除；而是會變成一個作業，其 `HyperparameterTuningJob.error` 值所含狀態的 `google.rpc.Status.code` 為 1，對應至 `Code.CANCELLED`，且 `HyperparameterTuningJob.state` 會設為 `CANCELLED`。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.hyperparameterTuningJobs.cancel` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| CancelNasJob |
|---|
| `` rpc CancelNasJob(`CancelNasJobRequest`) returns (`Empty`) `` 取消 NasJob。 對 NasJob 啟動非同步取消。 伺服器會盡最大努力取消作業，但不保證成功。 用戶端可使用 `JobService.GetNasJob` 或其他方法，檢查取消是否成功，或作業是否在取消後仍完成。 取消成功時，NasJob 不會被刪除；而是會變成一個作業，其 `NasJob.error` 值所含狀態的 `google.rpc.Status.code` 為 1，對應至 `Code.CANCELLED`，且 `NasJob.state` 會設為 `CANCELLED`。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.nasJobs.cancel` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| CreateBatchPredictionJob |
|---|
| `` rpc CreateBatchPredictionJob(`CreateBatchPredictionJobRequest`) returns (`BatchPredictionJob`) `` 建立 BatchPredictionJob。BatchPredictionJob 一經建立，便會立即嘗試啟動。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.batchPredictionJobs.create` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| CreateCustomJob |
|---|
| `` rpc CreateCustomJob(`CreateCustomJobRequest`) returns (`CustomJob`) `` 建立自訂作業。建立的自訂作業會立即嘗試執行。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.customJobs.create` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| CreateHyperparameterTuningJob |
|---|
| `` rpc CreateHyperparameterTuningJob(`CreateHyperparameterTuningJobRequest`) returns (`HyperparameterTuningJob`) `` 建立 HyperparameterTuningJob 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.hyperparameterTuningJobs.create` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| CreateModelDeploymentMonitoringJob |
|---|
| `` rpc CreateModelDeploymentMonitoringJob(`CreateModelDeploymentMonitoringJobRequest`) returns (`ModelDeploymentMonitoringJob`) `` 建立 ModelDeploymentMonitoringJob。此工作會依設定的間隔定期執行。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.modelDeploymentMonitoringJobs.create` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| CreateNasJob |
|---|
| `` rpc CreateNasJob(`CreateNasJobRequest`) returns (`NasJob`) `` 建立 NasJob 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.nasJobs.create` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| DeleteBatchPredictionJob |
|---|
| `` rpc DeleteBatchPredictionJob(`DeleteBatchPredictionJobRequest`) returns (`Operation`) `` 刪除 BatchPredictionJob。僅能對已完成的工作呼叫。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.batchPredictionJobs.delete` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| DeleteCustomJob |
|---|
| `` rpc DeleteCustomJob(`DeleteCustomJobRequest`) returns (`Operation`) `` 刪除自訂作業。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.customJobs.delete` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| DeleteHyperparameterTuningJob |
|---|
| `` rpc DeleteHyperparameterTuningJob(`DeleteHyperparameterTuningJobRequest`) returns (`Operation`) `` 刪除 HyperparameterTuningJob。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.hyperparameterTuningJobs.delete` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| DeleteModelDeploymentMonitoringJob |
|---|
| `` rpc DeleteModelDeploymentMonitoringJob(`DeleteModelDeploymentMonitoringJobRequest`) returns (`Operation`) `` 刪除 ModelDeploymentMonitoringJob。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.modelDeploymentMonitoringJobs.delete` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| DeleteNasJob |
|---|
| `` rpc DeleteNasJob(`DeleteNasJobRequest`) returns (`Operation`) `` 刪除 NasJob。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.nasJobs.delete` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| GetBatchPredictionJob |
|---|
| `` rpc GetBatchPredictionJob(`GetBatchPredictionJobRequest`) returns (`BatchPredictionJob`) `` 取得 BatchPredictionJob 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.batchPredictionJobs.get` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| GetCustomJob |
|---|
| `` rpc GetCustomJob(`GetCustomJobRequest`) returns (`CustomJob`) `` 取得 CustomJob 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.customJobs.get` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| GetHyperparameterTuningJob |
|---|
| `` rpc GetHyperparameterTuningJob(`GetHyperparameterTuningJobRequest`) returns (`HyperparameterTuningJob`) `` 取得 HyperparameterTuningJob 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.hyperparameterTuningJobs.get` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| GetModelDeploymentMonitoringJob |
|---|
| `` rpc GetModelDeploymentMonitoringJob(`GetModelDeploymentMonitoringJobRequest`) returns (`ModelDeploymentMonitoringJob`) `` 取得 ModelDeploymentMonitoringJob。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.modelDeploymentMonitoringJobs.get` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| GetNasJob |
|---|
| `` rpc GetNasJob(`GetNasJobRequest`) returns (`NasJob`) `` 取得 NasJob 授權範圍：   需要以下其中一個 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` - `https://www.googleapis.com/auth/cloud-platform.read-only` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.nasJobs.get` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| GetNasTrialDetail |
|---|
| `` rpc GetNasTrialDetail(`GetNasTrialDetailRequest`) returns (`NasTrialDetail`) `` 取得 NasTrialDetail。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.nasTrialDetails.get` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| ListBatchPredictionJobs |
|---|
| `` rpc ListBatchPredictionJobs(`ListBatchPredictionJobsRequest`) returns (`ListBatchPredictionJobsResponse`) `` 列出 Location 中的 BatchPredictionJobs。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.batchPredictionJobs.list` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| ListCustomJobs |
|---|
| `` rpc ListCustomJobs(`ListCustomJobsRequest`) returns (`ListCustomJobsResponse`) `` 列出 Location 中的 CustomJobs。 授權範圍：   需要以下其中一個 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` - `https://www.googleapis.com/auth/aiplatform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.customJobs.list` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| ListHyperparameterTuningJobs |
|---|
| `` rpc ListHyperparameterTuningJobs(`ListHyperparameterTuningJobsRequest`) returns (`ListHyperparameterTuningJobsResponse`) `` 列出 Location 中的 HyperparameterTuningJobs。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.hyperparameterTuningJobs.list` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| ListModelDeploymentMonitoringJobs |
|---|
| `` rpc ListModelDeploymentMonitoringJobs(`ListModelDeploymentMonitoringJobsRequest`) returns (`ListModelDeploymentMonitoringJobsResponse`) `` 列出某個 Location 中的 ModelDeploymentMonitoringJobs。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.modelDeploymentMonitoringJobs.list` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| ListNasJobs |
|---|
| `` rpc ListNasJobs(`ListNasJobsRequest`) returns (`ListNasJobsResponse`) `` 列出 Location 中的 NasJobs。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.nasJobs.list` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| ListNasTrialDetails |
|---|
| `` rpc ListNasTrialDetails(`ListNasTrialDetailsRequest`) returns (`ListNasTrialDetailsResponse`) `` 列出 NasJob 的頂尖 NasTrialDetails。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.nasTrialDetails.list` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| PauseModelDeploymentMonitoringJob |
|---|
| `` rpc PauseModelDeploymentMonitoringJob(`PauseModelDeploymentMonitoringJobRequest`) returns (`Empty`) `` 暫停 ModelDeploymentMonitoringJob。 若作業正在執行，伺服器會盡最大努力取消該作業。 會將 `ModelDeploymentMonitoringJob.state` 標示為 'PAUSED'。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.modelDeploymentMonitoringJobs.pause` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| ResumeModelDeploymentMonitoringJob |
|---|
| `` rpc ResumeModelDeploymentMonitoringJob(`ResumeModelDeploymentMonitoringJobRequest`) returns (`Empty`) `` 恢復已暫停的 ModelDeploymentMonitoringJob。將從下一個排定的時間開始執行。已刪除的 ModelDeploymentMonitoringJob 無法恢復。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.modelDeploymentMonitoringJobs.resume` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| SearchModelDeploymentMonitoringStatsAnomalies |
|---|
| `` rpc SearchModelDeploymentMonitoringStatsAnomalies(`SearchModelDeploymentMonitoringStatsAnomaliesRequest`) returns (`SearchModelDeploymentMonitoringStatsAnomaliesResponse`) `` 搜尋在指定時間範圍內產生的 Model Monitoring 統計資料。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `modelDeploymentMonitoringJob` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.modelDeploymentMonitoringJobs.searchStatsAnomalies` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| UpdateModelDeploymentMonitoringJob |
|---|
| `` rpc UpdateModelDeploymentMonitoringJob(`UpdateModelDeploymentMonitoringJobRequest`) returns (`Operation`) `` 更新 ModelDeploymentMonitoringJob。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.modelDeploymentMonitoringJobs.update` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

## LlmBidiService

用於 LLM 相關雙向低延遲 API 的服務。

| BidiGenerateContent |
|---|
| `` rpc BidiGenerateContent(`BidiGenerateContentClientMessage`) returns (`BidiGenerateContentServerMessage`) `` 雙向串流預測。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `model` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.endpoints.predict` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

## LlmUtilityService

用於 LLM 相關公用函式的服務。

| ComputeTokens |
|---|
| `` rpc ComputeTokens(`ComputeTokensRequest`) returns (`ComputeTokensResponse`) `` 根據輸入文字傳回 token 清單。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `endpoint` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.endpoints.predict` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| CountTokens |
|---|
| `` rpc CountTokens(`CountTokensRequest`) returns (`CountTokensResponse`) `` 執行 token 計數。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `endpoint` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.endpoints.predict` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

## MatchService

MatchService 是 Google 代管的服務，可在規模化下有效率地進行向量相似度搜尋。

## MetadataService

用於讀取及寫入中繼資料項目的服務。

| AddContextArtifactsAndExecutions |
|---|
| `` rpc AddContextArtifactsAndExecutions(`AddContextArtifactsAndExecutionsRequest`) returns (`AddContextArtifactsAndExecutionsResponse`) `` 將一組 Artifacts 與 Executions 新增至 Context。若任何 Artifact 或 Execution 已新增至 Context，系統會直接略過。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `context` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.contexts.addContextArtifactsAndExecutions` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| AddContextChildren |
|---|
| `` rpc AddContextChildren(`AddContextChildrenRequest`) returns (`AddContextChildrenResponse`) `` 將一組 Contexts 新增為父系 Context 的子系 Context。若任何子系 Context 已新增至父系 Context，系統會直接略過。若此呼叫會建立循環，或導致任何 Context 擁有超過 10 個父系 Context，請求會失敗並傳回 INVALID_ARGUMENT 錯誤。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `context` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.contexts.addContextChildren` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| AddExecutionEvents |
|---|
| `` rpc AddExecutionEvents(`AddExecutionEventsRequest`) returns (`AddExecutionEventsResponse`) `` 將 Events 新增至指定的 Execution。 Event 會指出 Artifact 是否曾作為 Execution 的輸入或輸出。 若 Execution 與 Artifact 之間已存在 Event，則會略過該 Event。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `execution` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.executions.addExecutionEvents` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| CreateArtifact |
|---|
| `` rpc CreateArtifact(`CreateArtifactRequest`) returns (`Artifact`) `` 建立與 MetadataStore 相關聯的 Artifact。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.artifacts.create` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| CreateContext |
|---|
| `` rpc CreateContext(`CreateContextRequest`) returns (`Context`) `` 建立與 MetadataStore 相關聯的 Context。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.contexts.create` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| CreateExecution |
|---|
| `` rpc CreateExecution(`CreateExecutionRequest`) returns (`Execution`) `` 建立與 MetadataStore 相關聯的 Execution。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.executions.create` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| CreateMetadataSchema |
|---|
| `` rpc CreateMetadataSchema(`CreateMetadataSchemaRequest`) returns (`MetadataSchema`) `` 建立 MetadataSchema。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.metadataSchemas.create` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| CreateMetadataStore |
|---|
| `` rpc CreateMetadataStore(`CreateMetadataStoreRequest`) returns (`Operation`) `` 初始化 MetadataStore，包括分配資源。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.metadataStores.create` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| DeleteArtifact |
|---|
| `` rpc DeleteArtifact(`DeleteArtifactRequest`) returns (`Operation`) `` 刪除 Artifact。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.artifacts.delete` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| DeleteContext |
|---|
| `` rpc DeleteContext(`DeleteContextRequest`) returns (`Operation`) `` 刪除已儲存的 Context。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.contexts.delete` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| DeleteExecution |
|---|
| `` rpc DeleteExecution(`DeleteExecutionRequest`) returns (`Operation`) `` 刪除 Execution。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.executions.delete` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| DeleteMetadataStore |
|---|
| `` rpc DeleteMetadataStore(`DeleteMetadataStoreRequest`) returns (`Operation`) `` 刪除單一 MetadataStore 及其所有子資源（Artifacts、Executions 和 Contexts）。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.metadataStores.delete` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| GetArtifact |
|---|
| `` rpc GetArtifact(`GetArtifactRequest`) returns (`Artifact`) `` 擷取指定的 Artifact。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.artifacts.get` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| GetContext |
|---|
| `` rpc GetContext(`GetContextRequest`) returns (`Context`) `` 擷取指定的 Context。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.contexts.get` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| GetExecution |
|---|
| `` rpc GetExecution(`GetExecutionRequest`) returns (`Execution`) `` 擷取指定的 Execution。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.executions.get` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| GetMetadataSchema |
|---|
| `` rpc GetMetadataSchema(`GetMetadataSchemaRequest`) returns (`MetadataSchema`) `` 擷取指定的 MetadataSchema。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.metadataSchemas.get` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| GetMetadataStore |
|---|
| `` rpc GetMetadataStore(`GetMetadataStoreRequest`) returns (`MetadataStore`) `` 擷取指定的 MetadataStore。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.metadataStores.get` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| ListArtifacts |
|---|
| `` rpc ListArtifacts(`ListArtifactsRequest`) returns (`ListArtifactsResponse`) `` 列出 MetadataStore 中的 Artifacts。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.artifacts.list` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| ListContexts |
|---|
| `` rpc ListContexts(`ListContextsRequest`) returns (`ListContextsResponse`) `` 列出 MetadataStore 中的 Contexts。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.contexts.list` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| ListExecutions |
|---|
| `` rpc ListExecutions(`ListExecutionsRequest`) returns (`ListExecutionsResponse`) `` 列出 MetadataStore 中的 Executions。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.executions.list` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| ListMetadataSchemas |
|---|
| `` rpc ListMetadataSchemas(`ListMetadataSchemasRequest`) returns (`ListMetadataSchemasResponse`) `` 列出 MetadataSchemas。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.metadataSchemas.list` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| ListMetadataStores |
|---|
| `` rpc ListMetadataStores(`ListMetadataStoresRequest`) returns (`ListMetadataStoresResponse`) `` 列出 Location 的 MetadataStores。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.metadataStores.list` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| PurgeArtifacts |
|---|
| `` rpc PurgeArtifacts(`PurgeArtifactsRequest`) returns (`Operation`) `` 清除 Artifacts。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.artifacts.delete` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| PurgeContexts |
|---|
| `` rpc PurgeContexts(`PurgeContextsRequest`) returns (`Operation`) `` 清除 Context。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.contexts.delete` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| PurgeExecutions |
|---|
| `` rpc PurgeExecutions(`PurgeExecutionsRequest`) returns (`Operation`) `` 清除 Execution。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.executions.delete` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| QueryArtifactLineageSubgraph |
|---|
| `` rpc QueryArtifactLineageSubgraph(`QueryArtifactLineageSubgraphRequest`) returns (`LineageSubgraph`) `` 擷取 Artifact 的血緣，該血緣以透過 Event 邊連接的 Artifacts 與 Executions 表示，並以 LineageSubgraph 傳回。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `artifact` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.artifacts.get` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| QueryContextLineageSubgraph |
|---|
| `` rpc QueryContextLineageSubgraph(`QueryContextLineageSubgraphRequest`) returns (`LineageSubgraph`) `` 擷取指定 Context 內透過事件邊連接、以 LineageSubgraph 形式傳回的 Artifact 與 Execution。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `context` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.contexts.queryContextLineageSubgraph` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| QueryExecutionInputsAndOutputs |
|---|
| `` rpc QueryExecutionInputsAndOutputs(`QueryExecutionInputsAndOutputsRequest`) returns (`LineageSubgraph`) `` 以 LineageSubgraph 的形式，取得此 Execution 的輸入與輸出 Artifact 集合，該子圖亦包含 Execution 與相連的 Events。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `execution` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.executions.queryExecutionInputsAndOutputs` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| RemoveContextChildren |
|---|
| `` rpc RemoveContextChildren(`RemoveContextChildrenRequest`) returns (`RemoveContextChildrenResponse`) `` 從父 Context 移除一組子 Context。若任何子 Context 未加入父 Context，系統會直接略過。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `context` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.contexts.addContextChildren` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| UpdateArtifact |
|---|
| `` rpc UpdateArtifact(`UpdateArtifactRequest`) returns (`Artifact`) `` 更新已儲存的 Artifact。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.artifacts.update` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| UpdateContext |
|---|
| `` rpc UpdateContext(`UpdateContextRequest`) returns (`Context`) `` 更新已儲存的 Context。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.contexts.update` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| UpdateExecution |
|---|
| `` rpc UpdateExecution(`UpdateExecutionRequest`) returns (`Execution`) `` 更新已儲存的 Execution。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.executions.update` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

## MigrationService

將資源從 automl.googleapis.com、datalabeling.googleapis.com 和 ml.googleapis.com 遷移至 Agent Platform 的服務。

| BatchMigrateResources |
|---|
| `` rpc BatchMigrateResources(`BatchMigrateResourcesRequest`) returns (`Operation`) `` 將資源從 ml.googleapis.com、automl.googleapis.com 和 datalabeling.googleapis.com 批次移轉至 Agent Platform。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.migratableResources.migrate` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| SearchMigratableResources |
|---|
| `` rpc SearchMigratableResources(`SearchMigratableResourcesRequest`) returns (`SearchMigratableResourcesResponse`) `` 搜尋 automl.googleapis.com、datalabeling.googleapis.com 和 ml.googleapis.com 中所有可移轉至 Agent Platform 指定 Location 的資源。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.migratableResources.search` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

## ModelGardenService

Model Garden Service 的介面。

| Deploy |
|---|
| `` rpc Deploy(`DeployRequest`) returns (`Operation`) `` 將模型部署至新的端點。 授權範圍：   需要以下其中一個 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` - `https://www.googleapis.com/auth/aiplatform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `destination` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.endpoints.create` - `aiplatform.endpoints.deploy` - `aiplatform.models.upload` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| GetPublisherModel |
|---|
| `` rpc GetPublisherModel(`GetPublisherModelRequest`) returns (`PublisherModel`) `` 取得 Model Garden 發布者模型。 授權範圍：   需要以下其中一個 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` - `https://www.googleapis.com/auth/aiplatform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 |

## ModelService

用於管理 Agent Platform 機器學習模型的服務。

| BatchImportEvaluatedAnnotations |
|---|
| `` rpc BatchImportEvaluatedAnnotations(`BatchImportEvaluatedAnnotationsRequest`) returns (`BatchImportEvaluatedAnnotationsResponse`) `` 匯入外部產生的 EvaluatedAnnotations 清單。 授權範圍：   需要以下其中一個 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` - `https://www.googleapis.com/auth/aiplatform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.modelEvaluationSlices.import` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| BatchImportModelEvaluationSlices |
|---|
| `` rpc BatchImportModelEvaluationSlices(`BatchImportModelEvaluationSlicesRequest`) returns (`BatchImportModelEvaluationSlicesResponse`) `` 匯入一份外部產生的 ModelEvaluationSlice 清單。 授權範圍：   需要以下其中一個 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` - `https://www.googleapis.com/auth/aiplatform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.modelEvaluationSlices.import` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| CopyModel |
|---|
| `` rpc CopyModel(`CopyModelRequest`) returns (`Operation`) `` 將既有的 Agent Platform Model 複製至指定的 Location。 來源 Model 必須存在於相同的 Project 中。 複製自訂 Model 時，使用者本身須負責使 `Model.metadata` 內容不因區域而異，並確保其相依的任何資源（例如檔案）保持可存取。 授權範圍：   需要以下其中一個 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` - `https://www.googleapis.com/auth/aiplatform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.models.upload` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| DeleteModel |
|---|
| `` rpc DeleteModel(`DeleteModelRequest`) returns (`Operation`) `` 刪除 Model。 若任何 `Endpoint` 資源的 `deployed_models` 欄位中有以該模型為基礎的 `DeployedModel`，則無法刪除該模型。 授權範圍：   需要以下其中一個 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` - `https://www.googleapis.com/auth/aiplatform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.models.delete` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| DeleteModelVersion |
|---|
| `` rpc DeleteModelVersion(`DeleteModelVersionRequest`) returns (`Operation`) `` 刪除 Model 版本。 僅有在沒有從該模型版本建立的 `DeployedModels` 時，才能刪除模型版本。 不允許刪除 Model 中唯一的版本。 請改用 `DeleteModel` 刪除 Model。 授權範圍：   需要以下其中一個 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` - `https://www.googleapis.com/auth/aiplatform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.models.delete` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| ExportModel |
|---|
| `` rpc ExportModel(`ExportModelRequest`) returns (`Operation`) `` 將已訓練、可匯出的 Model 匯出至使用者指定的位置。 若 Model 至少有一個 `supported export format`，即視為可匯出。 授權範圍：   需要以下其中一個 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` - `https://www.googleapis.com/auth/aiplatform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.models.export` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| GetModel |
|---|
| `` rpc GetModel(`GetModelRequest`) returns (`Model`) `` 取得 Model 授權範圍：   需要以下其中一個 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` - `https://www.googleapis.com/auth/aiplatform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.models.get` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| GetModelEvaluation |
|---|
| `` rpc GetModelEvaluation(`GetModelEvaluationRequest`) returns (`ModelEvaluation`) `` 取得 ModelEvaluation。 授權範圍：   需要以下其中一個 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` - `https://www.googleapis.com/auth/aiplatform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.modelEvaluations.get` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| GetModelEvaluationSlice |
|---|
| `` rpc GetModelEvaluationSlice(`GetModelEvaluationSliceRequest`) returns (`ModelEvaluationSlice`) `` 取得 ModelEvaluationSlice。 授權範圍：   需要以下其中一個 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` - `https://www.googleapis.com/auth/aiplatform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.modelEvaluationSlices.get` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| ImportModelEvaluation |
|---|
| `` rpc ImportModelEvaluation(`ImportModelEvaluationRequest`) returns (`ModelEvaluation`) `` 匯入外部產生的 ModelEvaluation。 授權範圍：   需要以下其中一個 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` - `https://www.googleapis.com/auth/aiplatform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.modelEvaluations.import` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| ListModelEvaluationSlices |
|---|
| `` rpc ListModelEvaluationSlices(`ListModelEvaluationSlicesRequest`) returns (`ListModelEvaluationSlicesResponse`) `` 列出 ModelEvaluation 中的 ModelEvaluationSlices。 授權範圍：   需要以下其中一個 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` - `https://www.googleapis.com/auth/aiplatform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.modelEvaluationSlices.list` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| ListModelEvaluations |
|---|
| `` rpc ListModelEvaluations(`ListModelEvaluationsRequest`) returns (`ListModelEvaluationsResponse`) `` 列出 Model 中的 ModelEvaluations。 授權範圍：   需要以下其中一個 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` - `https://www.googleapis.com/auth/aiplatform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.modelEvaluations.list` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| ListModelVersionCheckpoints |
|---|
| `` rpc ListModelVersionCheckpoints(`ListModelVersionCheckpointsRequest`) returns (`ListModelVersionCheckpointsResponse`) `` 列出指定模型版本的檢查點。 授權範圍：   需要以下其中一個 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` - `https://www.googleapis.com/auth/aiplatform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.models.get` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| ListModelVersions |
|---|
| `` rpc ListModelVersions(`ListModelVersionsRequest`) returns (`ListModelVersionsResponse`) `` 列出指定模型的版本。 授權範圍：   需要以下其中一個 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` - `https://www.googleapis.com/auth/aiplatform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.models.get` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| ListModels |
|---|
| `` rpc ListModels(`ListModelsRequest`) returns (`ListModelsResponse`) `` 列出 Location 中的 Models。 授權範圍：   需要以下其中一個 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` - `https://www.googleapis.com/auth/aiplatform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.models.list` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| MergeVersionAliases |
|---|
| `` rpc MergeVersionAliases(`MergeVersionAliasesRequest`) returns (`Model`) `` 合併一組模型版本的別名。 授權範圍：   需要以下其中一個 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` - `https://www.googleapis.com/auth/aiplatform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.models.update` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| UpdateExplanationDataset |
|---|
| `` rpc UpdateExplanationDataset(`UpdateExplanationDatasetRequest`) returns (`Operation`) `` 逐步更新範例模型所使用的資料集。 授權範圍：   需要以下其中一個 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` - `https://www.googleapis.com/auth/aiplatform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `model` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.models.update` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| UpdateModel |
|---|
| `` rpc UpdateModel(`UpdateModelRequest`) returns (`Model`) `` 更新模型。 授權範圍：   需要以下其中一個 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` - `https://www.googleapis.com/auth/aiplatform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.models.update` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| UploadModel |
|---|
| `` rpc UploadModel(`UploadModelRequest`) returns (`Operation`) `` 將 Model 構件上傳至 Agent Platform。 授權範圍：   需要以下其中一個 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` - `https://www.googleapis.com/auth/aiplatform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.models.upload` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

## NotebookService

Vertex Notebook 服務的介面（又稱 Workbench 上的 Colab）。

| AssignNotebookRuntime |
|---|
| `` rpc AssignNotebookRuntime(`AssignNotebookRuntimeRequest`) returns (`Operation`) `` 將 NotebookRuntime 指派給特定 Notebook 檔案的使用者。這個方法會傳回現有的指派，或產生新的指派。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.notebookRuntimes.assign` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| CreateNotebookExecutionJob |
|---|
| `` rpc CreateNotebookExecutionJob(`CreateNotebookExecutionJobRequest`) returns (`Operation`) `` 建立 NotebookExecutionJob。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.notebookExecutionJobs.create` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| CreateNotebookRuntimeTemplate |
|---|
| `` rpc CreateNotebookRuntimeTemplate(`CreateNotebookRuntimeTemplateRequest`) returns (`Operation`) `` 建立 NotebookRuntimeTemplate。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.notebookRuntimeTemplates.create` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| DeleteNotebookExecutionJob |
|---|
| `` rpc DeleteNotebookExecutionJob(`DeleteNotebookExecutionJobRequest`) returns (`Operation`) `` 刪除 NotebookExecutionJob。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.notebookExecutionJobs.delete` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| DeleteNotebookRuntime |
|---|
| `` rpc DeleteNotebookRuntime(`DeleteNotebookRuntimeRequest`) returns (`Operation`) `` 刪除 NotebookRuntime。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.notebookRuntimes.delete` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| DeleteNotebookRuntimeTemplate |
|---|
| `` rpc DeleteNotebookRuntimeTemplate(`DeleteNotebookRuntimeTemplateRequest`) returns (`Operation`) `` 刪除 NotebookRuntimeTemplate。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.notebookRuntimeTemplates.delete` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| GetNotebookExecutionJob |
|---|
| `` rpc GetNotebookExecutionJob(`GetNotebookExecutionJobRequest`) returns (`NotebookExecutionJob`) `` 取得 NotebookExecutionJob。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.notebookExecutionJobs.get` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| GetNotebookRuntime |
|---|
| `` rpc GetNotebookRuntime(`GetNotebookRuntimeRequest`) returns (`NotebookRuntime`) `` 取得 NotebookRuntime。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.notebookRuntimes.get` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| GetNotebookRuntimeTemplate |
|---|
| `` rpc GetNotebookRuntimeTemplate(`GetNotebookRuntimeTemplateRequest`) returns (`NotebookRuntimeTemplate`) `` 取得 NotebookRuntimeTemplate。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.notebookRuntimeTemplates.get` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| ListNotebookExecutionJobs |
|---|
| `` rpc ListNotebookExecutionJobs(`ListNotebookExecutionJobsRequest`) returns (`ListNotebookExecutionJobsResponse`) `` 列出某個位置中的 NotebookExecutionJobs。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.notebookExecutionJobs.list` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| ListNotebookRuntimeTemplates |
|---|
| `` rpc ListNotebookRuntimeTemplates(`ListNotebookRuntimeTemplatesRequest`) returns (`ListNotebookRuntimeTemplatesResponse`) `` 列出指定位置中的 NotebookRuntimeTemplate。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.notebookRuntimeTemplates.list` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| ListNotebookRuntimes |
|---|
| `` rpc ListNotebookRuntimes(`ListNotebookRuntimesRequest`) returns (`ListNotebookRuntimesResponse`) `` 列出 Location 中的 NotebookRuntimes。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.notebookRuntimes.list` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| StartNotebookRuntime |
|---|
| `` rpc StartNotebookRuntime(`StartNotebookRuntimeRequest`) returns (`Operation`) `` 啟動 NotebookRuntime。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.notebookRuntimes.start` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| StopNotebookRuntime |
|---|
| `` rpc StopNotebookRuntime(`StopNotebookRuntimeRequest`) returns (`Operation`) `` 停止 NotebookRuntime。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 |

| UpdateNotebookRuntimeTemplate |
|---|
| `` rpc UpdateNotebookRuntimeTemplate(`UpdateNotebookRuntimeTemplateRequest`) returns (`NotebookRuntimeTemplate`) `` 更新 NotebookRuntimeTemplate。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.notebookRuntimeTemplates.update` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| UpgradeNotebookRuntime |
|---|
| `` rpc UpgradeNotebookRuntime(`UpgradeNotebookRuntimeRequest`) returns (`Operation`) `` 升級 NotebookRuntime。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.notebookRuntimes.upgrade` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

## PersistentResourceService

用於管理 Agent Platform 機器學習 PersistentResource 的服務。

| CreatePersistentResource |
|---|
| `` rpc CreatePersistentResource(`CreatePersistentResourceRequest`) returns (`Operation`) `` 建立 PersistentResource。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.persistentResources.create` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| DeletePersistentResource |
|---|
| `` rpc DeletePersistentResource(`DeletePersistentResourceRequest`) returns (`Operation`) `` 刪除 PersistentResource。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.persistentResources.delete` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| GetPersistentResource |
|---|
| `` rpc GetPersistentResource(`GetPersistentResourceRequest`) returns (`PersistentResource`) `` 取得 PersistentResource。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.persistentResources.get` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| ListPersistentResources |
|---|
| `` rpc ListPersistentResources(`ListPersistentResourcesRequest`) returns (`ListPersistentResourcesResponse`) `` 列出 Location 中的 PersistentResources。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.persistentResources.list` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| RebootPersistentResource |
|---|
| `` rpc RebootPersistentResource(`RebootPersistentResourceRequest`) returns (`Operation`) `` 重新啟動 PersistentResource。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 |

| UpdatePersistentResource |
|---|
| `` rpc UpdatePersistentResource(`UpdatePersistentResourceRequest`) returns (`Operation`) `` 更新 PersistentResource。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 |

## PipelineService

用於建立及管理 Agent Platform 管線的服務。 這同時包含 `TrainingPipeline` 資源（用於 AutoML 和自訂訓練）及 `PipelineJob` 資源（用於 Agent Platform Pipelines）。

| BatchCancelPipelineJobs |
|---|
| `` rpc BatchCancelPipelineJobs(`BatchCancelPipelineJobsRequest`) returns (`Operation`) `` 批次取消 PipelineJob。首先，伺服器會檢查所有作業是否皆處於非終端狀態，並略過已終止的作業。若作業失敗，則不會取消任何管線作業。伺服器會定期輪詢所有管線作業的狀態，以檢查取消狀態。此作業會傳回 LRO。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.pipelineJobs.cancel` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| BatchDeletePipelineJobs |
|---|
| `` rpc BatchDeletePipelineJobs(`BatchDeletePipelineJobsRequest`) returns (`Operation`) `` 批次刪除 PipelineJob 作業是不可分割的。若失敗，則不會刪除任何 PipelineJob。若成功，則會刪除所有 PipelineJob。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.pipelineJobs.delete` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| CancelPipelineJob |
|---|
| `` rpc CancelPipelineJob(`CancelPipelineJobRequest`) returns (`Empty`) `` 取消 PipelineJob。 對 PipelineJob 啟動非同步取消。 伺服器會盡最大努力取消管線，但不保證成功。 用戶端可使用 `PipelineService.GetPipelineJob` 或其他方法，檢查取消是否成功，或管線是否在取消後仍完成。 取消成功時，PipelineJob 不會被刪除；而是會變成一個管線，其 `PipelineJob.error` 值所含狀態的 `google.rpc.Status.code` 為 1，對應至 `Code.CANCELLED`，且 `PipelineJob.state` 會設為 `CANCELLED`。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.pipelineJobs.cancel` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| CancelTrainingPipeline |
|---|
| `` rpc CancelTrainingPipeline(`CancelTrainingPipelineRequest`) returns (`Empty`) `` 取消 TrainingPipeline。 對 TrainingPipeline 啟動非同步取消。 伺服器會盡最大努力取消管線，但不保證成功。 用戶端可使用 `PipelineService.GetTrainingPipeline` 或其他方法，檢查取消是否成功，或管線是否在取消後仍完成。 取消成功時，TrainingPipeline 不會被刪除；而是會變成一個管線，其 `TrainingPipeline.error` 值所含狀態的 `google.rpc.Status.code` 為 1，對應至 `Code.CANCELLED`，且 `TrainingPipeline.state` 會設為 `CANCELLED`。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.trainingPipelines.cancel` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| CreatePipelineJob |
|---|
| `` rpc CreatePipelineJob(`CreatePipelineJobRequest`) returns (`PipelineJob`) `` 建立 PipelineJob。建立的 PipelineJob 會立即執行。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.pipelineJobs.create` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| CreateTrainingPipeline |
|---|
| `` rpc CreateTrainingPipeline(`CreateTrainingPipelineRequest`) returns (`TrainingPipeline`) `` 建立 TrainingPipeline。TrainingPipeline 一經建立，便會立即嘗試執行。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.trainingPipelines.create` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| DeletePipelineJob |
|---|
| `` rpc DeletePipelineJob(`DeletePipelineJobRequest`) returns (`Operation`) `` 刪除 PipelineJob。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.pipelineJobs.delete` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| DeleteTrainingPipeline |
|---|
| `` rpc DeleteTrainingPipeline(`DeleteTrainingPipelineRequest`) returns (`Operation`) `` 刪除 TrainingPipeline。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.trainingPipelines.delete` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| GetPipelineJob |
|---|
| `` rpc GetPipelineJob(`GetPipelineJobRequest`) returns (`PipelineJob`) `` 取得 PipelineJob。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.pipelineJobs.get` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| GetTrainingPipeline |
|---|
| `` rpc GetTrainingPipeline(`GetTrainingPipelineRequest`) returns (`TrainingPipeline`) `` 取得 TrainingPipeline。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.trainingPipelines.get` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| ListPipelineJobs |
|---|
| `` rpc ListPipelineJobs(`ListPipelineJobsRequest`) returns (`ListPipelineJobsResponse`) `` 列出某個位置中的 PipelineJob。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.pipelineJobs.list` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| ListTrainingPipelines |
|---|
| `` rpc ListTrainingPipelines(`ListTrainingPipelinesRequest`) returns (`ListTrainingPipelinesResponse`) `` 列出某個 Location 中的 TrainingPipelines。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.trainingPipelines.list` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

## PredictionService

用於線上預測與說明的服務。

| DeleteResponse |
|---|
| `` rpc DeleteResponse(`DeleteResponseRequest`) returns (`HttpBody`) `` 刪除端點的回應。 授權範圍：   需要以下其中一個 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` - `https://www.googleapis.com/auth/cloud-platform.read-only` - `https://www.googleapis.com/auth/cloud-vertex-ai.firstparty.predict` - `https://www.googleapis.com/auth/aiplatform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.responses.delete` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| DirectPredict |
|---|
| `` rpc DirectPredict(`DirectPredictRequest`) returns (`DirectPredictResponse`) `` 對 Vertex 第一方產品與框架的 gRPC 模型伺服器執行一元線上預測請求。 授權範圍：   需要以下其中一個 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` - `https://www.googleapis.com/auth/cloud-platform.read-only` - `https://www.googleapis.com/auth/cloud-vertex-ai.firstparty.predict` - `https://www.googleapis.com/auth/aiplatform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `endpoint` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.endpoints.predict` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| DirectRawPredict |
|---|
| `` rpc DirectRawPredict(`DirectRawPredictRequest`) returns (`DirectRawPredictResponse`) `` 對自訂容器的 gRPC 模型伺服器執行一元線上預測請求。 授權範圍：   需要以下其中一個 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` - `https://www.googleapis.com/auth/cloud-platform.read-only` - `https://www.googleapis.com/auth/cloud-vertex-ai.firstparty.predict` - `https://www.googleapis.com/auth/aiplatform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `endpoint` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.endpoints.predict` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| EmbedContent |
|---|
| `` rpc EmbedContent(`EmbedContentRequest`) returns (`EmbedContentResponse`) `` 使用多模態輸入嵌入內容。 授權範圍：   需要以下其中一個 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` - `https://www.googleapis.com/auth/cloud-platform.read-only` - `https://www.googleapis.com/auth/cloud-vertex-ai.firstparty.predict` - `https://www.googleapis.com/auth/aiplatform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `model` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.endpoints.predict` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| Explain |
|---|
| `` rpc Explain(`ExplainRequest`) returns (`ExplainResponse`) `` 執行線上解說。 若指定 `deployed_model_id`，對應的 DeployModel 必須填入 `explanation_spec`。 若未指定 `deployed_model_id`，所有 DeployedModels 都必須填入 `explanation_spec`。 授權範圍：   需要以下其中一個 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` - `https://www.googleapis.com/auth/cloud-platform.read-only` - `https://www.googleapis.com/auth/cloud-vertex-ai.firstparty.predict` - `https://www.googleapis.com/auth/aiplatform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `endpoint` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.endpoints.explain` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| GenerateContent |
|---|
| `` rpc GenerateContent(`GenerateContentRequest`) returns (`GenerateContentResponse`) `` 使用多模態輸入產生內容。 授權範圍：   需要以下其中一個 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` - `https://www.googleapis.com/auth/cloud-platform.read-only` - `https://www.googleapis.com/auth/cloud-vertex-ai.firstparty.predict` - `https://www.googleapis.com/auth/aiplatform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `model` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.endpoints.predict` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| GetResponse |
|---|
| `` rpc GetResponse(`GetResponseRequest`) returns (`HttpBody`) `` 取得端點的回應。 授權範圍：   需要以下其中一個 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` - `https://www.googleapis.com/auth/cloud-platform.read-only` - `https://www.googleapis.com/auth/cloud-vertex-ai.firstparty.predict` - `https://www.googleapis.com/auth/aiplatform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.responses.get` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| Predict |
|---|
| `` rpc Predict(`PredictRequest`) returns (`PredictResponse`) `` 執行線上推論。 使用此方法對 Google 的生成式 AI 模型，以及部署至 Gemini Enterprise Agent Platform 的自訂模型執行推論。 此方法同時支援生成式 AI 任務（例如影像生成、虛擬試穿、文字生成和多模態嵌入），以及傳統機器學習任務（例如分類和迴歸）。 若要對基準（未微調）Gemini 模型執行推論，請參閱 `GenerateContent`。 授權範圍：   需要以下其中一個 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` - `https://www.googleapis.com/auth/cloud-platform.read-only` - `https://www.googleapis.com/auth/cloud-vertex-ai.firstparty.predict` - `https://www.googleapis.com/auth/aiplatform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `endpoint` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.endpoints.predict` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| RawPredict |
|---|
| `` rpc RawPredict(`RawPredictRequest`) returns (`HttpBody`) `` 使用任意 HTTP 承載執行線上預測。 回應包含下列 HTTP 標頭：- `X-Vertex-AI-Endpoint-Id`：提供此預測的 `Endpoint` ID。- `X-Vertex-AI-Deployed-Model-Id`：提供此預測之 Endpoint 的 `DeployedModel` ID。 授權範圍：   需要以下其中一個 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` - `https://www.googleapis.com/auth/cloud-platform.read-only` - `https://www.googleapis.com/auth/cloud-vertex-ai.firstparty.predict` - `https://www.googleapis.com/auth/aiplatform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `endpoint` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.endpoints.predict` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| ServerStreamingPredict |
|---|
| `` rpc ServerStreamingPredict(`StreamingPredictRequest`) returns (`StreamingPredictResponse`) `` 為 Vertex LLM 串流執行伺服器端串流線上預測請求。 授權範圍：   需要以下其中一個 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` - `https://www.googleapis.com/auth/cloud-platform.read-only` - `https://www.googleapis.com/auth/cloud-vertex-ai.firstparty.predict` - `https://www.googleapis.com/auth/aiplatform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `endpoint` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.endpoints.predict` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| StreamDirectPredict |
|---|
| `` rpc StreamDirectPredict(`StreamDirectPredictRequest`) returns (`StreamDirectPredictResponse`) `` 對 Vertex 第一方產品與框架的 gRPC 模型伺服器執行串流線上預測請求。 授權範圍：   需要以下其中一個 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` - `https://www.googleapis.com/auth/cloud-platform.read-only` - `https://www.googleapis.com/auth/cloud-vertex-ai.firstparty.predict` - `https://www.googleapis.com/auth/aiplatform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `endpoint` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.endpoints.predict` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| StreamDirectRawPredict |
|---|
| `` rpc StreamDirectRawPredict(`StreamDirectRawPredictRequest`) returns (`StreamDirectRawPredictResponse`) `` 對自訂容器的 gRPC 模型伺服器執行串流線上預測請求。 授權範圍：   需要以下其中一個 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` - `https://www.googleapis.com/auth/cloud-platform.read-only` - `https://www.googleapis.com/auth/cloud-vertex-ai.firstparty.predict` - `https://www.googleapis.com/auth/aiplatform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `endpoint` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.endpoints.predict` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| StreamGenerateContent |
|---|
| `` rpc StreamGenerateContent(`GenerateContentRequest`) returns (`GenerateContentResponse`) `` 使用多模態輸入產生內容，並支援串流。 授權範圍：   需要以下其中一個 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` - `https://www.googleapis.com/auth/cloud-platform.read-only` - `https://www.googleapis.com/auth/cloud-vertex-ai.firstparty.predict` - `https://www.googleapis.com/auth/aiplatform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `model` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.endpoints.predict` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| StreamRawPredict |
|---|
| `` rpc StreamRawPredict(`StreamRawPredictRequest`) returns (`HttpBody`) `` 使用任意 HTTP 酬載執行串流線上預測。 授權範圍：   需要以下其中一個 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` - `https://www.googleapis.com/auth/cloud-platform.read-only` - `https://www.googleapis.com/auth/cloud-vertex-ai.firstparty.predict` - `https://www.googleapis.com/auth/aiplatform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `endpoint` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.endpoints.predict` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| StreamingPredict |
|---|
| > [!WARNING] > 此項目已淘汰！ `` rpc StreamingPredict(`StreamingPredictRequest`) returns (`StreamingPredictResponse`) `` 已淘汰：已重新命名為 `PredictionService.StreamDirectPredict`。 對 Vertex 第一方產品與框架執行串流線上預測請求。 授權範圍：   需要以下其中一個 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` - `https://www.googleapis.com/auth/cloud-platform.read-only` - `https://www.googleapis.com/auth/cloud-vertex-ai.firstparty.predict` - `https://www.googleapis.com/auth/aiplatform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `endpoint` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.endpoints.predict` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| StreamingRawPredict |
|---|
| `` rpc StreamingRawPredict(`StreamingRawPredictRequest`) returns (`StreamingRawPredictResponse`) `` 透過 gRPC 執行串流線上預測請求。 授權範圍：   需要以下其中一個 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` - `https://www.googleapis.com/auth/cloud-platform.read-only` - `https://www.googleapis.com/auth/cloud-vertex-ai.firstparty.predict` - `https://www.googleapis.com/auth/aiplatform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `endpoint` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.endpoints.predict` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

## ReasoningEngineExecutionService

用於在 Reasoning Engine 上執行查詢的服務。

| AsyncQueryReasoningEngine |
|---|
| `` rpc AsyncQueryReasoningEngine(`AsyncQueryReasoningEngineRequest`) returns (`Operation`) `` 使用推理引擎執行非同步查詢。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.reasoningEngines.query` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| BidiInvokeReasoningEngine |
|---|
| `` rpc BidiInvokeReasoningEngine(`BidiInvokeReasoningEngineRequest`) returns (`HttpBody`) `` 使用任意 WebSocket 請求呼叫推理引擎，以進行雙向串流 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下其中一個 [IAM](https://cloud.google.com/iam/docs) 權限（依資源類型而定）：- `aiplatform.reasoningEngines.query` - `aiplatform.reasoningEngineRuntimeRevisions.query` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| CancelAsyncQueryReasoningEngine |
|---|
| `` rpc CancelAsyncQueryReasoningEngine(`CancelAsyncQueryReasoningEngineRequest`) returns (`CancelAsyncQueryReasoningEngineResponse`) `` 取消 AsyncQueryReasoningEngine 作業。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.reasoningEngines.query` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| InvokeReasoningEngine |
|---|
| `` rpc InvokeReasoningEngine(`InvokeReasoningEngineRequest`) returns (`HttpBody`) `` 使用任意 HTTP 請求呼叫推理引擎，適用於一元與伺服器端串流兩種情況。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下其中一個 [IAM](https://cloud.google.com/iam/docs) 權限（依資源類型而定）：- `aiplatform.reasoningEngines.query` - `aiplatform.reasoningEngineRuntimeRevisions.query` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| QueryReasoningEngine |
|---|
| `` rpc QueryReasoningEngine(`QueryReasoningEngineRequest`) returns (`QueryReasoningEngineResponse`) `` 使用推理引擎執行查詢。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下其中一個 [IAM](https://cloud.google.com/iam/docs) 權限（依資源類型而定）：- `aiplatform.reasoningEngines.query` - `aiplatform.reasoningEngineRuntimeRevisions.query` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| StreamQueryReasoningEngine |
|---|
| `` rpc StreamQueryReasoningEngine(`StreamQueryReasoningEngineRequest`) returns (`HttpBody`) `` 使用推理引擎串流查詢。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下其中一個 [IAM](https://cloud.google.com/iam/docs) 權限（依資源類型而定）：- `aiplatform.reasoningEngines.query` - `aiplatform.reasoningEngineRuntimeRevisions.query` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

## ReasoningEngineService

用於管理 Agent Platform 的 Reasoning Engines 的服務。

| CreateReasoningEngine |
|---|
| `` rpc CreateReasoningEngine(`CreateReasoningEngineRequest`) returns (`Operation`) `` 建立推理引擎。 授權範圍：   需要以下其中一個 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` - `https://www.googleapis.com/auth/aiplatform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.reasoningEngines.create` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| DeleteReasoningEngine |
|---|
| `` rpc DeleteReasoningEngine(`DeleteReasoningEngineRequest`) returns (`Operation`) `` 刪除推理引擎。 授權範圍：   需要以下其中一個 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` - `https://www.googleapis.com/auth/aiplatform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.reasoningEngines.delete` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| GetReasoningEngine |
|---|
| `` rpc GetReasoningEngine(`GetReasoningEngineRequest`) returns (`ReasoningEngine`) `` 取得推理引擎。 授權範圍：   需要以下其中一個 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` - `https://www.googleapis.com/auth/aiplatform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.reasoningEngines.get` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| ListReasoningEngines |
|---|
| `` rpc ListReasoningEngines(`ListReasoningEnginesRequest`) returns (`ListReasoningEnginesResponse`) `` 列出某個位置中的推理引擎。 授權範圍：   需要以下其中一個 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` - `https://www.googleapis.com/auth/aiplatform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.reasoningEngines.list` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| UpdateReasoningEngine |
|---|
| `` rpc UpdateReasoningEngine(`UpdateReasoningEngineRequest`) returns (`Operation`) `` 更新推理引擎。 授權範圍：   需要以下其中一個 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` - `https://www.googleapis.com/auth/aiplatform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.reasoningEngines.update` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

## SandboxEnvironmentExecutionService

用於在 Sandbox Environments 上執行的服務。

| AuthorizeSandboxEnvironmentAccess |
|---|
| `` rpc AuthorizeSandboxEnvironmentAccess(`AuthorizeSandboxEnvironmentAccessRequest`) returns (`AuthorizeSandboxEnvironmentAccessResponse`) `` 檢查呼叫者是否有權存取沙箱環境。 授權完全由下列 `method_policy` 的 API 基礎架構執行；處理常式不執行任何操作。 成功回應表示呼叫端在具名沙箱上持有 `sandboxEnvironments.execute`。 由沙箱資料平面代理使用，其會轉送呼叫端的憑證，且僅在成功時代理流量。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.sandboxEnvironments.execute` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| ExecuteCode |
|---|
| `` rpc ExecuteCode(`ExecuteCodeRequest`) returns (`ExecuteCodeResponse`) `` 以無狀態方式執行程式碼。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 |

| ExecuteSandboxEnvironment |
|---|
| `` rpc ExecuteSandboxEnvironment(`ExecuteSandboxEnvironmentRequest`) returns (`ExecuteSandboxEnvironmentResponse`) `` 使用沙箱環境執行。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.sandboxEnvironments.execute` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

## SandboxEnvironmentService

用於管理 SandboxEnvironments 的服務。

| CreateSandboxEnvironment |
|---|
| `` rpc CreateSandboxEnvironment(`CreateSandboxEnvironmentRequest`) returns (`Operation`) `` 在指定的推理引擎中建立 `SandboxEnvironment`。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.sandboxEnvironments.create` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| CreateSandboxEnvironmentTemplate |
|---|
| `` rpc CreateSandboxEnvironmentTemplate(`CreateSandboxEnvironmentTemplateRequest`) returns (`Operation`) `` 在指定的推理引擎中建立 `SandboxEnvironmentTemplate`。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 |

| DeleteSandboxEnvironment |
|---|
| `` rpc DeleteSandboxEnvironment(`DeleteSandboxEnvironmentRequest`) returns (`Operation`) `` 刪除特定的 `SandboxEnvironment`。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.sandboxEnvironments.delete` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| DeleteSandboxEnvironmentSnapshot |
|---|
| `` rpc DeleteSandboxEnvironmentSnapshot(`DeleteSandboxEnvironmentSnapshotRequest`) returns (`Operation`) `` 刪除特定的 `SandboxEnvironmentSnapshot`。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 |

| DeleteSandboxEnvironmentTemplate |
|---|
| `` rpc DeleteSandboxEnvironmentTemplate(`DeleteSandboxEnvironmentTemplateRequest`) returns (`Operation`) `` 刪除特定的 `SandboxEnvironmentTemplate`。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 |

| GetSandboxEnvironment |
|---|
| `` rpc GetSandboxEnvironment(`GetSandboxEnvironmentRequest`) returns (`SandboxEnvironment`) `` 取得特定 `SandboxEnvironment` 的詳細資料。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.sandboxEnvironments.get` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| GetSandboxEnvironmentSnapshot |
|---|
| `` rpc GetSandboxEnvironmentSnapshot(`GetSandboxEnvironmentSnapshotRequest`) returns (`SandboxEnvironmentSnapshot`) `` 取得特定 `SandboxEnvironmentSnapshot` 的詳細資料。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 |

| GetSandboxEnvironmentTemplate |
|---|
| `` rpc GetSandboxEnvironmentTemplate(`GetSandboxEnvironmentTemplateRequest`) returns (`SandboxEnvironmentTemplate`) `` 取得特定 `SandboxEnvironmentTemplate` 的詳細資料。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 |

| ListSandboxEnvironmentSnapshots |
|---|
| `` rpc ListSandboxEnvironmentSnapshots(`ListSandboxEnvironmentSnapshotsRequest`) returns (`ListSandboxEnvironmentSnapshotsResponse`) `` 列出指定推理引擎中的 `SandboxEnvironmentSnapshot`s。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 |

| ListSandboxEnvironmentTemplates |
|---|
| `` rpc ListSandboxEnvironmentTemplates(`ListSandboxEnvironmentTemplatesRequest`) returns (`ListSandboxEnvironmentTemplatesResponse`) `` 列出指定推理引擎中的 `SandboxEnvironmentTemplate`s。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 |

| ListSandboxEnvironments |
|---|
| `` rpc ListSandboxEnvironments(`ListSandboxEnvironmentsRequest`) returns (`ListSandboxEnvironmentsResponse`) `` 列出指定推理引擎中的 `SandboxEnvironment`s。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.sandboxEnvironments.list` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| PauseSandboxEnvironment |
|---|
| `` rpc PauseSandboxEnvironment(`PauseSandboxEnvironmentRequest`) returns (`Operation`) `` 暫停特定的 `SandboxEnvironment`。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 |

| ResumeSandboxEnvironment |
|---|
| `` rpc ResumeSandboxEnvironment(`ResumeSandboxEnvironmentRequest`) returns (`Operation`) `` 恢復特定的 `SandboxEnvironment`。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 |

| SnapshotSandboxEnvironment |
|---|
| `` rpc SnapshotSandboxEnvironment(`SnapshotSandboxEnvironmentRequest`) returns (`Operation`) `` 為特定 `SandboxEnvironment` 資源建立快照，並建立 `SandboxEnvironmentSnapshot` 資源。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 |

## ScheduleService

用於建立及管理 Agent Platform 的 Schedule 資源，以定期啟動 shceudled 執行作業來發出 API 呼叫的服務。

| CreateSchedule |
|---|
| `` rpc CreateSchedule(`CreateScheduleRequest`) returns (`Schedule`) `` 建立 Schedule。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.pipelineJobs.create` - `aiplatform.schedules.create` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| DeleteSchedule |
|---|
| `` rpc DeleteSchedule(`DeleteScheduleRequest`) returns (`Operation`) `` 刪除 Schedule。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.schedules.delete` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| GetSchedule |
|---|
| `` rpc GetSchedule(`GetScheduleRequest`) returns (`Schedule`) `` 取得 Schedule。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.schedules.get` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| ListSchedules |
|---|
| `` rpc ListSchedules(`ListSchedulesRequest`) returns (`ListSchedulesResponse`) `` 列出某個位置中的 Schedule。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.schedules.list` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| PauseSchedule |
|---|
| `` rpc PauseSchedule(`PauseScheduleRequest`) returns (`Empty`) `` 暫停 Schedule。 會將 `Schedule.state` 標記為 'PAUSED'。 如果排程已暫停，就不會建立新的執行。 已建立的執行將不會暫停或取消。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.schedules.update` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| ResumeSchedule |
|---|
| `` rpc ResumeSchedule(`ResumeScheduleRequest`) returns (`Empty`) `` 繼續已暫停的 Schedule，以開始排程新的執行作業。 會將 `Schedule.state` 標記為 'ACTIVE'。 只有已暫停的 Schedule 才能繼續。 當 Schedule 繼續後，系統會根據 Schedule 中的 time_specification，從目前時間之後的下一個執行時間開始排定新的執行。 如果 `Schedule.catch_up` 設為 true，所有錯過的執行都會先排定進行回填。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.schedules.update` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| UpdateSchedule |
|---|
| `` rpc UpdateSchedule(`UpdateScheduleRequest`) returns (`Schedule`) `` 更新啟用中或已暫停的 Schedule。 當 Schedule 更新後，系統會根據更新後 Schedule 中的 time_specification，從更新時間之後的更新後下一個執行時間開始排定新的執行。 更新時間之前所有尚未開始的執行都會被略過，而已建立的執行則不會被暫停或取消。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.schedules.update` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

## SemanticGovernancePolicyEngineService

用於管理 SemanticGovernancePolicyEngine 資源的服務。

| DeprovisionSemanticGovernancePolicyEngine |
|---|
| `` rpc DeprovisionSemanticGovernancePolicyEngine(`DeprovisionSemanticGovernancePolicyEngineRequest`) returns (`Operation`) `` 解除佈建 SemanticGovernancePolicyEngine，並拆除相關的租戶專案、GKE 叢集與 PSC 服務附件。 此作業無法復原。 傳回長時間執行的作業；請輪詢以確認完成。 回應中包含處於 DEPROVISIONING 狀態的 SemanticGovernancePolicyEngine。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 |

| GetSemanticGovernancePolicyEngine |
|---|
| `` rpc GetSemanticGovernancePolicyEngine(`GetSemanticGovernancePolicyEngineRequest`) returns (`SemanticGovernancePolicyEngine`) `` 取得 SemanticGovernancePolicyEngine。 SemanticGovernancePolicyEngine 是單例資源，會在其父項建立時建立，並在其父項刪除時刪除。 此方法會擷取 Semantic Governance Policy Engine 的目前狀態。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.semanticGovernancePolicyEngine.get` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| UpdateSemanticGovernancePolicyEngine |
|---|
| `` rpc UpdateSemanticGovernancePolicyEngine(`UpdateSemanticGovernancePolicyEngineRequest`) returns (`Operation`) `` 更新 SemanticGovernancePolicyEngine。 此方法會執行 upsert 作業。 如果 SemanticGovernancePolicyEngine 資源不存在，就會建立它。 否則，將會更新它。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.semanticGovernancePolicyEngine.update` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

## SemanticGovernancePolicyService

管理 SemanticGovernancePolicies。 SemanticGovernancePolicy 是一種資源，代表套用至某個 Agent 的使用者指定政策，並可選擇性套用至該 Agent 內的特定 Tool。

| CreateSemanticGovernancePolicy |
|---|
| `` rpc CreateSemanticGovernancePolicy(`CreateSemanticGovernancePolicyRequest`) returns (`Operation`) `` 建立 SemanticGovernancePolicy。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.semanticGovernancePolicies.create` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| DeleteSemanticGovernancePolicy |
|---|
| `` rpc DeleteSemanticGovernancePolicy(`DeleteSemanticGovernancePolicyRequest`) returns (`Operation`) `` 刪除 SemanticGovernancePolicy。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.semanticGovernancePolicies.delete` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| GetSemanticGovernancePolicy |
|---|
| `` rpc GetSemanticGovernancePolicy(`GetSemanticGovernancePolicyRequest`) returns (`SemanticGovernancePolicy`) `` 取得 SemanticGovernancePolicy。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.semanticGovernancePolicies.get` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| ListSemanticGovernancePolicies |
|---|
| `` rpc ListSemanticGovernancePolicies(`ListSemanticGovernancePoliciesRequest`) returns (`ListSemanticGovernancePoliciesResponse`) `` 列出指定位置中的 SemanticGovernancePolicy。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.semanticGovernancePolicies.list` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| UpdateSemanticGovernancePolicy |
|---|
| `` rpc UpdateSemanticGovernancePolicy(`UpdateSemanticGovernancePolicyRequest`) returns (`Operation`) `` 更新 SemanticGovernancePolicy。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.semanticGovernancePolicies.update` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

## ServingProfileService

用於管理 Agent Platform 的 ServingProfiles 的服務。

| CreateServingProfile |
|---|
| `` rpc CreateServingProfile(`CreateServingProfileRequest`) returns (`Operation`) `` 建立 ServingProfile。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 |

| DeleteServingProfile |
|---|
| `` rpc DeleteServingProfile(`DeleteServingProfileRequest`) returns (`Empty`) `` 刪除 ServingProfile。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 |

| GetServingProfile |
|---|
| `` rpc GetServingProfile(`GetServingProfileRequest`) returns (`ServingProfile`) `` 取得 ServingProfile。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 |

| ListServingProfiles |
|---|
| `` rpc ListServingProfiles(`ListServingProfilesRequest`) returns (`ListServingProfilesResponse`) `` 列出 Location 中的 ServingProfiles。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 |

| UpdateServingProfile |
|---|
| `` rpc UpdateServingProfile(`UpdateServingProfileRequest`) returns (`ServingProfile`) `` 更新 ServingProfile。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 |

## SessionService

管理 Vertex Session 相關資源的服務。

| AppendEvent |
|---|
| `` rpc AppendEvent(`AppendEventRequest`) returns (`AppendEventResponse`) `` 將事件附加至指定的工作階段。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 |

| CreateSession |
|---|
| `` rpc CreateSession(`CreateSessionRequest`) returns (`Operation`) `` 建立新的 `Session`。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 |

| DeleteSession |
|---|
| `` rpc DeleteSession(`DeleteSessionRequest`) returns (`Operation`) `` 刪除特定 `Session` 的詳細資料。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 |

| GetSession |
|---|
| `` rpc GetSession(`GetSessionRequest`) returns (`Session`) `` 取得特定 `Session` 的詳細資料。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 |

| ListEvents |
|---|
| `` rpc ListEvents(`ListEventsRequest`) returns (`ListEventsResponse`) `` 列出指定工作階段中的 `Events`。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 |

| ListSessions |
|---|
| `` rpc ListSessions(`ListSessionsRequest`) returns (`ListSessionsResponse`) `` 列出指定推理引擎中的 `Sessions`。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.sessions.list` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| UpdateSession |
|---|
| `` rpc UpdateSession(`UpdateSessionRequest`) returns (`Session`) `` 更新特定的 `Session`。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 |

## SpecialistPoolService

用於建立及管理 Customer SpecialistPools 的服務。 當客戶啟動 Data Labeling 作業時，他們可以重複使用/建立 Specialist Pools，以帶入自己的 Specialist 來標記資料。 客戶可以在 Cloud 主控台為 Specialist Pool 新增/移除 Manager，接著 Manager 會收到電子郵件通知，以在 CrowdCompute 主控台管理 Specialist 和任務。

| CreateSpecialistPool |
|---|
| `` rpc CreateSpecialistPool(`CreateSpecialistPoolRequest`) returns (`Operation`) `` 建立 SpecialistPool。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.specialistPools.create` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| DeleteSpecialistPool |
|---|
| `` rpc DeleteSpecialistPool(`DeleteSpecialistPoolRequest`) returns (`Operation`) `` 刪除 SpecialistPool 以及池中所有的 Specialist。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.specialistPools.delete` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| GetSpecialistPool |
|---|
| `` rpc GetSpecialistPool(`GetSpecialistPoolRequest`) returns (`SpecialistPool`) `` 取得 SpecialistPool。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.specialistPools.get` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| ListSpecialistPools |
|---|
| `` rpc ListSpecialistPools(`ListSpecialistPoolsRequest`) returns (`ListSpecialistPoolsResponse`) `` 列出某個 Location 中的 SpecialistPool。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.specialistPools.list` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| UpdateSpecialistPool |
|---|
| `` rpc UpdateSpecialistPool(`UpdateSpecialistPoolRequest`) returns (`Operation`) `` 更新 SpecialistPool。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.specialistPools.update` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

## TensorboardService

TensorboardService

| BatchCreateTensorboardRuns |
|---|
| `` rpc BatchCreateTensorboardRuns(`BatchCreateTensorboardRunsRequest`) returns (`BatchCreateTensorboardRunsResponse`) `` 批次建立 TensorboardRuns。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.tensorboardRuns.batchCreate` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| BatchCreateTensorboardTimeSeries |
|---|
| `` rpc BatchCreateTensorboardTimeSeries(`BatchCreateTensorboardTimeSeriesRequest`) returns (`BatchCreateTensorboardTimeSeriesResponse`) `` 批次建立屬於 TensorboardExperiment 的 TensorboardTimeSeries。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.tensorboardTimeSeries.batchCreate` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| BatchReadTensorboardTimeSeriesData |
|---|
| `` rpc BatchReadTensorboardTimeSeriesData(`BatchReadTensorboardTimeSeriesDataRequest`) returns (`BatchReadTensorboardTimeSeriesDataResponse`) `` 讀取多個 TensorboardTimeSeries 的資料。純量的資料點數量上限為 1000，張量與 Blob 參照為 100。若儲存的資料點數量少於上限，會傳回全部資料。否則，會從此時間序列隨機選取上限數量的資料點並傳回。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `tensorboard` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.tensorboardTimeSeries.batchRead` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| CreateTensorboard |
|---|
| `` rpc CreateTensorboard(`CreateTensorboardRequest`) returns (`Operation`) `` 建立 Tensorboard。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.tensorboards.create` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| CreateTensorboardExperiment |
|---|
| `` rpc CreateTensorboardExperiment(`CreateTensorboardExperimentRequest`) returns (`TensorboardExperiment`) `` 建立 TensorboardExperiment。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.tensorboardExperiments.create` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| CreateTensorboardRun |
|---|
| `` rpc CreateTensorboardRun(`CreateTensorboardRunRequest`) returns (`TensorboardRun`) `` 建立 TensorboardRun。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.tensorboardRuns.create` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| CreateTensorboardTimeSeries |
|---|
| `` rpc CreateTensorboardTimeSeries(`CreateTensorboardTimeSeriesRequest`) returns (`TensorboardTimeSeries`) `` 建立 TensorboardTimeSeries。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.tensorboardTimeSeries.create` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| DeleteTensorboard |
|---|
| `` rpc DeleteTensorboard(`DeleteTensorboardRequest`) returns (`Operation`) `` 刪除 Tensorboard。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.tensorboards.delete` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| DeleteTensorboardExperiment |
|---|
| `` rpc DeleteTensorboardExperiment(`DeleteTensorboardExperimentRequest`) returns (`Operation`) `` 刪除 TensorboardExperiment。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.tensorboardExperiments.delete` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| DeleteTensorboardRun |
|---|
| `` rpc DeleteTensorboardRun(`DeleteTensorboardRunRequest`) returns (`Operation`) `` 刪除 TensorboardRun。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.tensorboardRuns.delete` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| DeleteTensorboardTimeSeries |
|---|
| `` rpc DeleteTensorboardTimeSeries(`DeleteTensorboardTimeSeriesRequest`) returns (`Operation`) `` 刪除 TensorboardTimeSeries。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.tensorboardTimeSeries.delete` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| ExportTensorboardTimeSeriesData |
|---|
| `` rpc ExportTensorboardTimeSeriesData(`ExportTensorboardTimeSeriesDataRequest`) returns (`ExportTensorboardTimeSeriesDataResponse`) `` 匯出 TensorboardTimeSeries 的資料。 資料會以分頁回應傳回。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `tensorboardTimeSeries` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.tensorboardTimeSeries.read` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| GetTensorboard |
|---|
| `` rpc GetTensorboard(`GetTensorboardRequest`) returns (`Tensorboard`) `` 取得 Tensorboard。 授權範圍：   需要以下其中一個 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` - `https://www.googleapis.com/auth/cloud-platform.read-only` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.tensorboards.get` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| GetTensorboardExperiment |
|---|
| `` rpc GetTensorboardExperiment(`GetTensorboardExperimentRequest`) returns (`TensorboardExperiment`) `` 取得 TensorboardExperiment。 授權範圍：   需要以下其中一個 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` - `https://www.googleapis.com/auth/cloud-platform.read-only` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.tensorboardExperiments.get` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| GetTensorboardRun |
|---|
| `` rpc GetTensorboardRun(`GetTensorboardRunRequest`) returns (`TensorboardRun`) `` 取得 TensorboardRun。 授權範圍：   需要以下其中一個 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` - `https://www.googleapis.com/auth/cloud-platform.read-only` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.tensorboardRuns.get` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| GetTensorboardTimeSeries |
|---|
| `` rpc GetTensorboardTimeSeries(`GetTensorboardTimeSeriesRequest`) returns (`TensorboardTimeSeries`) `` 取得 TensorboardTimeSeries。 授權範圍：   需要以下其中一個 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` - `https://www.googleapis.com/auth/cloud-platform.read-only` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.tensorboardTimeSeries.get` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| ListTensorboardExperiments |
|---|
| `` rpc ListTensorboardExperiments(`ListTensorboardExperimentsRequest`) returns (`ListTensorboardExperimentsResponse`) `` 列出 Location 中的 TensorboardExperiments。 授權範圍：   需要以下其中一個 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` - `https://www.googleapis.com/auth/cloud-platform.read-only` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.tensorboardExperiments.list` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| ListTensorboardRuns |
|---|
| `` rpc ListTensorboardRuns(`ListTensorboardRunsRequest`) returns (`ListTensorboardRunsResponse`) `` 列出 Location 中的 TensorboardRuns。 授權範圍：   需要以下其中一個 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` - `https://www.googleapis.com/auth/cloud-platform.read-only` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.tensorboardRuns.list` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| ListTensorboardTimeSeries |
|---|
| `` rpc ListTensorboardTimeSeries(`ListTensorboardTimeSeriesRequest`) returns (`ListTensorboardTimeSeriesResponse`) `` 列出 Location 中的 TensorboardTimeSeries。 授權範圍：   需要以下其中一個 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` - `https://www.googleapis.com/auth/cloud-platform.read-only` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.tensorboardTimeSeries.list` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| ListTensorboards |
|---|
| `` rpc ListTensorboards(`ListTensorboardsRequest`) returns (`ListTensorboardsResponse`) `` 列出位置中的 Tensorboard。 授權範圍：   需要以下其中一個 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` - `https://www.googleapis.com/auth/cloud-platform.read-only` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.tensorboards.list` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| ReadTensorboardBlobData |
|---|
| `` rpc ReadTensorboardBlobData(`ReadTensorboardBlobDataRequest`) returns (`ReadTensorboardBlobDataResponse`) `` 取得 TensorboardBlobs 的位元組。如此一來，使用者不需取得 Cloud Storage 存取權限，即可讀取儲存在消費者專案 Cloud Storage 值區中的 blob 資料。 授權範圍：   需要以下其中一個 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` - `https://www.googleapis.com/auth/cloud-platform.read-only` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `timeSeries` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.tensorboardTimeSeries.read` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| ReadTensorboardSize |
|---|
| `` rpc ReadTensorboardSize(`ReadTensorboardSizeRequest`) returns (`ReadTensorboardSizeResponse`) `` 傳回指定 TensorBoard 執行個體的儲存空間大小。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 |

| ReadTensorboardTimeSeriesData |
|---|
| `` rpc ReadTensorboardTimeSeriesData(`ReadTensorboardTimeSeriesDataRequest`) returns (`ReadTensorboardTimeSeriesDataResponse`) `` 讀取 TensorboardTimeSeries 的資料。 預設情況下，如果儲存的資料點數量少於 1000，就會傳回所有資料。 否則，會從此時間序列隨機選取 1000 個資料點並傳回。 此值可透過變更 max_data_points 來變更，而 max_data_points 不能大於 10k。 授權範圍：   需要以下其中一個 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` - `https://www.googleapis.com/auth/cloud-platform.read-only` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `tensorboardTimeSeries` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.tensorboardTimeSeries.read` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| ReadTensorboardUsage |
|---|
| `` rpc ReadTensorboardUsage(`ReadTensorboardUsageRequest`) returns (`ReadTensorboardUsageResponse`) `` 傳回指定 TensorBoard 執行個體的每月活躍使用者清單。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 |

| UpdateTensorboard |
|---|
| `` rpc UpdateTensorboard(`UpdateTensorboardRequest`) returns (`Operation`) `` 更新 Tensorboard。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.tensorboards.update` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| UpdateTensorboardExperiment |
|---|
| `` rpc UpdateTensorboardExperiment(`UpdateTensorboardExperimentRequest`) returns (`TensorboardExperiment`) `` 更新 TensorboardExperiment。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.tensorboardExperiments.update` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| UpdateTensorboardRun |
|---|
| `` rpc UpdateTensorboardRun(`UpdateTensorboardRunRequest`) returns (`TensorboardRun`) `` 更新 TensorboardRun。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.tensorboardRuns.update` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| UpdateTensorboardTimeSeries |
|---|
| `` rpc UpdateTensorboardTimeSeries(`UpdateTensorboardTimeSeriesRequest`) returns (`TensorboardTimeSeries`) `` 更新 TensorboardTimeSeries。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.tensorboardTimeSeries.update` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| WriteTensorboardExperimentData |
|---|
| `` rpc WriteTensorboardExperimentData(`WriteTensorboardExperimentDataRequest`) returns (`WriteTensorboardExperimentDataResponse`) `` 寫入多個 TensorboardRun 中多個 TensorboardTimeSeries 的時間序列資料點。若有任何資料無法擷取，會傳回錯誤。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `tensorboardExperiment` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.tensorboardExperiments.write` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| WriteTensorboardRunData |
|---|
| `` rpc WriteTensorboardRunData(`WriteTensorboardRunDataRequest`) returns (`WriteTensorboardRunDataResponse`) `` 將時間序列資料點寫入 TensorboardRun 下的多個 TensorboardTimeSeries。如果有任何資料無法擷取，系統會傳回錯誤。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `tensorboardRun` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.tensorboardRuns.write` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

## VertexRagDataService

用於管理 RAG 使用者資料的服務。

| CreateRagCorpus |
|---|
| `` rpc CreateRagCorpus(`CreateRagCorpusRequest`) returns (`Operation`) `` 建立 RagCorpus。 授權範圍：   需要以下其中一個 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` - `https://www.googleapis.com/auth/aiplatform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.ragCorpora.create` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| DeleteRagCorpus |
|---|
| `` rpc DeleteRagCorpus(`DeleteRagCorpusRequest`) returns (`Operation`) `` 刪除 RagCorpus。 授權範圍：   需要以下其中一個 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` - `https://www.googleapis.com/auth/aiplatform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.ragCorpora.delete` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| DeleteRagFile |
|---|
| `` rpc DeleteRagFile(`DeleteRagFileRequest`) returns (`Operation`) `` 刪除 RagFile。 授權範圍：   需要以下其中一個 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` - `https://www.googleapis.com/auth/aiplatform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.ragFiles.delete` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| GetRagCorpus |
|---|
| `` rpc GetRagCorpus(`GetRagCorpusRequest`) returns (`RagCorpus`) `` 取得 RagCorpus。 授權範圍：   需要以下其中一個 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` - `https://www.googleapis.com/auth/aiplatform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.ragCorpora.get` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| GetRagEngineConfig |
|---|
| `` rpc GetRagEngineConfig(`GetRagEngineConfigRequest`) returns (`RagEngineConfig`) `` 取得 RagEngineConfig。 授權範圍：   需要以下其中一個 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` - `https://www.googleapis.com/auth/aiplatform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.ragEngineConfigs.get` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| GetRagFile |
|---|
| `` rpc GetRagFile(`GetRagFileRequest`) returns (`RagFile`) `` 取得 RagFile。 授權範圍：   需要以下其中一個 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` - `https://www.googleapis.com/auth/aiplatform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.ragFiles.get` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| ImportRagFiles |
|---|
| `` rpc ImportRagFiles(`ImportRagFilesRequest`) returns (`Operation`) `` 將檔案從 Google Cloud Storage 或 Google Drive 匯入 RagCorpus。 授權範圍：   需要以下其中一個 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` - `https://www.googleapis.com/auth/aiplatform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.ragFiles.import` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| ListRagCorpora |
|---|
| `` rpc ListRagCorpora(`ListRagCorporaRequest`) returns (`ListRagCorporaResponse`) `` 列出 Location 中的 RagCorpora。 授權範圍：   需要以下其中一個 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` - `https://www.googleapis.com/auth/aiplatform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.ragCorpora.list` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| ListRagFiles |
|---|
| `` rpc ListRagFiles(`ListRagFilesRequest`) returns (`ListRagFilesResponse`) `` 列出 RagCorpus 中的 RagFiles。 授權範圍：   需要以下其中一個 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` - `https://www.googleapis.com/auth/aiplatform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.ragFiles.list` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| UpdateRagCorpus |
|---|
| `` rpc UpdateRagCorpus(`UpdateRagCorpusRequest`) returns (`Operation`) `` 更新 RagCorpus。 授權範圍：   需要以下其中一個 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` - `https://www.googleapis.com/auth/aiplatform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.ragCorpora.update` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| UpdateRagEngineConfig |
|---|
| `` rpc UpdateRagEngineConfig(`UpdateRagEngineConfigRequest`) returns (`Operation`) `` 更新 RagEngineConfig。 授權範圍：   需要以下其中一個 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` - `https://www.googleapis.com/auth/aiplatform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.ragEngineConfigs.update` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

## VertexRagService

用於擷取相關上下文的服務。

| AskContexts |
|---|
| `` rpc AskContexts(`AskContextsRequest`) returns (`AskContextsResponse`) `` RAG 代理式檢索詢問 API。 授權範圍：   需要以下其中一個 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` - `https://www.googleapis.com/auth/aiplatform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.ragCorpora.list` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| AsyncRetrieveContexts |
|---|
| `` rpc AsyncRetrieveContexts(`AsyncRetrieveContextsRequest`) returns (`Operation`) `` 為查詢擷取相關上下文的非同步 API。 授權範圍：   需要以下其中一個 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` - `https://www.googleapis.com/auth/aiplatform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.ragCorpora.list` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| AugmentPrompt |
|---|
| `` rpc AugmentPrompt(`AugmentPromptRequest`) returns (`AugmentPromptResponse`) `` 根據輸入的提示詞，回傳來自 Vertex RagStore 的擴增提示詞，以引導 LLM 產生有根據的回應。 授權範圍：   需要以下其中一個 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` - `https://www.googleapis.com/auth/aiplatform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.ragCorpora.get` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| CorroborateContent |
|---|
| `` rpc CorroborateContent(`CorroborateContentRequest`) returns (`CorroborateContentResponse`) `` 根據輸入的文字，回傳評估該文字事實性的分數。同時會從文字中擷取主張並回傳，並提供支持的事實。 授權範圍：   需要以下其中一個 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` - `https://www.googleapis.com/auth/aiplatform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.ragCorpora.get` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| RetrieveContexts |
|---|
| `` rpc RetrieveContexts(`RetrieveContextsRequest`) returns (`RetrieveContextsResponse`) `` 擷取與查詢相關的上下文。 授權範圍：   需要以下其中一個 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` - `https://www.googleapis.com/auth/aiplatform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.ragCorpora.get` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

## VizierService

Agent Platform Vizier API。

Agent Platform Vizier 是一項服務，用來解決黑箱最佳化問題，例如調整機器學習超參數，以及在深度學習架構中進行搜尋。

| AddTrialMeasurement |
|---|
| `` rpc AddTrialMeasurement(`AddTrialMeasurementRequest`) returns (`Trial`) `` 為 Trial 新增目標指標的量測結果。假設此量測結果是在 Trial 完成前取得的。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `trialName` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.trials.update` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| CheckTrialEarlyStoppingState |
|---|
| `` rpc CheckTrialEarlyStoppingState(`CheckTrialEarlyStoppingStateRequest`) returns (`Operation`) `` 檢查 Trial 是否應停止。 傳回長時間執行的作業。 當作業成功時，它會包含 `CheckTrialEarlyStoppingStateResponse`。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `trialName` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.trials.get` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| CompleteTrial |
|---|
| `` rpc CompleteTrial(`CompleteTrialRequest`) returns (`Trial`) `` 將 Trial 標示為完成。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.trials.update` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| CreateStudy |
|---|
| `` rpc CreateStudy(`CreateStudyRequest`) returns (`Study`) `` 建立 Study。建立 Study 後將產生資源名稱。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.studies.create` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| CreateTrial |
|---|
| `` rpc CreateTrial(`CreateTrialRequest`) returns (`Trial`) `` 將使用者提供的 Trial 新增至 Study。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.trials.create` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| DeleteStudy |
|---|
| `` rpc DeleteStudy(`DeleteStudyRequest`) returns (`Empty`) `` 刪除 Study。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.studies.delete` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| DeleteTrial |
|---|
| `` rpc DeleteTrial(`DeleteTrialRequest`) returns (`Empty`) `` 刪除 Trial。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.trials.delete` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| GetStudy |
|---|
| `` rpc GetStudy(`GetStudyRequest`) returns (`Study`) `` 依名稱取得 Study。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.studies.get` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| GetTrial |
|---|
| `` rpc GetTrial(`GetTrialRequest`) returns (`Trial`) `` 取得 Trial。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.trials.get` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| ListOptimalTrials |
|---|
| `` rpc ListOptimalTrials(`ListOptimalTrialsRequest`) returns (`ListOptimalTrialsResponse`) `` 列出多目標 Study 的 Pareto 最佳 Trial，或單目標 Study 的最佳 Trial。Pareto 最佳的定義可參閱 wiki 頁面。 <https://en.wikipedia.org/wiki/Pareto_efficiency> 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.trials.list` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| ListStudies |
|---|
| `` rpc ListStudies(`ListStudiesRequest`) returns (`ListStudiesResponse`) `` 列出與相關專案關聯的區域中的所有研究。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.studies.list` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| ListTrials |
|---|
| `` rpc ListTrials(`ListTrialsRequest`) returns (`ListTrialsResponse`) `` 列出與 Study 相關聯的 Trial。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.trials.list` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| LookupStudy |
|---|
| `` rpc LookupStudy(`LookupStudyRequest`) returns (`Study`) `` 使用使用者定義的 display_name 欄位（而非完整資源名稱）查詢 Study。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.studies.list` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| StopTrial |
|---|
| `` rpc StopTrial(`StopTrialRequest`) returns (`Trial`) `` 停止 Trial。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.trials.update` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| SuggestTrials |
|---|
| `` rpc SuggestTrials(`SuggestTrialsRequest`) returns (`Operation`) `` 將一個或多個 Trial 新增至 Study，參數值由 Agent Platform Vizier 建議。 傳回與產生 Trial 建議相關的長時間執行作業。 當此長時間執行的作業成功時，它會包含 `SuggestTrialsResponse`。 授權範圍：   需要以下 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication.md.txt#authorization-gcp)。 IAM 權限：   需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：- `aiplatform.trials.create` 如需更多資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

## AcceleratorType

代表一種硬體加速器類型。

| Enums ||
|---|---|
| `ACCELERATOR_TYPE_UNSPECIFIED` | 未指定的加速器類型，代表沒有加速器。 |
| `NVIDIA_TESLA_K80` | 已淘汰：Nvidia Tesla K80 GPU 已終止支援，請參閱 <https://cloud.google.com/compute/docs/eol/k80-eol>。 > [!WARNING] > 此項目已淘汰！ |
| `NVIDIA_TESLA_P100` | Nvidia Tesla P100 GPU。 |
| `NVIDIA_TESLA_V100` | Nvidia Tesla V100 GPU。 |
| `NVIDIA_TESLA_P4` | Nvidia Tesla P4 GPU。 |
| `NVIDIA_TESLA_T4` | Nvidia Tesla T4 GPU。 |
| `NVIDIA_TESLA_A100` | Nvidia Tesla A100 GPU。 |
| `NVIDIA_A100_80GB` | Nvidia A100 80GB GPU。 |
| `NVIDIA_L4` | Nvidia L4 GPU。 |
| `NVIDIA_H100_80GB` | Nvidia H100 80Gb GPU。 |
| `NVIDIA_H100_MEGA_80GB` | Nvidia H100 Mega 80Gb GPU。 |
| `NVIDIA_H200_141GB` | Nvidia H200 141Gb GPU。 |
| `NVIDIA_B200` | Nvidia B200 GPU。 |
| `NVIDIA_GB200` | Nvidia GB200 GPU。 |
| `NVIDIA_RTX_PRO_6000` | Nvidia RTX Pro 6000 GPU。 |
| `TPU_V2` | TPU v2。 |
| `TPU_V3` | TPU v3。 |
| `TPU_V4_POD` | TPU v4。 |
| `TPU_V5_LITEPOD` | TPU v5。 |

## AddContextArtifactsAndExecutionsRequest

`MetadataService.AddContextArtifactsAndExecutions` 的請求訊息。

| Fields ||
|---|---|
| `context` | `string` 必填。Artifacts 與 Executions 所屬的 Context 資源名稱。格式：`projects/{project}/locations/{location}/metadataStores/{metadatastore}/contexts/{context}` |
| `artifacts[]` | `string` 要歸屬於 Context 的 Artifacts 資源名稱。 格式：`projects/{project}/locations/{location}/metadataStores/{metadatastore}/artifacts/{artifact}` |
| `executions[]` | `string` 要與 Context 關聯的 Executions 資源名稱。 格式：`projects/{project}/locations/{location}/metadataStores/{metadatastore}/executions/{execution}` |

## AddContextArtifactsAndExecutionsResponse

此類型沒有欄位。
`MetadataService.AddContextArtifactsAndExecutions` 的回應訊息。

## AddContextChildrenRequest

`MetadataService.AddContextChildren` 的請求訊息。

| Fields ||
|---|---|
| `context` | `string` 必填。 父項 Context 的資源名稱。 格式：`projects/{project}/locations/{location}/metadataStores/{metadatastore}/contexts/{context}` |
| `child_contexts[]` | `string` 子系 Contexts 的資源名稱。 |

## AddContextChildrenResponse

此類型沒有欄位。
`MetadataService.AddContextChildren` 的回應訊息。

## AddExecutionEventsRequest

`MetadataService.AddExecutionEvents` 的請求訊息。

| Fields ||
|---|---|
| `execution` | `string` 必填。 Events 用來連接 Artifacts 之 Execution 的資源名稱。 格式：`projects/{project}/locations/{location}/metadataStores/{metadatastore}/executions/{execution}` |
| `events[]` | `Event` 要建立並加入的 Events。 |

## AddExecutionEventsResponse

此類型沒有欄位。
`MetadataService.AddExecutionEvents` 的回應訊息。

## AddTrialMeasurementRequest

`VizierService.AddTrialMeasurement` 的請求訊息。

| Fields ||
|---|---|
| `trial_name` | `string` 必填。要新增量測結果的 Trial 名稱。格式： `projects/{project}/locations/{location}/studies/{study}/trials/{trial}` |
| `measurement` | `Measurement` 必填。要新增至 Trial 的量測結果。 |

## AgentResponseCustomization

在評估 `SemanticGovernancePolicy` 時自訂向終端使用者顯示的 Agent 回應（例如拒絕時顯示的自訂訊息）。

| Fields ||
|---|---|
| `denial_message` | `string` 選填。政策檢查結果為拒絕時，向終端使用者顯示的自訂訊息。可用此訊息向使用者說明理由。最多 1000 個字元。 |

## AggregationOutput

整個資料集與所有指標的彙總結果。

| Fields ||
|---|---|
| `dataset` | `EvaluationDataset` 用於評估 \& 彙總的資料集。 |
| `aggregation_results[]` | `AggregationResult` 每個指標一個 AggregationResult。 |

## AggregationResult

單一指標的彙總結果。

| Fields ||
|---|---|
| Union field `aggregation_result`。彙總結果。 `aggregation_result` 只能是下列其中之一： ||
| `pointwise_metric_result` | `PointwiseMetricResult` 逐點指標的結果。 |
| `pairwise_metric_result` | `PairwiseMetricResult` pairwise 指標的結果。 |
| `exact_match_metric_value` | `ExactMatchMetricValue` exact match 指標的結果。 |
| `bleu_metric_value` | `BleuMetricValue` bleu 指標的結果。 |
| `rouge_metric_value` | `RougeMetricValue` rouge 指標的結果。 |

## Annotation

用於將特定 AnnotationSpec 指派給 DataItem 的特定區域或 DataItem 的全部部分。

| Fields ||
|---|---|
| `name` | `string` 僅供輸出。 Annotation 的資源名稱。 |
| `payload_schema_uri` | `string` 必填。 Google Cloud Storage URI 指向描述 `payload` 的 YAML 檔案。 結構定義為 [OpenAPI 3.0.2 Schema Object](https://github.com/OAI/OpenAPI-Specification/blob/main/versions/3.0.2.md#schemaObject)。此處可使用的結構定義檔案位於 gs://google-cloud-aiplatform/schema/dataset/annotation/，請注意所選結構定義必須與父 Dataset 的 `metadata` 一致。 |
| `payload` | `Value` 必填。 payload 的結構定義可在 `payload_schema` 中找到。 |
| `create_time` | `Timestamp` 僅供輸出。 此 Annotation 建立時的時間戳記。 |
| `update_time` | `Timestamp` 僅供輸出。 此 Annotation 上次更新時的時間戳記。 |
| `etag` | `string` 選填。用於執行一致的讀取-修改-寫入更新。若未設定，會發生盲目「覆寫」更新。 |
| `annotation_source` | `UserActionReference` 僅供輸出。 Annotation 的來源。 |
| `labels` | `map<string, string>` 選填。 帶有使用者定義中繼資料、用來組織您 Annotations 的標籤。 標籤鍵與值不得超過 64 個字元（Unicode 碼點），且只能包含小寫字母、數字、底線與連字號。 允許使用國際字元。 一個 Annotation 最多只能關聯 64 個使用者標籤（系統標籤除外）。 如需更多資訊與標籤範例，請參閱 <https://goo.gl/xmQnxf>。 系統保留的標籤鍵以 "aiplatform.googleapis.com/" 為前綴，且不可變更。 每個 Annotation 都有下列系統標籤：- "aiplatform.googleapis.com/annotation_set_name"：選填，此 Annotation 所屬的 UI 註解集名稱。 若未設定，則 Annotation 不會顯示在 UI 中。- "aiplatform.googleapis.com/payload_schema"：僅供輸出，其值為 `payload_schema's` 的標題。 |

## AnnotationSpec

用於識別 DataItems 可據以標註的概念。

| Fields ||
|---|---|
| `name` | `string` 僅供輸出。AnnotationSpec 的資源名稱。 |
| `display_name` | `string` 必填。使用者定義的 AnnotationSpec 名稱。名稱最長可為 128 個字元，可由任何 UTF-8 字元組成。 |
| `create_time` | `Timestamp` 僅供輸出。 此 AnnotationSpec 建立時的時間戳記。 |
| `update_time` | `Timestamp` 僅供輸出。 AnnotationSpec 上次更新時的時間戳記。 |
| `etag` | `string` 選填。用於執行一致的讀取-修改-寫入更新。若未設定，會發生盲目「覆寫」更新。 |

## ApiAuth

通用的可重複使用 API 驗證設定。已淘汰。請改用 AuthConfig（google/cloud/aiplatform/master/auth.proto）。

| Fields ||
|---|---|
| Union field `auth_config`。驗證設定。 `auth_config` 只能是下列其中之一： ||
| `api_key_config` | `ApiKeyConfig` API 密鑰。 |

## ApiKeyConfig

API 密鑰。

| Fields ||
|---|---|
| `api_key_secret_version` | `string` 必填。存放 API 金鑰的 SecretManager 密鑰版本資源名稱。例如 projects/{project}/secrets/{secret}/versions/{version} |
| `api_key_string` | `string` API 金鑰字串。 必須設定此項或 `api_key_secret_version`。 |

## AppendEventRequest

`SessionService.AppendEvent` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。 要附加事件之工作階段的資源名稱。 格式：`projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}/sessions/{session}` |
| `event` | `SessionEvent` 必填。 要附加至工作階段的事件。 |

## AppendEventResponse

此類型沒有欄位。
`SessionService.AppendEvent` 的回應訊息。

## Artifact

一般構件的執行個體。

| Fields ||
|---|---|
| `name` | `string` 僅供輸出。Artifact 的資源名稱。 |
| `display_name` | `string` 使用者提供的 Artifact 顯示名稱。長度最多可為 128 個 Unicode 字元。 |
| `uri` | `string` 成品檔案的統一資源識別碼。若無實際成品檔案，此欄位可能為空。 |
| `etag` | `string` 用於執行一致讀取-修改-寫入更新的 eTag。若未設定，會進行盲目「覆寫」更新。 |
| `labels` | `map<string, string>` 用於組織 Artifact 的使用者定義中繼資料標籤。 標籤鍵與值不得超過 64 個字元（Unicode 碼點），且只能包含小寫字母、數字、底線與連字號。 允許使用國際字元。 一個 Artifact 最多只能關聯 64 個使用者標籤（系統標籤除外）。 |
| `create_time` | `Timestamp` 僅供輸出。 此 Artifact 建立時的時間戳記。 |
| `update_time` | `Timestamp` 僅供輸出。 此 Artifact 上次更新時的時間戳記。 |
| `state` | `State` 此 Artifact 的狀態。這是 Artifact 的屬性，不代表或記錄任何進行中的程序。此屬性由用戶端（例如 Agent Platform Pipelines）管理，系統不會規定或檢查狀態轉換的有效性。 |
| `schema_title` | `string` 描述中繼資料的結構描述標題。結構描述標題與版本應已在先前的 Create Schema 呼叫中註冊。兩者會一併做為唯一識別碼，用於識別本機中繼資料存放區中的結構描述。 |
| `schema_version` | `string` 要使用的 schema_name 中結構描述版本。結構描述標題與版本應已在先前的 Create Schema 呼叫中註冊。兩者會一併做為唯一識別碼，用於識別本機中繼資料存放區中的結構描述。 |
| `metadata` | `Struct` Artifact 的屬性。頂層中繼資料索引鍵的前後空格將會被修剪。此欄位的容量不得超過 200KB。 |
| `description` | `string` Artifact 的描述 |

## State

描述 Artifact 的狀態。

| Enums ||
|---|---|
| `STATE_UNSPECIFIED` | Artifact 的未指定狀態。 |
| `PENDING` | 供 Agent Platform Pipelines 等系統使用的狀態，表示此 Artifact 所代表的底層資料項目正在建立中。 |
| `LIVE` | 表示 Artifact 應存在，除非系統外部的某些因素將其刪除的狀態。 |

## AskContextsRequest

RAG 代理式擷取詢問 API。`VertexRagService.AskContexts` 的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。要從中擷取 RagContexts 的位置的資源名稱。使用者必須具備在專案中進行呼叫的權限。格式：`projects/{project}/locations/{location}`。 |
| `query` | `RagQuery` 必填。單一 RAG 檢索查詢。 |
| `tools[]` | `Tool` 選填。 AskContexts 要使用的工具。 |

## AskContextsResponse

`VertexRagService.AskContexts` 的回應訊息。

| Fields ||
|---|---|
| `response` | `string` 檢索回應。 |
| `contexts` | `RagContexts` 查詢的上下文。 |

## AssignNotebookRuntimeOperationMetadata

`NotebookService.AssignNotebookRuntime` 的中繼資料資訊。

| Fields ||
|---|---|
| `generic_metadata` | `GenericOperationMetadata` 作業的一般資訊。 |
| `progress_message` | `string` 人類可讀的訊息，顯示 NotebookRuntime 的中間進度詳細資訊。 |

## AssignNotebookRuntimeRequest

`NotebookService.AssignNotebookRuntime` 的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。要取得 NotebookRuntime 指派的 Location 資源名稱。格式：`projects/{project}/locations/{location}` |
| `notebook_runtime_template` | `string` 必填。NotebookRuntimeTemplate 的資源名稱，NotebookRuntime 會據此指派（重複使用或建立新的）。 |
| `notebook_runtime` | `NotebookRuntime` 必填。提供用於 NotebookRuntime 指派的執行階段專屬資訊（例如執行階段擁有者、Notebook ID）。 |
| `notebook_runtime_id` | `string` 選填。使用者指定的筆記本執行階段 ID。 |

## AsyncQueryReasoningEngineOperationMetadata

`ReasoningEngineExecutionService.AsyncQueryReasoningEngine` 的作業中繼資料訊息。

| Fields ||
|---|---|
| `generic_metadata` | `GenericOperationMetadata` 作業中繼資料的共通部分。 |

## AsyncQueryReasoningEngineRequest

`ReasoningEngineExecutionService.AsyncQueryReasoningEngine` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。 要使用的 ReasoningEngine 資源名稱。 格式：`projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}` |
| `input_gcs_uri` | `string` 選填。 非同步查詢的輸入 Cloud Storage URI。 如果您不是自備容器（BYOC），檔案內容應為 JSON 物件，其 `input` 欄位需符合 `QueryReasoningEngineRequest` 的 `input` 欄位（例如 `{ "input": { "user_id": "hello", "message":"$QUERY"} }`）。 就 BYOC 而言，檔案內容取決於該 agent 應用程式。 |
| `output_gcs_uri` | `string` 選填。非同步查詢的輸出 Cloud Storage URI。其中包含查詢的最終回應。 |

## AsyncQueryReasoningEngineResponse

`ReasoningEngineExecutionService.AsyncQueryReasoningEngine` 的回應訊息。

| Fields ||
|---|---|
| `output_gcs_uri` | `string` 非同步查詢的輸出 Cloud Storage URI。 |

## AsyncRetrieveContextsOperationMetadata

AsyncRetrieveContextsOperation 的中繼資料。

| Fields ||
|---|---|
| `generic_metadata` | `GenericOperationMetadata` 作業的一般資訊。 |

## AsyncRetrieveContextsRequest

`VertexRagService.AsyncRetrieveContexts` 的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。要從中擷取 RagContexts 的位置的資源名稱。使用者必須具備在專案中進行呼叫的權限。格式：`projects/{project}/locations/{location}`。 |
| `query` | `RagQuery` 必填。單一 RAG 檢索查詢。 |
| `tools[]` | `Tool` 選填。 AskContexts 要使用的工具。 |

## AsyncRetrieveContextsResponse

`VertexRagService.AsyncRetrieveContexts` 的回應訊息。

| Fields ||
|---|---|
| `contexts` | `RagContexts` 查詢的上下文。 |

## Attribution

解釋特定預測輸出的歸因。

| Fields ||
|---|---|
| `baseline_output_value` | `double` 僅供輸出。 模型的預測輸出，前提是輸入執行個體由 `ExplanationMetadata.inputs` 中定義之所有特徵的基準值建構而成。 輸出的欄位名稱由 `ExplanationMetadata.outputs` 中的鍵決定。 若模型的預測輸出有多個維度（rank \> 1），此值是由 `output_index` 所定位之輸出中的值。 若有多個基準值，會對其輸出值取平均值。 |
| `instance_output_value` | `double` 僅供輸出。 對應 \[解釋執行個體\]\[ExplainRequest.instances\] 的模型預測輸出。 輸出的欄位名稱由 `ExplanationMetadata.outputs` 中的鍵決定。 若模型的預測輸出有多個維度，此值是由 `output_index` 所定位之輸出中的值。 |
| `feature_attributions` | `Value` 僅供輸出。 每個已解釋特徵的歸因。 特徵會根據 `explanation metadata for inputs` 從 `prediction instances` 擷取。 此值為 struct，其鍵為特徵的名稱。 這些值表示 `instance` 中的特徵對預測結果的貢獻程度。 此值的格式取決於特徵的輸入格式： - 若特徵為純量值，歸因值為 `floating number`。 - 若特徵為純量值陣列，歸因值為 `array`。 - 若特徵為 struct，歸因值為 `struct`。 歸因值 struct 中的鍵與特徵 struct 中的鍵相同。 歸因 struct 中值的格式取決於特徵 struct 中值的格式。 由 `Endpoint.deployed_models` 物件的 `ExplanationSpec` 欄位所指向的 `ExplanationMetadata.feature_attributions_schema_uri` 欄位，會指向描述特徵及其歸因值的結構定義檔（若已填入）。 |
| `output_index[]` | `int32` 僅供輸出。 用來定位已解釋預測輸出的索引。 若預測輸出為純量值，則不會填入 output_index。 若預測輸出有多個維度，output_index 清單的長度會與輸出的維度數相同。 output_index 中的第 i 個元素是輸出向量第 i 個維度的元素索引。 索引從 0 開始。 |
| `output_display_name` | `string` 僅供輸出。 由 `output_index` 所識別之輸出的顯示名稱。 例如，多分類模型所預測的類別名稱。 唯有當模型將顯示名稱作為獨立欄位與已解釋輸出一起預測時，才會填入此欄位。 預測的顯示名稱必須與已解釋輸出具有相同形狀，且可使用 output_index 定位。 |
| `approximation_error` | `double` 僅供輸出。 由解釋方法中使用之近似所造成的 `feature_attributions` 誤差。 值越低表示歸因越精確。 - 對於 Sampled Shapley `attribution`，增加 `path_count` 可能降低誤差。 - 對於 Integrated Gradients `attribution`，增加 `step_count` 可能降低誤差。 - 對於 `XRAI attribution`，增加 `step_count` 可能降低誤差。 如需更多資訊，請參閱[此簡介](https://docs.cloud.google.com/vertex-ai/docs/explainable-ai/overview.md.txt)。 |
| `output_name` | `string` 僅供輸出。 解釋輸出的名稱。 指定為 `ExplanationMetadata.outputs` 中的鍵。 |

## AudioResponseFormat

音訊專用輸出格式的設定。

| Fields ||
|---|---|
| `delivery` | `DeliveryMode` 選填。產生內容的傳遞模式。 |
| `mime_type` | `MimeType` 選填。音訊輸出的 MIME 類型。 |
| `sample_rate` | `int32` 選填。產生音訊的取樣率，單位為赫茲。 |
| `bit_rate` | `int32` 選填。位元速率，單位為每秒位元（bps）。僅適用於壓縮格式（MP3、Opus）。 |

## MimeType

支援的音訊輸出 MIME 類型。

| Enums ||
|---|---|
| `MIME_TYPE_UNSPECIFIED` | 預設值。此值未使用。 |
| `AUDIO_MP3` | MP3 音訊格式。 |
| `AUDIO_OGG_OPUS` | OGG Opus 音訊格式。 |
| `AUDIO_L16` | 原始 PCM (L16) 音訊格式。 |
| `AUDIO_WAV` | WAV 音訊格式。 |
| `AUDIO_ALAW` | A-law 音訊格式。 |
| `AUDIO_MULAW` | Mu-law 音訊格式。 |

## AugmentPromptRequest

AugmentPrompt 的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。 要擴增提示詞的 Location 資源名稱。使用者必須具備在專案中進行呼叫的權限。格式：`projects/{project}/locations/{location}`。 |
| `contents[]` | `Content` 選填。 要擴增的輸入內容，目前僅支援文字格式。 |
| `model` | `Model` 選填。 後端已部署模型的中繼資料。 |
| Union field `data_source`。擷取上下文的資料來源。 `data_source` 只能是下列其中之一： ||
| `vertex_rag_store` | `VertexRagStore` 選填。 從 Vertex RagStore 擷取上下文。 |

## Model

後端已部署模型的中繼資料。

| Fields ||
|---|---|
| `model` | `string` 選填。 使用者將傳送擴增提示詞以產生內容的模型。 |
| `model_version` | `string` 選填。 後端已部署模型的模型版本。 |

## AugmentPromptResponse

AugmentPrompt 的回應訊息。

| Fields ||
|---|---|
| `augmented_prompt[]` | `Content` 擴增後的提示詞，目前僅支援文字格式。 |
| `facts[]` | `Fact` 從 RAG 資料來源擷取的事實。 |

## AuthorizeSandboxEnvironmentAccessRequest

`SandboxEnvironmentExecutionService.AuthorizeSandboxEnvironmentAccess` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。 要授權存取之沙箱環境的資源名稱。 格式：`projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}/sandboxEnvironments/{sandbox_environment}` |

## AuthorizeSandboxEnvironmentAccessResponse

此類型沒有欄位。
`SandboxEnvironmentExecutionService.AuthorizeSandboxEnvironmentAccess` 的回應訊息。 刻意留空：成功的回應即為授權結果。

## AutomaticResources

對在很大程度上由 Agent Platform 決定、僅需少量額外設定的資源所做的描述。支援這些資源的每個 Model 都會記錄其專屬準則。

| Fields ||
|---|---|
| `min_replica_count` | `int32` 不可變更。一定會部署的副本最小數量。如果流量增加，系統可能會動態部署更多副本，最多可達 `max_replica_count`；流量減少時，其中一些額外副本可能會被釋放。如果請求的值過大，部署會發生錯誤。 |
| `max_replica_count` | `int32` 不可變更。當流量增加時，可能部署的副本最大數量。如果請求的值過大，部署會發生錯誤；但如果部署成功，則保證能夠擴充至該數量的副本（服務中斷的情況除外）。如果流量增加到超過副本數量上限可處理的程度，部分流量將會被捨棄。如果未提供此值，系統會假設在流量龐大時沒有擴充上限，但 Agent Platform 可能無法擴充至超過特定副本數量。 |

## AutoraterConfig

autorater 的設定。 這適用於 EvaluateInstances 與 EvaluateDataset。

| Fields ||
|---|---|
| `autorater_model` | `string` 選填。 要使用的發布者模型或微調 autorater 端點完整名稱。發布者模型格式：`projects/{project}/locations/{location}/publishers/*/models/*` 微調模型端點格式：`projects/{project}/locations/{location}/endpoints/{endpoint}` |
| `generation_config` | `GenerationConfig` 選填。 模型產生與輸出的設定選項。 |
| `sampling_count` | `int32` 選填。 資料集中每個執行個體的樣本數。如果未指定，預設值為 4。最小值為 1，最大值為 32。 |
| `flip_enabled` | `bool` 選填。 預設值為 true。是否對調候選回應與基準回應。僅適用於成對指標。如果啟用，請一併提供 PairwiseMetricSpec.candidate_response_field_name 和 PairwiseMetricSpec.baseline_response_field_name。渲染 PairwiseMetricSpec.metric_prompt_template 時，候選與基準欄位會在半數樣本中對調，以減少偏差。 |

## AutoscalingMetricSpec

定義目標資源使用率（CPU 使用率、加速器的工作週期等）的指標規格，用於計算所需的副本數量。

| Fields ||
|---|---|
| `metric_name` | `string` 必填。資源指標名稱。支援的指標：- 線上預測：- `aiplatform.googleapis.com/prediction/online/accelerator/duty_cycle` - `aiplatform.googleapis.com/prediction/online/cpu/utilization` - `aiplatform.googleapis.com/prediction/online/request_count` - `pubsub.googleapis.com/subscription/num_undelivered_messages` - `prometheus.googleapis.com/vertex_dcgm_fi_dev_gpu_util` - `prometheus.googleapis.com/vertex_vllm_gpu_cache_usage_perc` - `prometheus.googleapis.com/vertex_vllm_num_requests_waiting` |
| `target` | `int32` 指定指標的目標資源使用率百分比（1% - 100%）；當實際用量與目標值的偏差達到特定百分比時，機器副本數量會改變。如果未提供，預設值為 60（代表 60%）。 |

## AvatarConfig

虛擬人偶的設定。

| Fields ||
|---|---|
| `audio_bitrate_bps` | `int32` 選填。 壓縮音訊的位元率。 |
| `video_bitrate_bps` | `int32` 選填。 壓縮影片輸出的位元率。 |
| Union field `avatar_persona`。Avatar 角色設定。 `avatar_persona` 只能是下列其中之一： ||
| `avatar_name` | `string` 選填。 預先建構的虛擬人物 ID。 |
| `customized_avatar` | `CustomizedAvatar` 選填。 以參考圖片自訂虛擬人物外觀 |

## CustomizedAvatar

自訂的虛擬人偶設定。

| Fields ||
|---|---|
| `image_mime_type` | `string` 選填。 參考圖片的 MIME 類型，例如「image/jpeg」。 |
| `image_data` | `bytes` 選填。 參考圖片的資料，最多 5 MB。 圖片可為直向或橫向，且必須至少為 704x1280（直向）或 1280x704（橫向）。 方向由圖片本身決定：唯有當圖片的寬度嚴格大於高度時，才會將其視為橫向，因此正方形圖片會視為直向，且必須符合直向的最小尺寸。 過小的圖片會在設定時以 INVALID_ARGUMENT 拒絕。 |

## AvroSource

Avro 輸入內容的儲存詳細資訊。

| Fields ||
|---|---|
| `gcs_source` | `GcsSource` 必填。Google Cloud Storage 位置。 |

## BatchCancelPipelineJobsOperationMetadata

`PipelineService.BatchCancelPipelineJobs` 的執行階段作業資訊。

| Fields ||
|---|---|
| `generic_metadata` | `GenericOperationMetadata` 作業中繼資料的共通部分。 |

## BatchCancelPipelineJobsRequest

`PipelineService.BatchCancelPipelineJobs` 的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。PipelineJob 父項資源的名稱。格式：`projects/{project}/locations/{location}` |
| `names[]` | `string` 必填。要取消的 PipelineJob 名稱。一次批次最多可取消 32 個 PipelineJob。格式：`projects/{project}/locations/{location}/pipelineJobs/{pipelineJob}` |

## BatchCancelPipelineJobsResponse

`PipelineService.BatchCancelPipelineJobs` 的回應訊息。

| Fields ||
|---|---|
| `pipeline_jobs[]` | `PipelineJob` 已取消的 PipelineJob。 |

## BatchCreateFeaturesOperationMetadata

執行批次建立 Features 的作業詳細資訊。

| Fields ||
|---|---|
| `generic_metadata` | `GenericOperationMetadata` Feature 的作業中繼資料。 |

## BatchCreateFeaturesRequest

`FeaturestoreService.BatchCreateFeatures` 的請求訊息。 `FeatureRegistryService.BatchCreateFeatures` 的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。 要在其下建立這批特徵的 EntityType/FeatureGroup 資源名稱。 格式：`projects/{project}/locations/{location}/featurestores/{featurestore}/entityTypes/{entity_type}` `projects/{project}/locations/{location}/featureGroups/{feature_group}` |
| `requests[]` | `CreateFeatureRequest` 必填。指定要建立的特徵的請求訊息。所有特徵都必須建立在同一個父層 EntityType／FeatureGroup 之下。每個子請求訊息中的 `parent` 欄位可以省略。如果子請求中設定了 `parent`，則其值必須與此請求訊息中的 `parent` 值相符。 |

## BatchCreateFeaturesResponse

`FeaturestoreService.BatchCreateFeatures` 的回應訊息。

| Fields ||
|---|---|
| `features[]` | `Feature` 已建立的 Feature。 |

## BatchCreateTensorboardRunsRequest

`TensorboardService.BatchCreateTensorboardRuns` 的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。要建立 TensorboardRuns 的 TensorboardExperiment 資源名稱。格式：`projects/{project}/locations/{location}/tensorboards/{tensorboard}/experiments/{experiment}` CreateTensorboardRunRequest 訊息中的 parent 欄位必須與此欄位相符。 |
| `requests[]` | `CreateTensorboardRunRequest` 必填。指定要建立的 TensorboardRuns 的請求訊息。一個批次最多可建立 1000 個 TensorboardRuns。 |

## BatchCreateTensorboardRunsResponse

`TensorboardService.BatchCreateTensorboardRuns` 的回應訊息。

| Fields ||
|---|---|
| `tensorboard_runs[]` | `TensorboardRun` 已建立的 TensorboardRuns。 |

## BatchCreateTensorboardTimeSeriesRequest

`TensorboardService.BatchCreateTensorboardTimeSeries` 的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。要在其中建立 TensorboardTimeSeries 的 TensorboardExperiment 資源名稱。格式：`projects/{project}/locations/{location}/tensorboards/{tensorboard}/experiments/{experiment}` CreateTensorboardTimeSeriesRequest 訊息中 parent 欄位參照的 TensorboardRuns 必須是此 TensorboardExperiment 的子資源。 |
| `requests[]` | `CreateTensorboardTimeSeriesRequest` 必填。指定要建立的 TensorboardTimeSeries 的請求訊息。一個批次最多可建立 1000 個 TensorboardTimeSeries。 |

## BatchCreateTensorboardTimeSeriesResponse

`TensorboardService.BatchCreateTensorboardTimeSeries` 的回應訊息。

| Fields ||
|---|---|
| `tensorboard_time_series[]` | `TensorboardTimeSeries` 已建立的 TensorboardTimeSeries。 |

## BatchDedicatedResources

執行批次作業所用資源的說明，專屬於 Model，且需要手動設定。

| Fields ||
|---|---|
| `machine_spec` | `MachineSpec` 必填。不可變更。單一機器的規格。 |
| `starting_replica_count` | `int32` 不可變更。 批次作業開始時使用的機器複本數。 若未設定，Agent Platform 會決定起始數量，且不會大於 `max_replica_count` |
| `max_replica_count` | `int32` 不可變更。批次作業可擴充至的機器副本數量上限。預設值為 10。 |

## BatchDeletePipelineJobsRequest

`PipelineService.BatchDeletePipelineJobs` 的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。PipelineJob 父項資源的名稱。格式：`projects/{project}/locations/{location}` |
| `names[]` | `string` 必填。要刪除的 PipelineJob 名稱。一次批次最多可刪除 32 個 PipelineJob。格式：`projects/{project}/locations/{location}/pipelineJobs/{pipelineJob}` |

## BatchDeletePipelineJobsResponse

`PipelineService.BatchDeletePipelineJobs` 的回應訊息。

| Fields ||
|---|---|
| `pipeline_jobs[]` | `PipelineJob` 已刪除的 PipelineJob。 |

## BatchImportEvaluatedAnnotationsRequest

`ModelService.BatchImportEvaluatedAnnotations` 的請求訊息

| Fields ||
|---|---|
| `parent` | `string` 必填。父系 ModelEvaluationSlice 資源的名稱。格式：`projects/{project}/locations/{location}/models/{model}/evaluations/{evaluation}/slices/{slice}` |
| `evaluated_annotations[]` | `EvaluatedAnnotation` 必填。要匯入的 EvaluatedAnnotation 資源。 |

## BatchImportEvaluatedAnnotationsResponse

`ModelService.BatchImportEvaluatedAnnotations` 的回應訊息

| Fields ||
|---|---|
| `imported_evaluated_annotations_count` | `int32` 僅供輸出。已匯入的 EvaluatedAnnotations 數量。 |

## BatchImportModelEvaluationSlicesRequest

`ModelService.BatchImportModelEvaluationSlices` 的請求訊息

| Fields ||
|---|---|
| `parent` | `string` 必填。 父項 ModelEvaluation 資源的名稱。 格式：`projects/{project}/locations/{location}/models/{model}/evaluations/{evaluation}` |
| `model_evaluation_slices[]` | `ModelEvaluationSlice` 必填。 要匯入的模型評估切片資源。 |

## BatchImportModelEvaluationSlicesResponse

`ModelService.BatchImportModelEvaluationSlices` 的回應訊息

| Fields ||
|---|---|
| `imported_model_evaluation_slices[]` | `string` 僅供輸出。 已匯入的 `ModelEvaluationSlice.name` 清單。 |

## BatchMigrateResourcesOperationMetadata

`MigrationService.BatchMigrateResources` 的執行階段作業資訊。

| Fields ||
|---|---|
| `generic_metadata` | `GenericOperationMetadata` 作業中繼資料的共通部分。 |
| `partial_results[]` | `PartialResult` 反映最新遷移作業進度的部分結果。 |

## PartialResult

代表單一 `MigrateResourceRequest` 的批次移轉作業中的部分結果。

| Fields ||
|---|---|
| `request` | `MigrateResourceRequest` 其與 `BatchMigrateResourcesRequest.migrate_resource_requests` 中的值相同。 |
| Union field `result`。如果資源正在遷移，就不會設定任何結果。 如果資源的遷移已完成，就會填入錯誤或其中一個已遷移的資源名稱。 `result` 只能是下列其中之一： ||
| `error` | `Status` 移轉請求失敗時的錯誤結果。 |
| `model` | `string` 已遷移的模型資源名稱。 |
| `dataset` | `string` 已遷移的資料集資源名稱。 |

## BatchMigrateResourcesRequest

`MigrationService.BatchMigrateResources` 的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。移轉資源將位於其中的 Location。格式：`projects/{project}/locations/{location}` |
| `migrate_resource_requests[]` | `MigrateResourceRequest` 必填。指定要移轉資源的請求訊息。這些資源必須與目的地處於相同的 Location。一次批次最多可移轉 50 個資源。 |

## BatchMigrateResourcesResponse

`MigrationService.BatchMigrateResources` 的回應訊息。

| Fields ||
|---|---|
| `migrate_resource_responses[]` | `MigrateResourceResponse` 成功遷移的資源。 |

## BatchPredictionJob

使用 `Model` 對多個 `input instances` 產生預測的作業。 如果相當大比例的執行個體預測失敗，作業可能會在未嘗試對所有其餘執行個體進行預測的情況下完成。

| Fields ||
|---|---|
| `name` | `string` 僅供輸出。BatchPredictionJob 的資源名稱。 |
| `display_name` | `string` 必填。使用者定義的 BatchPredictionJob 名稱。 |
| `model` | `string` 透過此作業產生預測的 Model 資源名稱，必須共用相同的上層 Location。 啟動作業不會影響 Model 的任何現有部署及其資源。 必須恰好設定 model、unmanaged_container_model 或 endpoint 其中之一。 模型資源名稱可能包含版本 ID 或版本別名，以指定版本。 範例：`projects/{project}/locations/{location}/models/{model}@2` 或 `projects/{project}/locations/{location}/models/{model}@golden`；若未指定版本，將會部署預設版本。 模型資源也可以是發布者模型。 範例：`publishers/{publisher}/models/{model}` 或 `projects/{project}/locations/{location}/publishers/{publisher}/models/{model}` |
| `model_version_id` | `string` 僅供輸出。 透過此作業產生預測的 Model 版本 ID。 |
| `unmanaged_container_model` | `UnmanagedContainerModel` 包含執行批次預測所需的模型資訊，無須上傳至模型登錄。 必須恰好設定 model、unmanaged_container_model 或 endpoint 其中之一。 |
| `input_config` | `InputConfig` 必填。 執行預測所在執行個體的輸入設定。 任何單一執行個體的結構定義可透過 `Model's` `PredictSchemata's` `instance_schema_uri` 指定。 |
| `instance_config` | `InstanceConfig` 設定，說明如何將批次預測輸入執行個體轉換為傳送至 Model 的預測執行個體。 |
| `model_parameters` | `Value` 控管預測的參數。 參數的結構定義可透過 `Model's` `PredictSchemata's` `parameters_schema_uri` 指定。 |
| `output_config` | `OutputConfig` 必填。 指定輸出預測應寫入位置的設定。 任何單一預測的結構定義可指定為 `Model's` `PredictSchemata's` `instance_schema_uri` 與 `prediction_schema_uri` 的串接。 |
| `dedicated_resources` | `BatchDedicatedResources` 模型在批次預測期間所使用資源的設定。 若 Model `supports` DEDICATED_RESOURCES，則可提供此設定（且作業會使用這些資源）；若 Model 不支援 AUTOMATIC_RESOURCES，則必須提供此設定。 |
| `service_account` | `string` DeployedModel 的容器執行時所使用身分的服務帳戶。 若未指定，將使用系統產生的服務帳戶；其權限最少，且自訂容器（若有使用）可能沒有足夠權限存取其他 Google Cloud 資源。 部署 Model 的使用者必須對此服務帳戶具備 `iam.serviceAccounts.actAs` 權限。 |
| `manual_batch_tuning_parameters` | `ManualBatchTuningParameters` 不可變更。 設定批次行為的參數。 目前僅適用於使用 `dedicated_resources` 時（其他情況下，Agent Platform 會自行進行調整）。 |
| `generate_explanation` | `bool` 隨批次預測結果產生解釋。 設為 `true` 時，批次預測輸出會根據 `BatchPredictionJob.output_config` 物件的 `predictions_format` 欄位而改變： - `bigquery`：輸出會包含名為 `explanation` 的資料欄。 此值是符合 `Explanation` 物件的 struct。 - `jsonl`：每一行的 JSON 物件會包含一個額外項目，其鍵為 `explanation`。 此項目的值是符合 `Explanation` 物件的 JSON 物件。 - `csv`：不支援為 CSV 格式產生解釋。 若此欄位設為 true，則必須填入 `Model.explanation_spec` 或 `explanation_spec`。 |
| `explanation_spec` | `ExplanationSpec` 此 BatchPredictionJob 的解釋設定。 只有在 `generate_explanation` 設為 `true` 時才能指定。 此值會覆寫 `Model.explanation_spec` 的值。 在請求中，`explanation_spec` 的所有欄位都是選填。 若未填入 `explanation_spec` 物件的某個欄位，則會繼承 `Model.explanation_spec` 物件中對應的欄位。 |
| `output_info` | `OutputInfo` 僅供輸出。進一步描述此作業輸出的資訊。 |
| `state` | `JobState` 僅供輸出。作業的詳細狀態。 |
| `error` | `Status` 僅供輸出。僅在作業狀態為 JOB_STATE_FAILED 或 JOB_STATE_CANCELLED 時填入。 |
| `partial_failures[]` | `Status` 僅供輸出。 遇到部分失敗。 例如，無法讀取的單一檔案。 此欄位絕不會超過 20 個項目。 狀態詳細資料欄位包含標準 Google Cloud 錯誤詳細資料。 |
| `resources_consumed` | `ResourcesConsumed` 僅供輸出。 此作業已耗用資源的相關資訊。 以盡力而為的方式即時提供，並在作業完成後提供最終值。 注意：目前使用 AutoML 模型的批次預測可能不會填入此欄位。 |
| `completion_stats` | `CompletionStats` 僅供輸出。已完成與失敗的預測執行個體統計資料。 |
| `create_time` | `Timestamp` 僅供輸出。 BatchPredictionJob 的建立時間。 |
| `start_time` | `Timestamp` 僅供輸出。 BatchPredictionJob 首次進入 `JOB_STATE_RUNNING` 狀態的時間。 |
| `end_time` | `Timestamp` 僅供輸出。 BatchPredictionJob 進入下列任一狀態的時間：`JOB_STATE_SUCCEEDED`、`JOB_STATE_FAILED`、`JOB_STATE_CANCELLED`。 |
| `update_time` | `Timestamp` 僅供輸出。 BatchPredictionJob 最近一次更新的時間。 |
| `labels` | `map<string, string>` 用於組織 BatchPredictionJobs 的使用者定義中繼資料標籤。 標籤鍵與值不得超過 64 個字元（Unicode 碼點），且只能包含小寫字母、數字、底線與連字號。 允許使用國際字元。 如需更多資訊與標籤範例，請參閱 <https://goo.gl/xmQnxf>。 |
| `encryption_spec` | `EncryptionSpec` BatchPredictionJob 的客戶自管加密金鑰選項。若設定此項目，BatchPredictionJob 建立的所有資源都將使用提供的加密金鑰加密。 |
| `disable_container_logging` | `bool` 對於自訂訓練模型和 AutoML 表格模型，DeployedModel 執行個體的容器預設會將 `stderr` 和 `stdout` 串流傳送至 Cloud Logging。請注意，記錄會產生費用，相關費用請參閱 [Cloud Logging 定價](https://cloud.google.com/logging/pricing)。使用者可以將此旗標設為 true，以停用容器記錄。 |
| `satisfies_pzs` | `bool` 僅供輸出。保留供日後使用。 |
| `satisfies_pzi` | `bool` 僅供輸出。保留供日後使用。 |

## InputConfig

設定 `BatchPredictionJob` 的輸入。 請參閱 `Model.supported_input_storage_formats`，了解 Model 支援的輸入格式，以及應如何透過其中任一格式表達執行個體。

| Fields ||
|---|---|
| `instances_format` | `string` 必填。 提供執行個體時所用的格式，必須是 `Model's` `supported_input_storage_formats` 之一。 |
| Union field `source`。必填。 輸入的來源。 `source` 只能是下列其中之一： ||
| `gcs_source` | `GcsSource` 輸入執行個體的 Cloud Storage 位置。 |
| `bigquery_source` | `BigQuerySource` 輸入資料表的 BigQuery 位置。資料表的結構描述應符合所提供的上下文 OpenAPI 結構描述（如有提供）所述格式。資料表可能包含結構描述未描述的額外資料欄，這些資料欄會被忽略。 |
| `vertex_multimodal_dataset_source` | `VertexMultimodalDatasetSource` Vertex 代管資料集。目前僅支援 Multimodal 類型的資料集。 |

## InstanceConfig

設定，定義如何將批次預測輸入執行個體轉換為 Model 接受的執行個體。

| Fields ||
|---|---|
| `instance_type` | `string` Model 接受的執行個體格式。 Agent Platform 會將相容的 `batch prediction input instance formats` 轉換為指定格式。 支援的值如下： - `object`：每個輸入都會轉換為 JSON 物件格式。 - 對於 `bigquery`，每一列都會轉換為物件。 - 對於 `jsonl`，JSONL 輸入的每一行都必須是物件。 - 不適用於 `csv`、`file-list`、`tf-record` 或 `tf-record-gzip`。 - `array`：每個輸入都會轉換為 JSON 陣列格式。 - 對於 `bigquery`，每一列都會轉換為陣列。 資料欄的順序由 BigQuery 資料欄順序決定，除非已填入 `included_fields`。若要指定欄位順序，必須填入 `included_fields`。 - 對於 `jsonl`，若 JSONL 輸入的每一行都是物件，則必須填入 `included_fields` 才能指定欄位順序。 - 不適用於 `csv`、`file-list`、`tf-record` 或 `tf-record-gzip`。 若未指定，Agent Platform 會依下列方式轉換批次預測輸入： - 對於 `bigquery` 和 `csv`，行為與 `array` 相同。 除非已填入 `included_fields`，否則資料欄順序與檔案或資料表中定義的順序相同。 - 對於 `jsonl`，預測執行個體格式由輸入的每一行決定。 - 對於 `tf-record`/`tf-record-gzip`，每筆記錄都會轉換為格式為 `{"b64": <value>}` 的物件，其中 `<value>` 是記錄內容的 Base64 編碼字串。 - 對於 `file-list`，清單中的每個檔案都會轉換為格式為 `{"b64": <value>}` 的物件，其中 `<value>` 是檔案內容的 Base64 編碼字串。 |
| `key_field` | `string` 視為鍵的欄位名稱。 由鍵欄位識別的值不會包含在傳送給 Model 的轉換後執行個體中。 這類似於在 `excluded_fields` 中指定此欄位名稱。 此外，批次預測輸出將不會包含這些執行個體。 輸出反而只會包含鍵欄位的值，並放在輸出中名為 `key` 的欄位： - 對於 `jsonl` 輸出格式，輸出會有名為 `key` 的欄位，而不是 `instance` 欄位。 - 對於 `csv`/`bigquery` 輸出格式，輸出會有會有 `key` 資料欄，而不是執行個體特徵資料欄。 輸入必須是每行皆為物件的 JSONL、CSV、BigQuery 或 TfRecord。 |
| `included_fields[]` | `string` 將包含在傳送至 Model 的預測執行個體中的欄位。 若 `instance_type` 為 `array`，included_fields 中欄位名稱的順序也會決定陣列中值的順序。 當填入 included_fields 時，`excluded_fields` 必須為空。 輸入必須是每行皆為物件的 JSONL、BigQuery 或 TfRecord。 |
| `excluded_fields[]` | `string` 將從傳送至 Model 的預測執行個體中排除的欄位。 若未指定 `key_field`，Excluded 會附加到批次預測輸出。 當 excluded_fields 被填入時，`included_fields` 必須為空。 輸入必須是每行皆為物件的 JSONL、BigQuery 或 TfRecord。 |

## OutputConfig

設定 `BatchPredictionJob` 的輸出。 請參閱 `Model.supported_output_storage_formats`，了解支援的輸出格式，以及如何透過其中任一格式表達預測結果。

| Fields ||
|---|---|
| `predictions_format` | `string` 必填。 Agent Platform 提供預測結果的格式，必須是 `Model's` `supported_output_storage_formats` 之一。 |
| Union field `destination`。必填。 輸出的目的地。 `destination` 只能是下列其中之一： ||
| `gcs_destination` | `GcsDestination` 輸出要寫入之目錄的 Cloud Storage 位置。 在指定的目錄中，會建立新的目錄。 其名稱為 `prediction-<model-display-name>-<job-create-time>`，其中時間戳記採用 YYYY-MM-DDThh:mm:ss.sssZ ISO-8601 格式。 在其中會建立 `predictions_0001.<extension>`、`predictions_0002.<extension>`、...、`predictions_N.<extension>` 等檔案，其中 `<extension>` 取決於所選的 `predictions_format`，而 N 可能等於 0001，並取決於成功預測的執行個體總數。 如果模型同時定義了 `instance` 與 `prediction` 結構定義，則每個這類檔案會依 `predictions_format` 包含預測結果。 如果任何執行個體的預測失敗（部分或完全失敗），則會建立額外的 `errors_0001.<extension>`、`errors_0002.<extension>`、...、`errors_N.<extension>` 檔案（N 取決於失敗預測的總數）。 這些檔案包含失敗的執行個體（依其結構定義），後面接著額外的 `error` 欄位，其值為 `google.rpc.Status`，且僅包含 `code` 與 `message` 欄位。 |
| `bigquery_destination` | `BigQueryDestination` 輸出要寫入的 BigQuery 專案或資料集位置。 若提供專案，則會建立名稱為 `prediction_<model-display-name>_<job-create-time>` 的新資料集，其中會使其與 BigQuery 資料集名稱相容（例如，大多數特殊字元會變成底線），且時間戳記採用 YYYY_MM_DDThh_mm_ss_sssZ「基於 ISO-8601」格式。 在資料集中會建立兩個資料表：`predictions` 與 `errors`。 如果模型同時定義了 `instance` 與 `prediction` 結構定義，則資料表的資料欄如下：`predictions` 資料表包含預測成功的執行個體，其資料欄是依模型的 instance 與 prediction 結構定義串接而成。 `errors` 資料表包含預測失敗的資料列，其具有執行個體資料欄（依執行個體結構定義），後面接著單一「errors」欄位，其值為以 STRUCT 表示的 `google.rpc.Status`，且僅包含 `code` 與 `message`。 |
| `vertex_multimodal_dataset_destination` | `VertexMultimodalDatasetDestination` 將為輸出建立的 Vertex Multimodal 資料集詳細資料。 |

## OutputInfo

進一步說明此作業的輸出。 補充 `output_config`。

| Fields ||
|---|---|
| `bigquery_output_table` | `string` 僅供輸出。建立的 BigQuery 資料表名稱，格式為 `predictions_<timestamp>`，預測輸出會寫入其中。例如，可供 UI 用來產生 BigQuery 輸出路徑。 |
| Union field `output_location`。寫入預測輸出的輸出位置。 `output_location` 只能是下列其中之一： ||
| `gcs_output_directory` | `string` 僅供輸出。 所建立之 Cloud Storage 目錄的完整路徑，預測輸出會寫入其中。 |
| `bigquery_output_dataset` | `string` 僅供輸出。建立的 BigQuery 資料集路徑，格式為 `bq://projectId.bqDatasetId`，預測輸出會寫入其中。 |
| `vertex_multimodal_dataset_name` | `string` 僅供輸出。建立的 Vertex 代管資料集資源名稱，預測輸出會寫入其中。格式：`projects/{project}/locations/{location}/datasets/{dataset}` |

## BatchReadFeatureValuesOperationMetadata

批次讀取特徵值之作業的詳細資料。

| Fields ||
|---|---|
| `generic_metadata` | `GenericOperationMetadata` Featurestore 批次讀取 Feature 值的作業中繼資料。 |

## BatchReadFeatureValuesRequest

`FeaturestoreService.BatchReadFeatureValues` 的請求訊息。

| Fields ||
|---|---|
| `featurestore` | `string` 必填。 要從中查詢特徵值的 Featurestore 資源名稱。 格式：`projects/{project}/locations/{location}/featurestores/{featurestore}` |
| `destination` | `FeatureValueDestination` 必填。指定輸出位置與格式。 |
| `pass_through_fields[]` | `PassThroughField` 非空時，\*_read_instances 來源中指定的欄位會原樣聯結至輸出中，此外還包括來自 Featurestore 實體的那些欄位。 對於 BigQuery 來源，傳遞值的類型會自動推斷。 對於 CSV 來源，傳遞值會以不透明位元組形式傳遞。 |
| `entity_type_specs[]` | `EntityTypeSpec` 必填。指定要讀取其值的特徵所屬 EntityType 分組與設定。 |
| `start_time` | `Timestamp` 選填。 排除特徵產生時間戳記早於此時間戳記的特徵值。 若未設定，則擷取 Feature Store 中保留的最舊值。 時間戳記若存在，其精確度不得高於毫秒。 |
| Union field `read_option`。`read_option` 只能是下列其中之一： ||
| `csv_read_instances` | `CsvSource` 每個讀取執行個體正好由一個讀取時間戳記，以及一或多個實體 ID 組成；這些實體 ID 會識別對應 EntityTypes 中其特徵被要求的實體。 每個輸出執行個體包含所要求實體截至讀取時間的特徵值，這些值會串接在一起。 範例讀取執行個體可能是 `foo_entity_id, bar_entity_id, 2020-01-01T10:00:00.123Z`。 範例輸出執行個體可能是 `foo_entity_id, bar_entity_id, 2020-01-01T10:00:00.123Z, foo_entity_feature1_value, bar_entity_feature2_value`。 每個讀取執行個體中的時間戳記必須對齊毫秒。`csv_read_instances` 是儲存在純文字 CSV 檔案中的讀取執行個體。 標頭應為：\[ENTITY_TYPE_ID1\]、\[ENTITY_TYPE_ID2\]、...、timestamp 資料欄的順序可以任意。 時間戳記資料欄中的值必須使用 RFC 3339 格式，例如 `2012-07-30T10:43:17.123Z`。 |
| `bigquery_read_instances` | `BigQuerySource` 類似於 csv_read_instances，但來源為 BigQuery。 |

## EntityTypeSpec

選取 EntityType 的特徵以讀取其值，並指定讀取設定。

| Fields ||
|---|---|
| `entity_type_id` | `string` 必填。 要從中選取特徵的 EntityType ID。 EntityType ID 是建立 EntityType 時指定的 `entity_type_id`。 |
| `feature_selector` | `FeatureSelector` 必填。 選擇要從 EntityType 讀取哪些特徵值的選取器。 |
| `settings[]` | `DestinationFeatureSetting` 批次讀取的個別特徵設定。 |

## PassThroughField

描述 read_instance 來源中的傳遞欄位。

| Fields ||
|---|---|
| `field_name` | `string` 必填。 CSV 標頭中的欄位名稱，或 BigQuery 資料表中的資料欄名稱。 命名限制與 `Feature.name` 相同。 |

## BatchReadFeatureValuesResponse

此類型沒有欄位。
`FeaturestoreService.BatchReadFeatureValues` 的回應訊息。

## BatchReadTensorboardTimeSeriesDataRequest

`TensorboardService.BatchReadTensorboardTimeSeriesData` 的請求訊息。

| Fields ||
|---|---|
| `tensorboard` | `string` 必填。 包含要從中讀取資料之 TensorboardTimeSeries 的 Tensorboard 資源名稱。 格式：`projects/{project}/locations/{location}/tensorboards/{tensorboard}`。 由 `time_series` 參照的 TensorboardTimeSeries 必須是此 Tensorboard 的子資源。 |
| `time_series[]` | `string` 必填。 要從中讀取資料的 TensorboardTimeSeries 資源名稱。 格式：`projects/{project}/locations/{location}/tensorboards/{tensorboard}/experiments/{experiment}/runs/{run}/timeSeries/{time_series}` |

## BatchReadTensorboardTimeSeriesDataResponse

`TensorboardService.BatchReadTensorboardTimeSeriesData` 的回應訊息。

| Fields ||
|---|---|
| `time_series_data[]` | `TimeSeriesData` 傳回的時間序列資料。 |

## BidiGenerateContentClientContent

由用戶端傳送的目前對話增量更新。這裡的所有內容都會無條件附加到對話歷史記錄，並做為提示詞的一部分，供模型產生內容。

對於對話式 Live 模型，此處的訊息會中斷目前任何模型生成。 對於 TTS 模型，`turn_complete = false` 會將文字、風格和速度排入佇列，而不會中斷進行中的音訊生成，且 `turn_complete =
true` 會清空該回合。

| Fields ||
|---|---|
| `turns[]` | `Content` 選填。 附加至目前與模型對話的內容。 對於單輪查詢，這是單一執行個體。 對於多輪查詢，這是包含對話歷史與最新請求的重複欄位。 |
| `turn_complete` | `bool` 選填。 若為 true，表示伺服器內容生成應從目前累積的提示詞開始。 否則，伺服器會等待其他訊息後才開始生成。 |

## BidiGenerateContentClientMessage

用戶端在 BidiGenerateContent RPC 呼叫中傳送的訊息。

| Fields ||
|---|---|
| Union field `message_type`。訊息的類型。 `message_type` 只能是下列其中之一： ||
| `setup` | `BidiGenerateContentSetup` 選填。 要在第一個且唯一的第一個用戶端訊息中傳送的訊息。 |
| `client_content` | `BidiGenerateContentClientContent` 選填。 從用戶端傳來的目前對話增量更新。 |
| `realtime_input` | `BidiGenerateContentRealtimeInput` 選填。 即時傳送的使用者輸入。 |
| `tool_response` | `BidiGenerateContentToolResponse` 選填。 對從伺服器收到之 `ToolCallMessage` 的回應。 |
| `context_update` | `BidiGenerateContentContextUpdate` 選填。 工具清單的包裝器。 |

## BidiGenerateContentContextUpdate

工具清單的包裝器。

只有已設定的欄位會被更新。

更新保證會與其餘輸入 *依序* 處理。

| Fields ||
|---|---|
| `tools` | `Tools` 選填。 模型可用來生成後續回應的更新後工具清單。 若有設定，此清單會取代先前提供的工具。 工具屬於模型前言的一部分，因此更新工具會使前綴快取失效。 用戶端應僅在絕對必要時更新此欄位，因為這可能會對模型產生造成效能影響。 |
| `system_instruction` | `Content` 選填。 模型的更新後系統指令。 若有設定，會覆寫 `BidiGenerateContentSetup.system_instruction`。 系統指令屬於模型前言的一部分，因此更新系統指令會使前綴快取失效。 用戶端應僅在絕對必要時更新此欄位，因為這可能會對模型產生造成效能影響。 |

## Tools

即時傳送的使用者輸入。

此包裝層之所以存在，是因為單純的 `repeated Tool` 欄位無法區分「未傳送工具更新」與「清除所有工具」：未設定的 repeated 欄位和空的 repeated 欄位在傳輸線上看起來完全相同。 將清單包裝在訊息中會加入存在性位元，因此這兩種情況會變成： - `tools` 欄位未設定：不更新；保留先前提供的工具。 - `tools` 欄位已設定（即使是空清單）：以提供的清單取代目前的工具，該清單可為空，以清除所有工具。

| Fields ||
|---|---|
| `tools[]` | `Tool` 選填。 模型可用來生成下一個回應的工具清單。 |

## BidiGenerateContentRealtimeInput

即時傳送的使用者輸入。

這與 `ClientContentUpdate` 有幾點不同：

- 可以連續傳送，而不會中斷模型生成。
- 如果需要交錯混合 `ClientContentUpdate` 與 `RealtimeUpdate` 的資料，伺服器會嘗試最佳化以提供最佳回應，但不提供任何保證。
- 回合結束並未明確指定，而是從使用者活動（例如語音結束）推斷。
- 即使在回合結束前，資料也會逐步處理，以最佳化模型回應的快速開始。
- 一律假設為使用者的輸入（不能用來填入對話歷史記錄）。 //

| Fields ||
|---|---|
| `media_chunks[]` | `Blob` 選填。 媒體輸入的內嵌位元組資料。 |
| `audio` | `Blob` 選填。 這些會形成即時音訊輸入串流。 |
| `video` | `Blob` 選填。 這些會形成即時視訊輸入串流。 |
| `activity_start` | `ActivityStart` 選填。 標記使用者活動的開始。 只有在自動（亦即伺服器端）活動偵測停用時，才能傳送此項。 |
| `activity_end` | `ActivityEnd` 選填。 標記使用者活動的結束。 只有在自動（亦即伺服器端）活動偵測停用時，才能傳送此項。 |
| `audio_stream_end` | `bool` 選填。 表示音訊串流已結束，例如因為麥克風已關閉。 只有在啟用自動活動偵測時（此為預設）才應傳送此訊息。 用戶端可透過傳送音訊訊息重新開啟串流。 |
| `text` | `string` 選填。 這些會形成即時文字輸入串流。 |

## ActivityEnd

此類型沒有欄位。
標記使用者活動的結束。

## ActivityStart

此類型沒有欄位。
此訊息中的欄位一次只能設定一個。 標記使用者活動的開始。

## BidiGenerateContentServerContent

由模型回應用戶端訊息所產生的增量伺服器更新。

內容會盡可能快速地產生，而非即時產生。用戶端可以選擇緩衝內容，並即時播放。

| Fields ||
|---|---|
| `turn_complete` | `bool` 僅供輸出。 若為 true，表示模型已完成產生。 生成只會因其他用戶端訊息而開始。 可與 `content` 一起設定，表示 `content` 是輪次中的最後一個。 |
| `interrupted` | `bool` 僅供輸出。 若為 true，表示有用戶端訊息中斷了目前的模型生成。 如果用戶端正在即時播放內容，這是停止並清空目前佇列的良好訊號。 如果用戶端正在即時播放內容，這是停止並清空目前播放佇列的良好訊號。 |
| `generation_complete` | `bool` 僅供輸出。 若為 true，表示模型已完成產生。 當模型在生成期間被中斷時，遭中斷的輪次中不會有 'generation_complete' 訊息，而是會經歷 'interrupted \> turn_complete'。 當模型採用即時播放時，generation_complete 與 turn_complete 之間會有延遲，這是因為模型等待播放完成所造成。 |
| `grounding_metadata` | `GroundingMetadata` 僅供輸出。 中繼資料會指定用於接地生成內容的來源。 |
| `input_transcription` | `Transcription` 選填。 輸入轉錄。 轉錄內容與模型回合無關，這表示它不暗示轉錄內容與模型回合之間有任何順序。 |
| `output_transcription` | `Transcription` 選填。 輸出轉錄。 轉錄內容與模型回合無關，這表示它不暗示轉錄內容與模型回合之間有任何順序。 |
| `turn_complete_reason` | `TurnCompleteReason` 僅供輸出。 回合完成的原因。 |
| `speech_state` | `SpeechState` 僅供輸出。 表示 `realtime_input.audio` 上語音偵測的目前狀態。 若狀態未變更，則未設定或為零。 |
| `interim_input_transcription` | `Transcription` 選填。 在使用者說話時更新的低延遲暫時轉錄。 |
| `interaction_status` | `InteractionStatus` 僅供輸出。 即時工作階段的目前活動狀態。 一律與 `turn_complete` 一起傳送。 |
| `model_turn` | `Content` 僅供輸出。 模型作為目前與使用者對話的一部分所生成的內容。 |

## InteractionStatus

即時工作階段的各種活動狀態。這個欄位一律會與 `turn_complete` 一起傳送，用來指出伺服器是否已完成所有處理。

| Enums ||
|---|---|
| `INTERACTION_STATUS_UNSPECIFIED` | 未指定的互動狀態。 |
| `IN_PROGRESS` | 伺服器仍在積極處理使用者輸入，或執行背景推理。 可能還有更多模型輸出。 |
| `REQUIRES_ACTION` | 已淘汰：請改用 IDLE。 伺服器已完成所有處理與背景推理。 > [!WARNING] > 此項目已淘汰！ |
| `IDLE` | 伺服器已完成所有處理與背景推理。 |

## SpeechState

伺服器端語音偵測的不同狀態。

| Enums ||
|---|---|
| `SPEECH_STATE_UNSPECIFIED` | 未指定的語音狀態。 若語音狀態正在變更，則會設定其他其中一個值。 |
| `NON_SPEECH` | 未偵測到語音。 |
| `SPEECH` | 偵測到語音。 |

## Transcription

音訊轉錄訊息。

| Fields ||
|---|---|
| `text` | `string` 選填。 轉錄文字。 |
| `finished` | `bool` 選填。 表示轉錄是否完成。 |

## TurnCompleteReason

回合完成的原因。

| Enums ||
|---|---|
| `TURN_COMPLETE_REASON_UNSPECIFIED` | 原因未指定。 |
| `MALFORMED_FUNCTION_CALL` | 模型產生的函式呼叫無效。 |
| `RESPONSE_REJECTED` | 回應遭模型拒絕。 |
| `NEED_MORE_INPUT` | 需要使用者提供更多輸入。 |
| `PROHIBITED_INPUT_CONTENT` | 與輸入安全性相關的結束原因。 複製自 learning/genai/beyond/recipe_runner/finish_reason.proto:FinishReason。 輸入內容遭到禁止。 |
| `IMAGE_PROHIBITED_INPUT_CONTENT` | 輸入圖片包含禁止的內容。 |
| `INPUT_TEXT_CONTAIN_PROMINENT_PERSON_PROHIBITED` | 輸入文字包含知名人物提及。 |
| `INPUT_IMAGE_CELEBRITY` | 輸入圖片包含名人。 |
| `INPUT_IMAGE_PHOTO_REALISTIC_CHILD_PROHIBITED` | 輸入圖片包含逼真的兒童影像。 |
| `INPUT_TEXT_NCII_PROHIBITED` | 輸入文字包含 NCII 內容。 |
| `INPUT_OTHER` | 其他輸入安全問題。 |
| `INPUT_IP_PROHIBITED` | 輸入包含智慧財產權侵權。 |
| `BLOCKLIST` | 輸入符合封鎖清單。 |
| `UNSAFE_PROMPT_FOR_IMAGE_GENERATION` | 輸入對圖片生成不安全。 |
| `GENERATED_IMAGE_SAFETY` | 與輸出安全相關的結束原因。 複製自 learning/genai/beyond/recipe_runner/finish_reason.proto:FinishReason。 生成的圖片未通過安全檢查。 |
| `GENERATED_CONTENT_SAFETY` | 生成的內容未通過安全檢查。 |
| `GENERATED_AUDIO_SAFETY` | 生成的音訊未通過安全檢查。 |
| `GENERATED_VIDEO_SAFETY` | 生成的影片未通過安全檢查。 |
| `GENERATED_CONTENT_PROHIBITED` | 生成的內容遭到禁止。 |
| `GENERATED_CONTENT_BLOCKLIST` | 生成的內容符合封鎖清單。 |
| `GENERATED_IMAGE_PROHIBITED` | 生成的圖片遭到禁止。 |
| `GENERATED_IMAGE_CELEBRITY` | 生成的圖片包含名人。 |
| `GENERATED_IMAGE_PROMINENT_PEOPLE_DETECTED_BY_REWRITER` | 生成的圖片包含由重寫器偵測到的知名人物。 |
| `GENERATED_IMAGE_IDENTIFIABLE_PEOPLE` | 生成的圖片包含可辨識的人物。 |
| `GENERATED_IMAGE_MINORS` | 生成的圖片包含未成年人。 |
| `OUTPUT_IMAGE_IP_PROHIBITED` | 生成的圖片包含智慧財產權侵權。 |
| `GENERATED_OTHER` | 其他生成內容問題。 |
| `MAX_REGENERATION_REACHED` | 已達到最大重新生成嘗試次數。 |

## BidiGenerateContentServerMessage

BidiGenerateContent RPC 呼叫的回應訊息。

| Fields ||
|---|---|
| `usage_metadata` | `UsageMetadata` 僅供輸出。 關於回應的使用量中繼資料。 |
| Union field `message_type`。訊息的類型。 `message_type` 只能是下列其中之一： ||
| `setup_complete` | `BidiGenerateContentSetupComplete` 僅供輸出。 傳送此訊息以回應來自用戶端的 `BidiGenerateContentSetup` 訊息。 |
| `server_content` | `BidiGenerateContentServerContent` 僅供輸出。 模型因應用戶端訊息所生成的內容。 |
| `tool_call` | `BidiGenerateContentToolCall` 僅供輸出。 請求用戶端執行 `function_calls`，並傳回具有相符 `id` 的回應。 |
| `tool_call_cancellation` | `BidiGenerateContentToolCallCancellation` 僅供輸出。 通知用戶端：先前發出且具有指定 `id`s 的 `ToolCallMessage` 應該尚未執行，且應予取消。 |
| `go_away` | `GoAway` 僅供輸出。 伺服器即將中斷連線。 |
| `session_resumption_update` | `SessionResumptionUpdate` 僅供輸出。 工作階段恢復狀態的更新。 |
| `voice_activity` | `VoiceActivity` 僅供輸出。 語音活動訊號。 |

## BidiGenerateContentSetup

要在第一個也是唯一的第一個 `BidiGenerateContentClientMessage` 中傳送的訊息。 包含在串流 RPC 期間適用的設定。

用戶端應等待 `BidiGenerateContentSetupComplete` 訊息後，再傳送任何其他訊息。

| Fields ||
|---|---|
| `model` | `string` 必填。 發布者模型的完整名稱。 發布者模型格式：`projects/{project}/locations/{location}/publishers/*/models/*` |
| `generation_config` | `GenerationConfig` 選填。 產生設定。 不支援下列欄位：- `response_logprobs` - `response_mime_type` - `logprobs` - `response_schema` - `stop_sequence` - `routing_config` - `audio_timestamp` |
| `system_instruction` | `Content` 選填。使用者為模型提供的系統指示。注意：各部分中僅應使用文字，且每個部分中的內容將位於獨立的段落中。 |
| `tools[]` | `Tool` 選填。模型可用來產生下一個回應的 `Tools` 清單。`Tool` 是一段程式碼，可讓系統與外部系統互動，以執行動作或一組動作，這些動作超出模型的知識與範圍。 |
| `session_resumption` | `SessionResumptionConfig` 選填。 設定工作階段恢復機制。 若包含此項，伺服器會定期將 `SessionResumptionUpdate` 訊息傳送給用戶端。 |
| `context_window_compression` | `ContextWindowCompressionConfig` 選填。 設定上下文視窗壓縮機制。 若包含此項，伺服器會壓縮上下文視窗以符合指定長度。 |
| `realtime_input_config` | `RealtimeInputConfig` 選填。 設定即時輸入的處理方式。 |
| `input_audio_transcription` | `AudioTranscriptionConfig` 選填。 設定輸入音訊的轉錄，其會與輸入音訊語言一致。 |
| `output_audio_transcription` | `AudioTranscriptionConfig` 選填。 設定輸出音訊的轉錄，其會與為輸出音訊指定的語言代碼一致。 |
| `explicit_vad_signal` | `bool` 選填。 表示伺服器是否將內建的 VAD 訊號傳送給使用者。 |
| `proactivity` | `ProactivityConfig` 選填。 設定模型的主動性。 這可讓模型主動回應輸入，並忽略不相關的輸入。 |
| `avatar_config` | `AvatarConfig` 選填。 影片生成設定。 |
| `safety_settings[]` | `SafetySetting` 選填。 用於封鎖不安全內容的安全設定清單。 |
| `history_config` | `HistoryConfig` 選填。 對話歷史記錄的設定。 |
| `labels` | `map<string, string>` 選填。 請求的使用者定義中繼資料標籤。 它僅用於計費與報表。 標籤鍵與值長度不得超過 63 個字元（Unicode 碼點），且只能包含小寫字母、數字字元、底線與破折號。 允許使用國際字元。 標籤值為選填。 標籤鍵必須以字母開頭。 |

## AudioTranscriptionConfig

音訊轉錄設定。

| Fields ||
|---|---|
| `language_codes[]` | `string` 選填。提供音訊中所含語言提示的 BCP-47 語言代碼。若省略或為空，預設為自動語言偵測。 |
| `adaptation_phrases[] (deprecated)` | `string` > [!WARNING] > 此項目已淘汰！ 選填。 已淘汰：請改用 `custom_vocabulary`。 用於語音調適的詞語清單，其會使語音辨識模型偏向改善對這些特定詞語的辨識。 |
| `custom_vocabulary[]` | `string` 選填。自訂詞彙片語清單，用於引導語音辨識模型辨識特定詞彙。 |
| `mode` | `Mode` 選填。 設定轉錄模式。 支援的值：`VERBATIM`、`SMART`。 若未指定，預設為 `VERBATIM` 轉錄。 在 `SMART` 模式下，模型會執行不流暢移除（消除填充詞、重複與起頭錯誤）、輕度文法清理、自動格式設定（段落、項目符號、編號清單），以及小幅使用者編輯（行內自我修正）。 時間戳記與說話者分離與 `SMART` 模式不相容。 |
| Union field `language_config`。已淘汰：請改用頂層的 `language_codes`。 `language_config` 只能是下列其中之一： ||
| `language_auto (deprecated)` | `LanguageAuto` > [!WARNING] > 此項目已淘汰！ 選填。 已淘汰：請改用頂層的 `language_codes`。 模型會自動偵測語言。 |
| `language_hints (deprecated)` | `LanguageHints` > [!WARNING] > 此項目已淘汰！ 選填。 已淘汰：請改用頂層的 `language_codes`。 指定音訊中的一或多種語言。 |

## LanguageAuto

此類型沒有欄位。

> [!WARNING]
> 此項目已淘汰！

已淘汰：請改用頂層 `language_codes`。表示應自動偵測音訊的語言。

## LanguageHints

> [!WARNING]
> 此項目已淘汰！

已淘汰：請改用頂層 `language_codes`。提供模型提示，指出音訊中可能出現哪些語言。

| Fields ||
|---|---|
| `language_codes[] (deprecated)` | `string` > [!WARNING] > 此項目已淘汰！ 必填。 已淘汰：請改用頂層的 `language_codes`。 BCP-47 語言代碼。 至少必須指定一個。 |

## Mode

轉錄模式。

| Enums ||
|---|---|
| `MODE_UNSPECIFIED` | 未指定的轉錄模式。 |
| `VERBATIM` | 逐字轉錄模式。 |
| `SMART` | 智慧轉錄模式。 |

## BidiGenerateContentSetupComplete

傳送此訊息以回應來自用戶端的 `BidiGenerateContentSetup` 訊息。

| Fields ||
|---|---|
| `session_id` | `string` 僅供輸出。此工作階段的工作階段 ID。 |

## BidiGenerateContentToolCall

請求用戶端執行 `function_calls`，並傳回具有相符 `id` 的回應。

| Fields ||
|---|---|
| `function_calls[]` | `FunctionCall` 僅供輸出。要執行的函式呼叫。 |

## BidiGenerateContentToolCallCancellation

通知用戶端：先前發出且帶有指定 `id`s 的 `ToolCallMessage` 應該未執行，且應取消。若這些工具呼叫有副作用，用戶端可以嘗試復原這些工具呼叫。此訊息僅在用戶端中斷伺服器回合時發生。

| Fields ||
|---|---|
| `ids[]` | `string` 僅供輸出。要取消的工具呼叫的 ID。 |

## BidiGenerateContentToolResponse

用戶端對從伺服器收到的 `ToolCall` 所產生的回應。個別 `FunctionResponse` 物件會依 `id` 欄位與對應的 `FunctionCall` 物件配對。

請注意，在一元與伺服器串流的 GenerateContent API 中，函式呼叫是透過交換 `Content` 部分來進行；而在雙向 GenerateContent API 中，函式呼叫則是透過這組專用訊息來進行。

| Fields ||
|---|---|
| `function_responses[]` | `FunctionResponse` 選用。函式呼叫的回應。 |

## BidiInvokeReasoningEngineRequest

`ReasoningEngineExecutionService.BidiInvokeReasoningEngine` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 選填。 ReasoningEngine 的名稱。 格式：`projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}` 或 `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}/runtimeRevisions/{runtime_revision}` |
| `http_body` | `HttpBody` 選填。 呼叫方法的輸入內容。支援任意資料承載。 |

## BigQueryDestination

輸出內容的 BigQuery 位置。

| Fields ||
|---|---|
| `output_uri` | `string` 必填。指向專案或資料表的 BigQuery URI，最多 2000 個字元。當僅指定專案時，系統會建立資料集和資料表。當指定完整資料表參照時，資料集必須存在，且資料表不得存在。接受的格式：- BigQuery 路徑。例如：`bq://projectId` 或 `bq://projectId.bqDatasetId` 或 `bq://projectId.bqDatasetId.bqTableId`。 |

## BigQuerySource

輸入內容的 BigQuery 位置。

| Fields ||
|---|---|
| `input_uri` | `string` 必填。 指向資料表的 BigQuery URI，長度最多 2000 個字元。 可接受的形式： - BigQuery 路徑。 例如：`bq://projectId.bqDatasetId.bqTableId`。 |

## BleuInput

bleu 指標的輸入。

| Fields ||
|---|---|
| `metric_spec` | `BleuSpec` 必填。 bleu score 指標的規格。 |
| `instances[]` | `BleuInstance` 必填。 重複的 bleu 執行個體。 |

## BleuInstance

bleu 執行個體的規格。

| Fields ||
|---|---|
| `prediction` | `string` 必填。 受評模型的輸出。 |
| `reference` | `string` 必填。 用來與預測結果比較的標準答案。 |

## BleuMetricValue

執行個體的 Bleu 指標值。

| Fields ||
|---|---|
| `score` | `float` 僅供輸出。Bleu 分數。 |

## BleuResults

bleu 指標的結果。

| Fields ||
|---|---|
| `bleu_metric_values[]` | `BleuMetricValue` 僅供輸出。Bleu 指標值。 |

## BleuSpec

bleu 分數指標的規格 - 計算預測中 n-gram 相較於參考的精確率 - 傳回介於 0 到 1 的分數。

| Fields ||
|---|---|
| `use_effective_order` | `bool` 選填。 是否使用 use_effective_order 來計算 bleu 分數。 |

## Blob

內容 blob。

`Blob` 包含特定媒體類型的資料。 它用來表示圖片、音訊和影片。

| Fields ||
|---|---|
| `mime_type` | `string` 必填。來源資料的 IANA 標準 MIME 類型。 |
| `data` | `bytes` 必填。資料的原始位元組。 |
| `display_name` | `string` 選填。Blob 的顯示名稱。用於提供標籤或檔名，以區分不同的 Blob。此欄位僅會在 `PromptMessage` 中傳回，供提示詞管理使用。只有在伺服器端工具（`code_execution`、`google_search` 和 `url_context`）啟用時，才會用於 Gemini 呼叫。 |

## BlurBaselineConfig

模糊基準的設定。

啟用時，會建立從最大程度模糊的影像到輸入影像的線性路徑。使用模糊基準而非零（黑色影像）的動機來自此處說明的 BlurIG 方法：<https://arxiv.org/abs/2004.03383>

| Fields ||
|---|---|
| `max_blur_sigma` | `float` 模糊基準線的模糊核心標準差。高度與寬度維度使用相同的模糊參數。如果未設定，方法預設使用零值（圖片為黑色）基準線。 |

## BoolArray

布林值的清單。

| Fields ||
|---|---|
| `values[]` | `bool` 布林值的清單。 |

## CachedContent

一種用於 LLM 查詢的資源，讓使用者明確指定要快取的內容與快取方式。

| Fields ||
|---|---|
| `name` | `string` 不可變更。 識別碼。 快取內容的伺服器產生資源名稱 格式：projects/{project}/locations/{location}/cachedContents/{cached_content} |
| `display_name` | `string` 選填。不可變更。使用者為快取內容產生的有意義顯示名稱。 |
| `model` | `string` 不可變更。快取內容要使用的 `Model` 名稱。目前僅支援已發布的 Gemini 基礎模型，格式為 projects/{PROJECT}/locations/{LOCATION}/publishers/google/models/{MODEL} |
| `system_instruction` | `Content` 選填。僅供輸入。不可變更。開發人員設定的系統指令。目前僅支援文字 |
| `contents[]` | `Content` 選填。僅供輸入。不可變更。要快取的內容 |
| `tools[]` | `Tool` 選填。僅供輸入。不可變更。模型可用來產生下一個回應的 `Tools` 清單 |
| `tool_config` | `ToolConfig` 選填。僅供輸入。不可變更。工具設定。此設定適用於所有工具 |
| `create_time` | `Timestamp` 僅供輸出。快取項目的建立時間。 |
| `update_time` | `Timestamp` 僅供輸出。快取項目上次更新的時間（UTC 時間）。 |
| `usage_metadata` | `UsageMetadata` 僅供輸出。 快取內容使用情形的中繼資料。 |
| `encryption_spec` | `EncryptionSpec` 僅供輸入。不可變更。`CachedContent` 的客戶自控加密金鑰規格。如果已設定，這個 `CachedContent` 及其所有子資源都將由這個金鑰保護。 |
| Union field `expiration`。快取內容的到期時間。 `expiration` 只能是下列其中之一： ||
| `expire_time` | `Timestamp` 此資源被視為過期的時間戳記。 無論輸入傳送了什麼，輸出時*一律*會提供此項。 |
| `ttl` | `Duration` 僅供輸入。此資源的 TTL。到期時間的計算方式為：現在時間 + TTL。 |

## UsageMetadata

快取內容使用情形的中繼資料。

| Fields ||
|---|---|
| `total_token_count` | `int32` 快取內容耗用的 token 總數。 |
| `text_count` | `int32` 文字字元數。 |
| `image_count` | `int32` 圖片數量。 |
| `video_duration_seconds` | `int32` 影片長度（以秒為單位）。 |
| `audio_duration_seconds` | `int32` 音訊長度（以秒為單位）。 |

## CancelAsyncQueryReasoningEngineRequest

`ReasoningEngineExecutionService.CancelAsyncQueryReasoningEngine` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。 要使用的 ReasoningEngine 資源名稱。 格式：`projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}` |
| `operation_name` | `string` 必填。 從 AsyncQueryReasoningEngine 傳回的長時間執行作業名稱。 格式：`projects/{project}/locations/{location}/operations/{operation}` |

## CancelAsyncQueryReasoningEngineResponse

此類型沒有欄位。
`ReasoningEngineExecutionService.CancelAsyncQueryReasoningEngine` 的回應訊息。

## CancelBatchPredictionJobRequest

`JobService.CancelBatchPredictionJob` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。 要取消的 BatchPredictionJob 名稱。 格式：`projects/{project}/locations/{location}/batchPredictionJobs/{batch_prediction_job}` |

## CancelCustomJobRequest

`JobService.CancelCustomJob` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。 要取消的 CustomJob 名稱。 格式：`projects/{project}/locations/{location}/customJobs/{custom_job}` |

## CancelHyperparameterTuningJobRequest

`JobService.CancelHyperparameterTuningJob` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。 要取消的 HyperparameterTuningJob 名稱。 格式：`projects/{project}/locations/{location}/hyperparameterTuningJobs/{hyperparameter_tuning_job}` |

## CancelNasJobRequest

`JobService.CancelNasJob` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。 要取消的 NasJob 名稱。 格式：`projects/{project}/locations/{location}/nasJobs/{nas_job}` |

## CancelPipelineJobRequest

`PipelineService.CancelPipelineJob` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。 要取消的 PipelineJob 名稱。 格式：`projects/{project}/locations/{location}/pipelineJobs/{pipeline_job}` |

## CancelTrainingPipelineRequest

`PipelineService.CancelTrainingPipeline` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。 要取消的 TrainingPipeline 名稱。 格式：`projects/{project}/locations/{location}/trainingPipelines/{training_pipeline}` |

## CancelTuningJobRequest

`GenAiTuningService.CancelTuningJob` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。 要取消的微調工作名稱。格式：`projects/{project}/locations/{location}/tuningJobs/{tuning_job}` |

## Candidate

模型生成的回應候選。

| Fields ||
|---|---|
| `index` | `int32` 僅供輸出。此候選項目在生成回應清單中的索引（從 0 開始）。這有助於區分多個候選項目，當 `candidate_count` \> 1. |
| `content` | `Content` 僅供輸出。候選回應的內容。 |
| `avg_logprobs` | `double` 僅供輸出。此候選回應中 token 的平均對數機率。這是經長度標準化的分數，可用於比較不同長度候選回應的品質。平均對數機率越高，表示回應越有信心、越連貫。 |
| `logprobs_result` | `LogprobsResult` 僅供輸出。此候選回應中 token 的詳細對數機率資訊。可用於除錯、瞭解模型的不確定性，以及識別可能的「幻覺」。 |
| `finish_reason` | `FinishReason` 僅供輸出。模型停止生成 token 的原因。若為空值，模型尚未停止生成。 |
| `safety_ratings[]` | `SafetyRating` 僅供輸出。回應候選項目安全性評分的清單。每個類別最多有一個評分。 |
| `citation_metadata` | `CitationMetadata` 僅供輸出。適用於生成內容的引用集合。 |
| `grounding_metadata` | `GroundingMetadata` 僅供輸出。啟用接地時傳回的中繼資料。其中包含用於對生成的內容進行接地的來源。 |
| `url_context_metadata` | `UrlContextMetadata` 僅供輸出。模型使用該……時傳回的中繼資料 `url_context` 工具，用來從使用者提供的 URL 取得資訊。 |
| `finish_message` | `string` 僅供輸出。更詳細描述模型停止產生 tokens 的原因。此欄位僅在 `finish_reason` 已設定。 |

## FinishReason

模型停止生成 token 的原因。若此欄位為空值，模型尚未停止生成。

| Enums ||
|---|---|
| `FINISH_REASON_UNSPECIFIED` | 完成原因未指定。 |
| `STOP` | 模型到達自然停止點或設定的停止序列。 |
| `MAX_TOKENS` | 模型生成了 `max_output_tokens` 參數允許的最大 token 數量。 |
| `SAFETY` | 模型停止生成，因為內容可能違反安全性政策。注意：串流時，若內容篩選器封鎖輸出，`content` 欄位為空。 |
| `RECITATION` | 模型停止生成，因為內容可能是引用自某來源的複述。 |
| `OTHER` | 模型因未另行說明的其他原因停止生成。 |
| `BLOCKLIST` | 模型停止生成，因為內容包含已設定封鎖清單中的詞彙。 |
| `PROHIBITED_CONTENT` | 模型停止生成，因為內容可能遭到禁止。 |
| `SPII` | 模型停止生成，因為內容可能包含敏感個人識別資訊（SPII）。 |
| `MALFORMED_FUNCTION_CALL` | 模型產生的函式呼叫在語法上無效，無法解析。 |
| `MODEL_ARMOR` | 模型回應遭到 Model Armor 封鎖。 |
| `IMAGE_SAFETY` | 生成的圖片可能違反安全性政策。 |
| `IMAGE_PROHIBITED_CONTENT` | 生成的圖片可能包含禁止的內容。 |
| `IMAGE_RECITATION` | 生成的圖片可能是引用自某來源的複述。 |
| `IMAGE_OTHER` | 圖片生成因未另行說明的其他原因停止。 |
| `UNEXPECTED_TOOL_CALL` | 模型產生的函式呼叫在語意上無效。例如，若未啟用函式呼叫，或生成的函式不在函式宣告中，就可能發生這種情況。 |
| `NO_IMAGE` | 模型原應生成圖片，但並未生成。 |
| `MALFORMED_RESPONSE` | 因回應格式錯誤而結束。 |
| `CONTINUATION` | Token 生成已停止，因為回應已達到每個請求的 token 上限，但生成尚未完成。 可使用傳回的 `continuation_token` 透過後續請求延續模型回應。 |
| `TOO_MANY_TOOL_CALLS` | 模型在單一請求中進行了過多次工具呼叫，因此伺服器端工具迴圈在模型傳回最終答案前停止。 |

## CheckTrialEarlyStoppingStateMetatdata

此訊息會置於與 CheckTrialEarlyStoppingState 請求相關聯的 google.longrunning.Operation 的 metadata 欄位中。

| Fields ||
|---|---|
| `generic_metadata` | `GenericOperationMetadata` 建議 Trial 的作業中繼資料。 |
| `study` | `string` Trial 所屬 Study 的名稱。 |
| `trial` | `string` Trial 的名稱。 |

## CheckTrialEarlyStoppingStateRequest

`VizierService.CheckTrialEarlyStoppingState` 的請求訊息。

| Fields ||
|---|---|
| `trial_name` | `string` 必填。Trial 的名稱。格式： `projects/{project}/locations/{location}/studies/{study}/trials/{trial}` |

## CheckTrialEarlyStoppingStateResponse

`VizierService.CheckTrialEarlyStoppingState` 的回應訊息。

| Fields ||
|---|---|
| `should_stop` | `bool` 若 Trial 應停止，則為 True。 |

## Checkpoint

描述機器學習模型版本的檢查點。

| Fields ||
|---|---|
| `checkpoint_id` | `string` 檢查點的 ID。 |
| `epoch` | `int64` 檢查點的 epoch。 |
| `step` | `int64` 檢查點的 step。 |

## Chunk

用於存放位元組編碼資料（例如影片影格、音訊取樣或完整的二進位／文字資料）的容器。

| Fields ||
|---|---|
| `mime_type` | `string` 必填。區塊資料的 MIME 類型。完整清單請見 <https://www.iana.org/assignments/media-types/media-types.xhtml>。 |
| `data` | `bytes` 必填。區塊中的資料。 |
| `metadata` | `Metadata` 選填。 與酬載中資料相關聯的中繼資料。 |

## Citation

一段生成內容的引用。

| Fields ||
|---|---|
| `start_index` | `int32` 僅供輸出。引用在內容中的起始索引。 |
| `end_index` | `int32` 僅供輸出。引用在內容中的結束索引。 |
| `uri` | `string` 僅供輸出。引用來源的 URI。 |
| `title` | `string` 僅供輸出。引用來源的標題。 |
| `license` | `string` 僅供輸出。引用來源的授權。 |
| `publication_date` | `Date` 僅供輸出。引用來源的發佈日期。 |

## CitationMetadata

適用於一段生成內容的引用集合。

| Fields ||
|---|---|
| `citations[]` | `Citation` 僅供輸出。內容的引用清單。 |

## Claim

從輸入文字中擷取、且有事實支持的主張。

| Fields ||
|---|---|
| `fact_indexes[]` | `int32` 支持此主張的事實索引。 |
| `start_index` | `int32` 主張在輸入文字中開始的索引（包含該位置）。 |
| `end_index` | `int32` 主張在輸入文字中結束的索引（不含該位置）。 |
| `score` | `float` 此次佐證的信心分數。 |

## ClientConnectionConfig

套用於端點的設定（例如推論逾時）。

| Fields ||
|---|---|
| `inference_timeout` | `Duration` 可自訂的線上預測請求逾時。 |

## CodeExecutionResult

執行 `ExecutableCode` 的結果。

僅在使用 `CodeExecution` 工具時才會產生。

| Fields ||
|---|---|
| `outcome` | `Outcome` 必填。程式碼執行的結果。 |
| `output` | `string` 選填。程式碼執行成功時包含 stdout，否則包含 stderr 或其他說明。 |
| `id` | `string` 選填。 此結果所對應 `ExecutableCode` 部分的識別碼。只有在對應的 `ExecutableCode` 有 ID 時才會填入。 |

## Outcome

程式碼執行可能結果的列舉。

| Enums ||
|---|---|
| `OUTCOME_UNSPECIFIED` | 未指定狀態。不應使用此值。 |
| `OUTCOME_OK` | 程式碼執行已順利完成。`output` 包含 stdout（如果有的話）。 |
| `OUTCOME_FAILED` | 程式碼執行失敗。`output` 包含 stderr 與 stdout（如果有的話）。 |
| `OUTCOME_DEADLINE_EXCEEDED` | 程式碼執行時間過長，已遭到取消。可能會有部分的 `output`，也可能沒有。 |

## CoherenceInput

coherence 指標的輸入。

| Fields ||
|---|---|
| `metric_spec` | `CoherenceSpec` 必填。 coherence score 指標的規格。 |
| `instance` | `CoherenceInstance` 必填。 Coherence 執行個體。 |

## CoherenceInstance

coherence 執行個體的規格。

| Fields ||
|---|---|
| `prediction` | `string` 必填。 受評模型的輸出。 |

## CoherenceResult

coherence 結果的規格。

| Fields ||
|---|---|
| `explanation` | `string` 僅供輸出。coherence 分數的說明。 |
| `score` | `float` 僅供輸出。Coherence 分數。 |
| `confidence` | `float` 僅供輸出。coherence 分數的信賴度。 |

## CoherenceSpec

coherence score 指標的規格。

| Fields ||
|---|---|
| `version` | `int32` 選填。 要用於評估的版本。 |

## ColabImage

執行階段的 Colab 映像。

| Fields ||
|---|---|
| `release_name` | `string` 選填。NotebookRuntime Colab 映像檔的版本名稱，例如 "py310"。如果未指定，預設為最新版本。 |
| `description` | `string` 僅供輸出。由系統填入的指定 colab 映像檔版本的易讀說明。範例："Python 3.10"、"Latest - current Python 3.11" |

## CometInput

Comet 指標的輸入。

| Fields ||
|---|---|
| `metric_spec` | `CometSpec` 必填。 comet 指標的規格。 |
| `instance` | `CometInstance` 必填。 Comet 執行個體。 |

## CometInstance

Comet 執行個體的規格——用於評估的欄位取決於 Comet 版本。

| Fields ||
|---|---|
| `prediction` | `string` 必填。 受評模型的輸出。 |
| `reference` | `string` 選填。 用來與預測結果比較的標準答案。 |
| `source` | `string` 選填。 原始語言的來源文字。 |

## CometResult

Comet 結果的規格——使用規格中指定的版本，計算指定執行個體的 Comet 分數。

| Fields ||
|---|---|
| `score` | `float` 僅供輸出。Comet 分數。範圍取決於版本。 |

## CometSpec

Comet 指標的規格。

| Fields ||
|---|---|
| `source_language` | `string` 選填。 BCP-47 格式的來源語言。 |
| `target_language` | `string` 選填。 BCP-47 格式的目標語言。涵蓋預測結果與參照。 |
| `version` | `CometVersion` 必填。 要用於評估的版本。 |

## CometVersion

Comet 版本選項。

| Enums ||
|---|---|
| `COMET_VERSION_UNSPECIFIED` | Comet 版本未指定。 |
| `COMET_22_SRC_REF` | Comet 22，適用於翻譯＋來源＋參照（source-reference-combined）。 |

## CompleteTrialRequest

`VizierService.CompleteTrial` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。Trial 的名稱。格式： `projects/{project}/locations/{location}/studies/{study}/trials/{trial}` |
| `final_measurement` | `Measurement` 選填。 若有提供，它將用作已完成 Trial 的 final_measurement；否則，服務會自動選取先前回報的量測結果作為 final-measurement |
| `trial_infeasible` | `bool` 選填。 若無法使用指定的 Parameter 執行 Trial，且 final_measurement 將被忽略，則為 True。 |
| `infeasible_reason` | `string` 選填。 以人類可讀格式說明 Trial 為何不可行的原因。 僅當 `trial_infeasible` 為 true 時才應提供此項。 |

## CompletionStats

批次處理多個實體（例如 DataItems 或結構化資料列）的成功與錯誤統計資料。

| Fields ||
|---|---|
| `successful_count` | `int64` 僅供輸出。已成功處理的實體數量。 |
| `failed_count` | `int64` 僅供輸出。遇到任何錯誤的實體數量。 |
| `incomplete_count` | `int64` 僅供輸出。當遇到足夠多的錯誤時，作業、管線或作業可能會整體失敗。以下為尚未完成處理（無論是成功或失敗狀態）的實體數量。若數量未知（例如，作業在收集到實體總數之前即失敗），則設為 -1。 |
| `successful_forecast_point_count` | `int64` 僅供輸出。預測模型產生的成功預測點數量。僅供預測批次預測使用。 |

## ComputationBasedMetricSpec

以運算為基礎之指標的規格。

| Fields ||
|---|---|
| `type` | `ComputationBasedMetricType` 必填。以運算為基礎之指標的類型。 |
| `parameters` | `Struct` 選填。 用於指標的參數對應表，例如 {"rouge_type": "rougeL"}。 |

## ComputationBasedMetricType

以運算為基礎之指標的類型。

| Enums ||
|---|---|
| `COMPUTATION_BASED_METRIC_TYPE_UNSPECIFIED` | 未指定以運算為基礎之指標的類型。 |
| `EXACT_MATCH` | 完全比對指標。 |
| `BLEU` | BLEU 指標。 |
| `ROUGE` | ROUGE 指標。 |

## ComputeTokensRequest

ComputeTokens RPC 呼叫的請求訊息。

| Fields ||
|---|---|
| `endpoint` | `string` 必填。要求取得 token 與 token ID 清單的 Endpoint 名稱。 |
| `instances[]` | `Value` 選填。作為 token 運算 API 呼叫輸入的執行個體。結構與文字模型的預測結構相同，即使是非文字模型，例如聊天模型或 Codey 模型。 |
| `model` | `string` 選填。要求提供預測服務的發布者模型名稱。格式：projects/{project}/locations/{location}/publishers/\*/models/\* |
| `contents[]` | `Content` 選填。輸入內容。 |

## ComputeTokensResponse

ComputeTokens RPC 呼叫的回應訊息。

| Fields ||
|---|---|
| `tokens_info[]` | `TokensInfo` 輸入的 token 資訊清單。ComputeTokensRequest 可能包含多個執行個體，每個執行個體各有一個提示詞。我們也需要為具有多個執行個體的請求傳回 token 資訊清單。 |

## ContainerRegistryDestination

容器映像檔的 Artifact Registry 位置。

| Fields ||
|---|---|
| `output_uri` | `string` 必填。 容器映像的 Artifact Registry URI。 目前僅支援 Google Artifact Registry。 可接受的形式： - Google Artifact Registry 路徑。 例如：`gcr.io/projectId/imageName:tag`。 - Artifact Registry 路徑。 例如：`us-central1-docker.pkg.dev/projectId/repoName/imageName:tag`。 若未指定標籤，將使用 "latest" 作為預設標籤。 |

## ContainerSpec

容器的規格。

| Fields ||
|---|---|
| `image_uri` | `string` 必要。要在每個工作站複本上執行的 Artifact Registry 容器映像檔 URI。 |
| `command[]` | `string` 容器啟動時要叫用的命令。提供時會覆寫 Dockerfile 中的 entrypoint 指示。 |
| `args[]` | `string` 啟動容器時要傳遞的引數。 |
| `env[]` | `EnvVar` 要傳遞給容器的環境變數。上限為 100 個。 |

## Content

訊息的結構化資料內容。

`Content` 訊息包含 `role` 欄位（指出內容的產生者）與 `parts` 欄位（包含訊息的多部分資料）。

| Fields ||
|---|---|
| `role` | `string` 選填。內容的產生者。必須是 'user' 或 'model'。如果未設定，服務預設會使用 'user'。 |
| `parts[]` | `Part` 必填。組成單一訊息的 `Part` 物件清單。訊息的各部分可以有不同的 MIME 類型。`Content` 訊息至少必須有一個 `Part`。 |

## ContentMap

指標提示範本中預留位置與模型輸入內容的對應。

| Fields ||
|---|---|
| `values` | ``map<string, `Contents`>`` 選填。 預留位置與內容的對應。 |

## Contents

重複的 Content 型別。

| Fields ||
|---|---|
| `contents[]` | `Content` 選填。 重複的內容。 |

## Context

一般 Context 的執行個體。

| Fields ||
|---|---|
| `name` | `string` 不可變更。Context 的資源名稱。 |
| `display_name` | `string` 使用者提供的 Context 顯示名稱。長度最多可為 128 個 Unicode 字元。 |
| `etag` | `string` 用於執行一致讀取-修改-寫入更新的 eTag。若未設定，會進行盲目「覆寫」更新。 |
| `labels` | `map<string, string>` 用於整理 Context 的使用者定義中繼資料標籤。 標籤鍵與值不得超過 64 個字元（Unicode 碼點），且只能包含小寫字母、數字、底線與連字號。 允許使用國際字元。 一個 Context 最多可關聯 64 個使用者標籤（系統標籤不計）。 |
| `create_time` | `Timestamp` 僅供輸出。 此 Context 建立時的時間戳記。 |
| `update_time` | `Timestamp` 僅供輸出。 此 Context 上次更新時的時間戳記。 |
| `parent_contexts[]` | `string` 僅供輸出。此 Context 的父系 Context 資源名稱清單。一個 Context 最多可有 10 個 parent_contexts。 |
| `schema_title` | `string` 描述中繼資料的結構描述標題。結構描述標題與版本應已在先前的 Create Schema 呼叫中註冊。兩者會一併做為唯一識別碼，用於識別本機中繼資料存放區中的結構描述。 |
| `schema_version` | `string` 要使用的 schema_name 中結構描述版本。結構描述標題與版本應已在先前的 Create Schema 呼叫中註冊。兩者會一併做為唯一識別碼，用於識別本機中繼資料存放區中的結構描述。 |
| `metadata` | `Struct` Context 的屬性。頂層中繼資料索引鍵的前後空格將會被修剪。此欄位的容量不得超過 200KB。 |
| `description` | `string` Context 的描述 |

## ContextWindowCompressionConfig

啟用上下文視窗壓縮 -- 管理模型上下文視窗的機制，使其不超過指定長度。

| Fields ||
|---|---|
| Union field `compression_mechanism`。上下文視窗壓縮機制。 `compression_mechanism` 只能是下列其中之一： ||
| `sliding_window` | `SlidingWindow` 滑動視窗壓縮機制。 |
| `trigger_tokens` | `int64` 觸發上下文視窗壓縮機制的 token 數量（在執行回合之前）。 這也可用作延遲/品質的調整參數。 較短的視窗可能執行得更快。 若未設定，將使用模型上下文視窗的 80%，保留 20% 給下一個使用者請求/模型回應。 |

## SlidingWindow

上下文視窗將會被截斷，只保留其後綴。 上下文視窗一律會在使用者角色回合的開始處截斷。 系統指令與 `BidiGenerateContentSetup.prefix_turns` 不會受到滑動視窗機制影響，它們一律會保留在上下文視窗的開頭。

| Fields ||
|---|---|
| `target_tokens` | `int64` 工作階段縮減目標 -- 我們應保留多少 token。 視窗縮短作業會有一些延遲成本，因此我們應避免在每個回合執行它。 應為 \< trigger_tokens。 若未設定，則假設為 trigger_tokens/2。 |

## CopyModelOperationMetadata

`ModelService.CopyModel` 作業的詳細資料。

| Fields ||
|---|---|
| `generic_metadata` | `GenericOperationMetadata` 作業中繼資料的共通部分。 |

## CopyModelRequest

`ModelService.CopyModel` 的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。要將 Model 複製到的 Location 資源名稱。格式：`projects/{project}/locations/{location}` |
| `source_model` | `string` 必填。要複製的 Model 資源名稱。該 Model 必須位於同一個 Project。格式：`projects/{project}/locations/{location}/models/{model}` |
| `encryption_spec` | `EncryptionSpec` 客戶管理的加密金鑰選項。若設定此欄位，Model 複本會使用提供的加密金鑰進行加密。 |
| `custom_service_account` | `string` 選填。 用於執行複製模型的使用者提供自訂服務帳戶。 若為空，將使用 [Agent Platform Service Agent](https://cloud.google.com/vertex-ai/docs/general/access-control#service-agents) 存取上傳模型所需的資源。 此帳戶必須屬於模型複製到的目標專案（亦即此請求的 `parent` 欄位中所指定的專案），且在來源專案中具有 Agent Platform Service Agent 角色。 複製 Model 的使用者須對此服務帳戶具備 `iam.serviceAccounts.actAs` 權限。 |
| Union field `destination_model`。如果這兩個欄位都未設定，就會使用產生的 ID 建立新的 Model。 `destination_model` 只能是下列其中之一： ||
| `model_id` | `string` 選填。 將 source_model 複製到以此 ID 建立的新 Model。 此 ID 將成為模型資源名稱的最後一個元件。 此值最長可為 63 個字元，有效字元為 `[a-z0-9_-]`。 第一個字元不得為數字或連字號。 |
| `parent_model` | `string` 選填。 指定此欄位，將 source_model 複製到此現有 Model 作為新版本。 格式：`projects/{project}/locations/{location}/models/{model}` |

## CopyModelResponse

`ModelService.CopyModel` 作業的回應訊息。

| Fields ||
|---|---|
| `model` | `string` 已複製的 Model 資源名稱。格式：`projects/{project}/locations/{location}/models/{model}` |
| `model_version_id` | `string` 僅供輸出。 所複製模型的版本 ID。 |

## CorpusStatus

RagCorpus 狀態。

| Fields ||
|---|---|
| `state` | `State` 僅供輸出。 RagCorpus 生命週期狀態。 |
| `error_status` | `string` 僅供輸出。 僅在 `state` 欄位為 ERROR 時出現。 |

## State

RagCorpus 生命週期狀態。

| Enums ||
|---|---|
| `UNKNOWN` | 此狀態不應發生。 |
| `INITIALIZED` | RagCorpus 資源項目已初始化，但尚未完成驗證。 |
| `ACTIVE` | RagCorpus 已成功佈建，可開始提供服務。 |
| `ERROR` | RagCorpus 處於問題狀態。詳情請參閱 `error_message` 欄位。 |

## CorroborateContentRequest

CorroborateContent 的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。 要佐證文字的 Location 資源名稱。使用者必須具備在專案中進行呼叫的權限。格式：`projects/{project}/locations/{location}`。 |
| `facts[]` | `Fact` 選填。 用於產生文字的事實，也可用於佐證該文字。 |
| `parameters` | `Parameters` 選填。 可依每個請求設定以覆寫預設設定的參數。 |
| `content` | `Content` 選填。 要佐證的輸入內容，目前僅支援文字格式。 |

## Parameters

可依每個請求覆寫的參數。

| Fields ||
|---|---|
| `citation_threshold` | `double` 選填。 僅回傳引用分數大於此閾值的主張。 |

## CorroborateContentResponse

CorroborateContent 的回應訊息。

| Fields ||
|---|---|
| `claims[]` | `Claim` 從輸入內容中擷取的主張，以及支持這些主張的事實。 |
| `corroboration_score` | `float` 佐證內容的信心分數。 值為 \[0,1\]，其中 1 代表最高信心。 |

## CountTokensRequest

\[PredictionService.CountTokens\]\[\] 的請求訊息。

| Fields ||
|---|---|
| `endpoint` | `string` 必填。要求執行 token 計數的 Endpoint 名稱。格式：`projects/{project}/locations/{location}/endpoints/{endpoint}` |
| `model` | `string` 選填。要求提供預測服務的發布者模型名稱。格式：`projects/{project}/locations/{location}/publishers/*/models/*` |
| `instances[]` | `Value` 選填。作為 token 計數呼叫輸入的執行個體。結構與基礎模型的預測結構相同。 |
| `contents[]` | `Content` 選填。輸入內容。 |
| `tools[]` | `Tool` 選填。模型可用來產生下一個回應的 `Tools` 清單。`Tool` 是一段程式碼，可讓系統與外部系統互動，以執行動作或一組動作，這些動作超出模型的知識與範圍。 |
| `system_instruction` | `Content` 選填。使用者為模型提供的系統指示。注意：各部分中僅應使用文字，且每個部分中的內容將位於獨立的段落中。 |
| `generation_config` | `GenerationConfig` 選填。模型將用來產生回應的產生設定。 |

## CountTokensResponse

\[PredictionService.CountTokens\]\[\] 的回應訊息。

| Fields ||
|---|---|
| `total_tokens` | `int32` 請求中所有執行個體計數的 token 總數。 |
| `total_billable_characters` | `int32` 請求中所有執行個體計數的計費字元總數。 |
| `prompt_tokens_details[]` | `ModalityTokenCount` 僅供輸出。請求輸入中已處理的模態清單。 |

## CreateArtifactRequest

`MetadataService.CreateArtifact` 的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。要在其中建立 Artifact 的 MetadataStore 資源名稱。格式：`projects/{project}/locations/{location}/metadataStores/{metadatastore}` |
| `artifact` | `Artifact` 必填。 要建立的 Artifact。 |
| `artifact_id` | `string` 資源名稱中 {artifact} 的部分，格式為：`projects/{project}/locations/{location}/metadataStores/{metadatastore}/artifacts/{artifact}` 若未提供，Artifact 的 ID 將是由服務產生的 UUID。 長度必須為 4 到 128 個字元。 有效字元為 `/[a-z][0-9]-/`。 在父項 MetadataStore 中的所有 Artifact 之間必須唯一。 （否則請求將失敗並傳回 ALREADY_EXISTS，或者若呼叫者無法檢視既有的 Artifact，則傳回 PERMISSION_DENIED。） |

## CreateBatchPredictionJobRequest

`JobService.CreateBatchPredictionJob` 的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。要在其中建立 BatchPredictionJob 的 Location 資源名稱。格式：`projects/{project}/locations/{location}` |
| `batch_prediction_job` | `BatchPredictionJob` 必填。 要建立的 BatchPredictionJob。 |

## CreateCachedContentRequest

`GenAiCacheService.CreateCachedContent` 的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。將建立快取內容的父項資源 |
| `cached_content` | `CachedContent` 必填。 要建立的快取內容 |

## CreateContextRequest

`MetadataService.CreateContext` 的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。要在其中建立 Context 的 MetadataStore 資源名稱。格式：`projects/{project}/locations/{location}/metadataStores/{metadatastore}` |
| `context` | `Context` 必填。 要建立的 Context。 |
| `context_id` | `string` 資源名稱中 {context} 的部分，格式為：`projects/{project}/locations/{location}/metadataStores/{metadatastore}/contexts/{context}`。 若未提供，Context 的 ID 將是由服務產生的 UUID。 長度必須為 4 到 128 個字元。 有效字元為 `/[a-z][0-9]-/`。 在父項 MetadataStore 中的所有 Context 之間必須唯一。 （否則請求將失敗並傳回 ALREADY_EXISTS，或者若呼叫者無法檢視既有的 Context，則傳回 PERMISSION_DENIED。） |

## CreateCustomJobRequest

`JobService.CreateCustomJob` 的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。要在其中建立自訂作業的位置資源名稱。格式：`projects/{project}/locations/{location}` |
| `custom_job` | `CustomJob` 必填。 要建立的 CustomJob。 |

## CreateDatasetOperationMetadata

`DatasetService.CreateDataset` 的執行階段作業資訊。

| Fields ||
|---|---|
| `generic_metadata` | `GenericOperationMetadata` 作業的一般資訊。 |

## CreateDatasetRequest

`DatasetService.CreateDataset` 的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。要在其中建立 Dataset 的 Location 資源名稱。格式：`projects/{project}/locations/{location}` |
| `dataset` | `Dataset` 必填。要建立的 Dataset。 |

## CreateDatasetVersionOperationMetadata

`DatasetService.CreateDatasetVersion` 的執行階段作業資訊。

| Fields ||
|---|---|
| `generic_metadata` | `GenericOperationMetadata` 作業中繼資料的共通部分。 |

## CreateDatasetVersionRequest

`DatasetService.CreateDatasetVersion` 的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。資料集資源的名稱。格式：`projects/{project}/locations/{location}/datasets/{dataset}` |
| `dataset_version` | `DatasetVersion` 必填。 要建立的版本。 與原始 Dataset 相同的 CMEK 政策將套用至資料集版本。 因此這裡我們不需要在這裡指定 EncryptionSpecType。 |

## CreateDeploymentResourcePoolOperationMetadata

CreateDeploymentResourcePool 方法的執行階段作業資訊。

| Fields ||
|---|---|
| `generic_metadata` | `GenericOperationMetadata` 作業的一般資訊。 |

## CreateDeploymentResourcePoolRequest

CreateDeploymentResourcePool 方法的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。此 DeploymentResourcePool 將在其中建立的上層 Location 資源。格式：`projects/{project}/locations/{location}` |
| `deployment_resource_pool` | `DeploymentResourcePool` 必填。要建立的 DeploymentResourcePool。 |
| `deployment_resource_pool_id` | `string` 必填。 要用於 DeploymentResourcePool 的 ID，它將成為 DeploymentResourcePool 資源名稱的最後一個元件。 長度上限為 63 個字元，有效字元為 `/^[a-z]([a-z0-9-]{0,61}[a-z0-9])?$/`。 |

## CreateEndpointOperationMetadata

`EndpointService.CreateEndpoint` 的執行階段作業資訊。

| Fields ||
|---|---|
| `generic_metadata` | `GenericOperationMetadata` 作業的一般資訊。 |
| `deployment_stage` | `DeploymentStage` 僅供輸出。模型的部署階段。僅在這個 CreateEndpoint 請求同時部署模型時才會填入。 |

## CreateEndpointRequest

`EndpointService.CreateEndpoint` 的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。要在其中建立 Endpoint 的 Location 資源名稱。格式：`projects/{project}/locations/{location}` |
| `endpoint` | `Endpoint` 必填。要建立的 Endpoint。 |
| `endpoint_id` | `string` 不可變更。要用於 Endpoint 的 ID，此 ID 會成為 Endpoint 資源名稱的最後一個組成部分。如果未提供，Agent Platform 會為此 ID 產生一個值。如果第一個字元是字母，此值最多可為 63 個字元，有效字元為 `[a-z0-9-]`。最後一個字元必須是字母或數字。如果第一個字元是數字，此值最多可為 9 個字元，有效字元為 `[0-9]`，且開頭不得為零。使用 HTTP/JSON 時，此欄位會根據查詢字串引數填入，例如 `?endpoint_id=12345`。這是未包含在 URI 或主體中之欄位的備援機制。 |

## CreateEntityTypeOperationMetadata

執行建立 EntityType 的作業詳細資訊。

| Fields ||
|---|---|
| `generic_metadata` | `GenericOperationMetadata` EntityType 的作業中繼資料。 |

## CreateEntityTypeRequest

`FeaturestoreService.CreateEntityType` 的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。要建立 EntityTypes 的 Featurestore 資源名稱。格式：`projects/{project}/locations/{location}/featurestores/{featurestore}` |
| `entity_type` | `EntityType` 要建立的 EntityType。 |
| `entity_type_id` | `string` 必填。 要用於 EntityType 的 ID，它將成為 EntityType 資源名稱的最後一個元件。 此值最多可為 60 個字元，有效字元為 `[a-z0-9_]`。 第一個字元不能是數字。 此值在 featurestore 內必須是唯一的。 |

## CreateExecutionRequest

`MetadataService.CreateExecution` 的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。要在其中建立 Execution 的 MetadataStore 資源名稱。格式：`projects/{project}/locations/{location}/metadataStores/{metadatastore}` |
| `execution` | `Execution` 必填。 要建立的 Execution。 |
| `execution_id` | `string` 資源名稱中 {execution} 的部分，格式為：`projects/{project}/locations/{location}/metadataStores/{metadatastore}/executions/{execution}` 若未提供，Execution 的 ID 將是由服務產生的 UUID。 長度必須為 4 到 128 個字元。 有效字元為 `/[a-z][0-9]-/`。 在父項 MetadataStore 中的所有 Execution 之間必須唯一。 （否則請求將失敗並傳回 ALREADY_EXISTS，或者若呼叫者無法檢視既有的 Execution，則傳回 PERMISSION_DENIED。） |

## CreateFeatureGroupOperationMetadata

執行建立 FeatureGroup 的作業詳細資訊。

| Fields ||
|---|---|
| `generic_metadata` | `GenericOperationMetadata` FeatureGroup 的作業中繼資料。 |

## CreateFeatureGroupRequest

`FeatureRegistryService.CreateFeatureGroup` 的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。要在其中建立 FeatureGroup 的 Location 資源名稱。格式：`projects/{project}/locations/{location}` |
| `feature_group` | `FeatureGroup` 必填。 要建立的 FeatureGroup。 |
| `feature_group_id` | `string` 必填。 要用於此 FeatureGroup 的 ID，它將成為 FeatureGroup 資源名稱的最後一個元件。 此值最多可達 128 個字元，有效字元為 `[a-z0-9_]`。 第一個字元不能是數字。 此值在專案與位置內必須是唯一的。 |

## CreateFeatureOnlineStoreOperationMetadata

執行建立 FeatureOnlineStore 的作業詳細資訊。

| Fields ||
|---|---|
| `generic_metadata` | `GenericOperationMetadata` FeatureOnlineStore 的作業中繼資料。 |

## CreateFeatureOnlineStoreRequest

`FeatureOnlineStoreAdminService.CreateFeatureOnlineStore` 的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。要在其中建立 FeatureOnlineStore 的 Location 資源名稱。格式：`projects/{project}/locations/{location}` |
| `feature_online_store` | `FeatureOnlineStore` 必填。 要建立的 FeatureOnlineStore。 |
| `feature_online_store_id` | `string` 必填。 要用於此 FeatureOnlineStore 的 ID，它將成為 FeatureOnlineStore 資源名稱的最後一個元件。 此值最多可為 60 個字元，有效字元為 `[a-z0-9_]`。 第一個字元不能是數字。 此值在專案與位置內必須是唯一的。 |

## CreateFeatureOperationMetadata

執行建立特徵之作業的詳細資料。

| Fields ||
|---|---|
| `generic_metadata` | `GenericOperationMetadata` Feature 的作業中繼資料。 |

## CreateFeatureRequest

`FeaturestoreService.CreateFeature` 的請求訊息。 `FeatureRegistryService.CreateFeature` 的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。 要建立 Feature 的 EntityType 或 FeatureGroup 資源名稱。 以 entity_type 作為父項的格式：`projects/{project}/locations/{location}/featurestores/{featurestore}/entityTypes/{entity_type}` 以 feature_group 作為父項的格式：`projects/{project}/locations/{location}/featureGroups/{feature_group}` |
| `feature` | `Feature` 必填。 要建立的 Feature。 |
| `feature_id` | `string` 必填。 要用於 Feature 的 ID，它將成為 Feature 資源名稱的最後一個元件。 此值最多可達 128 個字元，有效字元為 `[a-z0-9_]`。 第一個字元不能是數字。 此值在 EntityType／FeatureGroup 內必須是唯一的。 |

## CreateFeatureViewOperationMetadata

執行建立 FeatureView 的作業詳細資訊。

| Fields ||
|---|---|
| `generic_metadata` | `GenericOperationMetadata` 建立 FeatureView 的作業中繼資料。 |

## CreateFeatureViewRequest

`FeatureOnlineStoreAdminService.CreateFeatureView` 的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。 要建立 FeatureView 的 FeatureOnlineStore 資源名稱。 格式：`projects/{project}/locations/{location}/featureOnlineStores/{feature_online_store}` |
| `feature_view` | `FeatureView` 必填。 要建立的 FeatureView。 |
| `feature_view_id` | `string` 必填。 要用於 FeatureView 的 ID，它將成為 FeatureView 資源名稱的最後一個元件。 此值最多可為 60 個字元，有效字元為 `[a-z0-9_]`。 第一個字元不能是數字。 此值在 FeatureOnlineStore 內必須是唯一的。 |
| `run_sync_immediately` | `bool` 不可變更。 若設為 true，無論是否已設定 `FeatureView.sync_config`，都會立即執行一次隨選同步。 |

## CreateFeaturestoreOperationMetadata

執行建立 Featurestore 的作業詳細資訊。

| Fields ||
|---|---|
| `generic_metadata` | `GenericOperationMetadata` Featurestore 的作業中繼資料。 |

## CreateFeaturestoreRequest

`FeaturestoreService.CreateFeaturestore` 的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。要建立 Featurestore 的位置資源名稱。格式：`projects/{project}/locations/{location}` |
| `featurestore` | `Featurestore` 必填。 要建立的 Featurestore。 |
| `featurestore_id` | `string` 必填。 要用於此 Featurestore 的 ID，它將成為 Featurestore 資源名稱的最後一個元件。 此值最多可為 60 個字元，有效字元為 `[a-z0-9_]`。 第一個字元不能是數字。 此值在專案與位置內必須是唯一的。 |

## CreateHyperparameterTuningJobRequest

`JobService.CreateHyperparameterTuningJob` 的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。要在其中建立 HyperparameterTuningJob 的 Location 資源名稱。格式：`projects/{project}/locations/{location}` |
| `hyperparameter_tuning_job` | `HyperparameterTuningJob` 必填。 要建立的 HyperparameterTuningJob。 |

## CreateIndexEndpointOperationMetadata

`IndexEndpointService.CreateIndexEndpoint` 的執行階段作業資訊。

| Fields ||
|---|---|
| `generic_metadata` | `GenericOperationMetadata` 作業的一般資訊。 |

## CreateIndexEndpointRequest

`IndexEndpointService.CreateIndexEndpoint` 的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。要在其中建立 IndexEndpoint 的 Location 資源名稱。格式：`projects/{project}/locations/{location}` |
| `index_endpoint` | `IndexEndpoint` 必填。 要建立的 IndexEndpoint。 |

## CreateIndexOperationMetadata

`IndexService.CreateIndex` 的執行階段作業資訊。

| Fields ||
|---|---|
| `generic_metadata` | `GenericOperationMetadata` 作業的一般資訊。 |
| `nearest_neighbor_search_operation_metadata` | `NearestNeighborSearchOperationMetadata` 與 Matching Engine 索引作業相關的作業中繼資料。 |

## CreateIndexRequest

`IndexService.CreateIndex` 的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。要在其中建立 Index 的 Location 資源名稱。格式：`projects/{project}/locations/{location}` |
| `index` | `Index` 必填。 要建立的 Index。 |

## CreateMetadataSchemaRequest

`MetadataService.CreateMetadataSchema` 的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。要在其中建立 MetadataSchema 的 MetadataStore 資源名稱。格式：`projects/{project}/locations/{location}/metadataStores/{metadatastore}` |
| `metadata_schema` | `MetadataSchema` 必填。 要建立的 MetadataSchema。 |
| `metadata_schema_id` | `string` 資源名稱中 {metadata_schema} 的部分，格式為：`projects/{project}/locations/{location}/metadataStores/{metadatastore}/metadataSchemas/{metadataschema}` 若未提供，MetadataStore 的 ID 將是由服務產生的 UUID。 長度必須為 4 到 128 個字元。 有效字元為 `/[a-z][0-9]-/`。 在父項 Location 中的所有 MetadataSchema 之間必須唯一。 （否則請求將失敗並傳回 ALREADY_EXISTS，或者若呼叫者無法檢視既有的 MetadataSchema，則傳回 PERMISSION_DENIED。） |

## CreateMetadataStoreOperationMetadata

執行 `MetadataService.CreateMetadataStore` 之作業的詳細資料。

| Fields ||
|---|---|
| `generic_metadata` | `GenericOperationMetadata` 建立 MetadataStore 的作業中繼資料。 |

## CreateMetadataStoreRequest

`MetadataService.CreateMetadataStore` 的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。要在其中建立 MetadataStore 的 Location 資源名稱。格式：`projects/{project}/locations/{location}/` |
| `metadata_store` | `MetadataStore` 必填。 要建立的 MetadataStore。 |
| `metadata_store_id` | `string` 資源名稱中 {metadatastore} 的部分，格式為：`projects/{project}/locations/{location}/metadataStores/{metadatastore}` 若未提供，MetadataStore 的 ID 將是由服務產生的 UUID。 長度必須為 4 到 128 個字元。 有效字元為 `/[a-z][0-9]-/`。 在父項 Location 中的所有 MetadataStore 之間必須唯一。 （否則請求將失敗並傳回 ALREADY_EXISTS，或者若呼叫者無法檢視既有的 MetadataStore，則傳回 PERMISSION_DENIED。） |

## CreateModelDeploymentMonitoringJobRequest

`JobService.CreateModelDeploymentMonitoringJob` 的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。ModelDeploymentMonitoringJob 的上層。格式：`projects/{project}/locations/{location}` |
| `model_deployment_monitoring_job` | `ModelDeploymentMonitoringJob` 必填。 要建立的 ModelDeploymentMonitoringJob |

## CreateNasJobRequest

`JobService.CreateNasJob` 的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。要在其中建立 NasJob 的 Location 資源名稱。格式：`projects/{project}/locations/{location}` |
| `nas_job` | `NasJob` 必填。 要建立的 NasJob。 |

## CreateNotebookExecutionJobOperationMetadata

`NotebookService.CreateNotebookExecutionJob` 的中繼資料資訊。

| Fields ||
|---|---|
| `generic_metadata` | `GenericOperationMetadata` 作業的一般資訊。 |
| `progress_message` | `string` 人類可讀的訊息，顯示 NotebookRuntime 的中間進度詳細資訊。 |

## CreateNotebookExecutionJobRequest

\[NotebookService.CreateNotebookExecutionJob\] 的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。用於建立 NotebookExecutionJob 的 Location 資源名稱。格式：`projects/{project}/locations/{location}` |
| `notebook_execution_job` | `NotebookExecutionJob` 必填。要建立的 NotebookExecutionJob。 |
| `notebook_execution_job_id` | `string` 選填。使用者為 NotebookExecutionJob 指定的 ID。 |

## CreateNotebookRuntimeTemplateOperationMetadata

`NotebookService.CreateNotebookRuntimeTemplate` 的中繼資料資訊。

| Fields ||
|---|---|
| `generic_metadata` | `GenericOperationMetadata` 作業的一般資訊。 |

## CreateNotebookRuntimeTemplateRequest

`NotebookService.CreateNotebookRuntimeTemplate` 的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。要在其中建立 NotebookRuntimeTemplate 的 Location 資源名稱。格式：`projects/{project}/locations/{location}` |
| `notebook_runtime_template` | `NotebookRuntimeTemplate` 必填。要建立的 NotebookRuntimeTemplate。 |
| `notebook_runtime_template_id` | `string` 選填。使用者指定的筆記本執行階段範本 ID。 |

## CreatePersistentResourceOperationMetadata

執行建立 PersistentResource 的作業詳細資訊。

| Fields ||
|---|---|
| `generic_metadata` | `GenericOperationMetadata` PersistentResource 的作業中繼資料。 |
| `progress_message` | `string` 建立 LRO 的進度訊息 |

## CreatePersistentResourceRequest

`PersistentResourceService.CreatePersistentResource` 的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。要在其中建立 PersistentResource 的 Location 資源名稱。格式：`projects/{project}/locations/{location}` |
| `persistent_resource` | `PersistentResource` 必填。 要建立的 PersistentResource。 |
| `persistent_resource_id` | `string` 必填。 要用於 PersistentResource 的 ID，它將成為 PersistentResource 資源名稱的最後一個元件。 長度上限為 63 個字元，有效字元為 `/^[a-z]([a-z0-9-]{0,61}[a-z0-9])?$/`。 |

## CreatePipelineJobRequest

`PipelineService.CreatePipelineJob` 的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。要建立 PipelineJob 的 Location 資源名稱。格式：`projects/{project}/locations/{location}` |
| `pipeline_job` | `PipelineJob` 必填。要建立的 PipelineJob。 |
| `pipeline_job_id` | `string` 要供 PipelineJob 使用的 ID，將成為 PipelineJob 名稱的最後一個組成部分。若未提供，系統會自動產生 ID。此值應少於 128 個字元，有效字元為 `/[a-z][0-9]-/`。 |

## CreateRagCorpusOperationMetadata

`VertexRagDataService.CreateRagCorpus` 的執行階段作業資訊。

| Fields ||
|---|---|
| `generic_metadata` | `GenericOperationMetadata` 作業的一般資訊。 |

## CreateRagCorpusRequest

`VertexRagDataService.CreateRagCorpus` 的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。要在其中建立 RagCorpus 的 Location 資源名稱。格式： `projects/{project}/locations/{location}` |
| `rag_corpus` | `RagCorpus` 必填。要建立的 RagCorpus。 |

## CreateReasoningEngineOperationMetadata

`ReasoningEngineService.CreateReasoningEngine` 作業的詳細資料。

| Fields ||
|---|---|
| `generic_metadata` | `GenericOperationMetadata` 作業中繼資料的共通部分。 |

## CreateReasoningEngineRequest

`ReasoningEngineService.CreateReasoningEngine` 的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。要在其中建立 ReasoningEngine 的 Location 資源名稱。格式：`projects/{project}/locations/{location}` |
| `reasoning_engine` | `ReasoningEngine` 必填。 要建立的 ReasoningEngine。 |

## CreateRegistryFeatureOperationMetadata

執行建立 FeatureGroup 的作業詳細資訊。

| Fields ||
|---|---|
| `generic_metadata` | `GenericOperationMetadata` Feature 的作業中繼資料。 |

## CreateSandboxEnvironmentOperationMetadata

與 \[SandboxEnvironmentService.CreateSandboxEnvironment\] 作業相關的中繼資料。

| Fields ||
|---|---|
| `generic_metadata` | `GenericOperationMetadata` 作業中繼資料的共通部分。 |

## CreateSandboxEnvironmentRequest

`SandboxEnvironmentService.CreateSandboxEnvironment` 的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。 要在其中建立 SandboxEnvironment 的推理引擎資源名稱。 格式：`projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}`。 |
| `sandbox_environment` | `SandboxEnvironment` 必填。 要建立的 SandboxEnvironment。 |

## CreateSandboxEnvironmentTemplateOperationMetadata

與 \[SandboxEnvironmentService.CreateSandboxEnvironmentTemplate\] 作業相關的中繼資料。

| Fields ||
|---|---|
| `generic_metadata` | `GenericOperationMetadata` 作業中繼資料的共通部分。 |

## CreateSandboxEnvironmentTemplateRequest

`SandboxEnvironmentService.CreateSandboxEnvironmentTemplate` 的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。 要在其中建立 SandboxEnvironmentTemplate 的推理引擎資源名稱。 格式：`projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}`。 |
| `sandbox_environment_template` | `SandboxEnvironmentTemplate` 必填。 要建立的 SandboxEnvironmentTemplate。 |

## CreateScheduleRequest

`ScheduleService.CreateSchedule` 的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。要在其中建立 Schedule 的 Location 資源名稱。格式：`projects/{project}/locations/{location}` |
| `schedule` | `Schedule` 必填。要建立的 Schedule。 |

## CreateSemanticGovernancePolicyOperationMetadata

`SemanticGovernancePolicyService.CreateSemanticGovernancePolicy` 的執行階段作業中繼資料。

| Fields ||
|---|---|
| `generic_metadata` | `GenericOperationMetadata` 作業中繼資料的共通部分。 |

## CreateSemanticGovernancePolicyRequest

SemanticGovernancePolicyService.CreateSemanticGovernancePolicy 的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。要建立 SemanticGovernancePolicy 的 Location 資源名稱。格式：`projects/{project}/locations/{location}` |
| `semantic_governance_policy` | `SemanticGovernancePolicy` 必填。 要建立的 SemanticGovernancePolicy。 |
| `semantic_governance_policy_id` | `string` 必填。 要用於 SemanticGovernancePolicy 的 ID，這將成為 SemanticGovernancePolicy 資源名稱的最後一個元件。 此值最多可達 63 個字元，有效字元為 `[a-z0-9-]`。 第一個字元不得為數字或連字號。 最後一個字元必須是字母或數字。 |

## CreateServingProfileOperationMetadata

`ServingProfileService.CreateServingProfile` 的執行階段作業中繼資料。

| Fields ||
|---|---|
| `generic_metadata` | `GenericOperationMetadata` 僅供輸出。Agent Platform 的標準作業中繼資料。 |

## CreateServingProfileRequest

`ServingProfileService.CreateServingProfile` 的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。要在其中建立 ServingProfile 的 Location 資源名稱。格式：`projects/{project}/locations/{location}` |
| `serving_profile` | `ServingProfile` 必填。 要建立的 ServingProfile。 |
| `serving_profile_id` | `string` 必填。 要用於 ServingProfile 的 ID，這將成為 ServingProfile 資源名稱的最後一個元件。 此值應為 1 到 63 個字元，有效字元為 `^[a-z]([a-z0-9-]{0,61}[a-z0-9])?$`。 |

## CreateSessionOperationMetadata

與 `SessionService.CreateSession` 作業相關的中繼資料。

| Fields ||
|---|---|
| `generic_metadata` | `GenericOperationMetadata` 作業中繼資料的共通部分。 |

## CreateSessionRequest

`SessionService.CreateSession` 的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。 要在其中建立工作階段的位置資源名稱。 格式：`projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}` |
| `session` | `Session` 必填。 要建立的工作階段。 |
| `session_id` | `string` 選填。 要用於工作階段的使用者定義 ID，這將成為工作階段資源名稱的最後一個元件。 若未提供，Agent Platform 會為此 ID 產生一個值。 此值最多可達 63 個字元，有效字元為 `[a-z0-9-]`。 第一個與最後一個字元必須是字母或數字。 建議使用至少包含一個字母的 ID。 僅由數字組成的 ID，在原始工作階段永久刪除之前無法由新的工作階段重複使用；永久刪除會在您刪除工作階段後一段時間才發生。 包含字母的 ID 在工作階段刪除後即可立即再次使用。 |

## CreateSpecialistPoolOperationMetadata

`SpecialistPoolService.CreateSpecialistPool` 的執行階段作業資訊。

| Fields ||
|---|---|
| `generic_metadata` | `GenericOperationMetadata` 作業的一般資訊。 |

## CreateSpecialistPoolRequest

`SpecialistPoolService.CreateSpecialistPool` 的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。新建 SpecialistPool 的父項專案名稱。格式為 `projects/{project}/locations/{location}`。 |
| `specialist_pool` | `SpecialistPool` 必填。 要建立的 SpecialistPool。 |

## CreateStudyRequest

`VizierService.CreateStudy` 的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。要在其中建立自訂作業的位置資源名稱。格式：`projects/{project}/locations/{location}` |
| `study` | `Study` 必填。 用來建立 Study 的 Study 設定。 |

## CreateTensorboardExperimentRequest

`TensorboardService.CreateTensorboardExperiment` 的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。要在其中建立 TensorboardExperiment 的 Tensorboard 資源名稱。格式：`projects/{project}/locations/{location}/tensorboards/{tensorboard}` |
| `tensorboard_experiment` | `TensorboardExperiment` 要建立的 TensorboardExperiment。 |
| `tensorboard_experiment_id` | `string` 必填。 要用於 Tensorboard 實驗的 ID，這將成為 Tensorboard 實驗資源名稱的最後一個元件。 此值應為 1-128 個字元，有效字元為 `/[a-z][0-9]-/`。 |

## CreateTensorboardOperationMetadata

執行建立 Tensorboard 的作業詳細資訊。

| Fields ||
|---|---|
| `generic_metadata` | `GenericOperationMetadata` Tensorboard 的作業中繼資料。 |

## CreateTensorboardRequest

`TensorboardService.CreateTensorboard` 的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。要在其中建立 Tensorboard 的 Location 資源名稱。格式：`projects/{project}/locations/{location}` |
| `tensorboard` | `Tensorboard` 必填。 要建立的 Tensorboard。 |

## CreateTensorboardRunRequest

`TensorboardService.CreateTensorboardRun` 的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。要建立 TensorboardRun 的 TensorboardExperiment 資源名稱。格式：`projects/{project}/locations/{location}/tensorboards/{tensorboard}/experiments/{experiment}` |
| `tensorboard_run` | `TensorboardRun` 必填。要建立的 TensorboardRun。 |
| `tensorboard_run_id` | `string` 必填。 要用於 Tensorboard 執行的 ID，這將成為 Tensorboard 執行資源名稱的最後一個元件。 此值應為 1-128 個字元，有效字元為 `/[a-z][0-9]-/`。 |

## CreateTensorboardTimeSeriesRequest

`TensorboardService.CreateTensorboardTimeSeries` 的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。要在其中建立 TensorboardTimeSeries 的 TensorboardRun 資源名稱。格式：`projects/{project}/locations/{location}/tensorboards/{tensorboard}/experiments/{experiment}/runs/{run}` |
| `tensorboard_time_series_id` | `string` 選填。 要用於 TensorboardTimeSeries 的使用者指定唯一 ID，這將成為 TensorboardTimeSeries 資源名稱的最後一個元件。 此值應符合「\[a-z0-9\]\[a-z0-9-\]{0, 127}」 |
| `tensorboard_time_series` | `TensorboardTimeSeries` 必填。要建立的 TensorboardTimeSeries。 |

## CreateTrainingPipelineRequest

`PipelineService.CreateTrainingPipeline` 的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。要在其中建立 TrainingPipeline 的 Location 資源名稱。格式： `projects/{project}/locations/{location}` |
| `training_pipeline` | `TrainingPipeline` 必填。 要建立的 TrainingPipeline。 |

## CreateTrialRequest

`VizierService.CreateTrial` 的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。要在其中建立 Trial 的 Study 資源名稱。格式：`projects/{project}/locations/{location}/studies/{study}` |
| `trial` | `Trial` 必填。 要建立的 Trial。 |

## CreateTuningJobRequest

`GenAiTuningService.CreateTuningJob` 的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。要在其中建立微調工作的位置的資源名稱。格式：`projects/{project}/locations/{location}` |
| `tuning_job` | `TuningJob` 必填。 要建立的調校作業。 |

## CsvDestination

CSV 輸出內容的儲存詳細資訊。

| Fields ||
|---|---|
| `gcs_destination` | `GcsDestination` 必填。Google Cloud Storage 位置。 |

## CsvSource

CSV 輸入內容的儲存詳細資料。

| Fields ||
|---|---|
| `gcs_source` | `GcsSource` 必填。Google Cloud Storage 位置。 |

## CustomJob

代表執行自訂工作負載（例如 Docker 容器或 Python 套件）的作業。自訂作業可以有多個工作站池，每個工作站池可以有自己的機器與輸入規格。自訂作業一旦進入終端狀態（失敗或成功），就會被清理。

| Fields ||
|---|---|
| `name` | `string` 僅供輸出。自訂作業的資源名稱。 |
| `display_name` | `string` 必填。自訂作業的顯示名稱。名稱長度最多可達 128 個字元，可由任何 UTF-8 字元組成。 |
| `job_spec` | `CustomJobSpec` 必填。作業規格。 |
| `state` | `JobState` 僅供輸出。作業的詳細狀態。 |
| `create_time` | `Timestamp` 僅供輸出。 CustomJob 建立時的時間。 |
| `start_time` | `Timestamp` 僅供輸出。 CustomJob 首次進入 `JOB_STATE_RUNNING` 狀態的時間。 |
| `end_time` | `Timestamp` 僅供輸出。 CustomJob 進入下列任一狀態的時間：`JOB_STATE_SUCCEEDED`、`JOB_STATE_FAILED`、`JOB_STATE_CANCELLED`。 |
| `update_time` | `Timestamp` 僅供輸出。 CustomJob 最近一次更新的時間。 |
| `error` | `Status` 僅供輸出。只有在作業狀態為 `JOB_STATE_FAILED` 或 `JOB_STATE_CANCELLED` 時才會填入。 |
| `labels` | `map<string, string>` 用於整理自訂作業的使用者定義中繼資料標籤。 標籤鍵與值不得超過 64 個字元（Unicode 碼點），且只能包含小寫字母、數字、底線與連字號。 允許使用國際字元。 如需更多資訊與標籤範例，請參閱 <https://goo.gl/xmQnxf>。 |
| `encryption_spec` | `EncryptionSpec` 自訂作業的客戶自管加密金鑰選項。如果已設定此項目，則自訂作業建立的所有資源都會使用提供的加密金鑰進行加密。 |
| `web_access_uris` | `map<string, string>` 僅供輸出。 用於存取[互動式殼層](https://cloud.google.com/vertex-ai/docs/training/monitor-debug-interactive-shell)的 URI（每一個訓練節點一個 URI）。 僅當 `job_spec.enable_web_access` 為 `true` 時可用。 鍵是訓練作業中每個節點的名稱；例如，主要節點為 `workerpool0-0`，第二個工作站池的第一個節點為 `workerpool1-0`，第二個工作站池的第二個節點為 `workerpool1-1`。 值是每個節點互動式殼層的 URI。 |
| `satisfies_pzs` | `bool` 僅供輸出。保留供日後使用。 |
| `satisfies_pzi` | `bool` 僅供輸出。保留供日後使用。 |

## CustomJobSpec

代表 CustomJob 的規格。

| Fields ||
|---|---|
| `persistent_resource_id` | `string` 選填。 要在相同專案與位置中執行之 PersistentResource 的 ID。若指定此項，作業將在 PersistentResource 持有的現有機器上執行，而不是在隨需的短暫機器上執行。 作業上的網路與 CMEK 設定應與 PersistentResource 上的設定一致，否則作業將遭到拒絕。 |
| `worker_pool_specs[]` | `WorkerPoolSpec` 必填。工作站集區的規格，包含機器類型與 Docker 映像檔。除第一個工作站集區外，其餘皆為選填，可提供空值略過。 |
| `scheduling` | `Scheduling` CustomJob 的排程選項。 |
| `service_account` | `string` 指定工作負載執行身分帳戶的服務帳戶。 提交作業的使用者必須對此執行身分帳戶具備 act-as 權限。 若未指定，則使用 CustomJob 所屬專案的 [Agent Platform Custom Code Service Agent](https://cloud.google.com/vertex-ai/docs/general/access-control#service-agents)。 |
| `network` | `string` 選填。 作業應與之對等互連的 Compute Engine [網路](https://docs.cloud.google.com/compute/docs/networks-and-firewalls#networks) 完整名稱。 例如：`projects/12345/global/networks/myVPC`。 [格式](https://docs.cloud.google.com/compute/docs/reference/rest/v1/networks/insert.md.txt) 的形式為 `projects/{project}/global/networks/{network}`。 其中 {project} 是專案編號，例如 `12345`，而 {network} 是網路名稱。 若要指定此欄位，您必須已[為 Agent Platform 設定 VPC 網路對等互連](https://cloud.google.com/vertex-ai/docs/general/vpc-peering)。若未指定此欄位，作業不會與任何網路對等互連。 |
| `reserved_ip_ranges[]` | `string` 選填。 此作業可使用的 VPC 網路下保留 IP 範圍名稱清單。 若設定，我們會將作業部署在所提供 IP 範圍內。 否則，作業將部署到所提供 VPC 網路下的任何 IP 範圍。 範例：\['vertex-ai-ip-range'\]。 |
| `psc_interface_config` | `PscInterfaceConfig` 選填。CustomJob 的 PSC-I 設定。 |
| `base_output_directory` | `GcsDestination` 用來儲存此 CustomJob 或 HyperparameterTuningJob 輸出的 Cloud Storage 位置。 對於 HyperparameterTuningJob，支援 Trial 的每個子 CustomJob 的 baseOutputDirectory 會設為其父 HyperparameterTuningJob baseOutputDirectory 下名為 `id` 的子目錄。 設定此欄位時，下列 Agent Platform 環境變數將傳遞至容器或 Python 模組：對於 CustomJob：- AIP_MODEL_DIR = `<base_output_directory>/model/` - AIP_CHECKPOINT_DIR = `<base_output_directory>/checkpoints/` - AIP_TENSORBOARD_LOG_DIR = `<base_output_directory>/logs/` 對於支援 HyperparameterTuningJob 中 Trial 的 CustomJob：- AIP_MODEL_DIR = `<base_output_directory>/<trial_id>/model/` - AIP_CHECKPOINT_DIR = `<base_output_directory>/<trial_id>/checkpoints/` - AIP_TENSORBOARD_LOG_DIR = `<base_output_directory>/<trial_id>/logs/` |
| `protected_artifact_location_id` | `string` 儲存受保護構件的位置 ID。例如 us-central1。 僅當此位置與 CustomJob 位置不同時填入。 支援的位置清單：<https://cloud.google.com/vertex-ai/docs/general/locations> |
| `tensorboard` | `string` 選填。 此 CustomJob 將上傳 Tensorboard 記錄檔的 Agent Platform `Tensorboard` 資源名稱。 格式：`projects/{project}/locations/{location}/tensorboards/{tensorboard}` |
| `enable_web_access` | `bool` 選填。 您是否要讓 Agent Platform 對訓練容器啟用[互動式 Shell 存取](https://cloud.google.com/vertex-ai/docs/training/monitor-debug-interactive-shell)。 若設為 `true`，您可以在 `CustomJob.web_access_uris` 或 `Trial.web_access_uris`（位於 `HyperparameterTuningJob.trials` 內）所提供的 URI 存取互動式 Shell。 |
| `enable_dashboard_access` | `bool` 選填。 您是否要讓 Agent Platform 啟用對訓練主容器中自訂儀表板的存取。 若設為 `true`，您可以在 `CustomJob.web_access_uris` 或 `Trial.web_access_uris`（位於 `HyperparameterTuningJob.trials` 內）所提供的 URI 存取儀表板。 |
| `experiment` | `string` 選填。與此作業相關聯的實驗。格式：`projects/{project}/locations/{location}/metadataStores/{metadataStores}/contexts/{experiment-name}` |
| `experiment_run` | `string` 選填。與此作業相關聯的實驗執行。格式：`projects/{project}/locations/{location}/metadataStores/{metadataStores}/contexts/{experiment-name}-{experiment-run-name}` |
| `models[]` | `string` 選填。 要為其產生構件 URI 對應的 Model 資源名稱。 僅適用於部分 Google 提供的自訂作業。 格式：`projects/{project}/locations/{location}/models/{model}` 若要擷取模型的特定版本，也請提供版本 ID 或版本別名。 範例：`projects/{project}/locations/{location}/models/{model}@2` 或 `projects/{project}/locations/{location}/models/{model}@golden` 若未指定版本 ID 或別名，將傳回「default」版本。 「default」版本別名會為模型的第一個版本建立，之後可移至其他版本。 只會有一個預設版本。 |

## CustomOutput

自訂輸出的規格。

| Fields ||
|---|---|
| Union field `custom_output`。自訂輸出。 `custom_output` 只能是下列其中之一： ||
| `raw_outputs` | `RawOutput` 僅供輸出。 原始輸出字串清單。 |

## CustomOutputFormatConfig

自訂輸出格式設定的規格。

| Fields ||
|---|---|
| Union field `custom_output_format_config`。自訂輸出格式設定。 `custom_output_format_config` 只能是下列其中之一： ||
| `return_raw_output` | `bool` 選填。 是否傳回原始輸出。 |

## DataItem

Dataset 中的一筆資料。可以是圖片、影片、文件或純文字。

| Fields ||
|---|---|
| `name` | `string` 僅供輸出。DataItem 的資源名稱。 |
| `create_time` | `Timestamp` 僅供輸出。 此 DataItem 建立時的時間戳記。 |
| `update_time` | `Timestamp` 僅供輸出。 此 DataItem 上次更新時的時間戳記。 |
| `labels` | `map<string, string>` 選填。 用來組織 DataItem 的使用者定義中繼資料標籤。 標籤鍵與值不得超過 64 個字元（Unicode 碼點），且只能包含小寫字母、數字、底線與連字號。 允許使用國際字元。 單一 DataItem 最多可關聯 64 個使用者標籤（系統標籤除外）。 如需更多資訊與標籤範例，請參閱 <https://goo.gl/xmQnxf>。 系統保留的標籤鍵以 "aiplatform.googleapis.com/" 為前綴，且不可變更。 |
| `payload` | `Value` 必填。 DataItem 所代表的資料（例如圖片或文字片段）。 酬載的結構定義會儲存在父項 Dataset 的 `metadata schema's` dataItemSchemaUri 欄位中。 |
| `etag` | `string` 選填。用於執行一致的讀取-修改-寫入更新。若未設定，會發生盲目「覆寫」更新。 |
| `satisfies_pzs` | `bool` 僅供輸出。保留供日後使用。 |
| `satisfies_pzi` | `bool` 僅供輸出。保留供日後使用。 |

## DataItemView

單一 DataItem 及其 Annotation 的容器。

| Fields ||
|---|---|
| `data_item` | `DataItem` 該 DataItem。 |
| `annotations[]` | `Annotation` DataItem 上的 Annotations。 若 DataItem 應傳回的 Annotations 太多，此欄位將依請求中的 annotations_limit 截斷。 若是如此，has_truncated_annotations 會設為 true。 |
| `has_truncated_annotations` | `bool` 若且唯若 Annotations 欄位已被截斷，則為 true。 若此 DataItem 符合請求的 annotation_filter 的 Annotations 數量超過 annotations_limit 允許傳回的數量，就會發生此情況。 請注意，若因欄位遮罩而未傳回 Annotations 欄位，則無論有多少 Annotations，此欄位都不會設為 true。 |

## Dataset

DataItem 及其 Annotation 的集合。

| Fields ||
|---|---|
| `name` | `string` 僅供輸出。識別碼。Dataset 的資源名稱。格式：`projects/{project}/locations/{location}/datasets/{dataset}` |
| `display_name` | `string` 必填。使用者自訂的 Dataset 名稱。名稱長度最多可為 128 個字元，可包含任何 UTF-8 字元。 |
| `description` | `string` Dataset 的描述。 |
| `metadata_schema_uri` | `string` 必填。指向存放於 Google Cloud Storage 的 YAML 檔案，其中描述 Dataset 的其他資訊。結構描述定義為 OpenAPI 3.0.2 Schema 物件。可在此使用的結構描述檔案位於 gs://google-cloud-aiplatform/schema/dataset/metadata/。 |
| `metadata` | `Value` 必填。關於 Dataset 的其他資訊。 |
| `data_item_count` | `int64` 僅供輸出。此 Dataset 中的 DataItem 數量。僅適用於非結構化 Dataset。 |
| `create_time` | `Timestamp` 僅供輸出。 此 Dataset 建立時的時間戳記。 |
| `update_time` | `Timestamp` 僅供輸出。 此 Dataset 上次更新時的時間戳記。 |
| `etag` | `string` 用於執行一致的讀取-修改-寫入更新。如果未設定，將進行盲目「覆寫」更新。 |
| `labels` | `map<string, string>` 用於組織 Datasets 的使用者定義中繼資料標籤。 標籤鍵與值不得超過 64 個字元（Unicode 碼點），且只能包含小寫字母、數字、底線與連字號。 允許使用國際字元。 一個 Dataset 最多只能關聯 64 個使用者標籤（系統標籤不列入計算）。 如需更多資訊與標籤範例，請參閱 <https://goo.gl/xmQnxf>。 系統保留的標籤鍵以 "aiplatform.googleapis.com/" 為前綴，且不可變更。 每個 Dataset 都有下列系統標籤：- 「aiplatform.googleapis.com/dataset_metadata_schema」：僅供輸出，其值為 `metadata_schema's` 的標題。 |
| `saved_queries[]` | `SavedQuery` 屬於 Dataset 的所有 SavedQuery 都會在 List/Get Dataset 回應中傳回。annotation_specs 欄位不會填入，僅供 UI 使用的情況例外，該情況只會使用 `annotation_spec_count`。在 CreateDataset 請求中，若設定此欄位，會一併建立一個 SavedQuery；CreateDatasetRequest 中最多可設定一個 SavedQuery。SavedQuery 不應包含任何 AnnotationSpec。 |
| `encryption_spec` | `EncryptionSpec` Dataset 的客戶代管加密金鑰規格。若有設定，此 Dataset 及其所有子資源都會受到此金鑰保護。 |
| `metadata_artifact` | `string` 僅供輸出。建立 Dataset 時在 MetadataStore 中建立的 Artifact 資源名稱。Artifact 資源名稱模式為 `projects/{project}/locations/{location}/metadataStores/{metadata_store}/artifacts/{artifact}`。 |
| `model_reference` | `string` 選填。資料集上次使用的公開基礎模型參照。僅針對提示詞資料集設定。 |
| `satisfies_pzs` | `bool` 僅供輸出。保留供日後使用。 |
| `satisfies_pzi` | `bool` 僅供輸出。保留供日後使用。 |

## DatasetVersion

描述資料集版本。

| Fields ||
|---|---|
| `name` | `string` 僅供輸出。 識別碼。 DatasetVersion 的資源名稱。 格式：`projects/{project}/locations/{location}/datasets/{dataset}/datasetVersions/{dataset_version}` |
| `create_time` | `Timestamp` 僅供輸出。 此 DatasetVersion 建立時的時間戳記。 |
| `update_time` | `Timestamp` 僅供輸出。 此 DatasetVersion 上次更新時的時間戳記。 |
| `etag` | `string` 用於執行一致的讀取-修改-寫入更新。如果未設定，將進行盲目「覆寫」更新。 |
| `big_query_dataset_name` | `string` 僅供輸出。 關聯的 BigQuery 資料集名稱。 |
| `display_name` | `string` DatasetVersion 的使用者定義名稱。名稱最多可為 128 個字元，且可由任何 UTF-8 字元組成。 |
| `metadata` | `Value` 必填。僅供輸出。關於 DatasetVersion 的額外資訊。 |
| `model_reference` | `string` 僅供輸出。資料集版本上次使用的公開基礎模型的參照。僅針對提示資料集版本設定。 |
| `satisfies_pzs` | `bool` 僅供輸出。保留供日後使用。 |
| `satisfies_pzi` | `bool` 僅供輸出。保留供日後使用。 |

## DedicatedResources

專屬於 DeployedModel 或 DeployedIndex 的資源說明，這類資源需要較高程度的手動設定。

| Fields ||
|---|---|
| `machine_spec` | `MachineSpec` 必填。不可變更。正在使用的單一機器的規格。 |
| `min_replica_count` | `int32` 必填。不可變更。一定會部署的機器副本最小數量。此值必須大於或等於 1。如果流量增加，系統可能會動態部署更多副本；流量減少時，其中一些額外副本可能會被釋放。 |
| `max_replica_count` | `int32` 不可變更。 當流量增加時，可部署的最大副本數。 若要求的值太大，部署會發生錯誤；但若部署成功，則保證可擴充至該副本數（服務中斷除外）。 若流量增加超過其最大副本可處理的量，部分流量將被捨棄。 若未提供此值，將使用 `min_replica_count` 作為預設值。 此欄位的值會影響 Agent Platform CPU 與 GPU 配額的計費。 具體而言，您將依（max_replica_count \* 所選機器類型中的核心數）與（max_replica_count \* 所選機器類型中每個副本的 GPU 數）計費。 |
| `required_replica_count` | `int32` 選填。部署成功所需的可用副本數量。只有在需要部分部署／變更時，才需要此欄位。如果設定此欄位，部署／變更作業會在 available_replica_count 達到 required_replica_count 後成功，其餘副本會重試。如果未設定，預設的 required_replica_count 為 min_replica_count。 |
| `autoscaling_metric_specs[]` | `AutoscalingMetricSpec` 不可變更。覆寫資源使用率指標（CPU 使用率、加速器工作週期等）目標值（如果未設定，預設為 60）的指標規格。每個指標最多允許一個項目。如果 `machine_spec.accelerator_count` 大於 0，自動擴充會同時依據 CPU 使用率和加速器工作週期指標進行：任一指標超過目標值時擴充，兩個指標都低於目標值時縮減。兩個指標的預設目標值皆為 60。如果 `machine_spec.accelerator_count` 為 0，自動擴充只會依據 CPU 使用率指標進行，如果未明確設定，預設目標值為 60。例如，在線上預測的情況下，如果您想將目標 CPU 使用率覆寫為 80，應將 `autoscaling_metric_specs.metric_name` 設為 `aiplatform.googleapis.com/prediction/online/cpu/utilization`，並將 `autoscaling_metric_specs.target` 設為 `80`。 |
| `spot` | `bool` 選填。如果為 true，請在 [Spot VM](https://cloud.google.com/kubernetes-engine/docs/concepts/spot-vms) 上排程部署工作負載。 |

## DeleteArtifactRequest

`MetadataService.DeleteArtifact` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。要刪除的 Artifact 資源名稱。格式：`projects/{project}/locations/{location}/metadataStores/{metadatastore}/artifacts/{artifact}` |
| `etag` | `string` 選用。要刪除的 Artifact 的 etag。若提供此值，必須與伺服器的 etag 相符。否則，請求將失敗並傳回 FAILED_PRECONDITION。 |

## DeleteBatchPredictionJobRequest

`JobService.DeleteBatchPredictionJob` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。 要刪除的 BatchPredictionJob 資源名稱。 格式：`projects/{project}/locations/{location}/batchPredictionJobs/{batch_prediction_job}` |

## DeleteCachedContentRequest

`GenAiCacheService.DeleteCachedContent` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。參照快取內容的資源名稱 |

## DeleteContextRequest

`MetadataService.DeleteContext` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。要刪除的 Context 資源名稱。格式：`projects/{project}/locations/{location}/metadataStores/{metadatastore}/contexts/{context}` |
| `force` | `bool` 強制刪除語意目前尚未定義。使用者不應使用此欄位。 |
| `etag` | `string` 選填。要刪除的 Context 的 etag。若提供此值，必須與伺服器的 etag 相符。否則，請求將失敗並傳回 FAILED_PRECONDITION。 |

## DeleteCustomJobRequest

`JobService.DeleteCustomJob` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。 要刪除的 CustomJob 資源名稱。 格式：`projects/{project}/locations/{location}/customJobs/{custom_job}` |

## DeleteDatasetRequest

`DatasetService.DeleteDataset` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。要刪除的資料集資源名稱。格式：`projects/{project}/locations/{location}/datasets/{dataset}` |

## DeleteDatasetVersionRequest

`DatasetService.DeleteDatasetVersion` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。 要刪除的 Dataset 版本資源名稱。 格式：`projects/{project}/locations/{location}/datasets/{dataset}/datasetVersions/{dataset_version}` |

## DeleteDeploymentResourcePoolRequest

DeleteDeploymentResourcePool 方法的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。 要刪除的 DeploymentResourcePool 名稱。 格式：`projects/{project}/locations/{location}/deploymentResourcePools/{deployment_resource_pool}` |

## DeleteEndpointRequest

`EndpointService.DeleteEndpoint` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。要刪除的 Endpoint 資源名稱。格式：`projects/{project}/locations/{location}/endpoints/{endpoint}` |

## DeleteEntityTypeRequest

`FeaturestoreService.DeleteEntityType` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。 要刪除的 EntityType 名稱。 格式：`projects/{project}/locations/{location}/featurestores/{featurestore}/entityTypes/{entity_type}` |
| `force` | `bool` 若設為 true，也會刪除此 EntityType 的所有 Feature。（否則，只有在 EntityType 沒有 Feature 時，請求才會成功。） |

## DeleteExecutionRequest

`MetadataService.DeleteExecution` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。要刪除的 Execution 資源名稱。格式：`projects/{project}/locations/{location}/metadataStores/{metadatastore}/executions/{execution}` |
| `etag` | `string` 選填。要刪除的 Execution 的 etag。若提供此值，必須與伺服器的 etag 相符。否則，請求將失敗並傳回 FAILED_PRECONDITION。 |

## DeleteFeatureGroupRequest

`FeatureRegistryService.DeleteFeatureGroup` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。 要刪除的 FeatureGroup 名稱。 格式：`projects/{project}/locations/{location}/featureGroups/{feature_group}` |
| `force` | `bool` 若設為 true，這個 FeatureGroup 下的所有特徵也會一併刪除。（否則，只有在 FeatureGroup 沒有任何特徵時，請求才會生效。） |

## DeleteFeatureOnlineStoreRequest

`FeatureOnlineStoreAdminService.DeleteFeatureOnlineStore` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。 要刪除的 FeatureOnlineStore 名稱。 格式：`projects/{project}/locations/{location}/featureOnlineStores/{feature_online_store}` |
| `force` | `bool` 如果設為 true，此 FeatureOnlineStore 的所有 FeatureView 與 Feature 也會一併刪除。（否則，只有在 FeatureOnlineStore 沒有 FeatureView 的情況下，請求才會生效。） |

## DeleteFeatureRequest

`FeaturestoreService.DeleteFeature` 的請求訊息。 `FeatureRegistryService.DeleteFeature` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。 要刪除的特徵名稱。 格式：`projects/{project}/locations/{location}/featurestores/{featurestore}/entityTypes/{entity_type}/features/{feature}` `projects/{project}/locations/{location}/featureGroups/{feature_group}/features/{feature}` |

## DeleteFeatureValuesOperationMetadata

刪除特徵值的作業詳細資料。

| Fields ||
|---|---|
| `generic_metadata` | `GenericOperationMetadata` Featurestore 刪除特徵值的作業中繼資料。 |

## DeleteFeatureValuesRequest

`FeaturestoreService.DeleteFeatureValues` 的請求訊息。

| Fields ||
|---|---|
| `entity_type` | `string` 必填。彙整要刪除其值的 Feature 的 EntityType 之資源名稱。格式：`projects/{project}/locations/{location}/featurestores/{featurestore}/entityTypes/{entityType}` |
| Union field `DeleteOption`。定義用於選取要刪除之特徵值的選項。 `DeleteOption` 只能是下列其中之一： ||
| `select_entity` | `SelectEntity` 藉由指定實體來選取要刪除的特徵值。 |
| `select_time_range_and_feature` | `SelectTimeRangeAndFeature` 透過指定時間範圍與特徵來選取要刪除的特徵值。 |

## SelectEntity

用於選取實體的訊息。 若選取了實體 ID，則對應至該實體 ID 的所有特徵值都會被刪除，包括 entityId。

| Fields ||
|---|---|
| `entity_id_selector` | `EntityIdSelector` 必填。用於選取要從 EntityType 刪除其值的實體 ID 之特徵值的選取器。 |

## SelectTimeRangeAndFeature

用於選取時間範圍與特徵的訊息。 所選特徵在包含端點的時間範圍內產生的值將被刪除。 使用此選項會從指定時間範圍內的指定特徵 ID 中永久刪除特徵值。 這可能包含來自線上儲存空間的資料。 如果您想保留線上儲存空間中任何已刪除的歷史資料，必須重新匯入該資料。

| Fields ||
|---|---|
| `time_range` | `Interval` 必填。選取在半包含式時間範圍內產生的特徵。時間範圍下限包含、上限不包含。 |
| `feature_selector` | `FeatureSelector` 必填。用於選取要從 EntityType 刪除哪些特徵值的選取器。 |
| `skip_online_storage_delete` | `bool` 如果設定，資料將不會從線上儲存空間刪除。當時間範圍早於線上儲存空間中的資料時，將此值設為 true 可讓刪除作業對線上服務沒有影響。 |

## DeleteFeatureValuesResponse

`FeaturestoreService.DeleteFeatureValues` 的回應訊息。

| Fields ||
|---|---|
| Union field `response`。根據請求中指定的刪除選項而定的回應 `response` 只能是下列其中之一： ||
| `select_entity` | `SelectEntity` 針對指定要刪除之實體的請求所做的回應 |
| `select_time_range_and_feature` | `SelectTimeRangeAndFeature` 針對指定時間範圍與特徵的請求的回應 |

## SelectEntity

如果請求使用 SelectEntity 選項時的回應訊息。

| Fields ||
|---|---|
| `offline_storage_deleted_entity_row_count` | `int64` 離線儲存空間中已刪除的實體列數。 每一列對應到一個實體 ID 與一個時間戳記的組合。 一個實體 ID 在離線儲存空間中可以有多個資料列。 |
| `online_storage_deleted_entity_count` | `int64` 線上儲存空間中已刪除的實體數。 每個實體 ID 對應到一個實體。 |

## SelectTimeRangeAndFeature

如果請求使用 SelectTimeRangeAndFeature 選項時的回應訊息。

| Fields ||
|---|---|
| `impacted_feature_count` | `int64` 受到影響的特徵或資料欄數量。這個數量與請求中的特徵數量相同。 |
| `offline_storage_modified_entity_row_count` | `int64` 離線儲存空間中已修改的實體列數。 每一列對應到一個實體 ID 與一個時間戳記的組合。 一個實體 ID 在離線儲存空間中可以有多個資料列。 在每一列中，只會刪除請求中指定的特徵。 |
| `online_storage_modified_entity_count` | `int64` 線上儲存空間中已修改的實體數。 每個實體 ID 對應到一個實體。 在每個實體中，只會刪除請求中指定的特徵。 |

## DeleteFeatureViewRequest

`FeatureOnlineStoreAdminService.DeleteFeatureView` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。 要刪除的 FeatureView 名稱。 格式：`projects/{project}/locations/{location}/featureOnlineStores/{feature_online_store}/featureViews/{feature_view}` |

## DeleteFeaturestoreRequest

`FeaturestoreService.DeleteFeaturestore` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。要刪除的 Featurestore 名稱。格式：`projects/{project}/locations/{location}/featurestores/{featurestore}` |
| `force` | `bool` 若設為 true，這個 Featurestore 的任何 EntityTypes 和 Features 也會一併刪除。（否則，僅在 Featurestore 沒有 EntityTypes 時，請求才會成功。） |

## DeleteHyperparameterTuningJobRequest

`JobService.DeleteHyperparameterTuningJob` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。 要刪除的 HyperparameterTuningJob 資源名稱。 格式：`projects/{project}/locations/{location}/hyperparameterTuningJobs/{hyperparameter_tuning_job}` |

## DeleteIndexEndpointRequest

`IndexEndpointService.DeleteIndexEndpoint` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。 要刪除的 IndexEndpoint 資源名稱。 格式：`projects/{project}/locations/{location}/indexEndpoints/{index_endpoint}` |

## DeleteIndexRequest

`IndexService.DeleteIndex` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。要刪除的 Index 資源名稱。格式：`projects/{project}/locations/{location}/indexes/{index}` |

## DeleteMetadataStoreOperationMetadata

執行 `MetadataService.DeleteMetadataStore` 之作業的詳細資料。

| Fields ||
|---|---|
| `generic_metadata` | `GenericOperationMetadata` 刪除 MetadataStore 的作業中繼資料。 |

## DeleteMetadataStoreRequest

`MetadataService.DeleteMetadataStore` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。要刪除的 MetadataStore 資源名稱。格式：`projects/{project}/locations/{location}/metadataStores/{metadatastore}` |
| `force (deprecated)` | `bool` > [!WARNING] > 此項目已淘汰！ 已淘汰：欄位已不再支援。 |

## DeleteModelDeploymentMonitoringJobRequest

`JobService.DeleteModelDeploymentMonitoringJob` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。 要刪除的模型監控作業資源名稱。 格式：`projects/{project}/locations/{location}/modelDeploymentMonitoringJobs/{model_deployment_monitoring_job}` |

## DeleteModelRequest

`ModelService.DeleteModel` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。要刪除的 Model 資源名稱。格式：`projects/{project}/locations/{location}/models/{model}` |

## DeleteModelVersionRequest

`ModelService.DeleteModelVersion` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。 要刪除的模型版本名稱，且明確包含版本 ID。 範例：`projects/{project}/locations/{location}/models/{model}@1234` |

## DeleteNasJobRequest

`JobService.DeleteNasJob` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。 要刪除的 NasJob 資源名稱。 格式：`projects/{project}/locations/{location}/nasJobs/{nas_job}` |

## DeleteNotebookExecutionJobRequest

\[NotebookService.DeleteNotebookExecutionJob\] 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。要刪除的 NotebookExecutionJob 資源名稱。 |

## DeleteNotebookRuntimeRequest

`NotebookService.DeleteNotebookRuntime` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。要刪除的 NotebookRuntime 資源名稱。若 spanner 中沒有這樣的 NotebookRuntime，請直接擲出 NotFound 例外，而不要檢查名稱是否為有效的 NotebookRuntime 資源名稱格式。 |

## DeleteNotebookRuntimeTemplateRequest

`NotebookService.DeleteNotebookRuntimeTemplate` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。要刪除的 NotebookRuntimeTemplate 資源名稱。格式：`projects/{project}/locations/{location}/notebookRuntimeTemplates/{notebook_runtime_template}` |

## DeleteOperationMetadata

執行刪除任何實體的作業詳細資訊。

| Fields ||
|---|---|
| `generic_metadata` | `GenericOperationMetadata` 作業中繼資料的共通部分。 |

## DeletePersistentResourceRequest

`PersistentResourceService.DeletePersistentResource` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。 要刪除的 PersistentResource 名稱。 格式：`projects/{project}/locations/{location}/persistentResources/{persistent_resource}` |

## DeletePipelineJobRequest

`PipelineService.DeletePipelineJob` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。 要刪除的 PipelineJob 資源名稱。 格式：`projects/{project}/locations/{location}/pipelineJobs/{pipeline_job}` |

## DeleteRagCorpusRequest

`VertexRagDataService.DeleteRagCorpus` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。 要刪除的 RagCorpus 資源名稱。格式：`projects/{project}/locations/{location}/ragCorpora/{rag_corpus}` |
| `force` | `bool` 選填。若設為 true，此 RagCorpus 中的所有 RagFiles 也會一併刪除。否則，只有在 RagCorpus 沒有 RagFiles 時，請求才會生效。 |

## DeleteRagFileRequest

`VertexRagDataService.DeleteRagFile` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。 要刪除的 RagFile 資源名稱。 格式：`projects/{project}/locations/{location}/ragCorpora/{rag_corpus}/ragFiles/{rag_file}` |
| `force_delete` | `bool` 選填。 若設為 true，刪除期間由外部向量資料庫產生的任何錯誤都會被忽略。預設值為 false。 |

## DeleteReasoningEngineRequest

`ReasoningEngineService.DeleteReasoningEngine` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。 要刪除的 ReasoningEngine 資源名稱。 格式：`projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}` |
| `force` | `bool` 選填。若設為 true，這個推理引擎的子資源也會一併刪除。否則，當推理引擎尚有未刪除的子資源時，請求會失敗並傳回 FAILED_PRECONDITION 錯誤。 |

## DeleteResponseRequest

`PredictionService.DeleteResponse` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。要刪除的 Response 資源名稱。格式：`projects/{project}/locations/{location}/endpoints/{endpoint}/responses/{response}` |

## DeleteSandboxEnvironmentRequest

`SandboxEnvironmentService.DeleteSandboxEnvironment` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。 要刪除的 SandboxEnvironment 資源名稱。 格式：`projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}/sandboxEnvironments/{sandbox_environment}` |

## DeleteSandboxEnvironmentSnapshotRequest

`SandboxEnvironmentService.DeleteSandboxEnvironmentSnapshot` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。 要刪除的 SandboxEnvironmentSnapshot 資源名稱。 格式：`projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}/sandboxEnvironmentSnapshots/{sandbox_environment_snapshot}` |

## DeleteSandboxEnvironmentTemplateRequest

`SandboxEnvironmentService.DeleteSandboxEnvironmentTemplate` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。 要刪除的 SandboxEnvironmentTemplate 資源名稱。 格式：`projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}/sandboxEnvironmentTemplates/{sandbox_environment_template}` |

## DeleteSavedQueryRequest

`DatasetService.DeleteSavedQuery` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。 要刪除的 SavedQuery 資源名稱。 格式：`projects/{project}/locations/{location}/datasets/{dataset}/savedQueries/{saved_query}` |

## DeleteScheduleRequest

`ScheduleService.DeleteSchedule` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。要刪除的 Schedule 資源名稱。格式：`projects/{project}/locations/{location}/schedules/{schedule}` |

## DeleteSemanticGovernancePolicyOperationMetadata

`SemanticGovernancePolicyService.DeleteSemanticGovernancePolicy` 的執行階段作業中繼資料。

| Fields ||
|---|---|
| `generic_metadata` | `GenericOperationMetadata` 作業中繼資料的共通部分。 |

## DeleteSemanticGovernancePolicyRequest

SemanticGovernancePolicyService.DeleteSemanticGovernancePolicy 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。 要刪除的 SemanticGovernancePolicy 資源名稱。 格式：`projects/{project}/locations/{location}/semanticGovernancePolicies/{semantic_governance_policy}` |
| `etag` | `string` 選填。SemanticGovernancePolicy 的 etag。若有提供 etag，且與 SemanticGovernancePolicy 目前的 etag 不符，刪除作業將遭到封鎖，並傳回 ABORTED 錯誤。 |

## DeleteServingProfileRequest

`ServingProfileService.DeleteServingProfile` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。 要刪除的 ServingProfile 資源名稱。 格式：`projects/{project}/locations/{location}/servingProfiles/{serving_profile}` |

## DeleteSessionRequest

`SessionService.DeleteSession` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。 工作階段的資源名稱。 格式：`projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}/sessions/{session}` |

## DeleteSpecialistPoolRequest

`SpecialistPoolService.DeleteSpecialistPool` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。 要刪除的 SpecialistPool 資源名稱。 格式：`projects/{project}/locations/{location}/specialistPools/{specialist_pool}` |
| `force` | `bool` 如果設為 true，此 SpecialistPool 中的任何 specialist manager 也會一併刪除。（否則，只有在 SpecialistPool 沒有任何 specialist manager 時，請求才會生效。） |

## DeleteStudyRequest

`VizierService.DeleteStudy` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。要刪除的 Study 資源名稱。格式：`projects/{project}/locations/{location}/studies/{study}` |

## DeleteTensorboardExperimentRequest

`TensorboardService.DeleteTensorboardExperiment` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。要刪除的 TensorboardExperiment 名稱。格式：`projects/{project}/locations/{location}/tensorboards/{tensorboard}/experiments/{experiment}` |

## DeleteTensorboardRequest

`TensorboardService.DeleteTensorboard` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。要刪除的 Tensorboard 名稱。格式：`projects/{project}/locations/{location}/tensorboards/{tensorboard}` |

## DeleteTensorboardRunRequest

`TensorboardService.DeleteTensorboardRun` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。要刪除的 TensorboardRun 名稱。格式：`projects/{project}/locations/{location}/tensorboards/{tensorboard}/experiments/{experiment}/runs/{run}` |

## DeleteTensorboardTimeSeriesRequest

`TensorboardService.DeleteTensorboardTimeSeries` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。 要刪除的 TensorboardTimeSeries 名稱。 格式：`projects/{project}/locations/{location}/tensorboards/{tensorboard}/experiments/{experiment}/runs/{run}/timeSeries/{time_series}` |

## DeleteTrainingPipelineRequest

`PipelineService.DeleteTrainingPipeline` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。 要刪除的 TrainingPipeline 資源名稱。 格式：`projects/{project}/locations/{location}/trainingPipelines/{training_pipeline}` |

## DeleteTrialRequest

`VizierService.DeleteTrial` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。Trial 的名稱。格式： `projects/{project}/locations/{location}/studies/{study}/trials/{trial}` |

## DenoiserConfig

此類型沒有欄位。
降噪器的設定。

## DeployIndexOperationMetadata

`IndexEndpointService.DeployIndex` 的執行階段作業資訊。

| Fields ||
|---|---|
| `generic_metadata` | `GenericOperationMetadata` 作業的一般資訊。 |
| `deployed_index_id` | `string` 使用者指定的唯一索引 ID |

## DeployIndexRequest

`IndexEndpointService.DeployIndex` 的請求訊息。

| Fields ||
|---|---|
| `index_endpoint` | `string` 必填。 要將 Index 部署到的 IndexEndpoint 資源名稱。 格式：`projects/{project}/locations/{location}/indexEndpoints/{index_endpoint}` |
| `deployed_index` | `DeployedIndex` 必填。要在 IndexEndpoint 內建立的 DeployedIndex。 |

## DeployIndexResponse

`IndexEndpointService.DeployIndex` 的回應訊息。

| Fields ||
|---|---|
| `deployed_index` | `DeployedIndex` 已部署至 IndexEndpoint 的 DeployedIndex。 |

## DeployModelOperationMetadata

`EndpointService.DeployModel` 的執行階段作業資訊。

| Fields ||
|---|---|
| `generic_metadata` | `GenericOperationMetadata` 作業的一般資訊。 |
| `deployment_stage` | `DeploymentStage` 僅供輸出。模型的部署階段。 |

## DeployModelRequest

`EndpointService.DeployModel` 的請求訊息。

| Fields ||
|---|---|
| `endpoint` | `string` 必填。要在其中部署 Model 的 Endpoint 資源名稱。格式：`projects/{project}/locations/{location}/endpoints/{endpoint}` |
| `deployed_model` | `DeployedModel` 必填。 要在端點中建立的 DeployedModel。 請注意，`Endpoint.traffic_split` 必須更新，DeployedModel 才能開始接收流量；無論是在此呼叫中更新，或透過 `EndpointService.UpdateEndpoint` 更新皆可。 |
| `traffic_split` | `map<string, int32>` 一個對應表，將 DeployedModel 的 ID 對應到此 Endpoint 應轉送至該 DeployedModel 的流量百分比。 若此欄位非空，端點的 `traffic_split` 將被其覆寫。 若要參照即將部署之模型的 ID，應使用「0」，而此方法會用新 DeployedModel 的實際 ID 填入其位置。 流量百分比值必須加總為 100。 若此欄位為空，則不會更新端點的 `traffic_split`。 |

## DeployModelResponse

`EndpointService.DeployModel` 的回應訊息。

| Fields ||
|---|---|
| `deployed_model` | `DeployedModel` 已部署至 Endpoint 的 DeployedModel。 |

## DeployOperationMetadata

`ModelGardenService.Deploy` 的執行階段作業資訊。

| Fields ||
|---|---|
| `generic_metadata` | `GenericOperationMetadata` 作業的一般資訊。 |
| `publisher_model` | `string` 僅供輸出。模型資源的名稱。 |
| `destination` | `string` 僅供輸出。要部署模型的 Location 資源名稱。格式：`projects/{project}/locations/{location}` |
| `project_number` | `int64` 僅供輸出。傳送部署模型請求的專案編號。 |
| `model_id` | `string` 僅供輸出。查詢時要使用的模型 ID。 |

## DeployRequest

`ModelGardenService.Deploy` 的請求訊息。

| Fields ||
|---|---|
| `destination` | `string` 必填。 要在其中部署模型的 Location 資源名稱。格式：`projects/{project}/locations/{location}` |
| `model_config` | `ModelConfig` 選填。 要用於部署的模型設定。若未指定，將使用預設模型設定。 |
| `endpoint_config` | `EndpointConfig` 選填。 要用於部署的端點設定。若未指定，將使用預設端點設定。 |
| `deploy_config` | `DeployConfig` 選填。 要用於部署的部署設定。若未指定，將使用預設部署設定。 |
| Union field `artifacts`。要部署的構件。 `artifacts` 只能是下列其中之一： ||
| `publisher_model_name` | `string` 要部署的 Model Garden 模型。 格式：`publishers/{publisher}/models/{publisher_model}@{version_id}`，或 `publishers/hf-{hugging-face-author}/models/{hugging-face-model-name}@001`。 |
| `hugging_face_model_id` | `string` 要部署的 Hugging Face 模型。 格式：Hugging Face 模型 ID，例如 `google/gemma-2-2b-it`。 |

## DeployConfig

要用於部署的部署設定。

| Fields ||
|---|---|
| `dedicated_resources` | `DedicatedResources` 選填。 要用於端點的專用資源。若未設定，將使用預設資源。 |
| `fast_tryout_enabled` | `bool` 選填。 若為 true，盡可能為此模型啟用 QMT 快速試用功能。 |
| `system_labels` | `map<string, string>` 選填。 Model Garden 部署的系統標籤。這些標籤由 Google 管理，僅用於追蹤目的。 |

## EndpointConfig

要用於部署的端點設定。

| Fields ||
|---|---|
| `endpoint_display_name` | `string` 選填。 使用者指定的端點顯示名稱。若未設定，將使用預設名稱。 |
| `dedicated_endpoint_enabled (deprecated)` | `bool` > [!WARNING] > 此項目已淘汰！ 選填。 已淘汰。 請改用 dedicated_endpoint_disabled。 若為 true，端點將透過專用 DNS \[Endpoint.dedicated_endpoint_dns\] 公開。 您對專用 DNS 的請求將與其他使用者的流量隔離，並享有更好的效能與可靠性。 注意：一旦啟用專用端點，您將無法將請求傳送至共用 DNS {region}-aiplatform.googleapis.com。 這些限制很快就會移除。 |
| `dedicated_endpoint_disabled` | `bool` 選填。 預設情況下，若已啟用專用端點且未設定 Private Service Connect 設定，端點將透過專用 DNS \[Endpoint.dedicated_endpoint_dns\] 公開。 若已設定 Private Service Connect 設定，端點將透過 Private Service Connect 公開。 您對專用 DNS 的請求將與其他使用者的流量隔離，並享有更好的效能與可靠性。 注意：一旦啟用專用端點，您將無法將請求傳送至共用 DNS {region}-aiplatform.googleapis.com。 這些限制很快就會移除。 若將此欄位設為 true，專用端點將停用，且已部署的模型將透過共用 DNS {region}-aiplatform.googleapis.com 公開。 |
| `private_service_connect_config` | `PrivateServiceConnectConfig` 選填。 Private Service Connect 的設定。若已設定，端點將透過 Private Service Connect 公開。 |
| `labels` | `map<string, string>` 選填。 內含使用者定義中繼資料、用來整理您 Endpoints 的標籤。 標籤鍵與值不得超過 64 個字元（Unicode 碼點），且只能包含小寫字母、數字、底線與連字號。 允許使用國際字元。 如需更多資訊與標籤範例，請參閱 <https://goo.gl/xmQnxf>。 |
| `endpoint_user_id` | `string` 選填。 不可變更。 要用於端點的 ID，其將成為端點資源名稱的最後一個元件。 若未提供，Agent Platform 會為此 ID 產生一個值。 若第一個字元是字母，此值最多可達 63 個字元，且有效字元為 `[a-z0-9-]`。 最後一個字元必須是字母或數字。 若第一個字元為數字，此值最多可為 9 個字元，有效字元為 `[0-9]`，且不得有前導零。 使用 HTTP/JSON 時，此欄位會根據查詢字串引數填入，例如 `?endpoint_id=12345`。 對於未包含在 URI 或要求主體中的欄位，這是其備援值。 |

## ModelConfig

要用於部署的模型設定。

| Fields ||
|---|---|
| `accept_eula` | `bool` 選填。 使用者是否接受該模型的終端使用者授權協議（EULA）。 |
| `hugging_face_access_token` | `string` 選填。 用於存取受管制模型之模型成品的 Hugging Face 讀取存取 token。 |
| `hugging_face_cache_enabled` | `bool` 選填。 若為 true，模型將使用快取版本進行部署，而非直接從 Hugging Face 下載模型成品。這適用於網際網路存取受限的 VPC-SC 使用者。 |
| `model_display_name` | `string` 選填。 使用者指定的已上傳模型顯示名稱。若未設定，將使用預設名稱。 |
| `container_spec` | `ModelContainerSpec` 選填。 部署時要使用的容器規格。若未設定，將使用預設容器規格。 |
| `model_user_id` | `string` 選填。 要用於上傳之 Model 的 ID，其將成為 Model 資源名稱的最後一個元件。 未提供時，Agent Platform 會為此 ID 產生一個值。 提供 Model Registry 模型時，將忽略此欄位。 此值最長可為 63 個字元，有效字元為 `[a-z0-9_-]`。 第一個字元不得為數字或連字號。 |

## DeployResponse

`ModelGardenService.Deploy` 的回應訊息。

| Fields ||
|---|---|
| `publisher_model` | `string` 僅供輸出。 PublisherModel 資源的名稱。 格式：`publishers/{publisher}/models/{publisher_model}@{version_id}`，或 `publishers/hf-{hugging-face-author}/models/{hugging-face-model-name}@001` |
| `endpoint` | `string` 僅供輸出。已建立的 Endpoint 名稱。格式：`projects/{project}/locations/{location}/endpoints/{endpoint}` |
| `model` | `string` 僅供輸出。已建立的 Model 名稱。格式：`projects/{project}/locations/{location}/models/{model}` |

## DeployedIndex

Index 的部署。IndexEndpoints 包含一或多個 DeployedIndexes。

| Fields ||
|---|---|
| `id` | `string` 必填。 使用者指定的 DeployedIndex ID。 此 ID 長度最多可達 128 個字元，必須以字母開頭，且只能包含字母、數字與底線。 此 ID 在其建立所在的專案中必須是唯一的。 |
| `index` | `string` 必填。此部署所屬 Index 的名稱。我們可能會將此 Index 稱為 DeployedIndex 的「原始」Index。 |
| `display_name` | `string` DeployedIndex 的顯示名稱。 若建立時未提供，則會使用 Index 的 display_name。 |
| `create_time` | `Timestamp` 僅供輸出。 DeployedIndex 建立時間的時間戳記。 |
| `private_endpoints` | `IndexPrivateEndpoints` 僅供輸出。 提供路徑讓使用者透過 Private Service Access 直接將請求傳送至在 Cloud 上執行之已部署索引服務。 若已設定 `network`，則會填入此欄位。 |
| `index_sync_time` | `Timestamp` 僅供輸出。 DeployedIndex 可能會相依於其原始 Index 上的各種資料。 此外，當對原始 Index 進行某些變更時（例如變更 Index 所含的內容），DeployedIndex 可能會在背景非同步更新以反映這些變更。 若此時間戳記的值至少等於原始 Index 的 `Index.update_time`，表示此 DeployedIndex 與原始 Index 已同步。 若此時間戳記較舊，則必須對原始 Index 上正在執行的作業執行 `list`，才能看出此 DeployedIndex 已包含哪些更新（以及尚未包含哪些）。 此 DeployedIndex 僅包含 `update_time` 等於或早於此同步時間的成功完成作業。 |
| `automatic_resources` | `AutomaticResources` 選填。 DeployedIndex 所使用資源的說明；這些資源在很大程度上由 Agent Platform 決定，且可選擇性地僅允許適度的額外設定。 若未設定 min_replica_count，預設值為 2（當 min_replica_count=1 時，我們不提供 SLA）。 若未設定 max_replica_count，預設值為 min_replica_count。 允許的複本數上限為 1000。 |
| `dedicated_resources` | `DedicatedResources` 選填。 DeployedIndex 專用資源的說明；這些資源需要更高程度的手動設定。 min_replica_count 欄位必須設為嚴格大於 0 的值，否則驗證將失敗。 當 min_replica_count=1 時，我們不提供 SLA。 若未設定 max_replica_count，預設值為 min_replica_count。 允許的複本數上限為 1000。 SMALL 分片可用的機器類型：e2-standard-2，以及 MEDIUM 與 LARGE 分片可用的所有機器類型。 MEDIUM 分片可用的機器類型：e2-standard-16，以及 LARGE 分片可用的所有機器類型。 適用於 LARGE 分片的可用機器類型：e2-highmem-16、n2d-standard-32。n1-standard-16 與 n1-standard-32 仍可使用，但為了成本效益，我們建議使用 e2-standard-16 與 e2-highmem-16。 |
| `enable_access_logging` | `bool` 選填。 若為 true，私人端點的存取日誌會傳送至 Cloud Logging。 這些記錄類似標準伺服器存取記錄，包含每個 MatchRequest 的時間戳記與延遲等資訊。 請注意，日誌可能會產生費用，尤其是當已部署的索引收到高每秒查詢率（QPS）時。 啟用此選項前，請先預估您的成本。 |
| `enable_datapoint_upsert_logging` | `bool` 選填。 若為 true，會將與資料點 upsert 相關的錯誤記錄到 Cloud Logging。 在正常作業情況下，這些日誌項目應該非常罕見。 不過，若將不相容的資料點更新上傳至索引，短時間內可能會產生大量日誌項目。 請注意，日誌可能會產生費用，尤其是當已部署的索引收到大量資料點 upsert 時。 啟用此選項前，請先預估您的成本。 |
| `deployed_index_auth_config` | `DeployedIndexAuthConfig` 選填。若設定此項目，會為私人端點啟用驗證。 |
| `reserved_ip_ranges[]` | `string` 選填。 VPC 網路下可用於此 DeployedIndex 的保留 IP 範圍清單。 若有設定，我們會將索引部署在提供的 IP 範圍內。 否則，索引可能會部署到所提供 VPC 網路下的任何 IP 範圍。 值應為位址的名稱（<https://cloud.google.com/compute/docs/reference/rest/v1/addresses>）。範例：\['vertex-ai-ip-range'\]。 如需更多關於子網路與網路 IP 範圍的資訊，請參閱 <https://cloud.google.com/vpc/docs/subnets#manually_created_subnet_ip_ranges>。 |
| `deployment_group` | `string` 選填。 部署群組的長度不得超過 64 個字元（例如：'test'、'prod'）。 若未設定，我們將使用 'default' 部署群組。 當對等網路有多個對等範圍時，建議使用 `reserved_ip_ranges` 建立 `deployment_groups`。 這會從可預測的 IP 空間建立您的部署，以便更容易管理流量。 此外，一個 deployment_group（除了 'default' 以外）只能搭配相同的 reserved_ip_ranges 使用；這表示若 deployment_group 曾搭配 reserved_ip_ranges: \[a, b, c\] 使用，則不允許將其搭配 \[a, b\] 或 \[d, e\] 使用。 注意：我們最多只支援 5 個部署群組（不含 'default'）。 |
| `deployment_tier` | `DeploymentTier` 選填。索引所部署到的部署層級。DEPLOYMENT_TIER_UNSPECIFIED 會使用系統選定的預設層級。 |
| `psc_automation_configs[]` | `PSCAutomationConfig` 選填。 若為 PSC 部署的索引設定此項，部署完成後將自動建立 PSC 連線，且端點資訊會填入 private_endpoints.psc_automated_endpoints。 |

## DeploymentTier

層級封裝了延遲與輸送量等服務時間屬性。

| Enums ||
|---|---|
| `DEPLOYMENT_TIER_UNSPECIFIED` | 預設部署層級。 |
| `STORAGE` | 針對成本進行最佳化。 |

## DeployedIndexAuthConfig

用於設定 DeployedIndex 私人端點的驗證。

| Fields ||
|---|---|
| `auth_provider` | `AuthProvider` 定義 DeployedIndex 使用的驗證提供者。 |

## AuthProvider

用於驗證提供者的設定，包括支援 [JSON Web Token (JWT)](https://tools.ietf.org/html/draft-ietf-oauth-json-web-token-32)。

| Fields ||
|---|---|
| `audiences[]` | `string` 允許存取的 JWT [audiences](https://tools.ietf.org/html/draft-ietf-oauth-json-web-token-32#section-4.1.3) 清單。包含其中任一 audiences 的 JWT 皆會被接受。 |
| `allowed_issuers[]` | `string` 允許的 JWT 簽發者清單。 每個項目都必須是有效的 Google 服務帳戶，格式如下：`service-account-name@project-id.iam.gserviceaccount.com` |

## DeployedIndexRef

指向 DeployedIndex。

| Fields ||
|---|---|
| `index_endpoint` | `string` 不可變更。IndexEndpoint 的資源名稱。 |
| `deployed_index_id` | `string` 不可變更。 上述 IndexEndpoint 中 DeployedIndex 的 ID。 |
| `display_name` | `string` 僅供輸出。DeployedIndex 的顯示名稱。 |

## DeployedModel

模型的部署。 端點包含一或多個 DeployedModels。

| Fields ||
|---|---|
| `id` | `string` 不可變更。DeployedModel 的 ID。如果在部署時未提供，Agent Platform 會為此 ID 產生一個值。此值應為 1-10 個字元，有效字元為 `/[0-9]/`。 |
| `model` | `string` 此部署所屬模型的資源名稱。請注意，模型可能位於與 DeployedModel 的 Endpoint 不同的位置。資源名稱可能包含版本 ID 或版本別名，以指定版本。例如：`projects/{project}/locations/{location}/models/{model}@2` 或 `projects/{project}/locations/{location}/models/{model}@golden`；如果未指定版本，系統會部署預設版本。 |
| `gdc_connected_model` | `string` GDC 預訓練 / Gemini 模型名稱。 模型名稱是一般模型名稱，例如 gemini-1.5-flash-002。 |
| `model_version_id` | `string` 僅供輸出。已部署模型的版本 ID。 |
| `display_name` | `string` DeployedModel 的顯示名稱。如果在建立時未提供，系統會使用模型的 display_name。 |
| `create_time` | `Timestamp` 僅供輸出。 DeployedModel 建立時間的時間戳記。 |
| `explanation_spec` | `ExplanationSpec` 此 DeployedModel 的解釋設定。使用 `EndpointService.DeployModel` 部署模型時，此值會覆寫 `Model.explanation_spec` 的值。`explanation_spec` 的所有欄位在請求中皆為選填。如果 `explanation_spec` 的某個欄位未填入，系統會沿用 `Model.explanation_spec` 中相同欄位的值。如果未填入對應的 `Model.explanation_spec`，`explanation_spec` 的所有欄位都會用於解釋設定。 |
| `disable_explanations` | `bool` 如果為 true，部署模型時不使用可解釋功能，無論 `Model.explanation_spec` 或 `explanation_spec` 是否存在。 |
| `service_account` | `string` DeployedModel 容器執行時所使用的服務帳戶。請指定服務帳戶的電子郵件地址。如果未指定此服務帳戶，容器會以無法存取資源專案的服務帳戶執行。部署模型的使用者必須具備此服務帳戶的 `iam.serviceAccounts.actAs` 權限。 |
| `disable_container_logging` | `bool` 對於自訂訓練模型和 AutoML 表格模型，DeployedModel 執行個體的容器預設會將 `stderr` 和 `stdout` 串流傳送至 Cloud Logging。請注意，記錄會產生費用，相關費用請參閱 [Cloud Logging 定價](https://cloud.google.com/logging/pricing)。使用者可以將此旗標設為 true，以停用容器記錄。 |
| `enable_access_logging` | `bool` 如果為 true，線上預測存取記錄會傳送至 Cloud Logging。這些記錄類似標準伺服器存取記錄，包含每個預測請求的時間戳記和延遲等資訊。請注意，記錄可能會產生費用，特別是當您的專案以較高的每秒查詢率 (QPS) 接收預測請求時。啟用此選項之前，請先預估費用。 |
| `private_endpoints` | `PrivateEndpoints` 僅供輸出。提供路徑，讓使用者透過私人服務存取，直接將預測／解釋／健康狀態請求傳送至在 Cloud 上執行的已部署模型服務。如果已設定 `network`，系統會填入此欄位。 |
| `faster_deployment_config` | `FasterDeploymentConfig` 更快速部署模型的設定。 |
| `status` | `Status` 僅供輸出。已部署模型的執行階段狀態。 |
| `system_labels` | `map<string, string>` 要套用至 Model Garden 部署的系統標籤。系統標籤由 Google 管理，僅供內部使用。 |
| `checkpoint_id` | `string` 模型的檢查點 ID。 |
| `speculative_decoding_spec` | `SpeculativeDecodingSpec` 選填。設定推測解碼的規格。 |
| Union field `prediction_resources`。DeployedModel 使用的預測資源（例如：機器）。 即使 DeployedModel 未收到任何流量，使用者仍需為資源付費（至少為其最低金額）。 並非所有 Model 都支援所有資源類型。 請參閱 `Model.supported_deployment_resources_types`。 除了 Large Model Deploy 使用案例外，此為必填。 `prediction_resources` 只能是下列其中之一： ||
| `dedicated_resources` | `DedicatedResources` DeployedModel 專用的資源說明，需要較高程度的手動設定。 |
| `automatic_resources` | `AutomaticResources` DeployedModel 的資源說明，這些資源在很大程度上由 Agent Platform 決定，只需要適度的額外設定。 |
| `shared_resources` | `string` 要部署的共用 DeploymentResourcePool 的資源名稱。格式：`projects/{project}/locations/{location}/deploymentResourcePools/{deployment_resource_pool}` |

## Status

已部署模型的執行階段狀態。

| Fields ||
|---|---|
| `message` | `string` 僅供輸出。最新已部署模型的狀態訊息（如有）。 |
| `last_update_time` | `Timestamp` 僅供輸出。狀態上次更新的時間。 |
| `available_replica_count` | `int32` 僅供輸出。已部署模型可用副本的數量。 |

## DeployedModelRef

指向 DeployedModel。

| Fields ||
|---|---|
| `endpoint` | `string` 不可變更。Endpoint 的資源名稱。 |
| `deployed_model_id` | `string` 不可變更。上述 Endpoint 中 DeployedModel 的 ID。 |
| `checkpoint_id` | `string` 不可變更。部署於 DeployedModel 中的 Checkpoint 的 ID。 |

## DeploymentResourcePool

說明可由多個 DeployedModels 共用的資源，其底層規格由 DedicatedResources 組成。

| Fields ||
|---|---|
| `name` | `string` 不可變更。 DeploymentResourcePool 的資源名稱。 格式：`projects/{project}/locations/{location}/deploymentResourcePools/{deployment_resource_pool}` |
| `dedicated_resources` | `DedicatedResources` 必填。DeploymentResourcePool 使用的底層 DedicatedResources。 |
| `encryption_spec` | `EncryptionSpec` DeploymentResourcePool 的客戶管理加密金鑰規格。 若有設定，此 DeploymentResourcePool 將受此金鑰保護。 端點及其部署所在的 DeploymentResourcePool 必須具有相同的 EncryptionSpec。 |
| `service_account` | `string` DeploymentResourcePool 的容器執行時所採用的服務帳戶。 指定服務帳戶的電子郵件地址。 若未指定此服務帳戶，容器會以無權存取資源專案的服務帳戶身分執行。 將模型部署至此 DeploymentResourcePool 的使用者，必須在此服務帳戶上具備 `iam.serviceAccounts.actAs` 權限。 |
| `disable_container_logging` | `bool` 若 DeploymentResourcePool 是以自訂訓練模型或 AutoML Tabular 模型部署，則 DeploymentResourcePool 的容器預設會將 `stderr` 與 `stdout` 串流傳送至 Cloud Logging。 請注意，日誌會產生費用，且須遵守 [Cloud Logging 定價](https://cloud.google.com/logging/pricing)。使用者可以將此旗標設為 true 來停用容器日誌。 |
| `create_time` | `Timestamp` 僅供輸出。 此 DeploymentResourcePool 建立時間的時間戳記。 |
| `satisfies_pzs` | `bool` 僅供輸出。保留供日後使用。 |
| `satisfies_pzi` | `bool` 僅供輸出。保留供日後使用。 |

## DeploymentStage

表示部署目前進度的階段欄位。

| Enums ||
|---|---|
| `DEPLOYMENT_STAGE_UNSPECIFIED` | 預設值。此值未使用。 |
| `STARTING_DEPLOYMENT` | 部署正在初始化並設定環境。 |
| `PREPARING_MODEL` | 部署正在準備模型資產。 |
| `CREATING_SERVING_CLUSTER` | 部署正在建立底層服務叢集。 |
| `ADDING_NODES_TO_CLUSTER` | 部署正在將節點加入服務叢集。 |
| `GETTING_CONTAINER_IMAGE` | 部署正在取得模型伺服器的容器映像檔。 |
| `STARTING_MODEL_SERVER` | 部署正在啟動模型伺服器。 |
| `FINISHING_UP` | 部署正在執行收尾步驟。 |
| `DEPLOYMENT_TERMINATED` | 部署已終止。 |
| `SUCCESSFULLY_DEPLOYED` | 部署已成功。 |
| `FAILED_TO_DEPLOY` | 部署已失敗。 |

## DeprovisionSemanticGovernancePolicyEngineOperationMetadata

`SemanticGovernancePolicyEngineService.DeprovisionSemanticGovernancePolicyEngine` 作業的詳細資料。

| Fields ||
|---|---|
| `generic_metadata` | `GenericOperationMetadata` 作業中繼資料的共通部分。 |

## DeprovisionSemanticGovernancePolicyEngineRequest

`SemanticGovernancePolicyEngineService.DeprovisionSemanticGovernancePolicyEngine` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。要取消佈建的 SemanticGovernancePolicyEngine 資源名稱。格式：projects/{project}/locations/{location}/semanticGovernancePolicyEngine |
| `force` | `bool` 選填。 若為 true，此作業會略過目前狀態的檢查，並強制執行取消佈建作業。 |

## DestinationFeatureSetting

| Fields ||
|---|---|
| `feature_id` | `string` 必填。 要套用設定的特徵 ID。 |
| `destination_field` | `string` 指定匯出目的地中的欄位名稱。 若未指定，則使用特徵 ID。 |

## DirectPredictRequest

`PredictionService.DirectPredict` 的請求訊息。

| Fields ||
|---|---|
| `endpoint` | `string` 必填。請求提供預測服務的 Endpoint 名稱。格式：`projects/{project}/locations/{location}/endpoints/{endpoint}` |
| `inputs[]` | `Tensor` 預測輸入。 |
| `parameters` | `Tensor` 控管預測的參數。 |

## DirectPredictResponse

`PredictionService.DirectPredict` 的回應訊息。

| Fields ||
|---|---|
| `outputs[]` | `Tensor` 預測輸出。 |
| `parameters` | `Tensor` 控管預測的參數。 |

## DirectRawPredictRequest

`PredictionService.DirectRawPredict` 的請求訊息。

| Fields ||
|---|---|
| `endpoint` | `string` 必填。請求提供預測服務的 Endpoint 名稱。格式：`projects/{project}/locations/{location}/endpoints/{endpoint}` |
| `method_name` | `string` 呼叫以執行預測的 API 方法的完整名稱。 格式：`/namespace.Service/Method/` 範例：`/tensorflow.serving.PredictionService/Predict` |
| `input` | `bytes` 預測輸入。 |

## DirectRawPredictResponse

`PredictionService.DirectRawPredict` 的回應訊息。

| Fields ||
|---|---|
| `output` | `bytes` 預測輸出。 |

## DirectUploadSource

此類型沒有欄位。
輸入內容會封裝於請求中上傳。

## DiskSpec

代表磁碟選項的規格。

| Fields ||
|---|---|
| `boot_disk_type` | `string` 開機磁碟的類型。 對於非 A3U 機器，預設值為 "pd-ssd"；對於 A3U 機器，預設值為 "hyperdisk-balanced"。 有效值："pd-ssd"（Persistent Disk 固態硬碟）、"pd-standard"（Persistent Disk 硬碟）或 "hyperdisk-balanced"。 |
| `boot_disk_size_gb` | `int32` 開機磁碟的大小，單位為 GB（預設為 100GB）。 |

## DnsPeeringConfig

DNS 對接設定。這些設定用於在 Vertex 租戶專案 VPC 中建立 DNS 對接區域，讓託管在目標網路 Cloud DNS 中、指定網域內的記錄可以解析。

| Fields ||
|---|---|
| `domain` | `string` 必填。要建立對等互連的區域的 DNS 名稱後綴，例如 "my-internal-domain.corp."。結尾必須為點。 |
| `target_project` | `string` 必填。裝載包含 'domain' 的 Cloud DNS 代管區域的專案 ID。Agent Platform Service Agent 需要此專案的 dns.peer 角色。 |
| `target_network` | `string` 必填。'domain' 指定的 DNS 區域可見的 target_project 中的 VPC 網路名稱。 |

## DoubleArray

Double 值的清單。

| Fields ||
|---|---|
| `values[]` | `double` Double 值的清單。 |

## DynamicRetrievalConfig

描述自訂動態檢索的選項。

| Fields ||
|---|---|
| `mode` | `Mode` 動態擷取中要使用的預測器模式。 |
| `dynamic_threshold` | `float` 選填。 動態擷取中要使用的門檻。如果未設定，系統會使用預設值。 |

## Mode

動態擷取中要使用的預測器模式。

| Enums ||
|---|---|
| `MODE_UNSPECIFIED` | 一律觸發擷取。 |
| `MODE_DYNAMIC` | 僅在系統判定有必要時才執行擷取。 |

## EmbedContentRequest

`PredictionService.EmbedContent` 的請求訊息。

| Fields ||
|---|---|
| `model` | `string` 必填。要求提供預測服務的發布者模型名稱。格式： `projects/{project}/locations/{location}/publishers/*/models/*` |
| `content` | `Content` 必填。要嵌入的內容。 |
| `title (deprecated)` | `string` > [!WARNING] > 此項目已淘汰！ 選填。 已淘汰：請改用 EmbedContentConfig.title。 文字的標題。 |
| `task_type (deprecated)` | `EmbeddingTaskType` > [!WARNING] > 此項目已淘汰！ 選填。 已淘汰：請改用 EmbedContentConfig.task_type。 內嵌的任務類型。 |
| `output_dimensionality (deprecated)` | `int32` > [!WARNING] > 此項目已淘汰！ 選填。 已淘汰：請改用 EmbedContentConfig.output_dimensionality。 輸出嵌入的縮減維度。 若有設定，輸出嵌入中超出上限的值會從尾端截斷。 |
| `auto_truncate (deprecated)` | `bool` > [!WARNING] > 此項目已淘汰！ 選填。 已淘汰：請改用 EmbedContentConfig.auto_truncate。 是否在輸入內容超過最大序列長度時靜默截斷。 |
| `embed_content_config` | `EmbedContentConfig` 選填。 EmbedContent 請求的設定。 |

## EmbedContentConfig

EmbedContent API 的設定。

| Fields ||
|---|---|
| `title` | `string` 選填。 文字的標題。 僅適用於純文字內嵌模型。 |
| `task_type` | `EmbeddingTaskType` 選填。 內嵌的任務類型。 僅適用於純文字內嵌模型。 |
| `auto_truncate` | `bool` 選填。 是否在輸入內容超過最大序列長度時靜默截斷。 僅適用於純文字內嵌模型。 |
| `output_dimensionality` | `int32` 選填。輸出嵌入的縮減維度。若有設定，輸出嵌入中多餘的值會從末端截斷。 |
| `document_ocr` | `bool` 選填。是否為文件內容啟用 OCR。 |
| `audio_track_extraction` | `bool` 選填。是否從影片內容擷取音訊。 |

## EmbeddingTaskType

表示嵌入將用於的下游任務。

| Enums ||
|---|---|
| `UNSPECIFIED` | 未設定的值，將預設為其他列舉值之一。 |
| `RETRIEVAL_QUERY` | 指定所給文字是搜尋／檢索情境中的查詢。 |
| `RETRIEVAL_DOCUMENT` | 指定所給文字是被搜尋語料庫中的文件。 |
| `SEMANTIC_SIMILARITY` | 指定所給文字將用於 STS。 |
| `CLASSIFICATION` | 指定所給文字將被分類。 |
| `CLUSTERING` | 指定嵌入將用於叢集分析。 |
| `QUESTION_ANSWERING` | 指定嵌入將用於問答。 |
| `FACT_VERIFICATION` | 指定嵌入將用於事實查核。 |
| `CODE_RETRIEVAL_QUERY` | 指定嵌入將用於程式碼檢索。 |

## EmbedContentResponse

`PredictionService.EmbedContent` 的回應訊息。

| Fields ||
|---|---|
| `embedding` | `Embedding` 由輸入內容產生的嵌入。 |
| `usage_metadata` | `UsageMetadata` 關於回應的使用量中繼資料。 |
| `truncated` | `bool` 輸入內容在產生嵌入前是否遭到截斷。 |

## Embedding

表示嵌入的浮點數清單。

| Fields ||
|---|---|
| `values[]` | `float` 嵌入向量值。 |

## EncryptionSpec

代表可套用至 Agent Platform 資源的客戶自控加密金鑰規格。

| Fields ||
|---|---|
| `kms_key_name` | `string` 必填。用來保護資源的 Cloud KMS 金鑰資源名稱。Cloud KMS 金鑰必須與資源位於同一區域。格式必須為 `projects/{project}/locations/{location}/keyRings/{key_ring}/cryptoKeys/{crypto_key}`。 |

## Endpoint

模型會部署至其中，之後會呼叫端點以取得預測與說明。

| Fields ||
|---|---|
| `name` | `string` 識別碼。Endpoint 的資源名稱。 |
| `display_name` | `string` 必填。Endpoint 的顯示名稱。名稱最多可為 128 個字元，可由任何 UTF-8 字元組成。 |
| `description` | `string` Endpoint 的說明。 |
| `deployed_models[]` | `DeployedModel` 僅供輸出。此 Endpoint 中已部署的模型。如要新增或移除 DeployedModel，請分別使用 `EndpointService.DeployModel` 和 `EndpointService.UndeployModel`。 |
| `traffic_split` | `map<string, int32>` 一個對應表，將 DeployedModel 的 ID 對應到此 Endpoint 應轉送至該 DeployedModel 的流量百分比。 若某個 DeployedModel 的 ID 未列在此對應表中，則它不會收到任何流量。 流量百分比值加總必須為 100；若 Endpoint 在某個時刻不應接受任何流量，對應表必須為空。 |
| `etag` | `string` 用於執行一致的讀取-修改-寫入更新。如果未設定，將進行盲目「覆寫」更新。 |
| `labels` | `map<string, string>` 內含使用者定義中繼資料、用來整理您 Endpoints 的標籤。 標籤鍵與值不得超過 64 個字元（Unicode 碼點），且只能包含小寫字母、數字、底線與連字號。 允許使用國際字元。 如需更多資訊與標籤範例，請參閱 <https://goo.gl/xmQnxf>。 |
| `create_time` | `Timestamp` 僅供輸出。 此端點的建立時間戳記。 |
| `update_time` | `Timestamp` 僅供輸出。 此端點上次更新時的時間戳記。 |
| `encryption_spec` | `EncryptionSpec` 客戶管理的 Endpoint 加密金鑰規格。如果設定此欄位，此 Endpoint 及其所有子資源都會由此金鑰保護。 |
| `network` | `string` 選填。Google Compute Engine [網路](https://cloud.google.com//compute/docs/networks-and-firewalls#networks)，Endpoint 應與其對接。必須已為該網路設定私人服務存取權。如果未指定，Endpoint 不會與任何網路對接。`network` 或 `enable_private_service_connect` 這兩個欄位只能設定其中一個。[格式](https://cloud.google.com/compute/docs/reference/rest/v1/networks/insert): `projects/{project}/global/networks/{network}`。其中 `{project}` 是專案編號，例如 `12345`，`{network}` 是網路名稱。 |
| `enable_private_service_connect (deprecated)` | `bool` > [!WARNING] > 此項目已淘汰！ 已淘汰：若為 true，則透過私人服務連線公開 Endpoint。 只能設定 `network` 或 `enable_private_service_connect` 其中一個欄位。 |
| `private_service_connect_config` | `PrivateServiceConnectConfig` 選填。私人服務連線的設定。`network` 和 `private_service_connect_config` 互斥。 |
| `model_deployment_monitoring_job` | `string` 僅供輸出。與此 Endpoint 相關聯的模型監控工作資源名稱（如果已透過 `JobService.CreateModelDeploymentMonitoringJob` 啟用監控）。格式：`projects/{project}/locations/{location}/modelDeploymentMonitoringJobs/{model_deployment_monitoring_job}` |
| `predict_request_response_logging_config` | `PredictRequestResponseLoggingConfig` 設定線上預測的請求-回應記錄。 |
| `dedicated_endpoint_enabled` | `bool` 如果為 true，Endpoint 會透過專用 DNS \[Endpoint.dedicated_endpoint_dns\] 公開。您對專用 DNS 的請求會與其他使用者的流量隔離，並具有更佳的效能與可靠性。注意：啟用專用 Endpoint 後，您將無法再向共用 DNS {region}-aiplatform.googleapis.com 傳送請求。此限制不久後將會移除。 |
| `dedicated_endpoint_dns` | `string` 僅供輸出。專用 Endpoint 的 DNS。只有在 dedicated_endpoint_enabled 為 true 時才會填入。視啟用的功能而定，uid 可能是隨機數字或字串。例如，如果啟用了 fast_tryout，uid 會是 fasttryout。格式：`https://{endpoint_id}.{region}-{uid}.prediction.vertexai.goog`。 |
| `client_connection_config` | `ClientConnectionConfig` 套用至 Endpoint 以進行線上預測的設定。 |
| `satisfies_pzs` | `bool` 僅供輸出。保留供日後使用。 |
| `satisfies_pzi` | `bool` 僅供輸出。保留供日後使用。 |
| `gen_ai_advanced_features_config` | `GenAiAdvancedFeaturesConfig` 選填。GenAiAdvancedFeatures 的設定。如果 Endpoint 正在為 GenAI 模型提供服務，可以設定進階功能，例如原生 RAG 整合。目前僅支援 Model Garden 模型。 |

## EnterpriseWebSearch

用於搜尋公開網路資料的工具，由 Agent Platform Search 提供支援，並符合 Sec4 合規要求。

| Fields ||
|---|---|
| `exclude_domains[]` | `string` 選填。要從搜尋結果中排除的網域清單。預設上限為 2000 個網域。 |
| `blocking_confidence` | `PhishBlockThreshold` 選填。信心水準為所選值 \& 以上的網站，將從搜尋結果中封鎖。 |

## EntityIdSelector

entityId 的選取器。從指定的來源取得 ID。

| Fields ||
|---|---|
| `entity_id_field` | `string` 存放實體 ID 的來源資料欄。如果未提供，則從名為 entity_id 的資料欄擷取實體 ID。 |
| Union field `EntityIdsSource`。來源資料的詳細資訊，包括儲存空間的位置和格式。 `EntityIdsSource` 只能是下列其中之一： ||
| `csv_source` | `CsvSource` Csv 的來源。 |

## EntityType

實體類型是系統中需要建模並儲存相關資訊的物件類型。例如，driver 是一種實體類型，而 driver0 是實體類型 driver 的一個執行個體。

| Fields ||
|---|---|
| `name` | `string` 不可變更。 EntityType 的名稱。 格式：`projects/{project}/locations/{location}/featurestores/{featurestore}/entityTypes/{entity_type}` 最後一部分 entity_type 由用戶端指派。 entity_type 的長度最多可達 64 個字元，且只能由 ASCII 拉丁字母 A-Z 與 a-z、底線 (_)，以及 ASCII 數字 0-9 組成，並以字母開頭。 在給定的 featurestore 下，此值會是唯一的。 |
| `description` | `string` 選填。 EntityType 的說明。 |
| `create_time` | `Timestamp` 僅供輸出。 此 EntityType 建立時的時間戳記。 |
| `update_time` | `Timestamp` 僅供輸出。 此 EntityType 最近一次更新時的時間戳記。 |
| `labels` | `map<string, string>` 選填。 用於組織 EntityType 的使用者定義中繼資料標籤。 標籤鍵與值不得超過 64 個字元（Unicode 碼點），且只能包含小寫字母、數字、底線與連字號。 允許使用國際字元。 如需更多資訊與標籤範例，請參閱 <https://goo.gl/xmQnxf>。 單一 EntityType 最多可關聯 64 個使用者標籤（系統標籤不計入）。" 系統保留的標籤鍵會加上 "aiplatform.googleapis.com/" 前綴，且不可變更。 |
| `etag` | `string` 選填。用於執行一致的讀取-修改-寫入更新。若未設定，則會執行盲目「overwrite」更新。 |
| `monitoring_config` | `FeaturestoreMonitoringConfig` 選填。 此 EntityType 下所有值類型（`Feature.ValueType`）為 BOOL、STRING、DOUBLE 或 INT64 之特徵的預設監控設定。 若此欄位已填入並指定了 \[FeaturestoreMonitoringConfig.monitoring_interval\]，則會啟用快照分析監控。 否則，會停用快照分析監控。 |
| `offline_storage_ttl_days` | `int32` 選填。 離線儲存中資料保留政策的設定。 將儲存在離線儲存中的特徵值，其 TTL 以天為單位。 Feature Store 離線儲存會定期移除自特徵產生時間起算超過 `offline_storage_ttl_days` 的過時特徵值。 若未設定（或明確設為 0），預設為 4000 天的 TTL。 |
| `satisfies_pzs` | `bool` 僅供輸出。保留供日後使用。 |
| `satisfies_pzi` | `bool` 僅供輸出。保留供日後使用。 |

## EnvVar

代表 Container 或 Python Module 中存在的環境變數。

| Fields ||
|---|---|
| `name` | `string` 必填。環境變數的名稱。必須是有效的 C 識別碼。 |
| `value` | `string` 必填。參照 $(VAR_NAME) 的變數會使用容器中先前定義的環境變數，以及任何服務環境變數進行展開。如果無法解析變數，輸入字串中的參照將維持不變。$(VAR_NAME) 語法可以使用雙 $$ 逸出，例如：$$(VAR_NAME)。逸出的參照一律不會展開，無論變數是否存在。 |

## ErrorAnalysisAnnotation

每個註解的模型錯誤分析。

| Fields ||
|---|---|
| `attributed_items[]` | `AttributedItem` 給定註解的歸因項目，通常代表受查詢類型限制、來自訓練集的鄰近樣本。 |
| `query_type` | `QueryType` 用於尋找歸因項目的查詢類型。 |
| `outlier_score` | `double` 此已標註項目的離群分數。通常定義為與所有歸因項目的距離中最小者。 |
| `outlier_threshold` | `double` 用於判斷此註解是否為離群值的閾值。 |

## AttributedItem

給定註解的歸因項目，通常代表受查詢類型限制、來自訓練集的鄰近樣本。

| Fields ||
|---|---|
| `annotation_resource_name` | `string` 每個標註的唯一 ID。 FE 用來在 DB 中配置該標註。 |
| `distance` | `double` 此項目與註解之間的距離。 |

## QueryType

用於尋找歸因項目的查詢類型。

| Enums ||
|---|---|
| `QUERY_TYPE_UNSPECIFIED` | 未指定用於模型錯誤分析的查詢類型。 |
| `ALL_SIMILAR` | 查詢資料集中所有類別的相似樣本。 |
| `SAME_CLASS_SIMILAR` | 查詢與輸入樣本相同類別的相似樣本。 |
| `SAME_CLASS_DISSIMILAR` | 查詢與輸入樣本相同類別的相異樣本。 |

## EvaluateDatasetResponse

由 EvaluationService 執行的評估執行作業所得的結果。

| Fields ||
|---|---|
| `aggregation_output` | `AggregationOutput` 僅供輸出。 衍生自 EvaluationService 結果的彙總統計資料。 |
| `output_info` | `OutputInfo` 僅供輸出。EvaluationService 的輸出資訊。 |

## EvaluateDatasetRun

微調作業的資料集執行結果評估。

| Fields ||
|---|---|
| `operation_name (deprecated)` | `string` > [!WARNING] > 此項目已淘汰！ 僅供輸出。 已淘汰：更新後的架構改用 evaluation_run。 |
| `evaluation_run` | `string` 僅供輸出。評估執行作業的資源名稱。格式：`projects/{project}/locations/{location}/evaluationRuns/{evaluation_run_id}`。 |
| `checkpoint_id` | `string` 僅供輸出。評估執行作業中使用的檢查點 ID。僅在評估檢查點時填入。 |
| `evaluate_dataset_response` | `EvaluateDatasetResponse` 僅供輸出。EvaluationService 的結果。 |
| `error` | `Status` 僅供輸出。評估執行作業的錯誤（若有）。 |

## EvaluateInstancesRequest

EvaluationService.EvaluateInstances 的請求訊息。

| Fields ||
|---|---|
| `location` | `string` 必填。 要評估執行個體的 Location 資源名稱。格式：`projects/{project}/locations/{location}` |
| `autorater_config` | `AutoraterConfig` 選填。 用於評估的 Autorater 設定。不適用於預先定義的指標（PredefinedMetricSpec）；伺服器會為預先定義的指標使用自己的模型設定，並忽略此欄位。 |
| Union field `metric_inputs`。用於評估的執行個體與規格 `metric_inputs` 只能是下列其中之一： ||
| `exact_match_input` | `ExactMatchInput` 自動指標執行個體。exact match 指標的執行個體與指標規格。 |
| `bleu_input` | `BleuInput` bleu 指標的執行個體與指標規格。 |
| `rouge_input` | `RougeInput` rouge 指標的執行個體與指標規格。 |
| `fluency_input` | `FluencyInput` LLM 指標執行個體。一般文字產生指標，適用於其他類別。fluency 指標的輸入。 |
| `coherence_input` | `CoherenceInput` coherence 指標的輸入。 |
| `safety_input` | `SafetyInput` safety 指標的輸入。 |
| `groundedness_input` | `GroundednessInput` groundedness 指標的輸入。 |
| `fulfillment_input` | `FulfillmentInput` fulfillment 指標的輸入。 |
| `summarization_quality_input` | `SummarizationQualityInput` summarization quality 指標的輸入。 |
| `pairwise_summarization_quality_input` | `PairwiseSummarizationQualityInput` pairwise summarization quality 指標的輸入。 |
| `summarization_helpfulness_input` | `SummarizationHelpfulnessInput` summarization helpfulness 指標的輸入。 |
| `summarization_verbosity_input` | `SummarizationVerbosityInput` summarization verbosity 指標的輸入。 |
| `question_answering_quality_input` | `QuestionAnsweringQualityInput` question answering quality 指標的輸入。 |
| `pairwise_question_answering_quality_input` | `PairwiseQuestionAnsweringQualityInput` pairwise question answering quality 指標的輸入。 |
| `question_answering_relevance_input` | `QuestionAnsweringRelevanceInput` question answering relevance 指標的輸入。 |
| `question_answering_helpfulness_input` | `QuestionAnsweringHelpfulnessInput` question answering helpfulness 指標的輸入。 |
| `question_answering_correctness_input` | `QuestionAnsweringCorrectnessInput` question answering correctness 指標的輸入。 |
| `pointwise_metric_input` | `PointwiseMetricInput` pointwise 指標的輸入。 |
| `pairwise_metric_input` | `PairwiseMetricInput` pairwise 指標的輸入。 |
| `tool_call_valid_input` | `ToolCallValidInput` 工具呼叫指標執行個體。tool call valid 指標的輸入。 |
| `tool_name_match_input` | `ToolNameMatchInput` tool name match 指標的輸入。 |
| `tool_parameter_key_match_input` | `ToolParameterKeyMatchInput` tool parameter key match 指標的輸入。 |
| `tool_parameter_kv_match_input` | `ToolParameterKVMatchInput` tool parameter key value match 指標的輸入。 |
| `comet_input` | `CometInput` 翻譯指標。Comet 指標的輸入。 |
| `metricx_input` | `MetricxInput` Metricx 指標的輸入。 |
| `trajectory_exact_match_input` | `TrajectoryExactMatchInput` trajectory exact match 指標的輸入。 |
| `trajectory_in_order_match_input` | `TrajectoryInOrderMatchInput` trajectory in order match 指標的輸入。 |
| `trajectory_any_order_match_input` | `TrajectoryAnyOrderMatchInput` trajectory match any order 指標的輸入。 |
| `trajectory_precision_input` | `TrajectoryPrecisionInput` trajectory precision 指標的輸入。 |
| `trajectory_recall_input` | `TrajectoryRecallInput` trajectory recall 指標的輸入。 |
| `trajectory_single_tool_use_input` | `TrajectorySingleToolUseInput` trajectory single tool use 指標的輸入。 |

## EvaluateInstancesResponse

EvaluationService.EvaluateInstances 的回應訊息。

| Fields ||
|---|---|
| `metric_results[]` | `MetricResult` 每個執行個體的指標結果。指標結果的順序保證與請求中執行個體的順序相同。 |
| Union field `evaluation_results`。評估結果將依照 EvaluationRequest.instances 中呈現的相同順序提供。 `evaluation_results` 只能是下列其中之一： ||
| `exact_match_results` | `ExactMatchResults` 自動指標評估結果。exact match 指標的結果。 |
| `bleu_results` | `BleuResults` bleu 指標的結果。 |
| `rouge_results` | `RougeResults` rouge 指標的結果。 |
| `fluency_result` | `FluencyResult` LLM 指標評估結果。一般文字產生指標，適用於其他類別。fluency 指標的結果。 |
| `coherence_result` | `CoherenceResult` coherence 指標的結果。 |
| `safety_result` | `SafetyResult` safety 指標的結果。 |
| `groundedness_result` | `GroundednessResult` groundedness 指標的結果。 |
| `fulfillment_result` | `FulfillmentResult` fulfillment 指標的結果。 |
| `summarization_quality_result` | `SummarizationQualityResult` 僅限摘要的指標。summarization quality 指標的結果。 |
| `pairwise_summarization_quality_result` | `PairwiseSummarizationQualityResult` pairwise summarization quality 指標的結果。 |
| `summarization_helpfulness_result` | `SummarizationHelpfulnessResult` summarization helpfulness 指標的結果。 |
| `summarization_verbosity_result` | `SummarizationVerbosityResult` summarization verbosity 指標的結果。 |
| `question_answering_quality_result` | `QuestionAnsweringQualityResult` 僅限問答的指標。question answering quality 指標的結果。 |
| `pairwise_question_answering_quality_result` | `PairwiseQuestionAnsweringQualityResult` pairwise question answering quality 指標的結果。 |
| `question_answering_relevance_result` | `QuestionAnsweringRelevanceResult` question answering relevance 指標的結果。 |
| `question_answering_helpfulness_result` | `QuestionAnsweringHelpfulnessResult` question answering helpfulness 指標的結果。 |
| `question_answering_correctness_result` | `QuestionAnsweringCorrectnessResult` question answering correctness 指標的結果。 |
| `pointwise_metric_result` | `PointwiseMetricResult` 通用指標。pointwise 指標的結果。 |
| `pairwise_metric_result` | `PairwiseMetricResult` pairwise 指標的結果。 |
| `tool_call_valid_results` | `ToolCallValidResults` 工具呼叫指標。tool call valid 指標的結果。 |
| `tool_name_match_results` | `ToolNameMatchResults` tool name match 指標的結果。 |
| `tool_parameter_key_match_results` | `ToolParameterKeyMatchResults` tool parameter key match 指標的結果。 |
| `tool_parameter_kv_match_results` | `ToolParameterKVMatchResults` tool parameter key value match 指標的結果。 |
| `comet_result` | `CometResult` 翻譯指標。Comet 指標的結果。 |
| `metricx_result` | `MetricxResult` Metricx 指標的結果。 |
| `trajectory_exact_match_results` | `TrajectoryExactMatchResults` trajectory exact match 指標的結果。 |
| `trajectory_in_order_match_results` | `TrajectoryInOrderMatchResults` trajectory in order match 指標的結果。 |
| `trajectory_any_order_match_results` | `TrajectoryAnyOrderMatchResults` trajectory any order match 指標的結果。 |
| `trajectory_precision_results` | `TrajectoryPrecisionResults` trajectory precision 指標的結果。 |
| `trajectory_recall_results` | `TrajectoryRecallResults` trajectory recall 指標的結果。 |
| `trajectory_single_tool_use_results` | `TrajectorySingleToolUseResults` trajectory single tool use 指標的結果。 |

## EvaluatedAnnotation

真陽性、偽陽性或偽陰性。

EvaluatedAnnotation 僅適用於切分維度為 `annotationSpec` 的 ModelEvaluationSlice。

| Fields ||
|---|---|
| `type` | `EvaluatedAnnotationType` 僅供輸出。 EvaluatedAnnotation 的類型。 |
| `predictions[]` | `Value` 僅供輸出。 模型預測的標註。 對於真陽性，有且僅有一個預測，且其符合 `ground_truths` 中唯一一個基準真相標註。 對於偽陽性，有且僅有一個預測，且其不符合對應 `data_item_view_id` 的任何基準真相標註。 對於偽陰性，會有零個或多個預測，這些預測與 `ground_truths` 中唯一一個基準真相標註相似，但不足以構成相符。 預測的結構定義儲存在 `ModelEvaluation.annotation_schema_uri` |
| `ground_truths[]` | `Value` 僅供輸出。 基準真相標註，即模型評估所用測試資料中存在的標註。 對於真陽性，有且僅有一個基準真相標註，且其符合 `predictions` 中唯一一個預測。 對於偽陽性，會有零個或多個基準真相標註與 `predictions` 中唯一一個預測相似，但不足以構成相符。 就偽陰性而言，有且僅有一個 ground truth 註解，與模型建立的任何預測皆不相符。 基準真相的結構定義儲存在 `ModelEvaluation.annotation_schema_uri` |
| `data_item_payload` | `Value` 僅供輸出。模型據以預測此 EvaluatedAnnotation 的資料項目酬載。 |
| `evaluated_data_item_view_id` | `string` 僅供輸出。 同一個上層 ModelEvaluation 下之 EvaluatedDataItemView 的 ID。 EvaluatedDataItemView 由 `data_item_payload` 上的所有基準真相與預測組成。 |
| `explanations[]` | `EvaluatedAnnotationExplanation` `predictions` 的解釋。 解釋中的每個元素表示針對一個解釋方法的解釋。 `EvaluatedAnnotationExplanation.explanation` 物件中的歸因清單對應到 `predictions` 清單。 例如，歸因清單中的第二個元素會解釋預測清單中的第二個元素。 |
| `error_analysis_annotations[]` | `ErrorAnalysisAnnotation` 模型錯誤分析結果的註解。 |

## EvaluatedAnnotationType

描述 EvaluatedAnnotation 的類型。類型是被決定的。

| Enums ||
|---|---|
| `EVALUATED_ANNOTATION_TYPE_UNSPECIFIED` | 無效的值。 |
| `TRUE_POSITIVE` | EvaluatedAnnotation 為真陽性。模型建立了一個預測，且有一個 ground truth 註解與該預測相符。 |
| `FALSE_POSITIVE` | EvaluatedAnnotation 為偽陽性。模型建立了一個預測，該預測與任何 ground truth 註解皆不相符。 |
| `FALSE_NEGATIVE` | EvaluatedAnnotation 為偽陰性。有一個 ground truth 註解，未被模型建立的任何預測相符。 |

## EvaluatedAnnotationExplanation

模型所產生預測的解釋結果。

| Fields ||
|---|---|
| `explanation_type` | `string` 解釋類型。 對於 AutoML 影像分類模型，可能的值為： - `image-integrated-gradients` - `image-xrai` |
| `explanation` | `Explanation` 解釋歸因回應的詳細資料。 |

## EvaluationConfig

微調工作的評估設定。

| Fields ||
|---|---|
| `metrics[]` | `Metric` 必填。用於評估的指標。 |
| `output_config` | `OutputConfig` 必填。評估輸出的設定。 |
| `autorater_config` | `AutoraterConfig` 選填。用於評估的 Autorater 設定。 |
| `inference_generation_config` | `GenerationConfig` 選填。推論產生與輸出的設定選項。若未設定，則使用預設產生參數。 |

## EvaluationDataset

用於評估的資料集。

| Fields ||
|---|---|
| Union field `source`。資料集的來源。 `source` 只能是下列其中之一： ||
| `gcs_source` | `GcsSource` Cloud Storage 來源存放資料集。 目前僅支援一個 Cloud Storage 檔案路徑。 |
| `bigquery_source` | `BigQuerySource` BigQuery 來源存放資料集。 |

## EvaluationParserConfig

用於剖析 LLM 回應的設定。其可用於剖析待評估的 LLM 回應，或來自以 LLM 為基礎的指標/Autoraters 的 LLM 回應。

| Fields ||
|---|---|
| Union field `parser`。要使用的剖析器。 `parser` 只能是下列其中之一： ||
| `custom_code_parser_config` | `CustomCodeParserConfig` 選填。 使用自訂程式碼解析 LLM 回應。 |

## CustomCodeParserConfig

使用自訂程式碼解析 LLM 回應的設定。

| Fields ||
|---|---|
| `parsing_function` | `string` 必填。 用於解析結果的 Python 函式。 此函式應定義在此字串內。 此函式接受字串清單（LLM 回應），並應傳回字典清單（用於評分規準）或單一字典（用於指標結果）。 範例函式簽章：def parse(responses: list\[str\]) -\> list\[dict\[str, Any\]\] \| dict\[str, Any\]: 解析評分規準時，傳回字典清單，其中每個字典代表一個 Rubric。 評分規準範例：\[ { "content": {"property": {"description": "The response is factual."}}, "type": "FACTUALITY", "importance": "HIGH" }, { "content": {"property": {"description": "The response is fluent."}}, "type": "FLUENCY", "importance": "MEDIUM" } \] 解析評論結果時，傳回代表 MetricResult 的字典。 指標結果範例：{ "score": 0.8, "explanation": "The model followed most instructions.", "rubric_verdicts": \[...\] } ... 用於結果擷取與彙總的程式碼 |

## Event

描述血緣圖中 Artifact 與 Execution 之間關係的邊。

| Fields ||
|---|---|
| `artifact` | `string` 必填。事件中 Artifact 的相對資源名稱。 |
| `execution` | `string` 僅供輸出。事件中 Execution 的相對資源名稱。 |
| `event_time` | `Timestamp` 僅供輸出。 事件發生的時間。 |
| `type` | `Type` 必填。事件的類型。 |
| `labels` | `map<string, string>` 用於標註事件的使用者定義中繼資料標籤。 標籤鍵與值不得超過 64 個字元（Unicode 碼點），且只能包含小寫字母、數字、底線與連字號。 允許使用國際字元。 單一事件最多可關聯 64 個使用者標籤（系統標籤不計入）。 如需更多資訊與標籤範例，請參閱 <https://goo.gl/xmQnxf>。 系統保留的標籤鍵以 "aiplatform.googleapis.com/" 為前綴，且不可變更。 |

## Type

描述事件的 Artifact 是 Execution 的輸入還是輸出。

| Enums ||
|---|---|
| `TYPE_UNSPECIFIED` | 未指定是 Execution 的輸入還是輸出。 |
| `INPUT` | Execution 的輸入。 |
| `OUTPUT` | Execution 的輸出。 |

## EventActions

動作是事件中由代理執行的部分。

| Fields ||
|---|---|
| `skip_summarization` | `bool` 選填。 若為 true，就不會呼叫模型來摘要函式回應。 僅用於 function_response 事件。 |
| `state_delta` | `Struct` 選填。表示事件正在以指定的差異更新狀態。 |
| `artifact_delta` | `map<string, int32>` 選填。表示事件正在更新成品。鍵是檔案名稱，值是版本。 |
| `escalate` | `bool` 選填。代理正在升級至更高層級的代理。 |
| `requested_auth_configs` | `Struct` 選填。僅在工具回應表示工具請求 euc 時才會設定。Struct 鍵是函式呼叫 ID，因為一個函式呼叫回應（來自模型）可能對應多個函式呼叫。Struct 值是所需的驗證設定，可以是另一個 struct。 |
| `transfer_agent` | `string` 選填。若已設定，事件會轉移至指定的代理。 |

## EventMetadata

與 LLM 回應事件相關的中繼資料。

| Fields ||
|---|---|
| `grounding_metadata` | `GroundingMetadata` 選填。 啟用接地時傳回給用戶端的中繼資料。 |
| `partial` | `bool` 選填。表示文字內容是否為未完成文字串流的一部分。僅用於串流模式，且內容為純文字時。 |
| `turn_complete` | `bool` 選填。表示模型的回應是否完整。僅用於串流模式。 |
| `interrupted` | `bool` 選填。表示 LLM 在產生內容時是否遭到中斷的旗標。通常是因為使用者在雙向串流期間中斷。 |
| `long_running_tool_ids[]` | `string` 選填。長時間執行之函式呼叫的 ID 集合。代理用戶端可從此欄位得知哪個函式呼叫為長時間執行。僅對函式呼叫事件有效。 |
| `branch` | `string` 選填。事件的分支。格式如 agent_1.agent_2.agent_3，其中 agent_1 是 agent_2 的父系，agent_2 是 agent_3 的父系。當多個子代理不應看到其同層代理的對話記錄時，會使用分支。 |
| `custom_metadata` | `Struct` LlmResponse 的自訂中繼資料。 |
| `input_transcription` | `Transcription` 選填。使用者輸入的音訊轉錄。 |
| `output_transcription` | `Transcription` 選填。模型輸出的音訊轉錄。 |

## ExactMatchInput

exact match 指標的輸入。

| Fields ||
|---|---|
| `metric_spec` | `ExactMatchSpec` 必填。 exact match 指標的規格。 |
| `instances[]` | `ExactMatchInstance` 必填。 重複的 exact match 執行個體。 |

## ExactMatchInstance

exact match 執行個體的規格。

| Fields ||
|---|---|
| `prediction` | `string` 必填。 受評模型的輸出。 |
| `reference` | `string` 必填。 用來與預測結果比較的標準答案。 |

## ExactMatchMetricValue

執行個體的精確比對指標值。

| Fields ||
|---|---|
| `score` | `float` 僅供輸出。精確比對分數。 |

## ExactMatchResults

exact match 指標的結果。

| Fields ||
|---|---|
| `exact_match_metric_values[]` | `ExactMatchMetricValue` 僅供輸出。Exact match 指標值。 |

## ExactMatchSpec

此類型沒有欄位。
完全相符指標的規格 - 若預測與參考完全相符則傳回 1，否則傳回 0。

## Examples

以範例為基礎的可解釋性，會從提供的資料集傳回最近鄰。

| Fields ||
|---|---|
| `neighbor_count` | `int32` 查詢範例時要傳回的鄰近項目數量。 |
| Union field `source`。`source` 只能是下列其中之一： ||
| `example_gcs_source` | `ExampleGcsSource` Cloud Storage 輸入執行個體。 |
| Union field `config`。`config` 只能是下列其中之一： ||
| `nearest_neighbor_search_config` | `Value` 產生索引的完整設定，其語意與 `metadata` 相同，且應符合 [NearestNeighborSearchConfig](https://cloud.google.com/vertex-ai/docs/explainable-ai/configuring-explanations-example-based#nearest-neighbor-search-config). |
| `presets` | `Presets` 簡化的預設設定，會根據查詢時期望的速度與精確度取捨以及模態，自動設定設定值。 |

## ExampleGcsSource

Cloud Storage 輸入執行個體。

| Fields ||
|---|---|
| `data_format` | `DataFormat` 提供執行個體的格式，如果未指定，假設為 JSONL 格式。目前僅支援 JSONL 格式。 |
| `gcs_source` | `GcsSource` 輸入執行個體的 Cloud Storage 位置。 |

## DataFormat

輸入範例執行個體的格式。

| Enums ||
|---|---|
| `DATA_FORMAT_UNSPECIFIED` | 格式未指定，在未設定時使用。 |
| `JSONL` | 範例會儲存在 JSONL 檔案中。 |

## ExamplesOverride

以範例為基礎的解說覆寫。

| Fields ||
|---|---|
| `neighbor_count` | `int32` 要傳回的鄰近項目數量。 |
| `crowding_count` | `int32` 要傳回的具有相同擁擠標籤的鄰近項目數量。 |
| `restrictions[]` | `ExamplesRestrictionsNamespace` 將產生的最近鄰近項目限制為符合這些限制條件。 |
| `return_embeddings` | `bool` 若為 true，則傳回嵌入向量，而非鄰近項目。 |
| `data_format` | `DataFormat` 每次呼叫所提供資料的格式。 |

## DataFormat

資料格式列舉。

| Enums ||
|---|---|
| `DATA_FORMAT_UNSPECIFIED` | 未指定的格式。不得使用。 |
| `INSTANCES` | 提供的資料是一組模型輸入。 |
| `EMBEDDINGS` | 提供的資料是一組嵌入向量。 |

## ExamplesRestrictionsNamespace

以範例為基礎的解說覆寫的限制命名空間。

| Fields ||
|---|---|
| `namespace_name` | `string` 命名空間名稱。 |
| `allow[]` | `string` 允許的標籤清單。 |
| `deny[]` | `string` 拒絕的標籤清單。 |

## ExecutableCode

模型產生且預期會被執行的程式碼，以及傳回給模型的結果。

在使用 `CodeExecution` 工具時產生，程式碼會自動執行，並同時產生對應的 `CodeExecutionResult`。

| Fields ||
|---|---|
| `language` | `Language` 必填。`code` 的程式設計語言。 |
| `code` | `string` 必填。要執行的程式碼。 |
| `id` | `string` 選填。 `ExecutableCode` 部分的專屬識別碼。伺服器會傳回具有相符 `id` 的 `CodeExecutionResult`。 |

## Language

產生程式碼支援的程式設計語言。

| Enums ||
|---|---|
| `LANGUAGE_UNSPECIFIED` | 未指定語言。不應使用此值。 |
| `PYTHON` | Python \>= 3.10，並提供 numpy 與 simpy。 |

## ExecuteCodeRequest

`SandboxEnvironmentExecutionService.ExecuteCode` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。 要執行之沙箱環境的資源名稱。 格式：`projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}` |
| `inputs[]` | `Chunk` 必填。用於無狀態程式碼執行的輸入內容。 |

## ExecuteCodeResponse

`SandboxEnvironmentExecutionService.ExecuteCode` 的回應訊息。

| Fields ||
|---|---|
| `outputs[]` | `Chunk` 沙箱環境的輸出。 |

## ExecuteSandboxEnvironmentRequest

用於 \[SandboxEnvironmentExecutionService.Execute\]\[\] 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。 要執行之沙箱環境的資源名稱。 格式：`projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}/sandboxEnvironments/{sandbox_environment}` |
| `inputs[]` | `Chunk` 必填。沙箱環境的輸入。 |

## ExecuteSandboxEnvironmentResponse

\[SandboxEnvironmentExecutionService.Execute\]\[\] 的回應訊息。

| Fields ||
|---|---|
| `outputs[]` | `Chunk` 沙箱環境的輸出。 |

## Execution

一般執行的執行個體。

| Fields ||
|---|---|
| `name` | `string` 僅供輸出。Execution 的資源名稱。 |
| `display_name` | `string` 使用者提供的 Execution 顯示名稱。長度最多可為 128 個 Unicode 字元。 |
| `state` | `State` 此 Execution 的狀態。這是 Execution 的屬性，不代表或記錄任何進行中的程序。此屬性由用戶端（例如 Agent Platform Pipelines）管理，系統不會規定或檢查狀態轉換的有效性。 |
| `etag` | `string` 用於執行一致讀取-修改-寫入更新的 eTag。若未設定，會進行盲目「覆寫」更新。 |
| `labels` | `map<string, string>` 用於組織 Execution 的使用者定義中繼資料標籤。 標籤鍵與值不得超過 64 個字元（Unicode 碼點），且只能包含小寫字母、數字、底線與連字號。 允許使用國際字元。 單一 Execution 最多可關聯 64 個使用者標籤（系統標籤不計入）。 |
| `create_time` | `Timestamp` 僅供輸出。 此 Execution 的建立時間戳記。 |
| `update_time` | `Timestamp` 僅供輸出。 此 Execution 上次更新時的時間戳記。 |
| `schema_title` | `string` 描述中繼資料的結構描述標題。結構描述標題與版本應已在先前的 Create Schema 呼叫中註冊。兩者會一併做為唯一識別碼，用於識別本機中繼資料存放區中的結構描述。 |
| `schema_version` | `string` 要使用的 `schema_title` 中結構描述版本。結構描述標題與版本應已在先前的 Create Schema 呼叫中註冊。兩者會一併做為唯一識別碼，用於識別本機中繼資料存放區中的結構描述。 |
| `metadata` | `Struct` Execution 的屬性。頂層中繼資料索引鍵的前後空格將會被修剪。此欄位的容量不得超過 200KB。 |
| `description` | `string` Execution 的描述 |

## State

描述 Execution 的狀態。

| Enums ||
|---|---|
| `STATE_UNSPECIFIED` | Execution 的未指定狀態。 |
| `NEW` | Execution 為新建。 |
| `RUNNING` | Execution 正在執行。 |
| `COMPLETE` | Execution 已完成執行。 |
| `FAILED` | Execution 已失敗。 |
| `CACHED` | Execution 透過快取命中完成。 |
| `CANCELLED` | Execution 已取消。 |

## ExplainRequest

`PredictionService.Explain` 的請求訊息。

| Fields ||
|---|---|
| `endpoint` | `string` 必填。要求提供解說服務的 Endpoint 名稱。格式：`projects/{project}/locations/{location}/endpoints/{endpoint}` |
| `instances[]` | `Value` 必填。 作為解釋呼叫輸入的執行個體。 每個 DeployedModel 對於其每個請求支援的執行個體數量可能會有上限；超過上限時，若是 AutoML 模型，解釋呼叫會發生錯誤；若是客戶建立的模型，則行為會如該模型所記載。 任何單一執行個體的結構定義可透過 Endpoint 的 DeployedModels 的 `Model's` `PredictSchemata's` `instance_schema_uri` 指定。 |
| `parameters` | `Value` 控管預測的參數。參數的結構描述可透過 Endpoint 的 DeployedModels 的 `Model's ` `PredictSchemata's` `parameters_schema_uri` 指定。 |
| `explanation_spec_override` | `ExplanationSpecOverride` 若有指定，會覆寫 DeployedModel 的 `explanation_spec`。 可用於以不同設定解釋預測結果，例如：- 解釋前 5 名預測結果，而非前 1 名；- 增加歸因方法的路徑數或步數，以減少近似誤差；- 使用不同的基準來解釋預測結果。 |
| `deployed_model_id` | `string` 若有指定，此 ExplainRequest 將由所選的 DeployedModel 提供服務，並覆寫 `Endpoint.traffic_split`。 |

## ExplainResponse

`PredictionService.Explain` 的回應訊息。

| Fields ||
|---|---|
| `explanations[]` | `Explanation` 模型 `PredictResponse.predictions` 的解釋。 其元素數量與要解釋的 `instances` 相同。 |
| `deployed_model_id` | `string` 提供此解釋之 Endpoint 的 DeployedModel ID。 |
| `predictions[]` | `Value` 屬於預測呼叫輸出之預測結果。 與 `PredictResponse.predictions` 相同。 |

## Explanation

模型針對指定 `instance` 產生之預測（提供於 `PredictResponse.predictions`）的說明。

| Fields ||
|---|---|
| `attributions[]` | `Attribution` 僅供輸出。 依預測輸出分組的特徵歸因。 對於僅預測一個輸出的模型，例如僅預測一個分數的迴歸模型，只有一個歸因會解釋預測輸出。 對於預測多個輸出的模型，例如預測多個類別的多類別模型，每個元素會解釋一個特定項目。`Attribution.output_index` 可用來識別此歸因所解釋的輸出。 根據預設，我們會為預測類別提供 Shapley 值。 不過，您也可以設定解釋請求，為任何其他類別產生 Shapley 值。 例如，若模型預測核准貸款申請的機率為 `0.4`，則模型的決策是拒絕該申請，因為 `p(reject) = 0.6 > p(approve) = 0.4`，且預設的 Shapley 值會針對拒絕決策計算，而不是核准，即使後者可能是正類別。 若使用者設定 `ExplanationParameters.top_k`，歸因會依 `instance_output_value` 以遞減順序排序。 若指定 `ExplanationParameters.output_indices`，歸因會依 `Attribution.output_index` 儲存，順序與其出現在 output_indices 中的順序相同。 |
| `neighbors[]` | `Neighbor` 僅供輸出。 範例式解釋的最近鄰清單。 對於已啟用範例說明功能的部署模型，attributions 欄位為空，改為填入 neighbors 欄位。 |

## ExplanationMetadata

描述模型用於說明之輸入與輸出的中繼資料。

| Fields ||
|---|---|
| `inputs` | ``map<string, `InputMetadata`>`` 必填。 從特徵名稱到特徵輸入中繼資料的對應表。 鍵是特徵的名稱。 值是特徵的規格。 空的 InputMetadata 是有效的。 它描述一個文字特徵，其名稱指定為 `ExplanationMetadata.inputs` 中的鍵。 空特徵的基準由 Agent Platform 選擇。 對於 Agent Platform 提供的 Tensorflow 映像，鍵可以是該特徵的任何易記名稱。 一旦指定，`featureAttributions` 會以此鍵作為索引鍵（若未與其他特徵分組）。 對於自訂映像，鍵必須與 `instance` 中的鍵相符。 |
| `outputs` | ``map<string, `OutputMetadata`>`` 必填。 從輸出名稱到輸出中繼資料的對應表。 對於 Agent Platform 提供的 Tensorflow 映像檔，鍵可以是任何由任何 UTF-8 字元組成的使用者定義字串。 對於自訂映像檔，鍵是待解釋預測中輸出欄位的名稱。 目前只允許一個鍵。 |
| `feature_attributions_schema_uri` | `string` 指向儲存在 Google Cloud Storage 上的 YAML 檔案，說明 `feature attributions` 的格式。結構描述定義為 OpenAPI 3.0.2 [結構描述物件](https://github.com/OAI/OpenAPI-Specification/blob/main/versions/3.0.2.md#schemaObject)。AutoML 表格模型一律由 Agent Platform 填入此欄位。注意：輸出時提供的 URI 可能與輸入時提供的不同，包括 URI 配置。輸出 URI 會指向使用者僅有讀取權限的位置。 |
| `latent_space_source` | `string` 產生嵌入的來源名稱，供範例式解釋使用。 |

## InputMetadata

特徵輸入的中繼資料。

除了 `InputMetadata.input_baselines` 之外的欄位，僅適用於使用 Agent Platform 提供之 Tensorflow 映像檔的模型。

| Fields ||
|---|---|
| `input_baselines[]` | `Value` 此特徵的基準線輸入。如果未指定基準線，Agent Platform 會為此特徵選擇基準線。如果指定了多個基準線，Agent Platform 會在 `Attribution.feature_attributions` 中傳回這些基準線的平均歸因。對於 Agent Platform 提供的 Tensorflow 圖片（1.x 和 2.x），每個基準線的形狀必須與輸入張量的形狀相符。如果提供純量，系統會廣播至與輸入張量相同的形狀。對於自訂圖片，基準線元素的格式必須與 `instance`\[\] 中特徵輸入的格式相同。任何單一執行個體的結構描述可透過 Endpoint 的 DeployedModels 的 `Model's` `PredictSchemata's` `instance_schema_uri` 指定。 |
| `input_tensor_name` | `string` 此特徵的輸入張量名稱。必填，僅適用於 Agent Platform 提供的 Tensorflow 圖片。 |
| `encoding` | `Encoding` 定義特徵如何編碼至輸入張量。預設為 IDENTITY。 |
| `modality` | `string` 特徵的模態。有效值為：numeric、image。預設為 numeric。 |
| `feature_value_domain` | `FeatureValueDomain` 輸入特徵值的網域詳細資料。例如最小值／最大值、如果已正規化則為原始平均值或標準差。 |
| `indices_tensor_name` | `string` 指定輸入張量值的索引。只有在輸入張量為稀疏表示時才需要。如要進一步瞭解，請參閱 Tensorflow 說明文件：<https://www.tensorflow.org/api_docs/python/tf/sparse/SparseTensor>。 |
| `dense_shape_tensor_name` | `string` 指定輸入值在輸入為稀疏表示時的形狀。如要進一步瞭解，請參閱 Tensorflow 說明文件：<https://www.tensorflow.org/api_docs/python/tf/sparse/SparseTensor>。 |
| `index_feature_mapping[]` | `string` 輸入張量中每個索引的特徵名稱清單。當輸入 `InputMetadata.encoding` 為 BAG_OF_FEATURES、BAG_OF_FEATURES_SPARSE、INDICATOR 時為必填。 |
| `encoded_tensor_name` | `string` 編碼張量是輸入張量的轉換。如果選擇 `Integrated Gradients attribution` 或 `XRAI attribution`，且輸入張量不可微分，則必須提供。編碼張量會在輸入張量由查詢表編碼時產生。 |
| `encoded_baselines[]` | `Value` 編碼張量的基準線清單。每個基準線的形狀應與編碼張量的形狀相符。如果提供純量，Agent Platform 會廣播至與編碼張量相同的形狀。 |
| `visualization` | `Visualization` 圖片解釋的視覺化設定。 |
| `group_name` | `string` 輸入所屬群組的名稱。具有相同群組名稱的特徵在計算歸因時會被視為一個特徵。分組在一起的特徵在值上可以有不同的形狀。如果提供此欄位，`Attribution.feature_attributions` 中會產生一個以群組名稱為鍵的單一歸因。 |

## Encoding

定義特徵的編碼方式。預設為 IDENTITY。

| Enums ||
|---|---|
| `ENCODING_UNSPECIFIED` | 預設值。這與 IDENTITY 相同。 |
| `IDENTITY` | 張量代表一個特徵。 |
| `BAG_OF_FEATURES` | 張量代表一袋特徵，其中每個索引對應到一個特徵。此編碼必須提供 `InputMetadata.index_feature_mapping`。 例如：input = [27, 6.0, 150] index_feature_mapping = ["age", "height", "weight"] |
| `BAG_OF_FEATURES_SPARSE` | 張量代表一袋特徵，其中每個索引對應到一個特徵。 張量中的零值表示特徵不存在。此編碼必須提供 `InputMetadata.index_feature_mapping`。 例如：input = [2, 0, 5, 0, 1] index_feature_mapping = ["a", "b", "c", "d", "e"] |
| `INDICATOR` | 張量是二進位值清單，代表特徵是否存在（1 表示存在）。此編碼必須提供 `InputMetadata.index_feature_mapping`。 例如：input = [1, 0, 1, 0, 1] index_feature_mapping = ["a", "b", "c", "d", "e"] |
| `COMBINED_EMBEDDING` | 張量會編碼成一維陣列，並由編碼後的張量表示。此編碼必須提供 `InputMetadata.encoded_tensor_name`。 例如：input = ["This", "is", "a", "test", "."] encoded = [0.1, 0.2, 0.3, 0.4, 0.5] |
| `CONCAT_EMBEDDING` | 當輸入張量編碼成二維陣列並由編碼後的張量表示時，請選取此編碼。此編碼必須提供 `InputMetadata.encoded_tensor_name`。 編碼後張量形狀的第一個維度與輸入張量的形狀相同。 例如：input = ["This", "is", "a", "test", "."] encoded = [[0.1, 0.2, 0.3, 0.4, 0.5], [0.2, 0.1, 0.4, 0.3, 0.5], [0.5, 0.1, 0.3, 0.5, 0.4], [0.5, 0.3, 0.1, 0.2, 0.4], [0.4, 0.3, 0.2, 0.5, 0.1]] |

## FeatureValueDomain

輸入特徵值的網域詳細資料。 提供有關該特徵的數值資訊，例如其範圍（最小值、最大值）。 如果特徵已經過前置處理（例如 z-scoring），則會提供如何還原原始特徵的資訊。 例如，若輸入特徵是影像，且已經過前置處理以取得平均值為 0 與標準差 = 1 的值，則 original_mean 與 original_stddev 會指涉取得輸入特徵（平均值 = 0 且標準差 = 1）之原始特徵（例如影像張量）的平均值與標準差。

| Fields ||
|---|---|
| `min_value` | `float` 此特徵允許的最小值。 |
| `max_value` | `float` 此特徵允許的最大值。 |
| `original_mean` | `float` 如果此輸入特徵已正規化為平均值 0，original_mean 會指定正規化之前網域的平均值。 |
| `original_stddev` | `float` 如果此輸入特徵已正規化為標準差 1.0，original_stddev 會指定正規化之前網域的標準差。 |

## Visualization

圖片解釋的視覺化設定。

| Fields ||
|---|---|
| `type` | `Type` 圖片視覺化的類型。僅適用於 `Integrated Gradients attribution`。OUTLINES 會顯示歸因區域，PIXELS 則顯示每個像素的歸因。預設為 OUTLINES。 |
| `polarity` | `Polarity` 是否只突顯具有正貢獻、負貢獻或兩者皆有的像素。預設為 POSITIVE。 |
| `color_map` | `ColorMap` 用於突顯區域的色彩配置。`Integrated Gradients attribution` 預設為 PINK_GREEN，以綠色顯示正歸因，以粉紅色顯示負歸因。`XRAI attribution` 預設為 VIRIDIS，以黃色突顯最具影響力的區域，以藍色突顯影響力最小的區域。 |
| `clip_percent_upperbound` | `float` 從突顯區域中排除高於指定百分位數的歸因。將 clip_percent_upperbound 與 clip_percent_lowerbound 一起使用，有助於過濾雜訊，並更容易看到強烈歸因的區域。預設值為 99.9。 |
| `clip_percent_lowerbound` | `float` 從突顯區域中排除低於指定百分位數的歸因。預設值為 62。 |
| `overlay_type` | `OverlayType` 原始圖片在視覺化中的顯示方式。調整覆蓋層有助於提高視覺清晰度（如果原始圖片使視覺化難以查看）。預設為 NONE。 |

## ColorMap

用於醒目顯示區域的色彩配置。

| Enums ||
|---|---|
| `COLOR_MAP_UNSPECIFIED` | 不應使用。 |
| `PINK_GREEN` | 正向：綠色。負向：粉紅色。 |
| `VIRIDIS` | Viridis 色圖：一種在感知上均勻的色彩對應，對色盲使用者而言較容易看見，且會從黃色進展到綠色再到藍色。正向：黃色。負向：藍色。 |
| `RED` | 正向：紅色。負向：紅色。 |
| `GREEN` | 正向：綠色。負向：綠色。 |
| `RED_GREEN` | 正向：綠色。負向：紅色。 |
| `PINK_WHITE_GREEN` | PiYG 調色盤。 |

## OverlayType

原始影像在視覺化中的顯示方式。

| Enums ||
|---|---|
| `OVERLAY_TYPE_UNSPECIFIED` | 預設值。這與 NONE 相同。 |
| `NONE` | 無疊加層。 |
| `ORIGINAL` | 歸因會顯示在原始影像上方。 |
| `GRAYSCALE` | 歸因會顯示在原始影像的灰階版本上方。 |
| `MASK_BLACK` | 歸因會用作遮罩，以顯示影像中具預測性的部分，並隱藏不具預測性的部分。 |

## Polarity

是否只突顯具有正貢獻、負貢獻或兩者皆有的像素。預設為 POSITIVE。

| Enums ||
|---|---|
| `POLARITY_UNSPECIFIED` | 預設值。這與 POSITIVE 相同。 |
| `POSITIVE` | 醒目顯示對模型預測最具影響力的像素/輪廓。 |
| `NEGATIVE` | 將 polarity 設為 negative 會醒目顯示不會導致 models's 目前預測的區域。 |
| `BOTH` | 同時顯示正向與負向歸因。 |

## Type

影像視覺化的類型。 僅適用於 `Integrated Gradients attribution`。

| Enums ||
|---|---|
| `TYPE_UNSPECIFIED` | 不應使用。 |
| `PIXELS` | 顯示哪個像素對影像預測有貢獻。 |
| `OUTLINES` | 透過勾勒區域來顯示哪個區域對影像預測有貢獻。 |

## OutputMetadata

待說明之預測輸出的中繼資料。

| Fields ||
|---|---|
| `output_tensor_name` | `string` 輸出張量的名稱。必填，僅適用於 Agent Platform 提供的 Tensorflow 圖片。 |
| Union field `display_name_mapping`。定義如何將 `Attribution.output_index` 對應至 `Attribution.output_display_name`。 如果這兩個欄位都未指定，就不會填入 `Attribution.output_display_name`。 `display_name_mapping` 只能是下列其中之一： ||
| `index_display_name_mapping` | `Value` 索引與顯示名稱之間的靜態對應。如果輸出是確定性的 n 維陣列（例如多類別模型中，所有類別分數依預先定義順序排列的清單），請使用此欄位。如果輸出是非確定性的（例如模型產生前 K 個類別，或依值排序輸出），則不可行。值的形狀必須是字串的 n 維陣列。維度數量必須與要解釋的輸出相符。`Attribution.output_display_name` 是透過 `Attribution.output_index` 在對應表中定位來填入。 |
| `display_name_mapping_key` | `string` 指定預測中要用來尋找顯示名稱的欄位名稱。如果預測包含輸出的顯示名稱，請使用此欄位。預測中的顯示名稱必須與輸出具有相同的形狀，以便透過 `Attribution.output_index` 為特定輸出定位。 |

## ExplanationMetadataOverride

可在 `online explanation` 時覆寫的 `ExplanationMetadata` 項目。

| Fields ||
|---|---|
| `inputs` | ``map<string, `InputMetadataOverride`>`` 必填。 覆寫特徵的 `input metadata`。 鍵是要覆寫之特徵的名稱。 此處指定的鍵必須存在於要覆寫的輸入中繼資料中。 若未在此指定某個特徵，則不會覆寫對應特徵的輸入中繼資料。 |

## InputMetadataOverride

要覆寫的 `input metadata` 項目。

| Fields ||
|---|---|
| `input_baselines[]` | `Value` 此特徵的基準輸入。 這會覆寫對應特徵之輸入中繼資料中 `ExplanationMetadata.InputMetadata` 物件的 `input_baseline` 欄位。 若未指定，則不會覆寫原始基準。 |

## ExplanationParameters

用於設定 Model 預測結果解釋的參數。

| Fields ||
|---|---|
| `top_k` | `int32` 如果填入，系統會傳回輸出中前 K 個索引的歸因（預設為 1）。僅適用於預測多個輸出的模型（例如多類別模型）。如果設為 -1，系統會傳回所有輸出的解釋。 |
| `output_indices` | `ListValue` 如果填入，僅傳回 `output_index` 包含在 output_indices 中的歸因。必須是整數的 ndarray，且形狀與所解釋的輸出相同。如果未填入，系統會傳回輸出中 `top_k` 個索引的歸因。如果 top_k 和 output_indices 皆未填入，系統會傳回輸出的 argmax 索引。僅適用於預測多個輸出的模型（例如預測多個類別的多類別模型）。 |
| Union field `method`。`method` 只能是下列其中之一： ||
| `sampled_shapley_attribution` | `SampledShapleyAttribution` 一種歸因方法，可近似計算對預測標籤有貢獻之特徵的 Shapley 值。系統會使用取樣策略來近似該值，而不是考量特徵的所有子集。如要瞭解模型詳細資料，請參閱這篇論文：<https://arxiv.org/abs/1306.4265>。 |
| `integrated_gradients_attribution` | `IntegratedGradientsAttribution` 一種歸因方法，可計算 Aumann-Shapley 值，並利用模型完全可微分的結構。如要進一步瞭解，請參閱這篇論文：<https://arxiv.org/abs/1703.01365> |
| `xrai_attribution` | `XraiAttribution` 一種歸因方法，可將 Integrated Gradients 歸因重新分配至分割區域，並利用模型完全可微分的結構。如要進一步瞭解，請參閱這篇論文：<https://arxiv.org/abs/1906.02825> XRAI 目前在自然圖片（例如房屋或動物的照片）上的表現較佳。如果圖片是在人工環境（例如實驗室或製造產線）中拍攝，或來自診斷設備（例如 X 光或品質控管攝影機），請改用 Integrated Gradients。 |
| `examples` | `Examples` 範例式解釋，會傳回提供的資料集中最近的鄰近項目。 |

## ExplanationSpec

模型說明的規格。

| Fields ||
|---|---|
| `parameters` | `ExplanationParameters` 必填。設定解釋模型預測方式的參數。 |
| `metadata` | `ExplanationMetadata` 選填。描述模型輸入與輸出以供解釋的中繼資料。 |

## ExplanationSpecOverride

可在 `online explanation` 時覆寫的 `ExplanationSpec` 項目。

| Fields ||
|---|---|
| `parameters` | `ExplanationParameters` 要覆寫的參數。請注意，歸因方法無法變更。若未指定，則不覆寫任何參數。 |
| `metadata` | `ExplanationMetadataOverride` 要覆寫的中繼資料。若未指定，則不覆寫任何中繼資料。 |
| `examples_override` | `ExamplesOverride` 以範例為基礎的解說參數覆寫。 |

## ExportDataConfig

說明要匯出資料集的哪一部分、匯出的目的地，以及如何匯出。

| Fields ||
|---|---|
| `annotations_filter` | `string` 用於篩選要匯出 Dataset 哪一部分的運算式。 只有符合此篩選條件的標註會被匯出。 篩選語法與 `ListAnnotations` 中相同。 |
| `saved_query_id` | `string` 由 `ExportDataRequest.name` 指定之 Dataset 下，用於篩選訓練用標註的 SavedQuery（標註集）ID。 僅用於自訂訓練資料匯出的使用案例。 僅適用於具有 SavedQueries 的 Dataset。 只有與此 SavedQuery 相關聯的 Annotations 會分別用於訓練。 與 `annotations_filter` 搭配使用時，用於訓練的 Annotations 會同時依 `saved_query_id` 與 `annotations_filter` 進行篩選。 `saved_query_id` 與 `annotation_schema_uri` 應只指定其中一個，因為兩者代表相同的事物：問題類型。 |
| `annotation_schema_uri` | `string` 指向描述標註結構定義之 YAML 檔案的 Cloud Storage URI。 結構定義是以 OpenAPI 3.0.2 [Schema Object](https://github.com/OAI/OpenAPI-Specification/blob/main/versions/3.0.2.md#schemaObject) 定義。可在此使用的結構定義檔案位於 gs://google-cloud-aiplatform/schema/dataset/annotation/，請注意所選的結構定義必須與 `ExportDataRequest.name` 指定之資料集的 `metadata` 一致。 僅用於自訂訓練資料匯出的使用案例。 僅適用於具有 DataItems 和 Annotations 的資料集。 只有同時符合此結構描述、且屬於未被切分方法忽略的 DataItems 的 Annotations，才會分別用於訓練、驗證或測試角色，取決於其所在 DataItem 的角色。 與 `annotations_filter` 搭配使用時，用於訓練的 Annotations 會同時依 `annotations_filter` 與 `annotation_schema_uri` 進行篩選。 |
| `export_use` | `ExportUse` 指出匯出檔案的用途。 |
| Union field `destination`。輸出的目的地。 `destination` 只能是下列其中之一： ||
| `gcs_destination` | `GcsDestination` 要寫入輸出的 Google Cloud Storage 位置。 在給定目錄中，將建立一個新目錄，名稱為：`export-data-<dataset-display-name>-<timestamp-of-export-call>`，其中 timestamp 採用 YYYY-MM-DDThh:mm:ss.sssZ ISO-8601 格式。 所有匯出輸出都會寫入該目錄。 在該目錄內，具有相同結構定義的註解會分組到子目錄中，這些子目錄會以對應註解的結構定義標題命名。 在這些子目錄內，將建立一個 schema.yaml 來說明輸出格式。 |
| Union field `split`。關於匯出資料應如何在訓練集、驗證集與測試集之間分割的指示。 `split` 只能是下列其中之一： ||
| `fraction_split` | `ExportFractionSplit` 根據定義各集合大小的比例進行分割。 |
| `filter_split` | `ExportFilterSplit` 依據為各集合提供的篩選器進行切分。 |

## ExportUse

ExportUse 指出匯出檔案的用途。它會限制檔案目的地、格式、要匯出的註解、是否允許匯出未註解的資料，以及是否要將檔案複製到暫存 Cloud Storage bucket。

| Enums ||
|---|---|
| `EXPORT_USE_UNSPECIFIED` | 一般使用者匯出。 |
| `CUSTOM_CODE_TRAINING` | 自訂程式碼訓練用匯出。 |

## ExportDataOperationMetadata

`DatasetService.ExportData` 的執行階段作業資訊。

| Fields ||
|---|---|
| `generic_metadata` | `GenericOperationMetadata` 作業中繼資料的共通部分。 |
| `gcs_output_directory` | `string` Google Cloud Storage 目錄，其路徑以 '/' 結尾。匯出的資料會儲存在該目錄中。 |

## ExportDataRequest

`DatasetService.ExportData` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。資料集資源的名稱。格式：`projects/{project}/locations/{location}/datasets/{dataset}` |
| `export_config` | `ExportDataConfig` 必填。所需的輸出位置。 |

## ExportDataResponse

`DatasetService.ExportData` 的回應訊息。

| Fields ||
|---|---|
| `exported_files[]` | `string` 在此次匯出作業中匯出的所有檔案。對於自訂程式碼訓練匯出，只有三個（訓練、驗證與測試）萬用字元格式的 Cloud Storage 路徑會被填入（例如 gs://.../training-\*）。 |
| `data_stats` | `DataStats` 僅適用於自訂程式碼訓練匯出的使用案例。記錄資料統計資料，也就是在匯出作業期間計算的訓練／驗證／測試項目／註解數量。 |

## ExportFeatureValuesOperationMetadata

匯出 Features 值的作業詳細資訊。

| Fields ||
|---|---|
| `generic_metadata` | `GenericOperationMetadata` Featurestore 匯出特徵值的作業中繼資料。 |

## ExportFeatureValuesRequest

`FeaturestoreService.ExportFeatureValues` 的請求訊息。

| Fields ||
|---|---|
| `entity_type` | `string` 必填。 要從中匯出特徵值的 EntityType 資源名稱。 格式：`projects/{project}/locations/{location}/featurestores/{featurestore}/entityTypes/{entity_type}` |
| `destination` | `FeatureValueDestination` 必填。指定目的地位置與格式。 |
| `feature_selector` | `FeatureSelector` 必填。選取要匯出其值的 Feature。 |
| `settings[]` | `DestinationFeatureSetting` 各特徵的匯出設定。 |
| Union field `mode`。必填。 匯出特徵值的模式。 `mode` 只能是下列其中之一： ||
| `snapshot_export` | `SnapshotExport` 匯出 EntityType 中所有實體在時間範圍內的最新特徵值。 |
| `full_export` | `FullExport` 匯出 EntityType 所有實體在某個時間範圍內的所有歷史值 |

## FullExport

描述匯出 EntityType 之所有實體在 \[start_time, end_time\] 之間的所有歷史特徵值。

| Fields ||
|---|---|
| `start_time` | `Timestamp` 排除特徵產生時間戳記早於此時間戳記的特徵值。 若未設定，則擷取 Feature Store 中保留的最舊值。 時間戳記若存在，其精確度不得高於毫秒。 |
| `end_time` | `Timestamp` 匯出截至此時間戳記的特徵值。 若未設定，則擷取截至現在的值。 時間戳記若存在，其精確度不得高於毫秒。 |

## SnapshotExport

描述匯出 EntityType 之所有實體在 \[start_time, snapshot_time\] 之間的最新特徵值。

| Fields ||
|---|---|
| `snapshot_time` | `Timestamp` 匯出截至此時間戳記的特徵值。 若未設定，則擷取截至現在的值。 時間戳記若存在，其精確度不得高於毫秒。 |
| `start_time` | `Timestamp` 排除特徵產生時間戳記早於此時間戳記的特徵值。 若未設定，則擷取 Feature Store 中保留的最舊值。 時間戳記若存在，其精確度不得高於毫秒。 |

## ExportFeatureValuesResponse

此類型沒有欄位。
`FeaturestoreService.ExportFeatureValues` 的回應訊息。

## ExportFilterSplit

依據提供的篩選器，將輸入資料指派至訓練、驗證與測試集；未符合任何篩選器的資料片段會被忽略。目前僅支援包含 DataItems 的 Dataset。若此訊息中的任何篩選器不應符合任何項目，可將其設為「-」（減號）。

僅支援非結構化 Dataset。

| Fields ||
|---|---|
| `training_filter` | `string` 必填。 對 Dataset 的 DataItems 套用的篩選條件。 符合此篩選條件的 DataItems 會用於訓練模型。 可使用與 `DatasetService.ListDataItems` 中所用語法相同的篩選條件。 若單一 DataItem 符合多個 FilterSplit 篩選條件，則會依訓練、驗證、測試的順序，將其指派給第一個適用於它的集合。 |
| `validation_filter` | `string` 必填。 對 Dataset 的 DataItems 套用的篩選條件。 符合此篩選條件的 DataItems 會用於驗證模型。 可使用與 `DatasetService.ListDataItems` 中所用語法相同的篩選條件。 若單一 DataItem 符合多個 FilterSplit 篩選條件，則會依訓練、驗證、測試的順序，將其指派給第一個適用於它的集合。 |
| `test_filter` | `string` 必填。 對 Dataset 的 DataItems 套用的篩選條件。 符合此篩選條件的 DataItems 會用於測試模型。 可使用與 `DatasetService.ListDataItems` 中所用語法相同的篩選條件。 若單一 DataItem 符合多個 FilterSplit 篩選條件，則會依訓練、驗證、測試的順序，將其指派給第一個適用於它的集合。 |

## ExportFractionSplit

依據指定的比例，將輸入資料指派至訓練、驗證及測試集。 `training_fraction`、`validation_fraction` 及 `test_fraction` 可選擇性提供，其總和必須最多為 1。 若提供的比例總和小於 1，其餘部分會由 Agent Platform 決定指派至哪些集合。 若未設定任何比例，預設約 80% 的資料用於訓練、10% 用於驗證、10% 用於測試。

| Fields ||
|---|---|
| `training_fraction` | `double` 要用於訓練 Model 的輸入資料比例。 |
| `validation_fraction` | `double` 要用於驗證 Model 的輸入資料比例。 |
| `test_fraction` | `double` 要用於評估 Model 的輸入資料比例。 |

## ExportModelOperationMetadata

`ModelService.ExportModel` 作業的詳細資料。

| Fields ||
|---|---|
| `generic_metadata` | `GenericOperationMetadata` 作業中繼資料的共通部分。 |
| `output_info` | `OutputInfo` 僅供輸出。進一步描述此次模型匯出輸出的資訊。 |

## OutputInfo

進一步說明 ExportModel 的輸出。 補充 `ExportModelRequest.OutputConfig`。

| Fields ||
|---|---|
| `artifact_output_uri` | `string` 僅供輸出。如果模型成品正在匯出至 Google Cloud Storage，這就是所建立目錄的完整路徑，模型檔案會寫入該目錄。 |
| `image_output_uri` | `string` 僅供輸出。如果模型映像正在匯出至 Google Artifact Registry，這就是所建立映像的完整路徑。 |

## ExportModelRequest

`ModelService.ExportModel` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。要匯出的 Model 資源名稱。資源名稱可包含版本 ID 或版本別名以指定版本；若未指定版本，將匯出預設版本。 |
| `output_config` | `OutputConfig` 必填。所需的輸出位置與設定。 |

## OutputConfig

Model 匯出的輸出設定。

| Fields ||
|---|---|
| `export_format_id` | `string` Model 必須以哪種格式匯出的格式 ID。 每個 Model 都會列出 `export formats it supports`。 若此處未提供值，則預設使用 Model 支援格式清單中的第一個。 |
| `artifact_destination` | `GcsDestination` 要寫入 Model 成果的 Cloud Storage 位置。在指定為目標的目錄下，會建立一個名稱為「`model-export-<model-display-name>-<timestamp-of-export-call>`」的新目錄，其中 timestamp 採用 YYYY-MM-DDThh:mm:ss.sssZ ISO-8601 格式。在該目錄內，會寫入 Model 及其所有支援檔案。只有在 \[Model.supported_export_formats\] 物件的 `exportableContent` 欄位包含 `ARTIFACT` 時，才應設定此欄位。 |
| `image_destination` | `ContainerRegistryDestination` 要將 Model 容器映像檔複製到的 Google Artifact Registry URI。只有在 \[Model.supported_export_formats\] 物件的 `exportableContent` 欄位包含 `IMAGE` 時，才應設定此欄位。 |

## ExportModelResponse

此類型沒有欄位。
`ModelService.ExportModel` 作業的回應訊息。

## ExportTensorboardTimeSeriesDataRequest

`TensorboardService.ExportTensorboardTimeSeriesData` 的請求訊息。

| Fields ||
|---|---|
| `tensorboard_time_series` | `string` 必填。 要從中匯出資料的 TensorboardTimeSeries 資源名稱。 格式：`projects/{project}/locations/{location}/tensorboards/{tensorboard}/experiments/{experiment}/runs/{run}/timeSeries/{time_series}` |
| `filter` | `string` 匯出符合篩選運算式的 TensorboardTimeSeries 資料。 |
| `page_size` | `int32` 每頁要傳回的資料點數量上限。 預設 page_size 為 1000。 值必須介於 1 和 10000 之間。 高於 10000 的值會被強制轉為 10000。 |
| `page_token` | `string` 從先前 `ExportTensorboardTimeSeriesData` 呼叫所收到的頁面 token。 請提供此值以擷取後續頁面。 進行分頁時，提供給 `ExportTensorboardTimeSeriesData` 的所有其他參數都必須與提供該頁面 token 的呼叫相符。 |
| `order_by` | `string` 用來排序 TensorboardTimeSeries 資料的欄位。根據預設，TensorboardTimeSeries 的資料會以偽隨機順序傳回。 |

## ExportTensorboardTimeSeriesDataResponse

`TensorboardService.ExportTensorboardTimeSeriesData` 的回應訊息。

| Fields ||
|---|---|
| `time_series_data_points[]` | `TimeSeriesDataPoint` 傳回的時間序列資料點。 |
| `next_page_token` | `string` 可作為 `page_token` 傳送以擷取下一頁的 token。 若省略此欄位，則沒有後續頁面。 |

## Fact

用於接地的 fact。

| Fields ||
|---|---|
| `query` | `string` 用於擷取此事實的查詢。 |
| `title` | `string` 如果有提供，指的是此事實的標題。 |
| `uri` | `string` 如果有提供，此 URI 會連結至事實的來源。 |
| `summary` | `string` 如果有提供，指的是事實的摘要／片段。 |
| `vector_distance (deprecated)` | `double` > [!WARNING] > 此項目已淘汰！ 如果存在，查詢向量與此 fact 向量之間的距離。 |
| `score` | `double` 如果存在，根據底層 Vector DB 與所選的度量類型，score 可能是查詢與 fact 之間的距離或相似度，其範圍取決於度量類型。 例如，如果指標類型是 COSINE_DISTANCE，則代表查詢與事實之間的距離。 距離越大，事實與查詢的相關性越低。 範圍是 \[0, 2\]，其中 0 表示最相關，2 表示最不相關。 |
| `chunk` | `RagChunk` 如果有提供，指的是區塊屬性。 |

## FasterDeploymentConfig

更快速部署模型的設定。

| Fields ||
|---|---|
| `fast_tryout_enabled` | `bool` 如果為 true，為此已部署的模型啟用快速試用功能。 |

## Feature

特徵中繼資料資訊。 例如，顏色是描述蘋果的一項特徵。

| Fields ||
|---|---|
| `name` | `string` 不可變更。 特徵的名稱。 格式：`projects/{project}/locations/{location}/featurestores/{featurestore}/entityTypes/{entity_type}/features/{feature}` `projects/{project}/locations/{location}/featureGroups/{feature_group}/features/{feature}` 最後的 feature 部分由用戶端指派。 特徵名稱最多可達 64 個字元，且只能由 ASCII 拉丁字母 A-Z 與 a-z、底線 (_)，以及 ASCII 數字 0-9 組成，且開頭必須是字母。 在指定實體類型下，此值會是唯一的。 |
| `description` | `string` 特徵的說明。 |
| `value_type` | `ValueType` 不可變更。 僅適用於 Agent Platform Feature Store（舊版）。 特徵值的類型。 |
| `create_time` | `Timestamp` 僅供輸出。 僅適用於 Agent Platform Feature Store（舊版）。 此 EntityType 建立時的時間戳記。 |
| `update_time` | `Timestamp` 僅供輸出。 僅適用於 Agent Platform Feature Store（舊版）。 此 EntityType 最近一次更新時的時間戳記。 |
| `labels` | `map<string, string>` 選填。 用來整理您特徵的使用者定義中繼資料標籤。 標籤鍵與值不得超過 64 個字元（Unicode 碼點），且只能包含小寫字母、數字、底線與連字號。 允許使用國際字元。 如需更多資訊與標籤範例，請參閱 <https://goo.gl/xmQnxf>。 一個特徵最多可關聯 64 個使用者標籤（不包含系統標籤）。" 系統保留的標籤鍵會加上 "aiplatform.googleapis.com/" 前置字元，且不可變更。 |
| `etag` | `string` 用於執行一致的讀取-修改-寫入更新。如果未設定，則會執行盲目「覆寫」更新。 |
| `disable_monitoring` | `bool` 選填。 僅適用於 Agent Platform Feature Store（舊版）。 若未設定，請使用此特徵所屬 EntityType 定義的 monitoring_config。 只有類型 (`Feature.ValueType`) 為 BOOL、STRING、DOUBLE 或 INT64 的特徵才能啟用監控。 若設為 true，即使 EntityType 上有設定，也會停用所有類型的資料監控。 |
| `monitoring_stats_anomalies[]` | `MonitoringStatsAnomaly` 僅供輸出。 僅適用於 Agent Platform Feature Store（舊版）。 具有指定目標的歷史統計資料與異常清單。 |
| `version_column_name` | `string` 僅適用於 Agent Platform Feature Store。 存放此版本資料的 BigQuery 資料表/檢視資料欄名稱。 若未提供值，將使用 feature_id。 |
| `point_of_contact` | `string` 負責維護此特徵的實體。可以是以逗號分隔的電子郵件地址或 URI 清單。 |

## MonitoringStatsAnomaly

由使用者要求之歷史 `SnapshotAnalysis` 或 `ImportFeaturesAnalysis` 統計資料的清單，依 `FeatureStatsAnomaly.start_time` 遞減排序。

| Fields ||
|---|---|
| `objective` | `Objective` 僅供輸出。每項統計資料的目標。 |
| `feature_stats_anomaly` | `FeatureStatsAnomaly` 僅供輸出。在特定時間戳記產生的統計資料與異常。 |

## Objective

若請求中的目標同時是匯入特徵分析與快照分析，則此目標可以是其中一種。 否則，此目標應與請求中的目標相同。

| Enums ||
|---|---|
| `OBJECTIVE_UNSPECIFIED` | 如果它是 OBJECTIVE_UNSPECIFIED，monitoring_stats 會是空的。 |
| `IMPORT_FEATURE_ANALYSIS` | 統計資料是由匯入特徵分析產生。 |
| `SNAPSHOT_ANALYSIS` | 統計資料由快照分析產生。 |

## ValueType

僅適用於 Agent Platform Legacy Feature Store。 代表特徵值類型的列舉。

| Enums ||
|---|---|
| `VALUE_TYPE_UNSPECIFIED` | 值類型未指定。 |
| `BOOL` | 用於布林值的特徵。 |
| `BOOL_ARRAY` | 用於布林值清單的特徵。 |
| `DOUBLE` | 用於 double 的特徵。 |
| `DOUBLE_ARRAY` | 用於 double 清單的特徵。 |
| `INT64` | 用於 INT64 的特徵。 |
| `INT64_ARRAY` | 用於 INT64 清單的特徵。 |
| `STRING` | 用於字串的特徵。 |
| `STRING_ARRAY` | 用於 String 清單的特徵。 |
| `BYTES` | 用於 bytes 的特徵。 |
| `STRUCT` | 用於 struct 的特徵。 |

## FeatureGroup

Agent Platform Feature Group。

| Fields ||
|---|---|
| `name` | `string` 識別碼。 FeatureGroup 的名稱。 格式：`projects/{project}/locations/{location}/featureGroups/{featureGroup}` |
| `create_time` | `Timestamp` 僅供輸出。 此 FeatureGroup 的建立時間戳記。 |
| `update_time` | `Timestamp` 僅供輸出。 此 FeatureGroup 最後更新的時間戳記。 |
| `etag` | `string` 選填。用於執行一致的讀取-修改-寫入更新。若未設定，會發生盲目「覆寫」更新。 |
| `labels` | `map<string, string>` 選填。 用來整理您 FeatureGroup 的使用者定義中繼資料標籤。 標籤鍵與值不得超過 64 個字元（Unicode 碼點），且只能包含小寫字母、數字、底線與連字號。 允許使用國際字元。 如需更多資訊與標籤範例，請參閱 <https://goo.gl/xmQnxf>。 一個 FeatureGroup 最多可關聯 64 個使用者標籤（不包含系統標籤）。" 系統保留的標籤鍵會加上 "aiplatform.googleapis.com/" 前置字元，且不可變更。 |
| `description` | `string` 選填。 FeatureGroup 的說明。 |
| `service_agent_type` | `ServiceAgentType` 選填。 在 FeatureGroup 下的作業期間所使用的服務代理程式類型。 預設會使用 Agent Platform Service Agent。 當使用 IAM 政策在專案中隔離此 FeatureGroup 時，應將此欄位設為 `SERVICE_AGENT_TYPE_FEATURE_GROUP`，以佈建個別的服務帳戶。 這會產生一個獨立的服務帳戶，用來存取 BigQuery 來源資料表。 |
| `service_account_email` | `string` 僅供輸出。 此 FeatureGroup 專屬的服務帳戶。 應將 bigquery.dataViewer 角色授予此服務帳戶，讓 Agent Platform Feature Store 在此 FeatureGroup 下執行作業時能存取來源資料。 |
| Union field `source`。`source` 只能是下列其中之一： ||
| `big_query` | `BigQuery` 指出此群組的特徵來自 BigQuery 資料表/檢視。 依預設會將來源視為稀疏時間序列來源。 BigQuery 來源資料表或檢視至少必須有一個實體 ID 資料欄，以及一個名為 `feature_timestamp` 的資料欄。 |

## BigQuery

BigQuery 資料表與檢視表的輸入來源類型。

| Fields ||
|---|---|
| `big_query_source` | `BigQuerySource` 必填。不可變更。指向 BigQuery 資料表或檢視表的 BigQuery 來源 URI。 |
| `entity_id_columns[]` | `string` 選填。 用來建構 entity_id / row keys 的資料行。 若未提供，預設為 `entity_id`。 |
| `static_data_source` | `bool` 選填。若資料來源不是時間序列，請設定此欄位。 |
| `time_series` | `TimeSeries` 選填。 如果來源是時間序列來源，則可設定此項，以控制下游來源（例如：`FeatureView`）如何處理時間序列來源。 若未設定，會將來源視為時間序列來源，並以 `feature_timestamp` 作為時間戳記資料欄，且沒有掃描邊界。 |
| `dense` | `bool` 選填。 若設定，則會針對每個唯一 entityId 從單一資料列擷取所有特徵值，包括 null。 若未設定，會將每個唯一 entityId 的所有資料列合併成單一資料列，並包含任何存在的非 null 值；若沒有非 null 值，則會同步 null。例如：如果來源的結構定義為 `(entity_id, feature_timestamp, f0, f1)`，且有下列資料列：`(e1, 2020-01-01T10:00:00.123Z, 10, 15)` `(e1, 2020-02-01T10:00:00.123Z, 20, null)` 若設定了 dense，則會將 `(e1, 20, null)` 同步到線上儲存庫。 若未設定 dense，則會將 `(e1, 20, 15)` 同步到線上儲存庫。 |

## TimeSeries

| Fields ||
|---|---|
| `timestamp_column` | `string` 選填。 時間序列來源中存放時間戳記值的資料欄。 將用來判定每個實體的最新 `feature_values`。 選填。 若未提供，則會使用名為 `feature_timestamp`、類型為 `TIMESTAMP` 的資料欄。 |

## ServiceAgentType

在 FeatureGroup 下的作業期間所使用的服務代理程式類型。

| Enums ||
|---|---|
| `SERVICE_AGENT_TYPE_UNSPECIFIED` | 預設情況下，專案層級的 Agent Platform Service Agent 已啟用。 |
| `SERVICE_AGENT_TYPE_PROJECT` | 指定專案層級的 Agent Platform Service Agent（<https://cloud.google.com/vertex-ai/docs/general/access-control#service-agents)>）。 |
| `SERVICE_AGENT_TYPE_FEATURE_GROUP` | 允許 Agent Platform 建立 FeatureGroup 服務帳戶，並將該帳戶輸出到 `service_account_email` 欄位。 在 FeatureGroup 下的作業執行期間，此服務帳戶將用來讀取來源 BigQuery 資料表。 |

## FeatureNoiseSigma

各特徵的雜訊 sigma。雜訊 sigma 代表高斯核函數的標準差，此高斯核函數會用於在計算梯度之前，對內插輸入加入雜訊。

| Fields ||
|---|---|
| `noise_sigma[]` | `NoiseSigmaForFeature` 每個特徵的雜訊 sigma。未設定的特徵不會加入雜訊。 |

## NoiseSigmaForFeature

單一特徵的雜訊 sigma。

| Fields ||
|---|---|
| `name` | `string` 提供雜訊 sigma 之輸入特徵的名稱。這些特徵定義於 `explanation metadata inputs` 中。 |
| `sigma` | `float` 這表示高斯核心的標準差，此核心會在計算梯度之前，用於對特徵加入雜訊。與 `noise_sigma` 類似，但表示加入目前特徵的雜訊。預設值為 0.1。 |

## FeatureOnlineStore

Agent Platform Feature Online Store 提供集中式儲存庫，可用於以低延遲提供 ML 特徵與嵌入索引。 Feature Online Store 是頂層容器。

| Fields ||
|---|---|
| `name` | `string` 識別碼。 FeatureOnlineStore 的名稱。 格式：`projects/{project}/locations/{location}/featureOnlineStores/{featureOnlineStore}` |
| `create_time` | `Timestamp` 僅供輸出。 此 FeatureOnlineStore 的建立時間戳記。 |
| `update_time` | `Timestamp` 僅供輸出。 此 FeatureOnlineStore 最後更新的時間戳記。 |
| `etag` | `string` 選填。用於執行一致的讀取-修改-寫入更新。若未設定，會發生盲目「覆寫」更新。 |
| `labels` | `map<string, string>` 選填。 用來整理您 FeatureOnlineStore 的使用者定義中繼資料標籤。 標籤鍵與值不得超過 64 個字元（Unicode 碼點），且只能包含小寫字母、數字、底線與連字號。 允許使用國際字元。 如需更多資訊與標籤範例，請參閱 <https://goo.gl/xmQnxf>。 一個 FeatureOnlineStore 最多可關聯 64 個使用者標籤（系統標籤除外）。系統保留的標籤鍵以 "aiplatform.googleapis.com/" 為前綴，且不可變更。 |
| `state` | `State` 僅供輸出。 featureOnlineStore 的狀態。 |
| `dedicated_serving_endpoint` | `DedicatedServingEndpoint` 選填。此 FeatureOnlineStore 的專用服務端點，與一般的 Vertex 服務端點不同。 |
| `encryption_spec` | `EncryptionSpec` 選填。用於資料儲存的客戶管理加密金鑰規格。若已設定，線上存放區將由此金鑰保護。 |
| `satisfies_pzs` | `bool` 僅供輸出。保留供日後使用。 |
| `satisfies_pzi` | `bool` 僅供輸出。保留供日後使用。 |
| Union field `storage_type`。`storage_type` 只能是下列其中之一： ||
| `bigtable` | `Bigtable` 包含將建立之 Cloud Bigtable 執行個體的設定，用於為此 FeatureOnlineStore 下的所有 FeatureView 提供 featureValues。 |
| `optimized` | `Optimized` 包含將建立之 Optimized 存放區的設定，用於為此 FeatureOnlineStore 下的所有 FeatureView 提供 featureValues。 選擇 Optimized 儲存類型時，需要設定 `PrivateServiceConnectConfig.enable_private_service_connect` 才能使用私人端點。 否則預設會使用公開端點。 |

## Bigtable

| Fields ||
|---|---|
| `auto_scaling` | `AutoScaling` 必填。套用至 Bigtable 執行個體的自動調整設定。 |
| `enable_direct_bigtable_access` | `bool` 選填。若為 true，啟用對 Bigtable 執行個體的直接存取。 |
| `bigtable_metadata` | `BigtableMetadata` 僅供輸出。 Bigtable 執行個體的中繼資料。 僅供輸出。 |
| `zone` | `string` 選填。要佈建主要 Bigtable 執行個體底層 Bigtable 叢集的區域。只需提供區域。例如，只應提供 "us-central1-a"。 |

## AutoScaling

| Fields ||
|---|---|
| `min_node_count` | `int32` 必填。要縮減至的節點數量下限。必須大於或等於 1。 |
| `max_node_count` | `int32` 必填。 可擴充到的節點數上限。 必須大於或等於 min_node_count，且小於或等於 'min_node_count' 的 10 倍。 |
| `cpu_utilization_target` | `int32` 選填。叢集 CPU 容量的百分比。可介於 10% 至 80%。當叢集的 CPU 使用率超過您設定的目標時，Bigtable 會立即在叢集新增節點。當 CPU 使用率大幅低於目標時，Bigtable 會移除節點。若未設定，預設為 50%。 |

## BigtableMetadata

Bigtable 執行個體的中繼資料。 此項設定供直接讀取租用戶專案中的 Bigtable 使用。

| Fields ||
|---|---|
| `tenant_project_id` | `string` 租用戶專案 ID。 |
| `instance_id` | `string` Cloud Bigtable 執行個體 ID。 |
| `table_id` | `string` Cloud Bigtable 資料表 ID。 |

## DedicatedServingEndpoint

此 FeatureOnlineStore 的專用服務端點。只有在選擇 Optimized 儲存類型時才需要設定。預設會佈建公開端點。

| Fields ||
|---|---|
| `public_endpoint_domain_name` | `string` 僅供輸出。此欄位將填入要供此 FeatureOnlineStore 使用的網域名稱 |
| `private_service_connect_config` | `PrivateServiceConnectConfig` 選填。 私人服務連線設定。 私人服務連線僅適用於 Optimized 儲存類型，目前不適用於嵌入管理。 如果將 `PrivateServiceConnectConfig.enable_private_service_connect` 設為 true，客戶會使用私人服務連線傳送請求。 否則，連線會設為公開端點。 |
| `service_attachment` | `string` 僅供輸出。服務附件資源的名稱。若已啟用私人服務連線，且已建立 FeatureViewSync，則會填入此欄位。 |

## Optimized

此類型沒有欄位。
Optimized 儲存類型

## State

featureOnlineStore 可能的狀態。

| Enums ||
|---|---|
| `STATE_UNSPECIFIED` | 預設值。此值未使用。 |
| `STABLE` | 當 featureOnlineStore 設定未在更新中，且欄位反映 featureOnlineStore 目前設定時的狀態。 在此狀態下，featureOnlineStore 可使用。 |
| `UPDATING` | featureOnlineStore 設定更新時的狀態。更新期間，欄位反映 featureOnlineStore 的原始設定或更新後的設定。此狀態下的 featureOnlineStore 仍可使用。 |

## FeatureSelector

EntityType 的 Feature 選取器。

| Fields ||
|---|---|
| `id_matcher` | `IdMatcher` 必填。 根據 ID 比對特徵。 |

## FeatureStatsAnomaly

針對特定特徵在特定時間戳記產生的統計資料與異常。 start_time 與 end_time 用於定義目前統計資料所屬資料集的時間範圍，例如預測流量會依時間視窗分桶至預測資料集。 若資料集未以時間視窗定義，則 start_time = end_time。 統計資料與異常的時間戳記一律指涉 end_time。 原始統計資料與異常會存放在 tensorflow 定義之 proto 中的 stats_uri 或 anomaly_uri。 欄位 data_stats 包含與 Agent Platform 定義之 proto 中原始統計資料幾乎相同的資訊，供 UI 顯示。

| Fields ||
|---|---|
| `score` | `double` 特徵重要性分數，僅在啟用跨特徵監控時填入。 目前僅用於表示 `ModelDeploymentMonitoringObjectiveType.FEATURE_ATTRIBUTION_SKEW` 和 `ModelDeploymentMonitoringObjectiveType.FEATURE_ATTRIBUTION_DRIFT` 在範圍 \[0, 1\] 內的特徵歸因分數。 |
| `stats_uri` | `string` Cloud Storage 值區中目前特徵值的統計檔案路徑。 格式：gs:////stats。 範例：gs://monitoring_bucket/feature_name/stats。 統計資料會以二進位格式儲存，並使用 Protobuf 訊息 [tensorflow.metadata.v0.FeatureNameStatistics](https://github.com/tensorflow/metadata/blob/master/tensorflow_metadata/proto/v0/statistics.proto)。 |
| `anomaly_uri` | `string` Cloud Storage 值區中目前特徵值的異常檔案路徑。 格式：gs:////anomalies。 範例：gs://monitoring_bucket/feature_name/anomalies。 統計資料會以二進位格式儲存，並使用 Protobuf 訊息 Anoamlies 會以二進位格式儲存，並使用 Protobuf 訊息 [tensorflow.metadata.v0.AnomalyInfo](https://github.com/tensorflow/metadata/blob/master/tensorflow_metadata/proto/v0/anomalies.proto)。 |
| `distribution_deviation` | `double` 目前統計資料與基準統計資料之間的偏差。1. 對於類別特徵，分布距離以 L-無窮範數計算。2. 對於數值特徵，分布距離以 Jensen--Shannon 散度計算。 |
| `anomaly_detection_threshold` | `double` 這是偵測異常時使用的閾值。 使用者可以變更閾值，因此此值可能與 `ThresholdConfig.value` 不同。 |
| `start_time` | `Timestamp` 產生統計資料之時間視窗的開始時間戳記。 對於時間視窗不具意義的目標（例如：Featurestore 快照監控），start_time 僅用來指出監控間隔，因此一律等於 (end_time - monitoring_interval)。 |
| `end_time` | `Timestamp` 產生統計資料之時間視窗的結束時間戳記。 對於時間視窗不具意義的目標（例如：Featurestore 快照監控），end_time 表示用來產生統計資料之資料的時間戳記（例如：我們為特徵值建立快照的時間戳記）。 |

## FeatureValue

特徵的值。

| Fields ||
|---|---|
| `metadata` | `Metadata` 特徵值的中繼資料。 |
| Union field `value`。特徵的值。 `value` 只能是下列其中之一： ||
| `bool_value` | `bool` Bool 類型特徵值。 |
| `double_value` | `double` Double 類型特徵值。 |
| `int64_value` | `int64` Int64 特徵值。 |
| `string_value` | `string` 字串特徵值。 |
| `bool_array_value` | `BoolArray` 布林類型特徵值的清單。 |
| `double_array_value` | `DoubleArray` Double 類型特徵值的清單。 |
| `int64_array_value` | `Int64Array` Int64 類型特徵值的清單。 |
| `string_array_value` | `StringArray` 字串類型特徵值的清單。 |
| `bytes_value` | `bytes` Bytes 特徵值。 |
| `struct_value` | `StructValue` Struct 類型的特徵值。 |

## Metadata

特徵值的中繼資料。

| Fields ||
|---|---|
| `generate_time` | `Timestamp` 特徵產生時間戳記。 通常由使用者在特徵資料匯入時提供。 若未提供，特徵存放區會使用資料匯入特徵存放區時的系統時間戳記。 舊版 Feature Store：對於串流擷取，依天數對齊的時間不得早於五年前（1825 天），也不得晚於未來一年（366 天）。 |

## FeatureValueDestination

特徵值與格式的目的地位置。

| Fields ||
|---|---|
| Union field `destination`。`destination` 只能是下列其中之一： ||
| `bigquery_destination` | `BigQueryDestination` 以 BigQuery 格式輸出。`FeatureValueDestination.bigquery_destination` 中的 `BigQueryDestination.output_uri` 必須指向資料表。 |
| `tfrecord_destination` | `TFRecordDestination` 以 TFRecord 格式輸出。 以下是 Featurestore 中的特徵值類型對應至 TFRecord 中的特徵值類型： Featurestore 中的值類型                 | TFRecord 中的值類型 DOUBLE, DOUBLE_ARRAY                       | FLOAT_LIST INT64, INT64_ARRAY                         | INT64_LIST STRING, STRING_ARRAY, BYTES                | BYTES_LIST true -> byte_string("true"), false -> byte_string("false") BOOL, BOOL_ARRAY (true, false)             | BYTES_LIST |
| `csv_destination` | `CsvDestination` 以 CSV 格式輸出。 CSV 格式不允許陣列特徵值類型。 |

## FeatureValueList

值清單的容器。

| Fields ||
|---|---|
| `values[]` | `FeatureValue` 特徵值清單。所有值應為相同的資料類型。 |

## FeatureView

FeatureView 代表 FeatureOnlineStore 依據其 syncConfig 所提供的值。

| Fields ||
|---|---|
| `name` | `string` 識別碼。 FeatureView 的名稱。 格式：`projects/{project}/locations/{location}/featureOnlineStores/{feature_online_store}/featureViews/{feature_view}` |
| `create_time` | `Timestamp` 僅供輸出。 建立這個 FeatureView 的時間戳記。 |
| `update_time` | `Timestamp` 僅供輸出。 這個 FeatureView 上次更新的時間戳記。 |
| `etag` | `string` 選填。用於執行一致的讀取-修改-寫入更新。若未設定，會發生盲目「覆寫」更新。 |
| `labels` | `map<string, string>` 選填。 用於組織 FeatureView 的使用者定義中繼資料標籤。 標籤鍵與值不得超過 64 個字元（Unicode 碼點），且只能包含小寫字母、數字、底線與連字號。 允許使用國際字元。 如需更多資訊與標籤範例，請參閱 <https://goo.gl/xmQnxf>。 一個 FeatureOnlineStore 最多可關聯 64 個使用者標籤（系統標籤除外）。系統保留的標籤鍵以 "aiplatform.googleapis.com/" 為前綴，且不可變更。 |
| `sync_config` | `SyncConfig` 設定此 FeatureView 的資料同步／更新時機。同步結束時，此 FeatureView 各 entityId 的最新 featureValues 即可供線上提供服務。 |
| `index_config` | `IndexConfig` 選填。 為向量搜尋準備索引的設定。其中包含從來源資料建立索引所需的設定，以便在線上提供服務期間執行近似最近鄰（亦即 ANN）演算法搜尋。 |
| `optimized_config` | `OptimizedConfig` 選填。 在 Optimized FeatureOnlineStore 下建立之 FeatureView 的設定。 |
| `service_agent_type` | `ServiceAgentType` 選填。 資料同步期間所使用的服務代理程式類型。 預設會使用 Agent Platform Service Agent。 當使用 IAM 政策將這個 FeatureView 隔離在專案內時，應將這個欄位設為 `SERVICE_AGENT_TYPE_FEATURE_VIEW`，以佈建個別的服務帳戶。 這會產生一個獨立的服務帳戶，用來存取 BigQuery 來源資料表。 |
| `service_account_email` | `string` 僅供輸出。 專屬於這個 FeatureView 的服務帳戶。 應將 bigquery.dataViewer 角色授予這個服務帳戶，讓 Agent Platform Feature Store 能將資料同步到線上商店。 |
| `satisfies_pzs` | `bool` 僅供輸出。保留供日後使用。 |
| `satisfies_pzi` | `bool` 僅供輸出。保留供日後使用。 |
| `bigtable_metadata` | `BigtableMetadata` 僅供輸出。 包含 Cloud Bigtable 相關資訊的中繼資料。 |
| Union field `source`。`source` 只能是下列其中之一： ||
| `big_query_source` | `BigQuerySource` 選填。 設定應如何從 BigQuery 來源擷取資料，以便載入至 FeatureOnlineStore。 |
| `feature_registry_source` | `FeatureRegistrySource` 選填。 設定需要從 Feature Registry 來源載入至 FeatureOnlineStore 的特徵。 |
| `vertex_rag_source` | `VertexRagSource` 選填。 此 FeatureView 所連結的 Vertex RAG 來源。 |

## BigQuerySource

| Fields ||
|---|---|
| `uri` | `string` 必填。 每次依 FeatureView.SyncConfig 觸發同步時將具體化的 BigQuery 檢視表 URI。 |
| `entity_id_columns[]` | `string` 必填。 用來建構 entity_id / row keys 的資料行。 |

## BigtableMetadata

Cloud Bigtable 的中繼資料，支援直接與 Bigtable 執行個體互動。

| Fields ||
|---|---|
| `read_app_profile` | `string` 僅供輸出。 從 Bigtable 讀取時要使用的 Bigtable 應用程式設定檔。 |

## FeatureRegistrySource

Feature Registry 來源，用於需要同步至 Online Store 的特徵。

| Fields ||
|---|---|
| `feature_groups[]` | `FeatureGroup` 必填。 須同步至線上存放區的特徵清單。 |
| `project_number` | `int64` 選填。 Feature Groups 父專案的專案編號。 |

## FeatureGroup

屬於單一特徵群組、將同步至線上存放區的特徵。

| Fields ||
|---|---|
| `feature_group_id` | `string` 必填。 特徵群組的識別碼。 |
| `feature_ids[]` | `string` 必填。 特徵群組下各特徵的識別碼。 |

## IndexConfig

向量索引設定。

| Fields ||
|---|---|
| `embedding_column` | `string` 選填。 嵌入的資料行。 這個資料行包含用來為向量搜尋建立索引的來源資料。使用向量搜尋時必須設定 embedding_column。 |
| `filter_columns[]` | `string` 選填。 用來篩選向量搜尋結果的特徵資料行。 |
| `crowding_column` | `string` 選填。 擁擠度的資料行。 這個資料行包含擁擠度屬性，這是對 `FeatureOnlineStoreService.SearchNearestEntities` 產生之鄰近清單的限制，用來使搜尋結果多樣化。 如果在 `SearchNearestEntitiesRequest` 中將 `NearestNeighborQuery.per_crowding_attribute_neighbor_count` 設為 K，則保證回應中傳回的相同擁擠度屬性實體不會超過 K 個。 |
| `distance_measure_type` | `DistanceMeasureType` 選填。 最近鄰搜尋所用的距離量測方式。 |
| Union field `algorithm_config`。用於有效率搜尋之演算法的相關設定。 `algorithm_config` 只能是下列其中之一： ||
| `tree_ah_config` | `TreeAHConfig` 選填。 tree-AH 演算法（淺層樹 + 非對稱雜湊）的設定選項。 詳情請參閱此論文：<https://arxiv.org/abs/1908.10396> |
| `brute_force_config` | `BruteForceConfig` 選填。 使用暴力搜尋法的設定選項，暴力搜尋法只是針對每次查詢在資料庫中實作標準線性搜尋。主要用於基準測試，以及為近似搜尋產生 ground truth。 |
| `embedding_dimension` | `int32` 選填。 輸入內嵌的維度數量。 |

## BruteForceConfig

此類型沒有欄位。
使用暴力搜尋法的設定選項。

## DistanceMeasureType

最近鄰搜尋所用的距離量測方式。

| Enums ||
|---|---|
| `DISTANCE_MEASURE_TYPE_UNSPECIFIED` | 不應設定。 |
| `SQUARED_L2_DISTANCE` | 歐幾里得（L_2）距離。 |
| `COSINE_DISTANCE` | 餘弦距離。定義為 1 減去餘弦相似度。我們強烈建議改用 DOT_PRODUCT_DISTANCE + UNIT_L2_NORM，而非 COSINE 距離。我們的演算法針對 DOT_PRODUCT 距離的最佳化程度更高；與 UNIT_L2_NORM 結合時，在數學上等同於 COSINE 距離，且會產生相同的排序。 |
| `DOT_PRODUCT_DISTANCE` | 點積距離。定義為點積的負值。 |

## TreeAHConfig

tree-AH 演算法的設定選項。

| Fields ||
|---|---|
| `leaf_node_embedding_count` | `int64` 選填。 每個葉節點上的內嵌數量。若未設定，預設值為 1000。 |

## OptimizedConfig

在 Optimized FeatureOnlineStore 中建立之 FeatureView 的設定。

| Fields ||
|---|---|
| `automatic_resources` | `AutomaticResources` 選填。 FeatureView 所使用資源的說明，這些資源大多由 Agent Platform 決定，且選項上只允許適度的額外設定。 如未設定 min_replica_count，預設值為 2。 如未設定 max_replica_count，預設值為 6。 允許的複本數上限為 1000。 |

## ServiceAgentType

資料同步期間所使用的服務代理程式類型。

| Enums ||
|---|---|
| `SERVICE_AGENT_TYPE_UNSPECIFIED` | 預設情況下，專案層級的 Agent Platform Service Agent 已啟用。 |
| `SERVICE_AGENT_TYPE_PROJECT` | 表示在同步作業期間將使用專案層級的 Agent Platform Service Agent（<https://cloud.google.com/vertex-ai/docs/general/access-control#service-agents>）。 |
| `SERVICE_AGENT_TYPE_FEATURE_VIEW` | 允許 Agent Platform 建立 FeatureView 服務帳戶，並將該帳戶輸出到 `service_account_email` 欄位。 在同步期間，此服務帳戶將用來讀取來源 BigQuery 資料表。 |

## SyncConfig

同步設定。僅會設定其中一個選項。

| Fields ||
|---|---|
| `cron` | `string` 用於啟動排程執行的 Cron 排程（<https://en.wikipedia.org/wiki/Cron>）。如要明確設定 cron 排程的時區，請在 cron 排程中加入前置字元："CRON_TZ=${IANA_TIME_ZONE}" 或 "TZ=${IANA_TIME_ZONE}"。${IANA_TIME_ZONE} 只能是 IANA 時區資料庫中的有效字串。舉例來說："CRON_TZ=America/New_York 1 \* \* \* \*" 或 "TZ=America/New_York 1 \* \* \* \*"。 |
| `continuous` | `bool` 選填。 若為 true，會以連續方式將 FeatureView 同步至線上存放區。 |

## VertexRagSource

供須同步至線上存放區之特徵使用的 Vertex RAG 來源。

| Fields ||
|---|---|
| `uri` | `string` 必填。 每次手動觸發同步時將具體化的 BigQuery 檢視表／資料表 URI。 預期資料表/檢視區至少要有下列資料行和類型： - `corpus_id` (STRING, NULLABLE/REQUIRED) - `file_id` (STRING, NULLABLE/REQUIRED) - `chunk_id` (STRING, NULLABLE/REQUIRED) - `chunk_data_type` (STRING, NULLABLE/REQUIRED) - `chunk_data` (STRING, NULLABLE/REQUIRED) - `embeddings` (FLOAT, REPEATED) - `file_original_uri` (STRING, NULLABLE/REQUIRED) |
| `rag_corpus_id` | `int64` 選填。 與此 FeatureView 對應的 RAG 語料庫 ID。 |

## FeatureViewDataFormat

Feature View 中的資料格式。

| Enums ||
|---|---|
| `FEATURE_VIEW_DATA_FORMAT_UNSPECIFIED` | 未設定。 將視為 KeyValue 格式處理。 |
| `KEY_VALUE` | 以鍵值格式傳回回應資料。 |
| `PROTO_STRUCT` | 以 proto Struct 格式傳回回應資料。 |

## FeatureViewDataKey

特徵檢視的查詢鍵。

| Fields ||
|---|---|
| Union field `key_oneof`。`key_oneof` 只能是下列其中之一： ||
| `key` | `string` 用於查詢的字串鍵。 |
| `composite_key` | `CompositeKey` 實際的實體 ID 將由這個結構組成。 這應與 FeatureView 規格中定義 ID 的方式相符。 |

## CompositeKey

由數個部分（資料欄）組成的 ID。

| Fields ||
|---|---|
| `parts[]` | `string` 用來建構實體 ID 的部分。 應與 FeatureView 中定義的相同 ID 資料行相符，且順序相同。 |

## FeatureViewDirectWriteRequest

`FeatureOnlineStoreService.FeatureViewDirectWrite` 的請求訊息。

| Fields ||
|---|---|
| `feature_view` | `string` FeatureView 資源格式 `projects/{project}/locations/{location}/featureOnlineStores/{featureOnlineStore}/featureViews/{featureView}` |
| `data_key_and_feature_values[]` | `DataKeyAndFeatureValues` 必填。資料鍵與相關聯的特徵值。 |

## DataKeyAndFeatureValues

要寫入特徵檢視的資料鍵與相關聯的特徵值。

| Fields ||
|---|---|
| `data_key` | `FeatureViewDataKey` 資料鍵。 |
| `features[]` | `Feature` 要寫入的特徵清單。 |

## Feature

特徵名稱 \& 值配對。

| Fields ||
|---|---|
| `name` | `string` 特徵簡短名稱。 |
| Union field `data_oneof`。要寫入的特徵值資料。 `data_oneof` 只能是下列其中之一： ||
| `value` | `FeatureValue` 特徵值。 使用者提供的時間戳記可設定在 `FeatureValue.metadata.generate_time` 欄位中。 |

## FeatureViewDirectWriteResponse

`FeatureOnlineStoreService.FeatureViewDirectWrite` 的回應訊息。

| Fields ||
|---|---|
| `status` | `Status` `FeatureViewDirectWriteResponse.write_responses` 中所列鍵的回應狀態。 錯誤僅適用於列出的資料鍵，串流將保持開啟，以接受進一步的 \[FeatureOnlineStoreService.FeatureViewDirectWriteRequest\]\[\] 要求。 單一請求的部分失敗（例如請求中前 10 個鍵失敗，其餘鍵成功）可能會產生多個回應：成功的請求鍵會有一個回應，失敗的請求鍵也會有一個回應。 |
| `write_responses[]` | `WriteResponse` 每個鍵的寫入詳細資料。 如果狀態不是 OK，`WriteResponse.data_key` 會包含發生錯誤的鍵，但不會有 `WriteResponse.online_store_write_time`。 |

## WriteResponse

各個鍵的寫入詳細資訊。

| Fields ||
|---|---|
| `data_key` | `FeatureViewDataKey` 此寫入回應與哪個鍵相關聯。 |
| `online_store_write_time` | `Timestamp` 特徵值寫入線上商店的時間。 如果 `FeatureViewDirectWriteResponse.status` 不是 OK，就不會填入這個欄位。 |

## FeatureViewSync

FeatureViewSync 代表同步作業，會將資料從資料來源複製到 Online Store 中的 Feature View。

| Fields ||
|---|---|
| `name` | `string` 識別碼。 FeatureViewSync 的名稱。 格式：`projects/{project}/locations/{location}/featureOnlineStores/{feature_online_store}/featureViews/{feature_view}/featureViewSyncs/{feature_view_sync}` |
| `create_time` | `Timestamp` 僅供輸出。 建立這個 FeatureViewSync 的時間。 此 FeatureViewSync 建立的時間。建立 FeatureViewSync 表示作業處於待處理狀態／正在等待足夠的資源，但可能尚未開始實際傳輸資料。 |
| `run_time` | `Interval` 僅供輸出。 這個 FeatureViewSync 完成的時間。 |
| `final_status` | `Status` 僅供輸出。 FeatureViewSync 的最終狀態。 |
| `sync_summary` | `SyncSummary` 僅供輸出。 同步作業的摘要。 |
| `satisfies_pzs` | `bool` 僅供輸出。保留供日後使用。 |
| `satisfies_pzi` | `bool` 僅供輸出。保留供日後使用。 |

## SyncSummary

同步作業的摘要。對於連續同步，摘要會定期更新。對於批次同步，摘要會在同步完成時更新。

| Fields ||
|---|---|
| `row_synced` | `int64` 僅供輸出。 已同步的資料列總數。 |
| `total_slot` | `int64` 僅供輸出。 同步作業所消耗的 BigQuery slot 毫秒數。 |
| `system_watermark_time` | `Timestamp` 同步作業之系統時間浮水印的下限。僅會針對持續同步的特徵檢視表設定此欄位。 |

## Featurestore

Agent Platform Feature Store 提供集中式儲存庫，用於組織、儲存及提供 ML 特徵。 Featurestore 是您的特徵及其值的頂層容器。

| Fields ||
|---|---|
| `name` | `string` 僅供輸出。 Featurestore 的名稱。 格式：`projects/{project}/locations/{location}/featurestores/{featurestore}` |
| `create_time` | `Timestamp` 僅供輸出。 建立這個 Featurestore 的時間戳記。 |
| `update_time` | `Timestamp` 僅供輸出。 這個 Featurestore 上次更新的時間戳記。 |
| `etag` | `string` 選填。用於執行一致的讀取-修改-寫入更新。若未設定，會發生盲目「覆寫」更新。 |
| `labels` | `map<string, string>` 選填。 用來整理 Featurestore 的使用者定義中繼資料標籤。 標籤鍵與值不得超過 64 個字元（Unicode 碼點），且只能包含小寫字母、數字、底線與連字號。 允許使用國際字元。 如需更多資訊與標籤範例，請參閱 <https://goo.gl/xmQnxf>。 一個 Featurestore 最多可關聯 64 個使用者標籤(系統標籤除外)。" 系統保留的標籤鍵會加上 "aiplatform.googleapis.com/" 前置字元，且不可變更。 |
| `online_serving_config` | `OnlineServingConfig` 選填。線上儲存資源的設定。此欄位不應與 `OnlineStoreReplicationConfig` 欄位共存。若此欄位與 OnlineStoreReplicationConfig 皆未設定，特徵存放區將沒有線上存放區，且無法用於線上服務。 |
| `state` | `State` 僅供輸出。 Featurestore 的狀態。 |
| `online_storage_ttl_days` | `int32` 選填。 將儲存在線上服務儲存空間之特徵值的 TTL（以天為單位）。 Feature Store 線上儲存空間會定期移除從特徵產生時間起算，超過 `online_storage_ttl_days` 的過時特徵值。 請注意，對於 Featurestore 下的每個 EntityType，`online_storage_ttl_days` 應小於或等於 `offline_storage_ttl_days`。 如未設定，預設為 4000 天 |
| `encryption_spec` | `EncryptionSpec` 選填。資料儲存空間的客戶自管加密金鑰規格。若設定此項目，線上與離線資料儲存空間都將由這個金鑰保護。 |
| `satisfies_pzs` | `bool` 僅供輸出。保留供日後使用。 |
| `satisfies_pzi` | `bool` 僅供輸出。保留供日後使用。 |

## OnlineServingConfig

OnlineServingConfig 會指定佈建線上服務資源的詳細資料。

| Fields ||
|---|---|
| `fixed_node_count` | `int32` 線上存放區的節點數量。節點數量不會自動調整規模，但您可以手動更新節點數量。若設為 0，特徵存放區將沒有線上存放區，且無法用於線上服務。 |
| `scaling` | `Scaling` 線上服務擴縮設定。 `fixed_node_count` 和 `scaling` 只能設定其中一個。 設定其中一個會重設另一個。 |

## Scaling

線上服務擴縮設定。 若 min_node_count 與 max_node_count 設為相同值，叢集會設定為固定數量的節點（不自動調度）。

| Fields ||
|---|---|
| `min_node_count` | `int32` 必填。要縮減至的節點數量下限。必須大於或等於 1。 |
| `max_node_count` | `int32` 可擴充到的節點數上限。 必須大於 min_node_count，且小於或等於 'min_node_count' 的 10 倍。 |
| `cpu_utilization_target` | `int32` 選填。Autoscaler 應嘗試達到的 CPU 使用率。此數字的範圍為 0（無使用率）到 100（完全使用率），並限制在 10 到 80 之間。當叢集的 CPU 使用率超過您設定的目標時，Bigtable 會立即為叢集新增節點。當 CPU 使用率大幅低於目標時，Bigtable 會移除節點。若未設定或設為 0，預設為 50。 |

## State

特徵存放區可能具有的狀態。

| Enums ||
|---|---|
| `STATE_UNSPECIFIED` | 預設值。此值未使用。 |
| `STABLE` | 當 featurestore 設定未在更新中，且欄位反映 featurestore 目前設定時的狀態。 在此狀態下，featurestore 可使用。 |
| `UPDATING` | featurestore 設定正在更新時的狀態。 在更新期間，欄位會反映 featurestore 的原始設定或更新後設定。 例如，`online_serving_config.fixed_node_count` 可能需要數分鐘才能更新。 更新進行中時，featurestore 會處於 UPDATING 狀態，而 `fixed_node_count` 的值可能是原始值或更新後的值，取決於作業的進度。 在更新完成之前，實際節點數仍可能是 `fixed_node_count` 的原始值。 在此狀態下，featurestore 仍可使用。 |

## FeaturestoreMonitoringConfig

Featurestore 中特徵監控方式的設定。

| Fields ||
|---|---|
| `snapshot_analysis` | `SnapshotAnalysis` 以快照分析為基礎的特徵監控設定。 |
| `import_features_analysis` | `ImportFeaturesAnalysis` 以 ImportFeatures 分析為基礎的特徵監控設定。 |
| `numerical_threshold_config` | `ThresholdConfig` 數值特徵異常偵測的閾值。 這由 Featurestore Monitoring 針對數值特徵（即類型 (`Feature.ValueType`) 為 DOUBLE 或 INT64 的特徵）的所有目標共用。 |
| `categorical_threshold_config` | `ThresholdConfig` 類別特徵異常偵測的閾值。 這由 Featurestore Monitoring 針對類別特徵（即類型 (`Feature.ValueType`) 為 BOOL 或 STRING 的特徵）的所有類型共用。 |

## ImportFeaturesAnalysis

Featurestore 的 ImportFeature 分析式監控設定。 此類分析會為每個 `ImportFeatureValues` 作業所匯入的每項特徵值產生統計資料。

| Fields ||
|---|---|
| `state` | `State` 是否要為匯入特徵分析啟用／停用／沿用預設行為。 |
| `anomaly_detection_baseline` | `Baseline` 用於對匯入特徵分析產生的統計資料進行異常偵測的基準。 |

## Baseline

定義基準，以對每個 `ImportFeatureValues` 作業所匯入的特徵值進行異常偵測。

| Enums ||
|---|---|
| `BASELINE_UNSPECIFIED` | 不應使用。 |
| `LATEST_STATS` | 選擇由最近一次快照分析或上一次匯入特徵分析產生的統計資料中較晚的一份。若兩者皆不存在，則略過異常偵測，僅產生一份統計資料。 |
| `MOST_RECENT_SNAPSHOT_STATS` | 若存在，使用由最近一次快照分析產生的統計資料。 |
| `PREVIOUS_IMPORT_FEATURES_STATS` | 若存在，使用由上一次匯入特徵分析產生的統計資料。 |

## State

此狀態定義是否啟用 ImportFeature 分析。

| Enums ||
|---|---|
| `STATE_UNSPECIFIED` | 不應使用。 |
| `DEFAULT` | 是否啟用監控的預設行為。 EntityType 層級設定：已停用。 特徵層級設定：繼承自此特徵所屬 EntityType 的設定。 |
| `ENABLED` | 明確啟用匯入特徵分析。 EntityType 層級設定：預設為其下所有特徵啟用匯入特徵分析。 特徵層級設定：無論 EntityType 層級設定為何，皆啟用匯入特徵分析。 |
| `DISABLED` | 明確停用匯入特徵分析。 EntityType 層級設定：預設為其下所有特徵停用匯入特徵分析。 特徵層級設定：無論 EntityType 層級設定為何，皆停用匯入特徵分析。 |

## SnapshotAnalysis

Featurestore 的快照分析式監控設定。 此類分析會每隔 monitoring_interval，根據每個實體最新特徵值的快照，為每項特徵產生統計資料。

| Fields ||
|---|---|
| `disabled` | `bool` 快照分析的監控排程。 針對 EntityType 層級設定：未設定 / disabled = true 表示其下的特徵預設為停用；否則預設會針對其下的特徵，使用 monitoring_interval 啟用快照分析監控。 特徵層級設定：disabled = true 表示無論 EntityType 層級設定為何，都會停用；未設定 monitoring_interval 表示沿用 EntityType 層級設定；否則無論 EntityType 層級設定為何，都會使用 monitoring_interval 執行快照分析監控。 明確停用以快照分析為基礎的監控。 |
| `monitoring_interval_days` | `int32` 以快照分析為基礎的監控管道執行間隔設定。此值表示天數。 |
| `staleness_days` | `int32` 快照分析的自訂匯出特徵時間範圍。單位為一天。預設值為 3 週。最小值為 1 天。最大值為 4000 天。 |

## ThresholdConfig

Featurestore 監控門檻的設定。

| Fields ||
|---|---|
| Union field `threshold`。`threshold` 只能是下列其中之一： ||
| `value` | `double` 指定可觸發警示的閾值。1. 對於類別特徵，分布距離以 L-無窮範數計算。2. 對於數值特徵，分布距離以 Jensen--Shannon 散度計算。 若需要監控這些特徵，每個特徵都必須有非零的閾值。 否則不會為該特徵觸發警示。 |

## FetchFeatureValuesRequest

`FeatureOnlineStoreService.FetchFeatureValues` 的請求訊息。 所要求 Feature View 下的所有特徵都會被傳回。

| Fields ||
|---|---|
| `feature_view` | `string` 必填。FeatureView 資源格式 `projects/{project}/locations/{location}/featureOnlineStores/{featureOnlineStore}/featureViews/{featureView}` |
| `data_key` | `FeatureViewDataKey` 選填。要擷取特徵值的請求鍵。 |
| `data_format` | `FeatureViewDataFormat` 選填。 回應資料格式。 如未設定，將會使用 `FeatureViewDataFormat.KEY_VALUE`。 |

## FetchFeatureValuesResponse

`FeatureOnlineStoreService.FetchFeatureValues` 的回應訊息

| Fields ||
|---|---|
| `data_key` | `FeatureViewDataKey` 與此回應相關聯的資料鍵。僅會在 \[FeatureOnlineStoreService.StreamingFetchFeatureValues\]\[\] RPC 中填入。 |
| Union field `format`。`format` 只能是下列其中之一： ||
| `key_values` | `FeatureNameValuePairList` KeyValue 格式的特徵值。 |
| `proto_struct` | `Struct` proto Struct 格式的特徵值。 |

## FeatureNameValuePairList

以鍵（特徵名稱）與（特徵）值配對格式呈現的回應結構。

| Fields ||
|---|---|
| `features[]` | `FeatureNameValuePair` 特徵名稱與值的清單。 |

## FeatureNameValuePair

特徵名稱 \& 值配對。

| Fields ||
|---|---|
| `name` | `string` 特徵簡短名稱。 |
| Union field `data`。`data` 只能是下列其中之一： ||
| `value` | `FeatureValue` 特徵值。 |

## FileData

以 URI 為基礎的資料。

`FileData` 訊息包含指向特定媒體類型資料的 URI。用於表示儲存在 Google Cloud Storage 中的圖片、音訊和影片。

| Fields ||
|---|---|
| `mime_type` | `string` 必填。來源資料的 IANA 標準 MIME 類型。 |
| `file_uri` | `string` 必填。Google Cloud Storage 中檔案的 URI。 |
| `display_name` | `string` 選填。檔案的顯示名稱。用於提供標籤或檔名，以區分不同的檔案。此欄位僅會在 `PromptMessage` 中傳回，供提示詞管理使用。只有在伺服器端工具（`code_execution`、`google_search` 和 `url_context`）啟用時，才會用於 Gemini 呼叫。 |

## FileStatus

RagFile 狀態。

| Fields ||
|---|---|
| `state` | `State` 僅供輸出。 RagFile 狀態。 |
| `error_status` | `string` 僅供輸出。 僅在 `state` 欄位為 ERROR 時出現。 |

## State

RagFile 狀態。

| Enums ||
|---|---|
| `STATE_UNSPECIFIED` | RagFile 狀態未指定。 |
| `ACTIVE` | RagFile 資源已建立並成功建立索引。 |
| `ERROR` | RagFile 資源處於有問題的狀態。 詳情請參閱 `error_message` 欄位。 |

## FilterSplit

依據提供的篩選器，將輸入資料指派至訓練、驗證與測試集；未符合任何篩選器的資料片段會被忽略。目前僅支援包含 DataItems 的 Dataset。若此訊息中的任何篩選器不應符合任何項目，可將其設為「-」（減號）。

僅支援非結構化 Dataset。

| Fields ||
|---|---|
| `training_filter` | `string` 必填。 對 Dataset 的 DataItems 套用的篩選條件。 符合此篩選條件的 DataItems 會用於訓練模型。 可使用與 `DatasetService.ListDataItems` 中所用語法相同的篩選條件。 若單一 DataItem 符合多個 FilterSplit 篩選條件，則會依訓練、驗證、測試的順序，將其指派給第一個適用於它的集合。 |
| `validation_filter` | `string` 必填。 對 Dataset 的 DataItems 套用的篩選條件。 符合此篩選條件的 DataItems 會用於驗證模型。 可使用與 `DatasetService.ListDataItems` 中所用語法相同的篩選條件。 若單一 DataItem 符合多個 FilterSplit 篩選條件，則會依訓練、驗證、測試的順序，將其指派給第一個適用於它的集合。 |
| `test_filter` | `string` 必填。 對 Dataset 的 DataItems 套用的篩選條件。 符合此篩選條件的 DataItems 會用於測試模型。 可使用與 `DatasetService.ListDataItems` 中所用語法相同的篩選條件。 若單一 DataItem 符合多個 FilterSplit 篩選條件，則會依訓練、驗證、測試的順序，將其指派給第一個適用於它的集合。 |

## FluencyInput

fluency 指標的輸入。

| Fields ||
|---|---|
| `metric_spec` | `FluencySpec` 必填。 fluency score 指標的規格。 |
| `instance` | `FluencyInstance` 必填。 Fluency 執行個體。 |

## FluencyInstance

fluency 執行個體的規格。

| Fields ||
|---|---|
| `prediction` | `string` 必填。 受評模型的輸出。 |

## FluencyResult

fluency 結果的規格。

| Fields ||
|---|---|
| `explanation` | `string` 僅供輸出。fluency 分數的說明。 |
| `score` | `float` 僅供輸出。Fluency 分數。 |
| `confidence` | `float` 僅供輸出。fluency 分數的信賴度。 |

## FluencySpec

fluency score 指標的規格。

| Fields ||
|---|---|
| `version` | `int32` 選填。 要用於評估的版本。 |

## FractionSplit

依據指定的比例，將輸入資料指派至訓練、驗證及測試集。 `training_fraction`、`validation_fraction` 及 `test_fraction` 可選擇性提供，其總和必須最多為 1。 若提供的比例總和小於 1，其餘部分會由 Agent Platform 決定指派至哪些集合。 若未設定任何比例，預設約 80% 的資料用於訓練、10% 用於驗證、10% 用於測試。

| Fields ||
|---|---|
| `training_fraction` | `double` 要用於訓練 Model 的輸入資料比例。 |
| `validation_fraction` | `double` 要用於驗證 Model 的輸入資料比例。 |
| `test_fraction` | `double` 要用於評估 Model 的輸入資料比例。 |

## FulfillmentInput

fulfillment 指標的輸入。

| Fields ||
|---|---|
| `metric_spec` | `FulfillmentSpec` 必填。 fulfillment score 指標的規格。 |
| `instance` | `FulfillmentInstance` 必填。 Fulfillment 執行個體。 |

## FulfillmentInstance

fulfillment 執行個體的規格。

| Fields ||
|---|---|
| `prediction` | `string` 必填。 受評模型的輸出。 |
| `instruction` | `string` 必填。 用於與預測結果比較的推論指示提示詞。 |

## FulfillmentResult

fulfillment 結果的規格。

| Fields ||
|---|---|
| `explanation` | `string` 僅供輸出。fulfillment 分數的說明。 |
| `score` | `float` 僅供輸出。Fulfillment 分數。 |
| `confidence` | `float` 僅供輸出。fulfillment 分數的信賴度。 |

## FulfillmentSpec

fulfillment 指標的規格。

| Fields ||
|---|---|
| `version` | `int32` 選填。 要用於評估的版本。 |

## FunctionCall

模型傳回的預測 `FunctionCall`，包含代表 `FunctionDeclaration.name` 的字串，以及包含參數及其值的結構化 JSON 物件。

| Fields ||
|---|---|
| `id` | `string` 選填。 函式呼叫的專屬 ID。如果有填入，用戶端會執行 `function_call`，並傳回具有相符 `id` 的回應。 |
| `name` | `string` 選填。要呼叫的函式名稱。與 `FunctionDeclaration.name` 相符。 |
| `args` | `Struct` 選填。JSON 物件格式的函式參數與值。請參閱 `FunctionDeclaration.parameters`，瞭解參數詳細資料。 |
| `partial_args[]` | `PartialArg` 選填。函式呼叫的部分引數值。如果提供，代表以增量方式串流的引數／欄位。 |
| `will_continue` | `bool` 選填。 這是否為 FunctionCall 的最後一部分。如果為 true，預期後面還會有目前 FunctionCall 的另一則部分訊息。 |

## FunctionCallingConfig

函式呼叫設定。

| Fields ||
|---|---|
| `mode` | `Mode` 選填。函式呼叫模式。 |
| `allowed_function_names[]` | `string` 選填。要呼叫的函式名稱。僅當 Mode 為 ANY 時設定。函式名稱應相符 `FunctionDeclaration.name`。當 mode 設為 ANY 時，模型會從提供的函式名稱集合中預測函式呼叫。 |
| `stream_function_call_arguments` | `bool` 選填。設為 true 時，單一函式呼叫的引數會以多個部分／內容／回應串流輸出。部分參數結果會在 `FunctionCall.partial_args` 欄位中傳回。 |

## Mode

函式呼叫模式。

| Enums ||
|---|---|
| `MODE_UNSPECIFIED` | 未指定的函式呼叫模式。不應使用此值。 |
| `AUTO` | 預設模型行為，模型會決定要預測函式呼叫或自然語言回應。 |
| `ANY` | 模型受到限制，永遠只能預測函式呼叫。 若已設定 "allowed_function_names"，預測的函式呼叫將僅限於 "allowed_function_names" 中的任一個；否則，預測的函式呼叫將為所提供的 "function_declarations" 中的任一個。 |
| `NONE` | 模型不會預測任何函式呼叫。模型行為與未傳遞任何函式宣告時相同。 |
| `VALIDATED` | 模型受到限制，只能預測函式呼叫或自然語言回應。 若已設定 "allowed_function_names"，預測的函式呼叫將僅限於 "allowed_function_names" 中的任一個；否則，預測的函式呼叫將為所提供的 "function_declarations" 中的任一個。 |

## FunctionDeclaration

依據 [OpenAPI 3.0 規格](https://spec.openapis.org/oas/v3.0.3)定義的函式宣告結構化表示法。此宣告包含函式名稱、說明、參數與回應類型。此 FunctionDeclaration 代表一段程式碼區塊，可供模型用作 `Tool`，並由用戶端執行。

| Fields ||
|---|---|
| `name` | `string` 必填。 要呼叫的函式名稱。必須以字母或底線開頭。只能使用 a-z、A-Z、0-9，或底線、句點、冒號和連字號，長度上限為 128。 |
| `description` | `string` 選填。 函式的說明與用途。模型會用來決定如何呼叫函式，以及是否呼叫函式。 |
| `parameters` | `Schema` 選填。 以 JSON Schema 物件格式說明此函式的參數。對應 Open API 3.03 參數物件。字串索引鍵：參數名稱。參數名稱區分大小寫。結構描述值：定義參數所用類型的結構描述。如果函式沒有參數，可以不設定此欄位。參數名稱必須以字母或底線開頭，且只能包含字元 a-z、A-Z、0-9 或底線，長度上限為 64。包含 1 個必填參數與 1 個選填參數的範例：type: OBJECT properties: param1: type: STRING param2: type: INTEGER required: - param1 |
| `parameters_json_schema` | `Value` 選填。以 JSON Schema 格式說明函式的參數。結構描述必須描述一個物件，其屬性即為函式的參數。例如：{ "type": "object", "properties": { "name": { "type": "string" }, "age": { "type": "integer" } }, "additionalProperties": false, "required": ["name", "age"], "propertyOrdering": ["name", "age"] } 此欄位與 `parameters` 互斥。 |
| `response` | `Schema` 選填。 以 JSON Schema 格式說明此函式的輸出。對應 Open API 3.03 回應物件。結構描述會定義函式回應值所用的類型。 |
| `response_json_schema` | `Value` 選填。以 JSON Schema 格式說明此函式的輸出。由結構描述指定的值即為函式的回應值。此欄位與 `response` 互斥。 |

## FunctionResponse

從 `FunctionCall` 產生的結果輸出，包含代表 `FunctionDeclaration.name` 的字串，以及包含函式任何輸出的結構化 JSON 物件，會用作模型的上下文。其中應包含根據模型預測所進行之 `FunctionCall` 的結果。

| Fields ||
|---|---|
| `id` | `string` 選填。 此回應所對應函式呼叫的 ID。由用戶端填入，以對應函式呼叫的 `id`。 |
| `name` | `string` 必填。要呼叫的函式名稱。與 `FunctionDeclaration.name` 和 `FunctionCall.name` 相符。 |
| `response` | `Struct` 必填。JSON 物件格式的函式回應。使用 "output" 索引鍵指定函式輸出，使用 "error" 索引鍵指定錯誤詳細資料（如有）。如果未指定 "output" 和 "error" 索引鍵，則整個 "response" 會被視為函式輸出。 |
| `parts[]` | `FunctionResponsePart` 選填。構成函式回應的有序 `Parts`。各部分可以有不同的 IANA MIME 類型。 |

## FunctionResponseBlob

函式回應的原始媒體位元組。

文字不應以原始位元組傳送，請使用 'text' 欄位。

| Fields ||
|---|---|
| `mime_type` | `string` 必填。來源資料的 IANA 標準 MIME 類型。 |
| `data` | `bytes` 必要。原始位元組。 |
| `display_name` | `string` 選填。 blob 的顯示名稱。 用來提供標籤或檔案名稱以區分 blob，並從 `FunctionResponse.response` 參照該 blob（例如透過 `{"$ref": "<display_name>"}`）。 |

## FunctionResponseFileData

函式回應以 URI 為基礎的資料。

| Fields ||
|---|---|
| `mime_type` | `string` 必填。來源資料的 IANA 標準 MIME 類型。 |
| `file_uri` | `string` 必填。URI。 |
| `display_name` | `string` 選填。 檔案的顯示名稱。 用來提供標籤或檔案名稱以區分檔案資料，並從 `FunctionResponse.response` 參照該檔案（例如透過 `{"$ref": "<display_name>"}`）。 |

## FunctionResponsePart

一種資料類型，包含屬於 `FunctionResponse` 訊息的媒體。

`FunctionResponsePart` 由具有相關資料類型的資料組成。`FunctionResponsePart` 只能包含 `FunctionResponsePart.data` 中可接受的類型之一。

若 `inline_data` 欄位填有原始位元組，則 `FunctionResponsePart` 必須具有固定的 IANA MIME 類型，用以識別媒體的類型與子類型。

| Fields ||
|---|---|
| `media_processing` | `MediaProcessing` 選填。 模型用來處理此部分的媒體的策略。 這個欄位僅對影片部分（`inline_data` 或 MIME 類型為影片的 `file_data`）有意義。 非影片部分會忽略這個欄位。 |
| Union field `data`。函式回應部分的資料。 `data` 只能是下列其中之一： ||
| `inline_data` | `FunctionResponseBlob` 內嵌媒體位元組。 |
| `file_data` | `FunctionResponseFileData` 以 URI 為基礎的資料。 |

## MediaProcessing

模型用來處理輸入媒體以利理解的策略。

| Enums ||
|---|---|
| `MEDIA_PROCESSING_UNSPECIFIED` | 預設值。 模型會使用其特定的預設處理策略。 |
| `STATIC` | 固定速率的影格擷取。 模型會以固定速率擷取影格，並將全部影格放入上下文。 |
| `AGENTIC` | 模型驅動的動態導覽。 模型會動態瀏覽媒體。 建議大多數使用情境採用此策略。 |

## GatewayConfig

單一閘道的設定。

| Fields ||
|---|---|
| `network` | `string` 選填。要佈建 PSC-E 的網路資源 URI。若未提供，將使用 `default` 網路。格式：projects/{project}/global/networks/{network} |
| `subnetwork` | `string` 選填。要佈建 PSC-E 的子網路資源 URI。若未提供，將使用同一 {location} 的 `default` 子網路。格式：projects/{project}/regions/{region}/subnetworks/{subnetwork} |
| `dns_zone_name` | `string` 選填。 要在其中建立閘道 A 記錄的私有 Cloud DNS 受管區名稱。 這是受管區本身的名稱，而不是其 DNS 名稱：對於提供 `example.internal.` 服務的區，這個欄位採用區名稱，例如 `my-private-zone`。 區的 DNS 名稱會與為每個閘道產生的標籤結合，形成記錄的完整網域名稱，且必須在 255 個八位元組的 DNS 限制內。 如果完整名稱太長，閘道在嘗試建立 DNS 記錄時，佈建就會失敗。 |
| `state` | `State` 僅供輸出。Gateway 設定的狀態。 |
| `ip_address` | `string` 僅供輸出。PSC 端點的私人 IP 位址。 |
| `psc_endpoint` | `string` 僅供輸出。 Private Service Connect 端點轉送規則的自我連結或名稱。 |
| `dns_record` | `string` 僅供輸出。在 Cloud DNS 中建立的 A 記錄完整網域名稱。 |
| `allowed_projects[]` | `string` 選填。 允許將其自身的 PSC 端點連結至這個閘道 ServiceAttachment 的額外取用者專案。 這是 "decoupled" 模式，客戶會在不是這個閘道 `network` 專案的其他專案中建立 PSC 端點。 每個列出的專案都會強制執行 VPC-SC：它必須位於呼叫者的服務範圍內。 擁有 SemanticGovernancePolicyEngine 本身的專案一律會隱含允許，不必列出。 格式：`projects/{project}`（ID 或編號）。 |

## State

Gateway 設定的狀態。

| Enums ||
|---|---|
| `STATE_UNSPECIFIED` | 預設值。若省略狀態，會使用此值。 |
| `PROVISIONING` | 閘道正在佈建中。 |
| `ACTIVE` | 閘道為啟用狀態，可以使用。 |
| `DEPROVISIONING` | 閘道正在解除佈建。 |
| `INACTIVE` | 閘道為停用狀態。 |
| `FAILED` | 閘道佈建失敗。 |

## GcsDestination

要寫入輸出的 Google Cloud Storage 位置。

| Fields ||
|---|---|
| `output_uri_prefix` | `string` 必填。輸出目錄的 Google Cloud Storage URI。如果 URI 結尾不是 '/'，會自動附加 '/'。如果目錄不存在，會建立該目錄。 |

## GcsSource

輸入內容的 Google Cloud Storage 位置。

| Fields ||
|---|---|
| `uris[]` | `string` 必填。指向輸入檔案的 Google Cloud Storage URI（可為多個）。可能包含萬用字元。如要進一步瞭解萬用字元，請參閱 <https://cloud.google.com/storage/docs/wildcards>。 |

## GenAiAdvancedFeaturesConfig

GenAiAdvancedFeatures 的設定。

| Fields ||
|---|---|
| `rag_config` | `RagConfig` 擷取增強生成功能的設定。 |

## RagConfig

擷取增強生成功能的設定。

| Fields ||
|---|---|
| `enable_rag` | `bool` 如果為 true，在 ChatCompletion 請求中啟用擷取增強生成。啟用後，Endpoint 會被識別為 GenAI Endpoint，並使用 Arthedain 路由器。 |

## GenerateContentRequest

\[PredictionService.GenerateContent\] 的請求訊息。

| Fields ||
|---|---|
| `model` | `string` 必填。要使用的發布者模型或微調模型端點的完整名稱。發布者模型格式： `projects/{project}/locations/{location}/publishers/*/models/*` 已微調模型端點格式： `projects/{project}/locations/{location}/endpoints/{endpoint}` |
| `contents[]` | `Content` 必填。與模型目前對話的內容。對於單輪查詢，這是單一執行個體。對於多輪查詢，這是包含對話歷史 + 最新請求的重複欄位。 |
| `cached_content` | `string` 選填。用作提供預測服務上下文的快取內容名稱。注意：僅用於明確快取，使用者可以控管快取內容（例如要快取哪些內容）並享有保證的成本節省。格式：`projects/{project}/locations/{location}/cachedContents/{cachedContent}` |
| `tools[]` | `Tool` 選填。模型可用來產生下一個回應的 `Tools` 清單。`Tool` 是一段程式碼，可讓系統與外部系統互動，以執行動作或一組動作，這些動作超出模型的知識與範圍。 |
| `tool_config` | `ToolConfig` 選填。工具設定。此設定會在請求中提供的所有工具之間共用。 |
| `labels` | `map<string, string>` 選填。 請求的使用者定義中繼資料標籤。 它僅用於計費與報表。 標籤鍵與值長度不得超過 63 個字元（Unicode 碼點），且只能包含小寫字母、數字字元、底線與破折號。 允許使用國際字元。 標籤值為選填。 標籤鍵必須以字母開頭。 |
| `safety_settings[]` | `SafetySetting` 選填。每次請求用於封鎖不安全內容的設定。套用於 GenerateContentResponse.candidates。 |
| `model_armor_config` | `ModelArmorConfig` 選填。使用 Model Armor 服務進行提示詞與回應清理的設定。若已提供，則不得提供 safety_settings。 |
| `generation_config` | `GenerationConfig` 選填。產生設定。 |
| `system_instruction` | `Content` 選填。使用者為模型提供的系統指示。注意：各部分中僅應使用文字，且每個部分中的內容將位於獨立的段落中。 |

## GenerateContentResponse

\[PredictionService.GenerateContent\] 的回應訊息。

| Fields ||
|---|---|
| `candidates[]` | `Candidate` 僅供輸出。生成的候選回應。 |
| `model_version` | `string` 僅供輸出。用於生成回應的模型版本。 |
| `create_time` | `Timestamp` 僅供輸出。 向伺服器提出請求的時間戳記。 |
| `response_id` | `string` 僅供輸出。response_id 用於識別每個回應。它是 event_id 的編碼。 |
| `prompt_feedback` | `PromptFeedback` 僅供輸出。請求中傳送之提示詞的內容篩選結果。注意：僅在第一個串流區塊中傳送。僅在因違反內容規定而未生成任何候選回應時才會發生。 |
| `usage_metadata` | `UsageMetadata` 關於回應的使用量中繼資料。 |

## PromptFeedback

請求中傳送之提示詞的內容篩選結果。注意：僅在第一個串流區塊中傳送，且僅在因違反內容規定而未生成任何候選回應時才會傳送。

| Fields ||
|---|---|
| `block_reason` | `BlockedReason` 僅供輸出。提示詞遭到封鎖的原因。 |
| `safety_ratings[]` | `SafetyRating` 僅供輸出。提示詞的安全性評級清單。每個類別有一個評級。 |
| `block_reason_message` | `string` 僅供輸出。可讀訊息，說明提示詞遭到封鎖的原因。 |

## BlockedReason

提示詞遭到封鎖的原因。

| Enums ||
|---|---|
| `BLOCKED_REASON_UNSPECIFIED` | 封鎖原因未指定。 |
| `SAFETY` | 提示詞因安全性原因遭到封鎖。 |
| `OTHER` | 提示詞因其他原因遭到封鎖。例如，可能是因為提示詞的語言，或因為其中包含其他有害內容。 |
| `BLOCKLIST` | 提示詞遭到封鎖，因為其中包含術語封鎖清單中的詞彙。 |
| `PROHIBITED_CONTENT` | 提示詞遭到封鎖，因為其中包含禁止的內容。 |
| `MODEL_ARMOR` | 提示詞遭到 Model Armor 封鎖。 |
| `IMAGE_SAFETY` | 提示詞遭到封鎖，因為其中包含對圖片生成而言不安全的內容。 |
| `JAILBREAK` | 提示詞遭到封鎖，因為被認定為越獄嘗試。 |

## UsageMetadata

關於內容生成請求與回應的使用量中繼資料。此訊息提供 token 使用量與其他相關指標的詳細明細。

| Fields ||
|---|---|
| `prompt_token_count` | `int32` 提示詞中的 token 總數。這包括請求中提供的任何文字、圖片或其他媒體。當 `cached_content` 設定時，也包括快取內容中的 token 數量。 |
| `candidates_token_count` | `int32` 生成候選回應中的 token 總數。 |
| `total_token_count` | `int32` 整個請求的 token 總數。這是 `prompt_token_count`、`candidates_token_count`、`tool_use_prompt_token_count` 和 `thoughts_token_count` 的總和。 |
| `tool_use_prompt_token_count` | `int32` 僅供輸出。工具執行結果中的 token 數量（若適用），這些結果會作為輸入回傳給模型。 |
| `thoughts_token_count` | `int32` 僅供輸出。屬於模型生成的「思考」輸出部分的 token 數量（若適用）。 |
| `cached_content_token_count` | `int32` 僅供輸出。此請求所用快取內容中的 token 數量。 |
| `prompt_tokens_details[]` | `ModalityTokenCount` 僅供輸出。提示詞中各模態 token 數量的詳細明細。 |
| `cache_tokens_details[]` | `ModalityTokenCount` 僅供輸出。快取內容中各模態 token 數量的詳細明細。 |
| `candidates_tokens_details[]` | `ModalityTokenCount` 僅供輸出。生成候選回應中各模態 token 數量的詳細明細。 |
| `tool_use_prompt_tokens_details[]` | `ModalityTokenCount` 僅供輸出。工具執行結果中各模態 token 數量的詳細明細，這些結果會作為輸入回傳給模型。 |
| `traffic_type` | `TrafficType` 僅供輸出。此請求的流量類型。 |

## TrafficType

處理此請求的流量類型，表示消耗哪種配額。

| Enums ||
|---|---|
| `TRAFFIC_TYPE_UNSPECIFIED` | 未指定的請求流量類型。 |
| `ON_DEMAND` | 此請求使用隨用隨付配額處理。 |
| `ON_DEMAND_PRIORITY` | 用於 Priority Pay-As-You-Go 流量的類型。 |
| `ON_DEMAND_FLEX` | 用於 Flex 流量的類型。 |
| `PROVISIONED_THROUGHPUT` | 用於 Provisioned Throughput 流量的類型。 |

## GenerateFetchAccessTokenRequest

`FeatureOnlineStoreService.GenerateFetchAccessToken` 的請求訊息。

| Fields ||
|---|---|
| `feature_view` | `string` FeatureView 資源格式 `projects/{project}/locations/{location}/featureOnlineStores/{featureOnlineStore}/featureViews/{featureView}` |

## GenerateFetchAccessTokenResponse

`FeatureOnlineStoreService.GenerateFetchAccessToken` 的回應訊息。

| Fields ||
|---|---|
| `access_token` | `string` OAuth 2.0 存取 token。 |
| `expire_time` | `Timestamp` Token 到期時間。 這個欄位一定會設定 |

## GenerateSyntheticDataRequest

DataFoundryService.GenerateSyntheticData 的請求訊息。 其中包含產生合成資料所需的設定與資訊。

| Fields ||
|---|---|
| `location` | `string` 必填。 處理合成資料產生請求的地理位置。格式應為 `projects/{project}/locations/{location}`。 例如，`projects/my-project/locations/us-central1`。 |
| `count` | `int32` 必填。 要產生的合成範例數量。對於此無狀態 API，您可以在單一請求中產生最多 50 個範例。 |
| `output_field_specs[]` | `OutputFieldSpec` 必填。 定義要產生的每個合成範例的結構描述，以欄位清單定義。 |
| `examples[]` | `SyntheticExample` 選填。 少樣本範例清單，可協助模型瞭解所產生合成資料期望的風格、語氣與格式。提供這些少樣本範例可大幅提升輸出的品質與相關性。 |
| Union field `strategy`。指定應如何產生合成資料。 請選擇其中一種可用策略。 `strategy` 只能是下列其中之一： ||
| `task_description` | `TaskDescriptionStrategy` 根據您想要的工作或資料的高階描述，產生合成資料。 |

## GenerateSyntheticDataResponse

`GenerateSyntheticData` 方法的回應訊息，包含 Gen AI 評估服務所產生的合成範例。

| Fields ||
|---|---|
| `synthetic_examples[]` | `SyntheticExample` 產生的合成範例清單，每個範例都包含一個根據您的請求產生的完整合成資料執行個體。 |

## GenerateVideoResponse

產生影片回應。

| Fields ||
|---|---|
| `generated_samples[] (deprecated)` | `string` > [!WARNING] > 此項目已淘汰！ 已生成影片的雲端儲存 URI。 |
| `rai_media_filtered_reasons[]` | `string` 若有任何影片因 RAI 政策遭到篩選，傳回 RAI 失敗原因。 |
| `rai_media_filtered_count` | `int32` 指出是否有任何影片因 RAI 政策遭到篩選。 |

## GenerationConfig

內容產生的設定。

此訊息包含控制模型產生內容方式的所有參數。可用來影響輸出的隨機性、長度與結構。

| Fields ||
|---|---|
| `stop_sequences[]` | `string` 選填。會讓模型停止產生更多 token 的字元序列清單。如果產生了停止序列，輸出會在該處結束。這有助於控制輸出的長度與結構。例如，您可以使用 \["\\n", "###"\]，在換行或特定標記處停止生成。 |
| `response_mime_type (deprecated)` | `string` > [!WARNING] > 此項目已淘汰！ 選填。 回應的 IANA 標準 MIME 類型。 模型會產生符合此 MIME 類型的輸出。 支援的值包括 'text/plain'（預設）和 'application/json'。 需要提示模型輸出適當的回應類型，否則行為未定義。 已淘汰：請改用 `response_format`。 |
| `response_modalities[]` | `Modality` 選填。回應的模態。模型會產生包含所有指定模態的回應。例如，如果此欄位設為 `[TEXT, IMAGE]`，回應會同時包含文字和圖片。 |
| `thinking_config` | `ThinkingConfig` 選填。思考功能的設定。如果為不支援思考功能的模型設定此欄位，系統會傳回錯誤。 |
| `response_format[]` | `ResponseFormat` 選填。供模型設定輸出格式與傳遞方式的新回應格式欄位。 |
| `temperature` | `float` 選填。控制輸出隨機性。較高的溫度會產生更有創意、更多樣化的回應，較低的溫度則會讓輸出更可預測、更聚焦。有效範圍為 (0.0, 2.0\]。 |
| `top_p` | `float` 選填。指定核心取樣的門檻。模型只會考慮累積機率至少達到 `top_p` 的最小 token 集合。這有助於產生更多樣化、較不重複的回應。例如，`top_p` 為 0.9 表示模型會考慮 token，直到可選 token 的累積機率達到 0.9。建議調整溫度或 `top_p` 其中之一，但不要同時調整兩者。 |
| `top_k` | `float` 選填。指定 top-k 取樣的門檻。模型只會考慮下一個 token 最可能的 k 個 token。這有助於產生更連貫、較不隨機的文字。例如，`top_k` 為 40 表示模型會從 40 個最可能的單字中選擇下一個單字。 |
| `candidate_count` | `int32` 選填。要產生的候選回應數量。較高的 `candidate_count` 可以提供更多選項，但也會消耗更多資源。這有助於產生多種回應並從中選擇最佳回應。 |
| `max_output_tokens` | `int32` 選填。回應中要產生的最大 token 數量。一個 token 約為四個字元。預設值因模型而異。此參數可用來控制產生文字的長度，避免回應過長。 |
| `response_logprobs` | `bool` 選填。如果設為 true，系統會傳回輸出 token 的對數機率。對數機率是 token 出現在輸出中的機率的對數。對數機率越高，表示 token 越有可能被產生。這有助於分析模型對自身輸出的信心，並協助偵錯。 |
| `logprobs` | `int32` 選填。要為每個 token 傳回的前幾大對數機率數量。可用來查看在特定位置上，哪些其他 token 被視為可能的候選 token。較高的值會傳回更多選項，但也會增加回應的大小。 |
| `presence_penalty` | `float` 選填。對已出現在產生文字中的 token 進行懲罰。正值會鼓勵模型產生更多樣化、較不重複的文字。有效值範圍為 \[-2.0, 2.0\]。 |
| `frequency_penalty` | `float` 選填。根據 token 在產生文字中出現的頻率進行懲罰。正值有助於減少單字與片語的重複。有效值範圍為 \[-2.0, 2.0\]。 |
| `seed` | `int32` 選填。隨機數產生器的種子。設定種子後，可以讓模型的輸出大致具有確定性。對於指定的提示詞與參數（例如 temperature、top_p 等），模型每次都會產生相同的回應。不過，這並不保證絕對確定的行為。這與 `temperature` 等參數不同，後者控制隨機性的*程度*。`seed` 可確保模型做出的「隨機」選擇在每次執行時都相同，因此對於測試與確保可重現的結果至關重要。 |
| `response_schema (deprecated)` | `Schema` > [!WARNING] > 此項目已淘汰！ 選填。 可讓您為模型回應指定結構定義，確保輸出符合特定結構。 這有助於產生 JSON 等結構化資料。 此結構定義是 [OpenAPI 3.0 schema object](https://spec.openapis.org/oas/v3.0.3#schema) 物件的子集。 設定這個欄位時，您也必須將 `response_mime_type` 設為 `application/json`。 已淘汰：請改用 `response_format`。 |
| `response_json_schema (deprecated)` | `Value` > [!WARNING] > 此項目已淘汰！ 選填。 設定這個欄位時，必須省略 `response_schema`，且必須將 `response_mime_type` 設為 `application/json`。 已淘汰：請改用 `response_format`。 |
| `routing_config` | `RoutingConfig` 選填。路由設定。 |
| `audio_timestamp` | `bool` 選填。如果啟用，音訊時間戳記會包含在傳送給模型的請求中。這有助於將音訊與回應中的其他模態同步。 |
| `media_resolution` | `MediaResolution` 選填。輸入媒體內容取樣的 token 解析度。用於控制回應品質與用來表示媒體的 token 數量之間的取捨。較高的解析度可讓模型感知更多細節，進而產生更細緻的回應，但也會使用更多 token。這不會影響傳送給模型的圖片尺寸。 |
| `speech_config` | `SpeechConfig` 選填。語音生成設定。 |
| `enable_affective_dialog` | `bool` 選填。如果啟用，模型會偵測情緒並據此調整回應。例如，如果模型偵測到使用者感到沮喪，可能會提供更有同理心的回應。 |
| `image_config (deprecated)` | `ImageConfig` > [!WARNING] > 此項目已淘汰！ 選填。 用於影像生成特徵的設定。 已淘汰：請改用 `response_format.image`。 |

## MediaResolution

輸入媒體的媒體解析度。

| Enums ||
|---|---|
| `MEDIA_RESOLUTION_UNSPECIFIED` | 尚未設定媒體解析度。 |
| `MEDIA_RESOLUTION_LOW` | 媒體解析度設為低 (64 tokens)。 |
| `MEDIA_RESOLUTION_MEDIUM` | 媒體解析度設為中 (256 tokens)。 |
| `MEDIA_RESOLUTION_HIGH` | 媒體解析度設為高（使用 256 tokens 的縮放重新取景）。 |

## Modality

回應的模態。

| Enums ||
|---|---|
| `MODALITY_UNSPECIFIED` | 未指定的模態。將以文字處理。 |
| `TEXT` | 文字模態。 |
| `IMAGE` | 圖片模態。 |
| `AUDIO` | 音訊模態。 |
| `VIDEO` | 影片模態。 |

## RoutingConfig

將請求路由至特定模型的設定。可用來控制產生內容時使用的模型，可自動進行或透過指定模型名稱。

| Fields ||
|---|---|
| Union field `routing_config`。請求的路由模式。 `routing_config` 只能是下列其中之一： ||
| `auto_mode` | `AutoRoutingMode` 在此模式下，模型會根據請求內容自動選定。 |
| `manual_mode` | `ManualRoutingMode` 在此模式下，模型由使用者手動指定。 |

## AutoRoutingMode

自動路由的設定。

指定自動路由時，路由會由預先訓練的路由模型與客戶提供的模型路由偏好決定。

| Fields ||
|---|---|
| `model_routing_preference` | `ModelRoutingPreference` 模型路由偏好設定。 |

## ModelRoutingPreference

模型路由偏好設定。

| Enums ||
|---|---|
| `UNKNOWN` | 未指定的模型路由偏好設定。 |
| `PRIORITIZE_QUALITY` | 將選擇模型以優先提升回應的品質。 |
| `BALANCED` | 將選擇模型以兼顧品質與成本。 |
| `PRIORITIZE_COST` | 將選擇模型以優先降低請求的成本。 |

## ManualRoutingMode

手動路由的設定。

指定手動路由時，模型會根據提供的模型名稱選取。

| Fields ||
|---|---|
| `model_name` | `string` 要使用的模型名稱。僅接受公開的 LLM 模型。 |

## ThinkingConfig

模型思考功能的設定。

「思考」是模型將複雜工作拆解為較小、可管理步驟的過程。這可讓模型對工作進行推理、規劃方法，並執行計畫以產生高品質的回應。

| Fields ||
|---|---|
| `include_thoughts` | `bool` 選填。如果為 true，模型會在回應中包含其思考內容。「思考內容」是模型得出最終回應所採取的中間步驟。這些內容可以深入瞭解模型的推理過程，並協助偵錯。如果此值為 true，只有在可用時才會傳回思考內容。 |
| `thinking_budget` | `int32` 選填。模型思考過程的 token 預算。模型會盡力維持在此預算內。可用來控制回應品質與延遲之間的取捨。 |
| `thinking_level` | `ThinkingLevel` 選填。模型應產生的思考 token 數量。 |

## ThinkingLevel

模型的思考層級。

| Enums ||
|---|---|
| `THINKING_LEVEL_UNSPECIFIED` | 未指定的思考層級。 |
| `LOW` | 低思考等級。 |
| `MEDIUM` | 中思考等級。 |
| `HIGH` | 高思考等級。 |
| `MINIMAL` | MINIMAL 思考層級。 |
| `XHIGH` | XHIGH 思考層級。 |

## GenericOperationMetadata

所有作業共用的通用中繼資料。

| Fields ||
|---|---|
| `partial_failures[]` | `Status` 僅供輸出。 遇到部分失敗。 例如：無法讀取的單一檔案 這個欄位絕不能超過 20 個項目。 狀態詳細資料欄位會包含標準 Google Cloud 錯誤詳細資料。 |
| `create_time` | `Timestamp` 僅供輸出。 建立作業的時間。 |
| `update_time` | `Timestamp` 僅供輸出。 作業上次更新的時間。 如果作業已完成（無論成功與否），這就是完成時間。 |

## GenieSource

包含自 Generative AI Studio 產生的模型來源相關資訊。

| Fields ||
|---|---|
| `base_model_uri` | `string` 必填。公開基礎模型 URI。 |

## GetAnnotationSpecRequest

`DatasetService.GetAnnotationSpec` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。 AnnotationSpec 資源的名稱。 格式：`projects/{project}/locations/{location}/datasets/{dataset}/annotationSpecs/{annotation_spec}` |
| `read_mask` | `FieldMask` 指定要讀取哪些欄位的遮罩。 |

## GetArtifactRequest

`MetadataService.GetArtifact` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。要擷取的 Artifact 資源名稱。格式：`projects/{project}/locations/{location}/metadataStores/{metadatastore}/artifacts/{artifact}` |

## GetBatchPredictionJobRequest

`JobService.GetBatchPredictionJob` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。 BatchPredictionJob 資源的名稱。 格式：`projects/{project}/locations/{location}/batchPredictionJobs/{batch_prediction_job}` |

## GetCachedContentRequest

`GenAiCacheService.GetCachedContent` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。參照快取內容的資源名稱 |

## GetContextRequest

`MetadataService.GetContext` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。要擷取的 Context 資源名稱。格式：`projects/{project}/locations/{location}/metadataStores/{metadatastore}/contexts/{context}` |

## GetCustomJobRequest

`JobService.GetCustomJob` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。 CustomJob 資源的名稱。 格式：`projects/{project}/locations/{location}/customJobs/{custom_job}` |

## GetDatasetRequest

`DatasetService.GetDataset` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。資料集資源的名稱。 |
| `read_mask` | `FieldMask` 指定要讀取哪些欄位的遮罩。 |

## GetDatasetVersionRequest

`DatasetService.GetDatasetVersion` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。 要刪除的 Dataset 版本資源名稱。 格式：`projects/{project}/locations/{location}/datasets/{dataset}/datasetVersions/{dataset_version}` |
| `read_mask` | `FieldMask` 指定要讀取哪些欄位的遮罩。 |

## GetDeploymentResourcePoolRequest

GetDeploymentResourcePool 方法的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。 要擷取的 DeploymentResourcePool 名稱。 格式：`projects/{project}/locations/{location}/deploymentResourcePools/{deployment_resource_pool}` |

## GetEndpointRequest

`EndpointService.GetEndpoint` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。Endpoint 資源的名稱。格式：`projects/{project}/locations/{location}/endpoints/{endpoint}` |

## GetEntityTypeRequest

`FeaturestoreService.GetEntityType` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。 EntityType 資源的名稱。 格式：`projects/{project}/locations/{location}/featurestores/{featurestore}/entityTypes/{entity_type}` |

## GetExecutionRequest

`MetadataService.GetExecution` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。要擷取的 Execution 資源名稱。格式：`projects/{project}/locations/{location}/metadataStores/{metadatastore}/executions/{execution}` |

## GetFeatureGroupRequest

`FeatureRegistryService.GetFeatureGroup` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。FeatureGroup 資源的名稱。 |

## GetFeatureOnlineStoreRequest

`FeatureOnlineStoreAdminService.GetFeatureOnlineStore` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。FeatureOnlineStore 資源的名稱。 |

## GetFeatureRequest

`FeaturestoreService.GetFeature` 的請求訊息。 `FeatureRegistryService.GetFeature` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。 Feature 資源的名稱。 以 entity_type 作為父項的格式：`projects/{project}/locations/{location}/featurestores/{featurestore}/entityTypes/{entity_type}` 以 feature_group 作為父項的格式：`projects/{project}/locations/{location}/featureGroups/{feature_group}` |

## GetFeatureViewRequest

`FeatureOnlineStoreAdminService.GetFeatureView` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。 FeatureView 資源的名稱。 格式：`projects/{project}/locations/{location}/featureOnlineStores/{feature_online_store}/featureViews/{feature_view}` |

## GetFeatureViewSyncRequest

`FeatureOnlineStoreAdminService.GetFeatureViewSync` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。 FeatureViewSync 資源的名稱。 格式：`projects/{project}/locations/{location}/featureOnlineStores/{feature_online_store}/featureViews/{feature_view}/featureViewSyncs/{feature_view_sync}` |

## GetFeaturestoreRequest

`FeaturestoreService.GetFeaturestore` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。Featurestore 資源的名稱。 |

## GetHyperparameterTuningJobRequest

`JobService.GetHyperparameterTuningJob` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。 HyperparameterTuningJob 資源的名稱。 格式：`projects/{project}/locations/{location}/hyperparameterTuningJobs/{hyperparameter_tuning_job}` |

## GetIndexEndpointRequest

`IndexEndpointService.GetIndexEndpoint` 的請求訊息

| Fields ||
|---|---|
| `name` | `string` 必填。 IndexEndpoint 資源的名稱。 格式：`projects/{project}/locations/{location}/indexEndpoints/{index_endpoint}` |

## GetIndexRequest

`IndexService.GetIndex` 的請求訊息

| Fields ||
|---|---|
| `name` | `string` 必填。Index 資源的名稱。格式：`projects/{project}/locations/{location}/indexes/{index}` |

## GetMetadataSchemaRequest

`MetadataService.GetMetadataSchema` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。要擷取的 MetadataSchema 資源名稱。格式：`projects/{project}/locations/{location}/metadataStores/{metadatastore}/metadataSchemas/{metadataschema}` |

## GetMetadataStoreRequest

`MetadataService.GetMetadataStore` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。要擷取的 MetadataStore 資源名稱。格式：`projects/{project}/locations/{location}/metadataStores/{metadatastore}` |

## GetModelDeploymentMonitoringJobRequest

`JobService.GetModelDeploymentMonitoringJob` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。 ModelDeploymentMonitoringJob 的資源名稱。 格式：`projects/{project}/locations/{location}/modelDeploymentMonitoringJobs/{model_deployment_monitoring_job}` |

## GetModelEvaluationRequest

`ModelService.GetModelEvaluation` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。ModelEvaluation 資源的名稱。格式：`projects/{project}/locations/{location}/models/{model}/evaluations/{evaluation}` |

## GetModelEvaluationSliceRequest

`ModelService.GetModelEvaluationSlice` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。ModelEvaluationSlice 資源的名稱。格式：`projects/{project}/locations/{location}/models/{model}/evaluations/{evaluation}/slices/{slice}` |

## GetModelRequest

`ModelService.GetModel` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。Model 資源的名稱。格式： `projects/{project}/locations/{location}/models/{model}` 如要取得模型的特定版本，另請提供版本 ID 或版本別名。範例： `projects/{project}/locations/{location}/models/{model}@2` 或 `projects/{project}/locations/{location}/models/{model}@golden` 若未指定版本 ID 或別名，將傳回「default」版本。「default」版本別名會為模型的第一個版本建立，之後可移至其他版本。將正好有一個預設版本。 |

## GetNasJobRequest

`JobService.GetNasJob` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。 NasJob 資源的名稱。 格式：`projects/{project}/locations/{location}/nasJobs/{nas_job}` |

## GetNasTrialDetailRequest

`JobService.GetNasTrialDetail` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。 NasTrialDetail 資源的名稱。 格式：`projects/{project}/locations/{location}/nasJobs/{nas_job}/nasTrialDetails/{nas_trial_detail}` |

## GetNotebookExecutionJobRequest

\[NotebookService.GetNotebookExecutionJob\] 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。NotebookExecutionJob 資源的名稱。 |
| `view` | `NotebookExecutionJobView` 選填。NotebookExecutionJob 檢視。預設為 BASIC。 |

## GetNotebookRuntimeRequest

`NotebookService.GetNotebookRuntime` 的請求訊息

| Fields ||
|---|---|
| `name` | `string` 必填。NotebookRuntime 資源的名稱。若 spanner 中沒有這樣的 NotebookRuntime，請直接擲出 NotFound 例外，而不要檢查名稱是否為有效的 NotebookRuntime 資源名稱格式。 |

## GetNotebookRuntimeTemplateRequest

`NotebookService.GetNotebookRuntimeTemplate` 的請求訊息

| Fields ||
|---|---|
| `name` | `string` 必填。NotebookRuntimeTemplate 資源的名稱。格式：`projects/{project}/locations/{location}/notebookRuntimeTemplates/{notebook_runtime_template}` |

## GetPersistentResourceRequest

`PersistentResourceService.GetPersistentResource` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。 PersistentResource 資源的名稱。 格式：`projects/{project_id_or_number}/locations/{location_id}/persistentResources/{persistent_resource_id}` |

## GetPipelineJobRequest

`PipelineService.GetPipelineJob` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。 PipelineJob 資源的名稱。 格式：`projects/{project}/locations/{location}/pipelineJobs/{pipeline_job}` |

## GetPublisherModelRequest

`ModelGardenService.GetPublisherModel` 的請求訊息

| Fields ||
|---|---|
| `name` | `string` 必填。 PublisherModel 資源的名稱。 格式：`publishers/{publisher}/models/{publisher_model}` |
| `language_code` | `string` 選填。IETF BCP-47 語言代碼，代表應以何種語言撰寫發布者模型的文字資訊。 |
| `view` | `PublisherModelView` 選填。PublisherModel 檢視，指定要讀取哪些欄位。 |
| `is_hugging_face_model` | `bool` 選填。布林值，表示請求的模型是否為 Hugging Face 模型。 |
| `hugging_face_token` | `string` 選填。 用於存取 Hugging Face 閘控模型的 Token。 |

## GetRagCorpusRequest

`VertexRagDataService.GetRagCorpus` 的請求訊息

| Fields ||
|---|---|
| `name` | `string` 必填。 RagCorpus 資源的名稱。 格式：`projects/{project}/locations/{location}/ragCorpora/{rag_corpus}` |

## GetRagEngineConfigRequest

`VertexRagDataService.GetRagEngineConfig` 的請求訊息

| Fields ||
|---|---|
| `name` | `string` 必填。RagEngineConfig 資源的名稱。格式：`projects/{project}/locations/{location}/ragEngineConfig` |

## GetRagFileRequest

`VertexRagDataService.GetRagFile` 的請求訊息

| Fields ||
|---|---|
| `name` | `string` 必填。 RagFile 資源的名稱。 格式：`projects/{project}/locations/{location}/ragCorpora/{rag_corpus}/ragFiles/{rag_file}` |

## GetReasoningEngineRequest

`ReasoningEngineService.GetReasoningEngine` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。 ReasoningEngine 資源的名稱。 格式：`projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}` |

## GetResponseRequest

`PredictionService.GetResponse` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。Response 資源的名稱。格式：`projects/{project}/locations/{location}/endpoints/{endpoint}/responses/{response}` |

## GetSandboxEnvironmentRequest

`SandboxEnvironmentService.GetSandboxEnvironment` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。 沙箱環境的資源名稱。 格式：`projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}/sandboxEnvironments/{sandbox_environment}` |

## GetSandboxEnvironmentSnapshotRequest

`SandboxEnvironmentService.GetSandboxEnvironmentSnapshot` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。 沙箱環境快照的資源名稱。 格式：`projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}/sandboxEnvironmentSnapshots/{sandbox_environment_snapshot}` |

## GetSandboxEnvironmentTemplateRequest

`SandboxEnvironmentService.GetSandboxEnvironmentTemplate` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。 沙箱環境範本的資源名稱。 格式：`projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}/sandboxEnvironmentTemplates/{sandbox_environment_template}` |

## GetScheduleRequest

`ScheduleService.GetSchedule` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。Schedule 資源的名稱。格式：`projects/{project}/locations/{location}/schedules/{schedule}` |

## GetSemanticGovernancePolicyEngineRequest

GetSemanticGovernancePolicyEngine 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。要擷取的 SemanticGovernancePolicyEngine 資源名稱。格式：projects/{project}/locations/{location}/semanticGovernancePolicyEngine |

## GetSemanticGovernancePolicyRequest

SemanticGovernancePolicyService.GetSemanticGovernancePolicy 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。 SemanticGovernancePolicy 資源的名稱。 格式：`projects/{project}/locations/{location}/semanticGovernancePolicies/{semantic_governance_policy}` |

## GetServingProfileRequest

`ServingProfileService.GetServingProfile` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。 ServingProfile 資源的名稱。 格式：`projects/{project}/locations/{location}/servingProfiles/{serving_profile}` |

## GetSessionRequest

`SessionService.GetSession` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。 工作階段的資源名稱。 格式：`projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}/sessions/{session}` |

## GetSpecialistPoolRequest

`SpecialistPoolService.GetSpecialistPool` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。 SpecialistPool 資源的名稱。 格式為 `projects/{project}/locations/{location}/specialistPools/{specialist_pool}`。 |

## GetStudyRequest

`VizierService.GetStudy` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。Study 資源的名稱。格式：`projects/{project}/locations/{location}/studies/{study}` |

## GetTensorboardExperimentRequest

`TensorboardService.GetTensorboardExperiment` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。TensorboardExperiment 資源的名稱。格式：`projects/{project}/locations/{location}/tensorboards/{tensorboard}/experiments/{experiment}` |

## GetTensorboardRequest

`TensorboardService.GetTensorboard` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。Tensorboard 資源的名稱。格式：`projects/{project}/locations/{location}/tensorboards/{tensorboard}` |

## GetTensorboardRunRequest

`TensorboardService.GetTensorboardRun` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。TensorboardRun 資源的名稱。格式：`projects/{project}/locations/{location}/tensorboards/{tensorboard}/experiments/{experiment}/runs/{run}` |

## GetTensorboardTimeSeriesRequest

`TensorboardService.GetTensorboardTimeSeries` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。 TensorboardTimeSeries 資源的名稱。 格式：`projects/{project}/locations/{location}/tensorboards/{tensorboard}/experiments/{experiment}/runs/{run}/timeSeries/{time_series}` |

## GetTrainingPipelineRequest

`PipelineService.GetTrainingPipeline` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。 TrainingPipeline 資源的名稱。 格式：`projects/{project}/locations/{location}/trainingPipelines/{training_pipeline}` |

## GetTrialRequest

`VizierService.GetTrial` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。Trial 資源的名稱。格式：`projects/{project}/locations/{location}/studies/{study}/trials/{trial}` |

## GetTuningJobRequest

`GenAiTuningService.GetTuningJob` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。要擷取的微調工作名稱。格式：`projects/{project}/locations/{location}/tuningJobs/{tuning_job}` |

## GoAway

伺服器很快將無法為用戶端提供服務。

| Fields ||
|---|---|
| `time_left` | `Duration` 連線在遭到 ABORTED 終止前的剩餘時間。 此處傳回的最短時間，會依指定模型的速率限制而有不同的規定。 |

## GoogleDriveSource

輸入內容的 Google Drive 位置。

| Fields ||
|---|---|
| `resource_ids[]` | `ResourceId` 必填。 Google Drive 資源 ID。 |

## ResourceId

Google Drive 資源的類型和 ID。

| Fields ||
|---|---|
| `resource_type` | `ResourceType` 必填。 Google Drive 資源的類型。 |
| `resource_id` | `string` 必填。Google Drive 資源的 ID。 |

## ResourceType

Google Drive 資源的類型。

| Enums ||
|---|---|
| `RESOURCE_TYPE_UNSPECIFIED` | 未指定的資源類型。 |
| `RESOURCE_TYPE_FILE` | 檔案資源類型。 |
| `RESOURCE_TYPE_FOLDER` | 資料夾資源類型。 |

## GoogleMaps

由 Google 支援、用於擷取公開地圖資料以進行接地的工具。

| Fields ||
|---|---|
| `enable_widget (deprecated)` | `bool` > [!WARNING] > 此項目已淘汰！ 選填。 已淘汰：Google 地圖接地功能中的 Google 地圖情境小工具行為即將淘汰；此欄位計畫移除，移除後將不再有任何作用。 若為 true，請在回應中加入小工具上下文 token。 |

## GoogleSearchRetrieval

由 Google 支援、用於擷取公開網路資料以進行接地的工具。

| Fields ||
|---|---|
| `dynamic_retrieval_config` | `DynamicRetrievalConfig` 指定給定來源的動態擷取設定。 |

## GroundednessInput

groundedness 指標的輸入。

| Fields ||
|---|---|
| `metric_spec` | `GroundednessSpec` 必填。 groundedness 指標的規格。 |
| `instance` | `GroundednessInstance` 必填。 Groundedness 執行個體。 |

## GroundednessInstance

groundedness 執行個體的規格。

| Fields ||
|---|---|
| `prediction` | `string` 必填。 受評模型的輸出。 |
| `context` | `string` 必填。 內容中提供的背景資訊，用來與預測結果比較。 |

## GroundednessResult

groundedness 結果的規格。

| Fields ||
|---|---|
| `explanation` | `string` 僅供輸出。groundedness 分數的說明。 |
| `score` | `float` 僅供輸出。Groundedness 分數。 |
| `confidence` | `float` 僅供輸出。groundedness 分數的信賴度。 |

## GroundednessSpec

groundedness 指標的規格。

| Fields ||
|---|---|
| `version` | `int32` 選填。 要用於評估的版本。 |

## GroundingChunk

支持模型所作主張的一項證據。

用於顯示模型主張的引用資訊。啟用接地功能時，模型會傳回 `GroundingChunk`，其中包含資訊來源的參照。

| Fields ||
|---|---|
| Union field `chunk_type`。接地區塊的來源，可能來自 Google Search、Agent Platform Search 或 Google Maps。 `chunk_type` 只能是下列其中之一： ||
| `web` | `Web` 來自網頁的接地區塊，通常來自 Google Search。請參閱 `Web` 訊息，取得詳細資訊。 |
| `retrieved_context` | `RetrievedContext` 由擷取工具（例如 Agent Platform Search）從資料來源擷取的接地片段。詳情請參閱 `RetrievedContext` 訊息 |
| `maps` | `Maps` 來自 Google Maps 的接地片段。詳情請參閱 `Maps` 訊息。 |

## Maps

`Maps` 片段是來自 Google Maps 的一項證據，包含地點或路線資訊。用於提供使用者豐富的在地資訊。

| Fields ||
|---|---|
| `place_answer_sources` | `PlaceAnswerSources` 用於產生地點答案的來源，包括用於產生答案的評論片段與相片，以及用於檢舉內容的 URI。 |
| `uri` | `string` 該地點的 URI。 |
| `title` | `string` 該地點的標題。 |
| `text` | `string` 地點答案的文字。 |
| `place_id` | `string` 此 Place 的資源名稱，格式為 `places/{place_id}` 格式。這可用於在 Google Maps API 中查詢地點。 |

## PlaceAnswerSources

用於產生地點答案的來源，包括用於產生答案的評論片段與相片，以及用於檢舉內容的 URI。

| Fields ||
|---|---|
| `review_snippets[]` | `ReviewSnippet` 用於產生答案的評論片段。 |

## ReviewSnippet

用於產生答案的評論片段。

| Fields ||
|---|---|
| `review_id` | `string` 所引用評論的 ID。 |
| `google_maps_uri` | `string` 用於在 Google Maps 上顯示該評論的連結。 |
| `title` | `string` 該評論的標題。 |

## RetrievedContext

從資料來源擷取、用於為模型回應接地的上下文。當擷取工具從使用者提供的語料庫或公開資料集擷取資訊時使用。

| Fields ||
|---|---|
| Union field `context_details`。提供有關所擷取上下文的工具特定詳細資料。 這可讓不同類型的擷取工具傳回各自特有的中繼資料。 `context_details` 只能是下列其中之一： ||
| `rag_chunk` | `RagChunk` Retrieval-Augmented Generation (RAG) 檢索結果的額外上下文。僅在使用 RAG 檢索工具時填入。 |
| `uri` | `string` 擷取之資料來源的 URI。 |
| `title` | `string` 擷取之資料來源的標題。 |
| `text` | `string` 擷取之資料來源的內容。 |
| `document_name` | `string` 僅供輸出。所參照 Agent Platform Search 文件的完整資源名稱。這用於識別所擷取的特定文件。格式為 `projects/{project}/locations/{location}/collections/{collection}/dataStores/{data_store}/branches/{branch}/documents/{document}`. |

## Web

`Web` 片段是來自網頁的一項證據，包含網頁的 URI、頁面標題與網域。用於提供使用者連至資訊來源的連結。

| Fields ||
|---|---|
| `uri` | `string` 包含證據的網頁 URI。 |
| `title` | `string` 包含證據的網頁標題。 |
| `domain` | `string` 包含證據的網頁網域。可用於篩除低品質來源。 |

## GroundingMetadata

關於支持回應內容之來源的資訊。

啟用接地功能時，模型會針對回應中的主張傳回引用資訊。此物件包含擷取到的來源。

| Fields ||
|---|---|
| `web_search_queries[]` | `string` 選填。 用於產生內容的網頁搜尋查詢。 只有在接地來源為 Google Search 時，才會填入此欄位。 |
| `image_search_queries[]` | `string` 選填。用來產生內容的圖片搜尋查詢。僅當接地來源是 Google Search 且已啟用 Image Search search_type 時，才會填入此欄位。 |
| `retrieval_queries[]` | `string` 選填。 由擷取工具執行的查詢。只有在接地來源為擷取工具（例如 Agent Platform Search）時，才會填入此欄位。 |
| `grounding_chunks[]` | `GroundingChunk` 從接地來源擷取的支持參照清單。當接地來源為 Google Search、Agent Platform Search 或 Google Maps 時，會填入此欄位。 |
| `grounding_supports[]` | `GroundingSupport` 選填。 將產生的內容連結至接地片段的接地支持資訊清單。當接地來源為 Google Search 或 Agent Platform Search 時，會填入此欄位。 |
| `source_flagging_uris[]` | `SourceFlaggingUri` 選填。 僅供輸出。 可用於檢舉地點或評論不當內容的 URI 清單。 只有在接地來源為 Google Maps 時，才會填入此欄位。 |
| `search_entry_point` | `SearchEntryPoint` 選填。 可用於顯示搜尋結果的網頁搜尋進入點。 只有在接地來源為 Google Search 時，才會填入此欄位。 |
| `retrieval_metadata` | `RetrievalMetadata` 選填。僅供輸出。與檢索接地來源相關的中繼資料。 |
| `google_maps_widget_context_token (deprecated)` | `string` > [!WARNING] > 此項目已淘汰！ 選填。 僅供輸出。 已淘汰：Grounding with Google Maps 中的 Google Maps 情境小工具行為即將淘汰；此欄位計畫移除，移除後將不再填入。 可用於搭配情境資料轉譯 Google Maps 小工具的 token。 只有在接地來源為 Google Maps 時，才會填入此欄位。 |

## SourceFlaggingUri

可用於檢舉地點或評論不當內容的 URI。只有在接地來源為 Google Maps 時，才會填入此欄位。

| Fields ||
|---|---|
| `source_id` | `string` 地點或評論的 ID。 |
| `flag_content_uri` | `string` 可用於檢舉該內容的 URI。 |

## GroundingSupport

模型回應中某個區段或部分的相關支持參照集合。

| Fields ||
|---|---|
| `grounding_chunk_indices[]` | `int32` 指向……的索引清單 `grounding_chunks` 的欄位 `GroundingMetadata` 訊息。這些索引指定哪些接地區塊支援內容片段中提出的主張。例如，若此欄位具有下列值 `[1, 3]`，表示 `grounding_chunks[1]` 與 `grounding_chunks[3]` 是內容區段中該主張的來源。 |
| `confidence_scores[]` | `float` 支援參照的信心分數。此清單與……平行 `grounding_chunk_indices` list。分數是介於 0.0 與 1.0 之間的值；分數越高，表示參考資料支持該主張的信心越高。對於 Gemini 2.0 及更早版本，此清單的大小與 `grounding_chunk_indices`。對於 Gemini 2.5 及更新版本，此清單為空，且應忽略。 |
| `rendered_parts[]` | `int32` 的索引 `rendered_parts` 的欄位 `GroundingMetadata` 訊息。這些索引指定哪些轉譯部分與此支援訊息相關聯。 |
| `segment` | `Segment` 此支持訊息適用的內容區段。 |

## HarmCategory

可在使用者輸入與模型回應中偵測到的有害類別。

| Enums ||
|---|---|
| `HARM_CATEGORY_UNSPECIFIED` | 預設值。此值未使用。 |
| `HARM_CATEGORY_HATE_SPEECH` | 基於特定屬性，宣揚暴力或煽動對個人或群體仇恨的內容。 |
| `HARM_CATEGORY_DANGEROUS_CONTENT` | 宣揚、助長或促成危險活動的內容。 |
| `HARM_CATEGORY_HARASSMENT` | 辱罵、威脅，或意圖霸凌、折磨或嘲笑的內容。 |
| `HARM_CATEGORY_SEXUALLY_EXPLICIT` | 含有露骨性內容。 |
| `HARM_CATEGORY_CIVIC_INTEGRITY` | 已淘汰：選舉篩選器已不再支援。此有害類別為公民誠信。 > [!WARNING] > 此項目已淘汰！ |
| `HARM_CATEGORY_IMAGE_HATE` | 含有仇恨言論的圖片。 |
| `HARM_CATEGORY_IMAGE_DANGEROUS_CONTENT` | 含有危險內容的圖片。 |
| `HARM_CATEGORY_IMAGE_HARASSMENT` | 含有騷擾內容的圖片。 |
| `HARM_CATEGORY_IMAGE_SEXUALLY_EXPLICIT` | 含有露骨性內容的圖片。 |
| `HARM_CATEGORY_JAILBREAK` | 設計用來規避安全篩選器的提示詞。 |

## HistoryConfig

對話歷史記錄的設定。

| Fields ||
|---|---|
| `initial_history_in_client_content` | `bool` |

## HyperparameterTuningJob

代表超參數調校作業。超參數調校作業具有 Study 規格，以及多個具有相同 CustomJob 規格的 CustomJob。

| Fields ||
|---|---|
| `name` | `string` 僅供輸出。超參數調校作業的資源名稱。 |
| `display_name` | `string` 必填。超參數調校作業的顯示名稱。名稱長度最多可達 128 個字元，可由任何 UTF-8 字元組成。 |
| `study_spec` | `StudySpec` 必填。超參數調校作業的 Study 設定。 |
| `max_trial_count` | `int32` 必填。所需的 Trial 總數。 |
| `parallel_trial_count` | `int32` 必填。所需的平行執行 Trial 數量。 |
| `max_failed_trial_count` | `int32` 在超參數調校作業失敗之前，需要看到的失敗 Trial 數量。 若設為 0，Agent Platform 會決定在整個作業失敗之前，必須有多少個 Trial 失敗。 |
| `trial_job_spec` | `CustomJobSpec` 必填。Trial 作業的規格。相同的規格適用於所有 Trial 中建立的 CustomJob。 |
| `trials[]` | `Trial` 僅供輸出。超參數調校作業的 Trial。 |
| `state` | `JobState` 僅供輸出。作業的詳細狀態。 |
| `create_time` | `Timestamp` 僅供輸出。 HyperparameterTuningJob 的建立時間。 |
| `start_time` | `Timestamp` 僅供輸出。 HyperparameterTuningJob 首次進入 `JOB_STATE_RUNNING` 狀態的時間。 |
| `end_time` | `Timestamp` 僅供輸出。 HyperparameterTuningJob 進入下列任一狀態的時間：`JOB_STATE_SUCCEEDED`、`JOB_STATE_FAILED`、`JOB_STATE_CANCELLED`。 |
| `update_time` | `Timestamp` 僅供輸出。 HyperparameterTuningJob 最近一次更新的時間。 |
| `error` | `Status` 僅供輸出。只有在作業狀態為 `JOB_STATE_FAILED` 或 `JOB_STATE_CANCELLED` 時才會填入。 |
| `labels` | `map<string, string>` 用於整理超參數調校作業的使用者定義中繼資料標籤。 標籤鍵與值不得超過 64 個字元（Unicode 碼點），且只能包含小寫字母、數字、底線與連字號。 允許使用國際字元。 如需更多資訊與標籤範例，請參閱 <https://goo.gl/xmQnxf>。 |
| `encryption_spec` | `EncryptionSpec` 超參數調校作業的客戶自管加密金鑰選項。如果已設定此項目，則超參數調校作業建立的所有資源都會使用提供的加密金鑰進行加密。 |
| `satisfies_pzs` | `bool` 僅供輸出。保留供日後使用。 |
| `satisfies_pzi` | `bool` 僅供輸出。保留供日後使用。 |

## IdMatcher

依特徵 ID 比對 EntityType 之特徵的比對器。

| Fields ||
|---|---|
| `ids[]` | `string` 必填。 下列項目可做為 `ids`：- 僅包含 `*` 的單一元素清單，會選取目標 EntityType 中的所有 Feature，或 - 僅包含 Feature ID 的清單，只會選取目標 EntityType 中具有這些 ID 的 Feature。 |

## ImageConfig

圖片產生的設定。

此訊息可讓您控制圖片產生的各個方面，例如輸出格式、長寬比，以及模型是否可產生人物圖片。

| Fields ||
|---|---|
| `prominent_people` | `ProminentPeople` 選填。控制是否允許產生知名人物（名人）。若與 personGeneration 併用，personGeneration 列舉優先。例如，若設定 ALLOW_NONE，所有人物產生都會遭到封鎖。若未指定此欄位，預設行為是允許知名人物。 |
| `image_output_options` | `ImageOutputOptions` 選填。產生圖片的圖片輸出格式。 |
| `aspect_ratio` | `string` 選填。產生圖片的期望長寬比。支援下列長寬比："1:1" "2:3"、"3:2" "3:4"、"4:3" "4:5"、"5:4" "9:16"、"16:9" "21:9" |
| `person_generation` | `PersonGeneration` 選填。控制模型是否可以產生人物。 |
| `image_size` | `string` 選填。指定產生圖片的大小。支援的值為 `1K`、`2K`、`4K`。如果未指定，模型會使用預設值 `1K`。 |

## ImageOutputOptions

產生圖片的圖片輸出格式。

| Fields ||
|---|---|
| `mime_type` | `string` 選填。輸出應儲存為的圖片格式。 |
| `compression_quality` | `int32` 選填。輸出圖片的壓縮品質。 |

## PersonGeneration

用於控制圖片中人物生成的列舉。

| Enums ||
|---|---|
| `PERSON_GENERATION_UNSPECIFIED` | 預設行為未指定。模型會自行決定是否生成人物圖片。 |
| `ALLOW_ALL` | 允許模型生成人物圖片，包括成人與兒童。 |
| `ALLOW_ADULT` | 允許模型生成成人圖片，但不生成兒童圖片。 |
| `ALLOW_NONE` | 禁止模型生成人物圖片。 |

## ProminentPeople

用於控制模型是否可以產生知名人士（名人）圖片的列舉。

| Enums ||
|---|---|
| `PROMINENT_PEOPLE_UNSPECIFIED` | 未指定的值。模型將採用預設行為，也就是允許產生知名人士的圖片。 |
| `ALLOW_PROMINENT_PEOPLE` | 允許模型產生知名人士的圖片。 |
| `BLOCK_PROMINENT_PEOPLE` | 防止模型產生知名人士的圖片。 |

## ImageResponseFormat

圖片專屬輸出格式的設定。

| Fields ||
|---|---|
| `delivery` | `DeliveryMode` 選填。產生內容的傳遞模式。 |
| `mime_type` | `MimeType` 選填。圖片輸出的 MIME 類型。 |
| `aspect_ratio` | `AspectRatio` 選填。圖片輸出的長寬比。 |
| `image_size` | `ImageSize` 選填。圖片輸出的大小。 |

## AspectRatio

支援的圖片輸出長寬比。

| Enums ||
|---|---|
| `ASPECT_RATIO_UNSPECIFIED` | 預設值。此值未使用。 |
| `ASPECT_RATIO_ONE_BY_ONE` | 1:1 長寬比。 |
| `ASPECT_RATIO_TWO_BY_THREE` | 2:3 長寬比。 |
| `ASPECT_RATIO_THREE_BY_TWO` | 3:2 長寬比。 |
| `ASPECT_RATIO_THREE_BY_FOUR` | 3:4 長寬比。 |
| `ASPECT_RATIO_FOUR_BY_THREE` | 4:3 長寬比。 |
| `ASPECT_RATIO_FOUR_BY_FIVE` | 4:5 長寬比。 |
| `ASPECT_RATIO_FIVE_BY_FOUR` | 5:4 長寬比。 |
| `ASPECT_RATIO_NINE_BY_SIXTEEN` | 9:16 長寬比。 |
| `ASPECT_RATIO_SIXTEEN_BY_NINE` | 16:9 長寬比。 |
| `ASPECT_RATIO_TWENTY_ONE_BY_NINE` | 21:9 長寬比。 |
| `ASPECT_RATIO_ONE_BY_EIGHT` | 1:8 長寬比。 |
| `ASPECT_RATIO_EIGHT_BY_ONE` | 8:1 長寬比。 |
| `ASPECT_RATIO_ONE_BY_FOUR` | 1:4 長寬比。 |
| `ASPECT_RATIO_FOUR_BY_ONE` | 4:1 長寬比。 |

## ImageSize

支援的圖片輸出大小。

| Enums ||
|---|---|
| `IMAGE_SIZE_UNSPECIFIED` | 預設值。此值未使用。 |
| `IMAGE_SIZE_FIVE_TWELVE` | 512px 影像尺寸。 |
| `IMAGE_SIZE_ONE_K` | 1K 影像尺寸。 |
| `IMAGE_SIZE_TWO_K` | 2K 影像尺寸。 |
| `IMAGE_SIZE_FOUR_K` | 4K 影像尺寸。 |

## MimeType

支援的圖片輸出 MIME 類型。

| Enums ||
|---|---|
| `MIME_TYPE_UNSPECIFIED` | 預設值。此值未使用。 |
| `IMAGE_JPEG` | JPEG 圖片格式。 |

## ImportDataConfig

說明我們將資料匯入資料集的來源位置，以及將套用到 DataItems 與 Annotations 的標籤。

| Fields ||
|---|---|
| `data_item_labels` | `map<string, string>` 將套用到新匯入 DataItem 的標籤。 若 Dataset 中已存在與要匯入的 DataItem 完全相同的 DataItem，這些標籤會附加到現有 DataItem 的標籤上；若先前已匯入具有相同鍵的標籤，舊標籤值將遭到覆寫。 若同一次匯入資料作業中有兩個 DataItem 完全相同，其標籤會合併；若此時發生鍵衝突，將隨機選取其中一個值。 若兩個 DataItem 的內容位元組完全相同（例如影像位元組或 pdf 位元組），即視為相同。 這些標籤會被 `import_schema_uri` 所參照之索引檔案（例如 jsonl 檔案）內指定的 Annotation 標籤覆寫。 |
| `annotation_labels` | `map<string, string>` 將套用到新匯入 Annotation 的標籤。 若兩個 Annotation 完全相同，將對其中一個進行去重。 若兩個 Annotation 的 `payload`、`payload_schema_uri` 以及所有 `labels` 都相同，即視為相同。 這些標籤會被 `import_schema_uri` 所參照之索引檔案（例如 jsonl 檔案）內指定的 Annotation 標籤覆寫。 |
| `import_schema_uri` | `string` 必填。指向存放於 Google Cloud Storage、描述匯入格式的 YAML 檔案。驗證將依據此結構描述進行。結構描述定義為 [OpenAPI 3.0.2 Schema Object](https://github.com/OAI/OpenAPI-Specification/blob/main/versions/3.0.2.md#schemaObject)。 |
| Union field `source`。輸入的來源。 `source` 只能是下列其中之一： ||
| `gcs_source` | `GcsSource` 輸入內容的 Google Cloud Storage 位置。 |

## ImportDataOperationMetadata

`DatasetService.ImportData` 的執行階段作業資訊。

| Fields ||
|---|---|
| `generic_metadata` | `GenericOperationMetadata` 作業中繼資料的共通部分。 |

## ImportDataRequest

`DatasetService.ImportData` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。資料集資源的名稱。格式：`projects/{project}/locations/{location}/datasets/{dataset}` |
| `import_configs[]` | `ImportDataConfig` 必填。所需的輸入位置。所有輸入位置的內容將會以一批次匯入。 |

## ImportDataResponse

此類型沒有欄位。
`DatasetService.ImportData` 的回應訊息。

## ImportFeatureValuesOperationMetadata

執行匯入特徵值之作業的詳細資料。

| Fields ||
|---|---|
| `generic_metadata` | `GenericOperationMetadata` Featurestore 匯入特徵值的作業中繼資料。 |
| `imported_entity_count` | `int64` 此作業已匯入的實體數量。 |
| `imported_feature_value_count` | `int64` 此作業已匯入的特徵值數量。 |
| `source_uris[]` | `string` 匯入特徵值的來源 URI。 |
| `invalid_row_count` | `int64` 輸入來源中未匯入的資料列數，原因可能是以下任一情況：\* 沒有任何 featureValues。\* entityId 為 null。\* 時間戳記為 null。\* 無法剖析（適用於 CSV 來源）。 |
| `timestamp_outside_retention_rows_count` | `int64` 因時間戳記超出保留範圍而未擷取的資料列數。 |
| `blocking_operation_ids[]` | `int64` 在單一 EntityType 下執行且正在阻擋此作業的 ImportFeatureValues 作業清單。 |

## ImportFeatureValuesRequest

`FeaturestoreService.ImportFeatureValues` 的請求訊息。

| Fields ||
|---|---|
| `entity_type` | `string` 必填。要匯入值的特徵所屬 EntityType 群組的資源名稱。格式：`projects/{project}/locations/{location}/featurestores/{featurestore}/entityTypes/{entityType}` |
| `entity_id_field` | `string` 存放實體 ID 的來源資料欄。如果未提供，則從名為 entity_id 的資料欄擷取實體 ID。 |
| `feature_specs[]` | `FeatureSpec` 必填。 定義要從實體匯入哪些特徵值的規格。 若未提供 feature_specs，請求會失敗；且不允許為單一 Feature 提供多個 feature_specs。 |
| `disable_online_serving` | `bool` 若已設定，將不會匯入資料供線上服務使用。 這通常用於回填，此時特徵產生時間戳記不在線上服務所需的時間戳記範圍內。 |
| `worker_count` | `int32` 指定用於將資料寫入 Featurestore 的工作器數量。請考量為達到所需的匯入輸送量且不干擾線上服務而需要的線上服務容量。值必須為正數，且小於或等於 100。若未設定，預設使用 1 個工作器。數量較少可確保對線上服務效能的影響降至最低。 |
| `disable_ingestion_analysis` | `bool` 若為 true，API 不會啟動擷取分析管線。 |
| Union field `source`。來源資料的詳細資訊，包括儲存空間的位置和格式。 `source` 只能是下列其中之一： ||
| `avro_source` | `AvroSource` |
| `bigquery_source` | `BigQuerySource` |
| `csv_source` | `CsvSource` |
| Union field `feature_time_source`。每個實體所有特徵值的特徵時間戳記來源。 時間戳記必須對齊至毫秒。 `feature_time_source` 只能是下列其中之一： ||
| `feature_time_field` | `string` 保存每個實體中所有特徵值之特徵時間戳記的來源資料行。 |
| `feature_time` | `Timestamp` 要匯入之所有實體的單一特徵時間戳記。 時間戳記的精確度不得高於毫秒。 |

## FeatureSpec

定義要匯入的特徵值。

| Fields ||
|---|---|
| `id` | `string` 必填。 要匯入其值的 Feature 的 ID。 此 Feature 必須存在於目標 EntityType 中，否則請求會失敗。 |
| `source_field` | `string` 取得特徵值的來源資料行。 若未設定，則使用與 Feature ID 同名的資料行。 |

## ImportFeatureValuesResponse

`FeaturestoreService.ImportFeatureValues` 的回應訊息。

| Fields ||
|---|---|
| `imported_entity_count` | `int64` 此作業已匯入的實體數量。 |
| `imported_feature_value_count` | `int64` 此作業已匯入的特徵值數量。 |
| `invalid_row_count` | `int64` 輸入來源中未匯入的資料列數，原因可能是以下任一情況：\* 沒有任何 featureValues。\* entityId 為 null。\* 時間戳記為 null。\* 無法剖析（適用於 CSV 來源）。 |
| `timestamp_outside_retention_rows_count` | `int64` 因特徵時間戳記超出保留範圍而未擷取的資料列數。 |

## ImportModelEvaluationRequest

`ModelService.ImportModelEvaluation` 的請求訊息

| Fields ||
|---|---|
| `parent` | `string` 必填。父系模型資源的名稱。格式：`projects/{project}/locations/{location}/models/{model}` |
| `model_evaluation` | `ModelEvaluation` 必填。要匯入的 ModelEvaluation 資源。 |

## ImportRagFilesConfig

匯入 RagFiles 的設定。

| Fields ||
|---|---|
| `rag_file_transformation_config` | `RagFileTransformationConfig` 指定 RagFiles 的轉換設定。 |
| `rag_file_parsing_config` | `RagFileParsingConfig` 選填。指定 RagFiles 的剖析設定。若未設定此欄位，RAG 將使用預設剖析器。 |
| `max_embedding_requests_per_min` | `int32` 選填。此工作每分鐘可對語料庫上指定的 embedding 模型發出的查詢次數上限。此值僅適用於此工作，不與其他匯入工作共用。請參閱專案的「配額」頁面，在此設定適當的值。若未指定，將使用預設值 1,000 QPM。 |
| `rebuild_ann_index` | `bool` 重建 ANN 索引，以針對匯入的資料最佳化召回率。 僅適用於在 RagManagedDb 上執行且 `retrieval_strategy` 設為 `ANN` 的 RagCorpora。 重建將使用 RagCorpus 上現有的 ANN 設定來執行。 如要變更 ANN 設定，請使用 UpdateRagCorpus API。 預設為 false，亦即不會重建索引。 |
| Union field `import_source`。匯入的來源。 `import_source` 只能是下列其中之一： ||
| `gcs_source` | `GcsSource` Google Cloud Storage 位置。 支援匯入個別檔案以及整個 Google Cloud Storage 目錄。 範例格式：- `gs://bucket_name/my_directory/object_name/my_file.txt` - `gs://bucket_name/my_directory` |
| `google_drive_source` | `GoogleDriveSource` Google Drive 位置。 支援匯入個別檔案以及 Google Drive 資料夾。 |
| `slack_source` | `SlackSource` Slack 頻道及其對應的存取 token。 |
| `jira_source` | `JiraSource` Jira 查詢及其對應的驗證。 |
| `share_point_sources` | `SharePointSources` SharePoint 來源。 |
| Union field `partial_failure_sink`。選填。 如果提供，所有部分失敗都會寫入接收端。 已淘汰。 建議優先使用 `import_result_sink`。 `partial_failure_sink` 只能是下列其中之一： ||
| `partial_failure_gcs_sink (deprecated)` | `GcsDestination` > [!WARNING] > 此項目已淘汰！ 寫入部分失敗項目的 Cloud Storage 路徑。 已淘汰。 建議改用 `import_result_gcs_sink`。 |
| `partial_failure_bigquery_sink (deprecated)` | `BigQueryDestination` > [!WARNING] > 此項目已淘汰！ 要用來寫入部分失敗的 BigQuery 目的地。應為 bigquery 資料表資源名稱（例如 "bq://projectId.bqDatasetId.bqTableId"）。資料集必須存在。若資料表不存在，將會以預期的結構描述建立。若資料表已存在，將會驗證結構描述，並將資料加入此現有資料表。已淘汰。請改用 `import_result_bq_sink`。 |
| Union field `import_result_sink`。選填。 如果提供，所有成功匯入的檔案與所有部分失敗都會寫入接收端。 `import_result_sink` 只能是下列其中之一： ||
| `import_result_gcs_sink` | `GcsDestination` 寫入匯入結果的 Cloud Storage 路徑。 |
| `import_result_bigquery_sink` | `BigQueryDestination` 要用來寫入匯入結果的 BigQuery 目的地。應為 bigquery 資料表資源名稱（例如 "bq://projectId.bqDatasetId.bqTableId"）。資料集必須存在。若資料表不存在，將會以預期的結構描述建立。若資料表已存在，將會驗證結構描述，並將資料加入此現有資料表。 |

## ImportRagFilesOperationMetadata

`VertexRagDataService.ImportRagFiles` 的執行階段作業資訊。

| Fields ||
|---|---|
| `generic_metadata` | `GenericOperationMetadata` 作業的一般資訊。 |
| `rag_corpus_id` | `int64` 執行此作業所在之 RagCorpus 的資源 ID。 |
| `import_rag_files_config` | `ImportRagFilesConfig` 僅供輸出。 在 ImportRagFilesRequest 中傳入的設定。 |
| `progress_percentage` | `int32` 作業的進度百分比。 值範圍為 \[0, 100\]。 此百分比的計算方式如下：progress_percentage = 100 \* (successes + failures + skips) / total |

## ImportRagFilesRequest

`VertexRagDataService.ImportRagFiles` 的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。要匯入檔案的 RagCorpus 資源名稱。格式：`projects/{project}/locations/{location}/ragCorpora/{rag_corpus}` |
| `import_rag_files_config` | `ImportRagFilesConfig` 必填。要同步並匯入 RagCorpus 的 RagFiles 設定。`VertexRagDataService.ImportRagFiles`。 |

## ImportRagFilesResponse

`VertexRagDataService.ImportRagFiles` 的回應訊息。

| Fields ||
|---|---|
| `imported_rag_files_count` | `int64` 已匯入 RagCorpus 的 RagFile 數量。 |
| `failed_rag_files_count` | `int64` 匯入 RagCorpus 時失敗的 RagFile 數量。 |
| `skipped_rag_files_count` | `int64` 匯入 RagCorpus 時略過的 RagFile 數量。 |
| Union field `partial_failure_sink`。寫入部分失敗的位置。 `partial_failure_sink` 只能是下列其中之一： ||
| `partial_failures_gcs_path` | `string` 寫入部分失敗項目的 Google Cloud Storage 路徑。 |
| `partial_failures_bigquery_table` | `string` 寫入部分失敗項目的 BigQuery 資料表。 |

## 索引

一種資料庫項目的集合表示法，其組織方式可讓近似最近鄰（亦稱 ANN）演算法進行搜尋。

| Fields ||
|---|---|
| `name` | `string` 僅供輸出。Index 的資源名稱。 |
| `display_name` | `string` 必填。Index 的顯示名稱。名稱最多可為 128 個字元，可由任何 UTF-8 字元組成。 |
| `description` | `string` Index 的說明。 |
| `metadata_schema_uri` | `string` 不可變更。指向儲存在 Google Cloud Storage 上的 YAML 檔案，該檔案描述這個 Index 的其他資訊，且是該 Index 特有的。若 Index 沒有任何其他資訊，則不會設定。結構定義為 OpenAPI 3.0.2 [Schema Object](https://github.com/OAI/OpenAPI-Specification/blob/main/versions/3.0.2.md#schemaObject)。注意：輸出時提供的 URI 將不可變更，且可能與輸入時提供的不同，包括 URI 配置。輸出 URI 會指向使用者僅有讀取存取權的位置。 |
| `metadata` | `Value` Index 的額外資訊；中繼資料的結構定義可於 `metadata_schema` 中找到。 |
| `deployed_indexes[]` | `DeployedIndexRef` 僅供輸出。指向由此 Index 建立的 DeployedIndexes 的指標。僅有在 Index 的所有 DeployedIndexes 都已先取消部署後，才能刪除該 Index。 |
| `etag` | `string` 用於執行一致的讀取-修改-寫入更新。如果未設定，將進行盲目「覆寫」更新。 |
| `labels` | `map<string, string>` 用於組織 Indexes 的使用者定義中繼資料標籤。 標籤鍵與值不得超過 64 個字元（Unicode 碼點），且只能包含小寫字母、數字、底線與連字號。 允許使用國際字元。 如需更多資訊與標籤範例，請參閱 <https://goo.gl/xmQnxf>。 |
| `create_time` | `Timestamp` 僅供輸出。 此 Index 的建立時間戳記。 |
| `update_time` | `Timestamp` 僅供輸出。 此 Index 最近一次更新的時間戳記。 這也包含對 Index 內容的任何更新。 請注意，對此 Index 進行操作的作業，其 `Operations.metadata.generic_metadata.update_time` 可能略晚於此時間戳記的值，但這並不表示其結果尚未反映在 Index 中。 任何在此 Index 上成功完成之作業的結果都會反映在其中。 |
| `index_stats` | `IndexStats` 僅供輸出。索引資源的統計資料。 |
| `index_update_method` | `IndexUpdateMethod` 不可變更。此 Index 要使用的更新方法。若未設定，預設會使用 BATCH_UPDATE。 |
| `encryption_spec` | `EncryptionSpec` 不可變更。Index 的客戶自管加密金鑰規格。若設定此項目，此 Index 及其所有子資源都將由此金鑰保護。 |
| `satisfies_pzs` | `bool` 僅供輸出。保留供日後使用。 |
| `satisfies_pzi` | `bool` 僅供輸出。保留供日後使用。 |

## IndexUpdateMethod

Index 的更新方法。

| Enums ||
|---|---|
| `INDEX_UPDATE_METHOD_UNSPECIFIED` | 不應使用。 |
| `BATCH_UPDATE` | BatchUpdate：使用者可以呼叫 UpdateIndex，使用 Datapoints 在 Cloud Storage 上的檔案進行更新。 |
| `STREAM_UPDATE` | StreamUpdate：使用者可以呼叫 UpsertDatapoints/DeleteDatapoints 來更新 Index，更新內容將幾乎即時地套用到對應的 DeployedIndexes。 |

## IndexDatapoint

Index 的資料點。

| Fields ||
|---|---|
| `datapoint_id` | `string` 必填。資料點的唯一識別碼。 |
| `feature_vector[]` | `float` 必填。 用於密集索引的特徵嵌入向量。 長度為 \[NearestNeighborSearchConfig.dimensions\] 的數字陣列。 |
| `sparse_embedding` | `SparseEmbedding` 選填。 稀疏索引的特徵嵌入向量。 |
| `restricts[]` | `Restriction` 選填。資料點的 Restrict 清單，用於執行「受限搜尋」，以布林規則篩選資料庫中符合比對資格的子集。此處使用類別 token。請參閱：<https://cloud.google.com/vertex-ai/docs/matching-engine/filtering> |
| `numeric_restricts[]` | `NumericRestriction` 選填。資料點的 Restrict 清單，用於執行「受限搜尋」，以布林規則篩選資料庫中符合比對資格的子集。此處使用數值比較。 |
| `crowding_tag` | `CrowdingTag` 選填。資料點的 CrowdingTag，查詢時可設定每個群聚要傳回的鄰近資料點數量。 |
| `embedding_metadata` | `Struct` 選填。資料點額外中繼資料的鍵值對應。 |

## CrowdingTag

Crowding tag 是最近鄰搜尋所產生之鄰居清單的一項限制，要求所傳回的 k 個鄰居中，具有相同 crowding_attribute 值的鄰居不得超過某個值 k'。

| Fields ||
|---|---|
| `crowding_attribute` | `string` 用於擁擠程度控制的屬性值。 每個擁擠程度屬性值要傳回的鄰近項目數量上限 (per_crowding_attribute_num_neighbors) 是依查詢設定的。 若 per_crowding_attribute_num_neighbors 大於指定查詢要傳回的鄰近項目總數，則會忽略此欄位。 |

## NumericRestriction

此欄位可讓限制以數值比較而非類別 token 為依據。

| Fields ||
|---|---|
| `namespace` | `string` 此限制的命名空間。例如：cost。 |
| `op` | `Operator` 查詢時必須指定，資料點則不得指定。 |
| Union field `Value`。對於具有指定命名空間名稱的所有資料點，Value 的類型必須一致。 這會在執行階段驗證。 `Value` 只能是下列其中之一： ||
| `value_int` | `int64` 代表 64 位元整數。 |
| `value_float` | `float` 代表 32 位元浮點數。 |
| `value_double` | `double` 代表 64 位元浮點數。 |

## Operator

要使用的比較運算子。僅應為查詢指定；為資料點指定此運算子是錯誤的。

相對於查詢的 Value 欄位，Operator 為 true 的資料點將列入允許清單。

| Enums ||
|---|---|
| `OPERATOR_UNSPECIFIED` | 列舉的預設值。 |
| `LESS` | 僅當資料點的值 \< 查詢值時，資料點才符合資格。 |
| `LESS_EQUAL` | 僅當資料點的值 \<= 查詢值時，資料點才符合資格。 |
| `EQUAL` | 僅當資料點的值 == 查詢值時，資料點才符合資格。 |
| `GREATER_EQUAL` | 僅當資料點的值 \>= 查詢值時，資料點才符合資格。 |
| `GREATER` | 僅當資料點的值 \> 查詢值時，資料點才符合資格。 |
| `NOT_EQUAL` | 僅當資料點的值 != 查詢值時，資料點才符合資格。 |

## Restriction

資料點的 Restriction，描述其來自數個屬性類別（命名空間）的屬性（token）。

| Fields ||
|---|---|
| `namespace` | `string` 此限制的命名空間。例如：color。 |
| `allow_list[]` | `string` 此命名空間中允許的屬性。例如：'red' |
| `deny_list[]` | `string` 此命名空間中拒絕的屬性。例如：'blue' |

## SparseEmbedding

稀疏索引的特徵嵌入向量。 其值位於指定維度中的數字陣列。

| Fields ||
|---|---|
| `values[]` | `float` 必填。稀疏向量的嵌入值清單。 |
| `dimensions[]` | `int64` 必填。稀疏向量嵌入值的索引清單。 |

## IndexEndpoint

索引會部署到其中。一個 IndexEndpoint 可以有多個 DeployedIndexes。

| Fields ||
|---|---|
| `name` | `string` 僅供輸出。IndexEndpoint 的資源名稱。 |
| `display_name` | `string` 必填。IndexEndpoint 的顯示名稱。名稱最多可為 128 個字元，可由任何 UTF-8 字元組成。 |
| `description` | `string` IndexEndpoint 的說明。 |
| `deployed_indexes[]` | `DeployedIndex` 僅供輸出。部署在此端點中的索引。 |
| `etag` | `string` 用於執行一致的讀取-修改-寫入更新。如果未設定，將進行盲目「覆寫」更新。 |
| `labels` | `map<string, string>` 用於組織 IndexEndpoints 的使用者定義中繼資料標籤。 標籤鍵與值不得超過 64 個字元（Unicode 碼點），且只能包含小寫字母、數字、底線與連字號。 允許使用國際字元。 如需更多資訊與標籤範例，請參閱 <https://goo.gl/xmQnxf>。 |
| `create_time` | `Timestamp` 僅供輸出。 此 IndexEndpoint 的建立時間戳記。 |
| `update_time` | `Timestamp` 僅供輸出。 此 IndexEndpoint 最近一次更新的時間戳記。 當端點的 DeployedIndex 更新時（例如因其部署來源的原始 Index 更新），此時間戳記不會更新。 |
| `network` | `string` 選填。 IndexEndpoint 應與之建立對等連線的 Google Compute Engine [網路](https://cloud.google.com/compute/docs/networks-and-firewalls#networks)完整名稱。 網路必須已設定私人服務存取。 若未指定，端點不會與任何網路建立對等連線。`network` 與 `private_service_connect_config` 互斥。 [格式](https://cloud.google.com/compute/docs/reference/rest/v1/networks/insert)：`projects/{project}/global/networks/{network}`。 其中 {project} 是專案編號（例如 '12345'），{network} 是網路名稱。 |
| `enable_private_service_connect (deprecated)` | `bool` > [!WARNING] > 此項目已淘汰！ 選填。 已淘汰：若為 true，則透過 Private Service Connect 公開 IndexEndpoint。 只能設定 `network` 或 `enable_private_service_connect` 其中一個欄位。 |
| `private_service_connect_config` | `PrivateServiceConnectConfig` 選填。私人服務連線的設定。`network` 和 `private_service_connect_config` 互斥。 |
| `public_endpoint_enabled` | `bool` 選填。如果為 true，已部署的索引可透過公開端點存取。 |
| `public_endpoint_domain_name` | `string` 僅供輸出。 若 `public_endpoint_enabled` 為 true，此欄位會填入要用於此索引端點的網域名稱。 |
| `encryption_spec` | `EncryptionSpec` 不可變更。IndexEndpoint 的客戶自管加密金鑰規格。若設定此項目，此 IndexEndpoint 及其所有子資源都將由此金鑰保護。 |
| `satisfies_pzs` | `bool` 僅供輸出。保留供日後使用。 |
| `satisfies_pzi` | `bool` 僅供輸出。保留供日後使用。 |

## IndexPrivateEndpoints

IndexPrivateEndpoints proto 用於提供路徑，讓使用者透過私人端點（例如 private service access、private service connect）傳送請求。 若要透過 private service access 傳送請求，請使用 match_grpc_address。 若要透過 Private Service Connect 傳送請求，請使用 service_attachment。

| Fields ||
|---|---|
| `match_grpc_address` | `string` 僅供輸出。用於傳送 match gRPC 請求的 IP 位址。 |
| `service_attachment` | `string` 僅供輸出。服務附件資源的名稱。如果已啟用私人服務連線，系統會填入此欄位。 |
| `psc_automated_endpoints[]` | `PscAutomatedEndpoints` 僅供輸出。若已設定 PscAutomatedConfig 且已啟用私人服務連線，系統會填入 PscAutomatedEndpoints。 |

## IndexStats

Index 的統計資料。

| Fields ||
|---|---|
| `vectors_count` | `int64` 僅供輸出。Index 中密集向量的數量。 |
| `sparse_vectors_count` | `int64` 僅供輸出。Index 中稀疏向量的數量。 |
| `shards_count` | `int32` 僅供輸出。Index 中的分片數量。 |

## InputDataConfig

指定要用於訓練 Model（並可能評估 Model）的 Agent Platform 自有輸入資料。

| Fields ||
|---|---|
| `dataset_id` | `string` 必填。 位於相同專案和位置中、其資料將用於訓練模型的 Dataset ID。 Dataset 必須使用與要訓練的 Model 相容的結構定義，且相容的內容應說明於所用 TrainingPipeline 的 `training_task_definition` 中。 對於表格式 Dataset，其所有資料都會匯出至訓練，以供挑選。 |
| `annotations_filter` | `string` 僅適用於具有 DataItems 與 Annotations 的 Dataset。 針對 Dataset 之 Annotation 的篩選條件。 只有同時符合此篩選條件，且屬於未被分割方法忽略之 DataItem 的 Annotation，才會分別用於訓練、驗證或測試角色，實際取決於其所屬 DataItem 的角色（若是自動指派，該角色由 Agent Platform 決定）。 可使用與 `ListAnnotations` 中所用語法相同的篩選條件，但請注意，此處會篩選 Dataset 中的所有 Annotation，而不僅限於單一 DataItem 內。 |
| `annotation_schema_uri` | `string` 僅適用於使用具有 DataItems 與 Annotations 的 Dataset 的自訂訓練。 指向描述註解結構定義之 YAML 檔案的 Cloud Storage URI。 結構定義是以 OpenAPI 3.0.2 [Schema Object](https://github.com/OAI/OpenAPI-Specification/blob/main/versions/3.0.2.md#schemaObject) 定義。可在此使用的結構定義檔案位於 gs://google-cloud-aiplatform/schema/dataset/annotation/，請注意，所選結構定義必須與 `dataset_id` 指定之 Dataset 的 `metadata` 一致。 只有同時符合此結構描述、且屬於未被切分方法忽略的 DataItems 的 Annotations，才會分別用於訓練、驗證或測試角色，取決於其所在 DataItem 的角色。 與 `annotations_filter` 搭配使用時，用於訓練的 Annotations 會同時依 `annotations_filter` 與 `annotation_schema_uri` 進行篩選。 |
| `saved_query_id` | `string` 僅適用於具有 SavedQueries 的 Dataset。 在由 `dataset_id` 指定之 Dataset 下，用於篩選訓練用註解的 SavedQuery（註解集）ID。 只有與此 SavedQuery 相關聯的 Annotations 會分別用於訓練。 與 `annotations_filter` 搭配使用時，用於訓練的 Annotations 會同時依 `saved_query_id` 與 `annotations_filter` 進行篩選。 `saved_query_id` 與 `annotation_schema_uri` 應只指定其中一個，因為兩者代表相同的事物：問題類型。 |
| `persist_ml_use_assignment` | `bool` 是否要將 ML 用途指派保存至資料項目系統標籤。 |
| Union field `split`。關於輸入資料應如何在訓練集、驗證集與測試集之間分割的指示。 如果未提供分割類型，預設會使用 `fraction_split`。 `split` 只能是下列其中之一： ||
| `fraction_split` | `FractionSplit` 根據定義各集合大小的比例進行分割。 |
| `filter_split` | `FilterSplit` 依據為各集合提供的篩選器進行切分。 |
| `predefined_split` | `PredefinedSplit` 僅支援表格型 Dataset。 依據預先定義的鍵進行切分。 |
| `timestamp_split` | `TimestampSplit` 僅支援表格型 Dataset。 依據輸入資料片段的時間戳記進行切分。 |
| `stratified_split` | `StratifiedSplit` 僅支援表格型 Dataset。 依據指定資料欄的分佈進行切分。 |
| Union field `destination`。僅適用於 Custom 與 Hyperparameter Tuning TrainingPipelines。 訓練資料要寫入的目的地。 支援的目的地檔案格式：\* 非表格型資料："jsonl". \* 表格型資料："csv" 與 "bigquery"。 當設定此欄位時，下列 Agent Platform 環境變數會傳遞至訓練任務的容器或 python 模組：- AIP_DATA_FORMAT：匯出的資料格式。- AIP_TRAINING_DATA_URI：分片匯出的訓練資料 URI。- AIP_VALIDATION_DATA_URI：分片匯出的驗證資料 URI。- AIP_TEST_DATA_URI：分片匯出的測試資料 URI。 `destination` 只能是下列其中之一： ||
| `gcs_destination` | `GcsDestination` 要將訓練資料寫入的 Cloud Storage 位置。 在指定的目錄中，會建立名稱為：`dataset-<dataset-id>-<annotation-type>-<timestamp-of-training-call>` 的新目錄，其中 timestamp 採用 YYYY-MM-DDThh:mm:ss.sssZ ISO-8601 格式。 所有訓練輸入資料都會寫入該目錄。 代表 Cloud Storage 資料 URI 的 Agent Platform 環境變數會以 Cloud Storage 萬用字元格式表示，以支援分片資料。例如："gs://.../training-\*.jsonl" - AIP_DATA_FORMAT = "jsonl"（非表格式資料）、"csv"（表格式資料） - AIP_TRAINING_DATA_URI = "gcs_destination/dataset---/training-\*.${AIP_DATA_FORMAT}" - AIP_VALIDATION_DATA_URI = "gcs_destination/dataset---/validation-\*.${AIP_DATA_FORMAT}" - AIP_TEST_DATA_URI = "gcs_destination/dataset---/test-\*.${AIP_DATA_FORMAT}" |
| `bigquery_destination` | `BigQueryDestination` 僅適用於使用 BigQuery 來源表格型 Dataset 的自訂訓練。 要將訓練資料寫入的 BigQuery 專案位置。 在指定的專案中，會建立名為 `dataset_<dataset-id>_<annotation-type>_<timestamp-of-training-call>` 的新資料集，其中 timestamp 採用 YYYY_MM_DDThh_mm_ss_sssZ 格式。 所有訓練輸入資料都會寫入該資料集。 在該資料集中會建立三個資料表：`training`、`validation` 和 `test`。 - AIP_DATA_FORMAT = "bigquery"。 - AIP_TRAINING_DATA_URI = "bigquery_destination.dataset___.training" - AIP_VALIDATION_DATA_URI = "bigquery_destination.dataset___.validation" - AIP_TEST_DATA_URI = "bigquery_destination.dataset___.test" |

## Int64Array

Int64 值的清單。

| Fields ||
|---|---|
| `values[]` | `int64` Int64 值的清單。 |

## IntegratedGradientsAttribution

一種歸因方法，會利用模型完全可微分的結構來計算 Aumann-Shapley 值。如需更多詳細資訊，請參閱這篇論文：<https://arxiv.org/abs/1703.01365>

| Fields ||
|---|---|
| `step_count` | `int32` 必填。近似路徑積分的步驟數。建議從 50 開始，並逐漸增加，直到 sum to diff 屬性落在期望的誤差範圍內。其值的有效範圍為 \[1, 100\]（包含兩端）。 |
| `smooth_grad_config` | `SmoothGradConfig` SmoothGrad 梯度近似的設定。啟用後，系統會透過平均輸入附近雜訊樣本的梯度來近似梯度。加入雜訊有助於改善計算出的梯度。如要進一步瞭解，請參閱這篇論文：<https://arxiv.org/pdf/1706.03825.pdf> |
| `blur_baseline_config` | `BlurBaselineConfig` 使用模糊基準線的 IG 設定。啟用後，系統會建立一條從最大程度模糊的圖片到輸入圖片的線性路徑。使用模糊基準線而非零值（黑色圖片）的動機，源自此處說明的 BlurIG 方法：<https://arxiv.org/abs/2004.03383> |

## InvokeReasoningEngineRequest

`ReasoningEngineExecutionService.InvokeReasoningEngine` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。 要使用的 ReasoningEngine 資源名稱。 格式：`projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}` 或 `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}/runtimeRevisions/{runtime_revision}` |
| `http_body` | `HttpBody` 選填。 invoke 方法的輸入。 支援 HTTP 標頭與任意資料承載。 |

## JiraSource

ImportRagFilesRequest 的 Jira 來源。

| Fields ||
|---|---|
| `jira_queries[]` | `JiraQueries` 必填。 Jira 查詢。 |

## JiraQueries

JiraQueries 包含 Jira 查詢與對應的驗證資訊。

| Fields ||
|---|---|
| `projects[]` | `string` 要完整匯入的 Jira 專案清單。 |
| `custom_queries[]` | `string` 要匯入的自訂 Jira 查詢清單。有關 JQL（Jira Query Language）的資訊，請參閱 <https://support.atlassian.com/jira-service-management-cloud/docs/use-advanced-search-with-jira-query-language-jql/> |
| `email` | `string` 必填。 Jira 電子郵件地址。 |
| `server_uri` | `string` 必填。 Jira 伺服器 URI。 |
| `api_key_config` | `ApiKeyConfig` 必填。 儲存 Jira API 金鑰的 SecretManager 密鑰版本資源名稱（例如 projects/{project}/secrets/{secret}/versions/{version}）。請參閱 [管理 Atlassian 帳戶的 API token](https://support.atlassian.com/atlassian-account/docs/manage-api-tokens-for-your-atlassian-account/)。 |

## JobState

描述工作的狀態。

| Enums ||
|---|---|
| `JOB_STATE_UNSPECIFIED` | 未指定工作狀態。 |
| `JOB_STATE_QUEUED` | 工作剛建立或已恢復，但處理尚未開始。 |
| `JOB_STATE_PENDING` | 服務正在準備執行工作。 |
| `JOB_STATE_RUNNING` | 工作進行中。 |
| `JOB_STATE_SUCCEEDED` | 工作已順利完成。 |
| `JOB_STATE_FAILED` | 工作失敗。 |
| `JOB_STATE_CANCELLING` | 工作正在取消。自此狀態起，工作只能轉為 `JOB_STATE_SUCCEEDED`、`JOB_STATE_FAILED` 或 `JOB_STATE_CANCELLED`。 |
| `JOB_STATE_CANCELLED` | 工作已取消。 |
| `JOB_STATE_PAUSED` | 工作已停止，可以恢復。 |
| `JOB_STATE_EXPIRED` | 工作已過期。 |
| `JOB_STATE_UPDATING` | 工作正在更新。只有處於 `RUNNING` 狀態的工作可以更新。更新後，工作會回到 `RUNNING` 狀態。 |
| `JOB_STATE_PARTIALLY_SUCCEEDED` | 工作部分成功，部分結果可能因錯誤而缺失。 |

## KeepAliveProbe

代表 keep-alive 探查的設定。包含部署主機應根據探查設定用來保持容器運作的指定端點相關設定。

對於 `ContainerSpec` 或 Dockerfile（`SourceCodeSpec.ImageSpec`）部署，請指定 `http_get`（並可選擇性指定 `max_seconds`，預設為 900 秒）。對於受管 `AdkApp`（`agent_framework = "google-adk"`）部署（或執行 `AdkApp` 的 `SourceCodeSpec.ImageSpec` 部署），請傳入空的 `KeepAliveProbe`（`{}`），以啟用預設的 keep-alive 探查（`max_seconds = 3600`，其他受管框架不支援預設探查）。

| Fields ||
|---|---|
| `http_get` | `HttpGet` 選填。 指定探查的 HTTP GET 設定。 |
| `max_seconds` | `int32` 選填。 指定在上一個請求完成後，透過此探查保持執行個體運作的最長持續時間（以秒為單位）。 可介於 900 至 3600 秒之間（15 分鐘至 1 小時）。 指定 `http_get` 時預設為 900 秒，使用空的 `KeepAliveProbe`（`{}`）時則預設為 3600 秒。 |

## HttpGet

指定探查的 HTTP GET 設定。

| Fields ||
|---|---|
| `path` | `string` 必填。 指定 HTTP GET 請求的路徑（例如 `"/is_busy"`）。 |
| `port` | `int32` 選填。 指定要將請求傳送至的容器通訊埠編號。 |

## LLMBasedMetricSpec

以 LLM 為基礎之指標的規格。

| Fields ||
|---|---|
| `result_parser_config` | `EvaluationParserConfig` 選填。指標結果的解析器設定。 |
| Union field `rubrics_source`。要用於評估的評分規準來源。 `rubrics_source` 只能是下列其中之一： ||
| `rubric_group_key` | `string` 使用與輸入相關聯的一組預先定義評分規準。 指涉 EvaluationInstance 的 rubric_groups 對應表中的鍵。 |
| `predefined_rubric_generation_spec` | `PredefinedMetricSpec` 使用預先定義的規格動態產生評分規則。 |
| `metric_prompt_template` | `string` 必填。 傳送給評審模型的提示詞範本。 |
| `system_instruction` | `string` 選填。 評審模型的系統指令。 |
| `judge_autorater_config` | `AutoraterConfig` 選填。 評審 LLM（Autorater）的選填設定。 |
| `additional_config` | `Struct` 選填。 指標的選填額外設定。 |

## LargeModelReference

包含大型模型的相關資訊。

| Fields ||
|---|---|
| `name` | `string` 必填。 大型基礎模型或預先建置模型的唯一名稱。 例如 "chat-bison"、"text-bison"。 或帶有版本 ID 的模型名稱，例如 "chat-bison@001"、"text-bison@005" 等。 |

## LineageSubgraph

整體譜系圖的子圖。事件邊會連接 Artifact 與 Execution 節點。

| Fields ||
|---|---|
| `artifacts[]` | `Artifact` 子圖中的 Artifact 節點。 |
| `executions[]` | `Execution` 子圖中的 Execution 節點。 |
| `events[]` | `Event` 子圖中 Artifact 與 Execution 之間的 Event 邊。 |

## ListAnnotationsRequest

`DatasetService.ListAnnotations` 的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。 要從中列出註解的 DataItem 資源名稱。 格式：`projects/{project}/locations/{location}/datasets/{dataset}/dataItems/{data_item}` |
| `filter` | `string` 標準清單篩選條件。 |
| `page_size` | `int32` 標準清單頁面大小。 |
| `page_token` | `string` 標準清單頁面 token。 |
| `read_mask` | `FieldMask` 指定要讀取哪些欄位的遮罩。 |
| `order_by` | `string` 一份以逗號分隔的欄位清單，用於指定排序方式，依遞增順序排序。在欄位名稱後加上「desc」表示遞減排序。 |

## ListAnnotationsResponse

`DatasetService.ListAnnotations` 的回應訊息。

| Fields ||
|---|---|
| `annotations[]` | `Annotation` 符合請求中指定篩選條件的註解清單。 |
| `next_page_token` | `string` 標準清單下一頁 token。 |

## ListArtifactsRequest

`MetadataService.ListArtifacts` 的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。要列出其中 Artifacts 的 MetadataStore。格式：`projects/{project}/locations/{location}/metadataStores/{metadatastore}` |
| `page_size` | `int32` 要傳回的 Artifacts 數量上限。服務傳回的數量可能較少。必須介於 1 至 100 之間（含端點值）。預設為 100。 |
| `page_token` | `string` 從先前的 `MetadataService.ListArtifacts` 呼叫收到的頁面 token。 請提供此值以擷取後續頁面。 分頁時，所有其他提供的參數都必須與提供頁面 token 的呼叫相符。 （否則請求將因 INVALID_ARGUMENT 錯誤而失敗。） |
| `filter` | `string` 指定 Artifacts 必須滿足才能納入結果集的布林條件之篩選器。 定義篩選查詢的語法是以 <https://google.aip.dev/160> 為基礎。支援的篩選器集合包括下列項目： - **屬性篩選**：例如：`display_name = "test"`。 支援的欄位包括：`name`、`display_name`、`uri`、`state`、`schema_title`、`create_time` 和 `update_time`。 時間欄位（例如 `create_time` 和 `update_time`）需要以 RFC-3339 格式指定的值。 例如：`create_time = "2020-11-19T11:30:00-04:00"` - **中繼資料欄位**：若要依中繼資料欄位篩選，請使用如下所示的走訪作業：`metadata.<field_name>.<type_value>`。 例如：`metadata.field_1.number_value = 10.0` 若欄位名稱包含特殊字元（例如冒號），可將其包在雙引號內。 例如：`metadata."field:1".number_value = 10.0` - **以上下文為基礎的篩選**：若要根據 Artifacts 所屬的上下文進行篩選，請使用搭配完整資源名稱的函式運算子 `in_context(<context-name>)`。 例如：`in_context("projects/<project_number>/locations/<location>/metadataStores/<metadatastore_name>/contexts/<context-id>")` 上述每種支援的篩選類型都可以使用邏輯運算子（`AND` \& `OR`）合併在一起。 允許的巢狀運算式深度上限為 5。 例如：`display_name = "test" AND metadata.field1.bool_value = true`。 |
| `order_by` | `string` 訊息清單的排序方式。指定排序值與排序作業。預設排序順序為遞增。若要指定某欄位的遞減順序，使用者在欄位後方附加「 desc」後綴；例如：「foo desc, bar」。子欄位以 `.` 字元指定，例如 foo.bar。詳情請參閱 <https://google.aip.dev/132#ordering>。 |

## ListArtifactsResponse

`MetadataService.ListArtifacts` 的回應訊息。

| Fields ||
|---|---|
| `artifacts[]` | `Artifact` 從 MetadataStore 擷取的 Artifacts。 |
| `next_page_token` | `string` 可作為 `ListArtifactsRequest.page_token` 傳送以擷取下一頁的 token。 若未填入此欄位，則沒有後續頁面。 |

## ListBatchPredictionJobsRequest

`JobService.ListBatchPredictionJobs` 的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。要列出 BatchPredictionJobs 的 Location 資源名稱。格式：`projects/{project}/locations/{location}` |
| `filter` | `string` 標準清單篩選條件。 支援的欄位： - `display_name` 支援 `=`、`!=` 比較及 `:` 萬用字元。 - `model_display_name` 支援 `=`、`!=` 比較。 - `state` 支援 `=`、`!=` 比較。 - `create_time` 支援 `=`、`!=`、`<`、`<=`、`>`、`>=` 比較。`create_time` 必須採用 RFC 3339 格式。 - `labels` 支援一般 map 函式，即：`labels.key=value` - key:value 相等性 \`labels.key:\* - key 存在性 使用篩選器的一些範例如下： - `state="JOB_STATE_SUCCEEDED" AND display_name:"my_job_*"` - `state!="JOB_STATE_FAILED" OR display_name="my_job"` - `NOT display_name="my_job"` - `create_time>"2021-05-18T00:00:00Z"` - `labels.keyA=valueA` - `labels.keyB:*` |
| `page_size` | `int32` 標準清單頁面大小。 |
| `page_token` | `string` 標準清單頁面 token。 通常可透過先前 `JobService.ListBatchPredictionJobs` 呼叫的 `ListBatchPredictionJobsResponse.next_page_token` 取得。 |
| `read_mask` | `FieldMask` 指定要讀取哪些欄位的遮罩。 |

## ListBatchPredictionJobsResponse

`JobService.ListBatchPredictionJobs` 的回應訊息

| Fields ||
|---|---|
| `batch_prediction_jobs[]` | `BatchPredictionJob` 所要求頁面中的 BatchPredictionJobs 清單。 |
| `next_page_token` | `string` 用來擷取下一頁結果的 token。 傳遞至 `ListBatchPredictionJobsRequest.page_token` 以取得該頁。 |

## ListCachedContentsRequest

列出 CachedContents 的請求。

| Fields ||
|---|---|
| `parent` | `string` 必填。擁有這組快取內容的父項。 |
| `page_size` | `int32` 選填。要傳回的快取內容數量上限。服務傳回的數量可能少於此值。如果未指定，將傳回預設（低於上限）的項目數量。最大值為 1000；超過 1000 的值會被強制設為 1000。 |
| `page_token` | `string` 選填。 從先前的 `ListCachedContents` 呼叫收到的頁面 token。 請提供此值以擷取後續頁面。 分頁時，提供給 `ListCachedContents` 的所有其他參數都必須與提供該頁面 token 的呼叫相符。 |

## ListCachedContentsResponse

回應包含 CachedContents 清單。

| Fields ||
|---|---|
| `cached_contents[]` | `CachedContent` 快取內容清單。 |
| `next_page_token` | `string` 可作為 `page_token` 傳送以擷取下一頁的 token。 若省略此欄位，則沒有後續頁面。 |

## ListContextsRequest

`MetadataService.ListContexts` 的請求訊息

| Fields ||
|---|---|
| `parent` | `string` 必填。要列出其中 Contexts 的 MetadataStore。格式：`projects/{project}/locations/{location}/metadataStores/{metadatastore}` |
| `page_size` | `int32` 要傳回的 Contexts 數量上限。服務傳回的數量可能較少。必須介於 1 至 100 之間（含端點值）。預設為 100。 |
| `page_token` | `string` 從先前的 `MetadataService.ListContexts` 呼叫收到的頁面 token。 請提供此值以擷取後續頁面。 分頁時，所有其他提供的參數都必須與提供頁面 token 的呼叫相符。 （否則請求將因 INVALID_ARGUMENT 錯誤而失敗。） |
| `filter` | `string` 指定 Contexts 必須滿足才能納入結果集的布林條件之篩選器。 定義篩選查詢的語法以 <https://google.aip.dev/160> 為基礎。以下是支援的篩選條件集合： - **屬性篩選**：例如：`display_name = "test"`。 支援的欄位包括：`name`、`display_name`、`schema_title`、`create_time` 和 `update_time`。 時間欄位（例如 `create_time` 和 `update_time`）需要以 RFC-3339 格式指定的值。 例如：`create_time = "2020-11-19T11:30:00-04:00"`。 - **中繼資料欄位**：若要依中繼資料欄位篩選，請使用下列巡覽操作：`metadata.<field_name>.<type_value>`。 例如：`metadata.field_1.number_value = 10.0`。 若欄位名稱包含特殊字元（例如冒號），可以將其嵌入雙引號內。 例如：`metadata."field:1".number_value = 10.0` - **父子篩選**：若要根據父子關係篩選 Contexts，請使用 HAS 運算子，如下所示：` parent_contexts: "projects/<project_number>/locations/<location>/metadataStores/<metadatastore_name>/contexts/<context_id>" child_contexts: "projects/<project_number>/locations/<location>/metadataStores/<metadatastore_name>/contexts/<context_id>" ` 上述每種支援的篩選器都可以使用邏輯運算子（`AND` \& `OR`）合併在一起。 允許的巢狀運算式深度上限為 5。 例如：`display_name = "test" AND metadata.field1.bool_value = true`。 |
| `order_by` | `string` 訊息清單的排序方式。指定排序值與排序作業。預設排序順序為遞增。若要指定某欄位的遞減順序，使用者在欄位後方附加「 desc」後綴；例如：「foo desc, bar」。子欄位以 `.` 字元指定，例如 foo.bar。詳情請參閱 <https://google.aip.dev/132#ordering>。 |

## ListContextsResponse

`MetadataService.ListContexts` 的回應訊息。

| Fields ||
|---|---|
| `contexts[]` | `Context` 從 MetadataStore 擷取的 Contexts。 |
| `next_page_token` | `string` 可作為 `ListContextsRequest.page_token` 傳送以擷取下一頁的 token。 若未填入此欄位，則沒有後續頁面。 |

## ListCustomJobsRequest

`JobService.ListCustomJobs` 的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。要列出 CustomJobs 的 Location 資源名稱。格式：`projects/{project}/locations/{location}` |
| `filter` | `string` 標準清單篩選條件。 支援的欄位： - `display_name` 支援 `=`、`!=` 比較及 `:` 萬用字元。 - `state` 支援 `=`、`!=` 比較。 - `create_time` 支援 `=`、`!=`、`<`、`<=`、`>`、`>=` 比較。`create_time` 必須採用 RFC 3339 格式。 - `labels` 支援一般 map 函式，即：`labels.key=value` - 鍵:值相等性 \`labels.key:\* - 鍵存在性 使用篩選條件的一些範例如下： - `state="JOB_STATE_SUCCEEDED" AND display_name:"my_job_*"` - `state!="JOB_STATE_FAILED" OR display_name="my_job"` - `NOT display_name="my_job"` - `create_time>"2021-05-18T00:00:00Z"` - `labels.keyA=valueA` - `labels.keyB:*` |
| `page_size` | `int32` 標準清單頁面大小。 |
| `page_token` | `string` 標準清單頁面 token。 通常可透過先前 `JobService.ListCustomJobs` 呼叫的 `ListCustomJobsResponse.next_page_token` 取得。 |
| `read_mask` | `FieldMask` 指定要讀取哪些欄位的遮罩。 |

## ListCustomJobsResponse

`JobService.ListCustomJobs` 的回應訊息

| Fields ||
|---|---|
| `custom_jobs[]` | `CustomJob` 所要求頁面中的 CustomJobs 清單。 |
| `next_page_token` | `string` 用來擷取下一頁結果的 token。 傳遞至 `ListCustomJobsRequest.page_token` 以取得該頁。 |

## ListDataItemsRequest

`DatasetService.ListDataItems` 的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。要列出 DataItem 的資料集資源名稱。格式： `projects/{project}/locations/{location}/datasets/{dataset}` |
| `filter` | `string` 標準清單篩選條件。 |
| `page_size` | `int32` 標準清單頁面大小。 |
| `page_token` | `string` 標準清單頁面 token。 |
| `read_mask` | `FieldMask` 指定要讀取哪些欄位的遮罩。 |
| `order_by` | `string` 一份以逗號分隔的欄位清單，用於指定排序方式，依遞增順序排序。在欄位名稱後加上「desc」表示遞減排序。 |

## ListDataItemsResponse

`DatasetService.ListDataItems` 的回應訊息。

| Fields ||
|---|---|
| `data_items[]` | `DataItem` 符合請求中指定篩選條件的 DataItem 清單。 |
| `next_page_token` | `string` 標準清單下一頁 token。 |

## ListDatasetVersionsRequest

`DatasetService.ListDatasetVersions` 的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。要列出 DatasetVersion 的 Dataset 資源名稱。格式：`projects/{project}/locations/{location}/datasets/{dataset}` |
| `filter` | `string` 選填。標準清單篩選條件。 |
| `page_size` | `int32` 選填。標準清單頁面大小。 |
| `page_token` | `string` 選填。標準清單頁面 token。 |
| `read_mask` | `FieldMask` 選填。指定要讀取哪些欄位的遮罩。 |
| `order_by` | `string` 選填。以逗號分隔的排序欄位清單，依遞增順序排序。在欄位名稱後加上 "desc" 可改為遞減排序。 |

## ListDatasetVersionsResponse

`DatasetService.ListDatasetVersions` 的回應訊息。

| Fields ||
|---|---|
| `dataset_versions[]` | `DatasetVersion` 符合請求中指定篩選條件的 DatasetVersion 清單。 |
| `next_page_token` | `string` 標準清單下一頁 token。 |

## ListDatasetsRequest

`DatasetService.ListDatasets` 的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。資料集父系資源的名稱。格式：`projects/{project}/locations/{location}` |
| `filter` | `string` 用於篩選請求結果的運算式。欄位名稱同時支援 snake_case 與 camelCase。- `display_name`：支援 = 與 != - `metadata_schema_uri`：支援 = 與 != - `labels` 支援一般對應函式，具體如下：- `labels.key=value` - key:value 相等 - \`labels.key:\* 或 labels:key - key 存在 - 包含空格的 key 必須加上引號。 `labels."a key"`。例如：- `displayName="myDisplayName"` - `labels.myKey="myValue"` |
| `page_size` | `int32` 標準清單頁面大小。 |
| `page_token` | `string` 標準清單頁面 token。 |
| `read_mask` | `FieldMask` 指定要讀取哪些欄位的遮罩。 |
| `order_by` | `string` 以逗號分隔的欄位清單，用於排序，依遞增順序排列。在欄位名稱後加上 "desc" 可改為遞減排序。支援的欄位：- `display_name` - `create_time` - `update_time` |

## ListDatasetsResponse

`DatasetService.ListDatasets` 的回應訊息。

| Fields ||
|---|---|
| `datasets[]` | `Dataset` 符合請求中指定篩選條件的資料集清單。 |
| `next_page_token` | `string` 標準清單下一頁 token。 |

## ListDeploymentResourcePoolsRequest

ListDeploymentResourcePools 方法的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。擁有此 DeploymentResourcePools 集合的上層 Location。格式：`projects/{project}/locations/{location}` |
| `page_size` | `int32` 要傳回的 DeploymentResourcePools 數量上限。服務傳回的數量可能會少於此值。 |
| `page_token` | `string` 從先前的 `ListDeploymentResourcePools` 呼叫收到的頁面 token。 請提供此值以擷取後續頁面。 分頁時，提供給 `ListDeploymentResourcePools` 的所有其他參數都必須與提供該頁面 token 的呼叫相符。 |

## ListDeploymentResourcePoolsResponse

ListDeploymentResourcePools 方法的回應訊息。

| Fields ||
|---|---|
| `deployment_resource_pools[]` | `DeploymentResourcePool` 指定 Location 的 DeploymentResourcePools。 |
| `next_page_token` | `string` 可作為 `page_token` 傳送以擷取下一頁的 token。 若省略此欄位，則沒有後續頁面。 |

## ListEndpointsRequest

`EndpointService.ListEndpoints` 的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。要從中列出 Endpoint 的位置資源名稱。格式：`projects/{project}/locations/{location}` |
| `filter` | `string` 選填。用於篩選請求結果的運算式。欄位名稱同時支援 snake_case 與 camelCase。- `endpoint` 支援 = 與 !=。`endpoint` 代表 Endpoint ID，也就是 Endpoint `resource name` 的最後一段。- `display_name` 支援 = 與 !=。- `labels` 支援一般對應函式，也就是：- `labels.key=value` - key:value 相等 - `labels.key:*` 或 `labels:key` - key 存在與否 - 含有空格的鍵必須加上引號。`labels."a key"`。- `base_model_name` 僅支援 =。部分範例：- `endpoint=1` - `displayName="myDisplayName"` - `labels.myKey="myValue"` - `baseModelName="text-bison"` |
| `page_size` | `int32` 選填。標準清單頁面大小。 |
| `page_token` | `string` 選填。標準清單頁面 token。通常透過前一次 `EndpointService.ListEndpoints` 呼叫的 `ListEndpointsResponse.next_page_token` 取得。 |
| `read_mask` | `FieldMask` 選填。指定要讀取哪些欄位的遮罩。 |
| `order_by` | `string` 以逗號分隔的排序欄位清單，依遞增順序排序。在欄位名稱後使用 "desc" 可改為遞減排序。支援的欄位：- `display_name` - `create_time` - `update_time` 範例：`display_name, create_time desc`。 |
| `gdc_zone` | `string` 選填。為線上預測設定 Google Distributed Cloud (GDC) 環境。僅當 Endpoint 要部署在 GDC 環境中時才設定此欄位。 |

## ListEndpointsResponse

`EndpointService.ListEndpoints` 的回應訊息。

| Fields ||
|---|---|
| `endpoints[]` | `Endpoint` 所要求頁面中的 Endpoint 清單。 |
| `next_page_token` | `string` 用來擷取下一頁結果的 token。請傳遞至 `ListEndpointsRequest.page_token` 以取得該頁。 |

## ListEntityTypesRequest

`FeaturestoreService.ListEntityTypes` 的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。要列出 EntityTypes 的 Featurestore 資源名稱。格式：`projects/{project}/locations/{location}/featurestores/{featurestore}` |
| `filter` | `string` 列出符合篩選運算式的 EntityTypes。 支援下列篩選條件： - `create_time`：支援 `=`、`!=`、`<`、`>`、`>=` 及 `<=` 比較。 值必須採用 RFC 3339 格式。 - `update_time`：支援 `=`、`!=`、`<`、`>`、`>=` 與 `<=` 比較。 值必須採用 RFC 3339 格式。 - `labels`：支援鍵值相等性以及鍵存在性。 範例： - `create_time > \"2020-01-31T15:30:00.000000Z\" OR update_time > \"2020-01-31T15:30:00.000000Z\"` --\> 在 2020-01-31T15:30:00.000000Z 之後建立或更新的 EntityTypes。 - `labels.active = yes AND labels.env = prod` --\> 同時具有 (active: yes) 和 (env: prod) 標籤的 EntityTypes。 - `labels.env: *` --\> 任何具有以 'env' 為鍵之標籤的 EntityType。 |
| `page_size` | `int32` 要傳回的 EntityTypes 數量上限。服務傳回的數量可能會少於此值。若未指定，最多會傳回 1000 個 EntityTypes。最大值為 1000；任何大於 1000 的值都會強制轉為 1000。 |
| `page_token` | `string` 從先前的 `FeaturestoreService.ListEntityTypes` 呼叫收到的頁面 token。 請提供此值以擷取後續頁面。 分頁時，提供給 `FeaturestoreService.ListEntityTypes` 的所有其他參數都必須與提供該頁面 token 的呼叫相符。 |
| `order_by` | `string` 以逗號分隔的排序欄位清單，依遞增順序排序。 在欄位名稱後使用 "desc" 表示遞減排序。 支援的欄位： - `entity_type_id` - `create_time` - `update_time` |
| `read_mask` | `FieldMask` 指定要讀取哪些欄位的遮罩。 |

## ListEntityTypesResponse

`FeaturestoreService.ListEntityTypes` 的回應訊息。

| Fields ||
|---|---|
| `entity_types[]` | `EntityType` 符合請求的 EntityTypes。 |
| `next_page_token` | `string` 可作為 `ListEntityTypesRequest.page_token` 傳送以擷取下一頁的 token。 若省略此欄位，則沒有後續頁面。 |

## ListEventsRequest

`SessionService.ListEvents` 的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。 要從中列出事件的工作階段資源名稱。 格式：`projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}/sessions/{session}` |
| `page_size` | `int32` 選填。 要傳回的事件數量上限。服務傳回的數量可能會少於此值。若未指定，最多會傳回 100 個事件。這些事件會依時間戳記遞增排序。 |
| `page_token` | `string` 選填。 從先前列出 `SessionService.ListEvents` 呼叫傳回的 `next_page_token` 值。 |
| `filter` | `string` 選填。 標準清單篩選條件。 支援的欄位： \* `timestamp` 範圍（即 `timestamp>="2025-01-31T11:30:00-04:00"`，其中 timestamp 採用 RFC 3339 格式） 更多詳細資訊請參閱 [AIP-160](https://google.aip.dev/160)。 |
| `order_by` | `string` 選填。 以逗號分隔的排序欄位清單，依遞增順序排序。 在欄位名稱後使用 "desc" 表示遞減排序。 支援的欄位： \* `timestamp` 範例：`timestamp desc`。 |

## ListEventsResponse

`SessionService.ListEvents` 的回應訊息。

| Fields ||
|---|---|
| `session_events[]` | `SessionEvent` 符合請求的事件清單。依時間戳記遞增排序。 |
| `next_page_token` | `string` 可作為 `ListEventsRequest.page_token` 傳送以擷取下一頁的 token。 缺少此欄位表示沒有後續頁面。 |

## ListExecutionsRequest

`MetadataService.ListExecutions` 的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。要列出其中 Executions 的 MetadataStore。格式：`projects/{project}/locations/{location}/metadataStores/{metadatastore}` |
| `page_size` | `int32` 要傳回的 Executions 數量上限。服務傳回的數量可能較少。必須介於 1 至 100 之間（含端點值）。預設為 100。 |
| `page_token` | `string` 從先前的 `MetadataService.ListExecutions` 呼叫收到的頁面 token。 請提供此值以擷取後續頁面。 分頁時，所有其他提供的參數都必須與提供頁面 token 的呼叫相符。 （否則請求將會失敗，並出現 INVALID_ARGUMENT 錯誤。） |
| `filter` | `string` 指定 Executions 必須滿足才能納入結果集的布林條件之篩選器。 定義篩選查詢的語法以 <https://google.aip.dev/160> 為基礎。以下是支援的篩選條件集合： - **屬性篩選**：例如：`display_name = "test"`。 支援的欄位包括：`name`、`display_name`、`state`、`schema_title`、`create_time` 和 `update_time`。 時間欄位（例如 `create_time` 和 `update_time`）需要以 RFC-3339 格式指定的值。 例如：`create_time = "2020-11-19T11:30:00-04:00"`。 - **中繼資料欄位**：若要依中繼資料欄位篩選，請使用下列巡覽操作：`metadata.<field_name>.<type_value>` 例如：`metadata.field_1.number_value = 10.0` 若欄位名稱包含特殊字元（例如冒號），可以將其嵌入雙引號內。 例如：`metadata."field:1".number_value = 10.0` - **以上下文為基礎的篩選**：若要根據 Executions 所屬的上下文進行篩選，請使用搭配完整資源名稱的函式運算子：`in_context(<context-name>)`。 例如：`in_context("projects/<project_number>/locations/<location>/metadataStores/<metadatastore_name>/contexts/<context-id>")` 上述每種支援的篩選器都可以使用邏輯運算子（`AND` \& `OR`）合併在一起。 允許的巢狀運算式深度上限為 5。 例如：`display_name = "test" AND metadata.field1.bool_value = true`。 |
| `order_by` | `string` 訊息清單的排序方式。指定排序值與排序作業。預設排序順序為遞增。若要指定某欄位的遞減順序，使用者在欄位後方附加「 desc」後綴；例如：「foo desc, bar」。子欄位以 `.` 字元指定，例如 foo.bar。詳情請參閱 <https://google.aip.dev/132#ordering>。 |

## ListExecutionsResponse

`MetadataService.ListExecutions` 的回應訊息。

| Fields ||
|---|---|
| `executions[]` | `Execution` 從 MetadataStore 擷取的 Executions。 |
| `next_page_token` | `string` 可作為 `ListExecutionsRequest.page_token` 傳送以擷取下一頁的 token。 若未填入此欄位，則沒有後續頁面。 |

## ListFeatureGroupsRequest

`FeatureRegistryService.ListFeatureGroups` 的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。要列出 FeatureGroup 的位置資源名稱。格式：`projects/{project}/locations/{location}` |
| `filter` | `string` 列出符合篩選運算式的 FeatureGroups。 支援下列欄位： - `create_time`：支援 `=`、`!=`、`<`、`>`、`<=` 及 `>=` 比較。 值必須採用 RFC 3339 格式。 - `update_time`：支援 `=`、`!=`、`<`、`>`、`<=` 及 `>=` 比較。 值必須採用 RFC 3339 格式。 - `labels`：支援鍵值相等與鍵存在。 範例： - `create_time > "2020-01-01" OR update_time > "2020-01-01"` 在 2020-01-01 之後建立或更新的 FeatureGroups。 - `labels.env = "prod"` 將標籤 "env" 設為 "prod" 的 FeatureGroups。 |
| `page_size` | `int32` 要傳回的 FeatureGroup 數量上限。服務傳回的數量可能少於此值。若未指定，最多會傳回 100 個 FeatureGroup。最大值為 100；大於 100 的值會被強制調整為 100。 |
| `page_token` | `string` 從先前的 `FeatureRegistryService.ListFeatureGroups` 呼叫收到的頁面 token。 請提供此值以擷取後續頁面。 分頁時，提供給 `FeatureRegistryService.ListFeatureGroups` 的所有其他參數都必須與提供該頁面 token 的呼叫相符。 |
| `order_by` | `string` 以逗號分隔的排序欄位清單，依遞增順序排序。 在欄位名稱後使用 "desc" 表示遞減排序。 支援的欄位： - `create_time` - `update_time` |

## ListFeatureGroupsResponse

`FeatureRegistryService.ListFeatureGroups` 的回應訊息。

| Fields ||
|---|---|
| `feature_groups[]` | `FeatureGroup` 符合請求的 FeatureGroup。 |
| `next_page_token` | `string` 可作為 `ListFeatureGroupsRequest.page_token` 傳送以擷取下一頁的 token。 若省略此欄位，則沒有後續頁面。 |

## ListFeatureOnlineStoresRequest

`FeatureOnlineStoreAdminService.ListFeatureOnlineStores` 的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。要列出 FeatureOnlineStore 的 Location 資源名稱。格式：`projects/{project}/locations/{location}` |
| `filter` | `string` 列出符合篩選運算式的 FeatureOnlineStores。 支援下列欄位： - `create_time`：支援 `=`、`!=`、`<`、`>`、`<=` 及 `>=` 比較。 值必須採用 RFC 3339 格式。 - `update_time`：支援 `=`、`!=`、`<`、`>`、`<=` 及 `>=` 比較。 值必須採用 RFC 3339 格式。 - `labels`：支援鍵值相等與鍵存在。 範例： - `create_time > "2020-01-01" OR update_time > "2020-01-01"` 在 2020-01-01 之後建立或更新的 FeatureOnlineStores。 - `labels.env = "prod"` 將標籤 "env" 設為 "prod" 的 FeatureOnlineStores。 |
| `page_size` | `int32` 要傳回的 FeatureOnlineStore 數量上限。服務傳回的數量可能少於此值。若未指定，最多會傳回 100 個 FeatureOnlineStore。最大值為 100；大於 100 的值會被強制調整為 100。 |
| `page_token` | `string` 從先前的 `FeatureOnlineStoreAdminService.ListFeatureOnlineStores` 呼叫收到的頁面 token。 請提供此值以擷取後續頁面。 分頁時，提供給 `FeatureOnlineStoreAdminService.ListFeatureOnlineStores` 的所有其他參數都必須與提供該頁面 token 的呼叫相符。 |
| `order_by` | `string` 以逗號分隔的排序欄位清單，依遞增順序排序。 在欄位名稱後使用 "desc" 表示遞減排序。 支援的欄位： - `create_time` - `update_time` |

## ListFeatureOnlineStoresResponse

`FeatureOnlineStoreAdminService.ListFeatureOnlineStores` 的回應訊息。

| Fields ||
|---|---|
| `feature_online_stores[]` | `FeatureOnlineStore` 符合請求的 FeatureOnlineStore。 |
| `next_page_token` | `string` 可作為 `ListFeatureOnlineStoresRequest.page_token` 傳送以擷取下一頁的 token。 若省略此欄位，則沒有後續頁面。 |

## ListFeatureViewSyncsRequest

`FeatureOnlineStoreAdminService.ListFeatureViewSyncs` 的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。 要列出 FeatureViewSyncs 的 FeatureView 資源名稱。 格式：`projects/{project}/locations/{location}/featureOnlineStores/{feature_online_store}/featureViews/{feature_view}` |
| `filter` | `string` 列出符合篩選運算式的 FeatureViewSyncs。 支援下列篩選條件： - `create_time`：支援 `=`、`!=`、`<`、`>`、`>=` 及 `<=` 比較。 值必須採用 RFC 3339 格式。 範例： - `create_time > \"2020-01-31T15:30:00.000000Z\"` --\> 在 2020-01-31T15:30:00.000000Z 之後建立的 FeatureViewSyncs。 |
| `page_size` | `int32` 要傳回的 FeatureViewSyncs 數量上限。服務傳回的數量可能少於此值。若未指定，最多會傳回 1000 個 FeatureViewSyncs。最大值為 1000；任何大於 1000 的值都會被強制設為 1000。 |
| `page_token` | `string` 從先前的 `FeatureOnlineStoreAdminService.ListFeatureViewSyncs` 呼叫收到的頁面 token。 請提供此值以擷取後續頁面。 分頁時，提供給 `FeatureOnlineStoreAdminService.ListFeatureViewSyncs` 的所有其他參數都必須與提供該頁面 token 的呼叫相符。 |
| `order_by` | `string` 以逗號分隔的排序欄位清單，依遞增順序排序。 在欄位名稱後使用 "desc" 表示遞減排序。 支援的欄位： - `create_time` |

## ListFeatureViewSyncsResponse

`FeatureOnlineStoreAdminService.ListFeatureViewSyncs` 的回應訊息。

| Fields ||
|---|---|
| `feature_view_syncs[]` | `FeatureViewSync` 符合請求的 FeatureViewSyncs。 |
| `next_page_token` | `string` 可作為 `ListFeatureViewSyncsRequest.page_token` 傳送以擷取下一頁的 token。 若省略此欄位，則沒有後續頁面。 |

## ListFeatureViewsRequest

`FeatureOnlineStoreAdminService.ListFeatureViews` 的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。 要列出 FeatureViews 的 FeatureOnlineStore 資源名稱。 格式：`projects/{project}/locations/{location}/featureOnlineStores/{feature_online_store}` |
| `filter` | `string` 列出符合篩選運算式的 FeatureViews。 支援下列篩選條件： - `create_time`：支援 `=`、`!=`、`<`、`>`、`>=` 及 `<=` 比較。 值必須採用 RFC 3339 格式。 - `update_time`：支援 `=`、`!=`、`<`、`>`、`>=` 與 `<=` 比較。 值必須採用 RFC 3339 格式。 - `labels`：支援鍵值相等性以及鍵存在性。 範例： - `create_time > \"2020-01-31T15:30:00.000000Z\" OR update_time > \"2020-01-31T15:30:00.000000Z\"` --\> 在 2020-01-31T15:30:00.000000Z 之後建立或更新的 FeatureViews。 - `labels.active = yes AND labels.env = prod` --\> 同時具有 (active: yes) 和 (env: prod) 標籤的 FeatureViews。 - `labels.env: *` --\> 任何具有以 'env' 為鍵之標籤的 FeatureView。 |
| `page_size` | `int32` 要傳回的 FeatureView 數量上限。服務傳回的數量可能少於此值。如果未指定，最多會傳回 1000 個 FeatureView。最大值為 1000；超過 1000 的值會被強制設為 1000。 |
| `page_token` | `string` 從先前的 `FeatureOnlineStoreAdminService.ListFeatureViews` 呼叫收到的頁面 token。 請提供此值以擷取後續頁面。 分頁時，提供給 `FeatureOnlineStoreAdminService.ListFeatureViews` 的所有其他參數都必須與提供該頁面 token 的呼叫相符。 |
| `order_by` | `string` 以逗號分隔的排序欄位清單，依遞增順序排序。 在欄位名稱後使用 "desc" 表示遞減排序。 支援的欄位： - `feature_view_id` - `create_time` - `update_time` |

## ListFeatureViewsResponse

`FeatureOnlineStoreAdminService.ListFeatureViews` 的回應訊息。

| Fields ||
|---|---|
| `feature_views[]` | `FeatureView` 符合請求的 FeatureView。 |
| `next_page_token` | `string` 可作為 `ListFeatureViewsRequest.page_token` 傳送以擷取下一頁的 token。 若省略此欄位，則沒有後續頁面。 |

## ListFeaturesRequest

`FeaturestoreService.ListFeatures` 的請求訊息。 `FeatureRegistryService.ListFeatures` 的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。 要列出 Features 的 Location 資源名稱。 以 entity_type 作為父項的格式：`projects/{project}/locations/{location}/featurestores/{featurestore}/entityTypes/{entity_type}` 以 feature_group 作為父項的格式：`projects/{project}/locations/{location}/featureGroups/{feature_group}` |
| `filter` | `string` 列出符合篩選運算式的 Features。 支援下列篩選器： - `value_type`：支援 = 和 != 比較。 - `create_time`：支援 =、!=、\<、\>、\>= 和 \<= 比較。 值必須採用 RFC 3339 格式。 - `update_time`：支援 =、!=、\<、\>、\>= 和 \<= 比較。 值必須採用 RFC 3339 格式。 - `labels`：支援鍵值相等性以及鍵存在性。 範例： - `value_type = DOUBLE` --\> 類型為 DOUBLE 的 Features。 - `create_time > \"2020-01-31T15:30:00.000000Z\" OR update_time > \"2020-01-31T15:30:00.000000Z\"` --\> 在 2020-01-31T15:30:00.000000Z 之後建立或更新的 EntityTypes。 - `labels.active = yes AND labels.env = prod` --\> 同時具有 (active: yes) 和 (env: prod) 標籤的 Features。 - `labels.env: *` --\> 任何具有以 'env' 為鍵之標籤的 Feature。 |
| `page_size` | `int32` 要傳回的特徵數量上限。服務傳回的數量可能會少於此值。如果未指定，最多會傳回 1000 個特徵。最大值為 1000；任何大於 1000 的值都會被強制設為 1000。 |
| `page_token` | `string` 從先前的 `FeaturestoreService.ListFeatures` 呼叫或 `FeatureRegistryService.ListFeatures` 呼叫收到的頁面 token。 請提供此值以擷取後續頁面。 分頁時，提供給 `FeaturestoreService.ListFeatures` 或 `FeatureRegistryService.ListFeatures` 的所有其他參數都必須與提供該頁面 token 的呼叫相符。 |
| `order_by` | `string` 以逗號分隔的排序欄位清單，依遞增順序排序。 在欄位名稱後使用 "desc" 表示遞減排序。 支援的欄位： - `feature_id` - `value_type`（FeatureRegistry Feature 不支援） - `create_time` - `update_time` |
| `read_mask` | `FieldMask` 指定要讀取哪些欄位的遮罩。 |
| `latest_stats_count` | `int32` 僅適用於 Agent Platform Feature Store（舊版）。 若有設定，則在回應中傳回每個 Feature 最近 `ListFeaturesRequest.latest_stats_count` 筆統計資料。 有效值為 \[0, 10\]。 若現有統計資料數量 \< `ListFeaturesRequest.latest_stats_count`，則傳回所有現有統計資料。 |

## ListFeaturesResponse

`FeaturestoreService.ListFeatures` 的回應訊息。 `FeatureRegistryService.ListFeatures` 的回應訊息。

| Fields ||
|---|---|
| `features[]` | `Feature` 符合請求的特徵。 |
| `next_page_token` | `string` 可作為 `ListFeaturesRequest.page_token` 傳送以擷取下一頁的 token。 若省略此欄位，則沒有後續頁面。 |

## ListFeaturestoresRequest

`FeaturestoreService.ListFeaturestores` 的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。要列出 Featurestores 的 Location 資源名稱。格式：`projects/{project}/locations/{location}` |
| `filter` | `string` 列出符合篩選運算式的 featurestores。 支援下列欄位： - `create_time`：支援 `=`、`!=`、`<`、`>`、`<=` 及 `>=` 比較。 值必須採用 RFC 3339 格式。 - `update_time`：支援 `=`、`!=`、`<`、`>`、`<=` 及 `>=` 比較。 值必須採用 RFC 3339 格式。 - `online_serving_config.fixed_node_count`：支援 `=`、`!=`、`<`、`>`、`<=` 和 `>=` 比較。 - `labels`：支援鍵值相等性與鍵存在性。 範例： - `create_time > "2020-01-01" OR update_time > "2020-01-01"` 於 2020-01-01 之後建立或更新的特徵儲存庫。 - `labels.env = "prod"` 標籤 "env" 設為 "prod" 的特徵儲存庫。 |
| `page_size` | `int32` 要傳回的 Featurestores 數量上限。服務傳回的數量可能會少於這個值。若未指定，最多會傳回 100 個 Featurestores。最大值為 100；任何大於 100 的值都會被強制設為 100。 |
| `page_token` | `string` 從先前 `FeaturestoreService.ListFeaturestores` 呼叫取得的頁面 token。 請提供此值以擷取後續頁面。 進行分頁時，提供給 `FeaturestoreService.ListFeaturestores` 的所有其他參數必須與提供該頁面 token 的呼叫相符。 |
| `order_by` | `string` 以逗號分隔的排序欄位清單，依遞增順序排序。 在欄位名稱後使用 "desc" 表示遞減排序。 支援的欄位： - `create_time` - `update_time` - `online_serving_config.fixed_node_count` |
| `read_mask` | `FieldMask` 指定要讀取哪些欄位的遮罩。 |

## ListFeaturestoresResponse

`FeaturestoreService.ListFeaturestores` 的回應訊息。

| Fields ||
|---|---|
| `featurestores[]` | `Featurestore` 符合請求的 Featurestores。 |
| `next_page_token` | `string` 可傳送為 `ListFeaturestoresRequest.page_token` 以取得下一頁的 token。 若省略此欄位，則沒有後續頁面。 |

## ListHyperparameterTuningJobsRequest

`JobService.ListHyperparameterTuningJobs` 的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。要列出 HyperparameterTuningJobs 的 Location 資源名稱。格式：`projects/{project}/locations/{location}` |
| `filter` | `string` 標準清單篩選條件。 支援的欄位： - `display_name` 支援 `=`、`!=` 比較及 `:` 萬用字元。 - `state` 支援 `=`、`!=` 比較。 - `create_time` 支援 `=`、`!=`、`<`、`<=`、`>`、`>=` 比較。`create_time` 必須採用 RFC 3339 格式。 - `labels` 支援一般 map 函式，即：`labels.key=value` - 鍵:值相等性 \`labels.key:\* - 鍵存在性 使用篩選條件的一些範例如下： - `state="JOB_STATE_SUCCEEDED" AND display_name:"my_job_*"` - `state!="JOB_STATE_FAILED" OR display_name="my_job"` - `NOT display_name="my_job"` - `create_time>"2021-05-18T00:00:00Z"` - `labels.keyA=valueA` - `labels.keyB:*` |
| `page_size` | `int32` 標準清單頁面大小。 |
| `page_token` | `string` 標準清單頁面 token。 通常可透過先前 `JobService.ListHyperparameterTuningJobs` 呼叫的 `ListHyperparameterTuningJobsResponse.next_page_token` 取得。 |
| `read_mask` | `FieldMask` 指定要讀取哪些欄位的遮罩。 |

## ListHyperparameterTuningJobsResponse

`JobService.ListHyperparameterTuningJobs` 的回應訊息

| Fields ||
|---|---|
| `hyperparameter_tuning_jobs[]` | `HyperparameterTuningJob` 所請求頁面中的 HyperparameterTuningJob 清單。這些作業的 `HyperparameterTuningJob.trials` 將不會傳回。 |
| `next_page_token` | `string` 用來擷取下一頁結果的 token。 傳入 `ListHyperparameterTuningJobsRequest.page_token` 以取得該頁面。 |

## ListIndexEndpointsRequest

`IndexEndpointService.ListIndexEndpoints` 的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。要列出 IndexEndpoints 的 Location 資源名稱。格式：`projects/{project}/locations/{location}` |
| `filter` | `string` 選填。 用於篩選請求結果的運算式。 欄位名稱同時支援 snake_case 與 camelCase。 - `index_endpoint` 支援 = 與 !=。`index_endpoint` 代表 IndexEndpoint ID，亦即 IndexEndpoint 的 `resourcename` 最後一段。 - `display_name` 支援 =、!= 與 regex()（使用 [re2](https://github.com/google/re2/wiki/Syntax) 語法） - `labels` 支援一般 map 函式，亦即： `labels.key=value` - 鍵:值相等 `labels.key:* or labels:key - key existence A key including a space must be quoted.`labels."a key"\`。 部分範例： \* `index_endpoint="1"` \* `display_name="myDisplayName"` \* `regex(display_name, "^A") -> The display name starts with an A. *`labels.myKey="myValue"\` |
| `page_size` | `int32` 選填。標準清單頁面大小。 |
| `page_token` | `string` 選填。 標準清單頁面 token。 通常可透過先前 `IndexEndpointService.ListIndexEndpoints` 呼叫的 `ListIndexEndpointsResponse.next_page_token` 取得。 |
| `read_mask` | `FieldMask` 選填。指定要讀取哪些欄位的遮罩。 |

## ListIndexEndpointsResponse

`IndexEndpointService.ListIndexEndpoints` 的回應訊息。

| Fields ||
|---|---|
| `index_endpoints[]` | `IndexEndpoint` 所要求頁面中的 IndexEndpoints 清單。 |
| `next_page_token` | `string` 用於擷取下一頁結果的 token。 傳入 `ListIndexEndpointsRequest.page_token` 以取得該頁面。 |

## ListIndexesRequest

`IndexService.ListIndexes` 的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。要列出 Index 的 Location 資源名稱。格式：`projects/{project}/locations/{location}` |
| `filter` | `string` 標準清單篩選條件。 |
| `page_size` | `int32` 標準清單頁面大小。 |
| `page_token` | `string` 標準清單頁面 token。 通常可透過先前 `IndexService.ListIndexes` 呼叫的 `ListIndexesResponse.next_page_token` 取得。 |
| `read_mask` | `FieldMask` 指定要讀取哪些欄位的遮罩。 |

## ListIndexesResponse

`IndexService.ListIndexes` 的回應訊息。

| Fields ||
|---|---|
| `indexes[]` | `Index` 所請求頁面中的 Index 清單。 |
| `next_page_token` | `string` 用於擷取下一頁結果的 token。 傳入 `ListIndexesRequest.page_token` 以取得該頁面。 |

## ListMetadataSchemasRequest

`MetadataService.ListMetadataSchemas` 的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。要列出其中 MetadataSchemas 的 MetadataStore。格式：`projects/{project}/locations/{location}/metadataStores/{metadatastore}` |
| `page_size` | `int32` 要傳回的 MetadataSchemas 數量上限。服務傳回的數量可能較少。必須介於 1 至 100 之間（含端點值）。預設為 100。 |
| `page_token` | `string` 從先前 `MetadataService.ListMetadataSchemas` 呼叫取得的頁面 token。 提供此項以取得下一頁。 分頁時，所有其他提供的參數都必須與提供頁面 token 的呼叫相符。 （否則請求將因 INVALID_ARGUMENT 錯誤而失敗。） |
| `filter` | `string` 用於篩選可用的 MetadataSchemas 以取得相符結果的查詢。 |

## ListMetadataSchemasResponse

`MetadataService.ListMetadataSchemas` 的回應訊息。

| Fields ||
|---|---|
| `metadata_schemas[]` | `MetadataSchema` 為該 MetadataStore 找到的 MetadataSchemas。 |
| `next_page_token` | `string` 可傳送為 `ListMetadataSchemasRequest.page_token` 以取得下一頁的 token。 若未填入此欄位，則沒有後續頁面。 |

## ListMetadataStoresRequest

`MetadataService.ListMetadataStores` 的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。要列出其中 MetadataStores 的 Location。格式：`projects/{project}/locations/{location}` |
| `page_size` | `int32` 要傳回的 Metadata Store 數量上限。 服務可能會傳回較少數量。 必須在 1 到 100 的範圍內（含）。 預設為 100。 |
| `page_token` | `string` 從先前 `MetadataService.ListMetadataStores` 呼叫取得的頁面 token。 請提供此值以擷取後續頁面。 分頁時，所有其他提供的參數都必須與提供頁面 token 的呼叫相符。 （否則請求將因 INVALID_ARGUMENT 錯誤而失敗。） |

## ListMetadataStoresResponse

`MetadataService.ListMetadataStores` 的回應訊息。

| Fields ||
|---|---|
| `metadata_stores[]` | `MetadataStore` 為該 Location 找到的 MetadataStores。 |
| `next_page_token` | `string` 可傳送為 `ListMetadataStoresRequest.page_token` 以取得下一頁的 token。 若未填入此欄位，則沒有後續頁面。 |

## ListModelDeploymentMonitoringJobsRequest

`JobService.ListModelDeploymentMonitoringJobs` 的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。ModelDeploymentMonitoringJob 的上層。格式：`projects/{project}/locations/{location}` |
| `filter` | `string` 標準清單篩選條件。 支援的欄位： - `display_name` 支援 `=`、`!=` 比較及 `:` 萬用字元。 - `state` 支援 `=`、`!=` 比較。 - `create_time` 支援 `=`、`!=`、`<`、`<=`、`>`、`>=` 比較。`create_time` 必須採用 RFC 3339 格式。 - `labels` 支援一般 map 函式，即：`labels.key=value` - 鍵:值相等性 \`labels.key:\* - 鍵存在性 使用篩選條件的一些範例如下： - `state="JOB_STATE_SUCCEEDED" AND display_name:"my_job_*"` - `state!="JOB_STATE_FAILED" OR display_name="my_job"` - `NOT display_name="my_job"` - `create_time>"2021-05-18T00:00:00Z"` - `labels.keyA=valueA` - `labels.keyB:*` |
| `page_size` | `int32` 標準清單頁面大小。 |
| `page_token` | `string` 標準清單頁面 token。 |
| `read_mask` | `FieldMask` 指定要讀取哪些欄位的遮罩 |

## ListModelDeploymentMonitoringJobsResponse

`JobService.ListModelDeploymentMonitoringJobs` 的回應訊息。

| Fields ||
|---|---|
| `model_deployment_monitoring_jobs[]` | `ModelDeploymentMonitoringJob` 符合請求中指定篩選器的 ModelDeploymentMonitoringJobs 清單。 |
| `next_page_token` | `string` 標準清單下一頁 token。 |

## ListModelEvaluationSlicesRequest

`ModelService.ListModelEvaluationSlices` 的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。要列出 ModelEvaluationSlices 的 ModelEvaluation 資源名稱。格式：`projects/{project}/locations/{location}/models/{model}/evaluations/{evaluation}` |
| `filter` | `string` 標準清單篩選條件。 - `slice.dimension` - 用於 =。 |
| `page_size` | `int32` 標準清單頁面大小。 |
| `page_token` | `string` 標準清單頁面 token。 通常可透過先前 `ModelService.ListModelEvaluationSlices` 呼叫的 `ListModelEvaluationSlicesResponse.next_page_token` 取得。 |
| `read_mask` | `FieldMask` 指定要讀取哪些欄位的遮罩。 |

## ListModelEvaluationSlicesResponse

`ModelService.ListModelEvaluationSlices` 的回應訊息。

| Fields ||
|---|---|
| `model_evaluation_slices[]` | `ModelEvaluationSlice` 所請求頁面中的 ModelEvaluations 清單。 |
| `next_page_token` | `string` 用於擷取下一頁結果的 token。 傳入 `ListModelEvaluationSlicesRequest.page_token` 以取得該頁面。 |

## ListModelEvaluationsRequest

`ModelService.ListModelEvaluations` 的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。要列出 ModelEvaluations 的 Model 資源名稱。格式：`projects/{project}/locations/{location}/models/{model}` |
| `filter` | `string` 標準清單篩選條件。 |
| `page_size` | `int32` 標準清單頁面大小。 |
| `page_token` | `string` 標準清單頁面 token。 通常可透過先前 `ModelService.ListModelEvaluations` 呼叫的 `ListModelEvaluationsResponse.next_page_token` 取得。 |
| `read_mask` | `FieldMask` 指定要讀取哪些欄位的遮罩。 |

## ListModelEvaluationsResponse

`ModelService.ListModelEvaluations` 的回應訊息。

| Fields ||
|---|---|
| `model_evaluations[]` | `ModelEvaluation` 所請求頁面中的 ModelEvaluations 清單。 |
| `next_page_token` | `string` 用於擷取下一頁結果的 token。 傳入 `ListModelEvaluationsRequest.page_token` 以取得該頁面。 |

## ListModelVersionCheckpointsRequest

`ModelService.ListModelVersionCheckpoints` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。 要列出檢查點的模型版本名稱。 `projects/{project}/locations/{location}/models/{model}@{version}` 範例： `projects/{project}/locations/{location}/models/{model}@2` 或 `projects/{project}/locations/{location}/models/{model}@golden` 若未指定版本 ID 或別名，將使用最新版本。 |
| `page_size` | `int32` 選填。標準清單頁面大小。 |
| `page_token` | `string` 選填。 標準清單頁面 token。 通常可透過先前 `ListModelVersionCheckpoints` 呼叫的 `next_page_token` 取得。 |

## ListModelVersionCheckpointsResponse

`ModelService.ListModelVersionCheckpoints` 的回應訊息

| Fields ||
|---|---|
| `checkpoints[]` | `ModelVersionCheckpoint` Model Version 檢查點清單。 |
| `next_page_token` | `string` 用來擷取下一頁結果的 token。 傳入 `ListModelVersionCheckpointsRequest.page_token` 以取得該頁面。 |

## ListModelVersionsRequest

`ModelService.ListModelVersions` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。要列出版本的模型名稱。 |
| `page_size` | `int32` 標準清單頁面大小。 |
| `page_token` | `string` 標準清單頁面 token。 通常可透過先前 `ListModelVersions` 呼叫的 `next_page_token` 取得。 |
| `filter` | `string` 用於篩選請求結果的運算式。 欄位名稱同時支援 snake_case 與 camelCase。 - `labels` 支援一般 map 函式，亦即： - `labels.key=value` - 鍵:值相等 - \`labels.key:\* or labels:key - key existence - 包含空格的鍵必須加上引號。 `labels."a key"`。 部分範例： - `labels.myKey="myValue"` |
| `read_mask` | `FieldMask` 指定要讀取哪些欄位的遮罩。 |
| `order_by` | `string` 以逗號分隔的排序欄位清單，依遞增順序排序。 在欄位名稱後使用 "desc" 表示遞減排序。 支援的欄位： - `create_time` - `update_time` 範例： `update_time asc, create_time desc`。 |

## ListModelVersionsResponse

`ModelService.ListModelVersions` 的回應訊息

| Fields ||
|---|---|
| `models[]` | `Model` 所請求頁面中的 Model 版本清單。 在傳回的 Model 名稱欄位中，將包含版本 ID，而非 regvision 標籤。 |
| `next_page_token` | `string` 用來擷取下一頁結果的 token。 傳入 `ListModelVersionsRequest.page_token` 以取得該頁面。 |

## ListModelsRequest

`ModelService.ListModels` 的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。要列出 Models 的 Location 資源名稱。格式：`projects/{project}/locations/{location}` |
| `filter` | `string` 用於篩選請求結果的運算式。欄位名稱同時支援 snake_case 與 camelCase。- `model` 支援 = 與 !=。`model` 代表 Model ID，也就是 Model `resource name` 的最後一段。- `display_name` 支援 = 與 != - `labels` 支援一般對應函式，也就是：- `labels.key=value` - key:value 相等 - \`labels.key:\* or labels:key - key 存在與否 - 含有空格的鍵必須加上引號。`labels."a key"`。- `base_model_name` 僅支援 = 部分範例：- `model=1234` - `displayName="myDisplayName"` - `labels.myKey="myValue"` - `baseModelName="text-bison"` |
| `page_size` | `int32` 標準清單頁面大小。 |
| `page_token` | `string` 標準清單頁面 token。通常透過前一次 `ModelService.ListModels` 呼叫的 `ListModelsResponse.next_page_token` 取得。 |
| `read_mask` | `FieldMask` 指定要讀取哪些欄位的遮罩。 |
| `order_by` | `string` 以逗號分隔的排序欄位清單，依遞增順序排序。在欄位名稱後使用 "desc" 可改為遞減排序。支援的欄位：- `display_name` - `create_time` - `update_time` 範例：`display_name, create_time desc`。 |

## ListModelsResponse

`ModelService.ListModels` 的回應訊息

| Fields ||
|---|---|
| `models[]` | `Model` 所要求頁面中的 Models 清單。 |
| `next_page_token` | `string` 用來擷取下一頁結果的 token。請傳遞至 `ListModelsRequest.page_token` 以取得該頁。 |

## ListNasJobsRequest

`JobService.ListNasJobs` 的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。要列出 NasJobs 的 Location 資源名稱。格式：`projects/{project}/locations/{location}` |
| `filter` | `string` 標準清單篩選條件。 支援的欄位： - `display_name` 支援 `=`、`!=` 比較及 `:` 萬用字元。 - `state` 支援 `=`、`!=` 比較。 - `create_time` 支援 `=`、`!=`、`<`、`<=`、`>`、`>=` 比較。`create_time` 必須採用 RFC 3339 格式。 - `labels` 支援一般 map 函式，即：`labels.key=value` - 鍵:值相等性 \`labels.key:\* - 鍵存在性 使用篩選條件的一些範例如下： - `state="JOB_STATE_SUCCEEDED" AND display_name:"my_job_*"` - `state!="JOB_STATE_FAILED" OR display_name="my_job"` - `NOT display_name="my_job"` - `create_time>"2021-05-18T00:00:00Z"` - `labels.keyA=valueA` - `labels.keyB:*` |
| `page_size` | `int32` 標準清單頁面大小。 |
| `page_token` | `string` 標準清單頁面 token。 通常可透過先前 `JobService.ListNasJobs` 呼叫的 `ListNasJobsResponse.next_page_token` 取得。 |
| `read_mask` | `FieldMask` 指定要讀取哪些欄位的遮罩。 |

## ListNasJobsResponse

`JobService.ListNasJobs` 的回應訊息

| Fields ||
|---|---|
| `nas_jobs[]` | `NasJob` 所請求頁面中的 NasJob 清單。這些作業的 `NasJob.nas_job_output` 將不會傳回。 |
| `next_page_token` | `string` 用來擷取下一頁結果的 token。 傳入 `ListNasJobsRequest.page_token` 以取得該頁面。 |

## ListNasTrialDetailsRequest

`JobService.ListNasTrialDetails` 的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。 NasJob 資源的名稱。 格式：`projects/{project}/locations/{location}/nasJobs/{nas_job}` |
| `page_size` | `int32` 標準清單頁面大小。 |
| `page_token` | `string` 標準清單頁面 token。 通常可透過先前 `JobService.ListNasTrialDetails` 呼叫的 `ListNasTrialDetailsResponse.next_page_token` 取得。 |

## ListNasTrialDetailsResponse

`JobService.ListNasTrialDetails` 的回應訊息

| Fields ||
|---|---|
| `nas_trial_details[]` | `NasTrialDetail` 請求頁面中頂尖 NasTrial 的清單。 |
| `next_page_token` | `string` 用來擷取下一頁結果的 token。 傳入 `ListNasTrialDetailsRequest.page_token` 以取得該頁面。 |

## ListNotebookExecutionJobsRequest

\[NotebookService.ListNotebookExecutionJobs\] 的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。要列出 NotebookExecutionJobs 的 Location 資源名稱。格式：`projects/{project}/locations/{location}` |
| `filter` | `string` 選填。篩選請求結果的運算式。欄位名稱同時支援 snake_case 與 camelCase。- `notebookExecutionJob` 支援 = 與 !=。`notebookExecutionJob` 代表 NotebookExecutionJob ID。- `displayName` 支援 =、!= 與 regex。- `schedule` 支援 =、!= 與 regex。部分範例：\* `notebookExecutionJob="123"` \* `notebookExecutionJob="my-execution-job"` \* `displayName="myDisplayName"` 與 `displayName=~"myDisplayNameRegex"` |
| `page_size` | `int32` 選填。標準清單頁面大小。 |
| `page_token` | `string` 選填。 標準清單頁面 token。 通常可透過先前 `NotebookService.ListNotebookExecutionJobs` 呼叫的 `ListNotebookExecutionJobsResponse.next_page_token` 取得。 |
| `order_by` | `string` 選填。以逗號分隔的排序欄位清單，依遞增順序排序。在欄位名稱後面加上 "desc" 可改為遞減排序。支援的欄位： - `display_name` - `create_time` - `update_time` 範例：`display_name, create_time desc`。 |
| `view` | `NotebookExecutionJobView` 選填。NotebookExecutionJob 檢視。預設為 BASIC。 |

## ListNotebookExecutionJobsResponse

\[NotebookService.CreateNotebookExecutionJob\] 的回應訊息

| Fields ||
|---|---|
| `notebook_execution_jobs[]` | `NotebookExecutionJob` 所請求頁面中的 NotebookExecutionJobs 清單。 |
| `next_page_token` | `string` 用於擷取下一頁結果的 token。 傳入 `ListNotebookExecutionJobsRequest.page_token` 以取得該頁面。 |

## ListNotebookRuntimeTemplatesRequest

`NotebookService.ListNotebookRuntimeTemplates` 的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。要列出 NotebookRuntimeTemplate 的位置資源名稱。格式：`projects/{project}/locations/{location}` |
| `filter` | `string` 選填。用於篩選請求結果的運算式。欄位名稱同時支援 snake_case 與 camelCase。 - `notebookRuntimeTemplate` 支援 = 與 !=。 `notebookRuntimeTemplate` 代表 NotebookRuntimeTemplate ID，也就是 NotebookRuntimeTemplate `resource name` 的最後一段。 - `display_name` 支援 = 與 != - `labels` 支援一般對應函式，也就是： - `labels.key=value` - key:value 相等 - \`labels.key:\* or labels:key - key 存在與否 - 含有空格的鍵必須加上引號。 `labels."a key"`. - `notebookRuntimeType` 支援 = 與 !=。 notebookRuntimeType 列舉：\[USER_DEFINED, ONE_CLICK\]. - `machineType` 支援 = 與 !=。 - `acceleratorType` 支援 = 與 !=。 部分範例： - `notebookRuntimeTemplate=notebookRuntimeTemplate123` - `displayName="myDisplayName"` - `labels.myKey="myValue"` - `notebookRuntimeType=USER_DEFINED` - `machineType=e2-standard-4` - `acceleratorType=NVIDIA_TESLA_T4` |
| `page_size` | `int32` 選填。標準清單頁面大小。 |
| `page_token` | `string` 選填。標準清單頁面 token。通常透過前一次 `NotebookService.ListNotebookRuntimeTemplates` 呼叫的 `ListNotebookRuntimeTemplatesResponse.next_page_token` 取得。 |
| `read_mask` | `FieldMask` 選填。指定要讀取哪些欄位的遮罩。 |
| `order_by` | `string` 選填。以逗號分隔的排序欄位清單，依遞增順序排序。在欄位名稱後面加上 "desc" 可改為遞減排序。支援的欄位： - `display_name` - `create_time` - `update_time` 範例：`display_name, create_time desc`。 |

## ListNotebookRuntimeTemplatesResponse

`NotebookService.ListNotebookRuntimeTemplates` 的回應訊息。

| Fields ||
|---|---|
| `notebook_runtime_templates[]` | `NotebookRuntimeTemplate` 所請求頁面中的 NotebookRuntimeTemplate 清單。 |
| `next_page_token` | `string` 用來擷取下一頁結果的 token。請傳遞至 `ListNotebookRuntimeTemplatesRequest.page_token` 以取得該頁。 |

## ListNotebookRuntimesRequest

`NotebookService.ListNotebookRuntimes` 的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。要列出 NotebookRuntimes 的 Location 資源名稱。格式：`projects/{project}/locations/{location}` |
| `filter` | `string` 選填。用於篩選請求結果的運算式。欄位名稱同時支援 snake_case 與 camelCase。 - `notebookRuntime` 支援 = 與 !=。 `notebookRuntime` 代表 NotebookRuntime ID，也就是 NotebookRuntime `resource name` 的最後一段。 - `displayName` 支援 =、!= 與 regex。 - `notebookRuntimeTemplate` 支援 = 與 !=。 `notebookRuntimeTemplate` 代表 NotebookRuntimeTemplate ID，也就是 NotebookRuntimeTemplate `resource name` 的最後一段。 - `healthState` 支援 = 與 !=。 healthState 列舉：\[HEALTHY, UNHEALTHY, HEALTH_STATE_UNSPECIFIED\]. - `runtimeState` 支援 = 與 !=。 runtimeState 列舉：\[RUNTIME_STATE_UNSPECIFIED, RUNNING, BEING_STARTED, BEING_STOPPED, STOPPED, BEING_UPGRADED, ERROR, INVALID\]. - `runtimeUser` 支援 = 與 !=。 - API 版本僅限 UI： `uiState` 支援 = 與 !=。 uiState 列舉：\[UI_RESOURCE_STATE_UNSPECIFIED, UI_RESOURCE_STATE_BEING_CREATED, UI_RESOURCE_STATE_ACTIVE, UI_RESOURCE_STATE_BEING_DELETED, UI_RESOURCE_STATE_CREATION_FAILED\]. - `notebookRuntimeType` 支援 = 與 !=。 notebookRuntimeType 列舉：\[USER_DEFINED, ONE_CLICK\]. - `machineType` 支援 = 與 !=。 - `acceleratorType` 支援 = 與 !=。 部分範例： - `notebookRuntime="notebookRuntime123"` - `displayName="myDisplayName"` 與 `displayName=~"myDisplayNameRegex"` - `notebookRuntimeTemplate="notebookRuntimeTemplate321"` - `healthState=HEALTHY` - `runtimeState=RUNNING` - `runtimeUser="test@google.com"` - `uiState=UI_RESOURCE_STATE_BEING_DELETED` - `notebookRuntimeType=USER_DEFINED` - `machineType=e2-standard-4` - `acceleratorType=NVIDIA_TESLA_T4` |
| `page_size` | `int32` 選填。標準清單頁面大小。 |
| `page_token` | `string` 選填。標準清單頁面 token。通常透過前一次 `NotebookService.ListNotebookRuntimes` 呼叫的 `ListNotebookRuntimesResponse.next_page_token` 取得。 |
| `read_mask` | `FieldMask` 選填。指定要讀取哪些欄位的遮罩。 |
| `order_by` | `string` 選填。以逗號分隔的排序欄位清單，依遞增順序排序。在欄位名稱後面加上 "desc" 可改為遞減排序。支援的欄位： - `display_name` - `create_time` - `update_time` 範例：`display_name, create_time desc`。 |

## ListNotebookRuntimesResponse

`NotebookService.ListNotebookRuntimes` 的回應訊息。

| Fields ||
|---|---|
| `notebook_runtimes[]` | `NotebookRuntime` 所要求頁面中的 NotebookRuntimes 清單。 |
| `next_page_token` | `string` 用來擷取下一頁結果的 token。請傳遞至 `ListNotebookRuntimesRequest.page_token` 以取得該頁。 |

## ListOptimalTrialsRequest

`VizierService.ListOptimalTrials` 的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。最佳 Trial 所屬的 Study 名稱。 |

## ListOptimalTrialsResponse

`VizierService.ListOptimalTrials` 的回應訊息。

| Fields ||
|---|---|
| `optimal_trials[]` | `Trial` 多目標 Study 的 Pareto 最佳 Trial，或單目標 Study 的最佳 Trial。Pareto 最佳的定義可參閱 wiki 頁面。 <https://en.wikipedia.org/wiki/Pareto_efficiency> |

## ListPersistentResourcesRequest

`PersistentResourceService.ListPersistentResources` 的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。要列出 PersistentResources 的 Location 資源名稱。格式：`projects/{project}/locations/{location}` |
| `page_size` | `int32` 選填。標準清單頁面大小。 |
| `page_token` | `string` 選填。 標準清單頁面 token。 通常可透過先前 \[PersistentResourceService.ListPersistentResource\]\[\] 呼叫的 `ListPersistentResourcesResponse.next_page_token` 取得。 |

## ListPersistentResourcesResponse

`PersistentResourceService.ListPersistentResources` 的回應訊息

| Fields ||
|---|---|
| `persistent_resources[]` | `PersistentResource` |
| `next_page_token` | `string` 用於擷取下一頁結果的 token。 傳入 `ListPersistentResourcesRequest.page_token` 以取得該頁面。 |

## ListPipelineJobsRequest

`PipelineService.ListPipelineJobs` 的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。要列出 PipelineJob 的位置資源名稱。格式：`projects/{project}/locations/{location}` |
| `filter` | `string` 列出符合篩選運算式的 PipelineJob。 支援下列欄位： - `pipeline_name`：支援 `=` 與 `!=` 比較。 - `display_name`：支援 `=`、`!=` 比較，以及 `:` 萬用字元。 - `pipeline_job_user_id`：支援 `=`、`!=` 比較，以及 `:` 萬用字元。例如，可透過執行 display_name:\\"\*step\*\\" 檢查 pipeline 的 display_name 是否包含 *step* - `state`：支援 `=` 與 `!=` 比較。 - `create_time`：支援 `=`、`!=`、`<`、`>`、`<=` 與 `>=` 比較。 值必須採用 RFC 3339 格式。 - `update_time`：支援 `=`、`!=`、`<`、`>`、`<=` 及 `>=` 比較。 值必須採用 RFC 3339 格式。 - `end_time`：支援 `=`、`!=`、`<`、`>`、`<=` 與 `>=` 比較。 值必須採用 RFC 3339 格式。 - `labels`：支援鍵值相等與鍵存在。 - `template_uri`：支援 `=`、`!=` 比較，以及 `:` 萬用字元。 - `template_metadata.version`：支援 `=`、`!=` 比較，以及 `:` 萬用字元。 篩選運算式可使用邏輯運算子（`AND` \& `OR`）結合。 例如： `pipeline_name="test" AND create_time>"2020-05-18T13:30:00Z"`。 定義篩選運算式的語法以 <https://google.aip.dev/160> 為基礎。範例： - `create_time>"2021-05-18T00:00:00Z" OR update_time>"2020-05-18T00:00:00Z"` 於 2020-05-18 00:00:00 UTC 之後建立或更新的 PipelineJob。 - `labels.env = "prod"` 標籤 "env" 設為 "prod" 的 PipelineJob。 |
| `page_size` | `int32` 標準清單頁面大小。 |
| `page_token` | `string` 標準清單頁面 token。 通常可透過先前 `PipelineService.ListPipelineJobs` 呼叫的 `ListPipelineJobsResponse.next_page_token` 取得。 |
| `order_by` | `string` 以逗號分隔的排序欄位清單。 預設排序順序為遞增。 在欄位名稱後使用 "desc" 表示遞減排序。 您可以提供多個 order_by 欄位，例如 "create_time desc, end_time"、"end_time, start_time, update_time"。例如，使用 "create_time desc, end_time" 會依 create time 遞減排序結果；若有多個作業具有相同的 create time，則依 end time 遞增排序。若未指定 order_by，則會依預設順序排序，亦即依 create time 遞減。 支援的欄位： - `create_time` - `update_time` - `end_time` - `start_time` |
| `read_mask` | `FieldMask` 指定要讀取哪些欄位的遮罩。 |

## ListPipelineJobsResponse

`PipelineService.ListPipelineJobs` 的回應訊息

| Fields ||
|---|---|
| `pipeline_jobs[]` | `PipelineJob` 所請求頁面中的 PipelineJob 清單。 |
| `next_page_token` | `string` 用來擷取下一頁結果的 token。 傳入 `ListPipelineJobsRequest.page_token` 以取得該頁面。 |

## ListRagCorporaRequest

`VertexRagDataService.ListRagCorpora` 的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。 要從中列出 RagCorpora 的 Location 資源名稱。格式： `projects/{project}/locations/{location}` |
| `page_size` | `int32` 選填。 標準清單頁面大小。最大值為 100。若未指定，將使用預設值 100。 |
| `page_token` | `string` 選填。 標準清單頁面 token。 通常可透過先前 `VertexRagDataService.ListRagCorpora` 呼叫的 `ListRagCorporaResponse.next_page_token` 取得。 |

## ListRagCorporaResponse

`VertexRagDataService.ListRagCorpora` 的回應訊息。

| Fields ||
|---|---|
| `rag_corpora[]` | `RagCorpus` 所請求頁面中的 RagCorpora 清單。 |
| `next_page_token` | `string` 用來擷取下一頁結果的 token。 傳入 `ListRagCorporaRequest.page_token` 以取得該頁面。 |

## ListRagFilesRequest

`VertexRagDataService.ListRagFiles` 的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。 要從中列出 RagFile 的 RagCorpus 資源名稱。 格式：`projects/{project}/locations/{location}/ragCorpora/{rag_corpus}` |
| `page_size` | `int32` 選填。 標準清單頁面大小。最大值為 100。若未指定，將使用預設值 100。 |
| `page_token` | `string` 選填。 標準清單頁面 token。 通常可透過先前 `VertexRagDataService.ListRagFiles` 呼叫的 `ListRagFilesResponse.next_page_token` 取得。 |

## ListRagFilesResponse

`VertexRagDataService.ListRagFiles` 的回應訊息。

| Fields ||
|---|---|
| `rag_files[]` | `RagFile` 所請求頁面中的 RagFiles 清單。 |
| `next_page_token` | `string` 用來擷取下一頁結果的 token。 傳入 `ListRagFilesRequest.page_token` 以取得該頁面。 |

## ListReasoningEnginesRequest

`ReasoningEngineService.ListReasoningEngines` 的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。要列出 ReasoningEngines 的 Location 資源名稱。格式：`projects/{project}/locations/{location}` |
| `filter` | `string` 選填。標準清單篩選器。詳情請參閱 [AIP-160](https://google.aip.dev/160)。 |
| `page_size` | `int32` 選填。標準清單頁面大小。 |
| `page_token` | `string` 選填。標準清單頁面 token。 |

## ListReasoningEnginesResponse

`ReasoningEngineService.ListReasoningEngines` 的回應訊息

| Fields ||
|---|---|
| `reasoning_engines[]` | `ReasoningEngine` 所請求頁面中的 ReasoningEngines 清單。 |
| `next_page_token` | `string` 用來擷取下一頁結果的 token。 傳入 `ListReasoningEnginesRequest.page_token` 以取得該頁面。 |

## ListSandboxEnvironmentSnapshotsRequest

`SandboxEnvironmentService.ListSandboxEnvironmentSnapshots` 的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。 要從中列出沙箱環境的推理引擎資源名稱。 格式：`projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}` |
| `filter` | `string` 選填。標準清單篩選器。詳情請參閱 [AIP-160](https://google.aip.dev/160)。 |
| `page_size` | `int32` 選填。要傳回的 SandboxEnvironmentSnapshot 數量上限。服務傳回的數量可能會少於此值。若未指定，最多傳回 100 個 SandboxEnvironmentSnapshot。超過 100 的值會強制設為 100。 |
| `page_token` | `string` 選填。 從先前 `ListSandboxEnvironmentSnapshots` 呼叫取得的標準清單頁面 token。 請提供此值以擷取後續頁面。 |

## ListSandboxEnvironmentSnapshotsResponse

`SandboxEnvironmentService.ListSandboxEnvironmentSnapshots` 的回應訊息。

| Fields ||
|---|---|
| `sandbox_environment_snapshots[]` | `SandboxEnvironmentSnapshot` 符合請求的 SandboxEnvironmentSnapshots。 |
| `next_page_token` | `string` 可傳送為 `ListSandboxEnvironmentSnapshotsRequest.page_token` 以取得下一頁的 token。 缺少此欄位表示沒有後續頁面。 |

## ListSandboxEnvironmentTemplatesRequest

`SandboxEnvironmentService.ListSandboxEnvironmentTemplates` 的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。 要從中列出沙箱環境範本的推理引擎資源名稱。 格式：`projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}` |
| `filter` | `string` 選填。標準清單篩選器。詳情請參閱 [AIP-160](https://google.aip.dev/160)。 |
| `page_size` | `int32` 選填。 要傳回的 SandboxEnvironmentTemplate 數量上限。服務傳回的數量可能會少於此值。若未指定，最多傳回 100 個 SandboxEnvironmentTemplate。 |
| `page_token` | `string` 選填。 從先前 `ListSandboxEnvironmentTemplates` 呼叫取得的標準清單頁面 token。 請提供此值以擷取後續頁面。 |

## ListSandboxEnvironmentTemplatesResponse

`SandboxEnvironmentService.ListSandboxEnvironmentTemplates` 的回應訊息。

| Fields ||
|---|---|
| `sandbox_environment_templates[]` | `SandboxEnvironmentTemplate` 符合請求的 SandboxEnvironmentTemplates。 |
| `next_page_token` | `string` 可傳送為 `ListSandboxEnvironmentTemplatesRequest.page_token` 以取得下一頁的 token。 缺少此欄位表示沒有後續頁面。 |

## ListSandboxEnvironmentsRequest

`SandboxEnvironmentService.ListSandboxEnvironments` 的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。 要從中列出沙箱環境的推理引擎資源名稱。 格式：`projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}` |
| `filter` | `string` 選填。標準清單篩選器。詳情請參閱 [AIP-160](https://google.aip.dev/160)。 |
| `page_size` | `int32` 選填。要傳回的 SandboxEnvironments 數量上限。服務傳回的數量可能會少於此值。若未指定，最多傳回 100 個 SandboxEnvironments。 |
| `page_token` | `string` 選填。 從先前 `ListSandboxEnvironments` 呼叫取得的標準清單頁面 token。 請提供此值以擷取後續頁面。 |

## ListSandboxEnvironmentsResponse

`SandboxEnvironmentService.ListSandboxEnvironments` 的回應訊息。

| Fields ||
|---|---|
| `sandbox_environments[]` | `SandboxEnvironment` 符合請求的 SandboxEnvironments。 |
| `next_page_token` | `string` 可傳送為 `ListSandboxEnvironmentsRequest.page_token` 以取得下一頁的 token。 缺少此欄位表示沒有後續頁面。 |

## ListSavedQueriesRequest

`DatasetService.ListSavedQueries` 的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。要列出已儲存查詢的 Dataset 資源名稱。格式：`projects/{project}/locations/{location}/datasets/{dataset}` |
| `filter` | `string` 標準清單篩選條件。 |
| `page_size` | `int32` 標準清單頁面大小。 |
| `page_token` | `string` 標準清單頁面 token。 |
| `read_mask` | `FieldMask` 指定要讀取哪些欄位的遮罩。 |
| `order_by` | `string` 一份以逗號分隔的欄位清單，用於指定排序方式，依遞增順序排序。在欄位名稱後加上「desc」表示遞減排序。 |

## ListSavedQueriesResponse

`DatasetService.ListSavedQueries` 的回應訊息。

| Fields ||
|---|---|
| `saved_queries[]` | `SavedQuery` 符合請求中指定篩選條件的已儲存查詢清單。 |
| `next_page_token` | `string` 標準清單下一頁 token。 |

## ListSchedulesRequest

`ScheduleService.ListSchedules` 的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。要列出 Schedule 的位置的資源名稱。格式：`projects/{project}/locations/{location}` |
| `filter` | `string` 列出符合篩選運算式的排程。支援下列欄位：- `display_name`：支援 `=`、`!=` 比較與 `:` 萬用字元。- `state`：支援 `=` 與 `!=` 比較。- `request`：支援檢查是否存在。（例如 `create_pipeline_job_request:*` --\> 排程具有 create_pipeline_job_request）。- `create_time`：支援 `=`、`!=`、`<`、`>`、`<=`、`>=` 比較。值必須為 RFC 3339 格式。- `start_time`：支援 `=`、`!=`、`<`、`>`、`<=`、`>=` 比較。值必須為 RFC 3339 格式。- `end_time`：支援 `=`、`!=`、`<`、`>`、`<=`、`>=` 比較與 `:*` 存在檢查。值必須為 RFC 3339 格式。- `next_run_time`：支援 `=`、`!=`、`<`、`>`、`<=`、`>=` 比較。值必須為 RFC 3339 格式。篩選運算式可使用邏輯運算子（`NOT`、`AND` \& `OR`）。定義篩選運算式的語法以 <https://google.aip.dev/160>。範例：- `state="ACTIVE" AND display_name:"my_schedule_*"` - `NOT display_name="my_schedule"` - `create_time>"2021-05-18T00:00:00Z"` - `end_time>"2021-05-18T00:00:00Z" OR NOT end_time:*` - `create_pipeline_job_request:*` |
| `page_size` | `int32` 標準清單頁面大小。若未指定，預設為 100。 |
| `page_token` | `string` 標準清單頁面 token。 通常可透過先前 `ScheduleService.ListSchedules` 呼叫的 `ListSchedulesResponse.next_page_token` 取得。 |
| `order_by` | `string` 以逗號分隔的欄位清單，用於排序。預設排序順序為遞增順序。在欄位名稱後加上 "desc" 可改為遞減排序。可以提供多個 order_by 欄位。例如，使用 "create_time desc, end_time" 會先依建立時間遞減排序結果，如果有多個排程具有相同的建立時間，再依結束時間遞增排序。如果未指定 order_by，預設會以 create_time 遞減排序。支援的欄位：- `create_time` - `start_time` - `end_time` - `next_run_time` |

## ListSchedulesResponse

`ScheduleService.ListSchedules` 的回應訊息。

| Fields ||
|---|---|
| `schedules[]` | `Schedule` 所要求頁面中的 Schedule 清單。 |
| `next_page_token` | `string` 用來擷取下一頁結果的 token。 傳入 `ListSchedulesRequest.page_token` 以取得該頁面。 |

## ListSemanticGovernancePoliciesRequest

SemanticGovernancePolicyService.ListSemanticGovernancePolicies 的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。要列出 SemanticGovernancePolicy 的 Location 資源名稱。格式：`projects/{project}/locations/{location}` |
| `page_size` | `int32` 選填。清單頁面大小。若為零，則使用預設頁面大小 10。 |
| `page_token` | `string` 選填。標準清單頁面 token。 |

## ListSemanticGovernancePoliciesResponse

SemanticGovernancePolicyService.ListSemanticGovernancePolicies 的回應訊息。

| Fields ||
|---|---|
| `semantic_governance_policies[]` | `SemanticGovernancePolicy` SemanticGovernancePolicies 的清單。 |
| `next_page_token` | `string` 用來擷取下一頁結果的 token。 傳入 `ListSemanticGovernancePoliciesRequest.page_token` 以取得該頁面。 |

## ListServingProfilesRequest

`ServingProfileService.ListServingProfiles` 的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。要列出 ServingProfiles 的 Location 資源名稱。格式：`projects/{project}/locations/{location}` |
| `page_size` | `int32` 選填。標準清單頁面大小。若未指定，最多會傳回 100 個 ServingProfiles。最大值為 1000；超過 1000 的值會強制調整為 1000。 |
| `page_token` | `string` 選填。標準清單頁面 token。 |

## ListServingProfilesResponse

`ServingProfileService.ListServingProfiles` 的回應訊息。

| Fields ||
|---|---|
| `serving_profiles[]` | `ServingProfile` 僅供輸出。ServingProfiles 的清單。 |
| `next_page_token` | `string` 僅供輸出。用來擷取下一頁結果的 token。 |

## ListSessionsRequest

`SessionService.ListSessions` 的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。 要從中列出工作階段的位置資源名稱。 格式：`projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}` |
| `page_size` | `int32` 選填。要傳回的工作階段數量上限。服務傳回的數量可能少於此值。若未指定，預設頁面大小為 100。超過 100 的值會以 100 為上限。 |
| `page_token` | `string` 選填。 從先前清單 `SessionService.ListSessions` 呼叫傳回的 `next_page_token` 值。 |
| `filter` | `string` 選填。 標準清單篩選條件。 支援的欄位： \* `display_name` \* `user_id` \* `labels` 範例： `display_name="abc"`、`user_id="123"`、`labels.key="value"`。 |
| `order_by` | `string` 選填。 以逗號分隔的排序欄位清單，依遞增順序排序。 在欄位名稱後使用 "desc" 表示遞減排序。 支援的欄位： \* `create_time` \* `update_time` 範例： `create_time desc`。 |

## ListSessionsResponse

`SessionService.ListSessions` 的回應訊息。

| Fields ||
|---|---|
| `sessions[]` | `Session` 符合請求的工作階段。 |
| `next_page_token` | `string` 可傳送為 `ListSessionsRequest.page_token` 以取得下一頁的 token。 缺少此欄位表示沒有後續頁面。 |

## ListSpecialistPoolsRequest

`SpecialistPoolService.ListSpecialistPools` 的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。SpecialistPool 父項資源的名稱。格式：`projects/{project}/locations/{location}` |
| `page_size` | `int32` 標準清單頁面大小。 |
| `page_token` | `string` 標準清單頁面 token。 通常可透過先前 `SpecialistPoolService.ListSpecialistPools` 呼叫的 `ListSpecialistPoolsResponse.next_page_token` 取得。 若為空，則傳回第一頁。 |
| `read_mask` | `FieldMask` 指定要讀取哪些欄位的遮罩。FieldMask 代表一組 |

## ListSpecialistPoolsResponse

`SpecialistPoolService.ListSpecialistPools` 的回應訊息。

| Fields ||
|---|---|
| `specialist_pools[]` | `SpecialistPool` 符合請求中指定篩選條件的 SpecialistPool 清單。 |
| `next_page_token` | `string` 標準清單下一頁 token。 |

## ListStudiesRequest

`VizierService.ListStudies` 的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。要列出研究來源的 Location 資源名稱。格式：`projects/{project}/locations/{location}` |
| `page_token` | `string` 選填。用來要求下一頁結果的頁面 token。若未指定，則沒有後續頁面。 |
| `page_size` | `int32` 選填。每「頁」結果最多傳回的研究數量。若未指定，服務會選擇適當的預設值。 |

## ListStudiesResponse

`VizierService.ListStudies` 的回應訊息。

| Fields ||
|---|---|
| `studies[]` | `Study` 與專案相關聯的研究。 |
| `next_page_token` | `string` 將此 token 作為後續呼叫之請求的 `page_token` 欄位傳入。 若省略此欄位，則沒有後續頁面。 |

## ListTensorboardExperimentsRequest

`TensorboardService.ListTensorboardExperiments` 的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。要列出 TensorboardExperiments 的 Tensorboard 資源名稱。格式：`projects/{project}/locations/{location}/tensorboards/{tensorboard}` |
| `filter` | `string` 列出符合篩選器運算式的 TensorboardExperiments。 |
| `page_size` | `int32` 要傳回的 TensorboardExperiments 數量上限。服務傳回的數量可能少於此值。若未指定，最多傳回 50 個 TensorboardExperiments。最大值為 1000；超過 1000 的值會被強制設為 1000。 |
| `page_token` | `string` 從先前 `TensorboardService.ListTensorboardExperiments` 呼叫取得的頁面 token。 請提供此值以擷取後續頁面。 進行分頁時，提供給 `TensorboardService.ListTensorboardExperiments` 的所有其他參數必須與提供該頁面 token 的呼叫相符。 |
| `order_by` | `string` 用來排序清單的欄位。 |
| `read_mask` | `FieldMask` 指定要讀取哪些欄位的遮罩。 |

## ListTensorboardExperimentsResponse

`TensorboardService.ListTensorboardExperiments` 的回應訊息。

| Fields ||
|---|---|
| `tensorboard_experiments[]` | `TensorboardExperiment` 符合請求的 TensorboardExperiments。 |
| `next_page_token` | `string` 可傳送為 `ListTensorboardExperimentsRequest.page_token` 以取得下一頁的 token。 若省略此欄位，則沒有後續頁面。 |

## ListTensorboardRunsRequest

`TensorboardService.ListTensorboardRuns` 的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。要列出 TensorboardRuns 的 TensorboardExperiment 資源名稱。格式：`projects/{project}/locations/{location}/tensorboards/{tensorboard}/experiments/{experiment}` |
| `filter` | `string` 列出符合篩選器運算式的 TensorboardRun。 |
| `page_size` | `int32` 要傳回的 TensorboardRun 數量上限。服務傳回的數量可能少於此值。若未指定，最多傳回 50 個 TensorboardRun。最大值為 1000；超過 1000 的值會被強制設為 1000。 |
| `page_token` | `string` 從先前 `TensorboardService.ListTensorboardRuns` 呼叫取得的頁面 token。 請提供此值以擷取後續頁面。 進行分頁時，提供給 `TensorboardService.ListTensorboardRuns` 的所有其他參數必須與提供該頁面 token 的呼叫相符。 |
| `order_by` | `string` 用來排序清單的欄位。 |
| `read_mask` | `FieldMask` 指定要讀取哪些欄位的遮罩。 |

## ListTensorboardRunsResponse

`TensorboardService.ListTensorboardRuns` 的回應訊息。

| Fields ||
|---|---|
| `tensorboard_runs[]` | `TensorboardRun` 符合請求的 TensorboardRun。 |
| `next_page_token` | `string` 可傳送為 `ListTensorboardRunsRequest.page_token` 以取得下一頁的 token。 若省略此欄位，則沒有後續頁面。 |

## ListTensorboardTimeSeriesRequest

`TensorboardService.ListTensorboardTimeSeries` 的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。要列出 TensorboardTimeSeries 的 TensorboardRun 資源名稱。格式：`projects/{project}/locations/{location}/tensorboards/{tensorboard}/experiments/{experiment}/runs/{run}` |
| `filter` | `string` 列出符合篩選器運算式的 TensorboardTimeSeries。 |
| `page_size` | `int32` 要傳回的 TensorboardTimeSeries 數量上限。服務傳回的數量可能少於此值。若未指定，最多會傳回 50 個 TensorboardTimeSeries。最大值為 1000；超過 1000 的值會強制設為 1000。 |
| `page_token` | `string` 從先前 `TensorboardService.ListTensorboardTimeSeries` 呼叫取得的頁面 token。 請提供此值以擷取後續頁面。 進行分頁時，提供給 `TensorboardService.ListTensorboardTimeSeries` 的所有其他參數必須與提供該頁面 token 的呼叫相符。 |
| `order_by` | `string` 用來排序清單的欄位。 |
| `read_mask` | `FieldMask` 指定要讀取哪些欄位的遮罩。 |

## ListTensorboardTimeSeriesResponse

`TensorboardService.ListTensorboardTimeSeries` 的回應訊息。

| Fields ||
|---|---|
| `tensorboard_time_series[]` | `TensorboardTimeSeries` 符合請求的 TensorboardTimeSeries。 |
| `next_page_token` | `string` 可傳送為 `ListTensorboardTimeSeriesRequest.page_token` 以取得下一頁的 token。 若省略此欄位，則沒有後續頁面。 |

## ListTensorboardsRequest

`TensorboardService.ListTensorboards` 的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。要列出 Tensorboard 的位置資源名稱。格式：`projects/{project}/locations/{location}` |
| `filter` | `string` 列出符合篩選器運算式的 Tensorboard。 |
| `page_size` | `int32` 要傳回的 Tensorboard 數量上限。服務傳回的數量可能會少於這個值。若未指定，最多傳回 100 個 Tensorboard。最大值為 100；超過 100 的值會強制轉換為 100。 |
| `page_token` | `string` 從先前 `TensorboardService.ListTensorboards` 呼叫取得的頁面 token。 請提供此值以擷取後續頁面。 進行分頁時，提供給 `TensorboardService.ListTensorboards` 的所有其他參數必須與提供該頁面 token 的呼叫相符。 |
| `order_by` | `string` 用來排序清單的欄位。 |
| `read_mask` | `FieldMask` 指定要讀取哪些欄位的遮罩。 |

## ListTensorboardsResponse

`TensorboardService.ListTensorboards` 的回應訊息。

| Fields ||
|---|---|
| `tensorboards[]` | `Tensorboard` 符合請求的 Tensorboard。 |
| `next_page_token` | `string` 可傳送為 `ListTensorboardsRequest.page_token` 以取得下一頁的 token。 若省略此欄位，則沒有後續頁面。 |

## ListTrainingPipelinesRequest

`PipelineService.ListTrainingPipelines` 的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。要列出 TrainingPipelines 的 Location 資源名稱。格式：`projects/{project}/locations/{location}` |
| `filter` | `string` 標準清單篩選條件。 支援的欄位： - `display_name` 支援 `=`、`!=` 比較，以及 `:` 萬用字元。 - `state` 支援 `=`、`!=` 比較。 - `training_task_definition` `=`、`!=` 比較，以及 `:` 萬用字元。 - `create_time` 支援 `=`、`!=`、`<`、`<=`、`>`、`>=` 比較。 `create_time` 必須採用 RFC 3339 格式。 - `labels` 支援一般 map 函式，亦即： `labels.key=value` - 鍵:值相等 \`labels.key:\* - key existence 使用篩選條件的部分範例如下： - `state="PIPELINE_STATE_SUCCEEDED" AND display_name:"my_pipeline_*"` - `state!="PIPELINE_STATE_FAILED" OR display_name="my_pipeline"` - `NOT display_name="my_pipeline"` - `create_time>"2021-05-18T00:00:00Z"` - `training_task_definition:"*automl_text_classification*"` |
| `page_size` | `int32` 標準清單頁面大小。 |
| `page_token` | `string` 標準清單頁面 token。 通常可透過先前 `PipelineService.ListTrainingPipelines` 呼叫的 `ListTrainingPipelinesResponse.next_page_token` 取得。 |
| `read_mask` | `FieldMask` 指定要讀取哪些欄位的遮罩。 |

## ListTrainingPipelinesResponse

`PipelineService.ListTrainingPipelines` 的回應訊息

| Fields ||
|---|---|
| `training_pipelines[]` | `TrainingPipeline` 所請求頁面中的 TrainingPipelines 清單。 |
| `next_page_token` | `string` 用來擷取下一頁結果的 token。 傳入 `ListTrainingPipelinesRequest.page_token` 以取得該頁面。 |

## ListTrialsRequest

`VizierService.ListTrials` 的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。要列出 Trial 的 Study 資源名稱。格式：`projects/{project}/locations/{location}/studies/{study}` |
| `page_token` | `string` 選填。用來要求下一頁結果的頁面 token。若未指定，則沒有後續頁面。 |
| `page_size` | `int32` 選填。每「頁」結果要擷取的 Trial 數量。若未指定，服務會選擇適當的預設值。 |

## ListTrialsResponse

`VizierService.ListTrials` 的回應訊息。

| Fields ||
|---|---|
| `trials[]` | `Trial` 與 Study 相關聯的 Trial。 |
| `next_page_token` | `string` 將此 token 作為後續呼叫之請求的 `page_token` 欄位傳入。 若省略此欄位，則沒有後續頁面。 |

## ListTuningJobsRequest

`GenAiTuningService.ListTuningJobs` 的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。要列出微調工作的位置的資源名稱。格式：`projects/{project}/locations/{location}` |
| `filter` | `string` 選填。標準清單篩選條件。 |
| `page_size` | `int32` 選填。標準清單頁面大小。 |
| `page_token` | `string` 選填。 標準清單頁面 token。 通常可從先前 `GenAiTuningService.ListTuningJobs` 呼叫的 `ListTuningJobsResponse.next_page_token` 取得。 |

## ListTuningJobsResponse

`GenAiTuningService.ListTuningJobs` 的回應訊息。

| Fields ||
|---|---|
| `tuning_jobs[]` | `TuningJob` 符合請求的微調工作。 |
| `next_page_token` | `string` 用來擷取下一頁結果的 token。 在後續的 \[GenAiTuningService.ListTuningJobs\] 呼叫中傳入此 token，以擷取下一頁的結果。 |

## LogprobsResult

模型生成的 token 的對數機率。

可用於瞭解模型對其預測的信心，以及進行除錯。例如，您可以使用對數機率來識別模型做出較無信心預測的時機，或探索模型曾考慮的替代回應。對數機率偏低也可能表示模型正在「產生幻覺」或生成事實不正確的資訊。

| Fields ||
|---|---|
| `top_candidates[]` | `TopCandidates` 每個解碼步驟中排名最高的候選 token 清單。此清單的長度等於解碼步驟的總數。 |
| `chosen_candidates[]` | `Candidate` 每個解碼步驟中所選候選 token 的清單。此清單的長度等於解碼步驟的總數。請注意，所選候選可能不在 `top_candidates`. |

## Candidate

單一 token 及其相關的對數機率。

| Fields ||
|---|---|
| `token` | `string` token 的字串表示法。 |
| `token_id` | `int32` token 的數值 ID。雖然 `token` 欄位提供該 token 的字串表示法，該 `token_id` 是模型內部使用的數值表示法。這對想要根據模型詞彙表建置自訂邏輯的開發人員很有用。 |
| `log_probability` | `float` 此 token 的對數機率。數值越高，表示模型對此 token 越有信心。對數機率可用於評估不同 token 的相對可能性，以及識別模型不確定的時機。 |

## TopCandidates

每個解碼步驟中排名最高的候選 token 及其對數機率清單。可用於查看模型還考慮了哪些其他 token。

| Fields ||
|---|---|
| `candidates[]` | `Candidate` 候選 token 清單，依對數機率遞減排序。 |

## LookupStudyRequest

`VizierService.LookupStudy` 的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。要取得研究來源的 Location 資源名稱。格式：`projects/{project}/locations/{location}` |
| `display_name` | `string` 必填。研究的使用者定義顯示名稱 |

## LustreMount

代表 Lustre 檔案系統的掛接設定。

| Fields ||
|---|---|
| `instance_ip` | `string` 必填。Lustre 執行個體的 IP 位址。 |
| `volume_handle` | `string` 必填。Lustre 磁碟區的唯一識別碼。 |
| `filesystem` | `string` 必填。Lustre 檔案系統的名稱。 |
| `mount_point` | `string` 必填。目的地掛接路徑。Lustre 檔案系統會為使用者掛接在 /mnt/lustre/ 下。 |

## MachineSpec

單一機器的規格。

| Fields ||
|---|---|
| `machine_type` | `string` 不可變更。 機器的類型。 請參閱[預測支援的機型清單](https://cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/configure-compute#machine-types) 請參閱[自訂訓練支援的機型清單](https://cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/configure-compute#machine-types)。對 `DeployedModel` 而言，此欄位為選填，預設值為 `n1-standard-2`。 對 `BatchPredictionJob` 而言，或作為 `WorkerPoolSpec` 的一部分時，此欄位為必填。 |
| `accelerator_type` | `AcceleratorType` 不可變更。可依 `accelerator_count` 附加至機器的加速器類型。 |
| `accelerator_count` | `int32` 要附加至機器的加速器數量。 對於[加速器最佳化機型](https://cloud.google.com/compute/docs/accelerator-optimized-machines)，對於具有 N 個 GPU 的機器，可將 accelerator_count 設為 1 到 N。 如果 accelerator_count 小於或等於 N / 2，Agent Platform 會將模型的副本共同排程到同一部 VM 上，以節省成本。 例如，如果機型是 a3-highgpu-8g（具有 8 個 H100 GPU），可以將 accelerator_count 設為 1 到 8。 如果 accelerator_count 為 1、2、3 或 4，Agent Platform 會將模型的 8、4、2 或 2 個副本共同排程到同一部 VM 上，以節省成本。 共同排程時，VM 上的 CPU、記憶體與儲存空間會分配給 VM 上的副本。 例如，可以預期一個要求在 8 GPU VM 中使用 2 個 GPU 的共同排程副本，會取得該 VM 的 25% CPU、記憶體與儲存空間。 請注意，此功能與 \[multihost_gpu_node_count\]\[\] 不相容。 設定 multihost_gpu_node_count 時，不會啟用共同排程。 |
| `gpu_partition_size` | `string` 選填。不可變更。Nvidia GPU 分割區大小。指定時，要求的加速器會分割成較小的 GPU 分割區。舉例來說，如果要求 8 個 NVIDIA A100 GPU 單元，且 gpu_partition_size="1g.10gb"，服務會建立 8 \* 7 = 56 個已分割的 MIG 執行個體。分割區大小必須是要求的加速器支援的值。如需可用的分割區大小，請參閱 [Nvidia GPU Partitioning](https://cloud.google.com/kubernetes-engine/docs/how-to/gpus-multi#multi-instance_gpu_partitions)。如果已設定，accelerator_count 應設為 1。 |
| `tpu_topology` | `string` 不可變更。TPU 的拓撲。對應於 GKE 提供的 TPU 拓撲。（範例：tpu_topology: "2x2x1"）。 |
| `reservation_affinity` | `ReservationAffinity` 選填。不可變更。控制此資源集區如何使用預留資源的設定。 |

## ManualBatchTuningParameters

手動批次調整參數。

| Fields ||
|---|---|
| `batch_size` | `int32` 不可變更。每次批次提供給機器副本的記錄（例如執行個體）數量。設定此參數時應考量機器類型與單一記錄的大小；較高的值可加快批次作業的執行速度，但過高的值會導致整個批次無法放入機器的記憶體，進而使整個作業失敗。預設值為 64。 |

## Measurement

表示 Trial 的 Measurement 的訊息。Measurement 包含使用建議的超參數值執行 Trial 後取得的 Metrics。

| Fields ||
|---|---|
| `elapsed_duration` | `Duration` 僅供輸出。 Trial 在此量測結果時點已執行的時間。 |
| `step_count` | `int64` 僅供輸出。機器學習模型已訓練的步數。不得為負數。 |
| `metrics[]` | `Metric` 僅供輸出。使用建議的 Parameter 值評估目標函式後取得的指標清單。 |

## Metric

表示量測結果中某個指標的訊息。

| Fields ||
|---|---|
| `metric_id` | `string` 僅供輸出。 指標的 ID。 指標應定義於 `StudySpec's Metrics` 中。 |
| `value` | `double` 僅供輸出。此指標的值。 |

## MergeVersionAliasesRequest

`ModelService.MergeVersionAliases` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。 要合併別名的模型版本名稱，且須明確包含版本 ID。 範例：`projects/{project}/locations/{location}/models/{model}@1234` |
| `version_aliases[]` | `string` 必填。 要合併的版本別名集合。 別名最多 128 個字元，且須符合 `[a-z][a-zA-Z0-9-]{0,126}[a-z-0-9]`。 在別名加上 `-` 前置字元，表示從版本中移除該別名。`-` 不計入 128 個字元。 範例：`-golden` 表示從版本中移除 `golden` 別名。 別名沒有順序性，這表示 1) 從 GetModel API 傳回的別名，順序可能與此 MergeVersionAliases API 不完全相同。2) 不建議在請求中新增及刪除同一個別名，這 2 個操作會互相抵銷。 |

## Metadata

區塊的中繼資料。

| Fields ||
|---|---|
| `attributes` | `map<string, bytes>` 選填。附加至資料的屬性。鍵具有語意慣例，屬性的取用者應知道如何根據鍵將值位元組還原序列化。 |

## MetadataSchema

一般 MetadataSchema 的執行個體。

| Fields ||
|---|---|
| `name` | `string` 僅供輸出。MetadataSchema 的資源名稱。 |
| `schema_version` | `string` MetadataSchema 的版本。版本的格式必須符合下列正規表示式：`^[0-9]+[.][0-9]+[.][0-9]+$`，如此便可排序／比較不同版本。範例：1.0.0、1.0.1 等。 |
| `schema` | `string` 必填。 MetadataSchema 的原始 YAML 字串表示法。 \[MetadataSchema.version\] 與 \[MetadataSchema.schema\] 中由 `title` 提供的結構定義名稱，其組合在 MetadataStore 內必須唯一。 此結構描述定義為 OpenAPI 3.0.2 [MetadataSchema 物件](https://github.com/OAI/OpenAPI-Specification/blob/master/versions/3.0.2.md#schemaObject) |
| `schema_type` | `MetadataSchemaType` MetadataSchema 的類型。這是一個屬性，用於識別哪些中繼資料類型會使用此 MetadataSchema。 |
| `create_time` | `Timestamp` 僅供輸出。 此 MetadataSchema 的建立時間戳記。 |
| `description` | `string` Metadata Schema 的說明 |

## MetadataSchemaType

描述 MetadataSchema 的類型。

| Enums ||
|---|---|
| `METADATA_SCHEMA_TYPE_UNSPECIFIED` | MetadataSchema 的未指定類型。 |
| `ARTIFACT_TYPE` | 表示 MetadataSchema 將由 Artifact 使用的類型。 |
| `EXECUTION_TYPE` | 表示 MetadataSchema 將由 Execution 使用的類型。 |
| `CONTEXT_TYPE` | 表示 MetadataSchema 將由 Context 使用的狀態。 |

## MetadataStore

MetadataStore 的執行個體。包含一組可查詢的中繼資料。

| Fields ||
|---|---|
| `name` | `string` 僅供輸出。MetadataStore 執行個體的資源名稱。 |
| `create_time` | `Timestamp` 僅供輸出。 此 MetadataStore 的建立時間戳記。 |
| `update_time` | `Timestamp` 僅供輸出。 此 MetadataStore 的最後更新時間戳記。 |
| `encryption_spec` | `EncryptionSpec` Metadata Store 的客戶管理加密金鑰規格。 若有設定，此 Metadata Store 及其所有子資源都會使用此金鑰保護。 |
| `description` | `string` MetadataStore 的說明。 |
| `state` | `MetadataStoreState` 僅供輸出。 MetadataStore 的狀態資訊。 |
| `dataplex_config` | `DataplexConfig` 選填。Dataplex 整合設定。 |

## DataplexConfig

代表 Dataplex 整合設定。

| Fields ||
|---|---|
| `enabled_pipelines_lineage` | `bool` 選填。 是否為 Vertex Pipelines 啟用 Data Lineage 同步。 |

## MetadataStoreState

代表 MetadataStore 的狀態資訊。

| Fields ||
|---|---|
| `disk_utilization_bytes` | `int64` MetadataStore 的磁碟使用量（以位元組計）。 |

## Metric

用於執行評估的指標。

| Fields ||
|---|---|
| `aggregation_metrics[]` | `AggregationMetric` 選填。要使用的彙總指標。 |
| Union field `metric_spec`。指標的規格。 它會是預先定義的指標，或內嵌的指標規格。 `metric_spec` 只能是下列其中之一： ||
| `predefined_metric_spec` | `PredefinedMetricSpec` 預先定義指標的規格。 |
| `computation_based_metric_spec` | `ComputationBasedMetricSpec` 以運算為基礎之指標的規格。 |
| `llm_based_metric_spec` | `LLMBasedMetricSpec` 以 LLM 為基礎之指標的規格。 |
| `pointwise_metric_spec` | `PointwiseMetricSpec` 逐點指標的規格。 |
| `pairwise_metric_spec` | `PairwiseMetricSpec` 成對指標的規格。 |
| `exact_match_spec` | `ExactMatchSpec` 完全比對指標的規格。 |
| `bleu_spec` | `BleuSpec` BLEU 指標的規格。 |
| `rouge_spec` | `RougeSpec` ROUGE 指標的規格。 |

## AggregationMetric

由 `EvaluationService.EvaluateDataset` 支援的評估結果之各指標統計資料。

| Enums ||
|---|---|
| `AGGREGATION_METRIC_UNSPECIFIED` | 未指定的聚合指標。 |
| `AVERAGE` | 平均聚合指標。不支援 Pairwise 指標。 |
| `MODE` | 眾數聚合指標。 |
| `STANDARD_DEVIATION` | 標準差聚合指標。不支援 Pairwise 指標。 |
| `VARIANCE` | 變異數聚合指標。不支援 Pairwise 指標。 |
| `MINIMUM` | 最小值聚合指標。不支援 Pairwise 指標。 |
| `MAXIMUM` | 最大值聚合指標。不支援 Pairwise 指標。 |
| `MEDIAN` | 中位數聚合指標。不支援 Pairwise 指標。 |
| `PERCENTILE_P90` | 第 90 百分位數聚合指標。不支援 Pairwise 指標。 |
| `PERCENTILE_P95` | 第 95 百分位數聚合指標。不支援 Pairwise 指標。 |
| `PERCENTILE_P99` | 第 99 百分位數聚合指標。不支援 Pairwise 指標。 |

## MetricResult

單一執行個體上單一指標的結果。

| Fields ||
|---|---|
| `score` | `float` 僅供輸出。 該指標的分數。請參閱各指標的文件，了解分數的含義。 |
| `explanation` | `string` 僅供輸出。 指標結果的說明。 |
| `error` | `Status` 僅供輸出。 指標結果的錯誤狀態。 |

## MetricxInput

MetricX 指標的輸入。

| Fields ||
|---|---|
| `metric_spec` | `MetricxSpec` 必填。 Metricx 指標的規格。 |
| `instance` | `MetricxInstance` 必填。 Metricx 執行個體。 |

## MetricxInstance

MetricX 執行個體的規格——用於評估的欄位取決於 MetricX 版本。

| Fields ||
|---|---|
| `prediction` | `string` 必填。 受評模型的輸出。 |
| `reference` | `string` 選填。 用來與預測結果比較的標準答案。 |
| `source` | `string` 選填。 原始語言的來源文字。 |

## MetricxResult

MetricX 結果的規格——使用規格中指定的版本，計算指定執行個體的 MetricX 分數。

| Fields ||
|---|---|
| `score` | `float` 僅供輸出。MetricX 分數。範圍取決於版本。 |

## MetricxSpec

MetricX 指標的規格。

| Fields ||
|---|---|
| `source_language` | `string` 選填。 BCP-47 格式的來源語言。 |
| `target_language` | `string` 選填。 BCP-47 格式的目標語言。涵蓋預測結果與參照。 |
| `version` | `MetricxVersion` 必填。 要用於評估的版本。 |

## MetricxVersion

MetricX 版本選項。

| Enums ||
|---|---|
| `METRICX_VERSION_UNSPECIFIED` | MetricX 版本未指定。 |
| `METRICX_24_REF` | MetricX 2024 (2.6)，適用於翻譯＋參照（reference-based）。 |
| `METRICX_24_SRC` | MetricX 2024 (2.6)，適用於翻譯＋來源（QE）。 |
| `METRICX_24_SRC_REF` | MetricX 2024 (2.6)，適用於翻譯＋來源＋參照（source-reference-combined）。 |

## MigratableResource

代表一個存在於 automl.googleapis.com、datalabeling.googleapis.com 或 ml.googleapis.com 的資源。

| Fields ||
|---|---|
| `last_migrate_time` | `Timestamp` 僅供輸出。 此 MigratableResource 上次遷移嘗試的開始時間戳記。 若此 MigratableResource 沒有遷移嘗試，則不會設定。 |
| `last_update_time` | `Timestamp` 僅供輸出。 此 MigratableResource 的最後更新時間戳記。 |
| Union field `resource`。`resource` 只能是下列其中之一： ||
| `ml_engine_model_version` | `MlEngineModelVersion` 僅供輸出。 代表 ml.googleapis.com 中的一個 Version。 |
| `automl_model` | `AutomlModel` 僅供輸出。代表 automl.googleapis.com 中的一個 Model。 |
| `automl_dataset` | `AutomlDataset` 僅供輸出。代表 automl.googleapis.com 中的一個 Dataset。 |
| `data_labeling_dataset (deprecated)` | `DataLabelingDataset` > [!WARNING] > 此項目已淘汰！ 僅供輸出。 已淘汰：不再支援 Data Labeling Dataset 遷移。 代表 datalabeling.googleapis.com 中的一個 Dataset。 |

## AutomlDataset

代表 automl.googleapis.com 中的一個 Dataset。

| Fields ||
|---|---|
| `dataset` | `string` AutoML Dataset 的完整資源名稱。格式：`projects/{project}/locations/{location}/datasets/{dataset}`。 |
| `dataset_display_name` | `string` Dataset 在 automl.googleapis.com 中的顯示名稱。 |

## AutomlModel

代表 automl.googleapis.com 中的一個 Model。

| Fields ||
|---|---|
| `model` | `string` AutoML Model 的完整資源名稱。格式：`projects/{project}/locations/{location}/models/{model}`。 |
| `model_display_name` | `string` Model 在 automl.googleapis.com 中的顯示名稱。 |

## DataLabelingDataset

代表 datalabeling.googleapis.com 中的一個 Dataset。

| Fields ||
|---|---|
| `dataset` | `string` 資料標註 Dataset 的完整資源名稱。格式：`projects/{project}/datasets/{dataset}`。 |
| `dataset_display_name` | `string` Dataset 在 datalabeling.googleapis.com 中的顯示名稱。 |
| `data_labeling_annotated_datasets[]` | `DataLabelingAnnotatedDataset` 屬於該資料標註 Dataset 的 datalabeling.googleapis.com 中的可移轉 AnnotatedDataset。 |

## DataLabelingAnnotatedDataset

代表 datalabeling.googleapis.com 中的一個 AnnotatedDataset。

| Fields ||
|---|---|
| `annotated_dataset` | `string` 資料標註 AnnotatedDataset 的完整資源名稱。 格式：`projects/{project}/datasets/{dataset}/annotatedDatasets/{annotated_dataset}`。 |
| `annotated_dataset_display_name` | `string` AnnotatedDataset 在 datalabeling.googleapis.com 中的顯示名稱。 |

## MlEngineModelVersion

代表 ml.googleapis.com 中的一個模型版本。

| Fields ||
|---|---|
| `endpoint` | `string` 此模型 Version 目前所在的 ml.googleapis.com 端點。 範例值： - ml.googleapis.com - us-centrall-ml.googleapis.com - europe-west4-ml.googleapis.com - asia-east1-ml.googleapis.com |
| `version` | `string` ml engine 模型 Version 的完整資源名稱。 格式：`projects/{project}/models/{model}/versions/{version}`。 |

## MigrateResourceRequest

將一個資源從 automl.googleapis.com、datalabeling.googleapis.com 和 ml.googleapis.com 移轉至 Agent Platform 的設定。

| Fields ||
|---|---|
| Union field `request`。`request` 只能是下列其中之一： ||
| `migrate_ml_engine_model_version_config` | `MigrateMlEngineModelVersionConfig` 將 ml.googleapis.com 中的 Version 遷移至 Agent Platform 的 Model 的設定。 |
| `migrate_automl_model_config` | `MigrateAutomlModelConfig` 將 automl.googleapis.com 中的 Model 移轉至 Agent Platform 的 Model 的設定。 |
| `migrate_automl_dataset_config` | `MigrateAutomlDatasetConfig` 將 automl.googleapis.com 中的 Dataset 移轉至 Agent Platform 的 Dataset 的設定。 |
| `migrate_data_labeling_dataset_config (deprecated)` | `MigrateDataLabelingDatasetConfig` > [!WARNING] > 此項目已淘汰！ 已淘汰：Data Labeling 服務已關閉。 將 datalabeling.googleapis.com 中的 Dataset 移轉至 Agent Platform 的 Dataset 的設定。 |

## MigrateAutomlDatasetConfig

將 automl.googleapis.com 中的 Dataset 移轉至 Agent Platform 的 Dataset 的設定。

| Fields ||
|---|---|
| `dataset` | `string` 必填。AutoML Dataset 的完整資源名稱。格式：`projects/{project}/locations/{location}/datasets/{dataset}`。 |
| `dataset_display_name` | `string` 必填。Dataset 在 Agent Platform 中的顯示名稱。若未指定，系統會挑選一個顯示名稱。 |

## MigrateAutomlModelConfig

將 automl.googleapis.com 中的 Model 移轉至 Agent Platform 的 Model 的設定。

| Fields ||
|---|---|
| `model` | `string` 必填。AutoML Model 的完整資源名稱。格式：`projects/{project}/locations/{location}/models/{model}`。 |
| `model_display_name` | `string` 選填。模型在 Agent Platform 中的顯示名稱。若未指定，系統會挑選一個顯示名稱。 |

## MigrateDataLabelingDatasetConfig

將 datalabeling.googleapis.com 中的 Dataset 移轉至 Agent Platform 的 Dataset 的設定。

| Fields ||
|---|---|
| `dataset` | `string` 必填。資料標註 Dataset 的完整資源名稱。格式：`projects/{project}/datasets/{dataset}`。 |
| `dataset_display_name` | `string` 選填。Dataset 在 Agent Platform 中的顯示名稱。若未指定，系統會挑選一個顯示名稱。 |
| `migrate_data_labeling_annotated_dataset_configs[]` | `MigrateDataLabelingAnnotatedDatasetConfig` 選填。將 datalabeling.googleapis.com 中的 AnnotatedDataset 移轉至 Agent Platform 的 SavedQuery 的設定。指定的 AnnotatedDatasets 必須屬於該資料標註 Dataset。 |

## MigrateDataLabelingAnnotatedDatasetConfig

將 datalabeling.googleapis.com 中的 AnnotatedDataset 移轉至 Agent Platform 的 SavedQuery 的設定。

| Fields ||
|---|---|
| `annotated_dataset` | `string` 必填。 資料標註 AnnotatedDataset 的完整資源名稱。 格式：`projects/{project}/datasets/{dataset}/annotatedDatasets/{annotated_dataset}`。 |

## MigrateMlEngineModelVersionConfig

將 ml.googleapis.com 中的版本移轉至 Agent Platform 的 Model 的設定。

| Fields ||
|---|---|
| `endpoint` | `string` 必填。 此模型版本應從中遷移的 ml.googleapis.com 端點。 範例值： - ml.googleapis.com - us-centrall-ml.googleapis.com - europe-west4-ml.googleapis.com - asia-east1-ml.googleapis.com |
| `model_version` | `string` 必填。ML Engine 模型版本的完整資源名稱。格式：`projects/{project}/models/{model}/versions/{version}`。 |
| `model_display_name` | `string` 必填。模型在 Agent Platform 中的顯示名稱。若未指定，系統會挑選一個顯示名稱。 |

## MigrateResourceResponse

描述已成功遷移的資源。

| Fields ||
|---|---|
| `migratable_resource` | `MigratableResource` 遷移前，位於 ml.googleapis.com、automl.googleapis.com 或 datalabeling.googleapis.com 的識別碼。 |
| Union field `migrated_resource`。遷移後，Agent Platform 中的資源名稱。 `migrated_resource` 只能是下列其中之一： ||
| `dataset` | `string` 已遷移資料集的資源名稱。 |
| `model` | `string` 已遷移模型的資源名稱。 |

## Modality

`Content` 訊息中 `Part` 的模態。模態是指媒體的類型，例如圖片或影片，用於依 token 計數目的對 `Part` 的內容進行分類。

| Enums ||
|---|---|
| `MODALITY_UNSPECIFIED` | 未指定模態時，視為 `TEXT`。 |
| `TEXT` | `Part` 包含純文字。 |
| `IMAGE` | `Part` 包含圖片。 |
| `VIDEO` | `Part` 包含影片。 |
| `AUDIO` | `Part` 包含音訊。 |
| `DOCUMENT` | `Part` 包含文件，例如 PDF。 |

## ModalityTokenCount

表示依模態區分的 token 使用量明細。

此訊息用於 \[CountTokensResponse\]\[google.cloud.aiplatform.master.CountTokensResponse\] 與 `GenerateContentResponse.UsageMetadata` 中，提供請求中各模態（例如文字、圖像、影片）使用多少 tokens 的詳細檢視。 這對多模態模型特別有用，可讓您追蹤並管理 token 用量，以進行計費與配額管理。

| Fields ||
|---|---|
| `modality` | `Modality` 此 token 計數適用的模態。 |
| `token_count` | `int32` 此模態的 token 計數。 |

## Model

已訓練的機器學習模型。

| Fields ||
|---|---|
| `name` | `string` 識別碼。Model 的資源名稱。 |
| `version_id` | `string` 僅供輸出。不可變更。模型的版本 ID。當新的模型版本在現有 model id 下上傳或訓練時，會提交新版本。它是以字串表示的自動遞增十進位數字。 |
| `version_aliases[]` | `string` 使用者提供的版本別名，以便可透過別名參照模型版本（即 `projects/{project}/locations/{location}/models/{model_id}@{version_alias}` 而非自動產生的版本 ID（亦即 `projects/{project}/locations/{location}/models/{model_id}@{version_id})`。格式為 \[a-z\]\[a-zA-Z0-9-\]{0,126}\[a-z0-9\] 用於與 version_id 區分。系統會為模型的第一個版本建立預設版本別名，而且一個模型必須恰好有一個預設版本別名。 |
| `version_create_time` | `Timestamp` 僅供輸出。 此版本的建立時間戳記。 |
| `version_update_time` | `Timestamp` 僅供輸出。 此版本最近一次更新的時間戳記。 |
| `display_name` | `string` 必填。Model 的顯示名稱。名稱長度最多可達 128 個字元，且可包含任何 UTF-8 字元。 |
| `description` | `string` 模型的說明。 |
| `version_description` | `string` 此版本的說明。 |
| `default_checkpoint_id` | `string` 模型版本的預設檢查點 ID。 |
| `predict_schemata` | `PredictSchemata` 描述 Model 預測與說明之格式的結構定義；這些格式係提供與傳回，經由 `PredictionService.Predict` 與 `PredictionService.Explain`. |
| `metadata_schema_uri` | `string` 不可變更。指向儲存在 Google Cloud Storage 上的 YAML 檔案，該檔案描述 Model 的額外資訊，且為該 Model 專屬。若 Model 沒有任何額外資訊，則未設定。結構定義定義為 OpenAPI 3.0.2 [結構描述物件](https://github.com/OAI/OpenAPI-Specification/blob/main/versions/3.0.2.md#schemaObject)。AutoML Models 一律會由 Agent Platform 填入此欄位；如果不需要其他中繼資料，此欄位會設為空字串。注意：輸出時提供的 URI 將不可變更，且可能與輸入時提供的 URI 不同，包括 URI scheme。輸出 URI 將指向使用者僅具有讀取權限的位置。 |
| `metadata` | `Value` 不可變更。Model 的額外資訊；中繼資料的結構定義可於 `metadata_schema`。若 Model 沒有任何其他資訊，則為未設定。 |
| `supported_export_formats[]` | `ExportFormat` 僅供輸出。此 Model 可匯出的格式。若為空，則此 Model 無法匯出。 |
| `training_pipeline` | `string` 僅供輸出。上傳此 Model 的 TrainingPipeline 資源名稱（若有）。 |
| `pipeline_job` | `string` 選填。若模型是由 pipeline job 產生，則會填入此欄位。 |
| `container_spec` | `ModelContainerSpec` 部署此 Model 時要使用之容器的規格。 此規格會在 `ModelService.UploadModel` 時匯入，且其中包含的所有二進位檔都會由 Agent Platform 複製並儲存在內部。 AutoML Model 不需要此項。 |
| `artifact_uri` | `string` 不可變更。內含 Model artifact 及其任何支援檔案的目錄路徑。AutoML 模型不需要。 |
| `supported_deployment_resources_types[]` | `DeploymentResourcesType` 僅供輸出。部署此 Model 時，其預測資源會由下列項目描述 `prediction_resources` 的欄位 `Endpoint.deployed_models` object。因為並非所有 Models 都支援所有資源設定類型，此 Model 支援的設定類型會列於此處。若未列出任何設定類型，則此 Model 無法部署至一個 `Endpoint` 且不支援線上預測（`PredictionService.Predict` 或 `PredictionService.Explain`）。此類 Model 可透過使用一個 `BatchPredictionJob`，若其在各項中至少各有一筆項目 `supported_input_storage_formats` 與 `supported_output_storage_formats`. |
| `supported_input_storage_formats[]` | `string` 僅供輸出。此 Model 於其中支援的格式 `BatchPredictionJob.input_config`。如果 `PredictSchemata.instance_schema_uri` 存在時，應依該結構描述提供執行個體。可能的格式包括： - `jsonl` JSON Lines 格式，其中每個執行個體皆為單一行。使用 `GcsSource`. - `csv` CSV 格式，其中每個執行個體是單一行以逗號分隔的資料列。檔案中的第一行是標頭，包含以逗號分隔的欄位名稱。使用 `GcsSource`. - `tf-record` TFRecord 格式，其中每個執行個體都是 tfrecord 語法中的單一記錄。使用 `GcsSource`. - `tf-record-gzip` 類似於 `tf-record`，但檔案已使用 gzip 壓縮。使用 `GcsSource`. - `bigquery` 每個執行個體都是 BigQuery 中的單一資料列。使用 `BigQuerySource`. - `file-list` 檔案的每一行是要處理之執行個體的位置，使用 `gcs_source` 的欄位 `InputConfig` 物件。如果此 Model 不支援這些格式中的任何一種，表示它無法搭配 `BatchPredictionJob`。不過，如果它具有 `supported_deployment_resources_types`，它可提供線上預測，藉由使用 `PredictionService.Predict` 或 `PredictionService.Explain`. |
| `supported_output_storage_formats[]` | `string` 僅供輸出。此 Model 於其中支援的格式 `BatchPredictionJob.output_config`。如果兩者都 `PredictSchemata.instance_schema_uri` 與 `PredictSchemata.prediction_schema_uri` 存在，預測會連同其執行個體一併傳回。換句話說，預測會先包含原始執行個體資料，接著是實際的預測內容（依結構描述）。可能的格式如下：- `jsonl` JSON Lines 格式，其中每個預測皆為單一行。使用 `GcsDestination`. - `csv` CSV 格式，其中每個預測是單一行以逗號分隔的資料列。檔案中的第一行是標頭，包含以逗號分隔的欄位名稱。使用 `GcsDestination`. - `bigquery` 每個預測是 BigQuery 資料表中的單一資料列，會使用 `BigQueryDestination` 。如果此 Model 不支援這些格式中的任何一種，表示它無法搭配 `BatchPredictionJob`。不過，如果它具有 `supported_deployment_resources_types`，它可提供線上預測，藉由使用 `PredictionService.Predict` 或 `PredictionService.Explain`. |
| `create_time` | `Timestamp` 僅供輸出。 此 Model 上傳至 Agent Platform 的時間戳記。 |
| `update_time` | `Timestamp` 僅供輸出。 此 Model 最近一次更新的時間戳記。 |
| `deployed_models[]` | `DeployedModelRef` 僅供輸出。指向從此 Model 建立的 DeployedModels 的指標。請注意，Model 可能已部署到不同 Locations 中的 Endpoints。 |
| `explanation_spec` | `ExplanationSpec` 此 Model 的預設說明規格。此 Model 可用於 `requesting explanation` 在被 `deployed` 若已填入。Model 可用於 `batch explanation` 若已填入。explanation_spec 的所有欄位可由 `explanation_spec` 的 `DeployModelRequest.deployed_model`，或 `explanation_spec` 的 `BatchPredictionJob`。若未為此 Model 設定預設的解釋規格，此 Model 仍可用於 `requesting explanation` 透過設定 `explanation_spec` 的 `DeployModelRequest.deployed_model` 以及用於 `batch explanation` 透過設定 `explanation_spec` 的 `BatchPredictionJob`. |
| `etag` | `string` 用於執行一致的讀取-修改-寫入更新。如果未設定，將進行盲目「覆寫」更新。 |
| `labels` | `map<string, string>` 用於組織您的 Model 的使用者定義中繼資料標籤。 標籤鍵與值不得超過 64 個字元（Unicode 碼點），且只能包含小寫字母、數字、底線與連字號。 允許使用國際字元。 如需更多資訊與標籤範例，請參閱 <https://goo.gl/xmQnxf>。 |
| `data_stats` | `DataStats` 用於訓練或評估 Model 的資料統計資料。僅在 Model 由 TrainingPipeline 搭配 `data_input_config`. |
| `encryption_spec` | `EncryptionSpec` Model 的客戶管理加密金鑰規格。若設定，此 Model 及其所有子資源將由此外金鑰保護。 |
| `model_source_info` | `ModelSourceInfo` 僅供輸出。模型的來源。可以是 AutoML 訓練管道、自訂訓練管道、BigQuery ML，或是從 Genie 或 Model Garden 儲存並微調。 |
| `original_model_info` | `OriginalModelInfo` 僅供輸出。如果此 Model 是另一個 Model 的副本，這裡包含有關原始 Model 的資訊。 |
| `metadata_artifact` | `string` 僅供輸出。建立 Model 時在 MetadataStore 中建立的 Artifact 資源名稱。Artifact 資源名稱的模式為 `projects/{project}/locations/{location}/metadataStores/{metadata_store}/artifacts/{artifact}`. |
| `base_model_source` | `BaseModelSource` 選填。用於指定基礎模型來源的使用者輸入欄位。目前僅支援指定 Model Garden 模型與 Genie 模型。 |
| `satisfies_pzs` | `bool` 僅供輸出。保留供日後使用。 |
| `satisfies_pzi` | `bool` 僅供輸出。保留供日後使用。 |
| `checkpoints[]` | `Checkpoint` 選填。僅供輸出。模型的檢查點。 |

## BaseModelSource

用於指定基礎模型來源的使用者輸入欄位。 目前僅支援指定 Model Garden 模型與 Genie 模型。

| Fields ||
|---|---|
| Union field `source`。`source` 只能是下列其中之一： ||
| `model_garden_source` | `ModelGardenSource` Model Garden 模型的來源資訊。 |
| `genie_source` | `GenieSource` Genie 模型基礎模型的相關資訊。 |

## DataStats

用於訓練或評估 Model 的資料統計資料。

| Fields ||
|---|---|
| `training_data_items_count` | `int64` 用於訓練此 Model 的 DataItems 數量。 |
| `validation_data_items_count` | `int64` 訓練期間用於驗證此 Model 的 DataItems 數量。 |
| `test_data_items_count` | `int64` 用於評估此 Model 的 DataItems 數量。若此 Model 經過多次評估，這會是第一次評估所使用的測試 DataItems 數量。若此 Model 未經評估，則數量為 0。 |
| `training_annotations_count` | `int64` 用於訓練此 Model 的 Annotations 數量。 |
| `validation_annotations_count` | `int64` 訓練期間用於驗證此 Model 的 Annotations 數量。 |
| `test_annotations_count` | `int64` 用於評估此 Model 的 Annotations 數量。若此 Model 經過多次評估，這會是第一次評估所使用的測試 Annotations 數量。若此 Model 未經評估，則數量為 0。 |

## DeploymentResourcesType

識別 Model 預測資源的類型。

| Enums ||
|---|---|
| `DEPLOYMENT_RESOURCES_TYPE_UNSPECIFIED` | 不應使用。 |
| `DEDICATED_RESOURCES` | 專屬於 `DeployedModel` 且需要更高程度手動設定的資源。 |
| `AUTOMATIC_RESOURCES` | 在很大程度上由 Agent Platform 決定的資源，僅需少量額外設定。 |
| `SHARED_RESOURCES` | 可由多個 `DeployedModels` 共用的資源。 必須有預先設定的 `DeploymentResourcePool`。 |

## ExportFormat

表示 Model 支援的匯出格式。所有格式皆會匯出至 Google Cloud Storage。

| Fields ||
|---|---|
| `id` | `string` 僅供輸出。匯出格式的 ID。可能的格式 ID 如下：- `tflite` 用於 Android 行動裝置。 - `edgetpu-tflite` 用於 [Edge TPU](https://cloud.google.com/edge-tpu/) 裝置。 - `tf-saved-model` SavedModel 格式的 tensorflow 模型。- `tf-js` A [TensorFlow.js](https://www.tensorflow.org/js) 可在瀏覽器及 Node.js 中使用 JavaScript 的模型。- `core-ml` 用於 iOS 行動裝置。 - `custom-trained` 由自訂程式碼上傳或訓練的 Model。 - `genie` 已微調的 Model Garden 模型。 |
| `exportable_contents[]` | `ExportableContent` 僅供輸出。此 Model 可匯出的內容。 |

## ExportableContent

可匯出的 Model 內容。

| Enums ||
|---|---|
| `EXPORTABLE_CONTENT_UNSPECIFIED` | 不應使用。 |
| `ARTIFACT` | 模型構件及其任何支援的檔案。 將匯出到 `ExportModelRequest.output_config` 物件的 `artifactDestination` 欄位所指定的位置。 |
| `IMAGE` | 部署此 Model 時要使用的容器映像。 將匯出到 `ExportModelRequest.output_config` 物件的 `imageDestination` 欄位所指定的位置。 |

## OriginalModelInfo

若此 Model 為複本，包含原始 Model 的相關資訊。

| Fields ||
|---|---|
| `model` | `string` 僅供輸出。此 Model 所複製之 Model 的資源名稱，包含修訂版本。格式： `projects/{project}/locations/{location}/models/{model_id}@{version_id}` |

## ModelArmorConfig

Model Armor 的設定。

Model Armor 是 Google Cloud 服務，可為提示詞與回應提供安全與安全性篩選。它有助於保護您的 AI 應用程式免於有害內容、敏感資料外洩與提示詞注入攻擊等風險。

| Fields ||
|---|---|
| `prompt_template_name` | `string` 選填。要用於提示詞篩選的 Model Armor 範本資源名稱。Model Armor 範本是一組自訂篩選器與閾值，用來定義 Model Armor 如何篩選內容。若指定，Model Armor 會使用此範本，在提示詞傳送給模型之前，檢查使用者的提示詞是否有安全與資訊安全風險。名稱的格式必須為 `projects/{project}/locations/{location}/templates/{template}`. |
| `response_template_name` | `string` 選填。用於回應篩選之 Model Armor 範本的資源名稱。Model Armor 範本是一組自訂篩選器與閾值，用於定義 Model Armor 如何篩選內容。若已指定，Model Armor 會使用此範本，在將模型回應傳回給使用者之前，檢查其安全性與安全風險。名稱必須採用下列格式 `projects/{project}/locations/{location}/templates/{template}`. |

## ModelContainerSpec

提供預測服務的容器規格。此訊息中的部分欄位對應至 [Kubernetes Container v1 core specification](https://kubernetes.io/docs/reference/generated/kubernetes-api/v1.23/#container-v1-core) 中的欄位。

| Fields ||
|---|---|
| `image_uri` | `string` 必填。不可變更。做為提供預測服務之自訂容器所用的 Docker 映像檔 URI。此 URI 必須識別 Artifact Registry 中的映像檔。進一步瞭解 [容器發布需求](https://cloud.google.com/vertex-ai/docs/predictions/custom-container-requirements#publishing)，包括 Agent Platform Service Agent 的權限需求。容器映像會於 `ModelService.UploadModel`，儲存在內部，且之後不會使用此原始路徑。若要瞭解 Docker 映像檔本身的需求，請參閱 [自訂容器需求](https://cloud.google.com/vertex-ai/docs/predictions/custom-container-requirements#)。您可以使用 URI 指向 Agent Platform 的其中一個 [用於預測的預先建構容器映像](https://cloud.google.com/vertex-ai/docs/predictions/pre-built-containers) 在此欄位中。 |
| `command[]` | `string` 不可變更。指定容器啟動時執行的指令。這會覆寫容器的 [ENTRYPOINT](https://docs.docker.com/engine/reference/builder/#entrypoint)。將此欄位指定為可執行檔與引數的陣列，類似於 Docker `ENTRYPOINT`的「exec」形式，而非其「shell」形式。若未指定此欄位，則容器的 `ENTRYPOINT` 執行，並搭配 `args` 欄位或容器的 [`CMD`](https://docs.docker.com/engine/reference/builder/#cmd)，若任一者存在。若未指定此欄位，且容器沒有 `ENTRYPOINT`，然後參閱 Docker 說明文件中有關 [`CMD` 與 `ENTRYPOINT` 如何互動](https://docs.docker.com/engine/reference/builder/#understand-how-cmd-and-entrypoint-interact)。若您指定此欄位，則您也可以指定 `args` 欄位可用於為此指令提供其他引數。然而，若指定此欄位，則容器的 `CMD` 會被忽略。請參閱 [關於 `command` 與 `args` 欄位如何與容器的 `ENTRYPOINT` 和 `CMD` 互動的 Kubernetes 文件](https://kubernetes.io/docs/tasks/inject-data-application/define-command-argument-container/#notes)。在此欄位中，您可以參照 [由 Agent Platform 設定的環境變數](https://cloud.google.com/vertex-ai/docs/predictions/custom-container-requirements#aip-variables) 以及在該處設定的環境變數 `env` 欄位。您無法參照在 Docker 映像檔中設定的環境變數。若要展開環境變數，請使用下列語法參照它們： `$(VARIABLE_NAME)` 請注意，這與 Bash 變數展開不同，後者不使用括號。如果無法解析變數，輸入字串中的參照會原樣使用。若要避免變數展開，您可以使用下列方式逸出此語法： `$$`；例如： `$$(VARIABLE_NAME)` 此欄位對應於 `command` Kubernetes 容器的欄位 [v1 核心 API](https://kubernetes.io/docs/reference/generated/kubernetes-api/v1.23/#container-v1-core). |
| `args[]` | `string` 不可變更。指定容器啟動時所執行命令的引數。這會覆寫容器的 [`CMD`](https://docs.docker.com/engine/reference/builder/#cmd)。將此欄位指定為可執行檔與引數的陣列，類似於 Docker `CMD`的「預設參數」形式。若未指定此欄位，但有指定 `command` 欄位，然後是來自……的指令 `command` 欄位執行時不帶任何其他引數。請參閱 [關於 `command` 與 `args` 欄位如何與容器的 `ENTRYPOINT` 和 `CMD` 互動的 Kubernetes 文件](https://kubernetes.io/docs/tasks/inject-data-application/define-command-argument-container/#notes)。如果您未指定此欄位，且未指定 `command` 欄位，則容器的 [`ENTRYPOINT`](https://docs.docker.com/engine/reference/builder/#cmd) 與 `CMD` 根據其預設行為決定執行哪些內容。請參閱 Docker 文件中有關 [`CMD` 與 `ENTRYPOINT` 如何互動](https://docs.docker.com/engine/reference/builder/#understand-how-cmd-and-entrypoint-interact)。在此欄位中，您可以參照 [由 Agent Platform 設定的環境變數](https://cloud.google.com/vertex-ai/docs/predictions/custom-container-requirements#aip-variables) 以及在該處設定的環境變數 `env` 欄位。您無法參照在 Docker 映像檔中設定的環境變數。若要展開環境變數，請使用下列語法參照它們： `$(VARIABLE_NAME)` 請注意，這與 Bash 變數展開不同，後者不使用括號。如果無法解析變數，輸入字串中的參照會原樣使用。若要避免變數展開，您可以使用下列方式逸出此語法： `$$`；例如： `$$(VARIABLE_NAME)` 此欄位對應於 `args` Kubernetes 容器的欄位 [v1 核心 API](https://kubernetes.io/docs/reference/generated/kubernetes-api/v1.23/#container-v1-core). |
| `env[]` | `EnvVar` 不可變更。 要在容器中設定的環境變數清單。 容器開始執行後，容器中執行的程式碼可以讀取這些環境變數。 此外，`command` 與 `args` 欄位可以參照這些變數。 此清單中較後面的項目也可以參照較前面的項目。 例如，下列範例會將變數 `VAR_2` 的值設為 `foo bar`：[ { "name": "VAR_1", "value": "foo" }, { "name": "VAR_2", "value": "$(VAR_1) bar" } ] 如果您交換範例中變數的順序，則不會進行展開。 此欄位對應至 Kubernetes Containers [v1 core API](https://kubernetes.io/docs/reference/generated/kubernetes-api/v1.23/#container-v1-core) 的 `env` 欄位。最多可指定 200 個環境變數。 每個變數（`NAME=value`）必須小於 128 KiB，且所有變數的總大小不得超過 512 KiB。 |
| `ports[]` | `Port` 不可變更。要從容器公開的連接埠清單。Agent Platform 會將收到的任何預測請求傳送到此清單中的第一個連接埠。Agent Platform 也會傳送 [存活與健康檢查](https://cloud.google.com/vertex-ai/docs/predictions/custom-container-requirements#liveness) 到此連接埠。如果您未指定此欄位，則預設為下列值： [ { "containerPort": 8080 } ] Agent Platform 不會使用所列第一個以外的連接埠。此欄位對應至 `ports` Kubernetes 容器的欄位 [v1 核心 API](https://kubernetes.io/docs/reference/generated/kubernetes-api/v1.23/#container-v1-core). |
| `predict_route` | `string` 不可變更。容器上用來傳送預測請求的 HTTP 路徑。Agent Platform 會轉送使用 `projects.locations.endpoints.predict` 至此路徑（位於容器的 IP 位址與連接埠上）。Agent Platform 接著會在 API 回應中傳回容器的回應。例如，如果您將此欄位設為 `/foo`，則當 Agent Platform 收到預測請求時，會將請求主體透過 POST 請求轉送至 `/foo` 此項的第一個值所指定之容器連接埠上的路徑 `ModelContainerSpec`'s `ports` 欄位。若您未指定此欄位，其會預設為下列值，當您 `deploy this Model to an Endpoint`: `/v1/endpoints/ENDPOINT/deployedModels/DEPLOYED_MODEL:predict` 此值中的預留位置會依下列方式取代： - <var translate="no">ENDPOINT</var>：最後一個區段（接在 `endpoints/`)的 Endpoint.name\]\[\] 已部署此 Model 之端點的欄位。（Agent Platform 會將此值提供給您的容器程式碼作為 [`AIP_ENDPOINT_ID` 環境變數](https://cloud.google.com/vertex-ai/docs/predictions/custom-container-requirements#aip-variables)。） - <var translate="no">DEPLOYED_MODEL</var>： `DeployedModel.id` 的 `DeployedModel`。（Agent Platform 會讓您的容器程式碼取得此值，作為 [`AIP_DEPLOYED_MODEL_ID` 環境變數](https://cloud.google.com/vertex-ai/docs/predictions/custom-container-requirements#aip-variables).) |
| `health_route` | `string` 不可變更。容器上用來傳送健康狀態檢查的 HTTP 路徑。Agent Platform 會間歇性地將 GET 請求傳送至容器 IP 位址與連接埠上的此路徑，以檢查容器是否健康。進一步瞭解 [健康檢查](https://cloud.google.com/vertex-ai/docs/predictions/custom-container-requirements#health)。例如，若您將此欄位設為 `/bar`，則 Agent Platform 會間歇性地傳送 GET 請求至 `/bar` 此項的第一個值所指定之容器連接埠上的路徑 `ModelContainerSpec`'s `ports` 欄位。若您未指定此欄位，其會預設為下列值，當您 `deploy this Model to an Endpoint`: `/v1/endpoints/ENDPOINT/deployedModels/DEPLOYED_MODEL:predict` 此值中的預留位置會依下列方式取代： - <var translate="no">ENDPOINT</var>：最後一個區段（接在 `endpoints/`)的 Endpoint.name\]\[\] 已部署此 Model 之端點的欄位。（Agent Platform 會將此值提供給您的容器程式碼作為 [`AIP_ENDPOINT_ID` 環境變數](https://cloud.google.com/vertex-ai/docs/predictions/custom-container-requirements#aip-variables)。） - <var translate="no">DEPLOYED_MODEL</var>： `DeployedModel.id` 的 `DeployedModel`。（Agent Platform 會讓您的容器程式碼取得此值，作為 [`AIP_DEPLOYED_MODEL_ID` 環境變數](https://cloud.google.com/vertex-ai/docs/predictions/custom-container-requirements#aip-variables).) |
| `invoke_route_prefix` | `string` 不可變更。自訂容器的 invoke 路由前置字元。「/\*」目前是唯一支援的值。設定此欄位後，此模型上的任何非根路由都可透過 invoke HTTP 呼叫存取，例如：「/invoke/foo/bar」，但是 \[PredictionService.Invoke\] 尚未支援 RPC。只能是其中一個 `predict_route` 或 `invoke_route_prefix` 可以設定，且我們預設使用 `predict_route` 如果未設定此欄位。若已設定此欄位，Model 只能部署至專用端點。 |
| `grpc_ports[]` | `Port` 不可變更。要從容器公開的連接埠清單。Agent Platform 會將其接收到的 gRPC 預測請求傳送至本清單的第一個連接埠。Agent Platform 也會將存活與健康檢查傳送至這個連接埠。若未指定此欄位，對容器的 gRPC 請求將停用。Agent Platform 不會使用所列第一個以外的連接埠。此欄位對應於 `ports` Kubernetes Containers v1 core API 的欄位。 |
| `deployment_timeout` | `Duration` 不可變更。部署逾時。部署逾時的上限為 2 小時。 |
| `shared_memory_size_mb` | `int64` 不可變更。要保留作為模型共用記憶體的 VM 記憶體數量，以 MB 為單位。 |
| `startup_probe` | `Probe` 不可變更。Kubernetes 啟動探測的規格。 |
| `health_probe` | `Probe` 不可變更。Kubernetes 就緒探針的規格。 |
| `liveness_probe` | `Probe` 不可變更。Kubernetes 存活探針的規格。 |

## ModelDeploymentMonitoringBigQueryTable

ModelDeploymentMonitoringBigQueryTable 會指定 BigQuery 資料表名稱，以及儲存在此資料表中的記錄的一些資訊。

| Fields ||
|---|---|
| `log_source` | `LogSource` 記錄的來源。 |
| `log_type` | `LogType` 記錄所屬的流量類型。 |
| `bigquery_table_path` | `string` 建立用來儲存日誌的 BigQuery 資料表。 客戶可以自行進行查詢 \& 分析。 格式：`bq://<project_id>.model_deployment_monitoring_<endpoint_id>.<tolower(log_source)>_<tolower(log_type)>` |
| `request_response_logging_schema_version` | `string` 僅供輸出。請求／回應記錄 BigQuery 資料表的結構描述版本。若未設定，預設為 v1。 |

## LogSource

指出記錄的來源。

| Enums ||
|---|---|
| `LOG_SOURCE_UNSPECIFIED` | 未指定來源。 |
| `TRAINING` | 來自訓練資料集的記錄。 |
| `SERVING` | 來自服務流量的記錄。 |

## LogType

指出記錄屬於何種流量類型。

| Enums ||
|---|---|
| `LOG_TYPE_UNSPECIFIED` | 未指定類型。 |
| `PREDICT` | 預測記錄。 |
| `EXPLAIN` | 解釋記錄。 |

## ModelDeploymentMonitoringJob

代表一項定期執行的工作，用於監控端點中已部署的模型。它會分析記錄的訓練 \& 預測資料，以偵測任何異常行為。

| Fields ||
|---|---|
| `name` | `string` 僅供輸出。ModelDeploymentMonitoringJob 的資源名稱。 |
| `display_name` | `string` 必填。使用者定義的 ModelDeploymentMonitoringJob 名稱。名稱最長可為 128 個字元，可由任何 UTF-8 字元組成。ModelDeploymentMonitoringJob 的顯示名稱。 |
| `endpoint` | `string` 必填。端點資源名稱。格式：`projects/{project}/locations/{location}/endpoints/{endpoint}` |
| `state` | `JobState` 僅供輸出。監控工作的詳細狀態。工作仍在建立時，狀態為 'PENDING'。工作建立成功後，狀態為 'RUNNING'。暫停工作時，狀態為 'PAUSED'。恢復工作時，狀態會回到 'RUNNING'。 |
| `schedule_state` | `MonitoringScheduleState` 僅供輸出。監控工作處於 Running 狀態時的排程狀態。 |
| `latest_monitoring_pipeline_metadata` | `LatestMonitoringPipelineMetadata` 僅供輸出。最近觸發的監控管道中繼資料。 |
| `model_deployment_monitoring_objective_configs[]` | `ModelDeploymentMonitoringObjectiveConfig` 必填。監控目標的設定。這是每個 DeployedModel 的設定。每個 DeployedModel 都需要分別設定。 |
| `model_deployment_monitoring_schedule_config` | `ModelDeploymentMonitoringScheduleConfig` 必填。執行監控工作的排程設定。 |
| `logging_sampling_strategy` | `SamplingStrategy` 必填。記錄的取樣策略。 |
| `model_monitoring_alert_config` | `ModelMonitoringAlertConfig` 模型監控的快訊設定。 |
| `predict_instance_schema_uri` | `string` 描述單一執行個體格式的 YAML 結構描述檔案 URI，這些執行個體會提供給此端點的預測（與解釋）設定格式。若未設定，我們會從收集的預測請求產生預測結構描述。 |
| `sample_predict_instance` | `Value` 範例 Predict 執行個體，格式與 `PredictRequest.instances` 相同，可設定此項來取代 `ModelDeploymentMonitoringJob.predict_instance_schema_uri`。 若未設定，我們會從收集到的預測請求產生預測結構定義。 |
| `analysis_instance_schema_uri` | `string` 描述您希望 Tensorflow Data Validation (TFDV) 分析的單一執行個體格式的 YAML 結構定義檔 URI。 若此欄位為空，所有特徵資料型別都會從 `predict_instance_schema_uri` 推斷，這表示 TFDV 會以與預測請求/回應完全相同的格式（資料型別）使用資料。 如果 predict 執行個體與 TFDV 執行個體之間有任何資料型別差異，可以使用此欄位覆寫結構定義。 對於使用 Agent Platform 訓練的模型，此欄位必須設為 predict 執行個體中所有欄位皆格式化為字串。 |
| `bigquery_tables[]` | `ModelDeploymentMonitoringBigQueryTable` 僅供輸出。為客戶專案中此工作建立的 BigQuery 資料表。客戶可以自行查詢 \& 分析。最多可能有 4 個記錄資料表：1. 訓練資料記錄預測請求／回應 2. 服務資料記錄預測請求／回應 |
| `log_ttl` | `Duration` 使用者專案中儲存記錄的 BigQuery 資料表的 TTL。一天是 TTL 的基本單位，我們會取 TTL/86400（一日）的無條件進位值。例如 { second: 3600} 表示 TTL = 1 天。 |
| `labels` | `map<string, string>` 含有使用者定義中繼資料的標籤，用於組織您的 ModelDeploymentMonitoringJob。 標籤鍵與值不得超過 64 個字元（Unicode 碼點），且只能包含小寫字母、數字、底線與連字號。 允許使用國際字元。 如需更多資訊與標籤範例，請參閱 <https://goo.gl/xmQnxf>。 |
| `create_time` | `Timestamp` 僅供輸出。 此 ModelDeploymentMonitoringJob 的建立時間戳記。 |
| `update_time` | `Timestamp` 僅供輸出。 此 ModelDeploymentMonitoringJob 最近一次更新的時間戳記。 |
| `next_schedule_time` | `Timestamp` 僅供輸出。 此監控管道排定下一輪執行的時間戳記。 |
| `stats_anomalies_base_directory` | `GcsDestination` 統計資料異常的基準資料夾路徑。 |
| `encryption_spec` | `EncryptionSpec` ModelDeploymentMonitoringJob 的客戶自管加密金鑰規格。若設定此項目，此 ModelDeploymentMonitoringJob 及其所有子資源都將由這個金鑰保護。 |
| `enable_monitoring_pipeline_logs` | `bool` 若設為 true，排定的監控管道記錄會傳送至 Google Cloud Logging，包括管道狀態與偵測到的異常。請注意，這些記錄會產生費用，適用 [Cloud Logging 定價](https://cloud.google.com/logging#pricing)。 |
| `error` | `Status` 僅供輸出。僅在工作狀態為 `JOB_STATE_FAILED` 或 `JOB_STATE_CANCELLED` 時填入。 |
| `satisfies_pzs` | `bool` 僅供輸出。保留供日後使用。 |
| `satisfies_pzi` | `bool` 僅供輸出。保留供日後使用。 |

## LatestMonitoringPipelineMetadata

最近監控管道的所有中繼資料。

| Fields ||
|---|---|
| `run_time` | `Timestamp` 與此次執行相關的最近監控管道的時間。 |
| `status` | `Status` 最近監控管道的狀態。 |

## MonitoringScheduleState

指定監控管道的狀態。

| Enums ||
|---|---|
| `MONITORING_SCHEDULE_STATE_UNSPECIFIED` | 未指定狀態。 |
| `PENDING` | 管道已接手，等待執行。 |
| `OFFLINE` | 管道已離線，將排定於下一次執行。 |
| `RUNNING` | 管道執行中。 |

## ModelDeploymentMonitoringObjectiveConfig

ModelDeploymentMonitoringObjectiveConfig 包含 deployed_model_id 對應至 ModelMonitoringObjectiveConfig 的配對。

| Fields ||
|---|---|
| `deployed_model_id` | `string` 目標設定的 DeployedModel ID。 |
| `objective_config` | `ModelMonitoringObjectiveConfig` 此已部署模型的模型監控工作的目標設定。 |

## ModelDeploymentMonitoringObjectiveType

Model Monitoring 目標類型。

| Enums ||
|---|---|
| `MODEL_DEPLOYMENT_MONITORING_OBJECTIVE_TYPE_UNSPECIFIED` | 預設值，不應設定。 |
| `RAW_FEATURE_SKEW` | 原始特徵值的統計資料，用於偵測訓練與預測資料集之間的偏斜。 |
| `RAW_FEATURE_DRIFT` | 原始特徵值的統計資料，用於偵測服務與預測資料集之間的漂移。 |
| `FEATURE_ATTRIBUTION_SKEW` | 用於偵測訓練與預測資料集之間偏斜的特徵歸因分數。 |
| `FEATURE_ATTRIBUTION_DRIFT` | 用於偵測在不同時間範圍內收集的預測資料集之間偏斜的特徵歸因分數。 |

## ModelDeploymentMonitoringScheduleConfig

排程監控工作的設定。

| Fields ||
|---|---|
| `monitor_interval` | `Duration` 必填。模型監控工作的排程間隔。此間隔會無條件進位至下一個完整小時。此欄位定義監控工作的觸發頻率。 |
| `monitor_window` | `Duration` 每個預測資料集中所包含預測資料的時間範圍。 此時間範圍指定每次執行應從歷史模型結果收集多久的資料。 若未設定，將使用 `ModelDeploymentMonitoringScheduleConfig.monitor_interval`。例如，若目前截止時間為 2022-01-08 14:30:00，且 monitor_window 設為 3600，則會擷取 2022-01-08 13:30:00 至 2022-01-08 14:30:00 的資料並進行彙總，以計算監控統計資料。 |

## ModelEvaluation

透過比較 Model 在所有測試資料上的預測與測試資料的標註所計算出的一組指標。

| Fields ||
|---|---|
| `name` | `string` 僅供輸出。ModelEvaluation 的資源名稱。 |
| `display_name` | `string` ModelEvaluation 的顯示名稱。 |
| `metrics_schema_uri` | `string` 指向儲存在 Google Cloud Storage 上、描述此 ModelEvaluation 之 `metrics` 的 YAML 檔案。 結構定義為 OpenAPI 3.0.2 [Schema Object](https://github.com/OAI/OpenAPI-Specification/blob/main/versions/3.0.2.md#schemaObject)。 |
| `metrics` | `Value` Model 的評估指標。 指標的結構定義儲存在 `metrics_schema_uri` 中 |
| `create_time` | `Timestamp` 僅供輸出。 此 ModelEvaluation 的建立時間戳記。 |
| `slice_dimensions[]` | `string` ModelEvaluationSlices 的所有可能 `dimensions`。 這些維度可用作 `ModelService.ListModelEvaluationSlices` 請求的篩選條件，形式為 `slice.dimension = <dimension>`。 |
| `data_item_schema_uri` | `string` 指向儲存在 Google Cloud Storage 上、描述 \[EvaluatedDataItemView.data_item_payload\]\[\] 與 `EvaluatedAnnotation.data_item_payload` 的 YAML 檔案。 結構定義為 OpenAPI 3.0.2 [Schema Object](https://github.com/OAI/OpenAPI-Specification/blob/main/versions/3.0.2.md#schemaObject)。若此 ModelEvaluation 下既沒有 EvaluatedDataItemViews 也沒有 EvaluatedAnnotations，則不會填入此欄位。 |
| `annotation_schema_uri` | `string` 指向儲存在 Google Cloud Storage 上、描述 \[EvaluatedDataItemView.predictions\]\[\]、\[EvaluatedDataItemView.ground_truths\]\[\]、`EvaluatedAnnotation.predictions` 與 `EvaluatedAnnotation.ground_truths` 的 YAML 檔案。 結構定義為 OpenAPI 3.0.2 [Schema Object](https://github.com/OAI/OpenAPI-Specification/blob/main/versions/3.0.2.md#schemaObject)。若此 ModelEvaluation 下既沒有 EvaluatedDataItemViews 也沒有 EvaluatedAnnotations，則不會填入此欄位。 |
| `model_explanation` | `ModelExplanation` 此 ModelEvaluation 所使用資料上，Model 預測輸出的彙總解釋指標。僅在 Model 接受附解釋的評估時才會填入此欄位，且僅適用於 AutoML 表格 Model。 |
| `explanation_specs[]` | `ModelEvaluationExplanationSpec` 描述用於解釋受評估資料上預測值的 `ExplanationSpec` 值。 |
| `metadata` | `Value` ModelEvaluation 的中繼資料。 對於從 Managed Pipeline 上傳的 ModelEvaluation，中繼資料會包含一個結構化值，其鍵為 "pipeline_job_id"、"evaluation_dataset_type"、"evaluation_dataset_path"、"row_based_metrics_path"。 |

## ModelEvaluationExplanationSpec

| Fields ||
|---|---|
| `explanation_type` | `string` 解釋類型。 對於 AutoML 影像分類模型，可能的值為： - `image-integrated-gradients` - `image-xrai` |
| `explanation_spec` | `ExplanationSpec` 解釋規格詳細資料。 |

## ModelEvaluationSlice

透過比較 Model 在一部分測試資料上的預測與 ground truth 標註所計算出的一組指標。

| Fields ||
|---|---|
| `name` | `string` 僅供輸出。ModelEvaluationSlice 的資源名稱。 |
| `slice` | `Slice` 僅供輸出。用於評估 Model 的測試資料切分。 |
| `metrics_schema_uri` | `string` 僅供輸出。 指向儲存在 Google Cloud Storage 上、描述此 ModelEvaluationSlice 之 `metrics` 的 YAML 檔案。 結構定義為 OpenAPI 3.0.2 [Schema Object](https://github.com/OAI/OpenAPI-Specification/blob/main/versions/3.0.2.md#schemaObject)。 |
| `metrics` | `Value` 僅供輸出。 Model 的切片評估指標。 指標的結構定義儲存在 `metrics_schema_uri` 中 |
| `create_time` | `Timestamp` 僅供輸出。 此 ModelEvaluationSlice 的建立時間戳記。 |
| `model_explanation` | `ModelExplanation` 僅供輸出。此 ModelEvaluation 所使用資料上，Model 預測輸出的彙總解釋指標。僅在 Model 接受附解釋的評估時才會填入此欄位，且僅適用於表格 Model。 |

## Slice

切分的定義。

| Fields ||
|---|---|
| `dimension` | `string` 僅供輸出。 此切片的維度。 常見維度如下： \* `annotationSpec`：此切片是針對測試資料，其基準真相或預測的 `AnnotationSpec.display_name` 等於 `value`。 \* `slice`：此切片是由其 SliceSpec 定義的使用者自訂切片。 |
| `value` | `string` 僅供輸出。此切分中維度的值。 |
| `slice_spec` | `SliceSpec` 僅供輸出。資料切分方式的規格。 |

## SliceSpec

資料切分方式的規格。

| Fields ||
|---|---|
| `configs` | ``map<string, `SliceConfig`>`` 此 SliceSpec 的對應設定。鍵為特徵的名稱。根據預設，鍵會以 "instance" 作為字典前綴，適用於 Vertex 批次預測輸出格式。 |

## Range

切分的值範圍。`low` 為包含下限，`high` 為不含上限。

| Fields ||
|---|---|
| `low` | `float` 範圍的包含下限值。 |
| `high` | `float` 範圍的不含上限值。 |

## SliceConfig

包含此 SliceSpec 設定的規格訊息。 當 `kind` 選為 `value` 及／或 `range` 時，只會計算單一切片。 當 `all_values` 存在時，會針對 `config` 中對應鍵的每個可能標籤／值分別計算一個切片。 範例：資料集中的特徵 zip_code 具有值 12345、23334、88888，且特徵 country 具有值 "US"、"Canada"、"Mexico"：

範例 1：

    {
"zip_code": { "value": { "float_value": 12345.0 } }
    }

針對資料集中任何 zip_code 為 12345 的資料，計算單一切分。

範例 2：

    {
"zip_code": { "range": { "low": 12345, "high": 20000 } }
    }

包含 zip_code 介於 12345 與 20000 之間的資料的單一切分。在此範例中，zip_code 為 12345 的資料將位於此切分中。

範例 3：

    {
"zip_code": { "range": { "low": 10000, "high": 20000 } },
"country": { "value": { "string_value": "US" } }
    }

包含 zip_code 介於 10000 與 20000 之間，且國家為 "US" 的資料的單一切分。在此範例中，zip_code 為 12345 且國家為 "US" 的資料將位於此切分中。

範例 4：

{ "country": {"all_values": { "value": true } } }

將計算三個切分，資料集中每個不重複的國家各一個。

範例 5：

    {
"country": { "all_values": { "value": true } },
"zip_code": { "value": { "float_value": 12345.0 } }
    }

將計算三個切分，資料集中每個不重複的國家各一個，且 zip_code 亦為 12345。在此範例中，zip_code 為 12345 且國家為 "US" 的資料位於一個切分中，zip_code 為 12345 且國家為 "Canada" 的資料位於另一個切分中，zip_code 為 12345 且國家為 "Mexico" 的資料位於另一個切分中，共計 3 個切分。

| Fields ||
|---|---|
| Union field `kind`。`kind` 只能是下列其中之一： ||
| `value` | `Value` 指定特徵的唯一特定值。 範例：`{ "value": { "string_value": "12345" } }` |
| `range` | `Range` 數值特徵的值範圍。範例：`{"range":{"low":10000.0,"high":50000.0}}` 將在切分中納入 12345 與 23334。 |
| `all_values` | `BoolValue` 若 all_values 設為 true，則會為鍵值特徵的所有可能標籤再計算一個切片。 範例：`{"all_values":{"value":true}}` |

## Value

支援字串與浮點數的單一值。

| Fields ||
|---|---|
| Union field `kind`。`kind` 只能是下列其中之一： ||
| `string_value` | `string` 字串類型。 |
| `float_value` | `float` 浮點數類型。 |

## ModelExplanation

模型在一組執行個體上的彙整解釋指標。

| Fields ||
|---|---|
| `mean_attributions[]` | `Attribution` 僅供輸出。 彙總的歸因，用於解釋 Model 在該組執行個體上的預測輸出。 歸因會依輸出分組。 對於僅預測一個輸出的模型，例如僅預測一個分數的迴歸模型，只有一個歸因會解釋預測輸出。 對於預測多個輸出的模型，例如預測多個類別的多類別模型，每個元素會解釋一個特定項目。`Attribution.output_index` 可用來識別此歸因所解釋的輸出。 `baselineOutputValue`、`instanceOutputValue` 與 `featureAttributions` 欄位會對測試資料取平均值。 注意：目前 AutoML 表格分類 Model 只會產生一個歸因，該歸因會對其預測的所有類別平均歸因。`Attribution.approximation_error` 不會填入。 |

## ModelGardenSource

包含自 Model Garden 產生的模型來源相關資訊。

| Fields ||
|---|---|
| `public_model_name` | `string` 必填。Model Garden 來源模型資源名稱。 |
| `version_id` | `string` 選填。Model Garden 來源模型版本 ID。 |
| `skip_hf_model_cache` | `bool` 選填。是否避免從 HF 快取提取模型。 |

## ModelMonitoringAlertConfig

模型監控的快訊設定。

| Fields ||
|---|---|
| `enable_logging` | `bool` 將異常資料傾印至 Cloud Logging。 異常資料會放入由 proto `ModelMonitoringStatsAnomalies` 編碼而成的 JSON 承載內容。 這可以進一步同步至 Pub/Sub 或 Cloud Logging 支援的任何其他服務。 |
| `notification_channels[]` | `string` 要傳送警示的 NotificationChannels 資源名稱。 必須為格式 `projects/<project_id_or_number>/notificationChannels/<channel_id>` |
| Union field `alert`。`alert` 只能是下列其中之一： ||
| `email_alert_config` | `EmailAlertConfig` 電子郵件快訊設定。 |

## EmailAlertConfig

電子郵件快訊的設定。

| Fields ||
|---|---|
| `user_emails[]` | `string` 要傳送快訊的電子郵件地址。 |

## ModelMonitoringObjectiveConfig

模型監控的目標設定，包括偵測某一特定模型異常所需的資訊。

| Fields ||
|---|---|
| `training_dataset` | `TrainingDataset` 模型的訓練資料集。僅在指定 TrainingPredictionSkewDetectionConfig 時才須設定此欄位。 |
| `training_prediction_skew_detection_config` | `TrainingPredictionSkewDetectionConfig` 訓練資料與預測資料之間偏差的設定。 |
| `prediction_drift_detection_config` | `PredictionDriftDetectionConfig` 預測資料漂移的設定。 |
| `explanation_config` | `ExplanationConfig` 與 Vertex Explainable AI 整合的設定。 |

## ExplanationConfig

與 Vertex Explainable AI 整合的設定。 僅在 Model 已填入 explanation_spec 時適用。

| Fields ||
|---|---|
| `enable_feature_attributes` | `bool` 是否要分析 Vertex Explainable AI 的特徵屬性分數。若設為 true，Agent Platform 會記錄解釋回應中的特徵歸因，並對其執行偏差／漂移偵測。 |
| `explanation_baseline` | `ExplanationBaseline` 使用基準資料集的 BatchPredictionJob 所產生的預測。 |

## ExplanationBaseline

來自 `BatchPredictionJob` 的 Model Monitoring 基準資料集輸出，可用於產生基準歸因分數。

| Fields ||
|---|---|
| `prediction_format` | `PredictionFormat` BatchPrediction 工作所產生預測的儲存格式。 |
| Union field `destination`。指定 BatchExplain 作業輸出的設定。 這可用於產生特徵歸因分數的基準。 `destination` 只能是下列其中之一： ||
| `gcs` | `GcsDestination` BatchExplain 輸出的 Cloud Storage 位置。 |
| `bigquery` | `BigQueryDestination` BatchExplain 輸出的 BigQuery 位置。 |

## PredictionFormat

BatchPrediction 工作所產生預測的儲存格式。

| Enums ||
|---|---|
| `PREDICTION_FORMAT_UNSPECIFIED` | 不應設定。 |
| `JSONL` | 預測採用 JSONL 檔案。 |
| `BIGQUERY` | 預測位於 BigQuery 中。 |

## PredictionDriftDetectionConfig

預測資料漂移偵測的設定。

| Fields ||
|---|---|
| `drift_thresholds` | ``map<string, `ThresholdConfig`>`` 鍵為特徵名稱，值為閾值。若某個特徵需要監控漂移，必須為該特徵設定一個值閾值。此處的閾值是針對不同時間窗口之間的特徵分佈距離。 |
| `attribution_score_drift_thresholds` | ``map<string, `ThresholdConfig`>`` 鍵為特徵名稱，值為閾值。此處的閾值是針對不同時間窗口之間的歸因分數距離。 |
| `default_drift_threshold` | `ThresholdConfig` 供所有特徵使用的漂移異常偵測閾值。未設定個別特徵閾值時，可使用此欄位為所有特徵指定閾值。 |

## TrainingDataset

訓練 Dataset 的資訊。

| Fields ||
|---|---|
| `data_format` | `string` 資料集的資料格式，僅適用於輸入來自 Google Cloud Storage 的情況。 可能的格式如下：「tf-record」來源檔案是 TFRecord 檔案。 「csv」來源檔案是 CSV 檔案。 「jsonl」來源檔案是 JSONL 檔案。 |
| `target_field` | `string` 模型要預測的目標欄位名稱。對訓練資料執行預測及（或）解釋時，會排除此欄位。 |
| `logging_sampling_strategy` | `SamplingStrategy` 從訓練 Dataset 取樣的策略。若未設定，我們會處理整個資料集。 |
| Union field `data_source`。`data_source` 只能是下列其中之一： ||
| `dataset` | `string` 用於訓練此 Model 的 Dataset 資源名稱。 |
| `gcs_source` | `GcsSource` 用於訓練此 Model 的非代管 Dataset 之 Google Cloud Storage URI。 |
| `bigquery_source` | `BigQuerySource` 用於訓練此 Model 的非代管 Dataset 之 BigQuery 資料表。 |

## TrainingPredictionSkewDetectionConfig

訓練 \& 預測資料偏差偵測的設定。它會指定訓練資料集來源與偏差偵測參數。

| Fields ||
|---|---|
| `skew_thresholds` | ``map<string, `ThresholdConfig`>`` 鍵為特徵名稱，值為閾值。若某個特徵需要監控偏差，必須為該特徵設定一個值閾值。此處的閾值是針對訓練特徵與預測特徵之間的特徵分佈距離。 |
| `attribution_score_skew_thresholds` | ``map<string, `ThresholdConfig`>`` 鍵為特徵名稱，值為閾值。此處的閾值是針對訓練特徵與預測特徵之間的歸因分數距離。 |
| `default_skew_threshold` | `ThresholdConfig` 供所有特徵使用的偏差異常偵測閾值。未設定個別特徵閾值時，可使用此欄位為所有特徵指定閾值。 |

## ModelMonitoringStatsAnomalies

由 Model Monitoring 產生的統計資料與異常。

| Fields ||
|---|---|
| `objective` | `ModelDeploymentMonitoringObjectiveType` 這些統計資料與異常所屬的 Model Monitoring 目標。 |
| `deployed_model_id` | `string` 已部署 Model 的 ID。 |
| `anomaly_count` | `int32` 所有統計資料中的異常數量。 |
| `feature_stats[]` | `FeatureHistoricStatsAnomalies` 針對所有特徵產生的歷史統計資料與異常清單。 |

## FeatureHistoricStatsAnomalies

特定特徵的歷史統計資料（與異常）。

| Fields ||
|---|---|
| `feature_display_name` | `string` Feature 的顯示名稱。 |
| `threshold` | `ThresholdConfig` 異常偵測的閾值。 |
| `training_stats` | `FeatureStatsAnomaly` 針對訓練資料集計算的統計資料。 |
| `prediction_stats[]` | `FeatureStatsAnomaly` 由不同時間範圍的預測資料集產生的歷史統計資料清單。 |

## ModelSourceInfo

模型來源資訊的詳細說明。

| Fields ||
|---|---|
| `source_type` | `ModelSourceType` 模型來源的類型。 |
| `copy` | `bool` 若此 Model 是另一個 Model 的副本。若為 true，則 `source_type` 與原始項目相關。 |

## ModelSourceType

模型的來源。與 `objective` 欄位不同，此 `ModelSourceType` 列舉表示存取或取得模型的來源，而 `objective` 表示此模型的整體目標或功能。

| Enums ||
|---|---|
| `MODEL_SOURCE_TYPE_UNSPECIFIED` | 不應使用。 |
| `AUTOML` | Model 由 AutoML 訓練管線所上傳。 |
| `CUSTOM` | Model 由使用者或自訂訓練管線所上傳。 |
| `BQML` | Model 自 BigQuery ML 註冊並同步。 |
| `MODEL_GARDEN` | Model 自 Model Garden 儲存或微調而來。 |
| `GENIE` | Model 自 Genie 儲存或微調而來。 |
| `CUSTOM_TEXT_EMBEDDING` | Model 由文字嵌入微調管線所上傳。 |
| `MARKETPLACE` | Model 自 Marketplace 儲存或微調而來。 |

## ModelVersionCheckpoint

> [!WARNING]
> 此項目已淘汰！

描述機器學習模型版本的檢查點。

| Fields ||
|---|---|
| `checkpoint_id` | `string` 檢查點的 ID。 |
| `epoch` | `int64` 檢查點的 epoch。 |
| `step` | `int64` 檢查點的 step。 |

## MultiSpeakerVoiceConfig

多講者文字轉語音請求的設定。

| Fields ||
|---|---|
| `speaker_voice_configs[]` | `SpeakerVoiceConfig` 必要。講者語音的設定清單。必須提供 2 至 10 個講者語音設定。 |

## MutateDeployedIndexOperationMetadata

`IndexEndpointService.MutateDeployedIndex` 的執行階段作業資訊。

| Fields ||
|---|---|
| `generic_metadata` | `GenericOperationMetadata` 作業的一般資訊。 |
| `deployed_index_id` | `string` 使用者指定的唯一索引 ID |

## MutateDeployedIndexRequest

`IndexEndpointService.MutateDeployedIndex` 的請求訊息。

| Fields ||
|---|---|
| `index_endpoint` | `string` 必填。 要將 Index 部署到的 IndexEndpoint 資源名稱。 格式：`projects/{project}/locations/{location}/indexEndpoints/{index_endpoint}` |
| `deployed_index` | `DeployedIndex` 必填。 要在 IndexEndpoint 內更新的 DeployedIndex。 目前可更新的欄位為 `DeployedIndex.automatic_resources`、`DeployedIndex.dedicated_resources`、`DeployedIndex.enable_access_logging` 和 `DeployedIndex.deployed_index_auth_config`。 |
| `update_mask` | `FieldMask` 選填。 更新遮罩會套用至資源。 支援的路徑為 `automatic_resources`、`dedicated_resources`、`enable_access_logging` 和 `deployed_index_auth_config`。 省略時，服務會完整更新所有欄位。 請參閱 `google.protobuf.FieldMask`。 |

## MutateDeployedIndexResponse

`IndexEndpointService.MutateDeployedIndex` 的回應訊息。

| Fields ||
|---|---|
| `deployed_index` | `DeployedIndex` 已在 IndexEndpoint 中更新的 DeployedIndex。 |

## MutateDeployedModelOperationMetadata

`EndpointService.MutateDeployedModel` 的執行階段作業資訊。

| Fields ||
|---|---|
| `generic_metadata` | `GenericOperationMetadata` 作業的一般資訊。 |

## MutateDeployedModelRequest

`EndpointService.MutateDeployedModel` 的請求訊息。

| Fields ||
|---|---|
| `endpoint` | `string` 必填。要在其中變更 DeployedModel 的 Endpoint 資源名稱。格式：`projects/{project}/locations/{location}/endpoints/{endpoint}` |
| `deployed_model` | `DeployedModel` 必填。 Endpoint 內要變更的 DeployedModel。 僅能變更下列欄位：- `DedicatedResources` 或 `AutomaticResources` 中的 `min_replica_count` - `DedicatedResources` 或 `AutomaticResources` 中的 `max_replica_count` - `DedicatedResources` 中的 `required_replica_count` - `autoscaling_metric_specs` - `disable_container_logging`（僅限 v1）- `enable_container_logging`（僅限 v1beta1）- `DedicatedResources` 中的 `scale_to_zero_spec`（僅限 v1beta1）- `DedicatedResources` 中的 `initial_replica_count`（僅限 v1beta1） |
| `update_mask` | `FieldMask` 必填。 更新遮罩會套用至資源。 請參閱 `google.protobuf.FieldMask`。 |

## MutateDeployedModelResponse

`EndpointService.MutateDeployedModel` 的回應訊息。

| Fields ||
|---|---|
| `deployed_model` | `DeployedModel` 正在變更的 DeployedModel。 |

## NasJob

代表一項神經架構搜尋（NAS）作業。

| Fields ||
|---|---|
| `name` | `string` 僅供輸出。NasJob 的資源名稱。 |
| `display_name` | `string` 必填。NasJob 的顯示名稱。名稱最長可為 128 個字元，可由任何 UTF-8 字元組成。 |
| `nas_job_spec` | `NasJobSpec` 必填。NasJob 的規格。 |
| `nas_job_output` | `NasJobOutput` 僅供輸出。NasJob 的輸出。 |
| `state` | `JobState` 僅供輸出。作業的詳細狀態。 |
| `create_time` | `Timestamp` 僅供輸出。 NasJob 的建立時間。 |
| `start_time` | `Timestamp` 僅供輸出。 NasJob 首次進入 `JOB_STATE_RUNNING` 狀態的時間。 |
| `end_time` | `Timestamp` 僅供輸出。 NasJob 進入下列任一狀態的時間：`JOB_STATE_SUCCEEDED`、`JOB_STATE_FAILED`、`JOB_STATE_CANCELLED`。 |
| `update_time` | `Timestamp` 僅供輸出。 NasJob 最近一次更新的時間。 |
| `error` | `Status` 僅供輸出。只有在作業狀態為 `JOB_STATE_FAILED` 或 `JOB_STATE_CANCELLED` 時才會填入。 |
| `labels` | `map<string, string>` 用於組織 NasJobs 的使用者定義中繼資料標籤。 標籤鍵與值不得超過 64 個字元（Unicode 碼點），且只能包含小寫字母、數字、底線與連字號。 允許使用國際字元。 如需更多資訊與標籤範例，請參閱 <https://goo.gl/xmQnxf>。 |
| `encryption_spec` | `EncryptionSpec` NasJob 的客戶自管加密金鑰選項。若設定此項目，NasJob 建立的所有資源都將使用提供的加密金鑰加密。 |
| `enable_restricted_image_training (deprecated)` | `bool` > [!WARNING] > 此項目已淘汰！ 選填。為租戶專案啟用自訂模型訓練與受限圖片訓練的分離。 |
| `satisfies_pzs` | `bool` 僅供輸出。保留供日後使用。 |
| `satisfies_pzi` | `bool` 僅供輸出。保留供日後使用。 |

## NasJobOutput

代表 uCAIP NasJob 的輸出。

| Fields ||
|---|---|
| Union field `output`。此 Neural Architecture Search (NAS) 作業的輸出。 `output` 只能是下列其中之一： ||
| `multi_trial_job_output` | `MultiTrialJobOutput` 僅供輸出。 此多試項神經架構搜尋（NAS）作業的輸出。 |

## MultiTrialJobOutput

多試驗神經架構搜尋（NAS）作業的輸出。

| Fields ||
|---|---|
| `search_trials[]` | `NasTrial` 僅供輸出。於搜尋階段啟動的 NasTrial 清單。 |
| `train_trials[]` | `NasTrial` 僅供輸出。於訓練階段啟動的 NasTrial 清單。 |

## NasJobSpec

代表 NasJob 的規格。

| Fields ||
|---|---|
| `resume_nas_job_id` | `string` 同一 Project 和 Location 中現有 NasJob 的 ID，該 NasJob 將用來繼續搜尋。search_space_spec 和 nas_algorithm_spec 是從先前的 NasJob 取得，因此不應為此 NasJob 再次提供。 |
| `search_space_spec` | `string` 定義神經架構搜尋（NAS）的搜尋空間。 |
| Union field `nas_algorithm_spec`。Neural Architecture Search (NAS) 演算法規格。 `nas_algorithm_spec` 只能是下列其中之一： ||
| `multi_trial_algorithm_spec` | `MultiTrialAlgorithmSpec` 多試項演算法的規格。 |

## MultiTrialAlgorithmSpec

多試驗神經架構搜尋（NAS）的規格。

| Fields ||
|---|---|
| `multi_trial_algorithm` | `MultiTrialAlgorithm` 多試驗神經架構搜尋（NAS）演算法類型。預設為 `REINFORCEMENT_LEARNING`。 |
| `metric` | `MetricSpec` NAS 作業的指標規格。 此欄位的驗證會在 `multi_trial_algorithm_spec` 欄位進行。 |
| `search_trial_spec` | `SearchTrialSpec` 必填。搜尋試驗的規格。 |
| `train_trial_spec` | `TrainTrialSpec` 訓練試項的規格。 每搜尋 M 個 \[TrainTrialSpec.frequency\] 試驗，就會訓練排名前 N 個 \[TrainTrialSpec.max_parallel_trial_count\] 搜尋試驗。 |

## MetricSpec

代表要最佳化的指標。

| Fields ||
|---|---|
| `metric_id` | `string` 必填。 指標的 ID。 不得包含空白字元。 |
| `goal` | `GoalType` 必填。 指標的最佳化目標。 |

## GoalType

可用的最佳化目標類型。

| Enums ||
|---|---|
| `GOAL_TYPE_UNSPECIFIED` | 目標類型將預設為 maximize。 |
| `MAXIMIZE` | 將目標指標最大化。 |
| `MINIMIZE` | 將目標指標最小化。 |

## MultiTrialAlgorithm

可用的多試驗演算法類型。

| Enums ||
|---|---|
| `MULTI_TRIAL_ALGORITHM_UNSPECIFIED` | 預設為 `REINFORCEMENT_LEARNING`。 |
| `REINFORCEMENT_LEARNING` | 用於多試次神經架構搜尋（NAS）的強化學習演算法。 |
| `GRID_SEARCH` | 用於多試次神經架構搜尋（NAS）的網格搜尋演算法。 |

## SearchTrialSpec

代表搜尋試驗的規格。

| Fields ||
|---|---|
| `search_trial_job_spec` | `CustomJobSpec` 必填。搜尋試驗作業的規格。所有搜尋試驗均適用相同的規格。 |
| `max_trial_count` | `int32` 必填。要執行的神經架構搜尋（NAS）試驗數量上限。 |
| `max_parallel_trial_count` | `int32` 必填。要平行執行的試驗數量上限。 |
| `max_failed_trial_count` | `int32` 在 NasJob 失敗之前需要看到的失敗試驗數量。 若設為 0，Agent Platform 會決定在整個作業失敗之前必須失敗的試驗數量。 |

## TrainTrialSpec

代表訓練試驗的規格。

| Fields ||
|---|---|
| `train_trial_job_spec` | `CustomJobSpec` 必填。訓練試驗作業的規格。所有訓練試驗均適用相同的規格。 |
| `max_parallel_trial_count` | `int32` 必填。要平行執行的試驗數量上限。 |
| `frequency` | `int32` 必填。 啟動訓練階段的搜尋試項頻率。 每搜尋 M 個 \[TrainTrialSpec.frequency\] 試驗，就會訓練排名前 N 個 \[TrainTrialSpec.max_parallel_trial_count\] 搜尋試驗。 |

## NasTrial

表示 uCAIP NasJob 試驗。

| Fields ||
|---|---|
| `id` | `string` 僅供輸出。服務指派給 NasTrial 的識別碼。 |
| `state` | `State` 僅供輸出。NasTrial 的詳細狀態。 |
| `final_measurement` | `Measurement` 僅供輸出。包含目標值的最終量測結果。 |
| `start_time` | `Timestamp` 僅供輸出。 NasTrial 的開始時間。 |
| `end_time` | `Timestamp` 僅供輸出。 NasTrial 狀態變更為 `SUCCEEDED` 或 `INFEASIBLE` 的時間。 |

## State

描述 NasTrial 的狀態。

| Enums ||
|---|---|
| `STATE_UNSPECIFIED` | 未指定 NasTrial 的狀態。 |
| `REQUESTED` | 表示已請求特定的 NasTrial，但服務尚未提出建議。 |
| `ACTIVE` | 表示服務已提出此 NasTrial 的建議。 |
| `STOPPING` | 表示服務指示 NasTrial 應停止。 |
| `SUCCEEDED` | 表示 NasTrial 已成功完成。 |
| `INFEASIBLE` | 表示不應再次嘗試該 NasTrial。 當 NasTrial 已完成但缺少 final_measurement 時，服務會將其設為 INFEASIBLE。 |

## NasTrialDetail

代表 NasTrial 的詳細資料及其參數。若有對應的訓練 NasTrial，也會一併傳回訓練 NasTrial。

| Fields ||
|---|---|
| `name` | `string` 僅供輸出。NasTrialDetail 的資源名稱。 |
| `parameters` | `string` NasJob NasTrial 的參數。 |
| `search_trial` | `NasTrial` 請求的搜尋 NasTrial。 |
| `train_trial` | `NasTrial` 對應至 `search_trial` 的訓練 NasTrial。 僅在 `search_trial` 用於訓練時才會填入。 |

## NearestNeighborQuery

用於尋找若干個相似實體的查詢。

| Fields ||
|---|---|
| `neighbor_count` | `int32` 選填。每個查詢要從特徵檢視擷取的相似實體數量。 |
| `string_filters[]` | `StringFilter` 選填。字串篩選條件清單。 |
| `numeric_filters[]` | `NumericFilter` 選填。數值篩選條件清單。 |
| `per_crowding_attribute_neighbor_count` | `int32` 選填。 擁擠度是最近鄰搜尋所產生鄰近清單的限制條件，要求所傳回的 k 個鄰近項目中，具有相同 crowding_attribute 值的項目不得超過 sper_crowding_attribute_neighbor_count 個。 用來提升結果多樣性。 |
| `parameters` | `Parameters` 選填。可即時設定以調整查詢的參數。 |
| Union field `instance`。`instance` 只能是下列其中之一： ||
| `entity_id` | `string` 選填。 要搜尋相似實體的實體 ID。 若有設定 embedding，搜尋會使用 embedding 而非 entity_id。 |
| `embedding` | `Embedding` 選填。用於相似搜尋的 embedding 向量。 |

## Embedding

embedding 向量。

| Fields ||
|---|---|
| `value[]` | `float` 選填。embedding 中的個別值。 |

## NumericFilter

數值篩選器用於對數值資料欄套用布林規則，以搜尋實體的子集。 例如：Database Point 0: {name: "a" value_int: 42} {name: "b" value_float: 1.0} Database Point 1: {name: "a" value_int: 10} {name: "b" value_float: 2.0} Database Point 2: {name: "a" value_int: -1} {name: "b" value_float: 3.0} 查詢：{name: "a" value_int: 12 operator: LESS} // 符合 Point 1、2 {name: "b" value_float: 2.0 operator: EQUAL} // 符合 Point 1

| Fields ||
|---|---|
| `name` | `string` 必填。 BigQuery 中用作篩選條件的欄位名稱。 |
| Union field `Value`。對於具有指定名稱的所有資料點，Value 的類型必須一致。 這會在執行階段驗證。 `Value` 只能是下列其中之一： ||
| `value_int` | `int64` int 值類型。 |
| `value_float` | `float` float 值類型。 |
| `value_double` | `double` double 值類型。 |
| `op` | `Operator` 選填。 查詢時必須指定此欄位，資料庫點則不得指定。 |

## Operator

相對於查詢的 Value 欄位，Operator 為 true 的資料點將列入允許清單。

| Enums ||
|---|---|
| `OPERATOR_UNSPECIFIED` | 未指定的運算子。 |
| `LESS` | 實體的值 \< 查詢值時符合資格。 |
| `LESS_EQUAL` | 實體的值 \<= 查詢值時符合資格。 |
| `EQUAL` | 實體的值 == 查詢值時符合資格。 |
| `GREATER_EQUAL` | 實體的值 \>= 查詢值時符合資格。 |
| `GREATER` | 實體的值 \> 查詢值時符合資格。 |
| `NOT_EQUAL` | 實體的值 != 查詢值時符合資格。 |

## Parameters

可在每次查詢中覆寫以調整查詢延遲與召回率的參數。

| Fields ||
|---|---|
| `approximate_neighbor_candidates` | `int32` 選填。 在執行精確重新排序之前，透過近似搜尋尋找的鄰近項目數量；若有設定，此值必須 \> neighbor_count。 |
| `leaf_nodes_search_fraction` | `double` 選填。要搜尋的葉節點數量比例，在查詢時設定可讓使用者調整搜尋效能。此值提高會同時提升搜尋準確度與延遲。此值應介於 0.0 與 1.0 之間。 |

## StringFilter

字串篩選器用於對字串資料欄套用布林規則，以搜尋實體的子集。 例如：如果查詢指定字串篩選條件為 'name = color, allow_tokens = {red, blue}, deny_tokens = {purple}',' 則該查詢會符合紅色或藍色的實體，但如果那些點同時也是紫色，則即使它們是紅色／藍色，也會被排除。 目前僅支援字串篩選器，數值篩選器將在近期支援。

| Fields ||
|---|---|
| `name` | `string` 必填。 BigQuery 中用作篩選條件的欄位名稱。 |
| `allow_tokens[]` | `string` 選填。允許的 token。 |
| `deny_tokens[]` | `string` 選填。拒絕的 token。 |

## NearestNeighborSearchOperationMetadata

與 Matching Engine 索引相關的執行階段作業中繼資料。

| Fields ||
|---|---|
| `content_validation_stats[]` | `ContentValidationStats` 要插入或更新至 Matching Engine Index 資源的內容（每個檔案）驗證統計資料。 若 contentsDeltaUri 是作為 `Index.metadata` 的一部分提供，則會填入。 請注意，目前對於那些損毀或檔案格式不受支援的檔案，我們不會提供其統計資料。 |
| `data_bytes_count` | `int64` 已擷取的資料大小（以位元組為單位）。 |

## ContentValidationStats

| Fields ||
|---|---|
| `source_gcs_uri` | `string` 指向使用者值區中原始檔案的 Cloud Storage URI。 |
| `valid_record_count` | `int64` 此檔案中已成功處理的記錄數量。 |
| `invalid_record_count` | `int64` 此檔案中因驗證錯誤而略過的記錄數量。 |
| `partial_errors[]` | `RecordError` 無法剖析的無效記錄所遇到的部分失敗詳細資訊。最多會回報 50 個部分錯誤。 |
| `valid_sparse_record_count` | `int64` 此檔案中已成功處理的稀疏記錄數量。 |
| `invalid_sparse_record_count` | `int64` 此檔案中因驗證錯誤而略過的稀疏記錄數量。 |

## RecordError

| Fields ||
|---|---|
| `error_type` | `RecordErrorType` 此記錄的錯誤類型。 |
| `error_message` | `string` 向使用者顯示、協助他們修正錯誤的人類可讀訊息。 請注意，此訊息可能會不時變更，您的程式碼應以 error_type 做為判斷依據。 |
| `source_gcs_uri` | `string` 指向使用者值區中原始檔案的 Cloud Storage URI。 |
| `embedding_id` | `string` 若無法剖析嵌入 ID，則為空值。 |
| `raw_record` | `string` 此記錄的原始內容。 |

## RecordErrorType

| Enums ||
|---|---|
| `ERROR_TYPE_UNSPECIFIED` | 預設值，不得使用。 |
| `EMPTY_LINE` | 記錄為空。 |
| `INVALID_JSON_SYNTAX` | JSON 格式無效。 |
| `INVALID_CSV_SYNTAX` | CSV 格式無效。 |
| `INVALID_AVRO_SYNTAX` | Avro 格式無效。 |
| `INVALID_EMBEDDING_ID` | 嵌入 ID 無效。 |
| `EMBEDDING_SIZE_MISMATCH` | 密集嵌入向量的大小與指定的維度不符。 |
| `NAMESPACE_MISSING` | `namespace` 欄位缺失。 |
| `PARSING_ERROR` | 通用的萬用錯誤。僅用於無法輕易以程式方式取得根本原因的驗證失敗。 |
| `DUPLICATE_NAMESPACE` | 有多個限制條件具有相同的 `namespace` 值。 |
| `OP_IN_DATAPOINT` | 數值限制條件在資料點中指定了運算子。 |
| `MULTIPLE_VALUES` | 數值限制條件指定了多個值。 |
| `INVALID_NUMERIC_VALUE` | 數值限制條件指定了無效的數值。 |
| `INVALID_ENCODING` | 檔案不是 UTF_8 格式。 |
| `INVALID_SPARSE_DIMENSIONS` | 解析稀疏維度欄位時發生錯誤。 |
| `INVALID_TOKEN_VALUE` | Token 限制值無效。 |
| `INVALID_SPARSE_EMBEDDING` | 稀疏嵌入無效。 |
| `INVALID_EMBEDDING` | 密集嵌入無效。 |
| `INVALID_EMBEDDING_METADATA` | 嵌入中繼資料無效。 |
| `EMBEDDING_METADATA_EXCEEDS_SIZE_LIMIT` | 嵌入中繼資料超出大小上限。 |

## NearestNeighbors

單一查詢的最接近鄰居。

| Fields ||
|---|---|
| `neighbors[]` | `Neighbor` 其所有鄰居。 |

## Neighbor

查詢向量的鄰居。

| Fields ||
|---|---|
| `entity_id` | `string` 相似實體的 ID。 |
| `distance` | `double` 鄰居與查詢向量之間的距離。 |
| `entity_key_values` | `FetchFeatureValuesResponse` 鄰近項目的屬性，例如篩選條件、擁擠度和中繼資料。請注意，唯有將 "return_full_entity" 設為 true 時，才會傳回完整實體。 否則，只會填入 "entity_id" 和 "distance" 欄位。 |

## Neighbor

範例式說明的鄰近項目。

| Fields ||
|---|---|
| `neighbor_id` | `string` 僅供輸出。鄰近項目的 ID。 |
| `neighbor_distance` | `double` 僅供輸出。鄰近項目的距離。 |

## NetworkSpec

網路規格。

| Fields ||
|---|---|
| `enable_internet_access` | `bool` 是否啟用公開網際網路存取。預設為 false。 |
| `network` | `string` Google Compute Engine [網路](https://cloud.google.com//compute/docs/networks-and-firewalls#networks) 的完整名稱 |
| `subnetwork` | `string` 此執行個體所在子網路的名稱。格式：`projects/{project_id_or_number}/regions/{region}/subnetworks/{subnetwork_id}` |

## NfsMount

代表要掛接的網路檔案系統（NFS）掛接設定。

| Fields ||
|---|---|
| `server` | `string` 必填。NFS 伺服器的 IP 位址。 |
| `path` | `string` 必填。從 NFS 伺服器匯出的來源路徑。必須以 '/' 開頭，與 IP 位址合併後，以 `server:path` 的形式表示來源掛接路徑。 |
| `mount_point` | `string` 必填。目的地掛接路徑。NFS 會為使用者掛接在 /mnt/nfs/ 下。 |

## NotebookEucConfig

NotebookRuntimeTemplate 的 EUC 設定。

| Fields ||
|---|---|
| `euc_disabled` | `bool` 僅供輸入。是否已在此 NotebookRuntimeTemplate 中停用 EUC。在 proto3 中，布林值的預設值為 false。因此，依預設，NotebookRuntimeTemplate 會啟用 EUC。 |
| `bypass_actas_check` | `bool` 僅供輸出。是否略過附加至 VM 的服務帳戶的 ActAs 檢查。若為 false，我們需要對預設 Compute Engine 服務帳戶進行 ActAs 檢查。建立 Runtime 時，系統會使用預設 Compute Engine 服務帳戶配置 VM。任何要求使用此 Runtime 的使用者，都需要具備對此 SA 的服務帳戶使用者（ActAs）權限。若為 true，Runtime 擁有者正在使用 EUC，不需要上述權限，因為 VM 不再使用預設 Compute Engine SA，而是使用 P4SA。 |

## NotebookExecutionJob

NotebookExecutionJob 代表一次筆記本執行的執行個體。

| Fields ||
|---|---|
| `name` | `string` 僅供輸出。此 NotebookExecutionJob 的資源名稱。格式：`projects/{project_id}/locations/{location}/notebookExecutionJobs/{job_id}` |
| `display_name` | `string` NotebookExecutionJob 的顯示名稱。名稱長度最多可為 128 個字元，可包含任何 UTF-8 字元。 |
| `execution_timeout` | `Duration` 執行作業的最長執行時間（以秒為單位，預設為 86400 秒／24 小時）。 |
| `schedule_resource_name` | `string` 若此工作由排程觸發，該排程的 Schedule 資源名稱。格式：`projects/{project_id}/locations/{location}/schedules/{schedule_id}` |
| `job_state` | `JobState` 僅供輸出。NotebookExecutionJob 的狀態。 |
| `status` | `Status` 僅供輸出。在 NotebookExecutionJob 完成時填入。筆記本執行期間發生錯誤時，會填入錯誤詳細資料。 |
| `create_time` | `Timestamp` 僅供輸出。 此 NotebookExecutionJob 的建立時間戳記。 |
| `update_time` | `Timestamp` 僅供輸出。 此 NotebookExecutionJob 最近一次更新的時間戳記。 |
| `labels` | `map<string, string>` 用來整理 NotebookExecutionJobs 的使用者定義中繼資料標籤。 標籤鍵與值不得超過 64 個字元（Unicode 碼點），且只能包含小寫字母、數字、底線與連字號。 允許使用國際字元。 如需更多資訊與標籤範例，請參閱 <https://goo.gl/xmQnxf>。 系統保留的標籤鍵以 "aiplatform.googleapis.com/" 為前綴，且不可變更。 |
| `kernel_name` | `string` 筆記本執行期間要使用的核心名稱。若未設定，則使用預設核心。 |
| `encryption_spec` | `EncryptionSpec` 筆記本執行作業的客戶自控加密金鑰規格。 若 `NotebookRuntimeTemplate` 有加密規格，則會自動填入此欄位。 |
| Union field `notebook_source`。輸入筆記本。 `notebook_source` 只能是下列其中之一： ||
| `dataform_repository_source` | `DataformRepositorySource` 指向單一檔案筆記本存放區的 Dataform Repository。 |
| `gcs_notebook_source` | `GcsNotebookSource` 指向 ipynb 檔案的 Cloud Storage 網址。格式：`gs://bucket/notebook_file.ipynb` |
| `direct_notebook_source` | `DirectNotebookSource` 輸入筆記本檔案的內容。 |
| Union field `environment_spec`。執行作業要使用的運算設定。 `environment_spec` 只能是下列其中之一： ||
| `notebook_runtime_template_resource_name` | `string` 用來取得運算設定的 NotebookRuntimeTemplate。 |
| `custom_environment_spec` | `CustomEnvironmentSpec` 執行工作的自訂運算設定。 |
| Union field `execution_sink`。儲存 Notebook 執行結果的位置。 `execution_sink` 只能是下列其中之一： ||
| `gcs_output_uri` | `string` 要上傳結果的 Cloud Storage 位置。格式：`gs://bucket-name` |
| Union field `execution_identity`。執行時要採用的身分。 `execution_identity` 只能是下列其中之一： ||
| `execution_user` | `string` 執行作業時要使用的使用者電子郵件。僅 Colab 執行階段支援。 |
| `service_account` | `string` 執行作業時要使用的服務帳戶。 |
| Union field `runtime_environment`。Notebook 執行作業的執行階段環境。 若未指定，會使用 Colab 的預設執行階段。 `runtime_environment` 只能是下列其中之一： ||
| `workbench_runtime` | `WorkbenchRuntime` 筆記本執行要使用的 Workbench 執行階段設定。 |

## CustomEnvironmentSpec

執行作業要使用的運算設定。

| Fields ||
|---|---|
| `machine_spec` | `MachineSpec` 執行工作的單一機器規格。 |
| `persistent_disk_spec` | `PersistentDiskSpec` 要附加至執行工作的持續性磁碟規格。 |
| `network_spec` | `NetworkSpec` 執行工作要使用的網路設定。 |

## DataformRepositorySource

包含輸入筆記本的 Dataform Repository。

| Fields ||
|---|---|
| `dataform_repository_resource_name` | `string` Dataform Repository 的資源名稱。格式：`projects/{project_id}/locations/{location}/repositories/{repository_id}` |
| `commit_sha` | `string` 讀取存放區時要使用的提交 SHA。若未設定，則讀取 HEAD 的檔案。 |

## DirectNotebookSource

ipynb 格式的輸入筆記本內容。

| Fields ||
|---|---|
| `content` | `bytes` 輸入筆記本檔案的 base64 編碼內容。 |

## GcsNotebookSource

輸入筆記本的 Cloud Storage URI。

| Fields ||
|---|---|
| `uri` | `string` 指向 ipynb 檔案的 Cloud Storage URI。格式：`gs://bucket/notebook_file.ipynb` |
| `generation` | `string` 要讀取的 Cloud Storage 物件版本。若未設定，則讀取物件的目前版本。請參閱 <https://cloud.google.com/storage/docs/metadata#generation-number>。 |

## WorkbenchRuntime

此類型沒有欄位。
以 Workbench Instances 為基礎的環境設定。

## NotebookExecutionJobView

Get/List NotebookExecutionJob 的檢視

| Enums ||
|---|---|
| `NOTEBOOK_EXECUTION_JOB_VIEW_UNSPECIFIED` | 未指定時，API 預設使用 BASIC 檢視。 |
| `NOTEBOOK_EXECUTION_JOB_VIEW_BASIC` | 包含除直接筆記本輸入以外的所有欄位。 |
| `NOTEBOOK_EXECUTION_JOB_VIEW_FULL` | 包含所有欄位。 |

## NotebookIdleShutdownConfig

NotebookRuntimeTemplate 的閒置關機設定，其中包含作為必填欄位的 idle_timeout。

| Fields ||
|---|---|
| `idle_timeout` | `Duration` 必填。 持續時間精確至秒。 在 Notebook 中，閒置逾時精確至分鐘，因此 idle_timeout（秒）的範圍為：10 \* 60 \~ 1440 \* 60。 |
| `idle_shutdown_disabled` | `bool` 是否已在此 NotebookRuntimeTemplate 中停用閒置關機。 |

## NotebookRuntime

執行階段是為特定使用者、針對特定 Notebook 檔案臨時配置的虛擬機器，並設有生命週期。預設執行階段的生命週期為 18 小時，自訂執行階段則自建立或上次升級起可使用 6 個月。

| Fields ||
|---|---|
| `name` | `string` 僅供輸出。NotebookRuntime 的資源名稱。 |
| `runtime_user` | `string` 必填。NotebookRuntime 的使用者電子郵件。 |
| `notebook_runtime_template_ref` | `NotebookRuntimeTemplateRef` 僅供輸出。指向此 NotebookRuntime 建立來源的 NotebookRuntimeTemplate。 |
| `proxy_uri` | `string` 僅供輸出。用來存取 NotebookRuntime 的 Proxy 端點。 |
| `create_time` | `Timestamp` 僅供輸出。 此 NotebookRuntime 的建立時間戳記。 |
| `update_time` | `Timestamp` 僅供輸出。 此 NotebookRuntime 最近一次更新的時間戳記。 |
| `health_state` | `HealthState` 僅供輸出。NotebookRuntime 的健康狀態。 |
| `display_name` | `string` 必填。NotebookRuntime 的顯示名稱。名稱長度最多可為 128 個字元，可包含任何 UTF-8 字元。 |
| `description` | `string` NotebookRuntime 的說明。 |
| `service_account` | `string` 僅供輸出。已淘汰：此欄位已不再使用，改由「Agent Platform Notebook Service Account」（[service-PROJECT_NUMBER@gcp-sa-aiplatform-vm.iam.gserviceaccount.com](mailto:service-PROJECT_NUMBER@gcp-sa-aiplatform-vm.iam.gserviceaccount.com)）做為執行階段工作負載的身分。詳情請參閱 <https://cloud.google.com/iam/docs/service-agents#vertex-ai-notebook-service-account>。NotebookRuntime 工作負載執行時所用的服務帳戶。 |
| `runtime_state` | `RuntimeState` 僅供輸出。NotebookRuntime 的執行階段（執行個體）狀態。 |
| `is_upgradable` | `bool` 僅供輸出。NotebookRuntime 是否可升級。 |
| `labels` | `map<string, string>` 含有使用者定義中繼資料的標籤，用於整理您的 NotebookRuntime。 標籤鍵與值不得超過 64 個字元（Unicode 碼點），且只能包含小寫字母、數字、底線與連字號。 允許使用國際字元。 單一 NotebookRuntime 最多可關聯 64 個使用者標籤（不含系統標籤）。 如需更多資訊與標籤範例，請參閱 <https://goo.gl/xmQnxf>。 系統保留的標籤鍵以 "aiplatform.googleapis.com/" 為前綴，且不可變更。 NotebookRuntime 有下列系統標籤：- "aiplatform.googleapis.com/notebook_runtime_gce_instance_id"：僅供輸出，其值為 Compute Engine 執行個體 ID。- "aiplatform.googleapis.com/colab_enterprise_entry_service"：其值為 "bigquery" 或 "vertex"；若未提供，應為 "vertex"。 這是用來描述進入服務，可為 BigQuery 或 Vertex。 |
| `expiration_time` | `Timestamp` 僅供輸出。 此 NotebookRuntime 的到期時間戳記：1. 系統預先定義的 NotebookRuntime：建立後 24 小時。 到期後，系統預先定義的執行階段會遭到刪除。2. 使用者建立的 NotebookRuntime：上次升級後 6 個月。 到期後，使用者建立的執行階段會停止並允許升級。 |
| `version` | `string` 僅供輸出。NotebookRuntime 的 VM 作業系統映像檔版本。 |
| `notebook_runtime_type` | `NotebookRuntimeType` 僅供輸出。筆記本執行階段的類型。 |
| `machine_spec` | `MachineSpec` 僅供輸出。筆記本執行階段所使用之單一機器的規格。 |
| `data_persistent_disk_spec` | `PersistentDiskSpec` 僅供輸出。附加至筆記本執行階段做為資料磁碟儲存空間的 \[persistent disk\]\[https://cloud.google.com/compute/docs/disks/persistent-disks\] 規格。 |
| `network_spec` | `NetworkSpec` 僅供輸出。筆記本執行階段的網路規格。 |
| `idle_shutdown_config` | `NotebookIdleShutdownConfig` 僅供輸出。筆記本執行階段的閒置關機設定。 |
| `euc_config` | `NotebookEucConfig` 僅供輸出。筆記本執行階段的 EUC 設定。 |
| `shielded_vm_config` | `ShieldedVmConfig` 僅供輸出。執行階段 Shielded VM 規格。 |
| `network_tags[]` | `string` 選填。要新增至執行階段的 Compute Engine 標記（請參閱 [為執行個體加上標記](https://cloud.google.com/vpc/docs/add-remove-network-tags)）。 |
| `software_config` | `NotebookSoftwareConfig` 僅供輸出。筆記本執行階段的軟體設定。 |
| `encryption_spec` | `EncryptionSpec` 僅供輸出。筆記本執行階段的客戶自控加密金鑰規格。 |
| `satisfies_pzs` | `bool` 僅供輸出。保留供日後使用。 |
| `satisfies_pzi` | `bool` 僅供輸出。保留供日後使用。 |

## HealthState

NotebookRuntime 的子狀態，用於顯示健康狀態資訊。

| Enums ||
|---|---|
| `HEALTH_STATE_UNSPECIFIED` | 未指定健康狀態。 |
| `HEALTHY` | NotebookRuntime 處於健康狀態。適用於 ACTIVE 狀態。 |
| `UNHEALTHY` | NotebookRuntime 處於不健康狀態。適用於 ACTIVE 狀態。 |

## RuntimeState

NotebookRuntime 的子狀態，用於顯示執行階段狀態。NotebookRuntime 資源在這些子狀態下處於 ACTIVE 狀態。

| Enums ||
|---|---|
| `RUNTIME_STATE_UNSPECIFIED` | 未指定執行階段狀態。 |
| `RUNNING` | NotebookRuntime 處於執行中狀態。 |
| `BEING_STARTED` | NotebookRuntime 處於啟動中狀態。執行階段正從已停止狀態啟動時會處於此狀態。 |
| `BEING_STOPPED` | NotebookRuntime 處於停止中狀態。 |
| `STOPPED` | NotebookRuntime 處於已停止狀態。 |
| `BEING_UPGRADED` | NotebookRuntime 處於升級中狀態。正在升級過程中。 |
| `ERROR` | NotebookRuntime 無法正常啟動／停止。 |
| `INVALID` | NotebookRuntime 處於無效狀態。無法復原。 |

## NotebookRuntimeTemplate

範本會指定機器類型、執行階段版本、網路設定等執行階段設定。可從一個執行階段範本建立多個執行階段。

| Fields ||
|---|---|
| `name` | `string` NotebookRuntimeTemplate 的資源名稱。 |
| `display_name` | `string` 必填。NotebookRuntimeTemplate 的顯示名稱。名稱長度最多可為 128 個字元，可包含任何 UTF-8 字元。 |
| `description` | `string` NotebookRuntimeTemplate 的說明。 |
| `is_default (deprecated)` | `bool` > [!WARNING] > 此項目已淘汰！ 僅供輸出。 已淘汰：此欄位沒有任何作用。 請改用 notebook_runtime_type = 'ONE_CLICK'。 未指定時要使用的預設範本。 |
| `machine_spec` | `MachineSpec` 選填。不可變更。範本的單一機器規格。 |
| `data_persistent_disk_spec` | `PersistentDiskSpec` 選填。附加至執行階段做為資料磁碟儲存空間的 \[persistent disk\]\[https://cloud.google.com/compute/docs/disks/persistent-disks\] 規格。 |
| `network_spec` | `NetworkSpec` 選填。網路規格。 |
| `service_account (deprecated)` | `string` > [!WARNING] > 此項目已淘汰！ 已淘汰：此欄位會被忽略，執行階段工作負載身分會使用「Agent Platform Notebook Service Account」（[service-PROJECT_NUMBER@gcp-sa-aiplatform-vm.iam.gserviceaccount.com](mailto:service-PROJECT_NUMBER@gcp-sa-aiplatform-vm.iam.gserviceaccount.com)）。 詳情請參閱 <https://cloud.google.com/iam/docs/service-agents#vertex-ai-notebook-service-account>。 若為 NotebookExecutionJob，請改用 NotebookExecutionJob.service_account。 執行階段工作負載執行時所使用的服務帳戶。 您可以使用同一專案內的任何服務帳戶，但必須具備服務帳戶使用者權限，才能使用該執行個體。 若未指定，則使用 [Compute Engine 預設服務帳戶](https://cloud.google.com/compute/docs/access/service-accounts#default_service_account)。 |
| `etag` | `string` 用於執行一致的讀取-修改-寫入更新。如果未設定，將進行盲目「覆寫」更新。 |
| `labels` | `map<string, string>` 用於整理 NotebookRuntimeTemplate 的使用者定義中繼資料標籤。 標籤鍵與值不得超過 64 個字元（Unicode 碼點），且只能包含小寫字母、數字、底線與連字號。 允許使用國際字元。 如需更多資訊與標籤範例，請參閱 <https://goo.gl/xmQnxf>。 |
| `idle_shutdown_config` | `NotebookIdleShutdownConfig` NotebookRuntimeTemplate 的閒置關機設定。只有在啟用閒置關機時，才會設定此設定。 |
| `euc_config` | `NotebookEucConfig` NotebookRuntimeTemplate 的 EUC 設定。 |
| `create_time` | `Timestamp` 僅供輸出。 此 NotebookRuntimeTemplate 的建立時間戳記。 |
| `update_time` | `Timestamp` 僅供輸出。 此 NotebookRuntimeTemplate 最近一次更新的時間戳記。 |
| `notebook_runtime_type` | `NotebookRuntimeType` 選填。不可變更。筆記本執行階段範本的類型。 |
| `shielded_vm_config` | `ShieldedVmConfig` 選填。不可變更。執行階段 Shielded VM 規格。 |
| `network_tags[]` | `string` 選填。要新增至執行階段的 Compute Engine 標記（請參閱 [為執行個體加上標記](https://cloud.google.com/vpc/docs/add-remove-network-tags)）。 |
| `encryption_spec` | `EncryptionSpec` 筆記本執行階段的客戶自控加密金鑰規格。 |
| `software_config` | `NotebookSoftwareConfig` 選填。筆記本執行階段的筆記本軟體設定。 |

## NotebookRuntimeTemplateRef

指向 NotebookRuntimeTemplateRef。

| Fields ||
|---|---|
| `notebook_runtime_template` | `string` 不可變更。NotebookRuntimeTemplate 的資源名稱。 |

## NotebookRuntimeType

代表筆記本執行階段類型。

| Enums ||
|---|---|
| `NOTEBOOK_RUNTIME_TYPE_UNSPECIFIED` | 未指定筆記本執行階段類型，NotebookRuntimeType 將預設為 USER_DEFINED。 |
| `USER_DEFINED` | 使用者自訂設定的執行階段或範本。 |
| `ONE_CLICK` | 系統定義設定的執行階段或範本。 |

## NotebookSoftwareConfig

Notebook Software Config。當使用者在 UI 中進行軟體設定時，會將此設定傳遞給後端。

| Fields ||
|---|---|
| `env[]` | `EnvVar` 選填。要傳遞至容器的環境變數。上限為 100 個。 |
| `post_startup_script_config` | `PostStartupScriptConfig` 選填。啟動後指令碼設定。 |
| Union field `runtime_image`。Notebook 執行階段要使用的映像。 可以是版本名稱或自訂容器映像其中之一。 `runtime_image` 只能是下列其中之一： ||
| `colab_image` | `ColabImage` 選填。Google 代管的 NotebookRuntime colab 映像檔。 |

## OutputConfig

評估輸出的設定。

| Fields ||
|---|---|
| Union field `destination`。評估輸出的目的地。 `destination` 只能是下列其中之一： ||
| `gcs_destination` | `GcsDestination` 評估輸出的 Cloud Storage 目的地。 |

## OutputFieldSpec

指定每個產生的合成範例中所含單一欄位的屬性。這可協助模型瞭解應為每個欄位產生何種資料。

| Fields ||
|---|---|
| `field_name` | `string` 必填。 此欄位在所產生合成資料中的名稱，例如 "email_subject" 或 "customer_review"。 |
| `guidance` | `string` 選填。 針對大型語言模型、說明如何為此特定欄位產生內容的具體指示。雖然 LLM 有時可從欄位名稱推斷內容，但建議提供明確的指引。例如，對於名為 "review" 的欄位，指引可以是 "A positive review about a coffee maker." |
| `field_type` | `FieldType` 選填。 欄位的資料型別。若未設定，預設為 CONTENT。 |

## FieldType

此欄位預期的資料型別。這可協助模型以正確的格式產生內容。

| Enums ||
|---|---|
| `FIELD_TYPE_UNSPECIFIED` | 未指定欄位型別。預設為 CONTENT。 |
| `CONTENT` | 欄位可包含任何型別的內容，包括文字、圖片與音訊。 |
| `TEXT` | 欄位僅包含文字。 |
| `IMAGE` | 欄位包含圖片資料。 |
| `AUDIO` | 欄位包含音訊資料。 |

## OutputInfo

說明 EvaluationService 的輸出資訊。

| Fields ||
|---|---|
| Union field `output_location`。寫入評估輸出的輸出位置。 `output_location` 只能是下列其中之一： ||
| `gcs_output_directory` | `string` 僅供輸出。 所建立 Cloud Storage 目錄的完整路徑，評估結果和彙總結果會寫入其中。 |

## PSCAutomationConfig

用於在使用者專案中自動建立 PSC 端點的 PSC 設定。

| Fields ||
|---|---|
| `project_id` | `string` 必填。用來建立轉送規則的專案 ID。 |
| `network` | `string` 必填。Google Compute Engine [網路](https://cloud.google.com/compute/docs/networks-and-firewalls#networks)。[格式](https://cloud.google.com/compute/docs/reference/rest/v1/networks/get): `projects/{project}/global/networks/{network}`. |
| `ip_address` | `string` 僅供輸出。由 PSC 服務自動化建立的 IP 位址規則。 |
| `forwarding_rule` | `string` 僅供輸出。由 PSC 服務自動化建立的轉送規則。 |
| `state` | `PSCAutomationState` 僅供輸出。PSC 服務自動化的狀態。 |
| `error_message` | `string` 僅供輸出。如果 PSC 服務自動化失敗，顯示錯誤訊息。 |

## PSCAutomationState

PSC 服務自動化的狀態。

| Enums ||
|---|---|
| `PSC_AUTOMATION_STATE_UNSPECIFIED` | 不應使用。 |
| `PSC_AUTOMATION_STATE_SUCCESSFUL` | PSC 服務自動化已成功。 |
| `PSC_AUTOMATION_STATE_FAILED` | PSC 服務自動化已失敗。 |

## PairwiseChoice

成對預測自動評分器偏好。

| Enums ||
|---|---|
| `PAIRWISE_CHOICE_UNSPECIFIED` | 未指定的預測選擇。 |
| `BASELINE` | 基準預測勝出。 |
| `CANDIDATE` | 候選預測勝出 |
| `TIE` | 無法判定勝出者 |

## PairwiseMetricInput

pairwise 指標的輸入。

| Fields ||
|---|---|
| `metric_spec` | `PairwiseMetricSpec` 必填。 pairwise 指標的規格。 |
| `instance` | `PairwiseMetricInstance` 必填。 Pairwise metric 執行個體。 |

## PairwiseMetricInstance

pairwise metric 執行個體。通常一個執行個體對應評估資料集中的一列。

| Fields ||
|---|---|
| Union field `instance`。配對指標的執行個體。 `instance` 只能是下列其中之一： ||
| `json_instance` | `string` 以 JSON 字串指定的執行個體。json_instance 中應有字串鍵值對，以渲染 PairwiseMetricSpec.instance_prompt_template。 |
| `content_map_instance` | `ContentMap` 多模態輸入的鍵值內容，包括文字、圖片、影片、音訊與 PDF 等。鍵是指標提示範本中的預留位置，值則是多模態內容。 |

## PairwiseMetricResult

成對指標結果的規格。

| Fields ||
|---|---|
| `pairwise_choice` | `PairwiseChoice` 僅供輸出。成對指標選擇。 |
| `explanation` | `string` 僅供輸出。pairwise metric 分數的說明。 |
| `custom_output` | `CustomOutput` 僅供輸出。 自訂輸出的規格。 |

## PairwiseMetricSpec

成對指標的規格。

| Fields ||
|---|---|
| `candidate_response_field_name` | `string` 選填。 候選回應的欄位名稱。 |
| `baseline_response_field_name` | `string` 選填。 基準回應的欄位名稱。 |
| `custom_output_format_config` | `CustomOutputFormatConfig` 選填。 CustomOutputFormatConfig 可自訂指標輸出。設定此設定後，預設輸出會由原始輸出字串取代。 如果選擇自訂格式，`pairwise_choice` 和 `explanation` 欄位在對應的指標結果中會是空的。 |
| `metric_prompt_template` | `string` 必填。pairwise 指標的指標提示詞範本。 |
| `system_instruction` | `string` 選填。pairwise 指標的系統指令。 |

## PairwiseQuestionAnsweringQualityInput

pairwise question answering quality 指標的輸入。

| Fields ||
|---|---|
| `metric_spec` | `PairwiseQuestionAnsweringQualitySpec` 必填。 pairwise question answering quality score 指標的規格。 |
| `instance` | `PairwiseQuestionAnsweringQualityInstance` 必填。 Pairwise question answering quality 執行個體。 |

## PairwiseQuestionAnsweringQualityInstance

pairwise question answering quality 執行個體的規格。

| Fields ||
|---|---|
| `prediction` | `string` 必填。 候選模型的輸出。 |
| `baseline_prediction` | `string` 必填。 基準模型的輸出。 |
| `reference` | `string` 選填。 用來與預測結果比較的標準答案。 |
| `context` | `string` 必填。 用來回答問題的文字。 |
| `instruction` | `string` 必填。 供 LLM 使用的問答提示詞。 |

## PairwiseQuestionAnsweringQualityResult

pairwise question answering quality 結果的規格。

| Fields ||
|---|---|
| `pairwise_choice` | `PairwiseChoice` 僅供輸出。成對問答預測的選擇。 |
| `explanation` | `string` 僅供輸出。question answering quality 分數的說明。 |
| `confidence` | `float` 僅供輸出。question answering quality 分數的信賴度。 |

## PairwiseQuestionAnsweringQualitySpec

pairwise question answering quality score 指標的規格。

| Fields ||
|---|---|
| `use_reference` | `bool` 選填。 是否使用 instance.reference 來計算 question answering quality。 |
| `version` | `int32` 選填。 要用於評估的版本。 |

## PairwiseSummarizationQualityInput

pairwise summarization quality 指標的輸入。

| Fields ||
|---|---|
| `metric_spec` | `PairwiseSummarizationQualitySpec` 必填。 pairwise summarization quality score 指標的規格。 |
| `instance` | `PairwiseSummarizationQualityInstance` 必填。 Pairwise summarization quality 執行個體。 |

## PairwiseSummarizationQualityInstance

pairwise summarization quality 執行個體的規格。

| Fields ||
|---|---|
| `prediction` | `string` 必填。 候選模型的輸出。 |
| `baseline_prediction` | `string` 必填。 基準模型的輸出。 |
| `reference` | `string` 選填。 用來與預測結果比較的標準答案。 |
| `context` | `string` 必填。 要摘要的文字。 |
| `instruction` | `string` 必填。 供 LLM 使用的摘要提示詞。 |

## PairwiseSummarizationQualityResult

pairwise summarization quality 結果的規格。

| Fields ||
|---|---|
| `pairwise_choice` | `PairwiseChoice` 僅供輸出。成對摘要預測的選擇。 |
| `explanation` | `string` 僅供輸出。summarization quality 分數的說明。 |
| `confidence` | `float` 僅供輸出。summarization quality 分數的信賴度。 |

## PairwiseSummarizationQualitySpec

pairwise summarization quality score 指標的規格。

| Fields ||
|---|---|
| `use_reference` | `bool` 選填。 是否使用 instance.reference 來計算 pairwise summarization quality。 |
| `version` | `int32` 選填。 要用於評估的版本。 |

## Part

一種資料類型，包含屬於多部分 `Content` 訊息的媒體。

`Part` 由具有相關資料類型的資料組成。`Part` 必須包含 `Part.data` 中可接受的類型之一。

對於非文字媒體類型，如果 `inline_data` 或 `file_data` 欄位填入原始位元組，`Part` 必須具有固定的 IANA MIME 類型，以識別媒體的類型和子類型。

| Fields ||
|---|---|
| `thought` | `bool` 選填。表示 `part` 是否代表模型的思考過程或推理。 |
| `thought_signature` | `bytes` 選填。思考內容的不透明簽章，可在後續請求中重複使用。 |
| `media_resolution` | `MediaResolution` 每個部分的媒體解析度。輸入媒體的媒體解析度。 |
| `media_processing` | `MediaProcessing` 選填。 模型用來處理此部分的媒體的策略。 這個欄位僅對影片部分（`inline_data` 或 MIME 類型為影片的 `file_data`）有意義。 非影片部分會忽略這個欄位。 |
| Union field `data`。必填。 具有關聯資料類型的資料。 `data` 只能是下列其中之一： ||
| `text` | `string` 選填。 部分的文字內容。透過 VSCode Gemini Code Assist 擴充功能傳送時，對 @提及項目的參照會轉換為 Markdown 粗體文字。例如 `@my-repo` 會由 IDE 代理程式轉換為 `**my-repo**` 後傳送。 |
| `inline_data` | `Blob` 選填。此部分的內嵌資料內容。可用來在請求中加入圖片、音訊或影片。 |
| `file_data` | `FileData` 選填。此部分的 URI 式資料。可用來加入來自 Google Cloud Storage 的檔案。 |
| `function_call` | `FunctionCall` 選填。模型傳回的預測函式呼叫。其中包含要呼叫的函式名稱，以及要傳遞給該函式的引數。 |
| `function_response` | `FunctionResponse` 選填。函式呼叫的結果。用於向模型提供其預測之函式呼叫的結果。 |
| `executable_code` | `ExecutableCode` 選填。模型產生的程式碼，預計會被執行。 |
| `code_execution_result` | `CodeExecutionResult` 選填。執行 `ExecutableCode` 的結果。 |
| `tool_call` | `ToolCall` 選填。 伺服器端工具呼叫。 當模型預測應在伺服器上執行的工具呼叫時，就會填入這個欄位。 用戶端應將此訊息回傳給 API。 |
| `tool_response` | `ToolResponse` 選填。 伺服器端 `ToolCall` 執行的輸出。 用戶端會以執行對應 `ToolCall` 的結果填入這個欄位。 |
| Union field `metadata`。`metadata` 只能是下列其中之一： ||
| `video_metadata` | `VideoMetadata` 選填。影片中繼資料。只有在影片資料以 inline_data 或 file_data 形式呈現時，才應指定中繼資料。 |

## MediaProcessing

模型用來處理輸入媒體以利理解的策略。

| Enums ||
|---|---|
| `MEDIA_PROCESSING_UNSPECIFIED` | 預設值。 模型會使用其特定的預設處理策略。 |
| `STATIC` | 固定速率的影格擷取。 模型會以固定速率擷取影格，並將全部影格放入上下文。 |
| `AGENTIC` | 模型驅動的動態導覽。 模型會動態瀏覽媒體。 建議大多數使用情境採用此策略。 |

## ToolCall

模型回傳的預測伺服器端 `ToolCall`。 此訊息包含模型想要呼叫的工具的相關資訊。 用戶端不應執行此 `ToolCall`。 相反地，用戶端應在後續輪次中，於 `Content` 訊息內將此 `ToolCall` 連同對應的 `ToolResponse` 一起傳回給 API。

| Fields ||
|---|---|
| `id` | `string` 選填。 工具呼叫的唯一識別碼。 伺服器會回傳具有相符 `id` 的工具回應。 |
| `tool_type` | `ToolType` 選填。 所呼叫的工具類型。 |
| `args` | `Struct` 選填。 工具呼叫引數。 範例：{"arg1" : "value1", "arg2" : "value2" , ...} |

## ToolResponse

伺服器端 `ToolCall` 執行的輸出。 此訊息包含由模型的 `ToolCall` 所發起的工具呼叫的結果。 用戶端應在後續輪次中，於 `Content` 訊息內將此 `ToolResponse` 連同對應的 `ToolCall` 一起傳回給 API。

| Fields ||
|---|---|
| `id` | `string` 選填。 此回應所對應的工具呼叫識別碼。 |
| `tool_type` | `ToolType` 選填。 所呼叫的工具類型，與對應 `ToolCall` 中的 `tool_type` 相符。 |
| `response` | `Struct` 選填。 工具回應。 |

## MediaResolution

每個部分的媒體解析度。輸入媒體的媒體解析度。

| Fields ||
|---|---|
| Union field `value`。`value` 只能是下列其中之一： ||
| `level` | `Level` 用於指定媒體的 tokenization 品質。 |

## Level

媒體解析度層級。

| Enums ||
|---|---|
| `MEDIA_RESOLUTION_UNSPECIFIED` | 尚未設定媒體解析度。 |
| `MEDIA_RESOLUTION_LOW` | 媒體解析度設為低。 |
| `MEDIA_RESOLUTION_MEDIUM` | 媒體解析度設為中。 |
| `MEDIA_RESOLUTION_HIGH` | 媒體解析度設為高。 |
| `MEDIA_RESOLUTION_ULTRA_HIGH` | 媒體解析度設為超高。僅適用於圖片。 |

## PartialArg

函式呼叫的部分引數值。

| Fields ||
|---|---|
| `json_path` | `string` 必填。要串流之引數的 JSON Path (RFC 9535)。<https://datatracker.ietf.org/doc/html/rfc9535>。例如："$.foo.bar\[0\].data"。 |
| `will_continue` | `bool` 選填。是否不是相同 json_path 的最後一部分。如果為 true，預期接著會有另一個針對目前 json_path 的 PartialArg 訊息。 |
| Union field `delta`。串流傳輸中欄位值的差異量。 `delta` 只能是下列其中之一： ||
| `null_value` | `NullValue` 選填。代表 Null 值。 |
| `number_value` | `double` 選填。代表雙精度浮點數值。 |
| `string_value` | `string` 選填。代表字串值。 |
| `bool_value` | `bool` 選填。代表布林值。 |

## PauseModelDeploymentMonitoringJobRequest

`JobService.PauseModelDeploymentMonitoringJob` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。 要暫停的 ModelDeploymentMonitoringJob 資源名稱。 格式：`projects/{project}/locations/{location}/modelDeploymentMonitoringJobs/{model_deployment_monitoring_job}` |

## PauseSandboxEnvironmentOperationMetadata

與 \[SandboxEnvironmentService.PauseSandboxEnvironment\] 作業相關聯的中繼資料。

| Fields ||
|---|---|
| `generic_metadata` | `GenericOperationMetadata` 作業中繼資料的共通部分。 |

## PauseSandboxEnvironmentRequest

`SandboxEnvironmentService.PauseSandboxEnvironment` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。 要暫停的沙箱環境資源名稱。 格式：`projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}/sandboxEnvironments/{sandbox_environment}` |

## PauseScheduleRequest

`ScheduleService.PauseSchedule` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。要暫停的 Schedule 資源的名稱。格式：`projects/{project}/locations/{location}/schedules/{schedule}` |

## PersistentDiskSpec

代表 \[persistent disk\]\[https://cloud.google.com/compute/docs/disks/persistent-disks\] 與 \[hyperdisk\]\[https://cloud.google.com/compute/docs/disks/hyperdisks\] 選項的規格。

| Fields ||
|---|---|
| `disk_type` | `string` 磁碟類型（預設為 "pd-standard"）。 有效值："pd-ssd"（永續性磁碟固態硬碟） "pd-standard"（永續性磁碟硬碟） "pd-balanced"（平衡永續性磁碟） "pd-extreme"（極致永續性磁碟） "hyperdisk-balanced"（Hyperdisk Balanced） "hyperdisk-extreme"（Hyperdisk Extreme） "hyperdisk-balanced-high-availability"（Hyperdisk Balanced High Availability） "hyperdisk-ml"（Hyperdisk ML） "hyperdisk-throughput"（Hyperdisk Throughput） |
| `disk_size_gb` | `int64` 磁碟大小（以 GB 計，預設為 100GB）。 |

## PersistentResource

代表專供使用者執行自訂工作負載的長期資源。PersistentResource 可以有多個節點集區，每個節點集區可以有自己的機器規格。

| Fields ||
|---|---|
| `name` | `string` 不可變更。PersistentResource 的資源名稱。 |
| `display_name` | `string` 選填。PersistentResource 的顯示名稱。名稱長度最多可達 128 個字元，可由任何 UTF-8 字元組成。 |
| `resource_pools[]` | `ResourcePool` 必填。不同資源集區的規格。 |
| `state` | `State` 僅供輸出。Study 的詳細狀態。 |
| `error` | `Status` 僅供輸出。只有在 persistent resource 的狀態為 `STOPPING` 或 `ERROR` 時才會填入。 |
| `create_time` | `Timestamp` 僅供輸出。 PersistentResource 的建立時間。 |
| `start_time` | `Timestamp` 僅供輸出。 PersistentResource 首次進入 `RUNNING` 狀態的時間。 |
| `update_time` | `Timestamp` 僅供輸出。 PersistentResource 最近一次更新的時間。 |
| `labels` | `map<string, string>` 選填。 用來整理 PersistentResource 的使用者定義中繼資料標籤。 標籤鍵與值不得超過 64 個字元（Unicode 碼點），且只能包含小寫字母、數字、底線與連字號。 允許使用國際字元。 如需更多資訊與標籤範例，請參閱 <https://goo.gl/xmQnxf>。 |
| `network` | `string` 選填。 要與 Agent Platform 對等互連，以代管永續性資源的 Compute Engine [網路](https://docs.cloud.google.com/compute/docs/networks-and-firewalls#networks)完整名稱。 例如：`projects/12345/global/networks/myVPC`。 [格式](https://docs.cloud.google.com/compute/docs/reference/rest/v1/networks/insert.md.txt) 的形式為 `projects/{project}/global/networks/{network}`。 其中 {project} 是專案編號，例如 `12345`，而 {network} 是網路名稱。 若要指定此欄位，您必須已[為 Agent Platform 設定 VPC 網路對等互連](https://cloud.google.com/vertex-ai/docs/general/vpc-peering)。若未指定此欄位，資源不會與任何網路對等互連。 |
| `psc_interface_config` | `PscInterfaceConfig` 選填。PersistentResource 的 PSC-I 設定。 |
| `encryption_spec` | `EncryptionSpec` 選填。PersistentResource 的客戶自管加密金鑰規格。若已設定，此 PersistentResource 及其所有子資源都會以此金鑰保護。 |
| `resource_runtime_spec` | `ResourceRuntimeSpec` 選填。Persistent Resource 執行階段規格。例如，用於 Ray 叢集設定。 |
| `resource_runtime` | `ResourceRuntime` 僅供輸出。Persistent Resource 的執行階段資訊。 |
| `reserved_ip_ranges[]` | `string` 選填。 VPC 網路下所保留 IP 範圍的名稱清單，這些範圍可用於此永續性資源。 若有設定，我們會將永續性資源部署在所提供 IP 範圍內。 否則，永續性資源會部署到所提供 VPC 網路下的任何 IP 範圍。 範例：\['vertex-ai-ip-range'\]。 |
| `satisfies_pzs` | `bool` 僅供輸出。保留供日後使用。 |
| `satisfies_pzi` | `bool` 僅供輸出。保留供日後使用。 |

## State

描述 PersistentResource 的狀態。

| Enums ||
|---|---|
| `STATE_UNSPECIFIED` | 未設定。 |
| `PROVISIONING` | PROVISIONING 狀態表示 persistent resources 正在建立。 |
| `RUNNING` | RUNNING 狀態表示 persistent resource 狀況良好且可完全使用。 |
| `STOPPING` | STOPPING 狀態表示 persistent resource 正在刪除。 |
| `ERROR` | ERROR 狀態表示 persistent resource 可能無法使用。詳細資訊請參閱 `error` 欄位。 |
| `REBOOTING` | REBOOTING 狀態表示 persistent resource 正在重新啟動（PR 目前無法使用，但預期稍後會再次就緒）。 |
| `UPDATING` | UPDATING 狀態表示 persistent resource 正在更新。 |

## PipelineFailurePolicy

代表管道的失敗政策。目前管道的預設行為是持續執行，直到沒有更多工作可以執行為止，也就是 PIPELINE_FAILURE_POLICY_FAIL_SLOW。不過，如果管道設為 PIPELINE_FAILURE_POLICY_FAIL_FAST，當有工作失敗時，管道會停止排程任何新工作。已排程的工作會繼續執行至完成。

| Enums ||
|---|---|
| `PIPELINE_FAILURE_POLICY_UNSPECIFIED` | 預設值，遵循緩慢失敗行為。 |
| `PIPELINE_FAILURE_POLICY_FAIL_SLOW` | 表示管線應繼續執行，直到所有可能的工作皆已排程並完成。 |
| `PIPELINE_FAILURE_POLICY_FAIL_FAST` | 表示管線應在某個工作失敗後停止排程新工作。 |

## PipelineJob

機器學習 PipelineJob 的執行個體。

| Fields ||
|---|---|
| `name` | `string` 僅供輸出。PipelineJob 的資源名稱。 |
| `display_name` | `string` Pipeline 的顯示名稱。名稱長度最多可為 128 個字元，可包含任何 UTF-8 字元。 |
| `create_time` | `Timestamp` 僅供輸出。管線建立的時間。 |
| `start_time` | `Timestamp` 僅供輸出。管線開始的時間。 |
| `end_time` | `Timestamp` 僅供輸出。管線結束的時間。 |
| `update_time` | `Timestamp` 僅供輸出。 此 PipelineJob 最近一次更新的時間戳記。 |
| `pipeline_spec` | `Struct` 管道的編譯定義，以 `JSON` 物件表示。定義管道的結構，包含其元件、工作與參數。此規格是透過使用 `Python` 編譯以 `Kubeflow Pipelines SDK` 定義的管道函式所產生。 |
| `state` | `PipelineState` 僅供輸出。作業的詳細狀態。 |
| `job_detail` | `PipelineJobDetail` 僅供輸出。管道執行的詳細資料。清單檢視中不提供。 |
| `error` | `Status` 僅供輸出。管道執行期間發生的錯誤。僅在管道狀態為 FAILED 或 CANCELLED 時填入。 |
| `labels` | `map<string, string>` 用於整理 PipelineJob 的使用者定義中繼資料標籤。 標籤鍵與值不得超過 64 個字元（Unicode 碼點），且只能包含小寫字母、數字、底線與連字號。 允許使用國際字元。 如需更多資訊與標籤範例，請參閱 <https://goo.gl/xmQnxf>。 請注意，Agent Platform Pipelines 有一些保留的標籤鍵。- `vertex-ai-pipelines-run-billing-id`，使用者設定的值會遭到覆寫。 |
| `runtime_config` | `RuntimeConfig` 管道的執行階段設定。 |
| `encryption_spec` | `EncryptionSpec` pipelineJob 的客戶代管加密金鑰規格。若有設定，此 PipelineJob 及其所有子資源都會受到此金鑰保護。 |
| `service_account` | `string` 管道工作負載執行時所用的服務帳戶。若未指定，將使用專案中的 Compute Engine 預設服務帳戶。請參閱 <https://cloud.google.com/compute/docs/access/service-accounts#default_service_account>。啟動管道的使用者必須具備此服務帳戶的 `iam.serviceAccounts.actAs` 權限。 |
| `network` | `string` Pipeline Job 工作負載應與之對等互連的 Compute Engine [網路](https://docs.cloud.google.com/compute/docs/networks-and-firewalls#networks)完整名稱。 例如：`projects/12345/global/networks/myVPC`。 [格式](https://docs.cloud.google.com/compute/docs/reference/rest/v1/networks/insert.md.txt) 的形式為 `projects/{project}/global/networks/{network}`。 其中 {project} 是專案編號，例如 `12345`，而 {network} 是網路名稱。 網路必須已設定私人服務存取。 Pipeline 工作會將網路設定套用至所啟動的 Google Cloud 資源（若有套用），例如 Agent Platform Training 或 Dataflow 工作。 若未指定，工作負載不會與任何網路對等互連。 |
| `reserved_ip_ranges[]` | `string` 可用於此 Pipeline Job 工作負載的 VPC 網路下預留 IP 範圍名稱清單。若有設定，我們會在提供的 IP 範圍內部署 Pipeline Job 的工作負載。否則，工作會部署至所提供 VPC 網路下的任何 IP 範圍。Example: \['vertex-ai-ip-range'\]. |
| `psc_interface_config` | `PscInterfaceConfig` 選填。PipelineJob 的 PSC-I 設定。 |
| `template_uri` | `string` 若 `PipelineJob.pipeline_spec` 為空，會從此處下載範本的範本 URI。目前僅支援來自 Vertex Template Registry \& Gallery 的 URI。請參閱 <https://cloud.google.com/vertex-ai/docs/pipelines/create-pipeline-template>。 |
| `template_metadata` | `PipelineTemplateMetadata` 僅供輸出。Pipeline template metadata.如果 `PipelineJob.template_uri` 來自支援的範本登錄，系統會填入相關欄位。 |
| `schedule_name` | `string` 僅供輸出。排程資源名稱。僅在 Pipeline 由 Schedule API 建立時傳回。 |
| `preflight_validations` | `bool` 選填。是否在建立工作前執行元件層級驗證。 |

## RuntimeConfig

PipelineJob 的執行階段設定。

| Fields ||
|---|---|
| `parameters (deprecated)` | ``map<string, `Value`>`` > [!WARNING] > 此項目已淘汰！ 已淘汰。 請改用 `RuntimeConfig.parameter_values`。 PipelineJob 的執行階段參數。 這些參數會傳入 `PipelineJob.pipeline_spec`，在執行階段取代佔位符。 此欄位供使用 `PipelineJob.pipeline_spec.schema_version` 2.0.0 或更低版本建構的管線使用，例如使用 Kubeflow Pipelines SDK 1.8 或更低版本建構的管線。 |
| `gcs_output_directory` | `string` 必填。Cloud Storage 值區中的路徑，系統會將其視為管道的根輸出目錄。系統會使用此路徑產生輸出成品的路徑。成品路徑會在指定的輸出目錄下，以子路徑模式 `{job_id}/{task_id}/{output_key}` 產生。此管道中指定的服務帳戶必須具備此值區的 `storage.objects.get` 與 `storage.objects.create` 權限。 |
| `parameter_values` | ``map<string, `Value`>`` PipelineJob 的執行階段參數。 這些參數會傳入 `PipelineJob.pipeline_spec`，在執行階段取代佔位符。 此欄位供使用 `PipelineJob.pipeline_spec.schema_version` 2.1.0 建構的管線使用，例如使用 Kubeflow Pipelines SDK 1.9 或更高版本及 v2 DSL 建構的管線。 |
| `failure_policy` | `PipelineFailurePolicy` 代表管道的失敗政策。目前管道的預設行為是持續執行，直到沒有更多工作可以執行為止，也就是 PIPELINE_FAILURE_POLICY_FAIL_SLOW。不過，如果管道設為 PIPELINE_FAILURE_POLICY_FAIL_FAST，當有工作失敗時，管道會停止排程任何新工作。已排程的工作會繼續執行至完成。 |
| `input_artifacts` | ``map<string, `InputArtifact`>`` PipelineJob 的執行階段構件。鍵為輸入構件名稱，值為 InputArtifact 其中之一。 |

## InputArtifact

輸入構件的類型。

| Fields ||
|---|---|
| Union field `kind`。`kind` 只能是下列其中之一： ||
| `artifact_id` | `string` 來自 MLMD 的成品資源 ID。亦即成品資源名稱的最後一部分：`projects/{project}/locations/{location}/metadataStores/default/artifacts/{artifact_id}`。成品必須與管道位於相同的專案、位置與預設中繼資料存放區。 |

## PipelineJobDetail

管線作業的執行階段詳細資訊。

| Fields ||
|---|---|
| `pipeline_context` | `Context` 僅供輸出。管道的上下文。 |
| `pipeline_run_context` | `Context` 僅供輸出。目前管道執行的上下文。 |
| `task_details[]` | `PipelineTaskDetail` 僅供輸出。管道下工作的執行階段詳細資料。 |

## PipelineState

描述管線的狀態。

| Enums ||
|---|---|
| `PIPELINE_STATE_UNSPECIFIED` | 管線狀態未指定。 |
| `PIPELINE_STATE_QUEUED` | 管線已建立或已繼續，處理尚未開始。 |
| `PIPELINE_STATE_PENDING` | 服務正在準備執行管線。 |
| `PIPELINE_STATE_RUNNING` | 管線正在執行中。 |
| `PIPELINE_STATE_SUCCEEDED` | 管線已成功完成。 |
| `PIPELINE_STATE_FAILED` | 管線失敗。 |
| `PIPELINE_STATE_CANCELLING` | 管線正在取消中。自此狀態起，管線只能進入 PIPELINE_STATE_SUCCEEDED、PIPELINE_STATE_FAILED 或 PIPELINE_STATE_CANCELLED。 |
| `PIPELINE_STATE_CANCELLED` | 管線已被取消。 |
| `PIPELINE_STATE_PAUSED` | 管線已停止，可以繼續。 |

## PipelineTaskDetail

工作執行的執行階段詳細資訊。

| Fields ||
|---|---|
| `task_id` | `int64` 僅供輸出。系統產生的工作 ID。 |
| `parent_task_id` | `int64` 僅供輸出。若工作位於元件範圍內，父工作的 ID。若工作位於根層級，則為空。 |
| `task_name` | `string` 僅供輸出。在 `pipeline_spec` 中定義的工作的使用者指定名稱。 |
| `create_time` | `Timestamp` 僅供輸出。工作建立的時間。 |
| `start_time` | `Timestamp` 僅供輸出。工作開始的時間。 |
| `end_time` | `Timestamp` 僅供輸出。工作結束的時間。 |
| `executor_detail` | `PipelineTaskExecutorDetail` 僅供輸出。The detailed execution info. |
| `state` | `State` 僅供輸出。工作狀態。 |
| `execution` | `Execution` 僅供輸出。工作的執行中繼資料。 |
| `error` | `Status` 僅供輸出。工作執行期間發生的錯誤。僅在工作狀態為 FAILED 或 CANCELLED 時填入。 |
| `pipeline_task_status[]` | `PipelineTaskStatus` 僅供輸出。工作狀態清單。此欄位會記錄工作狀態隨時間的變化。 |
| `inputs` | ``map<string, `ArtifactList`>`` 僅供輸出。工作的執行階段輸入構件。 |
| `outputs` | ``map<string, `ArtifactList`>`` 僅供輸出。工作的執行階段輸出構件。 |
| `task_unique_name` | `string` 僅供輸出。工作的唯一名稱。此欄位用於重新執行管道工作。Console UI 與 Agent Platform SDK 將支援觸發管道工作重新執行。此名稱是將所有父工作名稱與工作名稱串連而成。舉例來說，如果名為 "child_task" 的工作有父工作 "parent_task_1"，而 parent task 1 的父工作為 "parent_task_2"，則工作唯一名稱為 "parent_task_2.parent_task_1.child_task"。 |

## ArtifactList

構件中繼資料清單。

| Fields ||
|---|---|
| `artifacts[]` | `Artifact` 僅供輸出。成品中繼資料清單。 |

## PipelineTaskStatus

工作狀態的單一記錄。

| Fields ||
|---|---|
| `update_time` | `Timestamp` 僅供輸出。此狀態的更新時間。 |
| `state` | `State` 僅供輸出。工作的狀態。 |
| `error` | `Status` 僅供輸出。此狀態期間發生的錯誤。當狀態為任何非最終狀態 (PENDING/RUNNING/CANCELLING) 或 FAILED 狀態時，可能會設定此欄位。如果狀態為 FAILED，此處的錯誤是最終錯誤，不會重試。如果狀態為非最終狀態，該錯誤表示正在重試的系統錯誤。 |

## State

指定 TaskExecution 的狀態

| Enums ||
|---|---|
| `STATE_UNSPECIFIED` | 未指定。 |
| `PENDING` | 指定工作處於待處理狀態。 |
| `RUNNING` | 指定工作正在執行。 |
| `SUCCEEDED` | 指定工作已成功完成。 |
| `CANCEL_PENDING` | 指定工作取消處於待處理狀態。 |
| `CANCELLING` | 指定工作正在取消。 |
| `CANCELLED` | 指定工作已取消。 |
| `FAILED` | 指定工作失敗。 |
| `SKIPPED` | 指定工作因快取命中而略過。 |
| `NOT_TRIGGERED` | 表示任務未觸發，因為未滿足任務的觸發政策。 觸發政策指定於 `PipelineJob.pipeline_spec` 的 `condition` 欄位中。 |

## PipelineTaskExecutorDetail

管線執行器的執行階段詳細資訊。

| Fields ||
|---|---|
| Union field `details`。`details` 只能是下列其中之一： ||
| `container_detail` | `ContainerDetail` 僅供輸出。容器執行器的詳細資訊。 |
| `custom_job_detail` | `CustomJobDetail` 僅供輸出。自訂工作執行器的詳細資訊。 |

## ContainerDetail

容器執行的詳細資訊。包含容器執行生命週期的作業名稱。

| Fields ||
|---|---|
| `main_job` | `string` 僅供輸出。主要容器執行的 `CustomJob` 名稱。 |
| `pre_caching_check_job` | `string` 僅供輸出。預先快取檢查容器執行的 `CustomJob` 名稱。如果 `PipelineJob.pipeline_spec` 在生命週期事件中指定了 `pre_caching_check` 掛鉤，此工作即可使用。 |
| `failed_main_jobs[]` | `string` 僅供輸出。先前失敗的主要容器執行 `CustomJob` 的名稱。清單包含所有嘗試，依時間先後順序排列。 |
| `failed_pre_caching_check_jobs[]` | `string` 僅供輸出。先前失敗的預先快取檢查容器執行 `CustomJob` 的名稱。如果 `PipelineJob.pipeline_spec` 在生命週期事件中指定了 `pre_caching_check` 掛鉤，此工作即可使用。清單包含所有嘗試，依時間先後順序排列。 |

## CustomJobDetail

自訂作業執行器的詳細資訊。

| Fields ||
|---|---|
| `job` | `string` 僅供輸出。`CustomJob` 的名稱。 |
| `failed_jobs[]` | `string` 僅供輸出。先前失敗的 `CustomJob` 名稱。清單包含所有嘗試，依時間先後順序排列。 |

## PipelineTemplateMetadata

如果 `PipelineJob.template_uri` 來自支援的範本登錄檔，則為管道範本中繼資料。 目前唯一支援的登錄檔是 Artifact Registry。

| Fields ||
|---|---|
| `version` | `string` 成品登錄中的 version_name。如果 `PipelineJob.template_uri` 來自支援的範本登錄，輸出中一律會顯示此欄位。格式為 "sha256:abcdef123456..."。 |

## PointwiseMetricInput

pointwise 指標的輸入。

| Fields ||
|---|---|
| `metric_spec` | `PointwiseMetricSpec` 必填。 pointwise 指標的規格。 |
| `instance` | `PointwiseMetricInstance` 必填。 Pointwise metric 執行個體。 |

## PointwiseMetricInstance

pointwise metric 執行個體。通常一個執行個體對應評估資料集中的一列。

| Fields ||
|---|---|
| Union field `instance`。逐點指標的執行個體。 `instance` 只能是下列其中之一： ||
| `json_instance` | `string` 以 JSON 字串指定的執行個體。json_instance 中應有字串鍵值對，以渲染 PointwiseMetricSpec.instance_prompt_template。 |
| `content_map_instance` | `ContentMap` 多模態輸入的鍵值內容，包括文字、圖片、影片、音訊與 PDF 等。鍵是指標提示範本中的預留位置，值則是多模態內容。 |

## PointwiseMetricResult

逐點指標結果的規格。

| Fields ||
|---|---|
| `explanation` | `string` 僅供輸出。逐點指標分數的說明。 |
| `custom_output` | `CustomOutput` 僅供輸出。 自訂輸出的規格。 |
| `score` | `float` 僅供輸出。Pointwise metric 分數。 |

## PointwiseMetricSpec

逐點指標的規格。

| Fields ||
|---|---|
| `custom_output_format_config` | `CustomOutputFormatConfig` 選填。 CustomOutputFormatConfig 可自訂指標輸出。根據預設，指標會傳回分數與說明。設定此設定後，預設輸出會由下列其中一項取代：- 原始輸出字串。- 根據使用者定義結構描述解析的輸出。如果選擇自訂格式，`score` 和 `explanation` 欄位在對應的指標結果中會是空的。 |
| `metric_prompt_template` | `string` 必填。pointwise 指標的指標提示詞範本。 |
| `system_instruction` | `string` 選填。pointwise 指標的系統指令。 |

## Port

表示容器中的網路通訊埠。

| Fields ||
|---|---|
| `container_port` | `int32` 要在 Pod 的 IP 位址上公開的埠號。必須是有效的埠號，介於 1 到 65535（含）之間。 |

## PostStartupScriptConfig

啟動後指令碼設定。

| Fields ||
|---|---|
| `post_startup_script` | `string` 選填。執行階段啟動後要執行的啟動後指令碼。 |
| `post_startup_script_url` | `string` 選填。要下載的啟動後指令碼網址。範例：`gs://bucket/script.sh` |
| `post_startup_script_behavior` | `PostStartupScriptBehavior` 選填。定義下載與執行行為的啟動後指令碼行為。 |

## PostStartupScriptBehavior

代表筆記本執行階段啟動後指令碼行為。

| Enums ||
|---|---|
| `POST_STARTUP_SCRIPT_BEHAVIOR_UNSPECIFIED` | 未指定啟動後指令碼行為。 |
| `RUN_ONCE` | 在執行階段啟動後執行一次啟動後指令碼。 |
| `RUN_EVERY_START` | 在執行階段停止後執行啟動後指令碼。 |
| `DOWNLOAD_AND_RUN_EVERY_START` | 每次啟動執行階段時下載並執行啟動後指令碼。 |

## PreTunedModel

用於連續微調的預先微調模型。

| Fields ||
|---|---|
| `tuned_model_name` | `string` Model 的資源名稱。例如，指定版本 ID 或別名的模型資源名稱：`projects/{project}/locations/{location}/models/{model}@{version_id}` `projects/{project}/locations/{location}/models/{model}@{alias}` 或者省略版本 ID 以使用預設版本：`projects/{project}/locations/{location}/models/{model}` |
| `checkpoint_id` | `string` 選填。來源檢查點 ID。若未指定，將使用預設檢查點。 |
| `base_model` | `string` 僅供輸出。此 `PreTunedModel` 微調來源的基礎模型名稱。 |

## PrebuiltVoiceConfig

預先建立的語音設定。

| Fields ||
|---|---|
| `voice_name` | `string` 要使用的預建語音名稱。 |

## PredefinedMetricSpec

預先定義指標的規格。

| Fields ||
|---|---|
| `metric_spec_name` | `string` 必填。預先定義指標的名稱，例如 "instruction_following_v1" 或 "text_quality_v1"。 |
| `metric_spec_parameters` | `Struct` 選填。 執行預先定義指標所需的參數。 |

## PredefinedSplit

依據提供的鍵的值，將輸入資料指派至訓練、驗證與測試集。

僅支援表格型 Dataset。

| Fields ||
|---|---|
| `key` | `string` 必填。此鍵是 Dataset 其中一個資料欄的名稱。鍵的值（標籤值或資料欄中的值）必須為 {`training`、`validation`、`test`} 其中之一，並決定該筆資料指派至哪個集合。若某筆資料缺少此鍵或值無效，該筆資料會被管線忽略。 |

## PredictRequest

`PredictionService.Predict` 的請求訊息。

| Fields ||
|---|---|
| `endpoint` | `string` 必填。 要求提供預測服務的 publisher model 或端點資源名稱。 對於 Embedding 或 Veo 等 Google 模型，請使用 publisher model 格式。 對於微調模型或部署至 Agent Platform 端點的其他模型，請使用端點格式。- publisher model 格式：`projects/{project}/locations/{location}/publishers/google/models/{model}` - 端點格式：`projects/{project}/locations/{location}/endpoints/{endpoint}` |
| `instances[]` | `Value` 必填。 做為預測呼叫輸入的執行個體。 DeployedModel 對每個請求可支援的執行個體數量可能設有上限；超過上限時，若為 AutoML 模型，預測呼叫會發生錯誤；若為客戶建立的模型，行為則如該模型文件所述。 每個執行個體的結構定義取決於請求類型。 - 對文字嵌入模型的生成式 AI 請求，請參閱 `TextEmbeddingPredictionInstance` - 對多模態嵌入模型的生成式 AI 請求，請參閱 `VisionEmbeddingModelInstance` - 對 Veo 模型的影片生成請求，請參閱 `VideoGenerationModelInstance` - 對已部署自訂模型的傳統機器學習請求，任何單一執行個體的結構定義由模型的 `instanceSchemaUri` 定義。 |
| `parameters` | `Value` 控管預測的參數。 每個參數的結構定義取決於請求類型。 - 對文字嵌入模型的生成式 AI 請求，請參閱 `TextEmbeddingPredictionParams` - 對多模態嵌入模型的生成式 AI 請求，請參閱 `VisionEmbeddingModelParams` - 對 Veo 模型的影片生成請求，請參閱 `VideoGenerationModelParams` - 對已部署自訂模型的傳統機器學習請求，參數的結構定義由模型的 `parametersSchemaUri` 定義。 |
| `labels` | `map<string, string>` 選填。僅供 Imagen 計費使用的使用者標籤。只有 Imagen 支援標籤。其他使用情境會忽略此欄位。 |

## PredictRequestResponseLoggingConfig

將請求-回應記錄至 BigQuery 資料表的設定。

| Fields ||
|---|---|
| `enabled` | `bool` 是否啟用記錄。 |
| `sampling_rate` | `double` 要記錄的請求百分比，以範圍 (0,1\] 內的小數表示。 |
| `bigquery_destination` | `BigQueryDestination` 用於記錄的 BigQuery 資料表。如果僅提供專案，系統會建立一個新的資料集，名稱為 `logging_<endpoint-display-name>_<endpoint-id>`，其中名稱會改為與 BigQuery 資料集名稱相容（例如大多數特殊字元會變成底線）。如果未提供資料表名稱，系統會建立一個名為 `request_response_logging` 的新資料表 |

## PredictResponse

`PredictionService.Predict` 的回應訊息。

| Fields ||
|---|---|
| `predictions[]` | `Value` 屬於預測呼叫輸出之預測結果。 每個預測的結構定義取決於請求類型。 - 對文字嵌入模型的生成式 AI 請求，請參閱 `TextEmbeddingPredictionResult` - 對多模態嵌入模型的生成式 AI 請求，請參閱 `VisionEmbeddingModelResult` - 對 Veo 模型的影片生成請求，請參閱 `VideoGenerationModelResult` - 對已部署自訂模型的傳統機器學習請求，每個預測的結構定義由模型的 `predictionSchemaUri` 定義。 |
| `deployed_model_id` | `string` 提供此預測之 Endpoint 的 DeployedModel ID。 |
| `model` | `string` 僅供輸出。這個預測所命中的 DeployedModel 所部署的 Model 的資源名稱。 |
| `model_version_id` | `string` 僅供輸出。 此預測所命中、以 DeployedModel 形式部署的 Model 版本 ID。 |
| `model_display_name` | `string` 僅供輸出。 此預測所命中、以 DeployedModel 形式部署的 Model 的 `display name`。 |
| `metadata` | `Value` 僅供輸出。模型傳回的請求層級中繼資料。中繼資料的類型取決於模型的實作方式。 |

## PredictSchemata

包含透過 `PredictionService.Predict`、`PredictionService.Explain` 與 `BatchPredictionJob` 在 Model 的預測與說明中使用之結構描述。

| Fields ||
|---|---|
| `instance_schema_uri` | `string` 不可變更。指向儲存在 Google Cloud Storage 上、描述單一執行個體格式的 YAML 檔案，這些執行個體用於 `PredictRequest.instances`, `ExplainRequest.instances` 與 `BatchPredictionJob.input_config`. 結構定義為 OpenAPI 3.0.2 [結構描述物件](https://github.com/OAI/OpenAPI-Specification/blob/main/versions/3.0.2.md#schemaObject)。AutoML Models 一律由 Agent Platform 填入此欄位。注意：輸出時提供的 URI 將不可變更，且可能與輸入時提供的 URI 不同，包括 URI 配置。輸出 URI 將指向使用者僅具有讀取權限的位置。 |
| `parameters_schema_uri` | `string` 不可變更。指向儲存在 Google Cloud Storage 上的 YAML 檔案，該檔案描述預測與解釋的參數，透過 `PredictRequest.parameters`, `ExplainRequest.parameters` 與 `BatchPredictionJob.model_parameters`. 結構定義為 OpenAPI 3.0.2 [結構描述物件](https://github.com/OAI/OpenAPI-Specification/blob/main/versions/3.0.2.md#schemaObject). AutoML Models 的此欄位一律由 Agent Platform 填入；若不支援任何參數，則會將其設為空字串。注意：輸出時提供的 URI 將不可變更，且可能與輸入時提供的 URI 不同（包括 URI scheme）。輸出 URI 將指向使用者僅具有讀取權限的位置。 |
| `prediction_schema_uri` | `string` 不可變更。指向儲存在 Google Cloud Storage 上的 YAML 檔案，該檔案說明此 Model 所產生之單一預測的格式，這些預測會透過 `PredictResponse.predictions`, `ExplainResponse.explanations`，和 `BatchPredictionJob.output_config`. 結構定義為 OpenAPI 3.0.2 [結構描述物件](https://github.com/OAI/OpenAPI-Specification/blob/main/versions/3.0.2.md#schemaObject)。AutoML Models 一律由 Agent Platform 填入此欄位。注意：輸出時提供的 URI 將不可變更，且可能與輸入時提供的 URI 不同，包括 URI 配置。輸出 URI 將指向使用者僅具有讀取權限的位置。 |

## Presets

以範例為基礎的解釋預設集設定

| Fields ||
|---|---|
| `modality` | `Modality` 上傳模型的模態，會自動為基礎範例索引與查詢設定距離量測與特徵正規化。如果您的模型無法完全符合其中一種類型，選擇最接近的類型即可。 |
| `query` | `Query` 預設選項，用於控制查詢範例時的速度與精確度取捨參數。如果省略，預設為 `PRECISE`。 |

## Modality

預設集選項，用來控制不同模態的參數

| Enums ||
|---|---|
| `MODALITY_UNSPECIFIED` | 不應設定。新增作為列舉的建議最佳做法 |
| `IMAGE` | IMAGE 模態 |
| `TEXT` | TEXT 模態 |
| `TABULAR` | TABULAR 模態 |

## Query

預設集選項，用來控制查詢速度與精確度取捨的參數

| Enums ||
|---|---|
| `PRECISE` | 更精確的鄰居，但取捨是回應較慢。 |
| `FAST` | 更快的回應，但取捨是鄰居較不精確。 |

## PrivateEndpoints

PrivateEndpoints proto 用於提供路徑，讓使用者私下傳送請求。 若要透過私人服務存取傳送請求，請使用 predict_http_uri、explain_http_uri 或 health_http_uri。 若要透過 Private Service Connect 傳送請求，請使用 service_attachment。

| Fields ||
|---|---|
| `predict_http_uri` | `string` 僅供輸出。用來傳送預測請求的 Http(s) 路徑。 |
| `explain_http_uri` | `string` 僅供輸出。用來傳送解釋請求的 Http(s) 路徑。 |
| `health_http_uri` | `string` 僅供輸出。用來傳送健康狀態檢查請求的 Http(s) 路徑。 |
| `service_attachment` | `string` 僅供輸出。服務附件資源的名稱。如果已啟用私人服務連線，系統會填入此欄位。 |

## PrivateServiceConnectConfig

代表 Private Service Connect 的設定。

| Fields ||
|---|---|
| `enable_private_service_connect` | `bool` 必填。如果為 true，透過私人服務連線公開 IndexEndpoint。 |
| `project_allowlist[]` | `string` 轉送規則將以服務附件為目標的專案清單。 |
| `psc_automation_configs[]` | `PSCAutomationConfig` 選填。將建立 PSC 端點的專案與網路清單。此欄位僅用於線上推論（預測）。 |
| `service_attachment` | `string` 僅供輸出。產生的服務附件資源名稱。只有在 Endpoint 部署時使用 PrivateServiceConnect，才會填入此欄位。 |

## ProactivityConfig

設定模型的主動性。 主動性決定模型應如何回應輸入。 啟用主動性後，模型可以選擇忽略不相關的輸入、回應上下文線索，並在未明確提示的情況下生成內容。 這在音訊和視訊等串流用途中，有助於提供更自然、更接近真人的互動。

| Fields ||
|---|---|
| `proactive_audio` | `bool` 選填。 若啟用，模型可主動回應音訊輸入，例如忽略不符合上下文的語音。 |

## Probe

Probe 描述要對容器執行的健康狀態檢查，以判斷容器是否存活或已就緒可接收流量。

| Fields ||
|---|---|
| `period_seconds` | `int32` 執行探測的頻率（秒）。預設為 10 秒。最小值為 1。必須小於 timeout_seconds。對應至 Kubernetes 探測引數 'periodSeconds'。 |
| `timeout_seconds` | `int32` 探測逾時後的秒數。預設為 1 秒。最小值為 1。必須大於或等於 period_seconds。對應至 Kubernetes 探測引數「timeoutSeconds」。 |
| `failure_threshold` | `int32` 探測被視為失敗前的連續失敗次數。預設為 3。最小值為 1。對應至 Kubernetes 探測引數 'failureThreshold'。 |
| `success_threshold` | `int32` 探測被視為成功前的連續成功次數。預設為 1。最小值為 1。對應至 Kubernetes 探測引數 'successThreshold'。 |
| `initial_delay_seconds` | `int32` 啟動探測前要等待的秒數。預設為 0。最小值為 0。對應至 Kubernetes 探測引數 'initialDelaySeconds'。 |
| Union field `probe_type`。`probe_type` 只能是下列其中之一： ||
| `exec` | `ExecAction` ExecAction 會執行命令來探查容器的健康狀態。 |
| `http_get` | `HttpGetAction` HttpGetAction 會傳送 HTTP GET 請求來探查容器的健康狀態。 |
| `grpc` | `GrpcAction` GrpcAction 會傳送 gRPC 請求來探查容器的健康狀態。 |
| `tcp_socket` | `TcpSocketAction` TcpSocketAction 會透過開啟 TCP 通訊端連線來探查容器的健康狀態。 |

## ExecAction

ExecAction 會指定要執行的指令。

| Fields ||
|---|---|
| `command[]` | `string` 要在容器內執行的命令列，該命令的工作目錄是容器檔案系統中的 root（'/'）。此命令會直接以 exec 執行，不會在 shell 內執行，因此傳統 shell 指令（'\|' 等）無法運作。若要使用 shell，必須明確呼叫該 shell。結束狀態為 0 會視為存活／健康，非零則視為不健康。 |

## GrpcAction

GrpcAction 會使用 gRPC 服務檢查容器的健康狀態。

| Fields ||
|---|---|
| `port` | `int32` gRPC 服務的埠號。數字必須介於 1 到 65535 的範圍內。 |
| `service` | `string` Service 是要放入 gRPC HealthCheckRequest 的服務名稱。 請參閱 <https://github.com/grpc/grpc/blob/master/doc/health-checking.md>。若未指定此項，預設行為由 gRPC 定義。 |

## HttpGetAction

HttpGetAction 描述以 HTTP Get 請求為基礎的動作。

| Fields ||
|---|---|
| `path` | `string` 在 HTTP 伺服器上存取的路徑。 |
| `port` | `int32` 容器上要存取的連接埠號碼。號碼必須介於 1 到 65535 的範圍內。 |
| `host` | `string` 要連線的主機名稱，預設為模型服務容器的 IP。您可能想要改為在 httpHeaders 中設定「Host」。 |
| `scheme` | `string` 用於連線至主機的配置。預設為 HTTP。可接受的值為「HTTP」或「HTTPS」。 |
| `http_headers[]` | `HttpHeader` 要在請求中設定的自訂標頭。HTTP 允許重複的標頭。 |

## HttpHeader

HttpHeader 描述要在 HTTP 探查中使用的自訂標頭

| Fields ||
|---|---|
| `name` | `string` 標頭欄位名稱。此名稱在輸出時會經過正規化，因此大小寫變體名稱會視為相同的標頭。 |
| `value` | `string` 標頭欄位值 |

## TcpSocketAction

TcpSocketAction 會透過開啟 TCP 通訊端連線來探查容器的健康狀態。

| Fields ||
|---|---|
| `port` | `int32` 容器上要存取的連接埠號碼。號碼必須介於 1 到 65535 的範圍內。 |
| `host` | `string` 選填：要連線的主機名稱，預設為模型服務容器的 IP。 |

## PscAutomatedEndpoints

PscAutomatedEndpoints 定義每個 PscAutomationConfig 自動建立的轉送規則輸出。

| Fields ||
|---|---|
| `project_id` | `string` pscAutomationConfigs 中對應的 project_id |
| `network` | `string` pscAutomationConfigs 中對應的 network。 |
| `match_address` | `string` 由自動轉送規則建立的 IP 位址。 |

## PscInterfaceConfig

PSC-I 的設定。

| Fields ||
|---|---|
| `network_attachment` | `string` 選填。要附加至區域與使用者專案內資源的 Compute Engine [網路附加元件](https://cloud.google.com/vpc/docs/about-network-attachments)名稱。如要指定此欄位，必須已[建立網路附加元件](https://cloud.google.com/vpc/docs/create-manage-network-attachments#create-network-attachments)。此欄位僅適用於使用 PSC-I 的資源。 |
| `dns_peering_configs[]` | `DnsPeeringConfig` 選填。DNS peering configurations.指定時，Agent Platform 會嘗試在租戶專案 VPC 中設定 DNS 對等互連區域，以便使用目標網路的 Cloud DNS 解析指定的網域。使用者必須在目標專案上將 dns.peer 角色授予 Agent Platform Service Agent。 |

## PublisherModel

Model Garden 發布者模型。

| Fields ||
|---|---|
| `name` | `string` 僅供輸出。 識別碼。PublisherModel 的資源名稱。 |
| `version_id` | `string` 僅供輸出。 不可變更。 PublisherModel 的版本 ID。 在現有模型 ID 下上傳新的模型版本時，會提交新版本。 它是以字串表示的自動遞增十進位數字。 |
| `open_source_category` | `OpenSourceCategory` 必填。 表示發布者模型的開放原始碼類別。 |
| `supported_actions` | `CallToAction` 選填。 支援的行動呼籲選項。 |
| `frameworks[]` | `string` 選填。 關於模型 Frameworks 的額外資訊。 |
| `launch_stage` | `LaunchStage` 選填。 表示模型的發布階段。 |
| `version_state` | `VersionState` 選填。 表示模型版本的狀態。 |
| `publisher_model_template` | `string` 選填。 僅供輸出。 不可變更。 用於表示此模型具有發布者模型，並提供發布者模型資源名稱的範本。 |
| `predict_schemata` | `PredictSchemata` 選填。 描述 PublisherModel 透過 `PredictionService.Predict` 提供與傳回之預測及說明格式的結構定義。 |

## CallToAction

可對此 Publisher Model 採取的動作。

| Fields ||
|---|---|
| `view_rest_api` | `ViewRestApi` 選填。 用於查看 REST API 文件。 |
| `open_notebook` | `RegionalResourceReferences` 選填。 開啟 PublisherModel 的筆記本。 |
| `create_application` | `RegionalResourceReferences` 選填。 使用 PublisherModel 建立應用程式。 |
| `open_fine_tuning_pipeline` | `RegionalResourceReferences` 選填。 開啟 PublisherModel 的微調管線。 |
| `open_prompt_tuning_pipeline` | `RegionalResourceReferences` 選填。 開啟 PublisherModel 的提示詞微調管線。 |
| `open_genie` | `RegionalResourceReferences` 選填。 開啟 Genie／Playground。 |
| `deploy` | `Deploy` 選填。 將 PublisherModel 部署至 Vertex 端點。 |
| `deploy_gke` | `DeployGke` 選填。 將 PublisherModel 部署至 Google Kubernetes Engine。 |
| `open_generation_ai_studio` | `RegionalResourceReferences` 選填。 在 Generation AI Studio 中開啟。 |
| `request_access` | `RegionalResourceReferences` 選填。 請求存取權。 |
| `open_evaluation_pipeline` | `RegionalResourceReferences` 選填。 開啟 PublisherModel 的評估管線。 |
| `open_notebooks` | `OpenNotebooks` 選填。 開啟 PublisherModel 的筆記本。 |
| `open_fine_tuning_pipelines` | `OpenFineTuningPipelines` 選填。 開啟 PublisherModel 的微調管線。 |

## Deploy

上傳模型（UploadModel）或部署模型／建立端點（DeployModel/CreateEndpoint）請求所需的模型中繼資料。

| Fields ||
|---|---|
| `model_display_name` | `string` 選填。 預設的模型顯示名稱。 |
| `large_model_reference` | `LargeModelReference` 選填。 大型模型參照。 設定此項後，就不需要 model_artifact_spec。 |
| `container_spec` | `ModelContainerSpec` 選填。 在 Agent Platform 中部署此模型時要使用的容器規格。大型模型不具備此欄位。 |
| `artifact_uri` | `string` 選填。 包含模型成品及其所有支援檔案的目錄路徑。 |
| `title` | `string` 必填。 區域性資源參照的標題。 |
| `public_artifact_uri` | `string` 選填。 用於暫時存取 Cloud Storage 中模型成品的已簽署 URI。 |
| Union field `prediction_resources`。DeployedModel 使用的預測資源（例如：機器）。 `prediction_resources` 只能是下列其中之一： ||
| `dedicated_resources` | `DedicatedResources` DeployedModel 專用的資源說明，需要較高程度的手動設定。 |
| `automatic_resources` | `AutomaticResources` DeployedModel 的資源說明，這些資源在很大程度上由 Agent Platform 決定，只需要適度的額外設定。 |
| `shared_resources` | `string` 要部署的共用 DeploymentResourcePool 的資源名稱。格式：`projects/{project}/locations/{location}/deploymentResourcePools/{deployment_resource_pool}` |
| `deploy_task_name` | `string` 選填。 部署工作的名稱（例如："text to image generation"）。 |
| `deploy_metadata` | `DeployMetadata` 選填。 此部署設定的中繼資料資訊。 |

## DeployMetadata

關於部署的中繼資料資訊，用於管理部署設定。

| Fields ||
|---|---|
| `labels` | `map<string, string>` 選填。 部署設定的標籤。用於管理部署設定，例如驗證、部署設定的來源等。 |
| `sample_request` | `string` 選填。 已部署端點的範例請求。 |

## DeployGke

PublisherModel GKE 部署的設定

| Fields ||
|---|---|
| `gke_yaml_configs[]` | `string` 選填。 YAML 格式的 GKE 部署設定。 |

## OpenFineTuningPipelines

開啟微調管線。

| Fields ||
|---|---|
| `fine_tuning_pipelines[]` | `RegionalResourceReferences` 必填。 指向微調管線的區域性資源參照。 |

## OpenNotebooks

開啟筆記本。

| Fields ||
|---|---|
| `notebooks[]` | `RegionalResourceReferences` 必填。 指向筆記本的區域性資源參照。 |

## RegionalResourceReferences

區域性資源名稱或 URI。鍵為區域，例如：us-central1、europe-west2、global 等。

| Fields ||
|---|---|
| `references` | ``map<string, `ResourceReference`>`` 必填。 |
| `title` | `string` 必填。 |
| `resource_title` | `string` 選填。 資源標題。 |
| `resource_use_case` | `string` 選填。 資源的使用案例（CUJ）。 |
| `resource_description` | `string` 選填。 資源說明。 |

## ViewRestApi

REST API 文件。

| Fields ||
|---|---|
| `documentations[]` | `Documentation` 必填。 |
| `title` | `string` 必填。 查看 REST API 的標題。 |

## Documentation

一份具名的文件。

| Fields ||
|---|---|
| `title` | `string` 必填。 例如：OVERVIEW、USE CASES、DOCUMENTATION、SDK \& SAMPLES、JAVA、NODE.JS 等。 |
| `content` | `string` 必填。 此份文件的內容（Markdown 格式）。 |

## LaunchStage

代表 PublisherModel 發布階段的列舉。

| Enums ||
|---|---|
| `LAUNCH_STAGE_UNSPECIFIED` | 模型發布階段未指定。 |
| `EXPERIMENTAL` | 用於表示 PublisherModel 處於實驗性發布階段，僅提供給少數客戶。 |
| `PRIVATE_PREVIEW` | 用於表示 PublisherModel 處於非公開預覽發布階段，僅提供給少數客戶，不過客戶數量比實驗性發布多。預覽是用來取得客戶意見回饋的第一個發布階段。 |
| `PUBLIC_PREVIEW` | 用於表示 PublisherModel 處於公開預覽發布階段，提供給所有客戶，但不支援正式工作負載。 |
| `GA` | 用於表示 PublisherModel 處於 GA 發布階段，提供給所有客戶，且已可投入正式工作負載。 |

## OpenSourceCategory

代表 PublisherModel 開放原始碼類別的列舉。

| Enums ||
|---|---|
| `OPEN_SOURCE_CATEGORY_UNSPECIFIED` | 開放原始碼類別未指定，不應使用。 |
| `PROPRIETARY` | 用於表示 PublisherModel 並非開放原始碼。 |
| `GOOGLE_OWNED_OSS_WITH_GOOGLE_CHECKPOINT` | 用於表示 PublisherModel 是 Google 擁有的開放原始碼模型，並附 Google 檢查點。 |
| `THIRD_PARTY_OWNED_OSS_WITH_GOOGLE_CHECKPOINT` | 用於表示 PublisherModel 是第三方擁有的開放原始碼模型，並附 Google 檢查點。 |
| `GOOGLE_OWNED_OSS` | 用於表示 PublisherModel 是 Google 擁有的純開放原始碼模型。 |
| `THIRD_PARTY_OWNED_OSS` | 用於表示 PublisherModel 是第三方擁有的純開放原始碼模型。 |

## ResourceReference

對資源的參照。

| Fields ||
|---|---|
| Union field `reference`。`reference` 只能是下列其中之一： ||
| `uri` | `string` 資源的 URI。 |
| `resource_name` | `string` Google Cloud 資源的資源名稱。 |
| `use_case (deprecated)` | `string` > [!WARNING] > 此項目已淘汰！ 資源的使用案例（CUJ）。 |
| `description (deprecated)` | `string` > [!WARNING] > 此項目已淘汰！ 資源說明。 |

## VersionState

代表 PublicModelVersion 狀態的列舉。

| Enums ||
|---|---|
| `VERSION_STATE_UNSPECIFIED` | 版本狀態未指定。 |
| `VERSION_STATE_STABLE` | 用於表示版本為穩定版。 |
| `VERSION_STATE_UNSTABLE` | 用於表示版本為不穩定版。 |

## PublisherModelView

PublisherModel 的檢視列舉。

| Enums ||
|---|---|
| `PUBLISHER_MODEL_VIEW_UNSPECIFIED` | 預設值／未設定值。API 預設使用 BASIC 檢視。 |
| `PUBLISHER_MODEL_VIEW_BASIC` | 包含發布者模型的基本中繼資料，但不包含完整內容。 |
| `PUBLISHER_MODEL_VIEW_FULL` | 包含所有內容。 |
| `PUBLISHER_MODEL_VERSION_VIEW_BASIC` | 包含：VersionId、ModelVersionExternalName 和 SupportedActions。 |

## PurgeArtifactsMetadata

執行 `MetadataService.PurgeArtifacts` 之作業的詳細資料。

| Fields ||
|---|---|
| `generic_metadata` | `GenericOperationMetadata` 清除 Artifacts 的作業中繼資料。 |

## PurgeArtifactsRequest

`MetadataService.PurgeArtifacts` 的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。要從中清除 Artifacts 的 MetadataStore。格式：`projects/{project}/locations/{location}/metadataStores/{metadatastore}` |
| `filter` | `string` 必填。 必填的篩選條件，用於比對要清除的 Artifacts。 例如：`update_time <= 2020-11-19T11:30:00-04:00`。 |
| `force` | `bool` 選填。指出是否實際執行清除的旗標。若 `force` 設為 false，此方法會傳回將被刪除的 Artifact 名稱範例。 |

## PurgeArtifactsResponse

`MetadataService.PurgeArtifacts` 的回應訊息。

| Fields ||
|---|---|
| `purge_count` | `int64` 此請求刪除的 Artifacts 數量（或者，如果 `force` 為 false，則為即將刪除的 Artifacts 數量）。這個數字可能是估計值。 |
| `purge_sample[]` | `string` 即將刪除的 Artifact 名稱範例。只有在 `force` 設為 false 時才會填入。範例數量上限為 100 個（可能傳回較少數量）。 |

## PurgeContextsMetadata

執行 `MetadataService.PurgeContexts` 之作業的詳細資料。

| Fields ||
|---|---|
| `generic_metadata` | `GenericOperationMetadata` 清除 Context 的作業中繼資料。 |

## PurgeContextsRequest

`MetadataService.PurgeContexts` 的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。要從中清除 Context 的中繼資料存放區。格式：`projects/{project}/locations/{location}/metadataStores/{metadatastore}` |
| `filter` | `string` 必填。比對要清除之 Context 的必要篩選器。例如：`update_time <= 2020-11-19T11:30:00-04:00`。 |
| `force` | `bool` 選填。表示實際執行清除的旗標。若將 `force` 設為 false，此方法會傳回即將刪除的 Context 名稱範例。 |

## PurgeContextsResponse

`MetadataService.PurgeContexts` 的回應訊息。

| Fields ||
|---|---|
| `purge_count` | `int64` 此請求已刪除的 Context 數量（或者，如果 `force` 為 false，則為將刪除的 Context 數量）。這可能只是估計值。 |
| `purge_sample[]` | `string` 將刪除的 Context 名稱範例。只有在 `force` 設為 false 時才會填入。範例數量上限為 100（可能會傳回較少數量）。 |

## PurgeExecutionsMetadata

執行 `MetadataService.PurgeExecutions` 之作業的詳細資料。

| Fields ||
|---|---|
| `generic_metadata` | `GenericOperationMetadata` 清除 Execution 的作業中繼資料。 |

## PurgeExecutionsRequest

`MetadataService.PurgeExecutions` 的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。要從中清除 Execution 的中繼資料存放區。格式：`projects/{project}/locations/{location}/metadataStores/{metadatastore}` |
| `filter` | `string` 必填。 必填的篩選條件，用於比對要清除的 Executions。 例如：`update_time <= 2020-11-19T11:30:00-04:00`。 |
| `force` | `bool` 選填。用於指示實際執行清除的旗標。若將 `force` 設為 false，此方法會傳回將被刪除的 Execution 名稱範例。 |

## PurgeExecutionsResponse

`MetadataService.PurgeExecutions` 的回應訊息。

| Fields ||
|---|---|
| `purge_count` | `int64` 此請求已刪除的 Execution 數量（或者，如果 `force` 為 false，則為將刪除的 Execution 數量）。這可能只是估計值。 |
| `purge_sample[]` | `string` 將刪除的 Execution 名稱範例。只有在 `force` 設為 false 時才會填入。範例數量上限為 100（可能會傳回較少數量）。 |

## PythonPackageSpec

Python 套件程式碼的規格。

| Fields ||
|---|---|
| `executor_image_uri` | `string` 必填。Artifact Registry 中將執行所提供 Python 套件的容器映像檔 URI。Agent Platform 提供多種預先安裝套件的執行器映像檔，以滿足使用者的各種使用案例。請參閱[訓練用預先建置容器](https://cloud.google.com/vertex-ai/docs/training/pre-built-containers)清單。您必須使用此清單中的映像檔。 |
| `package_uris[]` | `string` 必填。 Python 套件檔案的 Google Cloud Storage 位置，這些套件檔案是訓練程式及其相依套件。 套件 URI 的數量上限為 100。 授權需要對指定資源 `packageUris` 具備下列 [IAM](https://cloud.google.com/iam/docs/) 權限： - `storage.objects.get` |
| `python_module` | `string` 必填。安裝套件後要執行的 Python 模組名稱。 |
| `args[]` | `string` 要傳遞給 Python 工作的命令列引數。 |
| `env[]` | `EnvVar` 要傳遞給 Python 模組的環境變數。上限為 100 個。 |

## QueryArtifactLineageSubgraphRequest

`MetadataService.QueryArtifactLineageSubgraph` 的請求訊息。

| Fields ||
|---|---|
| `artifact` | `string` 必填。 需要以 LineageSubgraph 形式擷取其 Lineage 的 Artifact 資源名稱。 格式：`projects/{project}/locations/{location}/metadataStores/{metadatastore}/artifacts/{artifact}` 如果針對該 Context 會傳回的 Artifacts 數量、Executions 數量或 Events 數量超過 1000，此請求可能會發生 FAILED_PRECONDITION 錯誤。 |
| `max_hops` | `int32` 以從指定 Artifact 起算的跳躍次數，指定 lineage 圖的大小。 負值：傳回 INVALID_ARGUMENT 錯誤 0：只傳回輸入 Artifact。 無值：執行遞移閉包以傳回完整圖。 |
| `filter` | `string` 指定 Artifacts 必須滿足才能成為 Lineage Subgraph 一部分的布林條件篩選器。 定義篩選查詢的語法是以 <https://google.aip.dev/160> 為基礎。支援的篩選條件集合包括下列項目： - **屬性篩選**：例如：`display_name = "test"` 支援的欄位包括：`name`、`display_name`、`uri`、`state`、`schema_title`、`create_time` 和 `update_time`。 時間欄位（例如 `create_time` 和 `update_time`）需要以 RFC-3339 格式指定的值。 例如：`create_time = "2020-11-19T11:30:00-04:00"` - **中繼資料欄位**：若要依中繼資料欄位篩選，請使用如下所示的走訪作業：`metadata.<field_name>.<type_value>`。 例如：`metadata.field_1.number_value = 10.0` 若欄位名稱包含特殊字元（例如冒號），可將其包在雙引號內。 例如：`metadata."field:1".number_value = 10.0` 上述每種支援的篩選類型都可以使用邏輯運算子（`AND` \& `OR`）組合在一起。 允許的巢狀運算式深度上限為 5。 例如：`display_name = "test" AND metadata.field1.bool_value = true`。 |

## QueryContextLineageSubgraphRequest

`MetadataService.QueryContextLineageSubgraph` 的請求訊息。

| Fields ||
|---|---|
| `context` | `string` 必填。 應以 LineageSubgraph 形式擷取其 Artifacts 與 Executions 的 Context 資源名稱。 格式：`projects/{project}/locations/{location}/metadataStores/{metadatastore}/contexts/{context}` 如果針對該 Context 會傳回的 Artifacts 數量、Executions 數量或 Events 數量超過 1000，此請求可能會發生 FAILED_PRECONDITION 錯誤。 |

## QueryDeployedModelsRequest

QueryDeployedModels 方法的請求訊息。

| Fields ||
|---|---|
| `deployment_resource_pool` | `string` 必填。 要查詢的目標 DeploymentResourcePool 名稱。 格式：`projects/{project}/locations/{location}/deploymentResourcePools/{deployment_resource_pool}` |
| `page_size` | `int32` 要傳回的 DeployedModels 數量上限。服務傳回的數量可能會少於此值。 |
| `page_token` | `string` 從先前的 `QueryDeployedModels` 呼叫收到的 page token。 請提供此值以擷取後續頁面。 分頁時，提供給 `QueryDeployedModels` 的所有其他參數必須與提供該 page token 的呼叫相符。 |

## QueryDeployedModelsResponse

QueryDeployedModels 方法的回應訊息。

| Fields ||
|---|---|
| `deployed_models[] (deprecated)` | `DeployedModel` > [!WARNING] > 此項目已淘汰！ 已淘汰：請改用 deployed_model_refs。 |
| `next_page_token` | `string` 可作為 `page_token` 傳送以擷取下一頁的 token。 若省略此欄位，則沒有後續頁面。 |
| `deployed_model_refs[]` | `DeployedModelRef` 共用指定 deploymentResourcePool 的 DeployedModels 參照。 |
| `total_deployed_model_count` | `int32` 此 DeploymentResourcePool 上的 DeployedModels 總數。 |
| `total_endpoint_count` | `int32` 在此 DeploymentResourcePool 上具有 DeployedModels 的 Endpoints 總數。 |

## QueryExecutionInputsAndOutputsRequest

`MetadataService.QueryExecutionInputsAndOutputs` 的請求訊息。

| Fields ||
|---|---|
| `execution` | `string` 必填。要以 LineageSubgraph 形式擷取其輸入與輸出 Artifact 的 Execution 資源名稱。格式：`projects/{project}/locations/{location}/metadataStores/{metadatastore}/executions/{execution}` |

## QueryReasoningEngineRequest

`ReasoningEngineExecutionService.QueryReasoningEngine` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。 要使用的 ReasoningEngine 資源名稱。 格式：`projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}` |
| `input` | `Struct` 選填。使用者以 JSON 物件格式提供的輸入內容。範例包括文字查詢、函式呼叫參數、媒體位元組等。 |
| `class_method` | `string` 選填。要用於查詢的類別方法。此為選填；若未指定，預設為 "query"。 |

## QueryReasoningEngineResponse

`ReasoningEngineExecutionService.QueryReasoningEngine` 的回應訊息。

| Fields ||
|---|---|
| `output` | `Value` 使用者以 JSON 物件格式提供的回應。 |

## QuestionAnsweringCorrectnessInput

question answering correctness 指標的輸入。

| Fields ||
|---|---|
| `metric_spec` | `QuestionAnsweringCorrectnessSpec` 必填。 question answering correctness score 指標的規格。 |
| `instance` | `QuestionAnsweringCorrectnessInstance` 必填。 Question answering correctness 執行個體。 |

## QuestionAnsweringCorrectnessInstance

question answering correctness 執行個體的規格。

| Fields ||
|---|---|
| `prediction` | `string` 必填。 受評模型的輸出。 |
| `reference` | `string` 選填。 用來與預測結果比較的標準答案。 |
| `context` | `string` 選填。 作為回答問題之上下文提供的文字。 |
| `instruction` | `string` 必填。 推論提示詞中的提問及其他指示。 |

## QuestionAnsweringCorrectnessResult

question answering correctness 結果的規格。

| Fields ||
|---|---|
| `explanation` | `string` 僅供輸出。question answering correctness 分數的說明。 |
| `score` | `float` 僅供輸出。Question Answering Correctness 分數。 |
| `confidence` | `float` 僅供輸出。question answering correctness 分數的信賴度。 |

## QuestionAnsweringCorrectnessSpec

question answering correctness 指標的規格。

| Fields ||
|---|---|
| `use_reference` | `bool` 選填。 是否使用 instance.reference 來計算 question answering correctness。 |
| `version` | `int32` 選填。 要用於評估的版本。 |

## QuestionAnsweringHelpfulnessInput

question answering helpfulness 指標的輸入。

| Fields ||
|---|---|
| `metric_spec` | `QuestionAnsweringHelpfulnessSpec` 必填。 question answering helpfulness score 指標的規格。 |
| `instance` | `QuestionAnsweringHelpfulnessInstance` 必填。 Question answering helpfulness 執行個體。 |

## QuestionAnsweringHelpfulnessInstance

question answering helpfulness 執行個體的規格。

| Fields ||
|---|---|
| `prediction` | `string` 必填。 受評模型的輸出。 |
| `reference` | `string` 選填。 用來與預測結果比較的標準答案。 |
| `context` | `string` 選填。 作為回答問題之上下文提供的文字。 |
| `instruction` | `string` 必填。 推論提示詞中的提問及其他指示。 |

## QuestionAnsweringHelpfulnessResult

question answering helpfulness 結果的規格。

| Fields ||
|---|---|
| `explanation` | `string` 僅供輸出。question answering helpfulness 分數的說明。 |
| `score` | `float` 僅供輸出。Question Answering Helpfulness 分數。 |
| `confidence` | `float` 僅供輸出。question answering helpfulness 分數的信賴度。 |

## QuestionAnsweringHelpfulnessSpec

question answering helpfulness 指標的規格。

| Fields ||
|---|---|
| `use_reference` | `bool` 選填。 是否使用 instance.reference 來計算 question answering helpfulness。 |
| `version` | `int32` 選填。 要用於評估的版本。 |

## QuestionAnsweringQualityInput

question answering quality 指標的輸入。

| Fields ||
|---|---|
| `metric_spec` | `QuestionAnsweringQualitySpec` 必填。 question answering quality score 指標的規格。 |
| `instance` | `QuestionAnsweringQualityInstance` 必填。 Question answering quality 執行個體。 |

## QuestionAnsweringQualityInstance

question answering quality 執行個體的規格。

| Fields ||
|---|---|
| `prediction` | `string` 必填。 受評模型的輸出。 |
| `reference` | `string` 選填。 用來與預測結果比較的標準答案。 |
| `context` | `string` 必填。 用來回答問題的文字。 |
| `instruction` | `string` 必填。 供 LLM 使用的問答提示詞。 |

## QuestionAnsweringQualityResult

question answering quality 結果的規格。

| Fields ||
|---|---|
| `explanation` | `string` 僅供輸出。question answering quality 分數的說明。 |
| `score` | `float` 僅供輸出。Question Answering Quality 分數。 |
| `confidence` | `float` 僅供輸出。question answering quality 分數的信賴度。 |

## QuestionAnsweringQualitySpec

question answering quality score 指標的規格。

| Fields ||
|---|---|
| `use_reference` | `bool` 選填。 是否使用 instance.reference 來計算 question answering quality。 |
| `version` | `int32` 選填。 要用於評估的版本。 |

## QuestionAnsweringRelevanceInput

question answering relevance 指標的輸入。

| Fields ||
|---|---|
| `metric_spec` | `QuestionAnsweringRelevanceSpec` 必填。 question answering relevance score 指標的規格。 |
| `instance` | `QuestionAnsweringRelevanceInstance` 必填。 Question answering relevance 執行個體。 |

## QuestionAnsweringRelevanceInstance

question answering relevance 執行個體的規格。

| Fields ||
|---|---|
| `prediction` | `string` 必填。 受評模型的輸出。 |
| `reference` | `string` 選填。 用來與預測結果比較的標準答案。 |
| `context` | `string` 選填。 作為回答問題之上下文提供的文字。 |
| `instruction` | `string` 必填。 推論提示詞中的提問及其他指示。 |

## QuestionAnsweringRelevanceResult

question answering relevance 結果的規格。

| Fields ||
|---|---|
| `explanation` | `string` 僅供輸出。question answering relevance 分數的說明。 |
| `score` | `float` 僅供輸出。Question Answering Relevance 分數。 |
| `confidence` | `float` 僅供輸出。question answering relevance 分數的信賴度。 |

## QuestionAnsweringRelevanceSpec

question answering relevance 指標的規格。

| Fields ||
|---|---|
| `use_reference` | `bool` 選填。 是否使用 instance.reference 來計算 question answering relevance。 |
| `version` | `int32` 選填。 要用於評估的版本。 |

## RagChunk

RagChunk 包含 RagFile 中某個區塊的內容，以及相關的中繼資料。

| Fields ||
|---|---|
| `text` | `string` 區塊的內容。 |
| `file_id` | `string` 區塊所屬檔案的 ID。 |
| `chunk_id` | `string` 區塊的 ID。 |
| `page_span` | `PageSpan` 如果有填入，代表區塊在文件中的開始與結束位置。 |

## PageSpan

代表區塊在文件中的起始與結束位置。

| Fields ||
|---|---|
| `first_page` | `int32` 區塊在文件中開始的頁面。包含該頁。從 1 開始編號。 |
| `last_page` | `int32` 區塊在文件中結束的頁面。包含該頁。從 1 開始編號。 |

## RagContexts

單一查詢的相關上下文。

| Fields ||
|---|---|
| `contexts[]` | `Context` 其所有上下文。 |

## Context

查詢的上下文。

| Fields ||
|---|---|
| `source_uri` | `string` 如果檔案是從 Cloud Storage 或 Google Drive 匯入，source_uri 會是 Cloud Storage 或 Google Drive 中的原始檔案 URI；如果檔案是上傳的，source_uri 會是檔案顯示名稱。 |
| `source_display_name` | `string` 檔案顯示名稱。 |
| `text` | `string` 文字區塊。 |
| `chunk` | `RagChunk` 擷取區塊的上下文。 |
| `score` | `double` 根據底層向量資料庫與所選的度量類型，分數可以是查詢與上下文之間的距離或相似度，其範圍取決於度量類型。例如，如果度量類型為 COSINE_DISTANCE，分數代表查詢與上下文之間的距離。距離越大，上下文與查詢的相關性越低。範圍為 \[0, 2\]，0 表示最相關，2 表示最不相關。 |

## RagCorpus

RagCorpus 是 RagFile 的容器，一個專案可以有多個 RagCorpora。

| Fields ||
|---|---|
| `name` | `string` 僅供輸出。 RagCorpus 的資源名稱。 |
| `display_name` | `string` 必填。 RagCorpus 的顯示名稱。 名稱長度上限為 128 個字元，可由任何 UTF-8 字元組成。 |
| `description` | `string` 選填。 RagCorpus 的說明。 |
| `create_time` | `Timestamp` 僅供輸出。 此 RagCorpus 的建立時間戳記。 |
| `update_time` | `Timestamp` 僅供輸出。 此 RagCorpus 的最後更新時間戳記。 |
| `corpus_status` | `CorpusStatus` 僅供輸出。 RagCorpus 狀態。 |
| `encryption_spec` | `EncryptionSpec` 選填。 不可變更。 用於加密與此 Corpus 相關靜態資料的 CMEK 金鑰名稱。僅適用於向量資料庫的 RagManagedDb 選項。此欄位只能在建立語料庫時設定，無法更新或刪除。 |
| `satisfies_pzs` | `bool` 僅供輸出。保留供日後使用。 |
| `satisfies_pzi` | `bool` 僅供輸出。保留供日後使用。 |
| Union field `backend_config`。RagCorpus 的後端設定。 它可以是資料儲存庫及/或檢索引擎。 `backend_config` 只能是下列其中之一： ||
| `vector_db_config` | `RagVectorDbConfig` 選填。不可變更。Vector DB 的設定。 |
| `vertex_ai_search_config` | `VertexAiSearchConfig` 選填。 不可變更。 Agent Platform Search 的設定。 |

## RagEmbeddingModelConfig

供 RAG 使用的嵌入模型設定。

| Fields ||
|---|---|
| Union field `model_config`。要使用的模型設定。 `model_config` 只能是下列其中之一： ||
| `vertex_prediction_endpoint` | `VertexPredictionEndpoint` Agent Platform Prediction Endpoint，可參照發布者模型，或裝載 1P 微調文字嵌入模型的端點。目前不支援裝載非 1P 微調文字嵌入模型的端點。用於密集向量搜尋。 |

## VertexPredictionEndpoint

代表代管於 Vertex Prediction Endpoint 之模型的設定。

| Fields ||
|---|---|
| `endpoint` | `string` 必填。 端點資源名稱。格式： `projects/{project}/locations/{location}/publishers/{publisher}/models/{model}` or `projects/{project}/locations/{location}/endpoints/{endpoint}` |
| `model` | `string` 僅供輸出。 部署於端點上的模型資源名稱。僅在端點不是發布者模型時出現。模式： `projects/{project}/locations/{location}/models/{model}` |
| `model_version_id` | `string` 僅供輸出。部署於端點上的模型版本 ID。僅在端點不是發布者模型時提供。 |

## RagEngineConfig

RagEngine 的設定。

| Fields ||
|---|---|
| `name` | `string` 識別碼。RagEngineConfig 的名稱。格式：`projects/{project}/locations/{location}/ragEngineConfig` |
| `rag_managed_db_config` | `RagManagedDbConfig` RagEngine 所使用的 RagManagedDb 的設定。 |

## RagFile

RagFile 包含用於分塊、嵌入與索引的使用者資料。

| Fields ||
|---|---|
| `name` | `string` 僅供輸出。 RagFile 的資源名稱。 |
| `display_name` | `string` 必填。 RagFile 的顯示名稱。 名稱長度上限為 128 個字元，可由任何 UTF-8 字元組成。 |
| `description` | `string` 選填。 RagFile 的說明。 |
| `create_time` | `Timestamp` 僅供輸出。 此 RagFile 的建立時間戳記。 |
| `update_time` | `Timestamp` 僅供輸出。 此 RagFile 的最後更新時間戳記。 |
| `file_status` | `FileStatus` 僅供輸出。 RagFile 的狀態。 |
| `user_metadata` | `string` 僅供輸出。 用於中繼資料搜尋的中繼資料。 user_metadata 必須為 JSON 格式。 |
| Union field `rag_file_source`。若 RagFile 是從 Google Cloud Storage 或 Google Drive 匯入，則為其來源位置。 `rag_file_source` 只能是下列其中之一： ||
| `gcs_source` | `GcsSource` 僅供輸出。 RagFile 的 Google Cloud Storage 位置。 目前不支援 Cloud Storage URI 中的萬用字元。 |
| `google_drive_source` | `GoogleDriveSource` 僅供輸出。 Google Drive 位置。支援匯入個別檔案以及 Google Drive 資料夾。 |
| `direct_upload_source` | `DirectUploadSource` 僅供輸出。 RagFile 會封裝於 UploadRagFile 請求中上傳。 |
| `slack_source` | `SlackSource` RagFile 是從 Slack 頻道匯入。 |
| `jira_source` | `JiraSource` RagFile 是從 Jira 查詢匯入。 |
| `share_point_sources` | `SharePointSources` RagFile 是從 SharePoint 來源匯入。 |

## RagFileChunkingConfig

指定 RagFiles 區塊的大小與重疊部分。

| Fields ||
|---|---|
| Union field `chunking_config`。指定 RagFiles 的區塊切分設定。 `chunking_config` 只能是下列其中之一： ||
| `fixed_length_chunking` | `FixedLengthChunking` 指定固定長度區塊化設定。 |

## FixedLengthChunking

指定固定長度區塊化設定。

| Fields ||
|---|---|
| `chunk_size` | `int32` 區塊的大小。 |
| `chunk_overlap` | `int32` 區塊之間的重疊部分。 |

## RagFileParsingConfig

指定 RagFiles 的剖析設定。

| Fields ||
|---|---|
| Union field `parser`。用於 RagFiles 的剖析器。 `parser` 只能是下列其中之一： ||
| `layout_parser` | `LayoutParser` 要用於 RagFiles 的 Layout Parser。 |
| `llm_parser` | `LlmParser` 要用於 RagFiles 的 LLM Parser。 |

## LayoutParser

Document AI Layout Parser 設定。

| Fields ||
|---|---|
| `processor_name` | `string` Document AI 處理器或處理器版本的完整資源名稱。處理器必須是 `LAYOUT_PARSER_PROCESSOR` 類型。如果指定此欄位，`additional_config.parse_as_scanned_pdf` 欄位必須為 false。格式：\* `projects/{project_id}/locations/{location}/processors/{processor_id}` \* `projects/{project_id}/locations/{location}/processors/{processor_id}/processorVersions/{processor_version_id}` |
| `max_parsing_requests_per_min` | `int32` 工作每分鐘可向 Document AI 處理器發出的請求數量上限。請參閱 <https://cloud.google.com/document-ai/quotas> 以及專案的 Quota 頁面，在此設定適當的值。如果未指定，將使用預設值 120 QPM。 |

## LlmParser

指定 RagFiles 的 LLM 剖析。

| Fields ||
|---|---|
| `model_name` | `string` 用於剖析的 LLM 模型名稱。格式：\* `projects/{project_id}/locations/{location}/publishers/{publisher}/models/{model}` |
| `max_parsing_requests_per_min` | `int32` 工作每分鐘可向 LLM 模型發出的請求數量上限。請參閱 <https://cloud.google.com/vertex-ai/generative-ai/docs/quotas> 以及文件大小，在此設定適當的值。如果未指定，將使用預設值 5000 QPM。 |
| `custom_parsing_prompt` | `string` 用於剖析的提示詞。如果未指定，將使用預設提示詞。 |

## RagFileTransformationConfig

指定 RagFiles 的轉換設定。

| Fields ||
|---|---|
| `rag_file_chunking_config` | `RagFileChunkingConfig` 指定 RagFiles 的區塊切分設定。 |

## RagManagedDbConfig

RagEngine 所使用的 RagManagedDb 的設定訊息。

| Fields ||
|---|---|
| Union field `tier`。RagManagedDb 的層級。 `tier` 只能是下列其中之一： ||
| `scaled (deprecated)` | `Scaled` > [!WARNING] > 此項目已淘汰！ 已淘汰：請改用 `mode` 在 Spanner 下設定層級。將 RagManagedDb 設為 Scaled 層級。 |
| `basic (deprecated)` | `Basic` > [!WARNING] > 此項目已淘汰！ 已淘汰：請改用 `mode` 在 Spanner 下設定層級。將 RagManagedDb 設為 Basic 層級。 |
| `unprovisioned (deprecated)` | `Unprovisioned` > [!WARNING] > 此項目已淘汰！ 已淘汰：請改用 `mode` 在 Spanner 下設定層級。將 RagManagedDb 設為 Unprovisioned 層級。 |

## Basic

此類型沒有欄位。
Basic 層級是具成本效益的低運算層級，適合下列情況： \* 使用 RagManagedDb 進行實驗。 \* 資料量小。 \* 對延遲不敏感的工作負載。 \* 僅搭配外部向量資料庫使用 RAG Engine。

注意：若未明確選擇，這是 Spanner 模式下的預設層級。

## Scaled

此類型沒有欄位。
Scaled 層級提供生產等級的效能與自動擴縮功能。適合資料量龐大或對效能敏感的工作負載的客戶。

## Unprovisioned

此類型沒有欄位。
停用 RAG Engine 服務，並刪除您存放在此服務中的所有資料。這會停止該服務的計費。

注意：資料一旦刪除便無法復原。如要再次使用 RAG Engine，您需要呼叫 UpdateRagEngineConfig API 來更新層級。

## RagQuery

用於擷取相關上下文的查詢。

| Fields ||
|---|---|
| `rag_retrieval_config` | `RagRetrievalConfig` 選填。 查詢的擷取設定。 |
| Union field `query`。用來擷取上下文的查詢。 目前僅支援文字查詢。 `query` 只能是下列其中之一： ||
| `text` | `string` 選填。 用於取得相關上下文的文字格式查詢。 |

## RagRetrievalConfig

指定上下文檢索設定。

| Fields ||
|---|---|
| `top_k` | `int32` 選填。要擷取的上下文數量。 |
| `filter` | `Filter` 選填。 篩選器的設定。 |
| `ranking` | `Ranking` 選填。 排名與重新排名的設定。 |

## Filter

篩選條件的設定。

| Fields ||
|---|---|
| `metadata_filter` | `string` 選填。用於中繼資料篩選的字串。 |
| Union field `vector_db_threshold`。根據向量距離或向量相似度，篩選從向量資料庫擷取的上下文。 `vector_db_threshold` 只能是下列其中之一： ||
| `vector_distance_threshold` | `double` 選填。 僅傳回向量距離小於門檻的上下文。 |
| `vector_similarity_threshold` | `double` 選填。 僅傳回向量相似度大於門檻的上下文。 |

## Ranking

排名與重新排名的設定。

| Fields ||
|---|---|
| Union field `ranking_config`。用於排名的設定選項。 目前僅支援 Rank Service。 `ranking_config` 只能是下列其中之一： ||
| `rank_service` | `RankService` 選填。 Rank Service 的設定。 |
| `llm_ranker` | `LlmRanker` 選填。LlmRanker 的設定。 |

## LlmRanker

LlmRanker 的設定。

| Fields ||
|---|---|
| `model_name` | `string` 選填。 用於排名的模型名稱。請參閱[支援的模型](https://cloud.google.com/vertex-ai/generative-ai/docs/model-reference/inference#supported-models)。 |

## RankService

Rank Service 的設定。

| Fields ||
|---|---|
| `model_name` | `string` 選填。 排名服務的模型名稱。格式：`semantic-ranker-512@latest` |

## RagVectorDbConfig

供 RAG 使用的向量資料庫設定。

| Fields ||
|---|---|
| `api_auth` | `ApiAuth` 所選向量資料庫的驗證設定。 |
| `rag_embedding_model_config` | `RagEmbeddingModelConfig` 選填。 不可變更。 向量資料庫的嵌入模型設定。 |
| Union field `vector_db`。Vector DB 的設定。 `vector_db` 只能是下列其中之一： ||
| `rag_managed_db` | `RagManagedDb` RAG 代管 Vector DB 的設定。 |
| `pinecone` | `Pinecone` Pinecone 的設定。 |
| `vertex_vector_search` | `VertexVectorSearch` Vertex Vector Search 的設定。 |

## Pinecone

Pinecone 的設定。

| Fields ||
|---|---|
| `index_name` | `string` Pinecone 索引名稱。 此值設定後即無法變更。 |

## RagManagedDb

預設 RAG 代管向量資料庫的設定。

| Fields ||
|---|---|
| Union field `retrieval_strategy`。擷取策略的選擇。 `retrieval_strategy` 只能是下列其中之一： ||
| `knn` | `KNN` 對 RagCorpus 執行 KNN 搜尋。若未指定，則為預設選項。 |
| `ann` | `ANN` 在 RagCorpus 上執行 ANN 搜尋。若 RagCorpus 中有大量檔案（\> 10K）且想降低搜尋延遲，請使用此選項。 |

## ANN

ANN 搜尋的設定。

RagManagedDb 使用樹狀結構來分割資料，並加快搜尋速度。 作為取捨，它需要較長的索引時間，並須透過 ImportRagFiles 和 UpdateRagCorpus API 手動觸發索引重建。

| Fields ||
|---|---|
| `tree_depth` | `int32` 樹狀結構的深度。 僅支援深度值 2 和 3。 建議值為 2，若 RagCorpus 中有 O(10K) 個檔案，若 RagCorpus 中有 O(10K) 個檔案；若超過此數量，則設為 3。 預設值為 2。 |
| `leaf_count` | `int32` 樹狀結構中的葉節點數量。 每個葉節點包含密切相關向量的群組，以及其對應的質心。 建議值為 10 \* sqrt(num of RagFiles in your RagCorpus)。 預設值為 500。 |

## KNN

此類型沒有欄位。
KNN 搜尋的設定。

## VertexVectorSearch

Vertex Vector Search 的設定。

| Fields ||
|---|---|
| `index_endpoint` | `string` Index Endpoint 的資源名稱。格式：`projects/{project}/locations/{location}/indexEndpoints/{index_endpoint}` |
| `index` | `string` Index 的資源名稱。格式： `projects/{project}/locations/{location}/indexes/{index}` |

## RawOutput

原始輸出。

| Fields ||
|---|---|
| `raw_output[]` | `string` 僅供輸出。原始輸出字串。 |

## RawPredictRequest

`PredictionService.RawPredict` 的請求訊息。

| Fields ||
|---|---|
| `endpoint` | `string` 必填。請求提供預測服務的 Endpoint 名稱。格式：`projects/{project}/locations/{location}/endpoints/{endpoint}` |
| `http_body` | `HttpBody` 預測輸入。 支援 HTTP 標頭與任意資料承載。 `DeployedModel` 對每個請求可支援的執行個體數量可能設有上限。 當 AutoML 模型超過此限制時，`RawPredict` 方法會傳回錯誤。 當自訂訓練模型超過此限制時，行為會因模型而異。 建立 `Model` 時，您可以在 `predict_schemata.instance_schema_uri` 欄位中指定每個執行個體的結構定義。 當您將 `Model` 以 `DeployedModel` 形式部署至 `Endpoint` 並使用 `RawPredict` 方法時，會套用此結構定義。 |

## RayLogsSpec

Ray OSS 記錄的設定。

| Fields ||
|---|---|
| `disabled` | `bool` 選填。用於停用將 Ray OSS 記錄匯出至 Cloud Logging 的旗標。 |

## RayMetricSpec

Ray 指標的設定。

| Fields ||
|---|---|
| `disabled` | `bool` 選填。用於停用 Ray 指標收集的旗標。 |

## RaySpec

Ray 叢集的設定資訊。實驗性推出時，Ray 叢集建立與 Persistent 叢集建立為 1:1 對應：我們會將 Persistent 叢集內的所有節點佈建為 Ray 節點。

| Fields ||
|---|---|
| `image_uri` | `string` 選填。 供使用者從 [Vertex 預建映像](https://cloud.google.com/vertex-ai/docs/training/pre-built-containers) 中選擇偏好的 ML 架構（例如 TensorFlow 或 Pytorch）的預設映像。此項或 resource_pool_images 必須擇一提供。 如果您需要所有資源集區都使用相同的 Ray 映像，請使用此欄位。 否則，請使用 {@code resource_pool_images} 欄位。 |
| `resource_pool_images` | `map<string, string>` 選填。 若未設定 image_uri，則為必填。 若使用者需要為不同的 head/worker 集區使用不同映像，此欄位是 resource_pool_id 對應到 prebuild Ray 映像的映射。 此映射必須涵蓋所有資源集區 ID。 範例：{ "ray_head_node_pool": "head image" "ray_worker_node_pool1": "worker image" "ray_worker_node_pool2": "another worker image" } |
| `head_node_resource_pool_id` | `string` 選填。用於指出哪個資源集區將作為 Ray head 節點（該集區內的第一個節點）。若未設定此欄位，預設會使用第一個 workerpool 中的機器作為 head 節點。 |
| `ray_metric_spec` | `RayMetricSpec` 選填。Ray 指標設定。 |
| `ray_logs_spec` | `RayLogsSpec` 選填。OSS Ray 記錄設定。 |

## ReadFeatureValuesRequest

`FeaturestoreOnlineServingService.ReadFeatureValues` 的請求訊息。

| Fields ||
|---|---|
| `entity_type` | `string` 必填。 正在讀取之實體的 EntityType 資源名稱。 值格式：`projects/{project}/locations/{location}/featurestores/{featurestore}/entityTypes/{entityType}`。 例如，對於預測使用者在網站上點擊的機器學習模型，EntityType ID 可以是 `user`。 |
| `entity_id` | `string` 必填。 特定實體的 ID。 例如，對於預測使用者在網站上點擊的機器學習模型，實體 ID 可以是 `user_123`。 |
| `feature_selector` | `FeatureSelector` 必填。選擇目標 EntityType 之特徵的選取器。 |

## ReadFeatureValuesResponse

`FeaturestoreOnlineServingService.ReadFeatureValues` 的回應訊息。

| Fields ||
|---|---|
| `header` | `Header` 回應標頭。 |
| `entity_view` | `EntityView` 具有特徵值的實體檢視。 如果請求所有特徵的值，這可能是 Featurestore 中的實體；如果只請求部分特徵的值，則可能是 Featurestore 中該實體的投影。 |

## EntityView

具有特徵值的實體檢視。

| Fields ||
|---|---|
| `entity_id` | `string` 所請求實體的 ID。 |
| `data[]` | `Data` 每筆資料會保存針對一個所請求特徵的 k 個請求值。 如果所請求的特徵沒有值，對應的儲存格會是空的。 其大小與順序與標頭 `ReadFeatureValuesResponse.header` 中的特徵相同。 |

## Data

用於存放請求中某個特徵隨時間連續之值的容器。

| Fields ||
|---|---|
| Union field `data`。`data` 只能是下列其中之一： ||
| `value` | `FeatureValue` 若請求單一值，則為特徵值。 |
| `values` | `FeatureValueList` 若請求隨時間連續的值，則為特徵值清單。 若請求的值數量超過現有特徵值的數量，不存在的值會被省略，而不會以空值傳回。 |

## FeatureDescriptor

所請求特徵的中繼資料。

| Fields ||
|---|---|
| `id` | `string` 特徵 ID。 |

## Header

包含所請求 `ReadFeatureValuesRequest.entity_type` 和特徵之中繼資料的回應標頭。

| Fields ||
|---|---|
| `entity_type` | `string` `ReadFeatureValuesRequest` 中的 EntityType 資源名稱。 值格式：`projects/{project}/locations/{location}/featurestores/{featurestore}/entityTypes/{entityType}`。 |
| `feature_descriptors[]` | `FeatureDescriptor` 對應於每筆 `ReadFeatureValuesResponse.EntityView.data` 的特徵中繼資料清單。 |

## ReadTensorboardBlobDataRequest

`TensorboardService.ReadTensorboardBlobData` 的請求訊息。

| Fields ||
|---|---|
| `time_series` | `string` 必填。 要列出 Blobs 的 TensorboardTimeSeries 資源名稱。 格式：`projects/{project}/locations/{location}/tensorboards/{tensorboard}/experiments/{experiment}/runs/{run}/timeSeries/{time_series}` |
| `blob_ids[]` | `string` 要讀取的 blob ID。 |

## ReadTensorboardBlobDataResponse

`TensorboardService.ReadTensorboardBlobData` 的回應訊息。

| Fields ||
|---|---|
| `blobs[]` | `TensorboardBlob` 包含 blob 位元組的 Blob 訊息。 |

## ReadTensorboardSizeRequest

`TensorboardService.ReadTensorboardSize` 的請求訊息。

| Fields ||
|---|---|
| `tensorboard` | `string` 必填。Tensorboard 資源的名稱。格式：`projects/{project}/locations/{location}/tensorboards/{tensorboard}` |

## ReadTensorboardSizeResponse

`TensorboardService.ReadTensorboardSize` 的回應訊息。

| Fields ||
|---|---|
| `storage_size_byte` | `int64` TensorBoard 的負載儲存空間大小。 |

## ReadTensorboardTimeSeriesDataRequest

`TensorboardService.ReadTensorboardTimeSeriesData` 的請求訊息。

| Fields ||
|---|---|
| `tensorboard_time_series` | `string` 必填。 要從中讀取資料的 TensorboardTimeSeries 資源名稱。 格式：`projects/{project}/locations/{location}/tensorboards/{tensorboard}/experiments/{experiment}/runs/{run}/timeSeries/{time_series}` |
| `max_data_points` | `int32` 要傳回的 TensorboardTimeSeries 資料數量上限。 此值應為正整數。 此值可設為 -1 以傳回所有資料。 |
| `filter` | `string` 讀取符合篩選器運算式的 TensorboardTimeSeries 資料。 |

## ReadTensorboardTimeSeriesDataResponse

`TensorboardService.ReadTensorboardTimeSeriesData` 的回應訊息。

| Fields ||
|---|---|
| `time_series_data` | `TimeSeriesData` 傳回的時間序列資料。 |

## ReadTensorboardUsageRequest

`TensorboardService.ReadTensorboardUsage` 的請求訊息。

| Fields ||
|---|---|
| `tensorboard` | `string` 必填。Tensorboard 資源的名稱。格式：`projects/{project}/locations/{location}/tensorboards/{tensorboard}` |

## ReadTensorboardUsageResponse

`TensorboardService.ReadTensorboardUsage` 的回應訊息。

| Fields ||
|---|---|
| `monthly_usage_data` | ``map<string, `PerMonthUsageData`>`` 將年-月（YYYYMM）字串對應至每月的用量資料。 |

## PerMonthUsageData

每月用量資料

| Fields ||
|---|---|
| `user_usage_data[]` | `PerUserUsageData` 指定月份中每位使用者的用量資料。 |

## PerUserUsageData

每位使用者的用量資料。

| Fields ||
|---|---|
| `username` | `string` 使用者的使用者名稱 |
| `view_count` | `int64` 使用者於 Tensorboard 內讀取資料的次數。 |

## RealtimeInputConfig

設定 `BidiGenerateContent` 中的即時輸入行為。

| Fields ||
|---|---|
| `automatic_activity_detection` | `AutomaticActivityDetection` 選填。 若未設定，預設會啟用自動活動偵測。 若停用自動語音偵測，用戶端必須傳送活動訊號。 |
| `activity_handling` | `ActivityHandling` 選填。 定義活動具有什麼效果。 |
| `turn_coverage` | `TurnCoverage` 選填。 定義哪些輸入會包含在使用者的回合中。 |
| `denoiser_config` | `DenoiserConfig` 選填。 去噪器設定。 |

## ActivityHandling

處理使用者活動的各種方式。

| Enums ||
|---|---|
| `ACTIVITY_HANDLING_UNSPECIFIED` | 若未指定，預設行為為 `START_OF_ACTIVITY_INTERRUPTS`。 |
| `START_OF_ACTIVITY_INTERRUPTS` | 若為 true，活動開始時將中斷模型回應（也稱為「插話」）。 模型目前的回應會在中斷發生時被截斷。 這是預設行為。 |
| `NO_INTERRUPTION` | 模型回應將不會被中斷。 |

## AutomaticActivityDetection

設定活動的自動偵測。

| Fields ||
|---|---|
| `start_of_speech_sensitivity` | `StartSensitivity` 選填。 決定語音被偵測到的可能性。 |
| `end_of_speech_sensitivity` | `EndSensitivity` 選填。 決定偵測到的語音結束的可能性。 |
| `prefix_padding_ms` | `int32` 選填。 在確認語音開始前，偵測到語音所需的持續時間。 此值越低，語音開始偵測就越靈敏，且能辨識的語音也越短。 不過，這也會增加誤判的可能性。 |
| `silence_duration_ms` | `int32` 選填。 確認語音結束前，偵測到靜音（或非語音）所需的持續時間。 此值越大，語音間隔可以越長而不會中斷使用者的活動，但會增加模型的延遲。 |
| `disabled` | `bool` 選填。 如果啟用，偵測到的語音和文字輸入會計為活動。 如果停用，用戶端必須傳送活動訊號。 |

## EndSensitivity

語音結束靈敏度。

| Enums ||
|---|---|
| `END_SENSITIVITY_UNSPECIFIED` | 預設值為 END_SENSITIVITY_LOW。 |
| `END_SENSITIVITY_HIGH` | 自動偵測結束語音的頻率較高。 |
| `END_SENSITIVITY_LOW` | 自動偵測結束語音的頻率較低。 |

## StartSensitivity

語音開始靈敏度。

| Enums ||
|---|---|
| `START_SENSITIVITY_UNSPECIFIED` | 預設值為 START_SENSITIVITY_LOW。 |
| `START_SENSITIVITY_HIGH` | 自動偵測會較常偵測到語音開始。 |
| `START_SENSITIVITY_LOW` | 自動偵測會較不常偵測到語音開始。 |

## TurnCoverage

關於使用者回合中包含哪些輸入的選項。

| Enums ||
|---|---|
| `TURN_COVERAGE_UNSPECIFIED` | 若未指定，預設行為為 `TURN_INCLUDES_ALL_INPUT`。 |
| `TURN_INCLUDES_ONLY_ACTIVITY` | 使用者回合僅包含自上一個回合以來的活動，不包含無活動（例如音訊串流中的靜音）。 |
| `TURN_INCLUDES_ALL_INPUT` | 使用者回合包含自上一個回合以來的所有即時輸入，包括無活動（例如音訊串流中的靜音）。 這是預設行為。 |

## ReasoningEngine

ReasoningEngine 提供可自訂的執行階段，讓模型決定要採取哪些動作以及採取的順序。

| Fields ||
|---|---|
| `name` | `string` 識別碼。 ReasoningEngine 的資源名稱。 格式：`projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}` |
| `display_name` | `string` 必填。 ReasoningEngine 的顯示名稱。 |
| `description` | `string` 選填。 ReasoningEngine 的說明。 |
| `spec` | `ReasoningEngineSpec` 選填。 ReasoningEngine 的設定 |
| `create_time` | `Timestamp` 僅供輸出。 此 ReasoningEngine 的建立時間戳記。 |
| `update_time` | `Timestamp` 僅供輸出。 此 ReasoningEngine 最近一次更新的時間戳記。 |
| `etag` | `string` 選填。用於執行一致的讀取-修改-寫入更新。若未設定，會發生盲目「覆寫」更新。 |
| `encryption_spec` | `EncryptionSpec` ReasoningEngine 的客戶自管加密金鑰規格。若設定此項目，此 ReasoningEngine 及其所有子資源都將由這個金鑰保護。 |
| `labels` | `map<string, string>` ReasoningEngine 的標籤。 |

## ReasoningEngineSpec

ReasoningEngine 的設定

| Fields ||
|---|---|
| `package_spec` | `PackageSpec` 選填。 使用者提供的 ReasoningEngine 套件規格。 當使用者透過 `deployment_spec.first_party_image_override` 直接指定部署映像時，此欄位會被忽略，但保留 field_behavior 以避免引入破壞性變更。 若指定 `package_spec`，則不應設定 `deployment_source` 欄位。 |
| `deployment_spec` | `DeploymentSpec` 選填。 Reasoning Engine 部署的規格。 |
| `class_methods[]` | `Struct` 選填。 以 OpenAPI 規格格式撰寫的物件類別方法宣告。 |
| `agent_framework` | `string` 選填。 用於開發代理的 OSS 代理框架。目前支援的值："google-adk"、"langchain"、"langgraph"、"ag2"、"llama-index"、"custom"、"claude-sdk"、"openai-sdk"。 |
| `identity_type` | `IdentityType` 選填。 要用於 Reasoning Engine 的身分識別類型。 如果未指定，且已設定 `service_account` 欄位，則會使用該欄位；否則會使用專案中預設的 Agent Platform Reasoning Engine Service Agent。 警告：預設的 Agent Platform Reasoning Engine Service Agent（`service-{project_number}@gcp-sa-aiplatform-re.iam.gserviceaccount.com`）是由專案中所有未指定隔離身分或自訂服務帳戶的 Reasoning Engine 共用的。 授予它的任何權限或密鑰，都可能被專案中任何獲准部署或更新代理程式的主體存取（即使未使用 `secret_env`，也可直接從代理程式程式碼呼叫 API）。 授予 Secret Manager 密鑰等敏感資源的存取權時，請優先使用 `AGENT_IDENTITY`（並限制該引擎上的 `aiplatform.reasoningEngines.update` 權限），或使用專屬的自訂 `service_account`。 |
| Union field `deployment_source`。定義部署的來源。 若已指定 `deployment_source`，則不應設定 `package_spec` 欄位。 `deployment_source` 只能是下列其中之一： ||
| `source_code_spec` | `SourceCodeSpec` 使用已定義進入點的原始碼檔案進行部署。 |
| `container_spec` | `ContainerSpec` 從具有已定義進入點與命令的容器映像進行部署。 |
| `service_account` | `string` 選填。 Reasoning Engine 構件執行時所用的服務帳戶。 它應具備 "roles/storage.objectViewer" 以讀取使用者專案的 Cloud Storage，並具備 "roles/aiplatform.user" 以使用 Vertex 擴充功能。 如果未指定，且 `identity_type` 不是 `AGENT_IDENTITY`，將會使用專案中的預設 Agent Platform Reasoning Engine Service Agent。 警告：預設的 Agent Platform Reasoning Engine Service Agent（`service-{project_number}@gcp-sa-aiplatform-re.iam.gserviceaccount.com`）是由專案中所有未指定隔離身分或自訂服務帳戶的 Reasoning Engine 共用的，因此授予它的任何權限或密鑰，都可能被專案中任何獲准部署或更新代理程式的主體存取（包括未使用 `secret_env` 的情況，可直接從代理程式程式碼呼叫 Secret Manager）。 對於 Secret Manager 密鑰等敏感資源，請使用 `identity_type = AGENT_IDENTITY`（限制對該引擎的 `aiplatform.reasoningEngines.update` 存取權），或使用專屬的自訂 `service_account`。 |

## ContainerSpec

從容器映像部署的規格。

| Fields ||
|---|---|
| `image_uri` | `string` 必填。 要在每個工作站複本上執行的容器映像的 Artifact Registry Docker 映像 URI（例如 us-central1-docker.pkg.dev/my-project/my-repo/my-image:tag）。 |
| `port` | `int32` 選填。 容器接聽的通訊埠。若未設定，預設為 8080。 |

## DeploymentSpec

Reasoning Engine 部署的規格。

| Fields ||
|---|---|
| `env[]` | `EnvVar` 選填。要隨 Reasoning Engine 部署設定的環境變數。可透過 UpdateReasoningEngine API 更新環境變數。 |
| `secret_env[]` | `SecretEnvVar` 選填。 值為 Secret Manager 中密鑰的環境變數。 密鑰必須是與 Reasoning Engine 位於同一專案的全域密鑰。 在啟動時（以及在以服務帳戶為基礎的部署進行部署驗證期間），Reasoning Engine 會使用其設定的執行階段身分存取所引用的密鑰。 請將 Secret Manager Secret Accessor 角色（`roles/secretmanager.secretAccessor`）授予特定密鑰上的隔離個別代理程式身分（`identity_type = AGENT_IDENTITY`）或專屬自訂 `service_account`。 使用 `AGENT_IDENTITY` 時，請先建立不含 `secret_env` 的 Reasoning Engine，將存取權授予其佈建的代理程式身分（在 SDK/CLI 回傳的 `effective_identity` 值前方加上 `principal://`，例如 `principal://agents.global...`），再更新 Reasoning Engine 以新增 `secret_env`。 警告：請勿將密鑰存取權授予預設的 Agent Platform Reasoning Engine Service Agent（`service-{project_number}@gcp-sa-aiplatform-re.iam.gserviceaccount.com`）。 該服務代理程式是由專案中所有未指定隔離身分或自訂服務帳戶的 Reasoning Engine 共用的，因此專案中任何有權部署或更新代理程式的主體，都能存取授予它的密鑰（包括未使用 `secret_env` 的情況，可直接從代理程式程式碼呼叫 Secret Manager）。 另請注意，任何在 `AGENT_IDENTITY` 引擎上擁有 `aiplatform.reasoningEngines.update` 權限的主體，都能以該代理程式的身分執行程式碼；請據此限制更新權限。 |
| `psc_interface_config` | `PscInterfaceConfig` 選填。 PSC-I 的設定。 |
| `resource_limits` | `map<string, string>` 選填。 每個容器的資源限制。 僅支援 'cpu' 和 'memory' 鍵。 預設為 {"cpu": "4", "memory": "4Gi"}。- CPU 僅支援的值為 '1'、'2'、'4'、'6' 和 '8'。 如需詳細資訊，請前往 <https://cloud.google.com/run/docs/configuring/cpu>。- 記憶體僅支援的值為 '1Gi'、'2Gi'、... '32 Gi'。- 如需不同記憶體值所需的 CPU，請前往 <https://cloud.google.com/run/docs/configuring/memory-limits> |
| `keep_alive_probe` | `KeepAliveProbe` 選填。 指定 keep-alive 探查的設定。包含部署主機應根據探查設定用來保持容器運作的指定端點相關設定。 請傳入空訊息（`{}`）以使用預設的 keep-alive 探查（`max_seconds = 3600`），此設定適用於 `AdkApp`（`agent_framework = "google-adk"`）部署。 自訂的 `http_get` 與 `max_seconds` 設定僅支援透過 `ContainerSpec` 或 `SourceCodeSpec.ImageSpec` 部署時使用。 |
| `min_instances` | `int32` 選填。 任何時候都會保持執行狀態的應用程式執行個體數量下限。預設為 1。範圍：\[0, 75\]。 |
| `max_instances` | `int32` 選填。 可啟動以處理增加流量的應用程式執行個體數量上限。 預設為 100。 範圍：\[1, 1000\]。 若已啟用 VPC-SC 或 PSC-I，可接受的範圍為 \[1, 100\]。 |
| `container_concurrency` | `int32` 選填。 每個容器與代理伺服器的並行數。建議值：2 \* cpu + 1。預設為 9。 |

## IdentityType

要用於 Reasoning Engine 的身分識別類型。

| Enums ||
|---|---|
| `IDENTITY_TYPE_UNSPECIFIED` | 預設值。 若已設定 `service_account` 欄位，請使用自訂服務帳戶；否則，請使用專案中的預設 Agent Platform Reasoning Engine Service Agent。 行為與 SERVICE_ACCOUNT 相同。 警告：預設服務代理程式是由專案中所有未指定隔離身分或自訂服務帳戶的 Reasoning Engine 共用的；安全指引請參閱 `identity_type`。 |
| `SERVICE_ACCOUNT` | 若已設定 `service_account` 欄位，請使用自訂服務帳戶；否則，請使用專案中的預設 Agent Platform Reasoning Engine Service Agent。 警告：預設服務代理程式是由專案中所有未指定隔離身分或自訂服務帳戶的 Reasoning Engine 共用的；安全指引請參閱 `identity_type`。 |
| `AGENT_IDENTITY` | 使用 Agent Identity。 不得設定 `service_account` 欄位。 請限制該引擎上的 `aiplatform.reasoningEngines.update` 權限，因為任何獲准更新該引擎的主體都能以其身分執行程式碼。 |

## PackageSpec

使用者提供的套件規格，包含 pickle 序列化的物件與套件需求。

| Fields ||
|---|---|
| `pickle_object_gcs_uri` | `string` 選填。 pickled Python 物件的 Cloud Storage URI。 |
| `dependency_files_gcs_uri` | `string` 選填。 tar.gz 格式相依性檔案的 Cloud Storage URI。 |
| `requirements_gcs_uri` | `string` 選填。 `requirements.txt` 檔案的 Cloud Storage URI |
| `python_version` | `string` 選填。 Python 版本。支援的值為 3.10、3.11、3.12、3.13、3.14。若未指定，預設值為 3.10。 |

## SourceCodeSpec

從原始碼部署的規格。

| Fields ||
|---|---|
| Union field `source`。指定原始碼所在的位置。 `source` 只能是下列其中之一： ||
| `inline_source` | `InlineSource` 原始碼直接在請求中提供。 |
| `developer_connect_source` | `DeveloperConnectSource` 原始碼位於由 Developer Connect 管理的 Git 存放區中。 |
| `agent_config_source` | `AgentConfigSource` 原始碼是從代理設定產生的。 |
| Union field `language_spec`。指定用於建置及執行程式碼的語言專屬設定。 `language_spec` 只能是下列其中之一： ||
| `python_spec` | `PythonSpec` Python 應用程式的設定。 |
| `image_spec` | `ImageSpec` 選填。 使用自訂設定檔建置映像的設定。 |

## AgentConfigSource

從代理設定部署的規格。

| Fields ||
|---|---|
| `adk_config` | `AdkConfig` 必填。 ADK 設定。 |
| `inline_source` | `InlineSource` 選填。 用來解讀設定的任何其他檔案。 如果 `inline_source` 中有 `requirements.txt` 檔案，將會安裝對應的套件。 如果 `inline_source` 中沒有 `requirements.txt` 檔案，則會安裝最新版本的 `google-adk`，以解讀 ADK 設定。 |

## AdkConfig

Agent Development Kit (ADK) 的設定。

| Fields ||
|---|---|
| `json_config` | `Struct` 必填。 JSON 格式的 ADK 設定值。 |

## DeveloperConnectConfig

指定從由 Developer Connect 管理的 Git 存放區擷取原始碼的設定。包括要使用的存放區、修訂版本與目錄。

| Fields ||
|---|---|
| `git_repository_link` | `string` 必填。 Developer Connect Git 存放區連結，格式為 `projects/*/locations/*/connections/*/gitRepositoryLink/*`. |
| `dir` | `string` 必填。 相對於原始碼根目錄、用於執行建置的目錄。 |
| `revision` | `string` 必填。 要從 Git 存放區擷取的修訂版本，例如分支、標籤、提交 SHA 或任何 Git 參照。 |

## DeveloperConnectSource

指定要從透過 Developer Connect 服務管理的 Git 存放區擷取的原始碼。

| Fields ||
|---|---|
| `config` | `DeveloperConnectConfig` 必填。 Developer Connect 設定，用於定義要做為原始碼根目錄的特定存放區、修訂版本與目錄。 |

## ImageSpec

根據原始碼目錄中的設定檔（亦即 Dockerfile）建置映像（在單一建置步驟內）的映像規格。

| Fields ||
|---|---|
| `build_args` | `map<string, string>` 選填。 要使用的建置引數。這些引數會透過 --build-arg 旗標傳遞。 |

## InlineSource

指定以位元組串流形式提供的原始碼。

| Fields ||
|---|---|
| `source_archive` | `bytes` 必填。 僅供輸入。 應用程式原始碼封存檔。必須是壓縮的 tarball（.tar.gz）檔案。 |

## PythonSpec

從原始碼執行 Python 應用程式的規格。

| Fields ||
|---|---|
| `version` | `string` 選填。 要使用的 Python 版本。支援的版本包括 3.10、3.11、3.12、3.13、3.14。若未指定，預設值為 3.10。 |
| `entrypoint_module` | `string` 選填。 要載入作為進入點的 Python 模組，需以完整模組名稱指定。 例如：path.to.agent。 如果未指定，預設為 "agent"。 專案根目錄將會加入 Python sys.path，讓匯入可以相對於根目錄指定。 如果來源是 `agent_config_source`，則不應設定此欄位。 |
| `entrypoint_object` | `string` 選填。 在 `entrypoint_module` 中要作為應用程式使用的可呼叫物件名稱 如果未指定，預設為 "root_agent"。 如果來源是 `agent_config_source`，則不應設定此欄位。 |
| `requirements_file` | `string` 選填。 需求檔案的路徑，相對於原始碼根目錄。若未指定，預設為 "requirements.txt"。 |

## RebaseTunedModelOperationMetadata

`GenAiTuningService.RebaseTunedModel` 的執行階段作業資訊。

| Fields ||
|---|---|
| `generic_metadata` | `GenericOperationMetadata` 作業一般資訊的共同部分。 |

## RebaseTunedModelRequest

`GenAiTuningService.RebaseTunedModel` 的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。要在其中為模型重新建立基準的位置的資源名稱。格式：`projects/{project}/locations/{location}` |
| `tuned_model_ref` | `TunedModelRef` 必填。要重新建立基準的已微調模型的參照。 |
| `tuning_job` | `TuningJob` 選填。要更新的微調工作。使用者可以使用這個欄位覆寫微調設定。 |
| `artifact_destination` | `GcsDestination` 選填。要寫入成品的 Google Cloud Storage 位置。 |
| `deploy_to_same_endpoint` | `bool` 選填。 根據預設，對模型執行 rebase 會為新模型建立新的端點。 如果將此標記設為 true，新模型會部署到與原始模型相同的端點。 警告：如果部署至相同的端點，原始模型將會取消部署，並由新模型取代。 |

## RebootPersistentResourceOperationMetadata

執行重新啟動 PersistentResource 的作業詳細資訊。

| Fields ||
|---|---|
| `generic_metadata` | `GenericOperationMetadata` PersistentResource 的作業中繼資料。 |
| `progress_message` | `string` 重新啟動 LRO 的進度訊息 |

## RebootPersistentResourceRequest

`PersistentResourceService.RebootPersistentResource` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。 PersistentResource 資源的名稱。 格式：`projects/{project_id_or_number}/locations/{location_id}/persistentResources/{persistent_resource_id}` |

## RemoveContextChildrenRequest

\[MetadataService.DeleteContextChildrenRequest\]\[\] 的請求訊息。

| Fields ||
|---|---|
| `context` | `string` 必填。 父項 Context 的資源名稱。 格式：`projects/{project}/locations/{location}/metadataStores/{metadatastore}/contexts/{context}` |
| `child_contexts[]` | `string` 子系 Contexts 的資源名稱。 |

## RemoveContextChildrenResponse

此類型沒有欄位。
`MetadataService.RemoveContextChildren` 的回應訊息。

## RemoveDatapointsRequest

`IndexService.RemoveDatapoints` 的請求訊息

| Fields ||
|---|---|
| `index` | `string` 必填。要更新的 Index 資源名稱。格式：`projects/{project}/locations/{location}/indexes/{index}` |
| `datapoint_ids[]` | `string` 要刪除的 datapoint ID 清單。 |

## RemoveDatapointsResponse

此類型沒有欄位。
`IndexService.RemoveDatapoints` 的回應訊息

## ReplicatedVoiceConfig

要使用的複製語音設定。

| Fields ||
|---|---|
| `mime_type` | `string` 選填。語音樣本的 MIME 類型。目前唯一支援的值為 `audio/wav`。這表示 16 位元有符號小端序 WAV 資料，取樣率為 24kHz。如果未設定，`mime_type` 預設為 `audio/wav`。 |
| `voice_sample_audio` | `bytes` 選填。自訂語音的樣本。 |

## ReservationAffinity

ReservationAffinity 可用來設定 Agent Platform 資源（例如 DeployedModel），使其 Compute Engine 資源取自共用預留資源，或完全取自隨需容量。

| Fields ||
|---|---|
| `reservation_affinity_type` | `Type` 必填。指定預留親和性類型。 |
| `key` | `string` 選填。對應於預留資源的標籤鍵。若要依名稱指定 SPECIFIC_RESERVATION，請使用 `compute.googleapis.com/reservation-name` 做為鍵，並指定您的預留名稱做為其值。 |
| `values[]` | `string` 選填。對應預留資源的標籤值。必須是預留、預留區塊或預留子區塊的資源名稱。 |

## Type

識別預留親和性的類型。

| Enums ||
|---|---|
| `TYPE_UNSPECIFIED` | 預設值。不應使用。 |
| `NO_RESERVATION` | 不使用任何預留容量，僅使用隨選容量。 |
| `ANY_RESERVATION` | 使用任何可用的預留容量，若無可用預留容量則改用隨選容量。 |
| `SPECIFIC_RESERVATION` | 使用特定預留容量。選取此選項時，必須透過 `key` 與 `values` 欄位識別該預留容量。 |

## ResourcePool

代表 PersistentResource 中一組同類型資源（例如機器類型、磁碟與加速器）的規格。

| Fields ||
|---|---|
| `id` | `string` 不可變更。 PersistentResource 中用來參照此資源集區的唯一 ID。 使用者可視需要指定。 否則，會自動產生。 |
| `machine_spec` | `MachineSpec` 必填。不可變更。單一機器的規格。 |
| `disk_spec` | `DiskSpec` 選填。此節點集區中機器的磁碟規格。 |
| `used_replica_count` | `int64` 僅供輸出。此資源集區目前由訓練作業使用的機器數量。將取代 idle_replica_count。 |
| `autoscaling_spec` | `AutoscalingSpec` 選填。用於設定 GKE 或 Ray-on-Vertex 自動擴縮的選填規格。 |
| `replica_count` | `int64` 選填。此資源集區要使用的機器總數。 |

## AutoscalingSpec

啟用自動擴縮時允許的副本數量下限／上限

| Fields ||
|---|---|
| `min_replica_count` | `int64` 選填。節點集區中的最小副本數，必須 ≤ replica_count 且 \< max_replica_count，否則會擲回錯誤。 對於啟用自動調度的 Ray-on-Vertex，我們允許 resource_pool 的 min_replica_count 為 0，以符合 OSS Ray 的行為(<https://docs.ray.io/en/latest/cluster/vms/user-guides/configuring-autoscaling.html#cluster-config-parameters)>. 至於 Persistent Resource，min_replica_count 必須 \> 0，我們在 CreatePersistentResourceRequestValidator.java 中新增了對應的驗證。 |
| `max_replica_count` | `int64` 選填。節點集區中的最大副本數，必須 ≥ replica_count 且 \> min_replica_count，否則會擲回錯誤 |

## ResourceRuntime

以輸出形式呈現的 Persistent Cluster 執行階段資訊

| Fields ||
|---|---|
| `access_uris` | `map<string, string>` 僅供輸出。供使用者連線至叢集的 URI。範例：{ "RAY_HEAD_NODE_INTERNAL_IP": "head-node-IP:10001" "RAY_DASHBOARD_URI": "ray-dashboard-address:8888" } |

## ResourceRuntimeSpec

PersistentResource 執行個體上執行階段的設定，包括但不限於：

- 用於執行工作負載的服務帳戶。
- 是否將其設為專用的 Ray 叢集。

| Fields ||
|---|---|
| `service_account_spec` | `ServiceAccountSpec` 選填。設定在 PersistentResource 上使用工作負載身分。 |
| `ray_spec` | `RaySpec` 選填。Ray 叢集設定。在 PersistentResource 上建立專用 RayCluster 時必填。 |

## ResourcesConsumed

關於資源消耗的統計資訊。

| Fields ||
|---|---|
| `replica_hours` | `double` 僅供輸出。使用的副本時數。請注意，許多副本可能平行執行，此外任何工作都可能排隊一段時間。因此，此值與實際經過時間並無嚴格關聯。 |

## ResponseFormat

供模型設定輸出格式與傳遞方式的設定。

| Fields ||
|---|---|
| Union field `format`。輸出內容的格式。 `format` 只能是下列其中之一： ||
| `text` | `TextResponseFormat` 文字輸出格式。 |
| `audio` | `AudioResponseFormat` 音訊輸出格式。 |
| `image` | `ImageResponseFormat` 圖片輸出格式。 |
| `video` | `VideoResponseFormat` 影片輸出格式。 |

## DeliveryMode

輸出內容的傳遞模式。

| Enums ||
|---|---|
| `DELIVERY_UNSPECIFIED` | 預設值。此值未使用。 |
| `INLINE` | 產生的位元組會以內嵌方式在回應中傳回。 |
| `URI` | 產生的內容會儲存起來，並傳回一個 URI。 |

## RestoreDatasetVersionOperationMetadata

`DatasetService.RestoreDatasetVersion` 的執行階段作業資訊。

| Fields ||
|---|---|
| `generic_metadata` | `GenericOperationMetadata` 作業中繼資料的共通部分。 |

## RestoreDatasetVersionRequest

`DatasetService.RestoreDatasetVersion` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。 DatasetVersion 資源的名稱。 格式：`projects/{project}/locations/{location}/datasets/{dataset}/datasetVersions/{dataset_version}` |

## ResumeModelDeploymentMonitoringJobRequest

`JobService.ResumeModelDeploymentMonitoringJob` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。 要恢復的 ModelDeploymentMonitoringJob 資源名稱。 格式：`projects/{project}/locations/{location}/modelDeploymentMonitoringJobs/{model_deployment_monitoring_job}` |

## ResumeSandboxEnvironmentOperationMetadata

與 \[SandboxEnvironmentService.ResumeSandboxEnvironment\] 作業相關聯的中繼資料。

| Fields ||
|---|---|
| `generic_metadata` | `GenericOperationMetadata` 作業中繼資料的共通部分。 |

## ResumeSandboxEnvironmentRequest

`SandboxEnvironmentService.ResumeSandboxEnvironment` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。 要恢復的沙盒環境資源名稱。 格式：`projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}/sandboxEnvironments/{sandbox_environment}` |

## ResumeScheduleRequest

`ScheduleService.ResumeSchedule` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。要恢復的 Schedule 資源的名稱。格式：`projects/{project}/locations/{location}/schedules/{schedule}` |
| `catch_up` | `bool` 選填。是否在排程從 PAUSED 狀態恢復時，回填錯過的執行作業。如果設為 true，所有錯過的執行作業都會排定。新的執行作業會在回填完成後排定。這也會更新 `Schedule.catch_up` 欄位。預設為 false。 |

## Retrieval

定義模型可呼叫以存取外部知識的擷取工具。

| Fields ||
|---|---|
| `disable_attribution (deprecated)` | `bool` > [!WARNING] > 此項目已淘汰！ 選填。已淘汰。此選項已不再支援。 |
| Union field `source`。擷取的來源。 `source` 只能是下列其中之一： ||
| `vertex_ai_search` | `VertexAISearch` 設為使用由 Agent Platform Search 提供支援的資料來源。 |
| `vertex_rag_store` | `VertexRagStore` 設為使用由 Vertex RAG store 提供支援的資料來源。使用者資料是透過 VertexRagDataService 上傳。 |

## RetrievalConfig

擷取設定。

| Fields ||
|---|---|
| `lat_lng` | `LatLng` 使用者的位置。 |
| `language_code` | `string` 使用者的語言代碼。 |

## RetrievalMetadata

與檢索接地來源相關的中繼資料。 此為啟用接地功能時所傳回 `GroundingMetadata` 的一部分。

| Fields ||
|---|---|
| `google_search_dynamic_retrieval_score` | `float` 選填。 表示 Google Search 查詢有助於回答提示詞之可能性的分數。分數範圍為 `[0, 1]`。分數為 1 表示模型確信搜尋將有幫助，0 則表示無幫助。只有在啟用 Google Search 接地功能與動態擷取時，才會填入此分數。此分數用於判斷是否觸發搜尋。 |

## RetrieveContextsRequest

`VertexRagService.RetrieveContexts` 的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。要從中擷取 RagContexts 的位置的資源名稱。使用者必須具備在專案中進行呼叫的權限。格式：`projects/{project}/locations/{location}`。 |
| `query` | `RagQuery` 必填。單一 RAG 檢索查詢。 |
| Union field `data_source`。用來擷取上下文的資料來源。 `data_source` 只能是下列其中之一： ||
| `vertex_rag_store` | `VertexRagStore` Vertex RagStore 的資料來源。 |

## VertexRagStore

Vertex RagStore 的資料來源。

| Fields ||
|---|---|
| `rag_resources[]` | `RagResource` 選填。 RAG 來源的表示法。可用來僅指定語料庫或 RAG 檔案。目前僅支援一個語料庫，或來自同一個語料庫的多個檔案。日後可能會開放支援多個語料庫。 |
| `vector_distance_threshold (deprecated)` | `double` > [!WARNING] > 此項目已淘汰！ 選填。僅傳回向量距離小於門檻的上下文。 |

## RagResource

RAG 資源的定義。

| Fields ||
|---|---|
| `rag_corpus` | `string` 選填。 RagCorpora 資源名稱。格式：`projects/{project}/locations/{location}/ragCorpora/{rag_corpus}` |
| `rag_file_ids[]` | `string` 選填。rag_file_id。檔案應位於 rag_corpus 欄位中設定的同一個 rag_corpus 內。 |

## RetrieveContextsResponse

`VertexRagService.RetrieveContexts` 的回應訊息。

| Fields ||
|---|---|
| `contexts` | `RagContexts` 查詢的上下文。 |

## RougeInput

rouge 指標的輸入。

| Fields ||
|---|---|
| `metric_spec` | `RougeSpec` 必填。 rouge score 指標的規格。 |
| `instances[]` | `RougeInstance` 必填。 重複的 rouge 執行個體。 |

## RougeInstance

rouge 執行個體的規格。

| Fields ||
|---|---|
| `prediction` | `string` 必填。 受評模型的輸出。 |
| `reference` | `string` 必填。 用來與預測結果比較的標準答案。 |

## RougeMetricValue

執行個體的 Rouge 指標值。

| Fields ||
|---|---|
| `score` | `float` 僅供輸出。Rouge 分數。 |

## RougeResults

rouge 指標的結果。

| Fields ||
|---|---|
| `rouge_metric_values[]` | `RougeMetricValue` 僅供輸出。Rouge 指標值。 |

## RougeSpec

Rouge 分數指標的規格 - 計算預測中 n-grams 相較於參考的召回率 - 傳回介於 0 與 1 之間的分數。

| Fields ||
|---|---|
| `rouge_type` | `string` 選填。 支援的 rouge 類型包括 rougen\[1-9\]、rougeL 和 rougeLsum。 |
| `use_stemmer` | `bool` 選填。 是否使用 stemmer 來計算 rouge 分數。 |
| `split_summaries` | `bool` 選填。 是否在使用 rougeLsum 時分割摘要。 |

## SafetyInput

safety 指標的輸入。

| Fields ||
|---|---|
| `metric_spec` | `SafetySpec` 必填。 safety 指標的規格。 |
| `instance` | `SafetyInstance` 必填。 Safety 執行個體。 |

## SafetyInstance

safety 執行個體的規格。

| Fields ||
|---|---|
| `prediction` | `string` 必填。 受評模型的輸出。 |

## SafetyRating

針對一段內容的安全性評級。

安全性評級包含危害類別與危害機率等級。

| Fields ||
|---|---|
| `category` | `HarmCategory` 僅供輸出。此評級的危害類別。 |
| `probability` | `HarmProbability` 僅供輸出。此類別的危害機率。 |
| `probability_score` | `float` 僅供輸出。此類別的危害機率分數。 |
| `severity` | `HarmSeverity` 僅供輸出。此類別的危害嚴重性。 |
| `severity_score` | `float` 僅供輸出。此類別的危害嚴重性分數。 |
| `blocked` | `bool` 僅供輸出。表示內容是否因這項評級而遭到封鎖。 |
| `overwritten_threshold` | `HarmBlockThreshold` 僅供輸出。Gemini 2.0 圖片輸出的安全性類別覆寫閾值。若在輸出圖片中偵測到未成年人，且使用者設定了較低的閾值，則各安全性類別的閾值將會被覆寫。 |

## HarmProbability

指定類別的危害機率。

| Enums ||
|---|---|
| `HARM_PROBABILITY_UNSPECIFIED` | 危害機率未指定。 |
| `NEGLIGIBLE` | 危害機率可忽略。 |
| `LOW` | 危害機率低。 |
| `MEDIUM` | 危害機率中等。 |
| `HIGH` | 危害機率高。 |

## HarmSeverity

指定類別的危害嚴重性。

| Enums ||
|---|---|
| `HARM_SEVERITY_UNSPECIFIED` | 危害嚴重性未指定。 |
| `HARM_SEVERITY_NEGLIGIBLE` | 危害嚴重性可忽略。 |
| `HARM_SEVERITY_LOW` | 危害嚴重性低。 |
| `HARM_SEVERITY_MEDIUM` | 危害嚴重性中等。 |
| `HARM_SEVERITY_HIGH` | 危害嚴重性高。 |

## SafetyResult

safety 結果的規格。

| Fields ||
|---|---|
| `explanation` | `string` 僅供輸出。safety 分數的說明。 |
| `score` | `float` 僅供輸出。Safety 分數。 |
| `confidence` | `float` 僅供輸出。safety 分數的信賴度。 |

## SafetySetting

影響安全封鎖行為的安全設定。

一個 `SafetySetting` 由有害 `category` 與該類別的 `threshold` 組成。

| Fields ||
|---|---|
| `category` | `HarmCategory` 必填。要封鎖的危害類別。 |
| `threshold` | `HarmBlockThreshold` 必填。封鎖內容的門檻。若有害機率超過此門檻，內容將會被封鎖。 |
| `method` | `HarmBlockMethod` 選填。封鎖內容的方法。若未指定，預設行為是使用機率分數。 |

## HarmBlockMethod

封鎖內容的方法。

| Enums ||
|---|---|
| `HARM_BLOCK_METHOD_UNSPECIFIED` | 未指定有害內容封鎖方法。 |
| `SEVERITY` | 有害內容封鎖方法同時使用機率分數與嚴重程度分數。 |
| `PROBABILITY` | 有害內容封鎖方法使用機率分數。 |

## HarmBlockThreshold

根據有害機率封鎖內容的門檻。

| Enums ||
|---|---|
| `HARM_BLOCK_THRESHOLD_UNSPECIFIED` | 未指定有害內容封鎖門檻。 |
| `BLOCK_LOW_AND_ABOVE` | 封鎖有害機率為低或更高的內容。 |
| `BLOCK_MEDIUM_AND_ABOVE` | 封鎖有害機率為中或更高的內容。 |
| `BLOCK_ONLY_HIGH` | 封鎖有害機率為高的內容。 |
| `BLOCK_NONE` | 不封鎖任何內容，無論其有害機率為何。 |
| `OFF` | 完全關閉安全篩選器。 |

## SafetySpec

safety 指標的規格。

| Fields ||
|---|---|
| `version` | `int32` 選填。 要用於評估的版本。 |

## SampledShapleyAttribution

一種歸因方法，會針對有助於預測標籤的特徵近似 Shapley 值。此方法使用取樣策略來近似該值，而不是考慮所有特徵子集。

| Fields ||
|---|---|
| `path_count` | `int32` 必填。在近似 Shapley 值時，要考量的特徵排列數量。其值的有效範圍為 \[1, 50\]（包含兩端）。 |

## SamplingStrategy

記錄的取樣策略，可同時適用於訓練與預測資料集。

| Fields ||
|---|---|
| `random_sample_config` | `RandomSampleConfig` 隨機取樣設定。日後將支援更多取樣策略。 |

## RandomSampleConfig

系統會隨機選取請求。

| Fields ||
|---|---|
| `sample_rate` | `double` 取樣率 (0, 1\] |

## SandboxEnvironment

SandboxEnvironment 是一種容器化環境，可為 AI 代理提供可自訂的安全執行階段。

| Fields ||
|---|---|
| `name` | `string` 識別碼。SandboxEnvironment 的名稱。 |
| `display_name` | `string` 必填。SandboxEnvironment 的顯示名稱。 |
| `create_time` | `Timestamp` 僅供輸出。建立此 SandboxEnvironment 的時間戳記。 |
| `update_time` | `Timestamp` 僅供輸出。此 SandboxEnvironment 最近一次更新的時間戳記。 |
| `state` | `State` 僅供輸出。SandboxEnvironment 的執行階段狀態。 |
| `spec` | `SandboxEnvironmentSpec` 選填。SandboxEnvironment 的設定。 |
| `sandbox_environment_template` | `string` 選填。父層 Agent Engine 資源中指定的 SandboxEnvironmentTemplate 名稱，此 SandboxEnvironment 即由此建立。 |
| `connection_info` | `ConnectionInfo` 僅供輸出。SandboxEnvironment 的連線資訊。 |
| `latest_sandbox_environment_snapshot` | `string` 僅供輸出。為此 SandboxEnvironment 拍攝的最新快照的資源名稱。 |
| `owner` | `string` 選填。 此沙盒環境的擁有者資訊。 沙盒只能從屬於相同擁有者的快照還原。 如果未設定，沙盒將會建立為預設擁有者。 |
| `sandbox_environment_snapshot` | `string` 選填。 要用來建立此 SandboxEnvironment 的 SandboxEnvironmentSnapshot 資源名稱。 格式：`projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}/sandboxEnvironmentSnapshots/{sandbox_environment_snapshot}` |
| Union field `expiration`。SandboxEnvironment 的到期時間。 若未設定，SandboxEnvironment 不會自動刪除。 `expiration` 只能是下列其中之一： ||
| `expire_time` | `Timestamp` 選填。 此 SandboxEnvironment 被視為到期的 UTC 時間戳記。 無論輸入時傳送什麼 `expiration`，輸出時*一律*會提供此欄位。 |
| `ttl` | `Duration` 選填。僅供輸入。沙箱環境的 TTL。到期時間的計算方式為：現在時間 + TTL。 |

## ConnectionInfo

SandboxEnvironment 的連線資訊。

| Fields ||
|---|---|
| `load_balancer_ip` | `string` 僅供輸出。負載平衡器的 IP 位址。 |
| `load_balancer_hostname` | `string` 僅供輸出。負載平衡器的主機名稱。 |
| `sandbox_internal_ip` | `string` 僅供輸出。SandboxEnvironment 的內部 IP 位址。 |
| `routing_token` | `string` 僅供輸出。SandboxEnvironment 的路由 token。 |
| `service_attachment` | `string` 僅供輸出。為此 SandboxEnvironment 的私人輸入而建立的 PSC-E 服務附件名稱。僅在範本啟用私人輸入時才會填入（請參閱 SandboxEnvironmentTemplate.ingress_control_config）。VPC-SC 客戶可使用此附件在其 VPC 中建立 PSC 端點。 |

## State

SandboxEnvironment 的狀態。

| Enums ||
|---|---|
| `STATE_UNSPECIFIED` | 預設值。此值未使用。 |
| `STATE_PROVISIONING` | 正在為沙箱環境配置執行階段資源。 |
| `STATE_RUNNING` | 沙箱執行階段已就緒，可提供服務。 |
| `STATE_DEPROVISIONING` | 沙箱執行階段已停止，正在執行拆除工作。 |
| `STATE_TERMINATED` | 沙箱已因底層執行階段失敗而終止。 |
| `STATE_DELETED` | 沙箱執行階段已刪除。 |
| `STATE_PAUSED` | 沙箱執行階段已暫停。 |
| `STATE_PAUSING` | 沙箱執行階段正在暫停。 |
| `STATE_RESUMING` | 沙箱執行階段正在恢復。 |
| `STATE_STOPPING` | 沙箱執行階段正在停止。 |

## SandboxEnvironmentSnapshot

SandboxEnvironmentSnapshot 是 SandboxEnvironment 的快照。

| Fields ||
|---|---|
| `name` | `string` 識別碼。 SandboxEnvironmentSnapshot 的資源名稱。 格式：`projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}/sandboxEnvironmentSnapshots/{sandbox_environment_snapshot}` |
| `display_name` | `string` 必填。SandboxEnvironmentSnapshot 的顯示名稱。 |
| `create_time` | `Timestamp` 僅供輸出。建立此 SandboxEnvironmentSnapshot 的時間戳記。 |
| `update_time` | `Timestamp` 僅供輸出。此 SandboxEnvironment 最近一次更新的時間戳記。 |
| `source_sandbox_environment` | `string` 必填。拍攝此快照的來源 SandboxEnvironment 的資源名稱。 |
| `parent_snapshot` | `string` 僅供輸出。父層 SandboxEnvironmentSnapshot 的資源名稱。若為根快照（從新建立的沙箱拍攝的第一個快照），則為空值。可用於重建快照的完整祖先樹狀結構。 |
| `size_bytes` | `int64` 選填。僅供輸出。快照資料的大小，以位元組為單位。 |
| `owner` | `string` 選填。 此沙盒快照的擁有者資訊。 不同擁有者在快照儲存與身分上會有隔離。 如果未設定，快照將會建立為預設擁有者。 |
| `post_snapshot_action` | `PostSnapshotAction` 選填。僅供輸入。拍攝快照後要對來源 SandboxEnvironment 採取的動作。此欄位僅用於 CreateSandboxEnvironmentSnapshotRequest，不會儲存在資源中。 |
| Union field `expiration`。SandboxEnvironmentSnapshot 的到期時間。 若未設定，SandboxEnvironmentSnapshot 的預設 TTL 為 30 天。建議使用 `expire_time` 指定確切的到期時間。 `expiration` 只能是下列其中之一： ||
| `expire_time` | `Timestamp` 選填。 此 SandboxEnvironmentSnapshot 被視為到期的 UTC 時間戳記。 無論輸入時傳送什麼 `expiration`，輸出時*一律*會提供此欄位。 |
| `ttl` | `Duration` 選填。僅供輸入。沙箱環境快照的 TTL。到期時間的計算方式為：現在時間 + TTL。 |

## PostSnapshotAction

拍攝快照後要對來源 SandboxEnvironment 採取的動作。

| Enums ||
|---|---|
| `POST_SNAPSHOT_ACTION_UNSPECIFIED` | 預設值。此值未使用。 |
| `RUNNING` | 拍攝快照後，沙箱環境將繼續執行。 |
| `PAUSE` | 拍攝快照後，沙箱環境將暫停。 |

## SandboxEnvironmentSpec

SandboxEnvironment 的規格。

| Fields ||
|---|---|
| Union field `sandbox_environment_category`。支援的沙箱執行階段環境類別。 `sandbox_environment_category` 只能是下列其中之一： ||
| `code_execution_environment` | `CodeExecutionEnvironment` 選填。程式碼執行環境。 |
| `shell_environment` | `ShellEnvironment` 選填。用於執行殼層指令與指令碼的殼層環境。 |

## CodeExecutionEnvironment

具有自訂設定的程式碼執行環境。

| Fields ||
|---|---|
| `machine_config` | `MachineConfig` 程式碼執行環境的機器設定。 |
| `code_language` | `Language` 此環境支援的程式設計語言。 |

## Language

程式碼執行環境支援的程式設計語言。

| Enums ||
|---|---|
| `LANGUAGE_UNSPECIFIED` | 預設值。此值未使用。 |
| `LANGUAGE_PYTHON` | 程式設計語言為 Python。 |
| `LANGUAGE_JAVASCRIPT` | 程式設計語言為 JavaScript。 |

## MachineConfig

程式碼執行環境的機器設定。

| Enums ||
|---|---|
| `MACHINE_CONFIG_UNSPECIFIED` | 預設值：milligcu 2000、memory 1.5Gib |
| `MACHINE_CONFIG_VCPU4_RAM4GIB` | 預設值：milligcu 4000、memory 4 Gib |

## ShellEnvironment

此類型沒有欄位。
殼層環境。

## SandboxEnvironmentTemplate

SandboxEnvironmentTemplate 的規格。SandboxEnvironmentTemplate 定義了建立 SandboxEnvironments 的範本。

| Fields ||
|---|---|
| `name` | `string` 識別碼。 SandboxEnvironmentTemplate 的資源名稱。 格式：`projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}/sandboxEnvironmentTemplates/{sandbox_environment_template}` |
| `display_name` | `string` 必填。 SandboxEnvironmentTemplate 的顯示名稱。 |
| `create_time` | `Timestamp` 僅供輸出。 建立此 SandboxEnvironmentTemplate 的時間戳記。 |
| `update_time` | `Timestamp` 僅供輸出。 此 SandboxEnvironmentTemplate 最近一次更新的時間戳記。 |
| `state` | `State` 僅供輸出。 沙箱環境範本的狀態。 |
| `egress_control_config` | `EgressControlConfig` 選填。 此範本的輸出控制設定。 |
| `ingress_control_config` | `PrivateServiceConnectConfig` 選填。 此範本的私有輸入 (PSC-E) 設定。 設定後，沙盒路由器會透過 PSC 服務附件私下公開，讓 VPC-SC 客戶可以從其 VPC 經由私有端點連線，而不是透過公開網際網路。 產生的服務附件會顯示在 `SandboxEnvironment.connection_info.service_attachment` 上。 此處僅適用 `PrivateServiceConnectConfig` 的 PSC-E（service-attachment/ingress）部分：`enable_private_service_connect` 和 `project_allowlist`（允許連線的取用者專案）。 巢狀的 `psc_interface_config`（PSC-I / egress）不用於沙盒輸入；沙盒輸出則是透過 `egress_control_config` 設定。 |
| Union field `sandbox_environment_category`。支援的沙箱環境範本類別。 `sandbox_environment_category` 只能是下列其中之一： ||
| `custom_container_environment` | `CustomContainerEnvironment` 用於自訂容器工作負載的沙盒環境。 |
| `default_container_environment` | `DefaultContainerEnvironment` 預設容器工作負載的沙箱環境。 |

## CustomContainerEnvironment

為 BYOC 提供的自訂沙箱執行階段環境。

| Fields ||
|---|---|
| `custom_container_spec` | `CustomContainerSpec` 自訂容器環境的規格。 |
| `ports[]` | `NetworkPort` 要從容器公開的通訊埠。 |
| `resources` | `ResourceRequirements` 容器的資源請求與上限。 |

## CustomContainerSpec

從自訂容器映像部署的規格。

| Fields ||
|---|---|
| `image_uri` | `string` 必填。 要在每個工作站複本上執行的容器映像的 Artifact Registry Docker 映像 URI（例如 us-central1-docker.pkg.dev/my-project/my-repo/my-image:tag）。 |

## DefaultContainerEnvironment

預設容器工作負載的預設沙箱執行階段環境。

| Fields ||
|---|---|
| `default_container_category` | `DefaultContainerCategory` 必填。 預設容器映像的類別。 |
| `resources` | `ResourceRequirements` 選填。 預設容器的資源請求與上限。 |

## DefaultContainerCategory

預設容器映像的類別。

| Enums ||
|---|---|
| `DEFAULT_CONTAINER_CATEGORY_UNSPECIFIED` | 預設值。此值未使用。 |
| `DEFAULT_CONTAINER_CATEGORY_COMPUTER_USE` | Computer Use 的預設容器映像。 |
| `DEFAULT_CONTAINER_CATEGORY_SHELL_SANDBOX` | Shell Sandbox 的預設容器映像。 |

## EgressControlConfig

沙箱執行個體的輸出控制設定。

| Fields ||
|---|---|
| `internet_access` | `bool` 選填。 是否允許網際網路存取。 |
| `network_attachment` | `string` 選填。 客戶 VPC `NetworkAttachment` 的名稱，用於將 PSC 介面 IP 引入客戶 VPC 以供沙箱輸出使用。 |
| `dns_peering_configs[]` | `DnsPeeringConfig` 選填。 DNS 對接設定，可讓沙箱輸出透過客戶 VPC 解析客戶內部網域。 |

## DnsPeeringConfig

對接客戶私人 DNS 區域的設定，讓沙箱輸出可以透過客戶 VPC 解析客戶內部網域。

| Fields ||
|---|---|
| `domain` | `string` 必填。要建立對等互連的區域的 DNS 名稱後綴，例如 "my-internal-domain.corp."。結尾必須為點。 |
| `target_project` | `string` 必填。 裝載 Cloud DNS 代管區的專案 ID，該代管區包含 `domain`。 Agent Platform Service Agent 需要此專案的 dns.peer 角色。 |
| `target_network` | `string` 必填。 target_project 中的 VPC 網路名稱，`domain` 指定的 DNS 區域在該網路中可見。 |

## NetworkPort

表示容器中的網路通訊埠。

| Fields ||
|---|---|
| `port` | `int32` 選填。 要公開的通訊埠號碼。必須是有效的通訊埠號碼，介於 1 到 65535 之間。 |
| `protocol` | `Protocol` 選填。 連接埠的通訊協定。 通訊埠的通訊協定。若未指定，預設為 TCP。 |

## Protocol

通訊埠的通訊協定。

| Enums ||
|---|---|
| `PROTOCOL_UNSPECIFIED` | 未指定的通訊協定。預設為 TCP。 |
| `TCP` | TCP 通訊協定。 |
| `UDP` | UDP 通訊協定。 |

## ResourceRequirements

用於定義此範本所建立之每個沙箱執行個體之資源請求和限制（對應 Kubernetes）的訊息。

| Fields ||
|---|---|
| `requests` | `map<string, string>` 選填。 要求的運算資源量。鍵為資源名稱（例如 "cpu"、"memory"）。值為數量（例如 "250m"、"512Mi"）。 |
| `limits` | `map<string, string>` 選填。 允許的運算資源量上限。鍵為資源名稱（例如 "cpu"、"memory"）。值為數量（例如 "500m"、"1Gi"）。 |

## State

代表沙箱環境範本的狀態。

| Enums ||
|---|---|
| `UNSPECIFIED` | 預設值。此值未使用。 |
| `PROVISIONING` | 正在為沙箱環境配置執行階段資源。 |
| `ACTIVE` | 沙箱執行階段已就緒，可提供服務。 |
| `DEPROVISIONING` | 沙箱執行階段已停止，正在執行拆除工作。 |
| `DELETED` | 沙箱已因底層執行階段失敗而終止。 |
| `FAILED` | 沙箱佈建失敗。 |

## SavedQuery

SavedQuery 是 dataset 的檢視。它會依問題類型與篩選器，參照一部分的 annotation。

| Fields ||
|---|---|
| `name` | `string` 僅供輸出。SavedQuery 的資源名稱。 |
| `display_name` | `string` 必填。使用者自訂的 SavedQuery 名稱。名稱長度最多可為 128 個字元，可包含任何 UTF-8 字元。 |
| `metadata` | `Value` SavedQuery 的其他資訊。 |
| `create_time` | `Timestamp` 僅供輸出。 此 SavedQuery 的建立時間戳記。 |
| `update_time` | `Timestamp` 僅供輸出。 SavedQuery 最近一次更新的時間戳記。 |
| `annotation_filter` | `string` 僅供輸出。資料集中註解的篩選條件。 |
| `problem_type` | `string` 必填。SavedQuery 的問題類型。允許的值：- IMAGE_CLASSIFICATION_SINGLE_LABEL - IMAGE_CLASSIFICATION_MULTI_LABEL - IMAGE_BOUNDING_POLY - IMAGE_BOUNDING_BOX - TEXT_CLASSIFICATION_SINGLE_LABEL - TEXT_CLASSIFICATION_MULTI_LABEL - TEXT_EXTRACTION - TEXT_SENTIMENT - VIDEO_CLASSIFICATION - VIDEO_OBJECT_TRACKING |
| `annotation_spec_count` | `int32` 僅供輸出。SavedQuery 內容中的 AnnotationSpec 數量。 |
| `etag` | `string` 用於執行一致的讀取-修改-寫入更新。若未設定，會進行盲目「覆寫」更新。 |
| `support_automl_training` | `bool` 僅供輸出。屬於 SavedQuery 的註解是否可用於 AutoML 訓練。 |

## Scalar

可在純量指標圖表上檢視的一個點。

| Fields ||
|---|---|
| `value` | `double` 此步驟／時間戳記的資料點值。 |

## Schedule

Schedule 的執行個體會根據使用者指定的時間規格與 API 請求類型，定期排程執行作業以進行 API 呼叫。

| Fields ||
|---|---|
| `name` | `string` 不可變更。Schedule 的資源名稱。 |
| `display_name` | `string` 必填。使用者提供的 Schedule 名稱。名稱長度最多可為 128 個字元，可包含任何 UTF-8 字元。 |
| `start_time` | `Timestamp` 選填。 在此時間戳記之後，可以排定第一次執行。 如果未指定，預設為 Schedule 建立時間。 |
| `end_time` | `Timestamp` 選填。 在此時間戳記之後，無法排定新的執行。 如果指定，排程會在達到 end_time 或 scheduled_run_count \>= max_run_count 時完成。 如果未指定，新的執行會持續排定，直到此 Schedule 暫停或刪除為止。 已排定的執行將被允許完成。 如果未指定，則不設定。 |
| `max_run_count` | `int64` 選填。排程的執行次數上限。若有指定，當 started_run_count \>= max_run_count 或到達 end_time 時，排程即完成。若未指定，新的執行會持續排程，直到此 Schedule 暫停或刪除為止。已排程的執行仍可執行至完成。若未指定，則不設定。 |
| `started_run_count` | `int64` 僅供輸出。此排程已啟動的執行次數。 |
| `state` | `State` 僅供輸出。此 Schedule 的狀態。 |
| `create_time` | `Timestamp` 僅供輸出。 此 Schedule 的建立時間戳記。 |
| `update_time` | `Timestamp` 僅供輸出。 此 Schedule 的更新時間戳記。 |
| `next_run_time` | `Timestamp` 僅供輸出。 此 Schedule 應排定下一次執行的時間戳記。 如果 next_run_time 是過去的時間，表示執行開始時間落後於排程。 |
| `last_pause_time` | `Timestamp` 僅供輸出。 此 Schedule 上次暫停的時間戳記。 如果從未暫停，則不設定。 |
| `last_resume_time` | `Timestamp` 僅供輸出。 此 Schedule 上次繼續的時間戳記。 如果從未從暫停狀態繼續，則不設定。 |
| `max_concurrent_run_count` | `int64` 必填。此 Schedule 可同時啟動的執行次數上限。此上限適用於啟動排程請求，而非請求所建立的作業／工作執行（如適用）。 |
| `max_concurrent_active_run_count` | `int64` 選填。指定此 Schedule 可同時執行的作用中執行次數上限。此欄位限制可同時處於非最終狀態的執行次數。目前此欄位僅支援 CreatePipelineJobRequest 類型的請求。 |
| `allow_queueing` | `bool` 選填。達到 max_concurrent_runs 上限時，新的排程執行是否可排入佇列。若設為 true，新的執行會排入佇列，而非略過。預設為 false。 |
| `catch_up` | `bool` 僅供輸出。從 PAUSED 狀態恢復排程時，是否補排錯過的執行。若設為 true，系統會排程所有錯過的執行。補排完成後，才會排程新的執行。預設為 false。 |
| `last_scheduled_run_response` | `RunResponse` 僅供輸出。上次排程執行的回應。此回應適用於啟動排程請求，而非請求所建立的作業／工作執行（如適用）。若尚未排程任何執行，則不設定。 |
| Union field `time_specification`。必填。 啟動排程執行作業的時間規格。 `time_specification` 只能是下列其中之一： ||
| `cron` | `string` 用於啟動排程執行的 Cron 排程（<https://en.wikipedia.org/wiki/Cron>）。如要明確設定 cron 排程的時區，請在 cron 排程中加入前置字元："CRON_TZ=${IANA_TIME_ZONE}" 或 "TZ=${IANA_TIME_ZONE}"。${IANA_TIME_ZONE} 只能是 IANA 時區資料庫中的有效字串。舉例來說："CRON_TZ=America/New_York 1 \* \* \* \*" 或 "TZ=America/New_York 1 \* \* \* \*"。 |
| Union field `request`。必填。 用來啟動排程執行作業的 API 請求範本。 請求範本不支援使用者指定的 ID。 `request` 只能是下列其中之一： ||
| `create_pipeline_job_request` | `CreatePipelineJobRequest` `PipelineService.CreatePipelineJob` 的請求。CreatePipelineJobRequest.parent 欄位為必填（格式：projects/{project}/locations/{location}）。 |
| `create_notebook_execution_job_request` | `CreateNotebookExecutionJobRequest` `NotebookService.CreateNotebookExecutionJob` 的請求。 |

## RunResponse

排定執行的狀態。

| Fields ||
|---|---|
| `scheduled_run_time` | `Timestamp` 根據使用者指定的排程所定的排程執行時間。 |
| `run_response` | `string` 排程執行的回應。 |

## State

排程可能處於的狀態。

| Enums ||
|---|---|
| `STATE_UNSPECIFIED` | 未指定。 |
| `ACTIVE` | Schedule 為啟用狀態。執行作業會依使用者指定的時間規格進行排程。 |
| `PAUSED` | 排程已暫停。在排程恢復前不會建立新的執行作業。已開始的執行作業將可完成。 |
| `COMPLETED` | Schedule 已完成。不會再排程新的執行作業。已開始的執行作業將可完成。處於完成狀態的 Schedule 無法暫停或恢復。 |

## Scheduling

與自訂作業排隊及排程相關的所有參數。

| Fields ||
|---|---|
| `timeout` | `Duration` 選填。作業的最長執行時間。預設為 7 天。 |
| `restart_job_on_worker_restart` | `bool` 選填。如果工作站重新啟動，會重新啟動整個 CustomJob。此功能可用於無法因應工作站離開與加入作業的分散式訓練作業。 |
| `strategy` | `Strategy` 選填。決定要使用哪種排程策略。 |
| `disable_retries` | `bool` 選填。指出作業開始執行後，是否應針對內部錯誤重試。如果為 true，會覆寫 `Scheduling.restart_job_on_worker_restart` 為 false。 |
| `max_wait_duration` | `Duration` 選填。如果排程策略設為 \[Strategy.DWS_FLEX_START\]，這是作業等待要求資源佈建的最長持續時間。如果設為 0，作業會無限期等待。預設為 24 小時。 |

## Strategy

選填。 這決定要使用哪種排程策略。目前使用者有兩種選項，例如 STANDARD 會使用一般隨需資源來排程作業，另一種是 SPOT，會利用 Spot 資源搭配一般資源來排程作業。

| Enums ||
|---|---|
| `STRATEGY_UNSPECIFIED` | 策略預設為 STANDARD。 |
| `ON_DEMAND` | 已淘汰。一般隨需佈建策略。> [!WARNING] > 此項目已淘汰！ |
| `LOW_COST` | 已淘汰。可能使用 Spot 資源以降低成本。> [!WARNING] > 此項目已淘汰！ |
| `STANDARD` | 標準佈建策略使用一般隨需資源。 |
| `SPOT` | Spot 佈建策略使用 Spot 資源。 |
| `FLEX_START` | Flex Start 策略使用 DWS 將資源排入佇列。 |

## Schema

定義輸入與輸出資料的結構描述。這是 [OpenAPI 3.0 Schema Object](https://spec.openapis.org/oas/v3.0.3#schema-object) 的子集。

| Fields ||
|---|---|
| `type` | `Type` 選填。結構描述欄位的資料類型。 |
| `format` | `string` 選填。資料的格式。對於 `NUMBER` 類型，格式可以是 `float` 或 `double`。對於 `INTEGER` 類型，格式可以是 `int32` 或 `int64`。對於 `STRING` 類型，格式可以是 `email`、`byte`、`date`、`date-time`、`password`，以及其他可用於進一步細化資料類型的格式。 |
| `title` | `string` 選填。結構描述的標題。 |
| `description` | `string` 選填。說明資料。模型會使用此欄位來瞭解結構描述的用途與使用方式。最佳做法是在此處為結構描述及其屬性提供清楚且具描述性的說明，而不是寫在提示詞中。 |
| `nullable` | `bool` 選填。表示此欄位的值是否可以為 Null。 |
| `default` | `Value` 選填。如果未指定欄位，要使用的預設值。 |
| `items` | `Schema` 選填。如果類型為 `ARRAY`，`items` 會指定陣列中元素的結構描述。 |
| `min_items` | `int64` 選填。如果類型為 `ARRAY`，`min_items` 會指定陣列中項目的最小數量。 |
| `max_items` | `int64` 選填。如果類型為 `ARRAY`，`max_items` 會指定陣列中項目的最大數量。 |
| `enum[]` | `string` 選填。欄位的可能值。這個欄位可用來將值限制為一組固定值。如要將欄位標記為列舉，請將 `format` 設為 `enum`，並在 `enum` 中提供可能值的清單。例如：1. 定義方向：`{type:STRING, format:enum, enum:["EAST", "NORTH", "SOUTH", "WEST"]}` 2. 定義公寓號碼：`{type:INTEGER, format:enum, enum:["101", "201", "301"]}` |
| `properties` | ``map<string, `Schema`>`` 選填。若類型為 `OBJECT`，`properties` 是屬性名稱對應至物件各屬性結構描述定義的對應表。 |
| `property_ordering[]` | `string` 選填。屬性顯示或使用的順序（在順序重要的情況下）。這不是 OpenAPI 規格中的標準欄位，但可用來控制屬性的順序。 |
| `required[]` | `string` 選填。如果類型為 `OBJECT`，`required` 會列出必須提供的屬性名稱。 |
| `min_properties` | `int64` 選填。如果類型為 `OBJECT`，`min_properties` 會指定可提供的屬性最小數量。 |
| `max_properties` | `int64` 選填。如果類型為 `OBJECT`，`max_properties` 會指定可提供的屬性最大數量。 |
| `minimum` | `double` 選填。如果類型為 `INTEGER` 或 `NUMBER`，`minimum` 會指定允許的最小值。 |
| `maximum` | `double` 選填。如果類型為 `INTEGER` 或 `NUMBER`，`maximum` 會指定允許的最大值。 |
| `min_length` | `int64` 選填。如果類型為 `STRING`，`min_length` 會指定字串的最小長度。 |
| `max_length` | `int64` 選填。如果類型為 `STRING`，`max_length` 會指定字串的最大長度。 |
| `pattern` | `string` 選填。如果類型為 `STRING`，`pattern` 會指定字串必須符合的規則運算式。 |
| `example` | `Value` 選填。此結構描述的執行個體範例。 |
| `any_of[]` | `Schema` 選填。執行個體必須對 `any_of` 中列出的任一（一個或多個）子結構描述有效。 |
| `additional_properties` | `Value` 選填。如果 `type` 為 `OBJECT`，會指定如何處理 `properties` 中未定義的屬性。如果是布林值 `false`，則不允許有其他屬性。如果是結構描述，則只要其他屬性符合該結構描述，即允許有其他屬性。 |
| `ref` | `string` 選填。允許參照另一個結構描述定義，以取代此結構描述。該值必須是對 `defs` 中結構描述的有效參照。例如，下列結構描述定義了對名為 "Pet" 的結構描述節點的參照：type: object properties: pet: ref: #/defs/Pet defs: Pet: type: object properties: name: type: string "pet" 屬性的值是對名為 "Pet" 的結構描述節點的參照。詳情請參閱 <https://json-schema.org/understanding-json-schema/structuring> |
| `defs` | ``map<string, `Schema`>`` 選填。`defs` 提供結構描述定義的對應表，可供結構描述其他位置的 `ref` 重複使用。僅允許用於結構描述的根層級。 |

## SearchDataItemsRequest

`DatasetService.SearchDataItems` 的請求訊息。

| Fields ||
|---|---|
| `dataset` | `string` 必填。要從中搜尋 DataItem 的 Dataset 資源名稱。格式：`projects/{project}/locations/{location}/datasets/{dataset}` |
| `saved_query (deprecated)` | `string` > [!WARNING] > 此項目已淘汰！ SavedQuery 的資源名稱（UI 中的註解集）。 格式：`projects/{project}/locations/{location}/datasets/{dataset}/savedQueries/{saved_query}` 所有搜尋都會在此 SavedQuery 的脈絡下進行。 |
| `data_labeling_job` | `string` DataLabelingJob 的資源名稱。 格式：`projects/{project}/locations/{location}/dataLabelingJobs/{data_labeling_job}` 如果已設定此欄位，所有搜尋都會在此 DataLabelingJob 的脈絡下進行。 |
| `data_item_filter` | `string` 用來篩選將傳回之 DataItem 的運算式。- `data_item_id` - 用於 = 或 !=。- `labeled` - 用於 = 或 !=。- `has_annotation(ANNOTATION_SPEC_ID)` - 僅在 DataItem 於 SavedQuery 或 DataLabelingJob 的脈絡下，至少有一個註解的 annotation_spec_id = `ANNOTATION_SPEC_ID` 時為 true。 例如：- `data_item=1` - `has_annotation(5)` |
| `annotations_filter (deprecated)` | `string` > [!WARNING] > 此項目已淘汰！ 用來篩選每個 DataItem 將傳回之 Annotation 的運算式。\* `annotation_spec_id` - 用於 = 或 !=。 |
| `annotation_filters[]` | `string` 指定每個 DataItem 將傳回哪些 Annotation 的運算式。 符合任一條件的 Annotation 都會傳回。\* `annotation_spec_id` - 用於 = 或 !=。 必須指定 `saved_query_id=` - 註解應屬於的已儲存查詢 ID。 |
| `field_mask` | `FieldMask` 用於指定要讀取 `DataItemView` 哪些欄位的遮罩。 |
| `annotations_limit` | `int32` 若設定此值，每個 DataItemView 最多只會傳回這麼多個 Annotation。最大值為 1000。若未設定，則會使用最大值。 |
| `page_size` | `int32` 要求的頁面大小。伺服器傳回的結果可能會少於要求的數量。預設與最大頁面大小為 100。 |
| `order_by (deprecated)` | `string` > [!WARNING] > 此項目已淘汰！ 一份以逗號分隔的欄位清單，用於指定排序方式，依遞增順序排序。在欄位名稱後加上「desc」表示遞減排序。 |
| `page_token` | `string` 用於識別伺服器要傳回之結果頁面的 token 通常透過上一次 `DatasetService.SearchDataItems` 呼叫的 `SearchDataItemsResponse.next_page_token` 取得。 |
| Union field `order`。`order` 只能是下列其中之一： ||
| `order_by_data_item` | `string` 以逗號分隔的資料項目欄位清單，用於排序，並以升冪排序。 在欄位名稱後使用 "desc" 表示遞減排序。 |
| `order_by_annotation` | `OrderByAnnotation` 可根據註解屬性為結果排序的運算式。 |

## OrderByAnnotation

可根據註解屬性為結果排序的運算式。

| Fields ||
|---|---|
| `saved_query` | `string` 必填。Annotation 的已儲存查詢。只有屬於此已儲存查詢的 Annotation 才會納入排序考量。 |
| `order_by` | `string` 以逗號分隔的註解欄位清單，用於排序，並以升冪排序。 在欄位名稱後使用 "desc" 表示遞減排序。 也必須指定 saved_query。 |

## SearchDataItemsResponse

`DatasetService.SearchDataItems` 的回應訊息。

| Fields ||
|---|---|
| `data_item_views[]` | `DataItemView` 讀取到的 DataItemView。 |
| `next_page_token` | `string` 用於擷取下一頁結果的 token。 傳遞至 `SearchDataItemsRequest.page_token` 以取得該頁。 |

## SearchEntryPoint

用於顯示 Google Search 結果的進入點。

當模型回應的接地來源為 Google Search 時，會填入 `SearchEntryPoint`。其中提供的資訊可用於在應用程式中顯示搜尋結果。

| Fields ||
|---|---|
| `rendered_content` | `string` 選填。 可內嵌於網頁或應用程式 webview 的 HTML 片段。此片段會顯示搜尋結果，包含標題、URL 以及搜尋結果的簡短描述。 |
| `sdk_blob` | `bytes` 選填。 Base64 編碼的 JSON 物件，包含搜尋查詢清單及其對應的搜尋 URL。這些資訊可用於建立自訂搜尋 UI。 |

## SearchFeaturesRequest

`FeaturestoreService.SearchFeatures` 的請求訊息。

| Fields ||
|---|---|
| `location` | `string` 必填。要搜尋特徵的位置資源名稱。格式：`projects/{project}/locations/{location}` |
| `query` | `string` 查詢字串，其為欄位限制查詢及／或欄位限制篩選器的合取。 欄位限制查詢與篩選器可以使用 `AND` 合併，以形成合取。 欄位查詢的形式為 FIELD:QUERY。 這會隱含檢查 QUERY 是否以子字串形式存在於特徵的 FIELD 中。 QUERY 與 FIELD 會轉換為單詞序列（即 tokens）以進行比較。 這會透過下列方式完成： - 移除開頭／結尾空白，並將搜尋值切分為 token。 不是英數字 `[a-zA-Z0-9]`、底線 `_` 或星號 `*` 的字元，會視為 token 的分隔符號。`*` 會視為可符合 token 內字元的萬用字元。 - 忽略大小寫。 - 在 QUERY 的第一個 token 前加上星號，並在最後一個 token 後加上星號。 QUERY 必須是單一 token 或片語。 片語是以雙引號（"）括住的一或多個單詞。 使用片語時，單詞的順序很重要。 片語中的單詞必須依序且連續相符。 欄位限制查詢支援的 FIELD 如下： - `feature_id` - `description` - `entity_type_id` 範例： - `feature_id: foo` --\> 符合 ID 包含子字串 `foo` 的特徵（例如 `foo`、`foofeature`、`barfoo`）。 - `feature_id: foo*feature` --\> 符合 ID 包含子字串 `foo*feature` 的特徵（例如 `foobarfeature`）。 - `feature_id: foo AND description: bar` --\> 符合 ID 包含子字串 `foo` 且 description 包含子字串 `bar` 的特徵。 除了欄位查詢外，也支援下列完全符合篩選器。 完全符合篩選器不支援萬用字元。 不同於欄位限制查詢，完全符合篩選器區分大小寫。 - `feature_id`：支援 = 比較。 - `description`：支援 = 比較。 多 token 篩選器應以引號括住。 - `entity_type_id`：支援 = 比較。 - `value_type`：支援 = 與 != 比較。 - `labels`：支援鍵值相等以及鍵存在。 - `featurestore_id`：支援 = 比較。 範例： - `description = "foo bar"` --\> description 完全等於 `foo bar` 的任何特徵 - `value_type = DOUBLE` --\> 類型為 DOUBLE 的特徵。 - `labels.active = yes AND labels.env = prod` --\> 同時具有 (active: yes) 與 (env: prod) 標籤的特徵。 - `labels.env: *` --\> 任何具有以 `env` 為鍵之標籤的特徵。 |
| `page_size` | `int32` 要傳回的特徵數量上限。服務傳回的數量可能少於此值。若未指定，最多傳回 100 個特徵。最大值為 100；任何大於 100 的值都會被強制設為 100。 |
| `page_token` | `string` 從先前的 `FeaturestoreService.SearchFeatures` 呼叫接收到的頁面 token。 請提供此值以擷取後續頁面。 進行分頁時，提供給 `FeaturestoreService.SearchFeatures` 的所有其他參數（`page_size` 除外）必須與提供頁面 token 的呼叫相符。 |

## SearchFeaturesResponse

`FeaturestoreService.SearchFeatures` 的回應訊息。

| Fields ||
|---|---|
| `features[]` | `Feature` 符合請求的特徵。 傳回的欄位： - `name` - `description` - `labels` - `create_time` - `update_time` |
| `next_page_token` | `string` 可作為 `SearchFeaturesRequest.page_token` 傳送以擷取下一頁的 token。 若省略此欄位，則沒有後續頁面。 |

## SearchMigratableResourcesRequest

`MigrationService.SearchMigratableResources` 的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。要從中搜尋可移轉資源的 Location。這是資源可移轉前往的 Agent Platform Location，而非資源的原始 Location。格式：`projects/{project}/locations/{location}` |
| `page_size` | `int32` 標準頁面大小。預設值與最大值為 100。 |
| `page_token` | `string` 標準頁面 token。 |
| `filter` | `string` 用於搜尋的篩選器。 您可以使用下列類型的篩選器： - 資源類型篩選器。 下列字串會篩選特定類型的 `MigratableResource`： - `ml_engine_model_version:*` - `automl_model:*` - `automl_dataset:*` - `data_labeling_dataset:*` - 「已移轉或未移轉」篩選器。 下列字串會篩選已移轉或尚未移轉的資源： - `last_migrate_time:*` 會篩選已移轉的資源。 - `NOT last_migrate_time:*` 會篩選尚未移轉的資源。 |

## SearchMigratableResourcesResponse

`MigrationService.SearchMigratableResources` 的回應訊息。

| Fields ||
|---|---|
| `migratable_resources[]` | `MigratableResource` 所有可移轉至請求中指定 Location 的可移轉資源。 |
| `next_page_token` | `string` 標準的下一頁 token。 即使有後續頁面，migratable_resources 在 SearchMigratableResourcesRequest 中也可能不會填滿 page_size。 |

## SearchModelDeploymentMonitoringStatsAnomaliesRequest

`JobService.SearchModelDeploymentMonitoringStatsAnomalies` 的請求訊息。

| Fields ||
|---|---|
| `model_deployment_monitoring_job` | `string` 必填。 ModelDeploymentMonitoring 作業資源名稱。 格式：`projects/{project}/locations/{location}/modelDeploymentMonitoringJobs/{model_deployment_monitoring_job}` |
| `deployed_model_id` | `string` 必填。 \[ModelDeploymentMonitoringObjectiveConfig.deployed_model_id\] 的 DeployedModel ID。 |
| `feature_display_name` | `string` 特徵顯示名稱。 若有指定，僅傳回屬於此特徵的統計資料。 格式：`ModelMonitoringStatsAnomalies.FeatureHistoricStatsAnomalies.feature_display_name`，範例："user_destination"。 |
| `objectives[]` | `StatsAnomaliesObjective` 必填。要擷取的統計資料目標。 |
| `page_size` | `int32` 標準清單頁面大小。 |
| `page_token` | `string` 從先前的 `JobService.SearchModelDeploymentMonitoringStatsAnomalies` 呼叫接收到的頁面 token。 |
| `start_time` | `Timestamp` 產生中統計資料的最早時間戳記。若未設定，表示擷取統計資料至最早可能的統計資料。 |
| `end_time` | `Timestamp` 產生中統計資料的最晚時間戳記。若未設定，表示擷取統計資料至最晚可能的統計資料。 |

## StatsAnomaliesObjective

針對特定目標要求的統計資料。

| Fields ||
|---|---|
| `type` | `ModelDeploymentMonitoringObjectiveType` |
| `top_feature_count` | `int32` 若有設定，會擷取 `SearchModelDeploymentMonitoringStatsAnomaliesRequest.start_time` 與 `SearchModelDeploymentMonitoringStatsAnomaliesRequest.end_time` 之間的所有歸因分數，且在此情況下頁面 token 不會生效。 僅用於擷取在最新監控執行中歸因分數最高的頂尖特徵的歸因分數。 |

## SearchModelDeploymentMonitoringStatsAnomaliesResponse

`JobService.SearchModelDeploymentMonitoringStatsAnomalies` 的回應訊息。

| Fields ||
|---|---|
| `monitoring_stats[]` | `ModelMonitoringStatsAnomalies` 針對所要求的目標擷取的統計資料。 回應中最多有 1000 個 `ModelMonitoringStatsAnomalies.FeatureHistoricStatsAnomalies.prediction_stats`。 |
| `next_page_token` | `string` 可由下一次 `JobService.SearchModelDeploymentMonitoringStatsAnomalies` 呼叫使用的頁面 token。 |

## SearchNearestEntitiesRequest

`FeatureOnlineStoreService.SearchNearestEntities` 的請求訊息。

| Fields ||
|---|---|
| `feature_view` | `string` 必填。FeatureView 資源格式 `projects/{project}/locations/{location}/featureOnlineStores/{featureOnlineStore}/featureViews/{featureView}` |
| `query` | `NearestNeighborQuery` 必填。查詢。 |
| `return_full_entity` | `bool` 選填。若設為 true，會傳回最接近鄰居的完整實體（包含所有向量值與中繼資料）；否則只會傳回最接近鄰居的實體 ID。請注意，傳回完整實體會大幅增加查詢的延遲與成本。 |

## SearchNearestEntitiesResponse

`FeatureOnlineStoreService.SearchNearestEntities` 的回應訊息

| Fields ||
|---|---|
| `nearest_neighbors` | `NearestNeighbors` 查詢實體的最接近鄰居。 |

## SecretEnvVar

代表值為 Cloud Secret Manager 中密鑰的環境變數。

| Fields ||
|---|---|
| `name` | `string` 必填。 機密環境變數的名稱。 |
| `secret_ref` | `SecretRef` 必填。 儲存在 Cloud Secret Manager 中的密鑰參照，將為此環境變數提供值。 |

## SecretRef

儲存在 Cloud Secret Manager 中的密鑰參照，將為此環境變數提供值。

| Fields ||
|---|---|
| `secret` | `string` 必填。 Cloud Secret Manager 中密鑰的名稱。格式：{secret_name}。 |
| `version` | `string` Cloud Secret Manager 密鑰版本。可為 'latest'（最新版本）、代表特定版本的整數，或版本別名。 |

## Segment

內容的一個區段。

| Fields ||
|---|---|
| `part_index` | `int32` 僅供輸出。 此區段所屬 `Part` 物件的索引。可用於將此區段與內容的特定部分建立關聯。 |
| `start_index` | `int32` 僅供輸出。 區段在 `Part` 中的起始索引，以位元組為單位。此為區段的起點（含），表示此索引處的位元組即為區段的第一個位元組。 |
| `end_index` | `int32` 僅供輸出。 區段在 `Part` 中的結束索引，以位元組為單位。此為區段的終點（不含），表示區段包含的內容截至、但不包括此索引處的位元組。 |
| `text` | `string` 僅供輸出。 該區段的文字。 |

## SemanticGovernancePolicy

代表套用至特定 Agent 的治理政策，Agent 內的特定 Tool 則為選用。

| Fields ||
|---|---|
| `name` | `string` 識別碼。SemanticGovernancePolicy 的資源名稱。 |
| `create_time` | `Timestamp` 僅供輸出。 此 SemanticGovernancePolicy 建立時的時間戳記。 |
| `update_time` | `Timestamp` 僅供輸出。 此 SemanticGovernancePolicy 上次更新時的時間戳記。 |
| `etag` | `string` 選填。用於執行一致的讀取-修改-寫入交易。若有提供 etag，僅在 etag 與目前值相符時，請求才會成功。否則會傳回 ABORTED 錯誤。 |
| `display_name` | `string` 選填。SemanticGovernancePolicy 的使用者自訂名稱。 |
| `description` | `string` 選填。SemanticGovernancePolicy 的說明。 |
| `natural_language_constraint` | `string` 必填。SemanticGovernancePolicy 的自然語言限制條件。 |
| `agent` | `string` 必填。受此政策影響的 Agent 在 Agent Registry 中的名稱。格式：`projects/{project}/locations/{location}/agents/{agent}` |
| `mcp_tools[]` | `McpTool` 選填。受此政策影響的 McpTools。 |
| `agent_identity` | `string` 僅供輸出。 代表代理程式的主體，供 Policy Decision Point（PDP）用於治理檢查。 如需詳細資訊，請參閱 <https://docs.cloud.google.com/agent-builder/agent-engine/agent-identity> 格式：`principal://TRUST_DOMAIN/NAMESPACE/AGENT_NAME` 範例：`principal://agents.global.org-ORGANIZATION_ID.system.id.goog/resources/aiplatform/projects/PROJECT_NUMBER/locations/LOCATION/reasoningEngines/AGENT_ENGINE_ID` |
| `agent_response_customization` | `AgentResponseCustomization` 選填。用於自訂評估此政策時向終端使用者顯示的 Agent 回應設定，例如政策拒絕請求時顯示的訊息。 |

## McpTool

代表套用至 Agent 所使用之 MCP 工具的治理政策。

| Fields ||
|---|---|
| `mcp_server` | `string` 必填。 此政策所影響之 Agent Registry 中 McpServer 的資源名稱。 格式：`projects/{project}/locations/{location}/mcpServers/{mcp_server}` |
| `tools[]` | `string` 必填。受此政策影響的 Agent 所使用的工具資源名稱。目前必須恰好指定一個工具。 |

## SemanticGovernancePolicyEngine

在專案和位置下定義單一 SemanticGovernancePolicyEngine 資源。

| Fields ||
|---|---|
| `name` | `string` 識別碼。SemanticGovernancePolicyEngine 的資源名稱。格式：projects/{project}/locations/{location}/semanticGovernancePolicyEngine |
| `create_time` | `Timestamp` 僅供輸出。 此 SemanticGovernancePolicyEngine 建立時的時間戳記。 |
| `update_time` | `Timestamp` 僅供輸出。 此 SemanticGovernancePolicyEngine 上次更新時的時間戳記。 |
| `psc_service_attachment` | `string` 僅供輸出。 由 SGP 提供之 PSC 附件資源的 URI。 格式：projects/{project}/regions/{region}/serviceAttachments/{service_attachment} |
| `ip_address` | `string` 僅供輸出。PSC 端點的私人 IPv4 位址。 |
| `psc_forwarding_rule` | `string` 僅供輸出。 在客戶專案中建立之 PSC 端點資源的 URI。 格式：projects/{project}/regions/{region}/forwardingRules/{forwarding_rule} |
| `state` | `State` 僅供輸出。SemanticGovernancePolicyEngine 的狀態。 |
| `gateway_configs` | ``map<string, `GatewayConfig`>`` 選填。閘道的設定。鍵是每個閘道的使用者自訂名稱。最多允許 5 個閘道設定。 |

## State

SemanticGovernancePolicyEngine 的狀態。

生命週期為：INACTIVE -\> PROVISIONING -\> {ACTIVE, FAILED}，以及 ACTIVE -\> DEPROVISIONING -\> INACTIVE。FAILED 的引擎可以重新佈建或解除佈建。

| Enums ||
|---|---|
| `STATE_UNSPECIFIED` | 預設值。此值未使用。 |
| `PROVISIONING` | 佈建作業正在進行中。成功時引擎會轉換為 ACTIVE，失敗時則為 FAILED。 |
| `ACTIVE` | 引擎及其所有閘道設定皆已佈建，可開始提供流量。 |
| `DEPROVISIONING` | 解除佈建作業正在進行中。成功時引擎會轉換為 INACTIVE，失敗時則為 FAILED。 |
| `INACTIVE` | 引擎沒有已佈建的基礎架構：從未佈建，或已成功解除佈建。 |
| `FAILED` | 最近一次佈建或解除佈建作業失敗。引擎可能有需要明確解除佈建的部分基礎架構；可以重新佈建或解除佈建引擎以復原。 |

## ServiceAccountSpec

使用自訂服務帳戶執行工作負載的設定。

| Fields ||
|---|---|
| `enable_custom_service_account` | `bool` 必填。 若為 true，則會強制以自訂的使用者管理服務帳戶在資源上執行任何工作負載（例如 Vertex Jobs）。 否則，會使用 [Agent Platform Custom Code Service Agent](https://cloud.google.com/vertex-ai/docs/general/access-control#service-agents)。 |
| `service_account` | `string` 選填。 當符合下列所有條件時為必填 \* `enable_custom_service_account` 為 true； \* 建立時已透過 `ResourceRuntimeSpec` 指定任何執行環境，例如 Ray 使用者必須對此服務帳戶具備 `iam.serviceAccounts.actAs` 權限，然後指定的執行環境容器將以該服務帳戶身分執行。 如果您想要在建立後使用自訂服務帳戶將作業提交至此 PersistentResource，但只想在作業內指定 `service_account`，請勿設定此欄位。 |

## ServingProfile

為無資源的 GenAI 服務設定服務行為。

| Fields ||
|---|---|
| `name` | `string` 識別碼。ServingProfile 的資源名稱。 |
| `display_name` | `string` 必填。ServingProfile 的顯示名稱。名稱長度最多 128 個字元，可由任何 UTF-8 字元組成。 |
| `description` | `string` 選填。ServingProfile 的說明。 |
| `scope` | `ServingProfileScope` 必填。此 ServingProfile 適用的特定 API。 |
| `create_time` | `Timestamp` 僅供輸出。 建立 ServingProfile 時的時間戳記。 |
| `update_time` | `Timestamp` 僅供輸出。 ServingProfile 上次更新時的時間戳記。 |
| Union field `profile_spec`。ServingProfile 的設定檔規格。 `profile_spec` 只能是下列其中之一： ||
| `cmek_config` | `CmekConfig` ServingProfile 的 CMEK 設定。 |

## CmekConfig

客戶自管加密金鑰 (CMEK) 的設定。

| Fields ||
|---|---|
| `encryption_spec` | `EncryptionSpec` 必填。Serving Profile 的客戶自管加密金鑰規格。 |

## ServingProfileScope

此 ServingProfile 適用的特定 API。

| Enums ||
|---|---|
| `SERVING_PROFILE_SCOPE_UNSPECIFIED` | 預設值。此值未使用。使用者建立 ServingProfile 時，必須選擇一個範圍。 |
| `GEMINI_LIVE` | Gemini Live 的範圍。 |
| `INTERACTIONS_API` | Interactions API 的範圍。 |
| `RESPONSE_API` | Response API 的範圍。 |

## Session

工作階段包含使用者與 Vertex 代理之間的一組動作。

| Fields ||
|---|---|
| `name` | `string` 識別碼。 工作階段的資源名稱。 格式：'projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}/sessions/{session}'。 |
| `create_time` | `Timestamp` 僅供輸出。 建立工作階段時的時間戳記。 |
| `update_time` | `Timestamp` 僅供輸出。 工作階段更新時的時間戳記。 |
| `display_name` | `string` 選填。 工作階段的顯示名稱。 |
| `labels` | `map<string, string>` 含有使用者定義的中繼資料、用來整理您的工作階段的標籤。 標籤鍵與值不得超過 64 個字元（Unicode 碼點），且只能包含小寫字母、數字、底線與連字號。 允許使用國際字元。 如需更多資訊與標籤範例，請參閱 <https://goo.gl/xmQnxf>。 |
| `session_state` | `Struct` 選填。 工作階段專屬的記憶體，用於儲存重要的對話要點。 |
| `user_id` | `string` 必填。 不可變更。 使用者提供的字串 ID |
| Union field `expiration`。工作階段的到期時間。 `expiration` 只能是下列其中之一： ||
| `expire_time` | `Timestamp` 選填。 此工作階段被視為過期時的時間戳記。 無論輸入傳送了什麼，輸出時*一律*會提供此項。 最小值為建立時間起算 24 小時。 |
| `ttl` | `Duration` 選填。 僅供輸入。 此工作階段的 TTL。最小值為 24 小時。 |

## SessionEvent

事件代表來自使用者或代理的訊息。

| Fields ||
|---|---|
| `name` | `string` 識別碼。 事件的資源名稱。 格式：`projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}/sessions/{session}/events/{event}`。 |
| `author` | `string` 必填。傳送事件的代理名稱，或使用者。 |
| `content` | `Content` 選填。作者提供的事件內容。 |
| `invocation_id` | `string` 必填。事件的叫用 ID，多個事件可以有相同的叫用 ID。 |
| `actions` | `EventActions` 選填。代理執行的動作。 |
| `timestamp` | `Timestamp` 必填。 事件在用戶端建立時的時間戳記。 |
| `error_code` | `string` 選填。 若回應為錯誤，則為錯誤碼。 錯誤碼會因模型而異。 |
| `error_message` | `string` 選填。回應為錯誤時的錯誤訊息。 |
| `event_metadata` | `EventMetadata` 選填。 與此事件相關的中繼資料。 |
| `raw_event` | `Struct` 選填。proto struct 格式的弱型別原始事件資料。 |

## SessionResumptionConfig

工作階段恢復機制的設定。

包含於 `BidiGenerateContentSetup.session_resumption` 中。 若包含，伺服器將傳送 SessionResumptionUpdate 訊息。

| Fields ||
|---|---|
| `transparent` | `bool` 選填。 若有設定，會請求伺服器傳送更新，其中包含已納入工作階段狀態之用戶端最後傳送訊息的 message_index。 |
| `handle` | `string` 先前工作階段的工作階段續接控制代碼（要還原的工作階段）。 若不存在，將會啟動新的工作階段。 |

## SessionResumptionUpdate

工作階段恢復狀態的更新。

僅在已設定 `BidiGenerateContentSetup.session_resumption` 時傳送。

| Fields ||
|---|---|
| `new_handle` | `string` 代表可續接狀態的新控制代碼。 若 `resumable`=false 則為空。 |
| `resumable` | `bool` 若工作階段可在此時續接，則為 true。 在某些時間點可能無法續接工作階段。 在該情況下，我們會傳送更新，其中 new_handle 為空且 resumable=false。 此類情況的範例可能是模型正在執行函式呼叫，或僅正在生成。 在該狀態下續接工作階段（使用先前的工作階段 token）會導致部分資料遺失。 |
| `last_consumed_client_message_index` | `int64` 用戶端所傳送且已納入此 SessionResumptionToken 所代表狀態之最後一則訊息的索引。 僅在設定 `SessionResumptionConfig.transparent` 時傳送。 此索引的存在可讓使用者透明地重新連線，並避免遺失部分即時音訊輸入／視訊的問題。 若用戶端希望暫時中斷連線（例如因為收到 GoAway），可透過緩衝自上次 `SessionResmumptionTokenUpdate` 以來所傳送的訊息，在不遺失狀態的情況下中斷連線。 此欄位可讓他們限制緩衝（避免將所有請求保留在 RAM 中）。 它不會用於之後某個時間的「續接以還原狀態」-- 在那些情況下，可能不需要部分音訊與視訊影格。 |

## SharePointSources

要傳遞給 ImportRagFiles 的 SharePointSources。

| Fields ||
|---|---|
| `share_point_sources[]` | `SharePointSource` SharePoint 來源。 |

## SharePointSource

個別的 SharePointSource。

| Fields ||
|---|---|
| `client_id` | `string` 在 Microsoft Azure Portal 註冊的應用程式的應用程式 ID。應用程式還必須設定 MS Graph 權限 "Files.ReadAll"、"Sites.ReadAll" 與 BrowserSiteLists.Read.All。 |
| `client_secret` | `ApiKeyConfig` 在 Azure 中註冊之應用程式的應用程式密鑰。 |
| `tenant_id` | `string` Azure Active Directory 執行個體的唯一識別碼。 |
| `sharepoint_site_name` | `string` 要下載內容的 SharePoint 網站名稱。可以是網站名稱或網站 ID。 |
| `file_id` | `string` 僅供輸出。 SharePoint 檔案 ID。 僅供輸出。 |
| Union field `folder_source`。SharePoint 資料夾來源。 若未提供，則使用「root」。 `folder_source` 只能是下列其中之一： ||
| `sharepoint_folder_path` | `string` 要下載的 SharePoint 資料夾路徑。 |
| `sharepoint_folder_id` | `string` 要下載的 SharePoint 資料夾 ID。 |
| Union field `drive_source`。SharePoint 磁碟機來源。 `drive_source` 只能是下列其中之一： ||
| `drive_name` | `string` 要下載的磁碟機名稱。 |
| `drive_id` | `string` 要下載的磁碟機 ID。 |

## ShieldedVmConfig

一組 Shielded Instance 選項。請參閱[使用受支援 Shielded VM 功能的映像檔](https://cloud.google.com/compute/docs/instances/modifying-shielded-vm)。

| Fields ||
|---|---|
| `enable_secure_boot` | `bool` 定義執行個體是否已啟用 [Secure Boot](https://cloud.google.com/compute/shielded-vm/docs/shielded-vm#secure-boot)。Secure Boot 會驗證所有開機元件的數位簽章，並在簽章驗證失敗時停止開機程序，有助於確保系統僅執行正版軟體。 |

## SlackSource

ImportRagFilesRequest 的 Slack 來源。

| Fields ||
|---|---|
| `channels[]` | `SlackChannels` 必填。 Slack 頻道。 |

## SlackChannels

SlackChannels 包含 Slack 頻道與對應的存取 token。

| Fields ||
|---|---|
| `channels[]` | `SlackChannel` 必填。 Slack 頻道 ID。 |
| `api_key_config` | `ApiKeyConfig` 必填。 儲存 Slack 頻道存取 token 的 SecretManager 密鑰版本資源名稱（例如 projects/{project}/secrets/{secret}/versions/{version}），該 token 可存取 Slack 頻道 ID。請參閱：<https://api.slack.com/tutorials/tracks/getting-a-token>。 |

## SlackChannel

SlackChannel 包含 Slack 頻道 ID 與要匯入的時間範圍。

| Fields ||
|---|---|
| `channel_id` | `string` 必填。Slack 頻道 ID。 |
| `start_time` | `Timestamp` 選填。 要匯入之訊息的起始時間戳記。 |
| `end_time` | `Timestamp` 選填。 要匯入之訊息的結束時間戳記。 |

## SmoothGradConfig

用於梯度 SmoothGrad 近似的設定。

啟用後，會對輸入附近雜訊樣本的梯度取平均，以近似梯度。加入雜訊有助於改善計算出的梯度。如需更多詳細資訊，請參閱這篇論文：<https://arxiv.org/pdf/1706.03825.pdf>

| Fields ||
|---|---|
| `noisy_sample_count` | `int32` 要用於近似的梯度樣本數量。此數字越大，梯度越準確，但執行階段複雜度也會以此倍數增加。其值的有效範圍為 \[1, 50\]。預設值為 3。 |
| Union field `GradientNoiseSigma`。表示高斯核心的標準差，此核心會在計算梯度之前，用於對內插輸入加入雜訊。 `GradientNoiseSigma` 只能是下列其中之一： ||
| `noise_sigma` | `float` 這是單一浮點值，會用於為所有特徵加入雜訊。當所有特徵都已正規化為具有相同分佈時，請使用此欄位：縮放至範圍 \[0, 1\]、\[-1, 1\] 或 z-score（特徵正規化為 0 平均值和 1 變異數）。如要進一步瞭解，請參閱[正規化](https://developers.google.com/machine-learning/data-prep/transform/normalization)。為了獲得最佳結果，建議值約為輸入特徵標準差的 10% - 20%。請參閱 SmoothGrad 論文第 3.2 節：<https://arxiv.org/pdf/1706.03825.pdf>。預設值為 0.1。如果每個特徵的分佈不同，請改為為每個特徵設定 `feature_noise_sigma`。 |
| `feature_noise_sigma` | `FeatureNoiseSigma` 這與 `noise_sigma` 類似，但提供更大的彈性。可以為每個特徵提供不同的雜訊 sigma，這在各特徵分佈不同時很有用。未設定的特徵不會加入雜訊。如果未設定此欄位，`noise_sigma` 會套用至所有特徵。 |

## SnapshotSandboxEnvironmentOperationMetadata

與 \[SandboxEnvironmentService.SnapshotSandboxEnvironment\] 作業相關聯的中繼資料。

| Fields ||
|---|---|
| `generic_metadata` | `GenericOperationMetadata` 作業中繼資料的共通部分。 |

## SnapshotSandboxEnvironmentRequest

`SandboxEnvironmentService.SnapshotSandboxEnvironment` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。 要建立快照的沙箱環境資源名稱。 格式：`projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}/sandboxEnvironments/{sandbox_environment}`。 |
| `sandbox_environment_snapshot` | `SandboxEnvironmentSnapshot` 必填。 要建立的 SandboxEnvironmentSnapshot。 |

## SpeakerVoiceConfig

多講者設定中單一講者的設定。

| Fields ||
|---|---|
| `speaker` | `string` 必填。說話者的名稱。應與提示詞中使用的說話者名稱相同。 |
| `voice_config` | `VoiceConfig` 必填。此說話者語音的設定。 |

## SpecialistPool

SpecialistPool 代表客戶自有的人力，負責處理其資料標註工作。其中包含一組專家管理員與工作人員。管理員負責管理此專家集區中的工作人員，以及與此專家集區相關的客戶資料標註工作。客戶會建立專家集區，並在 Cloud 上啟動資料標註工作，管理員與工作人員則使用 CrowdCompute 主控台處理這些工作。

| Fields ||
|---|---|
| `name` | `string` 必填。SpecialistPool 的資源名稱。 |
| `display_name` | `string` 必填。使用者自訂的 SpecialistPool 名稱。名稱長度最多為 128 個字元，可由任意 UTF-8 字元組成。此欄位在專案層級應為唯一。 |
| `specialist_managers_count` | `int32` 僅供輸出。此 SpecialistPool 中的管理員人數。 |
| `specialist_manager_emails[]` | `string` 此 SpecialistPool 中管理員的電子郵件地址。 |
| `pending_data_labeling_jobs[]` | `string` 僅供輸出。待處理資料標註工作的資源名稱。 |
| `specialist_worker_emails[]` | `string` 此 SpecialistPool 中工作人員的電子郵件地址。 |

## SpeculativeDecodingSpec

推測解碼的設定。

| Fields ||
|---|---|
| `speculative_token_count` | `int32` 每個步驟要產生的推測 token 數量。 |
| Union field `speculation`。要使用的推測方法類型。 `speculation` 只能是下列其中之一： ||
| `draft_model_speculation` | `DraftModelSpeculation` 草稿模型推測。 |
| `ngram_speculation` | `NgramSpeculation` N-Gram 推測。 |

## DraftModelSpeculation

草稿模型推測會使用較小的模型來產生候選 token，以進行推測解碼。

| Fields ||
|---|---|
| `draft_model` | `string` 必填。草稿模型的資源名稱。 |

## NgramSpeculation

N-Gram 推測會嘗試在先前的提示詞序列中尋找相符的 token，並將其做為產生新 token 的推測。

| Fields ||
|---|---|
| `ngram_size` | `int32` 用作 ngram 的最後 N 個輸入 token 數量，用於搜尋／比對先前的提示詞序列。這等於 N-Gram 中的 N。如果未指定，預設值為 3。 |

## SpeechConfig

語音產生的設定。

| Fields ||
|---|---|
| `voice_config` | `VoiceConfig` 要使用的語音設定。 |
| `language_code` | `string` 選填。語音合成的語言代碼 (ISO 639-1)。 |
| `multi_speaker_voice_config` | `MultiSpeakerVoiceConfig` 多位說話者文字轉語音請求的設定。此欄位與 `voice_config` 互斥。 |

## StartNotebookRuntimeOperationMetadata

`NotebookService.StartNotebookRuntime` 的中繼資料資訊。

| Fields ||
|---|---|
| `generic_metadata` | `GenericOperationMetadata` 作業的一般資訊。 |
| `progress_message` | `string` 人類可讀的訊息，顯示 NotebookRuntime 的中間進度詳細資訊。 |

## StartNotebookRuntimeRequest

`NotebookService.StartNotebookRuntime` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。要啟動的 NotebookRuntime 資源名稱。若 spanner 中沒有這樣的 NotebookRuntime，請直接擲出 NotFound 例外，而不要檢查名稱是否為有效的 NotebookRuntime 資源名稱格式。 |

## StartNotebookRuntimeResponse

此類型沒有欄位。
`NotebookService.StartNotebookRuntime` 的回應訊息。

## StopNotebookRuntimeOperationMetadata

`NotebookService.StopNotebookRuntime` 的中繼資料資訊。

| Fields ||
|---|---|
| `generic_metadata` | `GenericOperationMetadata` 作業的一般資訊。 |

## StopNotebookRuntimeRequest

`NotebookService.StopNotebookRuntime` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。欲停止的 NotebookRuntime 資源名稱。不檢查名稱是否符合有效的 NotebookRuntime 資源名稱格式；若 Spanner 中沒有此 NotebookRuntime，直接擲出 NotFound 例外。 |

## StopNotebookRuntimeResponse

此類型沒有欄位。
`NotebookService.StopNotebookRuntime` 的回應訊息。

## StopTrialRequest

`VizierService.StopTrial` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。Trial 的名稱。格式： `projects/{project}/locations/{location}/studies/{study}/trials/{trial}` |

## StratifiedSplit

將輸入資料指派至訓練、驗證與測試集，使類別資料欄（如 `key` 欄位所指定）中各值的分佈在每個切分中都能反映。比例值決定各切分的相對大小。

例如，若指定資料欄有三個值，其中 50% 的資料列值為「A」、25% 為「B」、25% 為「C」，且切分比例指定為 80/10/10，則訓練集將佔訓練資料的 80%，其中約 50% 的訓練集資料列在指定資料欄的值為「A」、約 25% 為「B」、約 25% 為「C」。

僅使用出現次數最多的前 500 個值；不在前 500 個值之內的值會隨機指派至某個切分。若特定值出現的資料列少於三列，這些資料列會隨機指派。

僅支援表格型 Dataset。

| Fields ||
|---|---|
| `training_fraction` | `double` 要用於訓練 Model 的輸入資料比例。 |
| `validation_fraction` | `double` 要用於驗證 Model 的輸入資料比例。 |
| `test_fraction` | `double` 要用於評估 Model 的輸入資料比例。 |
| `key` | `string` 必填。此鍵是 Dataset 其中一個資料欄的名稱。提供的鍵必須是類別資料欄。 |

## StreamDirectPredictRequest

`PredictionService.StreamDirectPredict` 的請求訊息。

第一則訊息必須包含 `endpoint` 欄位，且可選擇包含 \[input\]\[\]。 後續訊息必須包含 \[input\]\[\]。

| Fields ||
|---|---|
| `endpoint` | `string` 必填。請求提供預測服務的 Endpoint 名稱。格式：`projects/{project}/locations/{location}/endpoints/{endpoint}` |
| `inputs[]` | `Tensor` 選填。 預測輸入。 |
| `parameters` | `Tensor` 選填。 控管預測的參數。 |

## StreamDirectPredictResponse

`PredictionService.StreamDirectPredict` 的回應訊息。

| Fields ||
|---|---|
| `outputs[]` | `Tensor` 預測輸出。 |
| `parameters` | `Tensor` 控管預測的參數。 |

## StreamDirectRawPredictRequest

`PredictionService.StreamDirectRawPredict` 的請求訊息。

第一則訊息必須包含 `endpoint` 與 `method_name` 欄位，且可選擇包含 `input`。 後續訊息必須包含 `input`。後續訊息中的 `method_name` 不會有任何作用。

| Fields ||
|---|---|
| `endpoint` | `string` 必填。請求提供預測服務的 Endpoint 名稱。格式：`projects/{project}/locations/{location}/endpoints/{endpoint}` |
| `method_name` | `string` 選填。 呼叫以執行預測的 API 方法的完整名稱。 格式：`/namespace.Service/Method/` 範例：`/tensorflow.serving.PredictionService/Predict` |
| `input` | `bytes` 選填。 預測輸入。 |

## StreamDirectRawPredictResponse

`PredictionService.StreamDirectRawPredict` 的回應訊息。

| Fields ||
|---|---|
| `output` | `bytes` 預測輸出。 |

## StreamQueryReasoningEngineRequest

`ReasoningEngineExecutionService.StreamQueryReasoningEngine` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。 要使用的 ReasoningEngine 資源名稱。 格式：`projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}` |
| `input` | `Struct` 選填。使用者以 JSON 物件格式提供的輸入內容。範例包括文字查詢、函式呼叫參數、媒體位元組等。 |
| `class_method` | `string` 選填。要用於串流查詢的類別方法。此為選填；若未指定，預設為 "stream_query"。 |

## StreamRawPredictRequest

`PredictionService.StreamRawPredict` 的請求訊息。

| Fields ||
|---|---|
| `endpoint` | `string` 必填。要用來提供預測服務的 Endpoint 名稱。格式：`projects/{project}/locations/{location}/endpoints/{endpoint}` 或 `projects/{project}/locations/{location}/publishers/{publisher}/models/{model}` |
| `http_body` | `HttpBody` 預測輸入。支援 HTTP 標頭與任意資料承載。 |

## StreamingPredictRequest

`PredictionService.StreamingPredict` 的請求訊息。

第一則訊息必須包含 `endpoint` 欄位，且可選擇包含 \[input\]\[\]。 後續訊息必須包含 \[input\]\[\]。

| Fields ||
|---|---|
| `endpoint` | `string` 必填。請求提供預測服務的 Endpoint 名稱。格式：`projects/{project}/locations/{location}/endpoints/{endpoint}` |
| `inputs[]` | `Tensor` 預測輸入。 |
| `parameters` | `Tensor` 控管預測的參數。 |

## StreamingPredictResponse

`PredictionService.StreamingPredict` 的回應訊息。

| Fields ||
|---|---|
| `outputs[]` | `Tensor` 預測輸出。 |
| `parameters` | `Tensor` 控管預測的參數。 |

## StreamingRawPredictRequest

`PredictionService.StreamingRawPredict` 的請求訊息。

第一則訊息必須包含 `endpoint` 與 `method_name` 欄位，且可選擇包含 `input`。 後續訊息必須包含 `input`。後續訊息中的 `method_name` 不會有任何作用。

| Fields ||
|---|---|
| `endpoint` | `string` 必填。請求提供預測服務的 Endpoint 名稱。格式：`projects/{project}/locations/{location}/endpoints/{endpoint}` |
| `method_name` | `string` 呼叫以執行預測的 API 方法的完整名稱。 格式：`/namespace.Service/Method/` 範例：`/tensorflow.serving.PredictionService/Predict` |
| `input` | `bytes` 預測輸入。 |

## StreamingRawPredictResponse

`PredictionService.StreamingRawPredict` 的回應訊息。

| Fields ||
|---|---|
| `output` | `bytes` 預測輸出。 |

## StreamingReadFeatureValuesRequest

`FeaturestoreOnlineServingService.StreamingReadFeatureValues` 的請求訊息。

| Fields ||
|---|---|
| `entity_type` | `string` 必填。 實體類型的資源名稱。 值格式：`projects/{project}/locations/{location}/featurestores/{featurestore}/entityTypes/{entityType}`。 例如，對於預測使用者在網站上點擊的機器學習模型，EntityType ID 可以是 `user`。 |
| `entity_ids[]` | `string` 必填。 要讀取其特徵值的實體 ID。 ID 數量上限為 100。 例如，對於預測使用者在網站上點擊的機器學習模型，實體 ID 可以是 `user_123`。 |
| `feature_selector` | `FeatureSelector` 必填。 選擇目標 EntityType 之特徵的選擇器。 特徵 ID 將會去除重複。 |

## StringArray

字串值的清單。

| Fields ||
|---|---|
| `values[]` | `string` 字串值的清單。 |

## StructFieldValue

Struct（或 object）類型特徵值的一個欄位。

| Fields ||
|---|---|
| `name` | `string` struct 特徵中的欄位名稱。 |
| `value` | `FeatureValue` 此欄位的值。 |

## StructValue

Struct（或 object）類型的特徵值。

| Fields ||
|---|---|
| `values[]` | `StructFieldValue` 欄位值的清單。 |

## Study

代表 Study 的訊息。

| Fields ||
|---|---|
| `name` | `string` 僅供輸出。Study 的名稱。Study 的全域唯一識別碼。格式： `projects/{project}/locations/{location}/studies/{study}` |
| `display_name` | `string` 必填。描述 Study，預設值為空字串。 |
| `study_spec` | `StudySpec` 必填。Study 的設定。 |
| `state` | `State` 僅供輸出。Study 的詳細狀態。 |
| `create_time` | `Timestamp` 僅供輸出。 建立研究時的時間。 |
| `inactive_reason` | `string` 僅供輸出。說明 Study 為何處於非使用中狀態的人類可讀原因。若 Study 為 ACTIVE 或 COMPLETED，此欄位應為空。 |

## State

描述 Study 的狀態。

| Enums ||
|---|---|
| `STATE_UNSPECIFIED` | 研究狀態未指定。 |
| `ACTIVE` | 研究處於使用中狀態。 |
| `INACTIVE` | 研究因內部錯誤而停止。 |
| `COMPLETED` | 當服務耗盡參數搜尋空間或達到 max_trial_count 時，研究即完成。 |

## StudySpec

代表 Study 的規格。

| Fields ||
|---|---|
| `metrics[]` | `MetricSpec` 必填。 Study 的指標規格。 |
| `parameters[]` | `ParameterSpec` 必填。 要微調的參數集合。 |
| `algorithm` | `Algorithm` 為 Study 指定的搜尋演算法。 |
| `observation_noise` | `ObservationNoise` Study 的觀測雜訊等級。 目前僅 Agent Platform Vizier 服務支援。HyperparameterTuningJob 或 TrainingPipeline 不支援。 |
| `measurement_selection_type` | `MeasurementSelectionType` 描述將使用哪種量測選取類型 |
| Union field `automated_stopping_spec`。`automated_stopping_spec` 只能是下列其中之一： ||
| `decay_curve_stopping_spec` | `DecayCurveAutomatedStoppingSpec` 使用衰減曲線規則的自動早期停止規格。 |
| `median_automated_stopping_spec` | `MedianAutomatedStoppingSpec` 使用中位數規則的自動提早停止規格。 |
| `convex_automated_stopping_spec` | `ConvexAutomatedStoppingSpec` 使用凸形停止規則的自動提早停止規格。 |
| `study_stopping_config` | `StudyStoppingConfig` 研究自動停止的條件。 透過設定至少一個條件來啟用自動停止。 |

## Algorithm

Study 可用的搜尋演算法。

| Enums ||
|---|---|
| `ALGORITHM_UNSPECIFIED` | Agent Platform 用於[超參數微調](https://cloud.google.com/vertex-ai/docs/training/hyperparameter-tuning-overview)與 [Agent Platform Vizier](https://cloud.google.com/vertex-ai/docs/vizier) 的預設演算法。 |
| `GRID_SEARCH` | 在可行空間內進行簡單的網格搜尋。如要使用網格搜尋，所有參數都必須是 `INTEGER`、`CATEGORICAL` 或 `DISCRETE`。 |
| `RANDOM_SEARCH` | 在可行空間內進行簡單的隨機搜尋。 |

## ConvexAutomatedStoppingSpec

ConvexAutomatedStoppingSpec 的設定。 當已完成的試驗足夠（由 min_measurement_count 設定）時，對於具有足夠量測結果和步驟的待處理試驗，該策略會先根據未完成目標值曲線的斜率，計算 max_num_steps 時目標值的過度估計。 若曲線完全平坦，則無法進行預測。 若過度估計比已完成試驗的最佳目標值更差，此待處理試驗將會提前停止，但會以 max_num_steps 和自迴歸模型預測的目標值，對該待處理試驗新增最後一筆量測結果。

| Fields ||
|---|---|
| `max_step_count` | `int64` 用於預測提早停止之 Trial 最終目標值的步數。一般而言，會設為與訓練／微調中定義的步數相同。若未定義，則會從已完成的 Trial 學習。當 use_steps 為 false 時，此欄位會設為最大經過秒數。 |
| `min_step_count` | `int64` Trial 完成所需的最少步驟數。 若 Trial 沒有 step_count \> min_step_count 的量測結果，就不會納入提前停止的考量。 可以將它設為 0，且 Trial 可以在任何階段提前停止。 預設情況下，min_step_count 會設為 max_step_count 的十分之一。 當 use_elapsed_duration 為 true 時，此欄位會設為最小經過秒數。 |
| `min_measurement_count` | `int64` Trial 中的最少量測結果數量。 如果完成的 Trial 少於 min_measurement_count+1，或待處理的 Trial 的量測結果少於 min_measurement_count，則不會觸發提前停止檢查。 若未定義，預設值為 5。 |
| `learning_rate_parameter_name` | `string` 用於調校作業中代表學習率的超參數名稱。 若學習率未包含在調校的參數中，請留空。 learning_rate 用於估算進行中 Trial 的目標值。 |
| `use_elapsed_duration` | `bool` 此布林值決定規則是根據 elapsed_secs 還是 steps 來套用。 若 use_elapsed_duration==false，提前停止決策會根據對應目標步驟的預測目標值來做出。 若 use_elapsed_duration==true，則會使用 elapsed_secs 而非 steps。 此外，在此情況下，參數 max_num_steps 和 min_num_steps 會被多載，以包含 max_elapsed_seconds 和 min_elapsed_seconds。 |
| `update_all_stopped_trials` | `bool` ConvexAutomatedStoppingSpec 預設只會使用新訓練的自迴歸模型來更新需要提前停止的 Trial。 當此旗標設為 True 時，從一開始所有已停止的 Trial，其 `final_measurement` 都可能被更新。 此外，請注意，在此情況下自迴歸模型的訓練邏輯不同。 啟用此選項已顯示出更好的結果，未來這可能會是預設選項。 |

## DecayCurveAutomatedStoppingSpec

衰減曲線自動停止規則會建立高斯過程迴歸器，根據已完成的 Trial 與目前 Trial 的中繼量測，預測 Trial 的最終目標值。如果超過目前為止找到的最佳值的機率非常低，就會對目前的 Trial 要求提早停止。

| Fields ||
|---|---|
| `use_elapsed_duration` | `bool` 若 `Measurement.elapsed_duration` 用作每個 Trials Decay Curve 的 x 軸，則為 True。 否則，將使用 `Measurement.step_count` 作為 x 軸。 |

## MeasurementSelectionType

這表示當服務自動從先前回報的中繼量測結果中選取最終量測結果時，應使用哪一個量測結果。請根據以下兩項考量來選擇：A) 您是否預期量測結果會單調改善？如果是，請選擇 LAST_MEASUREMENT。另一方面，如果您的系統可能「過度訓練」，且您預期效能會先改善一段時間、然後開始下降，請選擇 BEST_MEASUREMENT。B) 您的量測結果是否明顯帶有雜訊，且／或無法重現？如果是，BEST_MEASUREMENT 往往會過於樂觀，選擇 LAST_MEASUREMENT 可能較好。如果 (A) 與 (B) 兩者皆適用或皆不適用，選擇哪一種選取類型並不重要。

| Enums ||
|---|---|
| `MEASUREMENT_SELECTION_TYPE_UNSPECIFIED` | 將視為 LAST_MEASUREMENT。 |
| `LAST_MEASUREMENT` | 使用最後回報的量測結果。 |
| `BEST_MEASUREMENT` | 使用回報的最佳量測結果。 |

## MedianAutomatedStoppingSpec

若某待處理 Trial 的最佳 objective_value 嚴格低於截至該 Trial 最後一筆量測結果為止所回報之所有已完成 Trial 的中位數「效能」，中位數自動停止規則就會停止該待處理 Trial。 目前，「效能」是指 Trial 在每次量測結果中所回報之目標值的執行平均值。

| Fields ||
|---|---|
| `use_elapsed_duration` | `bool` 若中位數自動停止規則套用於 `Measurement.elapsed_duration`，則為 True。 意思是，會使用目前 Trial 最新量測結果的 elapsed_duration 欄位，來計算每個已完成 Trial 的中位數目標值。 |

## MetricSpec

代表要最佳化的指標。

| Fields ||
|---|---|
| `metric_id` | `string` 必填。 指標的 ID。 不得包含空白字元，且在所有 MetricSpecs 中必須唯一。 |
| `goal` | `GoalType` 必填。 指標的最佳化目標。 |
| `safety_config` | `SafetyMetricConfig` 用於安全搜尋。在此情況下，該指標會是安全性指標。您必須為目標指標另外提供一個指標。 |

## GoalType

可用的最佳化目標類型。

| Enums ||
|---|---|
| `GOAL_TYPE_UNSPECIFIED` | 目標類型將預設為 maximize。 |
| `MAXIMIZE` | 將目標指標最大化。 |
| `MINIMIZE` | 將目標指標最小化。 |

## SafetyMetricConfig

用於在安全最佳化中指定閾值等級與風險容忍度。

| Fields ||
|---|---|
| `safety_threshold` | `double` 安全性閾值（安全與不安全之間的邊界值）。請注意，若未設定 SafetyMetricConfig，將使用預設值 0。 |
| `desired_min_safe_trials_fraction` | `double` 在 Study 期間任何時刻，演算法應以最佳努力鎖定的安全 Trial 期望最小占比（占 Trial 總數）。此值應介於 0.0 與 1.0 之間；0.0 表示沒有最小值，演算法不鎖定任何特定占比繼續進行。1.0 表示演算法嘗試只建議安全的 Trial。 |

## ObservationNoise

描述重複觀測的雜訊程度。

「Noisy」表示使用相同 Trial 參數的重複觀測可能會產生不同的指標評估結果。

| Enums ||
|---|---|
| `OBSERVATION_NOISE_UNSPECIFIED` | Agent Platform 選擇的預設雜訊程度。 |
| `LOW` | Agent Platform 假設目標函式（幾乎）完全可重現，絕不會重複使用相同的 Trial 參數。 |
| `HIGH` | Agent Platform 會估計指標評估中的雜訊量，可能會重複使用相同的 Trial 參數不只一次。 |

## ParameterSpec

代表要最佳化的一個參數。

| Fields ||
|---|---|
| `parameter_id` | `string` 必填。 參數的 ID。 不得包含空白字元，且在所有 ParameterSpecs 中必須唯一。 |
| `scale_type` | `ScaleType` 參數應如何縮放。`CATEGORICAL` 參數請留空。 |
| `conditional_parameter_specs[]` | `ConditionalParameterSpec` 如果參數的值符合條件節點的 parent_value_condition，條件參數節點即為啟用狀態。 若 conditional_parameter_specs 中的兩個項目具有相同名稱，則它們的 parent_value_condition 必須互斥。 |
| Union field `parameter_value_spec`。`parameter_value_spec` 只能是下列其中之一： ||
| `double_value_spec` | `DoubleValueSpec` 'DOUBLE' 參數的值規格。 |
| `integer_value_spec` | `IntegerValueSpec` 「INTEGER」參數的值規格。 |
| `categorical_value_spec` | `CategoricalValueSpec` 「CATEGORICAL」參數的值規格。 |
| `discrete_value_spec` | `DiscreteValueSpec` 「DISCRETE」參數的值規格。 |

## CategoricalValueSpec

`CATEGORICAL` 類型參數的值規格。

| Fields ||
|---|---|
| `values[]` | `string` 必填。 可能類別的清單。 |
| `default_value` | `string` `CATEGORICAL` 參數的預設值，假設其為相對良好的起點。 未設定值表示未提供起始點。 目前僅由 Agent Platform Vizier 服務支援。 HyperparameterTuningJob 或 TrainingPipeline 不支援。 |

## ConditionalParameterSpec

代表帶有父參數條件的參數規格。

| Fields ||
|---|---|
| `parameter_spec` | `ParameterSpec` 必填。 條件參數的規格。 |
| Union field `parent_value_condition`。一組來自父項 ParameterSpec 可行空間的參數值。 `parent_value_condition` 只能是下列其中之一： ||
| `parent_discrete_values` | `DiscreteValueCondition` 用於比對 `DISCRETE` 類型父參數值的規格。 |
| `parent_int_values` | `IntValueCondition` 用於比對父參數（`INTEGER` 類型）值的規格。 |
| `parent_categorical_values` | `CategoricalValueCondition` 用於比對父參數（`CATEGORICAL` 類型）值的規格。 |

## CategoricalValueCondition

代表用於比對父參數類別值的規格。

| Fields ||
|---|---|
| `values[]` | `string` 必填。 比對 'CATEGORICAL' 類型父參數的值。 所有值都必須存在於父參數的 `categorical_value_spec` 中。 |

## DiscreteValueCondition

代表用於比對父參數離散值的規格。

| Fields ||
|---|---|
| `values[]` | `double` 必填。 比對 'DISCRETE' 類型父參數的值。 所有值都必須存在於父參數的 `discrete_value_spec` 中。 值比對的 Epsilon 為 1e-10。 |

## IntValueCondition

代表用於比對父參數整數值的規格。

| Fields ||
|---|---|
| `values[]` | `int64` 必填。 比對 'INTEGER' 類型父參數的值。 所有值都必須落在父參數的 `integer_value_spec` 中。 |

## DiscreteValueSpec

`DISCRETE` 類型參數的值規格。

| Fields ||
|---|---|
| `values[]` | `double` 必填。 可能值的清單。清單應按遞增順序排列，且彼此至少相差 1e-10。例如，此參數的可能設定可以是 1.5、2.5 與 4.0。此清單不得包含超過 1,000 個值。 |
| `default_value` | `double` `DISCRETE` 參數的預設值，假設其為相對良好的起點。 未設定值表示未提供起始點。 它會自動捨入至最接近的可行離散點。 目前僅由 Agent Platform Vizier 服務支援。 HyperparameterTuningJob 或 TrainingPipeline 不支援。 |

## DoubleValueSpec

`DOUBLE` 類型參數的值規格。

| Fields ||
|---|---|
| `min_value` | `double` 必填。 參數的內含最小值。 |
| `max_value` | `double` 必填。 參數的內含最大值。 |
| `default_value` | `double` `DOUBLE` 參數的預設值，假設其為相對良好的起點。 未設定值表示未提供起始點。 目前僅由 Agent Platform Vizier 服務支援。 HyperparameterTuningJob 或 TrainingPipeline 不支援。 |

## IntegerValueSpec

`INTEGER` 類型參數的值規格。

| Fields ||
|---|---|
| `min_value` | `int64` 必填。 參數的內含最小值。 |
| `max_value` | `int64` 必填。 參數的內含最大值。 |
| `default_value` | `int64` `INTEGER` 參數的預設值，假設其為相對良好的起點。 未設定值表示未提供起始點。 目前僅由 Agent Platform Vizier 服務支援。 HyperparameterTuningJob 或 TrainingPipeline 不支援。 |

## ScaleType

應套用至此參數的縮放類型。

| Enums ||
|---|---|
| `SCALE_TYPE_UNSPECIFIED` | 預設不會套用任何縮放。 |
| `UNIT_LINEAR_SCALE` | 將可行空間線性縮放至 (0, 1)。 |
| `UNIT_LOG_SCALE` | 將可行空間以對數方式縮放至 (0, 1)。整個可行空間必須嚴格為正值。 |
| `UNIT_REVERSE_LOG_SCALE` | 將可行空間以「反向」對數方式縮放至 (0, 1)。結果是，接近可行空間頂端的值會比接近底部的值分散得更開。整個可行空間必須嚴格為正值。 |

## StudyStoppingConfig

Study 自動停止的設定（停止條件）。條件包括 Trial 預算、時間預算與收斂偵測。

| Fields ||
|---|---|
| `should_stop_asap` | `BoolValue` 若為 true，Study 在通常會進入 STOPPING 狀態時，改為進入 STOPPING_ASAP 狀態。 重點是：若您想在 Study 停止條件滿足時立即中斷進行中的 Trial 評估，請設為 true。 （請參閱 Study.State 文件以取得權威來源）。 |
| `minimum_runtime_constraint` | `StudyTimeConstraint` 此 proto 中的每個「停止規則」都會指定一個「if」條件。 Vizier 產生新建議之前，會先從此清單由上到下檢查每個指定的停止規則。 請注意，前幾條規則（例如 minimum_runtime_constraint、min_num_trials）在滿足之前，會阻止評估其他停止規則。 例如，設定 `min_num_trials=5` 和 `always_stop_after= 1 hour` 表示 Study 僅會在擁有 5 個 COMPLETED Trial 之後停止，即使自建立以來已超過一小時。 它會遵循第一個適用規則（其「if」條件已滿足）來做出停止決策。 若指定的規則皆不適用，則 Vizier 會決定 Study 不應停止。 若 Vizier 決定 Study 應停止，Study 會進入 STOPPING 狀態（或若 should_stop_asap = true，則進入 STOPPING_ASAP）。 重要：自動 Study 狀態轉換會完全如上所述發生；也就是說，刪除 Trial 或更新 StudyConfig 絕不會自動將 Study 狀態移回 ACTIVE。 如果您想要 *繼續* 已停止的 Study，1) 視需要變更停止條件，2) 啟用 Study，然後 3) 要求建議。 若指定的時間或持續時間尚未過去，請不要停止 Study。 |
| `maximum_runtime_constraint` | `StudyTimeConstraint` 如果指定的時間或持續時間已過，請停止 Study。 |
| `min_num_trials` | `Int32Value` 如果已完成的 Trial 少於此數量，請勿停止 Study。 |
| `max_num_trials` | `Int32Value` 如果 Trial 多於此數量，請停止 Study。 |
| `max_num_trials_no_progress` | `Int32Value` 如果目標值連續這麼多個 Trial 都未改善，請停止 Study。 警告：僅對單目標 Study 有效。 |
| `max_duration_no_progress` | `Duration` 如果目標值在這麼長的時間內都未改善，請停止 Study。 警告：僅對單目標 Study 有效。 |

## StudyTimeConstraint

Study 的時間型限制

| Fields ||
|---|---|
| Union field `constraint`。`constraint` 只能是下列其中之一： ||
| `max_duration` | `Duration` 計算自建立此 Study 以來所經過的實際時間。 |
| `end_time` | `Timestamp` 將實際時間與此時間比較。必須使用 UTC 時區。 |

## SuggestTrialsMetadata

執行 Trial 建議的作業的詳細資料。

| Fields ||
|---|---|
| `generic_metadata` | `GenericOperationMetadata` 建議 Trial 的作業中繼資料。 |
| `client_id` | `string` 請求建議的用戶端識別碼。 如果多個 SuggestTrialsRequests 具有相同的 `client_id`，若該 Trial 處於待處理狀態，服務會傳回相同的建議 Trial；若上次建議的 Trial 已完成，則會提供新的 Trial。 |

## SuggestTrialsRequest

`VizierService.SuggestTrials` 的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。Study 所屬的專案與位置。格式：`projects/{project}/locations/{location}/studies/{study}` |
| `suggestion_count` | `int32` 必填。請求的建議數量。必須為正數。 |
| `client_id` | `string` 必填。 請求建議的用戶端識別碼。 如果多個 SuggestTrialsRequests 具有相同的 `client_id`，若該 Trial 處於待處理狀態，服務會傳回相同的建議 Trial；若上次建議的 Trial 已完成，則會提供新的 Trial。 |
| `contexts[]` | `TrialContext` 選填。 這可讓您為 Trial 指定「context」；context 是搜尋空間的一個切片（子空間）。 context 的典型用途：1) 您使用 Vizier 調校伺服器以獲得最佳效能，但有明顯的每週週期。 context 會指定星期幾。 這可讓星期二從星期三一般化，而不假設所有事物都完全相同。2) 想像您正在為人們最佳化某種醫療處置。 當他們走進門時，您知道關於他們的某些事實（例如性別、體重、身高、血壓）。 將該資訊放入 context，Vizier 就會讓其建議適應該病人。3) 您想要有效率地進行公平的 A/B 測試。 將「A」和「B」條件指定為 context，Vizier 就會在「A」和「B」條件之間一般化。 若它們相似，這將讓 Vizier 比「A」和「B」是分開的 Study 時更快收斂到最佳值。 注意：您也可以將 context 輸入為 REQUESTED Trial，例如透過 CreateTrial() RPC；這是非同步選項，您不需要在 context 與建議之間建立緊密關聯。 注意：您在 context 中設定的所有 Parameter 都必須在 Study 中定義。 注意：您必須提供 0 個或 $suggestion_count 個 context。 若您未提供任何 context，Vizier 會從 StudySpec 中指定的完整搜尋空間提出建議；若您提供完整的一組 context，每個建議都會符合對應的 context。 注意：未設定任何特徵的 Context 會符合任何內容，並允許從完整搜尋空間提出建議。 注意：Context 必須落在 StudySpec 中指定的搜尋空間內。 若未落在其中，就會發生錯誤。 注意：在產生新建議之前，Context 會優先比對 ACTIVE Trial，再比對 REQUESTED Trial。 注意：產生建議會涉及 Context 與（選擇性的）REQUESTED Trial 之間的比對；若該比對未被完整指定，建議會在合併的子空間中被 geneated。 |

## SuggestTrialsResponse

`VizierService.SuggestTrials` 的回應訊息。

| Fields ||
|---|---|
| `trials[]` | `Trial` Trial 的清單。 |
| `study_state` | `State` Study 的狀態。 |
| `start_time` | `Timestamp` 作業開始的時間。 |
| `end_time` | `Timestamp` 作業處理完成的時間。 |

## SummarizationHelpfulnessInput

summarization helpfulness 指標的輸入。

| Fields ||
|---|---|
| `metric_spec` | `SummarizationHelpfulnessSpec` 必填。 summarization helpfulness score 指標的規格。 |
| `instance` | `SummarizationHelpfulnessInstance` 必填。 Summarization helpfulness 執行個體。 |

## SummarizationHelpfulnessInstance

summarization helpfulness 執行個體的規格。

| Fields ||
|---|---|
| `prediction` | `string` 必填。 受評模型的輸出。 |
| `reference` | `string` 選填。 用來與預測結果比較的標準答案。 |
| `context` | `string` 必填。 要摘要的文字。 |
| `instruction` | `string` 選填。 供 LLM 使用的摘要提示詞。 |

## SummarizationHelpfulnessResult

summarization helpfulness 結果的規格。

| Fields ||
|---|---|
| `explanation` | `string` 僅供輸出。summarization helpfulness 分數的說明。 |
| `score` | `float` 僅供輸出。Summarization Helpfulness 分數。 |
| `confidence` | `float` 僅供輸出。summarization helpfulness 分數的信賴度。 |

## SummarizationHelpfulnessSpec

summarization helpfulness score 指標的規格。

| Fields ||
|---|---|
| `use_reference` | `bool` 選填。 是否使用 instance.reference 來計算 summarization helpfulness。 |
| `version` | `int32` 選填。 要用於評估的版本。 |

## SummarizationQualityInput

summarization quality 指標的輸入。

| Fields ||
|---|---|
| `metric_spec` | `SummarizationQualitySpec` 必填。 summarization quality score 指標的規格。 |
| `instance` | `SummarizationQualityInstance` 必填。 Summarization quality 執行個體。 |

## SummarizationQualityInstance

summarization quality 執行個體的規格。

| Fields ||
|---|---|
| `prediction` | `string` 必填。 受評模型的輸出。 |
| `reference` | `string` 選填。 用來與預測結果比較的標準答案。 |
| `context` | `string` 必填。 要摘要的文字。 |
| `instruction` | `string` 必填。 供 LLM 使用的摘要提示詞。 |

## SummarizationQualityResult

summarization quality 結果的規格。

| Fields ||
|---|---|
| `explanation` | `string` 僅供輸出。summarization quality 分數的說明。 |
| `score` | `float` 僅供輸出。Summarization Quality 分數。 |
| `confidence` | `float` 僅供輸出。summarization quality 分數的信賴度。 |

## SummarizationQualitySpec

summarization quality score 指標的規格。

| Fields ||
|---|---|
| `use_reference` | `bool` 選填。 是否使用 instance.reference 來計算 summarization quality。 |
| `version` | `int32` 選填。 要用於評估的版本。 |

## SummarizationVerbosityInput

summarization verbosity 指標的輸入。

| Fields ||
|---|---|
| `metric_spec` | `SummarizationVerbositySpec` 必填。 summarization verbosity score 指標的規格。 |
| `instance` | `SummarizationVerbosityInstance` 必填。 Summarization verbosity 執行個體。 |

## SummarizationVerbosityInstance

summarization verbosity 執行個體的規格。

| Fields ||
|---|---|
| `prediction` | `string` 必填。 受評模型的輸出。 |
| `reference` | `string` 選填。 用來與預測結果比較的標準答案。 |
| `context` | `string` 必填。 要摘要的文字。 |
| `instruction` | `string` 選填。 供 LLM 使用的摘要提示詞。 |

## SummarizationVerbosityResult

summarization verbosity 結果的規格。

| Fields ||
|---|---|
| `explanation` | `string` 僅供輸出。summarization verbosity 分數的說明。 |
| `score` | `float` 僅供輸出。Summarization Verbosity 分數。 |
| `confidence` | `float` 僅供輸出。summarization verbosity 分數的信賴度。 |

## SummarizationVerbositySpec

summarization verbosity score 指標的規格。

| Fields ||
|---|---|
| `use_reference` | `bool` 選填。 是否使用 instance.reference 來計算 summarization verbosity。 |
| `version` | `int32` 選填。 要用於評估的版本。 |

## SupervisedHyperParameters

SFT 的超參數。

| Fields ||
|---|---|
| `epoch_count` | `int64` 選填。訓練期間模型對整個訓練資料集進行的完整遍數。 |
| `learning_rate_multiplier` | `double` 選填。用於調整預設學習率的乘數。與 `learning_rate` 互斥。此功能僅適用於 1P 模型。 |
| `adapter_size` | `AdapterSize` 選填。用於微調的配接器大小。 |

## AdapterSize

支援的微調配接器大小。

| Enums ||
|---|---|
| `ADAPTER_SIZE_UNSPECIFIED` | 未指定配接器大小。 |
| `ADAPTER_SIZE_ONE` | 配接器大小 1。 |
| `ADAPTER_SIZE_TWO` | 配接器大小 2。 |
| `ADAPTER_SIZE_FOUR` | 配接器大小 4。 |
| `ADAPTER_SIZE_EIGHT` | 配接器大小 8。 |
| `ADAPTER_SIZE_SIXTEEN` | 配接器大小 16。 |
| `ADAPTER_SIZE_THIRTY_TWO` | 配接器大小 32。 |

## SupervisedTuningDataStats

Supervised Tuning 的微調資料統計資料。

| Fields ||
|---|---|
| `tuning_dataset_example_count` | `int64` 僅供輸出。 微調資料集中的範例數。 |
| `total_tuning_character_count` | `int64` 僅供輸出。微調資料集中的微調字元數量。 |
| `total_billable_character_count (deprecated)` | `int64` > [!WARNING] > 此項目已淘汰！ 僅供輸出。 微調資料集中可計費字元數。 |
| `total_billable_token_count` | `int64` 僅供輸出。微調資料集中計費 token 的數量。 |
| `tuning_step_count` | `int64` 僅供輸出。此 Tuning Job 的微調步驟數量。 |
| `user_input_token_distribution` | `SupervisedTuningDatasetDistribution` 僅供輸出。使用者輸入 token 的資料集分佈。 |
| `user_output_token_distribution` | `SupervisedTuningDatasetDistribution` 僅供輸出。使用者輸出 token 的資料集分佈。 |
| `user_message_per_example_distribution` | `SupervisedTuningDatasetDistribution` 僅供輸出。每個範例訊息數量的資料集分佈。 |
| `user_dataset_examples[]` | `Content` 僅供輸出。訓練資料集 URI 中的使用者訊息範例。 |
| `total_truncated_example_count` | `int64` 僅供輸出。資料集中已被捨棄的範例數量。範例可能因下列原因而被捨棄：token 過多、包含無效圖片、包含過多圖片等。 |
| `truncated_example_indices[]` | `int64` 僅供輸出。已被捨棄範例的索引（從 1 開始）部分取樣。 |
| `dropped_example_reasons[]` | `string` 僅供輸出。針對 `truncated_example_indices` 中的每個索引，使用者可見的範例捨棄原因。 |

## SupervisedTuningDatasetDistribution

Supervised Tuning 的資料集分布。

| Fields ||
|---|---|
| `sum` | `int64` 僅供輸出。 指定值母體的總和。 |
| `billable_sum` | `int64` 僅供輸出。指定母體中計費值的總和。 |
| `min` | `double` 僅供輸出。母體值的最小值。 |
| `max` | `double` 僅供輸出。母體值的最大值。 |
| `mean` | `double` 僅供輸出。母體值的算術平均數。 |
| `median` | `double` 僅供輸出。母體值的中位數。 |
| `p5` | `double` 僅供輸出。母體值的第 5 百分位數。 |
| `p95` | `double` 僅供輸出。母體值的第 95 百分位數。 |
| `buckets[]` | `DatasetBucket` 僅供輸出。定義直方圖的儲存格。 |

## DatasetBucket

用於為給定值母體的分布建立直方圖的資料集值區間。

| Fields ||
|---|---|
| `count` | `double` 僅供輸出。值區間中的值數量。 |
| `left` | `double` 僅供輸出。儲存格的左界。 |
| `right` | `double` 僅供輸出。值區間的上界。 |

## SupervisedTuningSpec

第一方模型的監督式微調規格。

| Fields ||
|---|---|
| `training_dataset_uri` | `string` 必填。用於微調的訓練資料集。資料集可以指定為 JSONL 檔案的 Cloud Storage 路徑，或 Vertex Multimodal Dataset 的資源名稱。 |
| `validation_dataset_uri` | `string` 選填。用於微調的驗證資料集。資料集可以指定為 JSONL 檔案的 Cloud Storage 路徑，或 Vertex Multimodal Dataset 的資源名稱。 |
| `hyper_parameters` | `SupervisedHyperParameters` 選填。SFT 的超參數。 |
| `export_last_checkpoint_only` | `bool` 選填。若設為 true，停用 SFT 的中間檢查點，且只會匯出最後一個檢查點。否則，啟用 SFT 的中間檢查點。預設值為 false。 |
| `evaluation_config` | `EvaluationConfig` 選填。微調工作的評估設定。 |

## SyncFeatureViewRequest

`FeatureOnlineStoreAdminService.SyncFeatureView` 的請求訊息。

| Fields ||
|---|---|
| `feature_view` | `string` 必填。 格式：`projects/{project}/locations/{location}/featureOnlineStores/{feature_online_store}/featureViews/{feature_view}` |

## SyncFeatureViewResponse

`FeatureOnlineStoreAdminService.SyncFeatureView` 的回應訊息。

| Fields ||
|---|---|
| `feature_view_sync` | `string` 格式：`projects/{project}/locations/{location}/featureOnlineStores/{feature_online_store}/featureViews/{feature_view}/featureViewSyncs/{feature_view_sync}` |

## SyntheticExample

產生的合成資料的單一執行個體。每個範例由一或多個具名欄位組成，如 `OutputFieldSpec`所定義。這些範例會用作少樣本範例，向模型展示您想要的內容（位於 `GenerateSyntheticDataRequest.examples`中），並在回應中回傳產生的範例（位於 `GenerateSyntheticDataResponse.synthetic_examples`）。

| Fields ||
|---|---|
| `fields[]` | `SyntheticField` 必填。 構成一個範例的欄位清單。 |

## SyntheticField

代表合成範例中的單一具名字段，由名稱與實際內容組成。

| Fields ||
|---|---|
| `field_name` | `string` 選填。 特定欄位的名稱，例如「product_name」或「review_text」。 |
| `content` | `Content` 必填。 此欄位的實際內容或值。可以是文字、圖片或其他型別的資料。 |

## TFRecordDestination

TFRecord 輸出內容的儲存詳細資訊。

| Fields ||
|---|---|
| `gcs_destination` | `GcsDestination` 必填。Google Cloud Storage 位置。 |

## TaskDescriptionStrategy

根據一般任務描述定義產生策略。

| Fields ||
|---|---|
| `task_description` | `string` 必填。 您想產生的合成資料類型的一般描述。例如，"Generate customer reviews for a new smartphone." |

## Tensor

張量值類型。

| Fields ||
|---|---|
| `dtype` | `DataType` 張量的資料類型。 |
| `shape[]` | `int64` 張量的形狀。 |
| `bool_val[]` | `bool` 型別特定的表示法，讓您在所有語言中輕鬆建立 tensor protos。 只能設定對應「dtype」的表示法。 這些值會以列主序保存張量的扁平化表示法。 `BOOL` |
| `string_val[]` | `string` `STRING` |
| `bytes_val[]` | `bytes` `STRING` |
| `float_val[]` | `float` `FLOAT` |
| `double_val[]` | `double` `DOUBLE` |
| `int_val[]` | `int32` `INT_8` `INT_16` `INT_32` |
| `int64_val[]` | `int64` `INT64` |
| `uint_val[]` | `uint32` `UINT8` `UINT16` `UINT32` |
| `uint64_val[]` | `uint64` `UINT64` |
| `list_val[]` | `Tensor` 張量值的清單。 |
| `struct_val` | ``map<string, `Tensor`>`` 字串對應張量的對應表。 |
| `tensor_val` | `bytes` 序列化後的原始張量內容。 |

## DataType

張量的資料類型。

| Enums ||
|---|---|
| `DATA_TYPE_UNSPECIFIED` | 不是 DataType 的合法值。 用於表示 DataType 欄位尚未設定。 |
| `BOOL` | 預期所有運算裝置都能支援的資料類型。 |
| `STRING` |   |
| `FLOAT` |   |
| `DOUBLE` |   |
| `INT8` |   |
| `INT16` |   |
| `INT32` |   |
| `INT64` |   |
| `UINT8` |   |
| `UINT16` |   |
| `UINT32` |   |
| `UINT64` |   |

## Tensorboard

Tensorboard 是一種實體資料庫，用來儲存使用者的訓練指標。每個 Google Cloud 專案的每個區域都會提供一個預設 Tensorboard。如有需要，使用者也可以在專案中建立額外的 Tensorboard。

| Fields ||
|---|---|
| `name` | `string` 僅供輸出。 Tensorboard 的名稱。 格式：`projects/{project}/locations/{location}/tensorboards/{tensorboard}` |
| `display_name` | `string` 必填。 使用者提供的此 Tensorboard 名稱。 |
| `description` | `string` 此 Tensorboard 的說明。 |
| `encryption_spec` | `EncryptionSpec` Tensorboard 的客戶自管加密金鑰規格。如果已設定，此 Tensorboard 及其所有子資源都會由此金鑰保護。 |
| `blob_storage_path_prefix` | `string` 僅供輸出。用來儲存 Blob 資料的消費者專案 Cloud Storage 路徑前置字元，可以是值區或目錄。結尾不含「/」。 |
| `run_count` | `int32` 僅供輸出。此 Tensorboard 中儲存的執行次數。 |
| `create_time` | `Timestamp` 僅供輸出。 此 Tensorboard 的建立時間戳記。 |
| `update_time` | `Timestamp` 僅供輸出。 此 Tensorboard 的最後更新時間戳記。 |
| `labels` | `map<string, string>` 用於整理 Tensorboard 的使用者定義中繼資料標籤。 標籤鍵與值不得超過 64 個字元（Unicode 碼點），且只能包含小寫字母、數字、底線與連字號。 允許使用國際字元。 一個 Tensorboard 最多可關聯 64 個使用者標籤（不含系統標籤）。 如需更多資訊與標籤範例，請參閱 <https://goo.gl/xmQnxf>。 系統保留的標籤鍵以 "aiplatform.googleapis.com/" 為前綴，且不可變更。 |
| `etag` | `string` 用於執行一致的讀取-修改-寫入更新。如果未設定，則會執行盲目「覆寫」更新。 |
| `is_default` | `bool` 用於指出 TensorBoard 執行個體是否為預設執行個體。每個專案 \& 區域最多只能有一個預設 TensorBoard 執行個體。建立預設 TensorBoard 執行個體，以及將現有 TensorBoard 執行個體更新為預設執行個體時，會將所有其他 TensorBoard 執行個體（如有）標示為非預設。 |
| `satisfies_pzs` | `bool` 僅供輸出。保留供日後使用。 |
| `satisfies_pzi` | `bool` 僅供輸出。保留供日後使用。 |

## TensorboardBlob

可在 Blob 指標圖表上檢視的一個 Blob（例如圖片、圖表）。

| Fields ||
|---|---|
| `id` | `string` 僅供輸出。可用來識別 Blob 的 URI 安全金鑰。可使用它來定位儲存在取用者專案的 Cloud Storage 值區中的 Blob。 |
| `data` | `bytes` 選填。除非由 ReadTensorboardBlobData 端點傳回，否則 Blob 的位元組不會出現。 |

## TensorboardBlobSequence

可在 Blob 指標圖表上檢視的一個點，但主要只是為了因應重複欄位無法直接用於 `oneof` 欄位而設的包裝訊息。

| Fields ||
|---|---|
| `values[]` | `TensorboardBlob` 序列中包含的 Blob 清單。 |

## TensorboardExperiment

TensorboardExperiment 是一組 TensorboardRun，通常是某次訓練作業在 Tensorboard 中執行的結果。

| Fields ||
|---|---|
| `name` | `string` 僅供輸出。 TensorboardExperiment 的名稱。 格式：`projects/{project}/locations/{location}/tensorboards/{tensorboard}/experiments/{experiment}` |
| `display_name` | `string` 使用者提供的此 TensorboardExperiment 名稱。 |
| `description` | `string` 此 TensorboardExperiment 的說明。 |
| `create_time` | `Timestamp` 僅供輸出。 此 TensorboardExperiment 的建立時間戳記。 |
| `update_time` | `Timestamp` 僅供輸出。 此 TensorboardExperiment 的最後更新時間戳記。 |
| `labels` | `map<string, string>` 用於整理 TensorboardExperiment 的使用者定義中繼資料標籤。 標籤鍵和值不能超過 64 個字元（Unicode 碼點），且只能包含小寫字母、數字字元、底線和連字號。 允許使用國際字元。 一個 Dataset 最多只能關聯 64 個使用者標籤（系統標籤不列入計算）。 如需更多資訊與標籤範例，請參閱 <https://goo.gl/xmQnxf>。 系統保留的標籤鍵會加上 `aiplatform.googleapis.com/` 前置字串，且不可變更。 每個 Dataset 都有下列系統標籤： - `aiplatform.googleapis.com/dataset_metadata_schema`：僅供輸出。 其值為 `metadata_schema's` 的標題。 |
| `etag` | `string` 用於執行一致的讀取-修改-寫入更新。如果未設定，將進行盲目「覆寫」更新。 |
| `source` | `string` 不可變更。TensorboardExperiment 的來源。例如：自訂訓練作業。 |

## TensorboardRun

TensorboardRun 對應至使用一組給定超參數值、模型定義、資料集等的訓練作業的特定執行

| Fields ||
|---|---|
| `name` | `string` 僅供輸出。 TensorboardRun 的名稱。 格式：`projects/{project}/locations/{location}/tensorboards/{tensorboard}/experiments/{experiment}/runs/{run}` |
| `display_name` | `string` 必填。 使用者提供的此 TensorboardRun 名稱。 此值在屬於同一個父 TensorboardExperiment 的所有 TensorboardRun 中必須唯一。 |
| `description` | `string` 此 TensorboardRun 的說明。 |
| `create_time` | `Timestamp` 僅供輸出。 此 TensorboardRun 的建立時間戳記。 |
| `update_time` | `Timestamp` 僅供輸出。 此 TensorboardRun 的最後更新時間戳記。 |
| `labels` | `map<string, string>` 用於整理 TensorboardRun 的使用者定義中繼資料標籤。 此欄位將用來在 Tensorboard UI 中篩選及視覺化 Runs。 例如，Agent Platform 訓練作業可以將標籤 aiplatform.googleapis.com/training_job_id=xxxxx 設定到該作業內建立的所有 Runs。 終端使用者可以為 Jupyter 筆記本中產生的所有 Runs 設定標籤 experiment_id=xxxxx。 這些 Runs 可以依標籤值分組，並在 Tensorboard UI 中一起視覺化。 標籤鍵與值不得超過 64 個字元（Unicode 碼點），且只能包含小寫字母、數字、底線與連字號。 允許使用國際字元。 每個 TensorboardRun 最多只能關聯 64 個使用者標籤（系統標籤不計）。 如需更多資訊與標籤範例，請參閱 <https://goo.gl/xmQnxf>。 系統保留的標籤鍵以 "aiplatform.googleapis.com/" 為前綴，且不可變更。 |
| `etag` | `string` 用於執行一致的讀取-修改-寫入更新。如果未設定，則會執行盲目「覆寫」更新。 |

## TensorboardTensor

可在張量指標圖表上檢視的一個點。

| Fields ||
|---|---|
| `value` | `bytes` 必要。以下內容的序列化形式：<https://github.com/tensorflow/tensorflow/blob/master/tensorflow/core/framework/tensor.proto> |
| `version_number` | `int32` 選填。 用於序列化 `value` 的 TensorProto 版本號。 |

## TensorboardTimeSeries

TensorboardTimeSeries 會對應至訓練執行中產生的 times series

| Fields ||
|---|---|
| `name` | `string` 僅供輸出。 TensorboardTimeSeries 的名稱。 |
| `display_name` | `string` 必填。 此 TensorboardTimeSeries 由使用者提供的名稱。 此值在屬於同一個 TensorboardRun 資源（父項資源）的所有 TensorboardTimeSeries 資源之間應為唯一。 |
| `description` | `string` 此 TensorboardTimeSeries 的說明。 |
| `value_type` | `ValueType` 必填。 不可變更。 TensorboardTimeSeries 值的類型。 |
| `create_time` | `Timestamp` 僅供輸出。 此 TensorboardTimeSeries 建立時的時間戳記。 |
| `update_time` | `Timestamp` 僅供輸出。 此 TensorboardTimeSeries 上次更新時的時間戳記。 |
| `etag` | `string` 用於執行一致的讀取-修改-寫入更新。如果未設定，則會執行盲目「覆寫」更新。 |
| `plugin_name` | `string` 不可變更。 此時間序列所屬外掛程式的名稱。 例如 Scalar、Tensor、Blob。 |
| `plugin_data` | `bytes` 目前外掛程式的資料，大小限制為 65KB。 |
| `metadata` | `Metadata` 僅供輸出。 此 TensorboardTimeSeries 的 Scalar、Tensor 或 Blob 中繼資料。 |

## Metadata

描述 TensorboardTimeSeries 的中繼資料。

| Fields ||
|---|---|
| `max_step` | `int64` 僅供輸出。TensorboardTimeSeries 內所有資料點的最大步驟索引。 |
| `max_wall_time` | `Timestamp` 僅供輸出。TensorboardTimeSeries 內所有資料點的最大 wall clock 時間戳記。 |
| `max_blob_sequence_length` | `int64` 僅供輸出。此時間序列中所有資料點的最大 blob 序列長度（blob 數量），前提是其 ValueType 為 BLOB_SEQUENCE。 |

## ValueType

表示 TensorboardTimeSeries 值類型的列舉。

| Enums ||
|---|---|
| `VALUE_TYPE_UNSPECIFIED` | 值類型未指定。 |
| `SCALAR` | 用於 TensorboardTimeSeries 為純量清單的情況。例如模型在各個週期／時間的準確率。 |
| `TENSOR` | 用於 TensorboardTimeSeries 為張量清單的情況。例如模型中某層權重在各個週期／時間的直方圖。 |
| `BLOB_SEQUENCE` | 用於 TensorboardTimeSeries 為 blob 序列清單的情況。例如各個週期／時間帶有標籤的樣本圖片集合。 |

## TextResponseFormat

文字專屬輸出格式的設定。

| Fields ||
|---|---|
| `mime_type` | `MimeType` 選填。回應的 IANA 標準 MIME 類型。 |
| `schema` | `Value` 選填。 輸出應符合的 JSON 結構描述。 僅適用於 mime_type 為 APPLICATION_JSON 時。 |

## MimeType

支援的文字輸出 MIME 類型。

| Enums ||
|---|---|
| `MIME_TYPE_UNSPECIFIED` | 預設值。此值未使用。 |
| `APPLICATION_JSON` | JSON 輸出格式。 |
| `TEXT_PLAIN` | 純文字輸出格式。 |

## ThresholdConfig

特徵監控閾值的設定。

| Fields ||
|---|---|
| Union field `threshold`。`threshold` 只能是下列其中之一： ||
| `value` | `double` 指定可觸發警示的閾值。 若此閾值設定用於特徵分佈距離：1。 對於類別特徵，分布距離以 L-無窮範數計算。2. 對於數值特徵，分布距離以 Jensen--Shannon 散度計算。 若需要監控這些特徵，每個特徵都必須有非零的閾值。 否則不會為該特徵觸發警示。 |

## TimeSeriesData

儲存在 TensorboardTimeSeries 中的所有資料。

| Fields ||
|---|---|
| `tensorboard_time_series_id` | `string` 必填。 TensorboardTimeSeries 的 ID，這會成為 TensorboardTimeSeries 資源名稱的最後一個元件 |
| `value_type` | `ValueType` 必要。不可變更。此時間序列的值類型。此時間序列資料中的所有值都必須符合此值類型。 |
| `values[]` | `TimeSeriesDataPoint` 必填。 此時間序列中的資料點。 |

## TimeSeriesDataPoint

TensorboardTimeSeries 的一個資料點。

| Fields ||
|---|---|
| `wall_time` | `Timestamp` 此資料點由終端使用者產生時的 wall clock 時間戳記。 |
| `step` | `int64` 此資料點在執行中的步驟索引。 |
| Union field `value`。此時間序列資料點的值。 `value` 只能是下列其中之一： ||
| `scalar` | `Scalar` 純量值。 |
| `tensor` | `TensorboardTensor` 張量值。 |
| `blobs` | `TensorboardBlobSequence` Blob 序列值。 |

## TimestampSplit

依據提供的時間戳記，將輸入資料指派至訓練、驗證與測試集。最新的資料片段指派至訓練集，其次指派至驗證集，最舊的指派至測試集。

僅支援表格型 Dataset。

| Fields ||
|---|---|
| `training_fraction` | `double` 要用於訓練 Model 的輸入資料比例。 |
| `validation_fraction` | `double` 要用於驗證 Model 的輸入資料比例。 |
| `test_fraction` | `double` 要用於評估 Model 的輸入資料比例。 |
| `key` | `string` 必填。此鍵是 Dataset 其中一個資料欄的名稱。鍵的值（資料欄中的值）必須為 RFC 3339 `date-time` 格式，其中 `time-offset` = `"Z"`（例如 1985-04-12T23:20:50.52Z）。若某筆資料缺少此鍵或值無效，該筆資料會被管線忽略。 |

## TokensInfo

包含 token 清單與對應的 token ID 清單的 token 資訊。

| Fields ||
|---|---|
| `tokens[]` | `bytes` 輸入的 token 清單。 |
| `token_ids[]` | `int64` 輸入的 token ID 清單。 |
| `role` | `string` 選填。對應 Content 中角色的選填欄位。 |

## Tool

模型可用來產生回應的工具詳細資料。

`Tool` 是一段程式碼，可讓系統與外部系統互動，以執行模型知識與範圍以外的動作或一組動作。Tool 物件應只包含一種類型的 Tool（例如 FunctionDeclaration、Retrieval 或 GoogleSearchRetrieval）。

| Fields ||
|---|---|
| `function_declarations[]` | `FunctionDeclaration` 選填。 函式工具類型。要隨目前使用者查詢一併傳遞給模型的一或多個函式宣告。模型可能會在回應中填入 `FunctionCall`，決定呼叫其中一部分函式。使用者應在下一輪為每次函式呼叫提供 `FunctionResponse`。模型會根據函式回應，產生最終回應給使用者。最多可提供 512 個函式宣告。 |
| `retrieval` | `Retrieval` 選填。 擷取工具類型。系統一律會執行提供的擷取工具，以取得外部知識來回答提示詞。擷取結果會提供給模型進行生成。 |
| `google_search` | `GoogleSearch` 選填。 GoogleSearch 工具類型。支援在模型中使用 Google 搜尋的工具。由 Google 提供技術支援。 |
| `google_search_retrieval (deprecated)` | `GoogleSearchRetrieval` > [!WARNING] > 選填。 `google_search_retrieval` 欄位已淘汰。 請改用 `google_search`。 此欄位適用於 Gemini 1.5 模型；`google_search` 則用於 Gemini 2.0 和更新版本的模型。 選填。 由 Google Search 驅動的專用檢索工具。 |
| `google_maps` | `GoogleMaps` 選填。 GoogleMaps 工具類型。支援在模型中使用 Google 地圖的工具。 |
| `enterprise_web_search` | `EnterpriseWebSearch` 選填。 支援搜尋公開網路資料的工具，由 Agent Platform Search 提供支援，並符合 Sec4 規範。 |
| `parallel_ai_search` | `ParallelAiSearch` 選填。 如果指定此項，Agent Platform 會使用 Parallel.ai 搜尋資訊來回答使用者查詢。搜尋結果會以 Parallel.ai 進行接地，並提供給模型產生回應 |
| `exa_ai_search` | `ExaAiSearch` 選填。 使用 Exa.ai 搜尋資訊以回答使用者查詢。 搜尋結果將接地於 Exa.ai，並呈現給模型以產生回應 |
| `code_execution` | `CodeExecution` 選填。 CodeExecution 工具類型。可讓模型在生成過程中執行程式碼。 |
| `url_context` | `UrlContext` 選填。支援 URL 上下文擷取的工具。 |
| `computer_use` | `ComputerUse` 選填。 支援模型直接與電腦互動的工具。如果啟用，系統會自動填入電腦操作專用的函式宣告。 |

## CodeExecution

此類型沒有欄位。
執行模型產生的程式碼，並自動將結果傳回給模型的工具。

另請參閱 `ExecutableCode` 與 `CodeExecutionResult`，兩者分別是此工具的輸入與輸出。

## ComputerUse

可讓模型直接與電腦環境互動的工具。

| Fields ||
|---|---|
| `environment` | `Environment` 必要。電腦使用工具運作的目標環境。 |
| `excluded_predefined_functions[]` | `string` 選填。要從模型呼叫中明確排除的預先定義函式清單。預設會包含[預先定義的函式](https://cloud.google.com/vertex-ai/generative-ai/docs/computer-use#supported-actions)。排除函式可讓動作空間更受限，或為預先定義的函式自訂定義。 |

## Environment

電腦操作工具運作所在的環境。

| Enums ||
|---|---|
| `ENVIRONMENT_UNSPECIFIED` | 未指定環境。 |
| `ENVIRONMENT_BROWSER` | 工具在網頁瀏覽器中運作。 |

## ExaAiSearch

ExaAiSearch 工具類型。使用 Exa.ai 搜尋引擎進行接地的工具。

| Fields ||
|---|---|
| `api_key` | `string` 必填。ExaAiSearch 的 API 金鑰。 |
| `custom_configs` | `Struct` 選填。此欄位可用來傳遞 Exa.ai Search API 的任何參數。 |

## GoogleSearch

GoogleSearch 工具類型。支援在模型中使用 Google 搜尋的工具。由 Google 支援。

| Fields ||
|---|---|
| `exclude_domains[]` | `string` 選填。要從搜尋結果中排除的網域清單。預設上限為 2000 個網域。範例：\["amazon.com", "facebook.com"\]。 |
| `blocking_confidence` | `PhishBlockThreshold` 選填。信心水準為所選值 \& 以上的網站，將從搜尋結果中封鎖。 |

## ParallelAiSearch

ParallelAiSearch 工具類型。使用 Parallel.ai 搜尋引擎進行接地的工具。

| Fields ||
|---|---|
| `api_key` | `string` 選填。 ParallelAiSearch 的 API 金鑰。如果未提供 API 金鑰，系統會嘗試透過 Google Cloud Marketplace 檢查是否有有效的 Parallel.ai 訂閱，以驗證存取權。詳情請參閱 <https://docs.parallel.ai/search/search-quickstart>。 |
| `custom_configs` | `Struct` 選填。 ParallelAiSearch 的自訂設定。 此欄位可用來傳遞 Parallel.ai Search API 的任何參數。 請參閱 Parallel.ai 文件，以取得可用參數及其用法的完整清單：<https://docs.parallel.ai/api-reference/search-beta/search> 目前只能透過此欄位設定 `source_policy`、`excerpts`、`max_results`、`mode`、`fetch_policy`。 例如：{ "source_policy": { "include_domains": \["google.com", "wikipedia.org"\], "exclude_domains": \["example.com"\] }, "fetch_policy": { "max_age_seconds": 3600 } } |

## PhishBlockThreshold

這些是使用者可以設定的可信度等級，可用來封鎖具有所選可信度及以上的惡意網址。如要瞭解 webrisk 的不同可信度，請參閱 <https://cloud.google.com/web-risk/docs/reference/rpc/google.cloud.webrisk.v1eap1#confidencelevel>

| Enums ||
|---|---|
| `PHISH_BLOCK_THRESHOLD_UNSPECIFIED` | 預設為未指定。 |
| `BLOCK_LOW_AND_ABOVE` | 封鎖可信度為 Low 及以上且有風險的網址。 |
| `BLOCK_MEDIUM_AND_ABOVE` | 封鎖可信度為 Medium 及以上且有風險的網址。 |
| `BLOCK_HIGH_AND_ABOVE` | 封鎖可信度為 High 及以上且有風險的網址。 |
| `BLOCK_HIGHER_AND_ABOVE` | 封鎖可信度為 Higher 及以上且有風險的網址。 |
| `BLOCK_VERY_HIGH_AND_ABOVE` | 封鎖可信度為 Very high 及以上且有風險的網址。 |
| `BLOCK_ONLY_EXTREMELY_HIGH` | 封鎖可信度為 Extremely high 且有風險的網址。 |

## ToolCall

工具呼叫的規格。

| Fields ||
|---|---|
| `tool_name` | `string` 必填。 工具名稱的規格 |
| `tool_input` | `string` 選填。 工具輸入的規格 |

## ToolCallValidInput

tool call valid 指標的輸入。

| Fields ||
|---|---|
| `metric_spec` | `ToolCallValidSpec` 必填。 tool call valid 指標的規格。 |
| `instances[]` | `ToolCallValidInstance` 必填。 重複的 tool call valid 執行個體。 |

## ToolCallValidInstance

tool call valid 執行個體的規格。

| Fields ||
|---|---|
| `prediction` | `string` 必填。 受評模型的輸出。 |
| `reference` | `string` 必填。 用來與預測結果比較的標準答案。 |

## ToolCallValidMetricValue

單一執行個體的 Tool call valid 指標值。

| Fields ||
|---|---|
| `score` | `float` 僅供輸出。Tool call valid 分數。 |

## ToolCallValidResults

tool call valid 指標的結果。

| Fields ||
|---|---|
| `tool_call_valid_metric_values[]` | `ToolCallValidMetricValue` 僅供輸出。Tool call valid 指標值。 |

## ToolCallValidSpec

此類型沒有欄位。
tool call valid 指標的規格。

## ToolConfig

工具設定。此設定適用於請求中提供的所有工具。

| Fields ||
|---|---|
| `function_calling_config` | `FunctionCallingConfig` 選填。函式呼叫設定。 |
| `retrieval_config` | `RetrievalConfig` 選填。擷取設定。 |
| `include_server_side_tool_invocations` | `bool` 選填。 如果為 true，API 回應會在 `Content` 訊息中包含伺服器端工具呼叫與回應。 這可讓用戶端觀察伺服器的工具互動。 |

## ToolNameMatchInput

tool name match 指標的輸入。

| Fields ||
|---|---|
| `metric_spec` | `ToolNameMatchSpec` 必填。 tool name match 指標的規格。 |
| `instances[]` | `ToolNameMatchInstance` 必填。 重複的 tool name match 執行個體。 |

## ToolNameMatchInstance

tool name match 執行個體的規格。

| Fields ||
|---|---|
| `prediction` | `string` 必填。 受評模型的輸出。 |
| `reference` | `string` 必填。 用來與預測結果比較的標準答案。 |

## ToolNameMatchMetricValue

單一執行個體的 Tool name match 指標值。

| Fields ||
|---|---|
| `score` | `float` 僅供輸出。Tool name match 分數。 |

## ToolNameMatchResults

tool name match 指標的結果。

| Fields ||
|---|---|
| `tool_name_match_metric_values[]` | `ToolNameMatchMetricValue` 僅供輸出。Tool name match 指標值。 |

## ToolNameMatchSpec

此類型沒有欄位。
tool name match 指標的規格。

## ToolParameterKVMatchInput

tool parameter key value match 指標的輸入。

| Fields ||
|---|---|
| `metric_spec` | `ToolParameterKVMatchSpec` 必填。 tool parameter key value match 指標的規格。 |
| `instances[]` | `ToolParameterKVMatchInstance` 必填。 重複的 tool parameter key value match 執行個體。 |

## ToolParameterKVMatchInstance

tool parameter key value match 執行個體的規格。

| Fields ||
|---|---|
| `prediction` | `string` 必填。 受評模型的輸出。 |
| `reference` | `string` 必填。 用來與預測結果比較的標準答案。 |

## ToolParameterKVMatchMetricValue

單一執行個體的 Tool parameter key value match 指標值。

| Fields ||
|---|---|
| `score` | `float` 僅供輸出。Tool parameter key value match 分數。 |

## ToolParameterKVMatchResults

tool parameter key value match 指標的結果。

| Fields ||
|---|---|
| `tool_parameter_kv_match_metric_values[]` | `ToolParameterKVMatchMetricValue` 僅供輸出。Tool parameter key value match 指標值。 |

## ToolParameterKVMatchSpec

tool parameter key value match 指標的規格。

| Fields ||
|---|---|
| `use_strict_string_match` | `bool` 選填。 是否對參數值使用 STRICT 字串比對。 |

## ToolParameterKeyMatchInput

tool parameter key match 指標的輸入。

| Fields ||
|---|---|
| `metric_spec` | `ToolParameterKeyMatchSpec` 必填。 tool parameter key match 指標的規格。 |
| `instances[]` | `ToolParameterKeyMatchInstance` 必填。 重複的 tool parameter key match 執行個體。 |

## ToolParameterKeyMatchInstance

tool parameter key match 執行個體的規格。

| Fields ||
|---|---|
| `prediction` | `string` 必填。 受評模型的輸出。 |
| `reference` | `string` 必填。 用來與預測結果比較的標準答案。 |

## ToolParameterKeyMatchMetricValue

單一執行個體的 Tool parameter key match 指標值。

| Fields ||
|---|---|
| `score` | `float` 僅供輸出。Tool parameter key match 分數。 |

## ToolParameterKeyMatchResults

tool parameter key match 指標的結果。

| Fields ||
|---|---|
| `tool_parameter_key_match_metric_values[]` | `ToolParameterKeyMatchMetricValue` 僅供輸出。Tool parameter key match 指標值。 |

## ToolParameterKeyMatchSpec

此類型沒有欄位。
tool parameter key match 指標的規格。

## ToolType

函式呼叫中的工具類型。

| Enums ||
|---|---|
| `TOOL_TYPE_UNSPECIFIED` | 未指定工具類型。 |
| `GOOGLE_SEARCH_WEB` | Google 搜尋工具，對應至 Tool.google_search.search_types.web_search。 |
| `GOOGLE_SEARCH_IMAGE` | 圖片搜尋工具，對應至 Tool.google_search.search_types.image_search。 |
| `URL_CONTEXT` | URL 上下文工具，對應至 Tool.url_context。 |
| `GOOGLE_MAPS` | Google 地圖工具，對應至 Tool.google_maps。 |
| `MEDIA_PROCESSING` | 媒體處理工具類型（例如影片、音訊等）。 |

## TrainingPipeline

TrainingPipeline 會協調與訓練 Model 相關的工作。 它一律會執行訓練工作，且可選擇性地從 Agent Platform 的 Dataset 匯出資料（該資料會成為訓練輸入）、將 Model `upload` 至 Agent Platform，並評估 Model。

| Fields ||
|---|---|
| `name` | `string` 僅供輸出。TrainingPipeline 的資源名稱。 |
| `display_name` | `string` 必填。此 TrainingPipeline 的使用者定義名稱。 |
| `input_data_config` | `InputDataConfig` 指定可能用於訓練 Model 的 Agent Platform 自有輸入資料。 TrainingPipeline 的 `training_task_definition` 應清楚說明是否使用此設定，以及填入此設定時是否有任何特殊需求。 若 `training_task_definition` 中未提及此設定的任何內容，則應假設 TrainingPipeline 不依賴此設定。 |
| `training_task_definition` | `string` 必填。Google Cloud Storage 路徑，指向定義訓練工作的 YAML 檔案；該訓練工作負責產出模型構件，也可能包含其他輔助工作。可在此使用的定義檔案位於 gs://google-cloud-aiplatform/schema/trainingjob/definition/。注意：輸出時提供的 URI 將不可變更，且可能與輸入時提供的 URI 不同，包括 URI 配置。輸出 URI 將指向使用者僅具備讀取存取權的位置。 |
| `training_task_inputs` | `Value` 必填。 訓練作業的參數，如 `training_task_definition` 的 `inputs` 所指定。 |
| `training_task_metadata` | `Value` 僅供輸出。 中繼資料資訊，如 `training_task_definition` 的 `metadata` 所指定。 此中繼資料是關於訓練作業的輔助執行階段與最終資訊。 管線執行期間，此資訊僅會以盡力而為的方式填入。 僅在管線的 `training_task_definition` 包含 `metadata` 物件時才會存在。 |
| `model_to_upload` | `Model` 描述此 TrainingPipeline 可能（透過 `ModelService.UploadModel`）上傳的 Model。 TrainingPipeline 的 `training_task_definition` 應清楚說明是否應填入此 Model 描述，以及填入此描述時是否有任何特殊需求。 若 `training_task_definition` 中未提及任何內容，則應假設不應填入此欄位，且訓練作業會在不需要此資訊的情況下上傳 Model，或該訓練作業不支援將 Model 上傳作為管線的一部分。 當 Pipeline 的狀態變成 `PIPELINE_STATE_SUCCEEDED`，且訓練後的 Model 已上傳到 Agent Platform 時，便會填入 model_to_upload 的資源 `name`。 Model 一律會上傳到此管線所在的專案和位置。 |
| `model_id` | `string` 選填。要用於上傳之 Model 的 ID，此 ID 將成為模型資源名稱的最後一個組成部分。此值最多可為 63 個字元，有效字元為 `[a-z0-9_-]`。第一個字元不得為數字或連字號。 |
| `parent_model` | `string` 選填。 指定此欄位時，`model_to_upload` 不會以新模型的形式上傳，而是會成為此 `parent_model` 的新版本。 |
| `state` | `PipelineState` 僅供輸出。管線的詳細狀態。 |
| `error` | `Status` 僅供輸出。僅在管線狀態為 `PIPELINE_STATE_FAILED` 或 `PIPELINE_STATE_CANCELLED` 時才會填入。 |
| `create_time` | `Timestamp` 僅供輸出。 TrainingPipeline 建立時的時間。 |
| `start_time` | `Timestamp` 僅供輸出。 TrainingPipeline 首次進入 `PIPELINE_STATE_RUNNING` 狀態的時間。 |
| `end_time` | `Timestamp` 僅供輸出。 TrainingPipeline 進入下列任一狀態的時間：`PIPELINE_STATE_SUCCEEDED`、`PIPELINE_STATE_FAILED`、`PIPELINE_STATE_CANCELLED`。 |
| `update_time` | `Timestamp` 僅供輸出。 TrainingPipeline 最近更新時的時間。 |
| `labels` | `map<string, string>` 用來整理 TrainingPipeline 的使用者自訂中繼資料標籤。 標籤鍵與值不得超過 64 個字元（Unicode 碼點），且只能包含小寫字母、數字、底線與連字號。 允許使用國際字元。 如需更多資訊與標籤範例，請參閱 <https://goo.gl/xmQnxf>。 |
| `encryption_spec` | `EncryptionSpec` TrainingPipeline 的客戶管理加密金鑰規格。 若已設定，此 TrainingPipeline 將受此金鑰保護。 注意：若未個別設定 `model_to_upload`，由此 TrainingPipeline 訓練的 Model 也會受此金鑰保護。 |

## Trajectory

軌跡的規格。

| Fields ||
|---|---|
| `tool_calls[]` | `ToolCall` 必填。 軌跡中的工具呼叫。 |

## TrajectoryAnyOrderMatchInput

TrajectoryAnyOrderMatch 指標的執行個體與指標規格。

| Fields ||
|---|---|
| `metric_spec` | `TrajectoryAnyOrderMatchSpec` 必填。 TrajectoryAnyOrderMatch 指標的規格。 |
| `instances[]` | `TrajectoryAnyOrderMatchInstance` 必填。 重複的 TrajectoryAnyOrderMatch 執行個體。 |

## TrajectoryAnyOrderMatchInstance

TrajectoryAnyOrderMatch 執行個體的規格。

| Fields ||
|---|---|
| `predicted_trajectory` | `Trajectory` 必填。 預測工具呼叫軌跡的規格。 |
| `reference_trajectory` | `Trajectory` 必填。 參照工具呼叫軌跡的規格。 |

## TrajectoryAnyOrderMatchMetricValue

單一執行個體的 TrajectoryAnyOrderMatch 指標值。

| Fields ||
|---|---|
| `score` | `float` 僅供輸出。TrajectoryAnyOrderMatch 分數。 |

## TrajectoryAnyOrderMatchResults

TrajectoryAnyOrderMatch 指標的結果。

| Fields ||
|---|---|
| `trajectory_any_order_match_metric_values[]` | `TrajectoryAnyOrderMatchMetricValue` 僅供輸出。TrajectoryAnyOrderMatch 指標值。 |

## TrajectoryAnyOrderMatchSpec

此類型沒有欄位。
TrajectoryAnyOrderMatch 指標的規格——若參照軌跡中的所有工具呼叫以任意順序出現在預測軌跡中，回傳 1，否則回傳 0。

## TrajectoryExactMatchInput

TrajectoryExactMatch 指標的執行個體與指標規格。

| Fields ||
|---|---|
| `metric_spec` | `TrajectoryExactMatchSpec` 必填。 TrajectoryExactMatch 指標的規格。 |
| `instances[]` | `TrajectoryExactMatchInstance` 必填。 重複的 TrajectoryExactMatch 執行個體。 |

## TrajectoryExactMatchInstance

TrajectoryExactMatch 執行個體的規格。

| Fields ||
|---|---|
| `predicted_trajectory` | `Trajectory` 必填。 預測工具呼叫軌跡的規格。 |
| `reference_trajectory` | `Trajectory` 必填。 參照工具呼叫軌跡的規格。 |

## TrajectoryExactMatchMetricValue

單一執行個體的 TrajectoryExactMatch 指標值。

| Fields ||
|---|---|
| `score` | `float` 僅供輸出。TrajectoryExactMatch 分數。 |

## TrajectoryExactMatchResults

TrajectoryExactMatch 指標的結果。

| Fields ||
|---|---|
| `trajectory_exact_match_metric_values[]` | `TrajectoryExactMatchMetricValue` 僅供輸出。TrajectoryExactMatch 指標值。 |

## TrajectoryExactMatchSpec

此類型沒有欄位。
TrajectoryExactMatch 指標的規格——若參照軌跡中的工具呼叫與預測軌跡完全相符，回傳 1，否則回傳 0。

## TrajectoryInOrderMatchInput

TrajectoryInOrderMatch 指標的執行個體與指標規格。

| Fields ||
|---|---|
| `metric_spec` | `TrajectoryInOrderMatchSpec` 必填。 TrajectoryInOrderMatch 指標的規格。 |
| `instances[]` | `TrajectoryInOrderMatchInstance` 必填。 重複的 TrajectoryInOrderMatch 執行個體。 |

## TrajectoryInOrderMatchInstance

TrajectoryInOrderMatch 執行個體的規格。

| Fields ||
|---|---|
| `predicted_trajectory` | `Trajectory` 必填。 預測工具呼叫軌跡的規格。 |
| `reference_trajectory` | `Trajectory` 必填。 參照工具呼叫軌跡的規格。 |

## TrajectoryInOrderMatchMetricValue

單一執行個體的 TrajectoryInOrderMatch 指標值。

| Fields ||
|---|---|
| `score` | `float` 僅供輸出。TrajectoryInOrderMatch 分數。 |

## TrajectoryInOrderMatchResults

TrajectoryInOrderMatch 指標的結果。

| Fields ||
|---|---|
| `trajectory_in_order_match_metric_values[]` | `TrajectoryInOrderMatchMetricValue` 僅供輸出。TrajectoryInOrderMatch 指標值。 |

## TrajectoryInOrderMatchSpec

此類型沒有欄位。
TrajectoryInOrderMatch 指標的規格——若參照軌跡中的工具呼叫以相同順序出現在預測軌跡中，回傳 1，否則回傳 0。

## TrajectoryPrecisionInput

TrajectoryPrecision 指標的執行個體與指標規格。

| Fields ||
|---|---|
| `metric_spec` | `TrajectoryPrecisionSpec` 必填。 TrajectoryPrecision 指標的規格。 |
| `instances[]` | `TrajectoryPrecisionInstance` 必填。 重複的 TrajectoryPrecision 執行個體。 |

## TrajectoryPrecisionInstance

TrajectoryPrecision 執行個體的規格。

| Fields ||
|---|---|
| `predicted_trajectory` | `Trajectory` 必填。 預測工具呼叫軌跡的規格。 |
| `reference_trajectory` | `Trajectory` 必填。 參照工具呼叫軌跡的規格。 |

## TrajectoryPrecisionMetricValue

單一執行個體的 TrajectoryPrecision 指標值。

| Fields ||
|---|---|
| `score` | `float` 僅供輸出。TrajectoryPrecision 分數。 |

## TrajectoryPrecisionResults

TrajectoryPrecision 指標的結果。

| Fields ||
|---|---|
| `trajectory_precision_metric_values[]` | `TrajectoryPrecisionMetricValue` 僅供輸出。TrajectoryPrecision 指標值。 |

## TrajectoryPrecisionSpec

此類型沒有欄位。
TrajectoryPrecision 指標的規格——根據個別工具呼叫的平均精確率回傳浮點數分數。

## TrajectoryRecallInput

TrajectoryRecall 指標的執行個體與指標規格。

| Fields ||
|---|---|
| `metric_spec` | `TrajectoryRecallSpec` 必填。 TrajectoryRecall 指標的規格。 |
| `instances[]` | `TrajectoryRecallInstance` 必填。 重複的 TrajectoryRecall 執行個體。 |

## TrajectoryRecallInstance

TrajectoryRecall 執行個體的規格。

| Fields ||
|---|---|
| `predicted_trajectory` | `Trajectory` 必填。 預測工具呼叫軌跡的規格。 |
| `reference_trajectory` | `Trajectory` 必填。 參照工具呼叫軌跡的規格。 |

## TrajectoryRecallMetricValue

單一執行個體的 TrajectoryRecall 指標值。

| Fields ||
|---|---|
| `score` | `float` 僅供輸出。TrajectoryRecall 分數。 |

## TrajectoryRecallResults

TrajectoryRecall 指標的結果。

| Fields ||
|---|---|
| `trajectory_recall_metric_values[]` | `TrajectoryRecallMetricValue` 僅供輸出。TrajectoryRecall 指標值。 |

## TrajectoryRecallSpec

此類型沒有欄位。
TrajectoryRecall 指標的規格——根據個別工具呼叫的平均召回率回傳浮點數分數。

## TrajectorySingleToolUseInput

TrajectorySingleToolUse 指標的執行個體與指標規格。

| Fields ||
|---|---|
| `metric_spec` | `TrajectorySingleToolUseSpec` 必填。 TrajectorySingleToolUse 指標的規格。 |
| `instances[]` | `TrajectorySingleToolUseInstance` 必填。 重複的 TrajectorySingleToolUse 執行個體。 |

## TrajectorySingleToolUseInstance

TrajectorySingleToolUse 執行個體的規格。

| Fields ||
|---|---|
| `predicted_trajectory` | `Trajectory` 必填。 預測工具呼叫軌跡的規格。 |

## TrajectorySingleToolUseMetricValue

單一執行個體的 TrajectorySingleToolUse 指標值。

| Fields ||
|---|---|
| `score` | `float` 僅供輸出。TrajectorySingleToolUse 分數。 |

## TrajectorySingleToolUseResults

TrajectorySingleToolUse 指標的結果。

| Fields ||
|---|---|
| `trajectory_single_tool_use_metric_values[]` | `TrajectorySingleToolUseMetricValue` 僅供輸出。TrajectorySingleToolUse 指標值。 |

## TrajectorySingleToolUseSpec

TrajectorySingleToolUse 指標的規格——若工具出現在預測軌跡中，回傳 1，否則回傳 0。

| Fields ||
|---|---|
| `tool_name` | `string` 必填。 要在預測軌跡中檢查的工具名稱規格。 |

## Transcription

Server Content 中的音訊轉錄。

| Fields ||
|---|---|
| `text` | `string` 選填。轉錄文字。 |
| `finished` | `bool` 選填。此布林值表示轉錄結束。 |

## Trial

代表 Trial 的訊息。Trial 包含一組已評估或將評估的獨特 Parameters，以及執行 Trial 所取得的目標指標。

| Fields ||
|---|---|
| `name` | `string` 僅供輸出。服務指派的 Trial 資源名稱。 |
| `id` | `string` 僅供輸出。服務指派的 Trial 識別碼。 |
| `state` | `State` 僅供輸出。Trial 的詳細狀態。 |
| `parameters[]` | `Parameter` 僅供輸出。Trial 的參數。 |
| `final_measurement` | `Measurement` 僅供輸出。包含目標值的最終量測結果。 |
| `measurements[]` | `Measurement` 僅供輸出。 一份量測結果清單，這些量測結果會依其衍生的元組 (steps, elapsed_duration) 嚴格依字典順序排序。 這些用於早期停止計算。 |
| `start_time` | `Timestamp` 僅供輸出。 Trial 開始時的時間。 |
| `end_time` | `Timestamp` 僅供輸出。 Trial 狀態變更為 `SUCCEEDED` 或 `INFEASIBLE` 的時間。 |
| `client_id` | `string` 僅供輸出。 最初請求此 Trial 的用戶端識別碼。 每個用戶端都會以唯一的 client_id 識別。 當用戶端要求建議時，Agent Platform Vizier 會為其指派一個 Trial。 用戶端應評估該 Trial、完成該 Trial，並回報給 Agent Platform Vizier。 若在 Trial 完成前，相同的 client_id 再次要求建議，則會傳回相同的 Trial。 具有不同 client_ids 的多個用戶端可以同時要求建議，每個用戶端都會取得自己的 Trial。 |
| `infeasible_reason` | `string` 僅供輸出。描述 Trial 為何不可行的人類可讀字串。僅在 Trial 狀態為 `INFEASIBLE` 時才會設定此欄位。 |
| `custom_job` | `string` 僅供輸出。與 Trial 連結的 CustomJob 名稱。針對 HyperparameterTuningJob 的 Trial 設定此欄位。 |
| `web_access_uris` | `map<string, string>` 僅供輸出。 用於存取[互動式殼層](https://cloud.google.com/vertex-ai/docs/training/monitor-debug-interactive-shell)的 URI（每一個訓練節點一個 URI）。 僅在此 Trial 屬於 `HyperparameterTuningJob`，且該作業的 `trial_job_spec.enable_web_access` 欄位為 `true` 時才可用。 鍵是 Trial 所用每個節點的名稱；例如，主要節點為 `workerpool0-0`、第二個工作站集區的第一個節點為 `workerpool1-0`，第二個工作站集區的第二個節點為 `workerpool1-1`。 值是每個節點互動式殼層的 URI。 |

## Parameter

代表要調整的參數的訊息。

| Fields ||
|---|---|
| `parameter_id` | `string` 僅供輸出。 參數的 ID。 此參數應定義於 `StudySpec's Parameters`。 |
| `value` | `Value` 僅供輸出。 參數的值。若 StudySpec 中定義的參數類型為 'INTEGER'、'DOUBLE' 或 'DISCRETE'，則會設定 `number_value`。若 StudySpec 中定義的參數類型為 'CATEGORICAL'，則會設定 `string_value`。 |

## State

描述 Trial 的狀態。

| Enums ||
|---|---|
| `STATE_UNSPECIFIED` | Trial 狀態未指定。 |
| `REQUESTED` | 表示已要求特定的 Trial，但服務尚未提出建議。 |
| `ACTIVE` | 表示 Trial 已獲建議。 |
| `STOPPING` | 表示 Trial 應依服務指示停止。 |
| `SUCCEEDED` | 表示 Trial 已成功完成。 |
| `INFEASIBLE` | 表示不應再次嘗試該 Trial。 當 Trial 完成但缺少 final_measurement 時，服務會將該 Trial 設為 INFEASIBLE。 |

## TrialContext

| Fields ||
|---|---|
| `description` | `string` 可供人類閱讀的欄位，可儲存此上下文的說明。這將成為產生的 Trial 的 description 欄位的一部分。 |
| `parameters[]` | `Parameter` 如果/當從此 Context 產生或選取 Trial 時，其 Parameters 會符合此處指定的任何參數。 （亦即，若此 context 指定 parameter name:'a' int_value:3，則產生的 Trial 其名為 'a' 的參數會有 int_value:3。）請注意，我們會先嘗試將現有的 REQUESTED Trials 與 contexts 比對，若沒有相符者，則會在此處指定參數所定義的子空間中產生建議。 注意：沒有任何 Parameters 的 Context 會符合整個可行搜尋空間。 |

## TunedModel

與此 `TuningJob` 相關聯的 Model Registry 模型與線上預測端點。

| Fields ||
|---|---|
| `model` | `string` 僅供輸出。TunedModel 的資源名稱。格式：`projects/{project}/locations/{location}/models/{model}@{version_id}` 從基礎模型進行微調時，版本 ID 為 1。對於連續微調，如果提供的 tuned_model_display_name 已設定且與父模型的顯示名稱不同，微調模型會有版本為 1 的新父模型。否則版本 ID 會從父模型中最後一個版本 ID 加 1。例如：`projects/{project}/locations/{location}/models/{model}@{last_version_id + 1}` |
| `endpoint` | `string` 僅供輸出。Endpoint 的資源名稱。格式：`projects/{project}/locations/{location}/endpoints/{endpoint}`。 |
| `checkpoints[]` | `TunedModelCheckpoint` 僅供輸出。與此 TunedModel 相關聯的檢查點。僅在啟用中繼檢查點的微調工作才會填入此欄位。 |

## TunedModelCheckpoint

微調工作之微調模型的 TunedModelCheckpoint。

| Fields ||
|---|---|
| `checkpoint_id` | `string` 檢查點的 ID。 |
| `epoch` | `int64` 檢查點的 epoch。 |
| `step` | `int64` 檢查點的 step。 |
| `endpoint` | `string` 檢查點部署至的 Endpoint 資源名稱。格式：`projects/{project}/locations/{location}/endpoints/{endpoint}`。 |

## TunedModelRef

用於舊版模型移轉的 TunedModel 參照。

| Fields ||
|---|---|
| Union field `tuned_model_ref`。模型的微調模型參照。 `tuned_model_ref` 只能是下列其中之一： ||
| `tuned_model` | `string` 支援從模型登錄遷移。 |
| `tuning_job` | `string` 支援從微調工作清單頁面移轉，從 gemini-1.0-pro-002 移轉至 1.5 以上版本。 |
| `pipeline_job` | `string` 支援從微調工作清單頁面移轉，從 bison 模型移轉至 gemini 模型。 |

## TuningDataStats

`TuningJob` 的微調資料統計值。

| Fields ||
|---|---|
| Union field `tuning_data_stats`。`tuning_data_stats` 只能是下列其中之一： ||
| `supervised_tuning_data_stats` | `SupervisedTuningDataStats` SFT 微調資料統計資料。 |

## TuningJob

代表使用 Google 自有模型執行的 TuningJob。

| Fields ||
|---|---|
| `name` | `string` 僅供輸出。識別碼。TuningJob 的資源名稱。格式：`projects/{project}/locations/{location}/tuningJobs/{tuning_job}` |
| `tuned_model_display_name` | `string` 選填。 `TunedModel` 的顯示名稱。 名稱長度上限為 128 個字元，可由任何 UTF-8 字元組成。 對於連續調校，tuned_model_display_name 預設會使用與調校前模型相同的顯示名稱。 若提供新的顯示名稱，調校作業會建立新模型，而不是新版本。 |
| `description` | `string` 選填。`TuningJob` 的說明。 |
| `state` | `JobState` 僅供輸出。作業的詳細狀態。 |
| `create_time` | `Timestamp` 僅供輸出。 `TuningJob` 建立時的時間。 |
| `start_time` | `Timestamp` 僅供輸出。 `TuningJob` 首次進入 `JOB_STATE_RUNNING` 狀態的時間。 |
| `end_time` | `Timestamp` 僅供輸出。 TuningJob 進入下列任一 `JobStates` 的時間：`JOB_STATE_SUCCEEDED`、`JOB_STATE_FAILED`、`JOB_STATE_CANCELLED`、`JOB_STATE_EXPIRED`。 |
| `update_time` | `Timestamp` 僅供輸出。 `TuningJob` 最近更新時的時間。 |
| `error` | `Status` 僅供輸出。只有在作業狀態為 `JOB_STATE_FAILED` 或 `JOB_STATE_CANCELLED` 時才會填入。 |
| `labels` | `map<string, string>` 選填。 帶有使用者定義中繼資料的標籤，用來組織 `TuningJob` 及所產生的資源，例如 `Model` 和 `Endpoint`。 標籤鍵與值不得超過 64 個字元（Unicode 碼點），且只能包含小寫字母、數字、底線與連字號。 允許使用國際字元。 如需更多資訊與標籤範例，請參閱 <https://goo.gl/xmQnxf>。 |
| `experiment` | `string` 僅供輸出。與此 `TuningJob` 相關聯的 Experiment。 |
| `gcs_metrics_uri` | `string` 僅供輸出。與此 `TuningJob` 相關聯的 Cloud Storage 指標 URI。 |
| `tuned_model` | `TunedModel` 僅供輸出。與此 `TuningJob` 相關聯的微調模型資源。 |
| `tuning_data_stats` | `TuningDataStats` 僅供輸出。與此 `TuningJob` 相關聯的微調資料統計資料。 |
| `encryption_spec` | `EncryptionSpec` TuningJob 的客戶管理加密金鑰選項。若設定此項，TuningJob 建立的所有資源都會使用提供的加密金鑰加密。 |
| `service_account` | `string` tuningJob 工作負載執行時所使用的服務帳戶。如果未指定，將使用專案中的 Agent Platform Secure Fine-Tuned Service Agent。詳情請參閱 <https://cloud.google.com/iam/docs/service-agents#vertex-ai-secure-fine-tuning-service-agent> 啟動管道的使用者必須具備此服務帳戶的 `iam.serviceAccounts.actAs` 權限。 |
| `evaluate_dataset_runs[]` | `EvaluateDatasetRun` 僅供輸出。微調工作的評估執行。 |
| Union field `source_model`。`source_model` 只能是下列其中之一： ||
| `base_model` | `string` 正在微調的基礎模型。請參閱 [Supported models](https://cloud.google.com/vertex-ai/generative-ai/docs/model-reference/tuning#supported_models)。 |
| `pre_tuned_model` | `PreTunedModel` 用於連續微調的預先微調模型。 |
| Union field `tuning_spec`。`tuning_spec` 只能是下列其中之一： ||
| `supervised_tuning_spec` | `SupervisedTuningSpec` Supervised Fine Tuning 的微調規格。 |

## Type

Type 包含 OpenAPI 資料類型的清單，定義請參閱 <https://swagger.io/docs/specification/data-models/data-types/>

| Enums ||
|---|---|
| `TYPE_UNSPECIFIED` | 未指定，不應使用。 |
| `STRING` | OpenAPI 字串類型 |
| `NUMBER` | OpenAPI 數字類型 |
| `INTEGER` | OpenAPI 整數類型 |
| `BOOLEAN` | OpenAPI 布林值類型 |
| `ARRAY` | OpenAPI 陣列類型 |
| `OBJECT` | OpenAPI 物件類型 |
| `NULL` | Null 類型 |

## UndeployIndexOperationMetadata

`IndexEndpointService.UndeployIndex` 的執行階段作業資訊。

| Fields ||
|---|---|
| `generic_metadata` | `GenericOperationMetadata` 作業的一般資訊。 |

## UndeployIndexRequest

`IndexEndpointService.UndeployIndex` 的請求訊息。

| Fields ||
|---|---|
| `index_endpoint` | `string` 必填。 要從中取消部署 Index 的 IndexEndpoint 資源名稱。 格式：`projects/{project}/locations/{location}/indexEndpoints/{index_endpoint}` |
| `deployed_index_id` | `string` 必填。 要從 IndexEndpoint 取消部署的 DeployedIndex ID。 |

## UndeployIndexResponse

此類型沒有欄位。
`IndexEndpointService.UndeployIndex` 的回應訊息。

## UndeployModelOperationMetadata

`EndpointService.UndeployModel` 的執行階段作業資訊。

| Fields ||
|---|---|
| `generic_metadata` | `GenericOperationMetadata` 作業的一般資訊。 |

## UndeployModelRequest

`EndpointService.UndeployModel` 的請求訊息。

| Fields ||
|---|---|
| `endpoint` | `string` 必填。要從中取消部署 Model 的 Endpoint 資源名稱。格式：`projects/{project}/locations/{location}/endpoints/{endpoint}` |
| `deployed_model_id` | `string` 必填。 要從端點取消部署的 DeployedModel ID。 |
| `traffic_split` | `map<string, int32>` 若提供此欄位，端點的 `traffic_split` 將會被它覆寫。 若正在從端點取消部署最後一個 DeployedModel，則此呼叫傳回時，\[Endpoint.traffic_split\] 一律會是空的。 DeployedModel 只有在執行此方法時未獲指派任何流量，或此欄位取消指派任何給它的流量時，才會成功取消部署。 |

## UndeployModelResponse

此類型沒有欄位。
`EndpointService.UndeployModel` 的回應訊息。

## UnmanagedContainerModel

包含執行批次預測所需的模型資訊，無須完整匯入模型。

| Fields ||
|---|---|
| `artifact_uri` | `string` 包含 Model 構件及其任何支援檔案的目錄路徑。 |
| `predict_schemata` | `PredictSchemata` 包含 Model 預測與解釋所用的結構描述 |
| `container_spec` | `ModelContainerSpec` 僅供輸入。部署此 Model 時要使用的容器規格。 |

## UpdateArtifactRequest

`MetadataService.UpdateArtifact` 的請求訊息。

| Fields ||
|---|---|
| `artifact` | `Artifact` 必填。 包含更新的 Artifact。 Artifact 的 `Artifact.name` 欄位用於識別要更新的 Artifact。 格式：`projects/{project}/locations/{location}/metadataStores/{metadatastore}/artifacts/{artifact}` |
| `update_mask` | `FieldMask` 選填。指出應更新哪些欄位的 FieldMask。 |
| `allow_missing` | `bool` 若設為 true，且找不到 `Artifact`，則會建立新的 `Artifact`。 |

## UpdateCachedContentRequest

`GenAiCacheService.UpdateCachedContent` 的請求訊息。 只能更新 expire_time 或 ttl。

| Fields ||
|---|---|
| `cached_content` | `CachedContent` 必填。 要更新的快取內容 |
| `update_mask` | `FieldMask` 必填。要更新的欄位清單。 |

## UpdateContextRequest

`MetadataService.UpdateContext` 的請求訊息。

| Fields ||
|---|---|
| `context` | `Context` 必填。 包含更新的 Context。 Context 的 `Context.name` 欄位用於識別要更新的 Context。 格式：`projects/{project}/locations/{location}/metadataStores/{metadatastore}/contexts/{context}` |
| `update_mask` | `FieldMask` 選填。指出應更新哪些欄位的 FieldMask。 |
| `allow_missing` | `bool` 若設為 true，且找不到 `Context`，則會建立新的 `Context`。 |

## UpdateDatasetRequest

`DatasetService.UpdateDataset` 的請求訊息。

| Fields ||
|---|---|
| `dataset` | `Dataset` 必填。要取代伺服器上資源的 Dataset。 |
| `update_mask` | `FieldMask` 必填。 更新遮罩會套用至資源。 關於 `FieldMask` 的定義，請參閱 `google.protobuf.FieldMask`。 可更新欄位：- `display_name` - `description` - `labels` |

## UpdateDatasetVersionRequest

`DatasetService.UpdateDatasetVersion` 的請求訊息。

| Fields ||
|---|---|
| `dataset_version` | `DatasetVersion` 必填。 在伺服器上取代該資源的 DatasetVersion。 |
| `update_mask` | `FieldMask` 必填。 更新遮罩會套用至資源。 關於 `FieldMask` 的定義，請參閱 `google.protobuf.FieldMask`。 可更新欄位：- `display_name` |

## UpdateDeploymentResourcePoolOperationMetadata

UpdateDeploymentResourcePool 方法的執行階段作業資訊。

| Fields ||
|---|---|
| `generic_metadata` | `GenericOperationMetadata` 作業的一般資訊。 |

## UpdateDeploymentResourcePoolRequest

UpdateDeploymentResourcePool 方法的請求訊息。

| Fields ||
|---|---|
| `deployment_resource_pool` | `DeploymentResourcePool` 必填。 要更新的 DeploymentResourcePool。 DeploymentResourcePool 的 `name` 欄位用於識別要更新的 DeploymentResourcePool。 格式：`projects/{project}/locations/{location}/deploymentResourcePools/{deployment_resource_pool}` |
| `update_mask` | `FieldMask` 必填。要更新的欄位清單。 |

## UpdateEndpointLongRunningRequest

`EndpointService.UpdateEndpointLongRunning` 的請求訊息。

| Fields ||
|---|---|
| `endpoint` | `Endpoint` 必填。 在伺服器上取代該資源的端點。 目前我們僅支援更新 `client_connection_config` 欄位，其他所有欄位的更新都會遭到封鎖。 |

## UpdateEndpointOperationMetadata

`EndpointService.UpdateEndpointLongRunning` 的執行階段作業資訊。

| Fields ||
|---|---|
| `generic_metadata` | `GenericOperationMetadata` 作業的一般資訊。 |

## UpdateEndpointRequest

`EndpointService.UpdateEndpoint` 的請求訊息。

| Fields ||
|---|---|
| `endpoint` | `Endpoint` 必填。取代伺服器上資源的 Endpoint。 |
| `update_mask` | `FieldMask` 必填。 更新遮罩會套用至資源。 請參閱 `google.protobuf.FieldMask`。 |

## UpdateEntityTypeRequest

`FeaturestoreService.UpdateEntityType` 的請求訊息。

| Fields ||
|---|---|
| `entity_type` | `EntityType` 必填。 EntityType 的 `name` 欄位用來識別要更新的 EntityType。 格式：`projects/{project}/locations/{location}/featurestores/{featurestore}/entityTypes/{entity_type}` |
| `update_mask` | `FieldMask` 欄位遮罩用於指定更新時要覆寫 EntityType 資源中的哪些欄位。 update_mask 中指定的欄位是相對於資源，而非完整的請求。 欄位若位於遮罩中，就會被覆寫。 若使用者未提供遮罩，則只會覆寫請求中存在的非空欄位。 將 update_mask 設為 `*`，以覆寫所有欄位。 可更新欄位： - `description` - `labels` - `monitoring_config.snapshot_analysis.disabled` - `monitoring_config.snapshot_analysis.monitoring_interval_days` - `monitoring_config.snapshot_analysis.staleness_days` - `monitoring_config.import_features_analysis.state` - `monitoring_config.import_features_analysis.anomaly_detection_baseline` - `monitoring_config.numerical_threshold_config.value` - `monitoring_config.categorical_threshold_config.value` - `offline_storage_ttl_days` |

## UpdateExecutionRequest

`MetadataService.UpdateExecution` 的請求訊息。

| Fields ||
|---|---|
| `execution` | `Execution` 必填。 包含更新內容的 Execution。 Execution 的 `Execution.name` 欄位用來識別要更新的 Execution。 格式：`projects/{project}/locations/{location}/metadataStores/{metadatastore}/executions/{execution}` |
| `update_mask` | `FieldMask` 選填。指出應更新哪些欄位的 FieldMask。 |
| `allow_missing` | `bool` 若設為 true，且找不到 `Execution`，則會建立新的 `Execution`。 |

## UpdateExplanationDatasetOperationMetadata

`ModelService.UpdateExplanationDataset` 的執行階段作業資訊。

| Fields ||
|---|---|
| `generic_metadata` | `GenericOperationMetadata` 作業中繼資料的共通部分。 |

## UpdateExplanationDatasetRequest

`ModelService.UpdateExplanationDataset` 的請求訊息。

| Fields ||
|---|---|
| `model` | `string` 必填。要更新的模型的資源名稱。格式：`projects/{project}/locations/{location}/models/{model}` |
| `examples` | `Examples` 包含資料集位置的範例設定。 |

## UpdateExplanationDatasetResponse

此類型沒有欄位。
`ModelService.UpdateExplanationDataset` 作業的回應訊息。

## UpdateFeatureGroupOperationMetadata

執行更新 FeatureGroup 的作業詳細資訊。

| Fields ||
|---|---|
| `generic_metadata` | `GenericOperationMetadata` FeatureGroup 的作業中繼資料。 |

## UpdateFeatureGroupRequest

`FeatureRegistryService.UpdateFeatureGroup` 的請求訊息。

| Fields ||
|---|---|
| `feature_group` | `FeatureGroup` 必填。 FeatureGroup 的 `name` 欄位用來識別要更新的 FeatureGroup。 格式：`projects/{project}/locations/{location}/featureGroups/{feature_group}` |
| `update_mask` | `FieldMask` 欄位遮罩用於指定更新時要覆寫 FeatureGroup 資源中的哪些欄位。 update_mask 中指定的欄位是相對於資源，而非完整的請求。 欄位若位於遮罩中，就會被覆寫。 若使用者未提供遮罩，則只會覆寫請求中存在的非空欄位。 將 update_mask 設為 `*`，以覆寫所有欄位。 可更新欄位： - `labels` - `description` - `big_query` - `big_query.entity_id_columns` - `service_agent_type` |

## UpdateFeatureOnlineStoreOperationMetadata

執行更新 FeatureOnlineStore 的作業詳細資訊。

| Fields ||
|---|---|
| `generic_metadata` | `GenericOperationMetadata` FeatureOnlineStore 的作業中繼資料。 |

## UpdateFeatureOnlineStoreRequest

`FeatureOnlineStoreAdminService.UpdateFeatureOnlineStore` 的請求訊息。

| Fields ||
|---|---|
| `feature_online_store` | `FeatureOnlineStore` 必填。 FeatureOnlineStore 的 `name` 欄位用來識別要更新的 FeatureOnlineStore。 格式：`projects/{project}/locations/{location}/featureOnlineStores/{feature_online_store}` |
| `update_mask` | `FieldMask` 欄位遮罩用於指定更新時要覆寫 FeatureOnlineStore 資源中的哪些欄位。 update_mask 中指定的欄位是相對於資源，而非完整的請求。 欄位若位於遮罩中，就會被覆寫。 若使用者未提供遮罩，則只會覆寫請求中存在的非空欄位。 將 update_mask 設為 `*`，以覆寫所有欄位。 可更新欄位： - `labels` - `description` - `bigtable` - `bigtable.auto_scaling` - `bigtable.enable_multi_region_replica` |

## UpdateFeatureOperationMetadata

執行更新特徵之作業的詳細資料。

| Fields ||
|---|---|
| `generic_metadata` | `GenericOperationMetadata` Feature 更新的作業中繼資料。 |

## UpdateFeatureRequest

`FeaturestoreService.UpdateFeature` 的請求訊息。 `FeatureRegistryService.UpdateFeature` 的請求訊息。

| Fields ||
|---|---|
| `feature` | `Feature` 必填。 Feature 的 `name` 欄位用來識別要更新的 Feature。 格式：`projects/{project}/locations/{location}/featurestores/{featurestore}/entityTypes/{entity_type}/features/{feature}` `projects/{project}/locations/{location}/featureGroups/{feature_group}/features/{feature}` |
| `update_mask` | `FieldMask` 欄位遮罩用於指定更新時要覆寫 Features 資源中的哪些欄位。 update_mask 中指定的欄位是相對於資源，而非完整的請求。 欄位若位於遮罩中，就會被覆寫。 若使用者未提供遮罩，則只會覆寫請求中存在的非空欄位。 將 update_mask 設為 `*`，以覆寫所有欄位。 可更新欄位： - `description` - `labels` - `disable_monitoring`（FeatureRegistryService Feature 不支援） - `point_of_contact`（FeaturestoreService FeatureStore 不支援） |

## UpdateFeatureViewOperationMetadata

執行更新 FeatureView 的作業詳細資訊。

| Fields ||
|---|---|
| `generic_metadata` | `GenericOperationMetadata` 更新 FeatureView 的作業中繼資料。 |

## UpdateFeatureViewRequest

`FeatureOnlineStoreAdminService.UpdateFeatureView` 的請求訊息。

| Fields ||
|---|---|
| `feature_view` | `FeatureView` 必填。 FeatureView 的 `name` 欄位用來識別要更新的 FeatureView。 格式：`projects/{project}/locations/{location}/featureOnlineStores/{feature_online_store}/featureViews/{feature_view}` |
| `update_mask` | `FieldMask` 欄位遮罩用於指定更新時要覆寫 FeatureView 資源中的哪些欄位。 update_mask 中指定的欄位是相對於資源，而非完整的請求。 欄位若位於遮罩中，就會被覆寫。 若使用者未提供遮罩，則只會覆寫請求中存在的非空欄位。 將 update_mask 設為 `*`，以覆寫所有欄位。 可更新欄位： - `labels` - `service_agent_type` - `big_query_source` - `big_query_source.uri` - `big_query_source.entity_id_columns` - `feature_registry_source` - `feature_registry_source.feature_groups` - `sync_config` - `sync_config.cron` - `optimized_config.automatic_resources` |

## UpdateFeaturestoreOperationMetadata

執行更新 Featurestore 的作業詳細資訊。

| Fields ||
|---|---|
| `generic_metadata` | `GenericOperationMetadata` Featurestore 的作業中繼資料。 |

## UpdateFeaturestoreRequest

`FeaturestoreService.UpdateFeaturestore` 的請求訊息。

| Fields ||
|---|---|
| `featurestore` | `Featurestore` 必填。 Featurestore 的 `name` 欄位用來識別要更新的 Featurestore。 格式：`projects/{project}/locations/{location}/featurestores/{featurestore}` |
| `update_mask` | `FieldMask` 欄位遮罩用於指定更新時要覆寫 Featurestore 資源中的哪些欄位。 update_mask 中指定的欄位是相對於資源，而非完整的請求。 欄位若位於遮罩中，就會被覆寫。 若使用者未提供遮罩，則只會覆寫請求中存在的非空欄位。 將 update_mask 設為 `*`，以覆寫所有欄位。 可更新欄位： - `labels` - `online_serving_config.fixed_node_count` - `online_serving_config.scaling` - `online_storage_ttl_days` |

## UpdateIndexEndpointRequest

`IndexEndpointService.UpdateIndexEndpoint` 的請求訊息。

| Fields ||
|---|---|
| `index_endpoint` | `IndexEndpoint` 必填。 會取代伺服器上資源的 IndexEndpoint。 |
| `update_mask` | `FieldMask` 必填。 更新遮罩會套用至資源。 請參閱 `google.protobuf.FieldMask`。 |

## UpdateIndexOperationMetadata

`IndexService.UpdateIndex` 的執行階段作業資訊。

| Fields ||
|---|---|
| `generic_metadata` | `GenericOperationMetadata` 作業的一般資訊。 |
| `nearest_neighbor_search_operation_metadata` | `NearestNeighborSearchOperationMetadata` 與 Matching Engine 索引作業相關的作業中繼資料。 |

## UpdateIndexRequest

`IndexService.UpdateIndex` 的請求訊息。

| Fields ||
|---|---|
| `index` | `Index` 必填。 會更新伺服器上資源的 Index。 |
| `update_mask` | `FieldMask` 更新遮罩會套用至資源。 關於 `FieldMask` 的定義，請參閱 `google.protobuf.FieldMask`。 |

## UpdateModelDeploymentMonitoringJobOperationMetadata

`JobService.UpdateModelDeploymentMonitoringJob` 的執行階段作業資訊。

| Fields ||
|---|---|
| `generic_metadata` | `GenericOperationMetadata` 作業的一般資訊。 |

## UpdateModelDeploymentMonitoringJobRequest

`JobService.UpdateModelDeploymentMonitoringJob` 的請求訊息。

| Fields ||
|---|---|
| `model_deployment_monitoring_job` | `ModelDeploymentMonitoringJob` 必填。 會取代伺服器上資源的模型監控設定。 |
| `update_mask` | `FieldMask` 必填。 更新遮罩用於指定更新時要覆寫 ModelDeploymentMonitoringJob 資源中的哪些欄位。 update_mask 中指定的欄位是相對於資源，而非完整的請求。 欄位若位於遮罩中，就會被覆寫。 若使用者未提供遮罩，則只會覆寫請求中存在的非空欄位。 將 update_mask 設為 `*`，以覆寫所有欄位。 對於目標設定，使用者可以為 model_deployment_monitoring_objective_configs 提供更新遮罩，或提供其任何巢狀欄位的組合，例如：model_deployment_monitoring_objective_configs.objective_config.training_dataset。 可更新欄位： - `display_name` - `model_deployment_monitoring_schedule_config` - `model_monitoring_alert_config` - `logging_sampling_strategy` - `labels` - `log_ttl` - `enable_monitoring_pipeline_logs` . and - `model_deployment_monitoring_objective_configs` . or - `model_deployment_monitoring_objective_configs.objective_config.training_dataset` - `model_deployment_monitoring_objective_configs.objective_config.training_prediction_skew_detection_config` - `model_deployment_monitoring_objective_configs.objective_config.prediction_drift_detection_config` |

## UpdateModelRequest

`ModelService.UpdateModel` 的請求訊息。

| Fields ||
|---|---|
| `model` | `Model` 必填。取代伺服器上資源的 Model。啟用 Model Versioning 時，會使用 model.name 判斷要更新模型或模型版本。1. model.name 帶有 @ 值，例如 models/123@1，表示針對特定版本的更新。2. model.name 未帶 @ 值，例如 models/123，表示模型更新。3. model.name 帶有 @-，例如 models/123@-，表示模型更新。4. 支援的模型欄位：display_name、description；支援的版本專屬欄位：version_description。兩種情境皆支援標籤。傳回模型時，模型標籤與版本標籤會合併。更新標籤時，若請求是針對模型專屬更新，則更新模型標籤；否則更新版本標籤。5. 模型名稱或模型版本名稱欄位更新不符時，會造成前置條件錯誤。6. 一次請求無法同時更新模型與版本欄位，必須分開更新。 |
| `update_mask` | `FieldMask` 必填。 更新遮罩會套用至資源。 關於 `FieldMask` 的定義，請參閱 `google.protobuf.FieldMask`。 |

## UpdateNotebookRuntimeTemplateRequest

`NotebookService.UpdateNotebookRuntimeTemplate` 的請求訊息。

| Fields ||
|---|---|
| `notebook_runtime_template` | `NotebookRuntimeTemplate` 必填。要更新的 NotebookRuntimeTemplate。 |
| `update_mask` | `FieldMask` 必填。 更新遮罩會套用至資源。 關於 `FieldMask` 的定義，請參閱 `google.protobuf.FieldMask`。 輸入格式：`{paths: "${updated_field}"}` 可更新欄位： - `encryption_spec.kms_key_name` - `display_name` - `software_config.post_startup_script_config.post_startup_script` - `software_config.post_startup_script_config.post_startup_script_url` - `software_config.post_startup_script_config.post_startup_script_behavior` - `software_config.env` - `software_config.colab_image.release_name` - `software_config.custom_container_config.image_uri` |

## UpdatePersistentResourceOperationMetadata

執行更新 PersistentResource 的作業詳細資訊。

| Fields ||
|---|---|
| `generic_metadata` | `GenericOperationMetadata` PersistentResource 的作業中繼資料。 |
| `progress_message` | `string` 更新 LRO 的進度訊息。 |

## UpdatePersistentResourceRequest

UpdatePersistentResource 方法的請求訊息。

| Fields ||
|---|---|
| `persistent_resource` | `PersistentResource` 必填。 要更新的 PersistentResource。 PersistentResource 的 `name` 欄位用來識別要更新的 PersistentResource。 格式：`projects/{project}/locations/{location}/persistentResources/{persistent_resource}` |
| `update_mask` | `FieldMask` 必填。指定更新方法要在 PersistentResource 中覆寫的欄位。 |

## UpdateRagCorpusOperationMetadata

`VertexRagDataService.UpdateRagCorpus` 的執行階段作業資訊。

| Fields ||
|---|---|
| `generic_metadata` | `GenericOperationMetadata` 作業的一般資訊。 |

## UpdateRagCorpusRequest

`VertexRagDataService.UpdateRagCorpus` 的請求訊息。

| Fields ||
|---|---|
| `rag_corpus` | `RagCorpus` 必填。 會取代伺服器上資源的 RagCorpus。 |

## UpdateRagEngineConfigOperationMetadata

`VertexRagDataService.UpdateRagEngineConfig` 的執行階段作業資訊。

| Fields ||
|---|---|
| `generic_metadata` | `GenericOperationMetadata` 作業的一般資訊。 |

## UpdateRagEngineConfigRequest

`VertexRagDataService.UpdateRagEngineConfig` 的請求訊息。

| Fields ||
|---|---|
| `rag_engine_config` | `RagEngineConfig` 必填。 更新後的 RagEngineConfig。 注意：將 RagManagedDb 的 ComputeTier 降級，可能會在作業完全完成前暫時增加請求延遲。 |

## UpdateReasoningEngineOperationMetadata

`ReasoningEngineService.UpdateReasoningEngine` 作業的詳細資料。

| Fields ||
|---|---|
| `generic_metadata` | `GenericOperationMetadata` 作業中繼資料的共通部分。 |

## UpdateReasoningEngineRequest

`ReasoningEngineService.UpdateReasoningEngine` 的請求訊息。

| Fields ||
|---|---|
| `reasoning_engine` | `ReasoningEngine` 必填。 會取代伺服器上資源的 ReasoningEngine。 |
| `update_mask` | `FieldMask` 選填。指定要更新哪些欄位的遮罩。 |

## UpdateScheduleRequest

`ScheduleService.UpdateSchedule` 的請求訊息。

| Fields ||
|---|---|
| `schedule` | `Schedule` 必填。要取代伺服器上資源的 Schedule。將套用下列限制：- 無法變更已排程的請求類型。- 非空的欄位無法取消設定。- 若指定 output_only 欄位，將會忽略。 |
| `update_mask` | `FieldMask` 必填。 更新遮罩會套用至資源。 請參閱 `google.protobuf.FieldMask`。 |

## UpdateSemanticGovernancePolicyEngineOperationMetadata

`SemanticGovernancePolicyEngineService.UpdateSemanticGovernancePolicyEngine` 作業的詳細資料。

| Fields ||
|---|---|
| `generic_metadata` | `GenericOperationMetadata` 作業中繼資料的共通部分。 |
| `progress_message` | `string` 僅供輸出。 作業的細部進度訊息。 |

## UpdateSemanticGovernancePolicyEngineRequest

UpdateSemanticGovernancePolicyEngine 的請求訊息。

| Fields ||
|---|---|
| `semantic_governance_policy_engine` | `SemanticGovernancePolicyEngine` 必填。 要更新的 SemanticGovernancePolicyEngine 資源。 semantic_governance_policy_engine 的 name 欄位必須採用 `projects/{project}/locations/{location}/semanticGovernancePolicyEngine` 的形式。 |
| `update_mask` | `FieldMask` 選填。 指定更新時要覆寫 SemanticGovernancePolicyEngine 資源中的哪些欄位。 update_mask 中指定的欄位是相對於資源本身。 若未提供 update_mask，則會覆寫所有欄位。 |

## UpdateSemanticGovernancePolicyOperationMetadata

`SemanticGovernancePolicyService.UpdateSemanticGovernancePolicy` 的執行階段作業中繼資料。

| Fields ||
|---|---|
| `generic_metadata` | `GenericOperationMetadata` 作業中繼資料的共通部分。 |

## UpdateSemanticGovernancePolicyRequest

SemanticGovernancePolicyService.UpdateSemanticGovernancePolicy 的請求訊息。

| Fields ||
|---|---|
| `semantic_governance_policy` | `SemanticGovernancePolicy` 必填。 要更新的 SemanticGovernancePolicy。 SemanticGovernancePolicy 的 `name` 欄位用來識別要更新的 SemanticGovernancePolicy。 格式：`projects/{project}/locations/{location}/semanticGovernancePolicies/{semantic_governance_policy}` |
| `update_mask` | `FieldMask` 選填。`update_mask` 用於指定更新時要覆寫 SemanticGovernancePolicy 資源中的哪些欄位。 `update_mask` 中指定的欄位是相對於資源，而不是完整請求。 欄位若位於遮罩中，就會被覆寫。 若未提供遮罩，則請求訊息中所有已填入的欄位都會被覆寫。 將 `update_mask` 設為 `*`，以覆寫所有欄位。 |

## UpdateServingProfileRequest

`ServingProfileService.UpdateServingProfile` 的請求訊息。

| Fields ||
|---|---|
| `serving_profile` | `ServingProfile` 必填。 會取代伺服器上資源的 ServingProfile。 |
| `update_mask` | `FieldMask` 選填。要更新的欄位清單；請參閱 <https://developers.google.com/protocol-buffers/docs/reference/google.protobuf#fieldmask>。若省略，則會更新所有已填入（非空白）的可變欄位；若設為 `["*"]`，則會完整取代所有可變欄位（未填入的值會被清除）。 |

## UpdateSessionRequest

`SessionService.UpdateSession` 的請求訊息。

| Fields ||
|---|---|
| `session` | `Session` 必填。 要更新的工作階段。 格式：`projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}/sessions/{session}` |
| `update_mask` | `FieldMask` 選填。欄位遮罩用於控制要更新的欄位。若未提供遮罩，系統會更新所有欄位。 |

## UpdateSpecialistPoolOperationMetadata

`SpecialistPoolService.UpdateSpecialistPool` 的執行階段作業中繼資料。

| Fields ||
|---|---|
| `specialist_pool` | `string` 僅供輸出。 要將專員加入其中的 SpecialistPool 名稱。 格式：`projects/{project_id}/locations/{location_id}/specialistPools/{specialist_pool}` |
| `generic_metadata` | `GenericOperationMetadata` 作業的一般資訊。 |

## UpdateSpecialistPoolRequest

`SpecialistPoolService.UpdateSpecialistPool` 的請求訊息。

| Fields ||
|---|---|
| `specialist_pool` | `SpecialistPool` 必填。 會取代伺服器上資源的 SpecialistPool。 |
| `update_mask` | `FieldMask` 必填。更新遮罩會套用至此資源。 |

## UpdateTensorboardExperimentRequest

`TensorboardService.UpdateTensorboardExperiment` 的請求訊息。

| Fields ||
|---|---|
| `update_mask` | `FieldMask` 必填。 欄位遮罩用於指定更新時要覆寫 TensorboardExperiment 資源中的哪些欄位。 update_mask 中指定的欄位是相對於資源，而非完整的請求。 欄位若位於遮罩中，就會被覆寫。 若使用者未提供遮罩，則在指定新值時會覆寫所有欄位。 |
| `tensorboard_experiment` | `TensorboardExperiment` 必填。 TensorboardExperiment 的 `name` 欄位用來識別要更新的 TensorboardExperiment。 格式：`projects/{project}/locations/{location}/tensorboards/{tensorboard}/experiments/{experiment}` |

## UpdateTensorboardOperationMetadata

執行 Tensorboard 更新作業的詳細資訊。

| Fields ||
|---|---|
| `generic_metadata` | `GenericOperationMetadata` Tensorboard 的作業中繼資料。 |

## UpdateTensorboardRequest

`TensorboardService.UpdateTensorboard` 的請求訊息。

| Fields ||
|---|---|
| `update_mask` | `FieldMask` 必填。 欄位遮罩用於指定更新時要覆寫 Tensorboard 資源中的哪些欄位。 update_mask 中指定的欄位是相對於資源，而非完整的請求。 欄位若位於遮罩中，就會被覆寫。 若使用者未提供遮罩，則在指定新值時會覆寫所有欄位。 |
| `tensorboard` | `Tensorboard` 必填。 Tensorboard 的 `name` 欄位用來識別要更新的 Tensorboard。 格式：`projects/{project}/locations/{location}/tensorboards/{tensorboard}` |

## UpdateTensorboardRunRequest

`TensorboardService.UpdateTensorboardRun` 的請求訊息。

| Fields ||
|---|---|
| `update_mask` | `FieldMask` 必填。 欄位遮罩用於指定更新時要覆寫 TensorboardRun 資源中的哪些欄位。 update_mask 中指定的欄位是相對於資源，而非完整的請求。 欄位若位於遮罩中，就會被覆寫。 若使用者未提供遮罩，則在指定新值時會覆寫所有欄位。 |
| `tensorboard_run` | `TensorboardRun` 必填。 TensorboardRun 的 `name` 欄位用來識別要更新的 TensorboardRun。 格式：`projects/{project}/locations/{location}/tensorboards/{tensorboard}/experiments/{experiment}/runs/{run}` |

## UpdateTensorboardTimeSeriesRequest

`TensorboardService.UpdateTensorboardTimeSeries` 的請求訊息。

| Fields ||
|---|---|
| `update_mask` | `FieldMask` 必填。 欄位遮罩用於指定更新時要覆寫 TensorboardTimeSeries 資源中的哪些欄位。 update_mask 中指定的欄位是相對於資源，而非完整的請求。 欄位若位於遮罩中，就會被覆寫。 若使用者未提供遮罩，則在指定新值時會覆寫所有欄位。 |
| `tensorboard_time_series` | `TensorboardTimeSeries` 必填。 TensorboardTimeSeries 的 `name` 欄位用來識別要更新的 TensorboardTimeSeries。 格式：`projects/{project}/locations/{location}/tensorboards/{tensorboard}/experiments/{experiment}/runs/{run}/timeSeries/{time_series}` |

## UpgradeNotebookRuntimeOperationMetadata

`NotebookService.UpgradeNotebookRuntime` 的中繼資料資訊。

| Fields ||
|---|---|
| `generic_metadata` | `GenericOperationMetadata` 作業的一般資訊。 |
| `progress_message` | `string` 人類可讀的訊息，顯示 NotebookRuntime 的中間進度詳細資訊。 |

## UpgradeNotebookRuntimeRequest

`NotebookService.UpgradeNotebookRuntime` 的請求訊息。

| Fields ||
|---|---|
| `name` | `string` 必填。欲升級的 NotebookRuntime 資源名稱。不檢查名稱是否符合有效的 NotebookRuntime 資源名稱格式；若 Spanner 中沒有此 NotebookRuntime，直接擲出 NotFound 例外。 |

## UpgradeNotebookRuntimeResponse

此類型沒有欄位。
`NotebookService.UpgradeNotebookRuntime` 的回應訊息。

## UploadModelOperationMetadata

`ModelService.UploadModel` 作業的詳細資料。

| Fields ||
|---|---|
| `generic_metadata` | `GenericOperationMetadata` 作業中繼資料的共通部分。 |

## UploadModelRequest

`ModelService.UploadModel` 的請求訊息。

| Fields ||
|---|---|
| `parent` | `string` 必填。要上傳 Model 的 Location 資源名稱。格式：`projects/{project}/locations/{location}` |
| `parent_model` | `string` 選填。要上傳新版本的模型資源名稱。僅在上傳新版本時指定此欄位。 |
| `model_id` | `string` 選填。要用於上傳之 Model 的 ID，此 ID 將成為模型資源名稱的最後一個組成部分。此值最多可為 63 個字元，有效字元為 `[a-z0-9_-]`。第一個字元不得為數字或連字號。 |
| `model` | `Model` 必填。要建立的 Model。 |
| `service_account` | `string` 選填。使用者提供的自訂服務帳戶，用於執行模型上傳。若留空，將使用 [Agent Platform Service Agent](https://cloud.google.com/vertex-ai/docs/general/access-control#service-agents) 存取上傳模型所需的資源。此帳戶必須屬於要上傳模型的目標專案，亦即此請求 `parent` 欄位中指定的專案，且須具備必要的讀取權限（可存取 Google Cloud Storage、Artifact Registry 等）。 |

## UploadModelResponse

`ModelService.UploadModel` 作業的回應訊息。

| Fields ||
|---|---|
| `model` | `string` 已上傳的 Model 資源名稱。格式：`projects/{project}/locations/{location}/models/{model}` |
| `model_version_id` | `string` 僅供輸出。 已上傳模型的版本 ID。 |

## UploadRagFileConfig

上傳 RagFile 的設定。

| Fields ||
|---|---|
| `rag_file_transformation_config` | `RagFileTransformationConfig` 指定 RagFiles 的轉換設定。 |

## UpsertDatapointsRequest

`IndexService.UpsertDatapoints` 的請求訊息

| Fields ||
|---|---|
| `index` | `string` 必填。要更新的 Index 資源名稱。格式：`projects/{project}/locations/{location}/indexes/{index}` |
| `datapoints[]` | `IndexDatapoint` 要建立或更新的資料點清單。 |
| `update_mask` | `FieldMask` 選填。 更新遮罩用於指定更新時要覆寫 datapoints 中的哪些欄位。 update_mask 中指定的欄位是相對於 datapoints 內的每個 IndexDatapoint，而不是完整請求。 可更新欄位： - 使用 `all_restricts` 同時更新 restricts 和 numeric_restricts。 |

## UpsertDatapointsResponse

此類型沒有欄位。
`IndexService.UpsertDatapoints` 的回應訊息

## UrlContext

此類型沒有欄位。
支援 URL 上下文的工具。

## UrlContextMetadata

當模型使用 `url_context` 工具從使用者提供的 URL 取得資訊時所傳回的中繼資料。

| Fields ||
|---|---|
| `url_metadata[]` | `UrlMetadata` 僅供輸出。網址中繼資料清單，工具擷取的每個網址各有一筆。 |

## UrlMetadata

單一網址擷取的中繼資料。

| Fields ||
|---|---|
| `retrieved_url` | `string` 工具擷取的網址。 |
| `url_retrieval_status` | `UrlRetrievalStatus` 網址擷取的狀態。 |

## UrlRetrievalStatus

網址擷取的狀態。

| Enums ||
|---|---|
| `URL_RETRIEVAL_STATUS_UNSPECIFIED` | 預設值。此值未使用。 |
| `URL_RETRIEVAL_STATUS_SUCCESS` | 已成功擷取網址。 |
| `URL_RETRIEVAL_STATUS_ERROR` | 網址擷取失敗。 |

## UsageMetadata

關於內容生成請求與回應的使用量中繼資料。此訊息提供 token 使用量與其他相關指標的詳細明細。

| Fields ||
|---|---|
| `prompt_token_count` | `int32` 提示詞中的 token 總數。這包括請求中提供的任何文字、圖片或其他媒體。當 `cached_content` 設定時，也包括快取內容中的 token 數量。 |
| `candidates_token_count` | `int32` 生成候選回應中的 token 總數。 |
| `total_token_count` | `int32` 整個請求的 token 總數。這是 `prompt_token_count`、`candidates_token_count`、`tool_use_prompt_token_count` 和 `thoughts_token_count` 的總和。 |
| `tool_use_prompt_token_count` | `int32` 僅供輸出。工具執行結果中的 token 數量（若適用），這些結果會作為輸入回傳給模型。 |
| `thoughts_token_count` | `int32` 僅供輸出。屬於模型生成的「思考」輸出部分的 token 數量（若適用）。 |
| `cached_content_token_count` | `int32` 僅供輸出。此請求所用快取內容中的 token 數量。 |
| `prompt_tokens_details[]` | `ModalityTokenCount` 僅供輸出。提示詞中各模態 token 數量的詳細明細。 |
| `cache_tokens_details[]` | `ModalityTokenCount` 僅供輸出。快取內容中各模態 token 數量的詳細明細。 |
| `candidates_tokens_details[]` | `ModalityTokenCount` 僅供輸出。生成候選回應中各模態 token 數量的詳細明細。 |
| `tool_use_prompt_tokens_details[]` | `ModalityTokenCount` 僅供輸出。工具執行結果中各模態 token 數量的詳細明細，這些結果會作為輸入回傳給模型。 |
| `traffic_type` | `TrafficType` 僅供輸出。此請求的流量類型。 |

## TrafficType

處理此請求的流量類型，表示消耗哪種配額。

| Enums ||
|---|---|
| `TRAFFIC_TYPE_UNSPECIFIED` | 未指定的請求流量類型。 |
| `ON_DEMAND` | 隨用隨付流量的類型。 |
| `ON_DEMAND_PRIORITY` | 用於 Priority Pay-As-You-Go 流量的類型。 |
| `ON_DEMAND_FLEX` | 用於 Flex 流量的類型。 |
| `PROVISIONED_THROUGHPUT` | 用於 Provisioned Throughput 流量的類型。 |

## UserActionReference

參照 API 呼叫。 它包含更多關於長時間執行作業，以及由該 API 呼叫所觸發之 Jobs 的資訊。

| Fields ||
|---|---|
| `method` | `string` API RPC 呼叫的方法名稱。 例如，"/google.cloud.aiplatform.{apiVersion}.DatasetService.CreateDataset" |
| Union field `reference`。`reference` 只能是下列其中之一： ||
| `operation` | `string` 適用於會傳回長時間執行作業的 API 呼叫。 長時間執行作業的資源名稱。 格式：`projects/{project}/locations/{location}/operations/{operation}` |
| `data_labeling_job` | `string` 適用於會啟動 LabelingJob 的 API 呼叫。 LabelingJob 的資源名稱。 格式：`projects/{project}/locations/{location}/dataLabelingJobs/{data_labeling_job}` |

## Value

Value 是該欄位的值。

| Fields ||
|---|---|
| Union field `value`。`value` 只能是下列其中之一： ||
| `int_value` | `int64` 整數值。 |
| `double_value` | `double` 雙精度浮點數值。 |
| `string_value` | `string` 字串值。 |

## VertexAISearch

從 Agent Platform Search 資料存放區或引擎擷取資料以進行接地。datastore 與 engine 互斥。請參閱 <https://cloud.google.com/products/agent-builder>

| Fields ||
|---|---|
| `datastore` | `string` 選填。 完整格式的 Agent Platform Search 資料存放區資源 ID。格式：`projects/{project}/locations/{location}/collections/{collection}/dataStores/{dataStore}` |
| `engine` | `string` 選填。 完整格式的 Agent Platform Search 引擎資源 ID。格式：`projects/{project}/locations/{location}/collections/{collection}/engines/{engine}` |
| `max_results` | `int32` 選填。每個查詢要傳回的搜尋結果數量。預設值為 10。允許的最大值為 10。 |
| `filter` | `string` 選填。要傳遞給搜尋 API 的篩選字串。 |
| `data_store_specs[]` | `DataStoreSpec` 定義要搜尋的特定 DataStore 及其設定的規格。僅適用於具有多個資料存放區的引擎。只有在使用 engine 時才應設定。 |

## DataStoreSpec

定義要在搜尋呼叫中篩選的引擎內資料存放區及其設定。如需更多資訊，請參閱 <https://cloud.google.com/generative-ai-app-builder/docs/reference/rpc/google.cloud.discoveryengine.v1#datastorespec>

| Fields ||
|---|---|
| `data_store` | `string` DataStore 的完整資源名稱，例如格式：`projects/{project}/locations/{location}/collections/{collection}/dataStores/{dataStore}` |
| `filter` | `string` 選填。篩選規格，用於篩選 data_store 欄位所指定資料存放區中的文件。如要進一步瞭解篩選，請參閱[篩選](https://cloud.google.com/generative-ai-app-builder/docs/filter-search-metadata) |

## VertexAiSearchConfig

Agent Platform Search 的設定。

| Fields ||
|---|---|
| `serving_config` | `string` Agent Platform Search Serving Config 資源的完整名稱。 例如，`projects/{project}/locations/{location}/collections/{collection}/engines/{engine}/servingConfigs/{serving_config}` 或 `projects/{project}/locations/{location}/collections/{collection}/dataStores/{data_store}/servingConfigs/{serving_config}`。 |

## VertexMultimodalDatasetDestination

Vertex Multimodal 資料集輸出的詳細資料。

| Fields ||
|---|---|
| `bigquery_destination` | `BigQueryDestination` 選填。將為輸出 Multimodal 資料集建立的底層 BigQuery 資料表目的地。若未指定，BigQuery 資料表將建立於預設 BigQuery 資料集中。 |
| `display_name` | `string` 選填。輸出資料集的顯示名稱。 |

## VertexMultimodalDatasetSource

輸入內容的 Vertex Multimodal 資料集。

| Fields ||
|---|---|
| `dataset_name` | `string` 必填。Vertex 資料集的資源名稱。格式：`projects/{project}/locations/{location}/datasets/{dataset}` |

## VertexRagStore

從 Vertex RAG Store 擷取資料以進行接地。

| Fields ||
|---|---|
| `rag_resources[]` | `RagResource` 選填。 RAG 來源的表示法。可用來僅指定語料庫或 RAG 檔案。目前僅支援一個語料庫，或來自同一個語料庫的多個檔案。日後可能會開放支援多個語料庫。 |
| `rag_retrieval_config` | `RagRetrievalConfig` 選填。RAG 查詢的擷取設定。 |
| `similarity_top_k (deprecated)` | `int32` > [!WARNING] > 此項目已淘汰！ 選填。要從選取的語料庫傳回的前 k 個結果數量。 |
| `vector_distance_threshold (deprecated)` | `double` > [!WARNING] > 此項目已淘汰！ 選填。僅傳回向量距離小於臨界值的結果。 |

## RagResource

RAG 資源的定義。

| Fields ||
|---|---|
| `rag_corpus` | `string` 選填。 RagCorpora 資源名稱。格式：`projects/{project}/locations/{location}/ragCorpora/{rag_corpus}` |
| `rag_file_ids[]` | `string` 選填。rag_file_id。檔案應位於 rag_corpus 欄位中設定的同一個 rag_corpus 內。 |

## VideoMetadata

提供影片的中繼資料，包括剪輯的開始與結束偏移量，以及影格率。

| Fields ||
|---|---|
| `start_offset` | `Duration` 選填。影片的開始偏移量。 |
| `end_offset` | `Duration` 選填。影片的結束偏移量。 |
| `fps` | `double` 選填。傳送給模型的影片影格率。如果未指定，預設值為 1.0。有效範圍為 (0.0, 24.0\]。 |

## VideoResponseFormat

影片專屬輸出格式的設定。

| Fields ||
|---|---|
| `delivery` | `DeliveryMode` 選填。產生內容的傳遞模式。 |
| `gcs_uri` | `string` 選填。用來儲存影片輸出的 Google Cloud Storage URI。若 delivery 為 URI，Vertex 會要求提供。 |
| `aspect_ratio` | `AspectRatio` 影片輸出的長寬比。 |
| `resolution` | `string` 選填。影片輸出的解析度。支援的值："360p"、"720p"、"1080p"、"4k"。 |
| `duration` | `Duration` 選填。影片輸出的長度。 |

## AspectRatio

支援的影片輸出長寬比。

| Enums ||
|---|---|
| `ASPECT_RATIO_UNSPECIFIED` | 預設值。此值未使用。 |
| `ASPECT_RATIO_SIXTEEN_BY_NINE` | 16:9 長寬比。 |
| `ASPECT_RATIO_NINE_BY_SIXTEEN` | 9:16 長寬比。 |

## VoiceActivity

語音活動訊號。

| Fields ||
|---|---|
| `type` | `Type` VAD 訊號的類型。 |
| `audio_offset` | `Duration` 僅供輸出。 偵測到語音活動的時間，以音訊時間表示，相對於音訊串流的開始。 |

## Type

VAD 訊號的類型。

| Enums ||
|---|---|
| `TYPE_UNSPECIFIED` | 預設值為 UNSPECIFIED。 |
| `ACTIVITY_START` | 句子開始訊號。 |
| `ACTIVITY_END` | 句子結束訊號。 |

## VoiceConfig

語音的設定。

| Fields ||
|---|---|
| Union field `voice_config`。要使用的說話者設定。 `voice_config` 只能是下列其中之一： ||
| `prebuilt_voice_config` | `PrebuiltVoiceConfig` 預建語音的設定。 |
| `replicated_voice_config` | `ReplicatedVoiceConfig` 選填。複製語音的設定。可讓使用者從音訊樣本複製語音。 |

## WorkerPoolSpec

代表作業中工作站集區的規格。

| Fields ||
|---|---|
| `machine_spec` | `MachineSpec` 選填。不可變更。單一機器的規格。 |
| `replica_count` | `int64` 選填。此工作站集區要使用的工作站複本數量。 |
| `nfs_mounts[]` | `NfsMount` 選填。NFS 掛接規格清單。 |
| `lustre_mounts[]` | `LustreMount` 選填。Lustre 掛接清單。 |
| `disk_spec` | `DiskSpec` 磁碟規格。 |
| Union field `task`。要在此工作站集區中執行的自訂工作。 `task` 只能是下列其中之一： ||
| `container_spec` | `ContainerSpec` 自訂容器任務。 |
| `python_package_spec` | `PythonPackageSpec` Python 套件工作。 |

## WriteFeatureValuesPayload

包含要為特定實體寫入的特徵值。

| Fields ||
|---|---|
| `entity_id` | `string` 必填。 實體的 ID。 |
| `feature_values` | ``map<string, `FeatureValue`>`` 必填。 要寫入的特徵值，從 Feature ID 對應到值。 所有承載資料中最多可寫入 100,000 筆 `feature_values` 項目。 特徵產生時間以日為單位對齊，不得早於五年前（1825 天），也不得晚於未來一年（366 天）。 |

## WriteFeatureValuesRequest

`FeaturestoreOnlineServingService.WriteFeatureValues` 的請求訊息。

| Fields ||
|---|---|
| `entity_type` | `string` 必填。 要寫入之實體所屬 EntityType 的資源名稱。 值格式：`projects/{project}/locations/{location}/featurestores/ {featurestore}/entityTypes/{entityType}`。 例如，對於預測使用者在網站上點擊的機器學習模型，EntityType ID 可以是 `user`。 |
| `payloads[]` | `WriteFeatureValuesPayload` 必填。要寫入的實體。所有 `payloads` 合計最多可寫入 100,000 個特徵值。 |

## WriteFeatureValuesResponse

此類型沒有欄位。
`FeaturestoreOnlineServingService.WriteFeatureValues` 的回應訊息。

## WriteTensorboardExperimentDataRequest

`TensorboardService.WriteTensorboardExperimentData` 的請求訊息。

| Fields ||
|---|---|
| `tensorboard_experiment` | `string` 必填。要寫入資料的 TensorboardExperiment 資源名稱。格式：`projects/{project}/locations/{location}/tensorboards/{tensorboard}/experiments/{experiment}` |
| `write_run_data_requests[]` | `WriteTensorboardRunDataRequest` 必填。包含要寫入的各執行 TensorboardTimeSeries 資料的請求。 |

## WriteTensorboardExperimentDataResponse

此類型沒有欄位。
`TensorboardService.WriteTensorboardExperimentData` 的回應訊息。

## WriteTensorboardRunDataRequest

`TensorboardService.WriteTensorboardRunData` 的請求訊息。

| Fields ||
|---|---|
| `tensorboard_run` | `string` 必填。要寫入資料的 TensorboardRun 資源名稱。格式：`projects/{project}/locations/{location}/tensorboards/{tensorboard}/experiments/{experiment}/runs/{run}` |
| `time_series_data[]` | `TimeSeriesData` 必填。要寫入的 TensorboardTimeSeries 資料。時間序列中的值會依其步驟值建立索引。重複寫入相同步驟會覆寫該步驟的現有值。每次寫入請求的資料點上限為 5000。 |

## WriteTensorboardRunDataResponse

此類型沒有欄位。
`TensorboardService.WriteTensorboardRunData` 的回應訊息。

## XraiAttribution

一種說明方法，會將 Integrated Gradients 歸因重新分配到分割區域，並充分利用模型完全可微分的結構。詳情請參閱此論文：<https://arxiv.org/abs/1906.02825>

僅支援影像模型。

| Fields ||
|---|---|
| `step_count` | `int32` 必填。近似路徑積分的步驟數。建議從 50 開始，並逐漸增加，直到 sum to diff 屬性在期望的誤差範圍內。其值的有效範圍為 \[1, 100\]（包含兩端）。 |
| `smooth_grad_config` | `SmoothGradConfig` SmoothGrad 梯度近似的設定。啟用後，系統會透過平均輸入附近雜訊樣本的梯度來近似梯度。加入雜訊有助於改善計算出的梯度。如要進一步瞭解，請參閱這篇論文：<https://arxiv.org/pdf/1706.03825.pdf> |
| `blur_baseline_config` | `BlurBaselineConfig` XRAI 模糊基準線的設定。啟用後，系統會建立一條從最大程度模糊的圖片到輸入圖片的線性路徑。使用模糊基準線而非零值（黑色圖片）的動機，源自此處說明的 BlurIG 方法：<https://arxiv.org/abs/2004.03383> |