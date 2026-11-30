---
title: "RPC 參考"
original_title: "RPC Reference"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc"
lastmod: "2026-11-03T20:07:38+00:00"
---

Agent Platform API 可讓您管理 Google Cloud 中的 Agent Platform 資源。

## 服務：aiplatform.googleapis.com

建立 RPC 用戶端 Stub 需要服務名稱 `aiplatform.googleapis.com`。

## `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.DataFoundryService`

| Methods ||
|---|---|
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.DataFoundryService.GenerateSyntheticData` `` | 根據描述產生合成（人工）資料 |

## `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.DatasetService`

| Methods ||
|---|---|
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.DatasetService.CreateDataset` `` | 建立資料集。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.DatasetService.CreateDatasetVersion` `` | 從 Dataset 建立版本。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.DatasetService.DeleteDataset` `` | 刪除資料集。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.DatasetService.DeleteDatasetVersion` `` | 刪除 Dataset 版本。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.DatasetService.DeleteSavedQuery` `` | 刪除已儲存的查詢。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.DatasetService.ExportData` `` | 從資料集匯出資料。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.DatasetService.GetAnnotationSpec` `` | 取得 AnnotationSpec |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.DatasetService.GetDataset` `` | 取得資料集。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.DatasetService.GetDatasetVersion` `` | 取得 Dataset 版本。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.DatasetService.ImportData` `` | 將資料匯入資料集。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.DatasetService.ListAnnotations` `` | 列出屬於某個資料項目的註解。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.DatasetService.ListDataItems` `` | 列出資料集中的 DataItem。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.DatasetService.ListDatasetVersions` `` | 列出 Dataset 中的 DatasetVersion。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.DatasetService.ListDatasets` `` | 列出 Location 中的資料集。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.DatasetService.ListSavedQueries` `` | 列出資料集中的已儲存查詢。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.DatasetService.RestoreDatasetVersion` `` | 還原資料集版本。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.DatasetService.SearchDataItems` `` | 搜尋 Dataset 中的 DataItem。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.DatasetService.UpdateDataset` `` | 更新 Dataset。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.DatasetService.UpdateDatasetVersion` `` | 更新 DatasetVersion。 |

## `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.DeploymentResourcePoolService`

| Methods ||
|---|---|
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.DeploymentResourcePoolService.CreateDeploymentResourcePool` `` | 建立 DeploymentResourcePool。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.DeploymentResourcePoolService.DeleteDeploymentResourcePool` `` | 刪除 DeploymentResourcePool。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.DeploymentResourcePoolService.GetDeploymentResourcePool` `` | 取得 DeploymentResourcePool。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.DeploymentResourcePoolService.ListDeploymentResourcePools` `` | 列出 Location 中的 DeploymentResourcePools。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.DeploymentResourcePoolService.QueryDeployedModels` `` | 列出已部署在這個 DeploymentResourcePool 上的 DeployedModels。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.DeploymentResourcePoolService.UpdateDeploymentResourcePool` `` | 更新 DeploymentResourcePool。 |

## `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.EndpointService`

| Methods ||
|---|---|
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.EndpointService.CreateEndpoint` `` | 建立 Endpoint。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.EndpointService.DeleteEndpoint` `` | 刪除 Endpoint。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.EndpointService.DeployModel` `` | 將 Model 部署至此 Endpoint，並在其中建立 DeployedModel。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.EndpointService.GetEndpoint` `` | 取得 Endpoint。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.EndpointService.ListEndpoints` `` | 列出 Location 中的 Endpoints。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.EndpointService.MutateDeployedModel` `` | 更新現有的已部署模型。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.EndpointService.UndeployModel` `` | 從 Endpoint 取消部署 Model，從中移除 DeployedModel，並釋放其正在使用的所有資源。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.EndpointService.UpdateEndpoint` `` | 更新 Endpoint。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.EndpointService.UpdateEndpointLongRunning` `` | 以長時間執行的作業更新 Endpoint。 |

## `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.EvaluationService`

| Methods ||
|---|---|
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.EvaluationService.EvaluateInstances` `` | 根據指定的指標評估執行個體。 |

## `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.FeatureOnlineStoreAdminService`

| Methods ||
|---|---|
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.FeatureOnlineStoreAdminService.CreateFeatureOnlineStore` `` | 在指定的專案與位置中建立新的 FeatureOnlineStore。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.FeatureOnlineStoreAdminService.CreateFeatureView` `` | 在指定的 FeatureOnlineStore 中建立新的 FeatureView。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.FeatureOnlineStoreAdminService.DeleteFeatureOnlineStore` `` | 刪除單一 FeatureOnlineStore。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.FeatureOnlineStoreAdminService.DeleteFeatureView` `` | 刪除單一 FeatureView。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.FeatureOnlineStoreAdminService.GetFeatureOnlineStore` `` | 取得單一 FeatureOnlineStore 的詳細資料。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.FeatureOnlineStoreAdminService.GetFeatureView` `` | 取得單一 FeatureView 的詳細資料。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.FeatureOnlineStoreAdminService.GetFeatureViewSync` `` | 取得單一 FeatureViewSync 的詳細資料。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.FeatureOnlineStoreAdminService.ListFeatureOnlineStores` `` | 列出指定專案與位置中的 FeatureOnlineStore。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.FeatureOnlineStoreAdminService.ListFeatureViewSyncs` `` | 列出指定 FeatureView 中的 FeatureViewSync。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.FeatureOnlineStoreAdminService.ListFeatureViews` `` | 列出指定 FeatureOnlineStore 中的 FeatureView。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.FeatureOnlineStoreAdminService.SyncFeatureView` `` | 觸發 FeatureView 的隨選同步。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.FeatureOnlineStoreAdminService.UpdateFeatureOnlineStore` `` | 更新單一 FeatureOnlineStore 的參數。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.FeatureOnlineStoreAdminService.UpdateFeatureView` `` | 更新單一 FeatureView 的參數。 |

## `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.FeatureOnlineStoreService`

| Methods ||
|---|---|
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.FeatureOnlineStoreService.FeatureViewDirectWrite` `` | 可直接將特徵值寫入特徵檢視的雙向串流 RPC。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.FeatureOnlineStoreService.FetchFeatureValues` `` | 擷取 FeatureView 之下的特徵值。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.FeatureOnlineStoreService.GenerateFetchAccessToken` `` | 用於為指定的特徵檢視產生存取 token 的 RPC。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.FeatureOnlineStoreService.SearchNearestEntities` `` | 搜尋 FeatureView 下最近的實體。 |

## `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.FeatureRegistryService`

| Methods ||
|---|---|
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.FeatureRegistryService.BatchCreateFeatures` `` | 在指定的 FeatureGroup 中建立一批特徵。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.FeatureRegistryService.CreateFeature` `` | 在指定的 FeatureGroup 中建立新的特徵。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.FeatureRegistryService.CreateFeatureGroup` `` | 在指定的專案和位置建立新的 FeatureGroup。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.FeatureRegistryService.DeleteFeature` `` | 刪除單一特徵。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.FeatureRegistryService.DeleteFeatureGroup` `` | 刪除單一 FeatureGroup。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.FeatureRegistryService.GetFeature` `` | 取得單一特徵的詳細資料。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.FeatureRegistryService.GetFeatureGroup` `` | 取得單一 FeatureGroup 的詳細資料。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.FeatureRegistryService.ListFeatureGroups` `` | 列出指定專案與位置中的 FeatureGroup。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.FeatureRegistryService.ListFeatures` `` | 列出指定 FeatureGroup 中的特徵。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.FeatureRegistryService.UpdateFeature` `` | 更新單一特徵的參數。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.FeatureRegistryService.UpdateFeatureGroup` `` | 更新單一 FeatureGroup 的參數。 |

## `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.FeaturestoreOnlineServingService`

| Methods ||
|---|---|
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.FeaturestoreOnlineServingService.ReadFeatureValues` `` | 讀取 EntityType 中特定實體的特徵值。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.FeaturestoreOnlineServingService.StreamingReadFeatureValues` `` | 讀取多個實體的特徵值。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.FeaturestoreOnlineServingService.WriteFeatureValues` `` | 寫入 EntityType 中一個或多個實體的特徵值。 |

## `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.FeaturestoreService`

| Methods ||
|---|---|
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.FeaturestoreService.BatchCreateFeatures` `` | 在指定的 EntityType 中批次建立特徵。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.FeaturestoreService.BatchReadFeatureValues` `` | 從 Featurestore 批次讀取特徵值。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.FeaturestoreService.CreateEntityType` `` | 在指定的 Featurestore 中建立新的 EntityType。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.FeaturestoreService.CreateFeature` `` | 在指定的 EntityType 中建立新的特徵。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.FeaturestoreService.CreateFeaturestore` `` | 在指定的專案與位置建立新的 Featurestore。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.FeaturestoreService.DeleteEntityType` `` | 刪除單一 EntityType。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.FeaturestoreService.DeleteFeature` `` | 刪除單一特徵。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.FeaturestoreService.DeleteFeatureValues` `` | 從 Featurestore 刪除特徵值。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.FeaturestoreService.DeleteFeaturestore` `` | 刪除單一 Featurestore。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.FeaturestoreService.ExportFeatureValues` `` | 從目標 EntityType 的所有實體匯出特徵值。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.FeaturestoreService.GetEntityType` `` | 取得單一 EntityType 的詳細資訊。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.FeaturestoreService.GetFeature` `` | 取得單一特徵的詳細資料。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.FeaturestoreService.GetFeaturestore` `` | 取得單一 Featurestore 的詳細資料。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.FeaturestoreService.ImportFeatureValues` `` | 從來源儲存空間將特徵值匯入 Featurestore。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.FeaturestoreService.ListEntityTypes` `` | 列出指定 Featurestore 中的 EntityTypes。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.FeaturestoreService.ListFeatures` `` | 列出指定 EntityType 中的 Features。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.FeaturestoreService.ListFeaturestores` `` | 列出指定專案和位置中的 Featurestores。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.FeaturestoreService.SearchFeatures` `` | 搜尋指定專案中符合查詢條件的特徵。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.FeaturestoreService.UpdateEntityType` `` | 更新單一 EntityType 的參數。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.FeaturestoreService.UpdateFeature` `` | 更新單一特徵的參數。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.FeaturestoreService.UpdateFeaturestore` `` | 更新單一 Featurestore 的參數。 |

## `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.GenAiCacheService`

| Methods ||
|---|---|
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.GenAiCacheService.CreateCachedContent` `` | 建立快取內容，此呼叫會在資料儲存空間中初始化快取內容，使用者須支付快取資料儲存空間的費用。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.GenAiCacheService.DeleteCachedContent` `` | 刪除快取內容 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.GenAiCacheService.GetCachedContent` `` | 取得快取內容設定 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.GenAiCacheService.ListCachedContents` `` | 列出專案中的快取內容 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.GenAiCacheService.UpdateCachedContent` `` | 更新快取內容設定。 |

## `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.GenAiTuningService`

| Methods ||
|---|---|
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.GenAiTuningService.CancelTuningJob` `` | 取消微調工作。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.GenAiTuningService.CreateTuningJob` `` | 建立微調作業。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.GenAiTuningService.GetTuningJob` `` | 取得微調工作。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.GenAiTuningService.ListTuningJobs` `` | 列出某個位置的微調工作。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.GenAiTuningService.RebaseTunedModel` `` | 重新建立已微調模型的基準。 |

## `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.IndexEndpointService`

| Methods ||
|---|---|
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.IndexEndpointService.CreateIndexEndpoint` `` | 建立 IndexEndpoint。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.IndexEndpointService.DeleteIndexEndpoint` `` | 刪除 IndexEndpoint。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.IndexEndpointService.DeployIndex` `` | 將 Index 部署至此 IndexEndpoint，並在其中建立 DeployedIndex。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.IndexEndpointService.GetIndexEndpoint` `` | 取得 IndexEndpoint。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.IndexEndpointService.ListIndexEndpoints` `` | 列出 Location 中的 IndexEndpoints。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.IndexEndpointService.MutateDeployedIndex` `` | 更新 IndexEndpoint 下現有的 DeployedIndex。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.IndexEndpointService.UndeployIndex` `` | 從 IndexEndpoint 取消部署 Index，從中移除 DeployedIndex，並釋放其使用的所有資源。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.IndexEndpointService.UpdateIndexEndpoint` `` | 更新 IndexEndpoint。 |

## `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.IndexService`

| Methods ||
|---|---|
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.IndexService.CreateIndex` `` | 建立 Index。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.IndexService.DeleteIndex` `` | 刪除 Index。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.IndexService.GetIndex` `` | 取得 Index。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.IndexService.ListIndexes` `` | 列出某個 Location 中的 Index。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.IndexService.RemoveDatapoints` `` | 從 Index 移除 Datapoint。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.IndexService.UpdateIndex` `` | 更新 Index。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.IndexService.UpsertDatapoints` `` | 將資料點新增至 Index 或更新 Index 中的資料點。 |

## `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.JobService`

| Methods ||
|---|---|
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.JobService.CancelBatchPredictionJob` `` | 取消 BatchPredictionJob。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.JobService.CancelCustomJob` `` | 取消 CustomJob。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.JobService.CancelHyperparameterTuningJob` `` | 取消 HyperparameterTuningJob。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.JobService.CancelNasJob` `` | 取消 NasJob。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.JobService.CreateBatchPredictionJob` `` | 建立 BatchPredictionJob。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.JobService.CreateCustomJob` `` | 建立 CustomJob。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.JobService.CreateHyperparameterTuningJob` `` | 建立 HyperparameterTuningJob |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.JobService.CreateModelDeploymentMonitoringJob` `` | 建立 ModelDeploymentMonitoringJob。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.JobService.CreateNasJob` `` | 建立 NasJob |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.JobService.DeleteBatchPredictionJob` `` | 刪除 BatchPredictionJob。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.JobService.DeleteCustomJob` `` | 刪除自訂作業。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.JobService.DeleteHyperparameterTuningJob` `` | 刪除 HyperparameterTuningJob。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.JobService.DeleteModelDeploymentMonitoringJob` `` | 刪除 ModelDeploymentMonitoringJob。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.JobService.DeleteNasJob` `` | 刪除 NasJob。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.JobService.GetBatchPredictionJob` `` | 取得 BatchPredictionJob |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.JobService.GetCustomJob` `` | 取得 CustomJob |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.JobService.GetHyperparameterTuningJob` `` | 取得 HyperparameterTuningJob |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.JobService.GetModelDeploymentMonitoringJob` `` | 取得 ModelDeploymentMonitoringJob。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.JobService.GetNasJob` `` | 取得 NasJob |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.JobService.GetNasTrialDetail` `` | 取得 NasTrialDetail。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.JobService.ListBatchPredictionJobs` `` | 列出 Location 中的 BatchPredictionJobs。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.JobService.ListCustomJobs` `` | 列出 Location 中的 CustomJobs。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.JobService.ListHyperparameterTuningJobs` `` | 列出 Location 中的 HyperparameterTuningJobs。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.JobService.ListModelDeploymentMonitoringJobs` `` | 列出某個 Location 中的 ModelDeploymentMonitoringJobs。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.JobService.ListNasJobs` `` | 列出 Location 中的 NasJobs。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.JobService.ListNasTrialDetails` `` | 列出 NasJob 的頂尖 NasTrialDetails。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.JobService.PauseModelDeploymentMonitoringJob` `` | 暫停 ModelDeploymentMonitoringJob。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.JobService.ResumeModelDeploymentMonitoringJob` `` | 繼續已暫停的 ModelDeploymentMonitoringJob。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.JobService.SearchModelDeploymentMonitoringStatsAnomalies` `` | 搜尋在指定時間範圍內產生的 Model Monitoring 統計資料。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.JobService.UpdateModelDeploymentMonitoringJob` `` | 更新 ModelDeploymentMonitoringJob。 |

## `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.LlmBidiService`

| Methods ||
|---|---|
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.LlmBidiService.BidiGenerateContent` `` | 雙向串流預測。 |

## `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.LlmUtilityService`

| Methods ||
|---|---|
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.LlmUtilityService.ComputeTokens` `` | 根據輸入文字傳回 token 清單。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.LlmUtilityService.CountTokens` `` | 執行 token 計數。 |

## `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.MatchService`

| Methods ||
|---|---|

## `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.MetadataService`

| Methods ||
|---|---|
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.MetadataService.AddContextArtifactsAndExecutions` `` | 將一組 Artifacts 與 Executions 新增至 Context。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.MetadataService.AddContextChildren` `` | 將一組 Contexts 以子 Context 的身分新增至父 Context。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.MetadataService.AddExecutionEvents` `` | 將 Events 新增至指定的 Execution。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.MetadataService.CreateArtifact` `` | 建立與 MetadataStore 相關聯的 Artifact。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.MetadataService.CreateContext` `` | 建立與 MetadataStore 相關聯的 Context。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.MetadataService.CreateExecution` `` | 建立與 MetadataStore 相關聯的 Execution。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.MetadataService.CreateMetadataSchema` `` | 建立 MetadataSchema。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.MetadataService.CreateMetadataStore` `` | 初始化 MetadataStore，包括分配資源。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.MetadataService.DeleteArtifact` `` | 刪除 Artifact。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.MetadataService.DeleteContext` `` | 刪除已儲存的 Context。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.MetadataService.DeleteExecution` `` | 刪除 Execution。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.MetadataService.DeleteMetadataStore` `` | 刪除單一 MetadataStore 及其所有子資源（Artifacts、Executions 和 Contexts）。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.MetadataService.GetArtifact` `` | 擷取指定的 Artifact。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.MetadataService.GetContext` `` | 擷取指定的 Context。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.MetadataService.GetExecution` `` | 擷取指定的 Execution。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.MetadataService.GetMetadataSchema` `` | 擷取指定的 MetadataSchema。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.MetadataService.GetMetadataStore` `` | 擷取指定的 MetadataStore。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.MetadataService.ListArtifacts` `` | 列出 MetadataStore 中的 Artifacts。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.MetadataService.ListContexts` `` | 列出 MetadataStore 中的 Contexts。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.MetadataService.ListExecutions` `` | 列出 MetadataStore 中的 Executions。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.MetadataService.ListMetadataSchemas` `` | 列出 MetadataSchemas。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.MetadataService.ListMetadataStores` `` | 列出 Location 的 MetadataStores。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.MetadataService.PurgeArtifacts` `` | 清除 Artifacts。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.MetadataService.PurgeContexts` `` | 清除 Context。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.MetadataService.PurgeExecutions` `` | 清除 Execution。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.MetadataService.QueryArtifactLineageSubgraph` `` | 擷取 Artifact 的血緣，該血緣以透過 Event 邊連接的 Artifacts 與 Executions 表示，並以 LineageSubgraph 傳回。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.MetadataService.QueryContextLineageSubgraph` `` | 擷取指定 Context 內透過事件邊連接、以 LineageSubgraph 形式傳回的 Artifact 與 Execution。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.MetadataService.QueryExecutionInputsAndOutputs` `` | 以 LineageSubgraph 的形式，取得此 Execution 的輸入與輸出 Artifact 集合，該子圖亦包含 Execution 與相連的 Events。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.MetadataService.RemoveContextChildren` `` | 從父 Context 移除一組子 Context。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.MetadataService.UpdateArtifact` `` | 更新已儲存的 Artifact。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.MetadataService.UpdateContext` `` | 更新已儲存的 Context。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.MetadataService.UpdateExecution` `` | 更新已儲存的 Execution。 |

## `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.MigrationService`

| Methods ||
|---|---|
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.MigrationService.BatchMigrateResources` `` | 將資源從 ml.googleapis.com、automl.googleapis.com 和 datalabeling.googleapis.com 批次移轉至 Agent Platform。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.MigrationService.SearchMigratableResources` `` | 搜尋 automl.googleapis.com、datalabeling.googleapis.com 和 ml.googleapis.com 中所有可移轉至 Agent Platform 指定 Location 的資源。 |

## `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.ModelGardenService`

| Methods ||
|---|---|
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.ModelGardenService.Deploy` `` | 將模型部署至新的端點。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.ModelGardenService.GetPublisherModel` `` | 取得 Model Garden 發布者模型。 |

## `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.ModelService`

| Methods ||
|---|---|
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.ModelService.BatchImportEvaluatedAnnotations` `` | 匯入外部產生的 EvaluatedAnnotations 清單。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.ModelService.BatchImportModelEvaluationSlices` `` | 匯入一份外部產生的 ModelEvaluationSlice 清單。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.ModelService.CopyModel` `` | 將既有的 Agent Platform Model 複製至指定的 Location。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.ModelService.DeleteModel` `` | 刪除 Model。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.ModelService.DeleteModelVersion` `` | 刪除 Model 版本。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.ModelService.ExportModel` `` | 將已訓練、可匯出的 Model 匯出至使用者指定的位置。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.ModelService.GetModel` `` | 取得 Model |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.ModelService.GetModelEvaluation` `` | 取得 ModelEvaluation。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.ModelService.GetModelEvaluationSlice` `` | 取得 ModelEvaluationSlice。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.ModelService.ImportModelEvaluation` `` | 匯入外部產生的 ModelEvaluation。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.ModelService.ListModelEvaluationSlices` `` | 列出 ModelEvaluation 中的 ModelEvaluationSlices。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.ModelService.ListModelEvaluations` `` | 列出 Model 中的 ModelEvaluations。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.ModelService.ListModelVersionCheckpoints` `` | 列出指定模型版本的檢查點。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.ModelService.ListModelVersions` `` | 列出指定模型的版本。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.ModelService.ListModels` `` | 列出 Location 中的 Models。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.ModelService.MergeVersionAliases` `` | 合併一組模型版本的別名。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.ModelService.UpdateExplanationDataset` `` | 逐步更新範例模型所使用的資料集。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.ModelService.UpdateModel` `` | 更新模型。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.ModelService.UploadModel` `` | 將 Model 構件上傳至 Agent Platform。 |

## `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.NotebookService`

| Methods ||
|---|---|
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.NotebookService.AssignNotebookRuntime` `` | 為特定的 Notebook 檔案將 NotebookRuntime 指派給使用者。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.NotebookService.CreateNotebookExecutionJob` `` | 建立 NotebookExecutionJob。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.NotebookService.CreateNotebookRuntimeTemplate` `` | 建立 NotebookRuntimeTemplate。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.NotebookService.DeleteNotebookExecutionJob` `` | 刪除 NotebookExecutionJob。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.NotebookService.DeleteNotebookRuntime` `` | 刪除 NotebookRuntime。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.NotebookService.DeleteNotebookRuntimeTemplate` `` | 刪除 NotebookRuntimeTemplate。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.NotebookService.GetNotebookExecutionJob` `` | 取得 NotebookExecutionJob。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.NotebookService.GetNotebookRuntime` `` | 取得 NotebookRuntime。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.NotebookService.GetNotebookRuntimeTemplate` `` | 取得 NotebookRuntimeTemplate。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.NotebookService.ListNotebookExecutionJobs` `` | 列出某個位置中的 NotebookExecutionJobs。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.NotebookService.ListNotebookRuntimeTemplates` `` | 列出指定位置中的 NotebookRuntimeTemplate。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.NotebookService.ListNotebookRuntimes` `` | 列出 Location 中的 NotebookRuntimes。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.NotebookService.StartNotebookRuntime` `` | 啟動 NotebookRuntime。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.NotebookService.StopNotebookRuntime` `` | 停止 NotebookRuntime。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.NotebookService.UpdateNotebookRuntimeTemplate` `` | 更新 NotebookRuntimeTemplate。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.NotebookService.UpgradeNotebookRuntime` `` | 升級 NotebookRuntime。 |

## `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.PersistentResourceService`

| Methods ||
|---|---|
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.PersistentResourceService.CreatePersistentResource` `` | 建立 PersistentResource。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.PersistentResourceService.DeletePersistentResource` `` | 刪除 PersistentResource。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.PersistentResourceService.GetPersistentResource` `` | 取得 PersistentResource。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.PersistentResourceService.ListPersistentResources` `` | 列出 Location 中的 PersistentResources。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.PersistentResourceService.RebootPersistentResource` `` | 重新啟動 PersistentResource。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.PersistentResourceService.UpdatePersistentResource` `` | 更新 PersistentResource。 |

## `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.PipelineService`

| Methods ||
|---|---|
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.PipelineService.BatchCancelPipelineJobs` `` | 批次取消 PipelineJobs。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.PipelineService.BatchDeletePipelineJobs` `` | 批次刪除 PipelineJobs。該作業不可分割。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.PipelineService.CancelPipelineJob` `` | 取消 PipelineJob。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.PipelineService.CancelTrainingPipeline` `` | 取消 TrainingPipeline。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.PipelineService.CreatePipelineJob` `` | 建立 PipelineJob。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.PipelineService.CreateTrainingPipeline` `` | 建立 TrainingPipeline。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.PipelineService.DeletePipelineJob` `` | 刪除 PipelineJob。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.PipelineService.DeleteTrainingPipeline` `` | 刪除 TrainingPipeline。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.PipelineService.GetPipelineJob` `` | 取得 PipelineJob。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.PipelineService.GetTrainingPipeline` `` | 取得 TrainingPipeline。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.PipelineService.ListPipelineJobs` `` | 列出某個位置中的 PipelineJob。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.PipelineService.ListTrainingPipelines` `` | 列出某個 Location 中的 TrainingPipelines。 |

## `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.PredictionService`

| Methods ||
|---|---|
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.PredictionService.DeleteResponse` `` | 刪除端點的回應。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.PredictionService.DirectPredict` `` | 對 Vertex 第一方產品與框架的 gRPC 模型伺服器執行一元線上預測請求。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.PredictionService.DirectRawPredict` `` | 對自訂容器的 gRPC 模型伺服器執行一元線上預測請求。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.PredictionService.EmbedContent` `` | 使用多模態輸入嵌入內容。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.PredictionService.Explain` `` | 執行線上解說。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.PredictionService.GenerateContent` `` | 使用多模態輸入產生內容。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.PredictionService.GetResponse` `` | 取得端點的回應。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.PredictionService.Predict` `` | 執行線上推論。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.PredictionService.RawPredict` `` | 使用任意 HTTP 承載執行線上預測。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.PredictionService.ServerStreamingPredict` `` | 為 Vertex LLM 串流執行伺服器端串流線上預測請求。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.PredictionService.StreamDirectPredict` `` | 對 Vertex 第一方產品與框架的 gRPC 模型伺服器執行串流線上預測請求。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.PredictionService.StreamDirectRawPredict` `` | 對自訂容器的 gRPC 模型伺服器執行串流線上預測請求。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.PredictionService.StreamGenerateContent` `` | 使用多模態輸入產生內容，並支援串流。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.PredictionService.StreamRawPredict` `` | 使用任意 HTTP 酬載執行串流線上預測。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.PredictionService.StreamingPredict` (deprecated) `` | 已淘汰：已重新命名為 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.PredictionService.StreamDirectPredict`。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.PredictionService.StreamingRawPredict` `` | 透過 gRPC 執行串流線上預測請求。 |

## `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.ReasoningEngineExecutionService`

| Methods ||
|---|---|
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.ReasoningEngineExecutionService.AsyncQueryReasoningEngine` `` | 使用推理引擎執行非同步查詢。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.ReasoningEngineExecutionService.BidiInvokeReasoningEngine` `` | 使用任意 WebSocket 請求呼叫推理引擎，以進行雙向串流 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.ReasoningEngineExecutionService.CancelAsyncQueryReasoningEngine` `` | 取消 AsyncQueryReasoningEngine 作業。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.ReasoningEngineExecutionService.InvokeReasoningEngine` `` | 使用任意 HTTP 請求叫用推理引擎，適用於單一呼叫與伺服器端串流兩種情況。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.ReasoningEngineExecutionService.QueryReasoningEngine` `` | 使用推理引擎執行查詢。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.ReasoningEngineExecutionService.StreamQueryReasoningEngine` `` | 使用推理引擎串流查詢。 |

## `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.ReasoningEngineService`

| Methods ||
|---|---|
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.ReasoningEngineService.CreateReasoningEngine` `` | 建立推理引擎。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.ReasoningEngineService.DeleteReasoningEngine` `` | 刪除推理引擎。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.ReasoningEngineService.GetReasoningEngine` `` | 取得推理引擎。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.ReasoningEngineService.ListReasoningEngines` `` | 列出某個位置中的推理引擎。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.ReasoningEngineService.UpdateReasoningEngine` `` | 更新推理引擎。 |

## `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.SandboxEnvironmentExecutionService`

| Methods ||
|---|---|
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.SandboxEnvironmentExecutionService.AuthorizeSandboxEnvironmentAccess` `` | 檢查呼叫者是否有權存取沙箱環境。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.SandboxEnvironmentExecutionService.ExecuteCode` `` | 以無狀態方式執行程式碼。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.SandboxEnvironmentExecutionService.ExecuteSandboxEnvironment` `` | 使用沙箱環境執行。 |

## `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.SandboxEnvironmentService`

| Methods ||
|---|---|
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.SandboxEnvironmentService.CreateSandboxEnvironment` `` | 在指定的推理引擎中建立 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.SandboxEnvironment`。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.SandboxEnvironmentService.CreateSandboxEnvironmentTemplate` `` | 在指定的推理引擎中建立 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.SandboxEnvironmentTemplate`。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.SandboxEnvironmentService.DeleteSandboxEnvironment` `` | 刪除指定的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.SandboxEnvironment`。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.SandboxEnvironmentService.DeleteSandboxEnvironmentSnapshot` `` | 刪除指定的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.SandboxEnvironmentSnapshot`。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.SandboxEnvironmentService.DeleteSandboxEnvironmentTemplate` `` | 刪除指定的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.SandboxEnvironmentTemplate`。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.SandboxEnvironmentService.GetSandboxEnvironment` `` | 取得指定的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.SandboxEnvironment` 的詳細資料。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.SandboxEnvironmentService.GetSandboxEnvironmentSnapshot` `` | 取得指定的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.SandboxEnvironmentSnapshot` 的詳細資料。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.SandboxEnvironmentService.GetSandboxEnvironmentTemplate` `` | 取得指定的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.SandboxEnvironmentTemplate` 的詳細資料。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.SandboxEnvironmentService.ListSandboxEnvironmentSnapshots` `` | 列出指定推理引擎中的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.SandboxEnvironmentSnapshot`。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.SandboxEnvironmentService.ListSandboxEnvironmentTemplates` `` | 列出指定推理引擎中的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.SandboxEnvironmentTemplate`。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.SandboxEnvironmentService.ListSandboxEnvironments` `` | 列出指定推理引擎中的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.SandboxEnvironment`。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.SandboxEnvironmentService.PauseSandboxEnvironment` `` | 暫停指定的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.SandboxEnvironment`。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.SandboxEnvironmentService.ResumeSandboxEnvironment` `` | 繼續指定的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.SandboxEnvironment`。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.SandboxEnvironmentService.SnapshotSandboxEnvironment` `` | 為指定的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.SandboxEnvironment` 資源建立快照，並建立 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.SandboxEnvironmentSnapshot` 資源。 |

## `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.ScheduleService`

| Methods ||
|---|---|
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.ScheduleService.CreateSchedule` `` | 建立 Schedule。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.ScheduleService.DeleteSchedule` `` | 刪除 Schedule。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.ScheduleService.GetSchedule` `` | 取得 Schedule。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.ScheduleService.ListSchedules` `` | 列出某個位置中的 Schedule。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.ScheduleService.PauseSchedule` `` | 暫停 Schedule。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.ScheduleService.ResumeSchedule` `` | 繼續已暫停的 Schedule，以開始排程新的執行作業。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.ScheduleService.UpdateSchedule` `` | 更新啟用中或已暫停的 Schedule。 |

## `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.SemanticGovernancePolicyEngineService`

| Methods ||
|---|---|
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.SemanticGovernancePolicyEngineService.DeprovisionSemanticGovernancePolicyEngine` `` | 解除佈建 SemanticGovernancePolicyEngine，並拆除相關的租戶專案、GKE 叢集與 PSC 服務附件。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.SemanticGovernancePolicyEngineService.GetSemanticGovernancePolicyEngine` `` | 取得 SemanticGovernancePolicyEngine。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.SemanticGovernancePolicyEngineService.UpdateSemanticGovernancePolicyEngine` `` | 更新 SemanticGovernancePolicyEngine。 |

## `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.SemanticGovernancePolicyService`

| Methods ||
|---|---|
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.SemanticGovernancePolicyService.CreateSemanticGovernancePolicy` `` | 建立 SemanticGovernancePolicy。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.SemanticGovernancePolicyService.DeleteSemanticGovernancePolicy` `` | 刪除 SemanticGovernancePolicy。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.SemanticGovernancePolicyService.GetSemanticGovernancePolicy` `` | 取得 SemanticGovernancePolicy。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.SemanticGovernancePolicyService.ListSemanticGovernancePolicies` `` | 列出指定位置中的 SemanticGovernancePolicy。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.SemanticGovernancePolicyService.UpdateSemanticGovernancePolicy` `` | 更新 SemanticGovernancePolicy。 |

## `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.ServingProfileService`

| Methods ||
|---|---|
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.ServingProfileService.CreateServingProfile` `` | 建立 ServingProfile。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.ServingProfileService.DeleteServingProfile` `` | 刪除 ServingProfile。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.ServingProfileService.GetServingProfile` `` | 取得 ServingProfile。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.ServingProfileService.ListServingProfiles` `` | 列出 Location 中的 ServingProfiles。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.ServingProfileService.UpdateServingProfile` `` | 更新 ServingProfile。 |

## `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.SessionService`

| Methods ||
|---|---|
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.SessionService.AppendEvent` `` | 將事件附加至指定的工作階段。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.SessionService.CreateSession` `` | 建立新的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.Session`。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.SessionService.DeleteSession` `` | 刪除指定的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.Session` 的詳細資料。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.SessionService.GetSession` `` | 取得指定的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.Session` 的詳細資料。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.SessionService.ListEvents` `` | 列出指定 Session 中的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.Event`。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.SessionService.ListSessions` `` | 列出指定推理引擎中的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.Session`。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.SessionService.UpdateSession` `` | 更新指定的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.Session`。 |

## `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.SpecialistPoolService`

| Methods ||
|---|---|
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.SpecialistPoolService.CreateSpecialistPool` `` | 建立 SpecialistPool。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.SpecialistPoolService.DeleteSpecialistPool` `` | 刪除 SpecialistPool 以及池中所有的 Specialist。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.SpecialistPoolService.GetSpecialistPool` `` | 取得 SpecialistPool。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.SpecialistPoolService.ListSpecialistPools` `` | 列出某個 Location 中的 SpecialistPool。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.SpecialistPoolService.UpdateSpecialistPool` `` | 更新 SpecialistPool。 |

## `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.TensorboardService`

| Methods ||
|---|---|
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.TensorboardService.BatchCreateTensorboardRuns` `` | 批次建立 TensorboardRuns。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.TensorboardService.BatchCreateTensorboardTimeSeries` `` | 批次建立屬於 TensorboardExperiment 的 TensorboardTimeSeries。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.TensorboardService.BatchReadTensorboardTimeSeriesData` `` | 讀取多個 TensorboardTimeSeries 的資料。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.TensorboardService.CreateTensorboard` `` | 建立 Tensorboard。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.TensorboardService.CreateTensorboardExperiment` `` | 建立 TensorboardExperiment。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.TensorboardService.CreateTensorboardRun` `` | 建立 TensorboardRun。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.TensorboardService.CreateTensorboardTimeSeries` `` | 建立 TensorboardTimeSeries。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.TensorboardService.DeleteTensorboard` `` | 刪除 Tensorboard。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.TensorboardService.DeleteTensorboardExperiment` `` | 刪除 TensorboardExperiment。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.TensorboardService.DeleteTensorboardRun` `` | 刪除 TensorboardRun。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.TensorboardService.DeleteTensorboardTimeSeries` `` | 刪除 TensorboardTimeSeries。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.TensorboardService.ExportTensorboardTimeSeriesData` `` | 匯出 TensorboardTimeSeries 的資料。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.TensorboardService.GetTensorboard` `` | 取得 Tensorboard。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.TensorboardService.GetTensorboardExperiment` `` | 取得 TensorboardExperiment。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.TensorboardService.GetTensorboardRun` `` | 取得 TensorboardRun。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.TensorboardService.GetTensorboardTimeSeries` `` | 取得 TensorboardTimeSeries。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.TensorboardService.ListTensorboardExperiments` `` | 列出 Location 中的 TensorboardExperiments。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.TensorboardService.ListTensorboardRuns` `` | 列出 Location 中的 TensorboardRuns。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.TensorboardService.ListTensorboardTimeSeries` `` | 列出 Location 中的 TensorboardTimeSeries。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.TensorboardService.ListTensorboards` `` | 列出位置中的 Tensorboard。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.TensorboardService.ReadTensorboardBlobData` `` | 取得 TensorboardBlobs 的位元組。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.TensorboardService.ReadTensorboardSize` `` | 傳回指定 TensorBoard 執行個體的儲存空間大小。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.TensorboardService.ReadTensorboardTimeSeriesData` `` | 讀取 TensorboardTimeSeries 的資料。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.TensorboardService.ReadTensorboardUsage` `` | 傳回指定 TensorBoard 執行個體的每月活躍使用者清單。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.TensorboardService.UpdateTensorboard` `` | 更新 Tensorboard。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.TensorboardService.UpdateTensorboardExperiment` `` | 更新 TensorboardExperiment。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.TensorboardService.UpdateTensorboardRun` `` | 更新 TensorboardRun。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.TensorboardService.UpdateTensorboardTimeSeries` `` | 更新 TensorboardTimeSeries。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.TensorboardService.WriteTensorboardExperimentData` `` | 寫入多個 TensorboardRun 中多個 TensorboardTimeSeries 的時間序列資料點。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.TensorboardService.WriteTensorboardRunData` `` | 將時間序列資料點寫入 TensorboardRun 下的多個 TensorboardTimeSeries。 |

## `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.VertexRagDataService`

| Methods ||
|---|---|
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.VertexRagDataService.CreateRagCorpus` `` | 建立 RagCorpus。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.VertexRagDataService.DeleteRagCorpus` `` | 刪除 RagCorpus。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.VertexRagDataService.DeleteRagFile` `` | 刪除 RagFile。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.VertexRagDataService.GetRagCorpus` `` | 取得 RagCorpus。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.VertexRagDataService.GetRagEngineConfig` `` | 取得 RagEngineConfig。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.VertexRagDataService.GetRagFile` `` | 取得 RagFile。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.VertexRagDataService.ImportRagFiles` `` | 將檔案從 Google Cloud Storage 或 Google Drive 匯入 RagCorpus。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.VertexRagDataService.ListRagCorpora` `` | 列出 Location 中的 RagCorpora。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.VertexRagDataService.ListRagFiles` `` | 列出 RagCorpus 中的 RagFiles。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.VertexRagDataService.UpdateRagCorpus` `` | 更新 RagCorpus。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.VertexRagDataService.UpdateRagEngineConfig` `` | 更新 RagEngineConfig。 |

## `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.VertexRagService`

| Methods ||
|---|---|
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.VertexRagService.AskContexts` `` | RAG 代理式檢索詢問 API。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.VertexRagService.AsyncRetrieveContexts` `` | 為查詢擷取相關上下文的非同步 API。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.VertexRagService.AugmentPrompt` `` | 根據輸入的提示詞，回傳來自 Vertex RagStore 的擴增提示詞，以引導 LLM 產生有根據的回應。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.VertexRagService.CorroborateContent` `` | 根據輸入文字，傳回一個評估該文字事實性的分數。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.VertexRagService.RetrieveContexts` `` | 擷取與查詢相關的上下文。 |

## `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.VizierService`

| Methods ||
|---|---|
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.VizierService.AddTrialMeasurement` `` | 為 Trial 新增目標指標的量測結果。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.VizierService.CheckTrialEarlyStoppingState` `` | 檢查 Trial 是否應停止。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.VizierService.CompleteTrial` `` | 將 Trial 標示為完成。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.VizierService.CreateStudy` `` | 建立 Study。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.VizierService.CreateTrial` `` | 將使用者提供的 Trial 新增至 Study。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.VizierService.DeleteStudy` `` | 刪除 Study。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.VizierService.DeleteTrial` `` | 刪除 Trial。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.VizierService.GetStudy` `` | 依名稱取得 Study。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.VizierService.GetTrial` `` | 取得 Trial。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.VizierService.ListOptimalTrials` `` | 列出多目標 Study 的 Pareto 最佳 Trial，或單目標 Study 的最佳 Trial。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.VizierService.ListStudies` `` | 列出與相關專案關聯的區域中的所有研究。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.VizierService.ListTrials` `` | 列出與 Study 相關聯的 Trial。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.VizierService.LookupStudy` `` | 使用使用者定義的 display_name 欄位（而非完整資源名稱）查詢 Study。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.VizierService.StopTrial` `` | 停止 Trial。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.VizierService.SuggestTrials` `` | 將一個或多個 Trial 新增至 Study，參數值由 Agent Platform Vizier 建議。 |

## `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.AgentService`

| Methods ||
|---|---|
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.AgentService.CreateAgent` `` | 建立 Agent。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.AgentService.DeleteAgent` `` | 刪除 Agent。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.AgentService.GetAgent` `` | 取得 agent。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.AgentService.ListAgents` `` | 列出該位置中屬於呼叫者的 agent。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.AgentService.UpdateAgent` `` | 更新 agent。 |

## `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.DataFoundryService`

| Methods ||
|---|---|
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.DataFoundryService.GenerateSyntheticData` `` | 根據描述產生合成（人工）資料 |

## `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.DatasetService`

| Methods ||
|---|---|
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.DatasetService.AssembleData` `` | 將多模態資料集的每一列組裝起來，並將結果寫入 BigQuery 資料表。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.DatasetService.AssessData` `` | 依據指定的使用案例，評估資料集的狀態或有效性。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.DatasetService.CreateDataset` `` | 建立資料集。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.DatasetService.CreateDatasetVersion` `` | 從 Dataset 建立版本。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.DatasetService.DeleteDataset` `` | 刪除資料集。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.DatasetService.DeleteDatasetVersion` `` | 刪除 Dataset 版本。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.DatasetService.DeleteSavedQuery` `` | 刪除已儲存的查詢。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.DatasetService.ExportData` `` | 從資料集匯出資料。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.DatasetService.GetAnnotationSpec` `` | 取得 AnnotationSpec |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.DatasetService.GetDataset` `` | 取得資料集。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.DatasetService.GetDatasetVersion` `` | 取得 Dataset 版本。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.DatasetService.ImportData` `` | 將資料匯入資料集。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.DatasetService.ListAnnotations` `` | 列出屬於某個資料項目的註解。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.DatasetService.ListDataItems` `` | 列出資料集中的 DataItem。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.DatasetService.ListDatasetVersions` `` | 列出 Dataset 中的 DatasetVersion。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.DatasetService.ListDatasets` `` | 列出 Location 中的資料集。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.DatasetService.ListSavedQueries` `` | 列出資料集中的已儲存查詢。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.DatasetService.RestoreDatasetVersion` `` | 還原資料集版本。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.DatasetService.SearchDataItems` `` | 搜尋 Dataset 中的 DataItem。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.DatasetService.UpdateDataset` `` | 更新 Dataset。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.DatasetService.UpdateDatasetVersion` `` | 更新 DatasetVersion。 |

## `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.DeploymentResourcePoolService`

| Methods ||
|---|---|
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.DeploymentResourcePoolService.CreateDeploymentResourcePool` `` | 建立 DeploymentResourcePool。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.DeploymentResourcePoolService.DeleteDeploymentResourcePool` `` | 刪除 DeploymentResourcePool。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.DeploymentResourcePoolService.GetDeploymentResourcePool` `` | 取得 DeploymentResourcePool。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.DeploymentResourcePoolService.ListDeploymentResourcePools` `` | 列出 Location 中的 DeploymentResourcePools。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.DeploymentResourcePoolService.QueryDeployedModels` `` | 列出已部署在這個 DeploymentResourcePool 上的 DeployedModels。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.DeploymentResourcePoolService.UpdateDeploymentResourcePool` `` | 更新 DeploymentResourcePool。 |

## `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.EndpointService`

| Methods ||
|---|---|
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.EndpointService.CreateEndpoint` `` | 建立 Endpoint。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.EndpointService.DeleteEndpoint` `` | 刪除 Endpoint。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.EndpointService.DeployModel` `` | 將 Model 部署至此 Endpoint，並在其中建立 DeployedModel。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.EndpointService.FetchPublisherModelConfig` `` | 取得發布者模型的設定。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.EndpointService.GetEndpoint` `` | 取得 Endpoint。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.EndpointService.ListEndpoints` `` | 列出 Location 中的 Endpoints。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.EndpointService.MutateDeployedModel` `` | 更新現有的已部署模型。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.EndpointService.SetPublisherModelConfig` `` | 設定（建立或更新）發布者模型的設定。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.EndpointService.UndeployModel` `` | 從 Endpoint 取消部署 Model，從中移除 DeployedModel，並釋放其正在使用的所有資源。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.EndpointService.UpdateEndpoint` `` | 更新 Endpoint。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.EndpointService.UpdateEndpointLongRunning` `` | 以長時間執行的作業更新 Endpoint。 |

## `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.EvaluationAnalyticsService`

| Methods ||
|---|---|
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.EvaluationAnalyticsService.GenerateLossClusters` `` | 根據評估結果產生損失叢集。 |

## `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.EvaluationService`

| Methods ||
|---|---|
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.EvaluationService.EvaluateDataset` `` | 根據一組指定的指標評估資料集。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.EvaluationService.EvaluateInstances` `` | 根據指定的指標評估執行個體。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.EvaluationService.GenerateInstanceRubrics` `` | 為指定的提示詞產生評分標準。 |

## `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.ExampleStoreService`

| Methods ||
|---|---|
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.ExampleStoreService.CreateExampleStore` `` | 建立 ExampleStore。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.ExampleStoreService.DeleteExampleStore` `` | 刪除 ExampleStore。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.ExampleStoreService.FetchExamples` `` | 從 Example Store 取得範例。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.ExampleStoreService.GetExampleStore` `` | 取得 ExampleStore。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.ExampleStoreService.ListExampleStores` `` | 列出 Location 中的 ExampleStores。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.ExampleStoreService.RemoveExamples` `` | 從 Example Store 移除範例。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.ExampleStoreService.SearchExamples` `` | 依指定的選取條件搜尋相似的範例。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.ExampleStoreService.UpdateExampleStore` `` | 更新 ExampleStore。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.ExampleStoreService.UpsertExamples` `` | 在 Example Store 中建立或更新範例。 |

## `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.ExtensionExecutionService`

| Methods ||
|---|---|
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.ExtensionExecutionService.ExecuteExtension` `` | 針對指定 Extension 執行請求。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.ExtensionExecutionService.QueryExtension` `` | 使用預設控制器查詢擴充功能。 |

## `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.ExtensionRegistryService`

| Methods ||
|---|---|
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.ExtensionRegistryService.DeleteExtension` `` | 刪除 Extension。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.ExtensionRegistryService.GetExtension` `` | 取得 Extension。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.ExtensionRegistryService.ImportExtension` `` | 匯入 Extension。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.ExtensionRegistryService.ListExtensions` `` | 列出 Location 中的 Extensions。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.ExtensionRegistryService.UpdateExtension` `` | 更新擴充功能。 |

## `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.FeatureOnlineStoreAdminService`

| Methods ||
|---|---|
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.FeatureOnlineStoreAdminService.CreateFeatureOnlineStore` `` | 在指定的專案與位置中建立新的 FeatureOnlineStore。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.FeatureOnlineStoreAdminService.CreateFeatureView` `` | 在指定的 FeatureOnlineStore 中建立新的 FeatureView。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.FeatureOnlineStoreAdminService.DeleteFeatureOnlineStore` `` | 刪除單一 FeatureOnlineStore。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.FeatureOnlineStoreAdminService.DeleteFeatureView` `` | 刪除單一 FeatureView。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.FeatureOnlineStoreAdminService.GetFeatureOnlineStore` `` | 取得單一 FeatureOnlineStore 的詳細資料。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.FeatureOnlineStoreAdminService.GetFeatureView` `` | 取得單一 FeatureView 的詳細資料。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.FeatureOnlineStoreAdminService.GetFeatureViewSync` `` | 取得單一 FeatureViewSync 的詳細資料。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.FeatureOnlineStoreAdminService.ListFeatureOnlineStores` `` | 列出指定專案與位置中的 FeatureOnlineStore。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.FeatureOnlineStoreAdminService.ListFeatureViewSyncs` `` | 列出指定 FeatureView 中的 FeatureViewSync。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.FeatureOnlineStoreAdminService.ListFeatureViews` `` | 列出指定 FeatureOnlineStore 中的 FeatureView。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.FeatureOnlineStoreAdminService.SyncFeatureView` `` | 觸發 FeatureView 的隨選同步。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.FeatureOnlineStoreAdminService.UpdateFeatureOnlineStore` `` | 更新單一 FeatureOnlineStore 的參數。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.FeatureOnlineStoreAdminService.UpdateFeatureView` `` | 更新單一 FeatureView 的參數。 |

## `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.FeatureOnlineStoreService`

| Methods ||
|---|---|
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.FeatureOnlineStoreService.FeatureViewDirectWrite` `` | 可直接將特徵值寫入特徵檢視的雙向串流 RPC。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.FeatureOnlineStoreService.FetchFeatureValues` `` | 擷取 FeatureView 之下的特徵值。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.FeatureOnlineStoreService.GenerateFetchAccessToken` `` | 用於為指定的特徵檢視產生存取 token 的 RPC。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.FeatureOnlineStoreService.SearchNearestEntities` `` | 搜尋 FeatureView 下最近的實體。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.FeatureOnlineStoreService.StreamingFetchFeatureValues` `` | 可取得 FeatureView 下方特徵值的雙向串流 RPC。 |

## `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.FeatureRegistryService`

| Methods ||
|---|---|
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.FeatureRegistryService.BatchCreateFeatures` `` | 在指定的 FeatureGroup 中建立一批特徵。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.FeatureRegistryService.CreateFeature` `` | 在指定的 FeatureGroup 中建立新的特徵。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.FeatureRegistryService.CreateFeatureGroup` `` | 在指定的專案和位置建立新的 FeatureGroup。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.FeatureRegistryService.CreateFeatureMonitor` `` | 在指定的專案、位置與 FeatureGroup 中建立新的 FeatureMonitor。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.FeatureRegistryService.CreateFeatureMonitorJob` `` | 建立新的特徵監控作業。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.FeatureRegistryService.DeleteFeature` `` | 刪除單一特徵。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.FeatureRegistryService.DeleteFeatureGroup` `` | 刪除單一 FeatureGroup。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.FeatureRegistryService.DeleteFeatureMonitor` `` | 刪除單一 FeatureMonitor。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.FeatureRegistryService.GetFeature` `` | 取得單一特徵的詳細資料。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.FeatureRegistryService.GetFeatureGroup` `` | 取得單一 FeatureGroup 的詳細資料。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.FeatureRegistryService.GetFeatureMonitor` `` | 取得單一 FeatureMonitor 的詳細資料。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.FeatureRegistryService.GetFeatureMonitorJob` `` | 取得特徵監控作業。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.FeatureRegistryService.ListFeatureGroups` `` | 列出指定專案與位置中的 FeatureGroup。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.FeatureRegistryService.ListFeatureMonitorJobs` `` | 列出特徵監控作業。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.FeatureRegistryService.ListFeatureMonitors` `` | 列出指定專案與位置中的 FeatureGroup。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.FeatureRegistryService.ListFeatures` `` | 列出指定 FeatureGroup 中的特徵。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.FeatureRegistryService.UpdateFeature` `` | 更新單一特徵的參數。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.FeatureRegistryService.UpdateFeatureGroup` `` | 更新單一 FeatureGroup 的參數。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.FeatureRegistryService.UpdateFeatureMonitor` `` | 更新單一 FeatureMonitor 的參數。 |

## `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.FeaturestoreOnlineServingService`

| Methods ||
|---|---|
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.FeaturestoreOnlineServingService.ReadFeatureValues` `` | 讀取 EntityType 中特定實體的特徵值。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.FeaturestoreOnlineServingService.StreamingReadFeatureValues` `` | 讀取多個實體的特徵值。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.FeaturestoreOnlineServingService.WriteFeatureValues` `` | 寫入 EntityType 中一個或多個實體的特徵值。 |

## `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.FeaturestoreService`

| Methods ||
|---|---|
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.FeaturestoreService.BatchCreateFeatures` `` | 在指定的 EntityType 中批次建立特徵。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.FeaturestoreService.BatchReadFeatureValues` `` | 從 Featurestore 批次讀取特徵值。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.FeaturestoreService.CreateEntityType` `` | 在指定的 Featurestore 中建立新的 EntityType。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.FeaturestoreService.CreateFeature` `` | 在指定的 EntityType 中建立新的特徵。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.FeaturestoreService.CreateFeaturestore` `` | 在指定的專案與位置建立新的 Featurestore。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.FeaturestoreService.DeleteEntityType` `` | 刪除單一 EntityType。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.FeaturestoreService.DeleteFeature` `` | 刪除單一特徵。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.FeaturestoreService.DeleteFeatureValues` `` | 從 Featurestore 刪除特徵值。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.FeaturestoreService.DeleteFeaturestore` `` | 刪除單一 Featurestore。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.FeaturestoreService.ExportFeatureValues` `` | 從目標 EntityType 的所有實體匯出特徵值。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.FeaturestoreService.GetEntityType` `` | 取得單一 EntityType 的詳細資訊。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.FeaturestoreService.GetFeature` `` | 取得單一特徵的詳細資料。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.FeaturestoreService.GetFeaturestore` `` | 取得單一 Featurestore 的詳細資料。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.FeaturestoreService.ImportFeatureValues` `` | 從來源儲存空間將特徵值匯入 Featurestore。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.FeaturestoreService.ListEntityTypes` `` | 列出指定 Featurestore 中的 EntityTypes。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.FeaturestoreService.ListFeatures` `` | 列出指定 EntityType 中的 Features。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.FeaturestoreService.ListFeaturestores` `` | 列出指定專案和位置中的 Featurestores。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.FeaturestoreService.SearchFeatures` `` | 搜尋指定專案中符合查詢條件的特徵。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.FeaturestoreService.UpdateEntityType` `` | 更新單一 EntityType 的參數。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.FeaturestoreService.UpdateFeature` `` | 更新單一特徵的參數。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.FeaturestoreService.UpdateFeaturestore` `` | 更新單一 Featurestore 的參數。 |

## `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.FeedbackService`

| Methods ||
|---|---|
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.FeedbackService.CreateFeedbackEntry` `` | 建立新的 FeedbackEntry。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.FeedbackService.DeleteFeedbackEntry` `` | 刪除 FeedbackEntry 及其相關聯的 FeedbackContext。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.FeedbackService.GetFeedbackContext` `` | 擷取與 FeedbackEntry 相關聯的 FeedbackContext。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.FeedbackService.GetFeedbackEntry` `` | 依資源名稱擷取單一 FeedbackEntry。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.FeedbackService.ListFeedbackEntries` `` | 列出 ReasoningEngine 中的 FeedbackEntry。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.FeedbackService.UpdateFeedbackContext` `` | 更新與 FeedbackEntry 相關聯的 FeedbackContext。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.FeedbackService.UpdateFeedbackEntry` `` | 更新現有的 FeedbackEntry。 |

## `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.GenAiCacheService`

| Methods ||
|---|---|
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.GenAiCacheService.CreateCachedContent` `` | 建立快取內容，此呼叫會在資料儲存空間中初始化快取內容，使用者須支付快取資料儲存空間的費用。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.GenAiCacheService.DeleteCachedContent` `` | 刪除快取內容 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.GenAiCacheService.GetCachedContent` `` | 取得快取內容設定 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.GenAiCacheService.ListCachedContents` `` | 列出專案中的快取內容 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.GenAiCacheService.UpdateCachedContent` `` | 更新快取內容設定。 |

## `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.GenAiTuningService`

| Methods ||
|---|---|
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.GenAiTuningService.CancelTuningJob` `` | 取消微調工作。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.GenAiTuningService.CreateTuningJob` `` | 建立微調作業。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.GenAiTuningService.GetTuningJob` `` | 取得微調工作。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.GenAiTuningService.ListTuningJobs` `` | 列出某個位置的微調工作。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.GenAiTuningService.RebaseTunedModel` `` | 重新建立已微調模型的基準。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.GenAiTuningService.ValidateReinforcementTuningReward` `` | 驗證指定範例的獎勵。 |

## `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.IndexEndpointService`

| Methods ||
|---|---|
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.IndexEndpointService.CreateIndexEndpoint` `` | 建立 IndexEndpoint。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.IndexEndpointService.DeleteIndexEndpoint` `` | 刪除 IndexEndpoint。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.IndexEndpointService.DeployIndex` `` | 將 Index 部署至此 IndexEndpoint，並在其中建立 DeployedIndex。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.IndexEndpointService.GetIndexEndpoint` `` | 取得 IndexEndpoint。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.IndexEndpointService.ListIndexEndpoints` `` | 列出 Location 中的 IndexEndpoints。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.IndexEndpointService.MutateDeployedIndex` `` | 更新 IndexEndpoint 下現有的 DeployedIndex。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.IndexEndpointService.UndeployIndex` `` | 從 IndexEndpoint 取消部署 Index，從中移除 DeployedIndex，並釋放其使用的所有資源。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.IndexEndpointService.UpdateIndexEndpoint` `` | 更新 IndexEndpoint。 |

## `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.IndexService`

| Methods ||
|---|---|
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.IndexService.CreateIndex` `` | 建立 Index。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.IndexService.DeleteIndex` `` | 刪除 Index。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.IndexService.GetIndex` `` | 取得 Index。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.IndexService.ImportIndex` `` | 從外部來源（例如 BigQuery）匯入 Index。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.IndexService.ListIndexes` `` | 列出某個 Location 中的 Index。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.IndexService.RemoveDatapoints` `` | 從 Index 移除 Datapoint。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.IndexService.UpdateIndex` `` | 更新 Index。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.IndexService.UpsertDatapoints` `` | 將資料點新增至 Index 或更新 Index 中的資料點。 |

## `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.JobService`

| Methods ||
|---|---|
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.JobService.CancelBatchPredictionJob` `` | 取消 BatchPredictionJob。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.JobService.CancelCustomJob` `` | 取消 CustomJob。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.JobService.CancelHyperparameterTuningJob` `` | 取消 HyperparameterTuningJob。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.JobService.CreateBatchPredictionJob` `` | 建立 BatchPredictionJob。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.JobService.CreateCustomJob` `` | 建立 CustomJob。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.JobService.CreateHyperparameterTuningJob` `` | 建立 HyperparameterTuningJob |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.JobService.CreateModelDeploymentMonitoringJob` `` | 建立 ModelDeploymentMonitoringJob。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.JobService.DeleteBatchPredictionJob` `` | 刪除 BatchPredictionJob。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.JobService.DeleteCustomJob` `` | 刪除自訂作業。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.JobService.DeleteHyperparameterTuningJob` `` | 刪除 HyperparameterTuningJob。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.JobService.DeleteModelDeploymentMonitoringJob` `` | 刪除 ModelDeploymentMonitoringJob。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.JobService.GetBatchPredictionJob` `` | 取得 BatchPredictionJob |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.JobService.GetCustomJob` `` | 取得 CustomJob |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.JobService.GetHyperparameterTuningJob` `` | 取得 HyperparameterTuningJob |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.JobService.GetModelDeploymentMonitoringJob` `` | 取得 ModelDeploymentMonitoringJob。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.JobService.ListBatchPredictionJobs` `` | 列出 Location 中的 BatchPredictionJobs。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.JobService.ListCustomJobs` `` | 列出 Location 中的 CustomJobs。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.JobService.ListHyperparameterTuningJobs` `` | 列出 Location 中的 HyperparameterTuningJobs。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.JobService.ListModelDeploymentMonitoringJobs` `` | 列出某個 Location 中的 ModelDeploymentMonitoringJobs。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.JobService.PauseModelDeploymentMonitoringJob` `` | 暫停 ModelDeploymentMonitoringJob。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.JobService.ResumeModelDeploymentMonitoringJob` `` | 繼續已暫停的 ModelDeploymentMonitoringJob。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.JobService.SearchModelDeploymentMonitoringStatsAnomalies` `` | 搜尋在指定時間範圍內產生的 Model Monitoring 統計資料。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.JobService.UpdateModelDeploymentMonitoringJob` `` | 更新 ModelDeploymentMonitoringJob。 |

## `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.LlmBidiService`

| Methods ||
|---|---|
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.LlmBidiService.BidiGenerateContent` `` | 雙向串流預測。 |

## `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.LlmUtilityService`

| Methods ||
|---|---|
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.LlmUtilityService.ComputeTokens` `` | 根據輸入文字傳回 token 清單。 |

## `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.MatchService`

| Methods ||
|---|---|

## `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.MemoryBankService`

| Methods ||
|---|---|
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.MemoryBankService.CreateMemory` `` | 建立記憶。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.MemoryBankService.DeleteMemory` `` | 刪除記憶。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.MemoryBankService.GenerateMemories` `` | 產生記憶。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.MemoryBankService.GetMemory` `` | 取得一個記憶。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.MemoryBankService.IngestEvents` `` | 為 Memory Bank 擷取事件。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.MemoryBankService.ListMemories` `` | 列出記憶。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.MemoryBankService.RetrieveMemories` `` | 擷取記憶。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.MemoryBankService.RetrieveProfiles` `` | 擷取個人檔案。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.MemoryBankService.UpdateMemory` `` | 更新一個記憶。 |

## `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.MetadataService`

| Methods ||
|---|---|
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.MetadataService.AddContextArtifactsAndExecutions` `` | 將一組 Artifacts 與 Executions 新增至 Context。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.MetadataService.AddContextChildren` `` | 將一組 Contexts 以子 Context 的身分新增至父 Context。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.MetadataService.AddExecutionEvents` `` | 將 Events 新增至指定的 Execution。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.MetadataService.CreateArtifact` `` | 建立與 MetadataStore 相關聯的 Artifact。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.MetadataService.CreateContext` `` | 建立與 MetadataStore 相關聯的 Context。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.MetadataService.CreateExecution` `` | 建立與 MetadataStore 相關聯的 Execution。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.MetadataService.CreateMetadataSchema` `` | 建立 MetadataSchema。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.MetadataService.CreateMetadataStore` `` | 初始化 MetadataStore，包括分配資源。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.MetadataService.DeleteArtifact` `` | 刪除 Artifact。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.MetadataService.DeleteContext` `` | 刪除已儲存的 Context。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.MetadataService.DeleteExecution` `` | 刪除 Execution。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.MetadataService.DeleteMetadataStore` `` | 刪除單一 MetadataStore 及其所有子資源（Artifacts、Executions 和 Contexts）。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.MetadataService.GetArtifact` `` | 擷取指定的 Artifact。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.MetadataService.GetContext` `` | 擷取指定的 Context。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.MetadataService.GetExecution` `` | 擷取指定的 Execution。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.MetadataService.GetMetadataSchema` `` | 擷取指定的 MetadataSchema。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.MetadataService.GetMetadataStore` `` | 擷取指定的 MetadataStore。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.MetadataService.ListArtifacts` `` | 列出 MetadataStore 中的 Artifacts。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.MetadataService.ListContexts` `` | 列出 MetadataStore 中的 Contexts。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.MetadataService.ListExecutions` `` | 列出 MetadataStore 中的 Executions。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.MetadataService.ListMetadataSchemas` `` | 列出 MetadataSchemas。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.MetadataService.ListMetadataStores` `` | 列出 Location 的 MetadataStores。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.MetadataService.PurgeArtifacts` `` | 清除 Artifacts。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.MetadataService.PurgeContexts` `` | 清除 Context。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.MetadataService.PurgeExecutions` `` | 清除 Execution。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.MetadataService.QueryArtifactLineageSubgraph` `` | 擷取 Artifact 的血緣，該血緣以透過 Event 邊連接的 Artifacts 與 Executions 表示，並以 LineageSubgraph 傳回。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.MetadataService.QueryContextLineageSubgraph` `` | 擷取指定 Context 內透過事件邊連接、以 LineageSubgraph 形式傳回的 Artifact 與 Execution。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.MetadataService.QueryExecutionInputsAndOutputs` `` | 以 LineageSubgraph 的形式，取得此 Execution 的輸入與輸出 Artifact 集合，該子圖亦包含 Execution 與相連的 Events。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.MetadataService.RemoveContextChildren` `` | 從父 Context 移除一組子 Context。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.MetadataService.UpdateArtifact` `` | 更新已儲存的 Artifact。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.MetadataService.UpdateContext` `` | 更新已儲存的 Context。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.MetadataService.UpdateExecution` `` | 更新已儲存的 Execution。 |

## `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.MigrationService`

| Methods ||
|---|---|
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.MigrationService.BatchMigrateResources` `` | 將資源從 ml.googleapis.com、automl.googleapis.com 和 datalabeling.googleapis.com 批次移轉至 Agent Platform。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.MigrationService.SearchMigratableResources` `` | 搜尋 automl.googleapis.com、datalabeling.googleapis.com 和 ml.googleapis.com 中所有可移轉至 Agent Platform 指定 Location 的資源。 |

## `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.ModelGardenService`

| Methods ||
|---|---|
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.ModelGardenService.AcceptPublisherModelEula` `` | 接受發布者模型的 EULA 接受狀態。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.ModelGardenService.CheckPublisherModelEulaAcceptance` `` | 檢查發布者模型的 EULA 接受狀態。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.ModelGardenService.Deploy` `` | 將模型部署至新的端點。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.ModelGardenService.DeployPublisherModel` (deprecated) `` | 部署發布者模型。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.ModelGardenService.EnableModel` `` | 若符合先決條件，便為專案啟用模型（例如： |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.ModelGardenService.ExportPublisherModel` `` | 將發布者模型匯出至使用者提供的 Google Cloud Storage 儲存桶。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.ModelGardenService.GetPublisherModel` `` | 取得 Model Garden 發布者模型。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.ModelGardenService.ListPublisherModels` `` | 列出 Model Garden 中的發布者模型。 |

## `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.ModelMonitoringService`

| Methods ||
|---|---|
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.ModelMonitoringService.CreateModelMonitor` `` | 建立 ModelMonitor。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.ModelMonitoringService.CreateModelMonitoringJob` `` | 建立 ModelMonitoringJob。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.ModelMonitoringService.DeleteModelMonitor` `` | 刪除 ModelMonitor。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.ModelMonitoringService.DeleteModelMonitoringJob` `` | 刪除 ModelMonitoringJob。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.ModelMonitoringService.GetModelMonitor` `` | 取得 ModelMonitor。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.ModelMonitoringService.GetModelMonitoringJob` `` | 取得 ModelMonitoringJob。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.ModelMonitoringService.ListModelMonitoringJobs` `` | 列出 ModelMonitoringJobs。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.ModelMonitoringService.ListModelMonitors` `` | 列出 Location 中的 ModelMonitors。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.ModelMonitoringService.SearchModelMonitoringAlerts` `` | 傳回 Model Monitoring 警示。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.ModelMonitoringService.SearchModelMonitoringStats` `` | 搜尋在指定時間範圍內產生的 Model Monitoring 統計資料。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.ModelMonitoringService.UpdateModelMonitor` `` | 更新 ModelMonitor。 |

## `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.ModelService`

| Methods ||
|---|---|
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.ModelService.BatchImportEvaluatedAnnotations` `` | 匯入外部產生的 EvaluatedAnnotations 清單。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.ModelService.BatchImportModelEvaluationSlices` `` | 匯入一份外部產生的 ModelEvaluationSlice 清單。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.ModelService.CopyModel` `` | 將既有的 Agent Platform Model 複製至指定的 Location。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.ModelService.DeleteModel` `` | 刪除 Model。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.ModelService.DeleteModelVersion` `` | 刪除 Model 版本。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.ModelService.ExportModel` `` | 將已訓練、可匯出的 Model 匯出至使用者指定的位置。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.ModelService.GetModel` `` | 取得 Model |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.ModelService.GetModelEvaluation` `` | 取得 ModelEvaluation。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.ModelService.GetModelEvaluationSlice` `` | 取得 ModelEvaluationSlice。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.ModelService.ImportModelEvaluation` `` | 匯入外部產生的 ModelEvaluation。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.ModelService.ListModelEvaluationSlices` `` | 列出 ModelEvaluation 中的 ModelEvaluationSlices。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.ModelService.ListModelEvaluations` `` | 列出 Model 中的 ModelEvaluations。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.ModelService.ListModelVersionCheckpoints` `` | 列出指定模型版本的檢查點。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.ModelService.ListModelVersions` `` | 列出指定模型的版本。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.ModelService.ListModels` `` | 列出 Location 中的 Models。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.ModelService.MergeVersionAliases` `` | 合併一組模型版本的別名。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.ModelService.RecommendSpec` `` | 取得 Model 的規格建議。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.ModelService.UpdateExplanationDataset` `` | 逐步更新範例模型所使用的資料集。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.ModelService.UpdateModel` `` | 更新模型。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.ModelService.UploadModel` `` | 將 Model 構件上傳至 Agent Platform。 |

## `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.NotebookService`

| Methods ||
|---|---|
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.NotebookService.AssignNotebookRuntime` `` | 為特定的 Notebook 檔案將 NotebookRuntime 指派給使用者。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.NotebookService.CreateNotebookExecutionJob` `` | 建立 NotebookExecutionJob。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.NotebookService.CreateNotebookRuntimeTemplate` `` | 建立 NotebookRuntimeTemplate。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.NotebookService.DeleteNotebookExecutionJob` `` | 刪除 NotebookExecutionJob。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.NotebookService.DeleteNotebookRuntime` `` | 刪除 NotebookRuntime。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.NotebookService.DeleteNotebookRuntimeTemplate` `` | 刪除 NotebookRuntimeTemplate。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.NotebookService.GetNotebookExecutionJob` `` | 取得 NotebookExecutionJob。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.NotebookService.GetNotebookRuntime` `` | 取得 NotebookRuntime。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.NotebookService.GetNotebookRuntimeTemplate` `` | 取得 NotebookRuntimeTemplate。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.NotebookService.ListNotebookExecutionJobs` `` | 列出某個位置中的 NotebookExecutionJobs。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.NotebookService.ListNotebookRuntimeTemplates` `` | 列出指定位置中的 NotebookRuntimeTemplate。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.NotebookService.ListNotebookRuntimes` `` | 列出 Location 中的 NotebookRuntimes。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.NotebookService.StartNotebookRuntime` `` | 啟動 NotebookRuntime。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.NotebookService.StopNotebookRuntime` `` | 停止 NotebookRuntime。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.NotebookService.UpdateNotebookRuntimeTemplate` `` | 更新 NotebookRuntimeTemplate。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.NotebookService.UpgradeNotebookRuntime` `` | 升級 NotebookRuntime。 |

## `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.OnlineEvaluatorService`

| Methods ||
|---|---|
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.OnlineEvaluatorService.ActivateOnlineEvaluator` `` | 啟用 OnlineEvaluator。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.OnlineEvaluatorService.CreateOnlineEvaluator` `` | 在指定的專案與位置建立 OnlineEvaluator。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.OnlineEvaluatorService.DeleteOnlineEvaluator` `` | 刪除 OnlineEvaluator。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.OnlineEvaluatorService.GetOnlineEvaluator` `` | 取得 OnlineEvaluator 的詳細資料。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.OnlineEvaluatorService.ListOnlineEvaluators` `` | 列出指定專案與位置的 OnlineEvaluator。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.OnlineEvaluatorService.SuspendOnlineEvaluator` `` | 暫停 OnlineEvaluator。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.OnlineEvaluatorService.UpdateOnlineEvaluator` `` | 更新 OnlineEvaluator 的欄位。 |

## `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.PersistentResourceService`

| Methods ||
|---|---|
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.PersistentResourceService.CreatePersistentResource` `` | 建立 PersistentResource。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.PersistentResourceService.DeletePersistentResource` `` | 刪除 PersistentResource。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.PersistentResourceService.GetPersistentResource` `` | 取得 PersistentResource。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.PersistentResourceService.ListPersistentResources` `` | 列出 Location 中的 PersistentResources。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.PersistentResourceService.RebootPersistentResource` `` | 重新啟動 PersistentResource。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.PersistentResourceService.UpdatePersistentResource` `` | 更新 PersistentResource。 |

## `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.PipelineService`

| Methods ||
|---|---|
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.PipelineService.BatchCancelPipelineJobs` `` | 批次取消 PipelineJobs。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.PipelineService.BatchDeletePipelineJobs` `` | 批次刪除 PipelineJobs。該作業不可分割。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.PipelineService.CancelPipelineJob` `` | 取消 PipelineJob。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.PipelineService.CancelTrainingPipeline` `` | 取消 TrainingPipeline。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.PipelineService.CreatePipelineJob` `` | 建立 PipelineJob。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.PipelineService.CreateTrainingPipeline` `` | 建立 TrainingPipeline。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.PipelineService.DeletePipelineJob` `` | 刪除 PipelineJob。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.PipelineService.DeleteTrainingPipeline` `` | 刪除 TrainingPipeline。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.PipelineService.GetPipelineJob` `` | 取得 PipelineJob。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.PipelineService.GetTrainingPipeline` `` | 取得 TrainingPipeline。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.PipelineService.ListPipelineJobs` `` | 列出某個位置中的 PipelineJob。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.PipelineService.ListTrainingPipelines` `` | 列出某個 Location 中的 TrainingPipelines。 |

## `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.PredictionService`

| Methods ||
|---|---|
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.PredictionService.ChatCompletions` `` | 公開與 OpenAI 相容的聊天完成端點。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.PredictionService.CountTokens` `` | 執行 token 計數。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.PredictionService.DeleteResponse` `` | 刪除端點的回應。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.PredictionService.DirectPredict` `` | 對 Vertex 第一方產品與框架的 gRPC 模型伺服器執行一元線上預測請求。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.PredictionService.DirectRawPredict` `` | 對自訂容器的 gRPC 模型伺服器執行一元線上預測請求。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.PredictionService.EmbedContent` `` | 使用多模態輸入嵌入內容。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.PredictionService.Explain` `` | 執行線上解說。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.PredictionService.GenerateContent` `` | 使用多模態輸入產生內容。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.PredictionService.GetResponse` `` | 取得端點的回應。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.PredictionService.Predict` `` | 執行線上推論。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.PredictionService.PredictLongRunning` `` |   |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.PredictionService.RawPredict` `` | 使用任意 HTTP 承載執行線上預測。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.PredictionService.ServerStreamingPredict` `` | 為 Vertex LLM 串流執行伺服器端串流線上預測請求。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.PredictionService.StreamDirectPredict` `` | 對 Vertex 第一方產品與框架的 gRPC 模型伺服器執行串流線上預測請求。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.PredictionService.StreamDirectRawPredict` `` | 對自訂容器的 gRPC 模型伺服器執行串流線上預測請求。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.PredictionService.StreamGenerateContent` `` | 使用多模態輸入產生內容，並支援串流。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.PredictionService.StreamRawPredict` `` | 使用任意 HTTP 酬載執行串流線上預測。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.PredictionService.StreamingPredict` (deprecated) `` | 已淘汰：已重新命名為 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.PredictionService.StreamDirectPredict`。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.PredictionService.StreamingRawPredict` `` | 透過 gRPC 執行串流線上預測請求。 |

## `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.ReasoningEngineExecutionService`

| Methods ||
|---|---|
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.ReasoningEngineExecutionService.AsyncQueryReasoningEngine` `` | 使用推理引擎執行非同步查詢。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.ReasoningEngineExecutionService.BidiInvokeReasoningEngine` `` | 使用任意 WebSocket 請求呼叫推理引擎，以進行雙向串流 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.ReasoningEngineExecutionService.CancelAsyncQueryReasoningEngine` `` | 取消 AsyncQueryReasoningEngine 作業。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.ReasoningEngineExecutionService.InvokeReasoningEngine` `` | 使用任意 HTTP 請求叫用推理引擎，適用於單一呼叫與伺服器端串流兩種情況。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.ReasoningEngineExecutionService.QueryReasoningEngine` `` | 使用推理引擎執行查詢。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.ReasoningEngineExecutionService.StreamQueryReasoningEngine` `` | 使用推理引擎串流查詢。 |

## `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.ReasoningEngineRuntimeRevisionService`

| Methods ||
|---|---|
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.ReasoningEngineRuntimeRevisionService.DeleteReasoningEngineRuntimeRevision` `` | 刪除推理引擎修訂版本。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.ReasoningEngineRuntimeRevisionService.GetReasoningEngineRuntimeRevision` `` | 取得推理引擎執行階段修訂版本。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.ReasoningEngineRuntimeRevisionService.ListReasoningEngineRuntimeRevisions` `` | 列出推理引擎中的執行階段修訂版本。 |

## `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.ReasoningEngineService`

| Methods ||
|---|---|
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.ReasoningEngineService.CreateReasoningEngine` `` | 建立推理引擎。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.ReasoningEngineService.DeleteReasoningEngine` `` | 刪除推理引擎。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.ReasoningEngineService.GetReasoningEngine` `` | 取得推理引擎。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.ReasoningEngineService.ListReasoningEngines` `` | 列出某個位置中的推理引擎。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.ReasoningEngineService.UpdateReasoningEngine` `` | 更新推理引擎。 |

## `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.SandboxEnvironmentExecutionService`

| Methods ||
|---|---|
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.SandboxEnvironmentExecutionService.AuthorizeSandboxEnvironmentAccess` `` | 檢查呼叫者是否有權存取沙箱環境。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.SandboxEnvironmentExecutionService.BidiExecuteSandboxEnvironment` `` | 使用沙箱環境以雙向串流執行。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.SandboxEnvironmentExecutionService.ExecuteCode` `` | 以無狀態方式執行程式碼。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.SandboxEnvironmentExecutionService.ExecuteSandboxEnvironment` `` | 使用沙箱環境執行。 |

## `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.SandboxEnvironmentService`

| Methods ||
|---|---|
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.SandboxEnvironmentService.CreateSandboxEnvironment` `` | 在指定的推理引擎中建立 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.SandboxEnvironment`。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.SandboxEnvironmentService.CreateSandboxEnvironmentTemplate` `` | 在指定的推理引擎中建立 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.SandboxEnvironmentTemplate`。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.SandboxEnvironmentService.DeleteSandboxEnvironment` `` | 刪除指定的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.SandboxEnvironment`。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.SandboxEnvironmentService.DeleteSandboxEnvironmentSnapshot` `` | 刪除指定的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.SandboxEnvironmentSnapshot`。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.SandboxEnvironmentService.DeleteSandboxEnvironmentTemplate` `` | 刪除指定的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.SandboxEnvironmentTemplate`。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.SandboxEnvironmentService.GetSandboxEnvironment` `` | 取得指定的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.SandboxEnvironment` 的詳細資料。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.SandboxEnvironmentService.GetSandboxEnvironmentSnapshot` `` | 取得指定的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.SandboxEnvironmentSnapshot` 的詳細資料。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.SandboxEnvironmentService.GetSandboxEnvironmentTemplate` `` | 取得指定的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.SandboxEnvironmentTemplate` 的詳細資料。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.SandboxEnvironmentService.ListSandboxEnvironmentSnapshots` `` | 列出指定推理引擎中的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.SandboxEnvironmentSnapshot`。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.SandboxEnvironmentService.ListSandboxEnvironmentTemplates` `` | 列出指定推理引擎中的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.SandboxEnvironmentTemplate`。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.SandboxEnvironmentService.ListSandboxEnvironments` `` | 列出指定推理引擎中的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.SandboxEnvironment`。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.SandboxEnvironmentService.PauseSandboxEnvironment` `` | 暫停指定的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.SandboxEnvironment`。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.SandboxEnvironmentService.ResumeSandboxEnvironment` `` | 繼續指定的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.SandboxEnvironment`。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.SandboxEnvironmentService.SnapshotSandboxEnvironment` `` | 為指定的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.SandboxEnvironment` 資源建立快照，並建立 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.SandboxEnvironmentSnapshot` 資源。 |

## `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.ScheduleService`

| Methods ||
|---|---|
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.ScheduleService.CreateSchedule` `` | 建立 Schedule。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.ScheduleService.DeleteSchedule` `` | 刪除 Schedule。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.ScheduleService.GetSchedule` `` | 取得 Schedule。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.ScheduleService.ListSchedules` `` | 列出某個位置中的 Schedule。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.ScheduleService.PauseSchedule` `` | 暫停 Schedule。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.ScheduleService.ResumeSchedule` `` | 繼續已暫停的 Schedule，以開始排程新的執行作業。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.ScheduleService.UpdateSchedule` `` | 更新啟用中或已暫停的 Schedule。 |

## `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.SemanticGovernancePolicyEngineService`

| Methods ||
|---|---|
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.SemanticGovernancePolicyEngineService.DeprovisionSemanticGovernancePolicyEngine` `` | 解除佈建 SemanticGovernancePolicyEngine，並拆除相關的租戶專案、GKE 叢集與 PSC 服務附件。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.SemanticGovernancePolicyEngineService.GetSemanticGovernancePolicyEngine` `` | 取得 SemanticGovernancePolicyEngine。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.SemanticGovernancePolicyEngineService.UpdateSemanticGovernancePolicyEngine` `` | 更新 SemanticGovernancePolicyEngine。 |

## `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.SemanticGovernancePolicyService`

| Methods ||
|---|---|
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.SemanticGovernancePolicyService.CreateSemanticGovernancePolicy` `` | 建立 SemanticGovernancePolicy。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.SemanticGovernancePolicyService.DeleteSemanticGovernancePolicy` `` | 刪除 SemanticGovernancePolicy。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.SemanticGovernancePolicyService.GetSemanticGovernancePolicy` `` | 取得 SemanticGovernancePolicy。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.SemanticGovernancePolicyService.ListSemanticGovernancePolicies` `` | 列出指定位置中的 SemanticGovernancePolicy。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.SemanticGovernancePolicyService.UpdateSemanticGovernancePolicy` `` | 更新 SemanticGovernancePolicy。 |

## `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.ServingProfileService`

| Methods ||
|---|---|
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.ServingProfileService.CreateServingProfile` `` | 建立 ServingProfile。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.ServingProfileService.DeleteServingProfile` `` | 刪除 ServingProfile。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.ServingProfileService.GetServingProfile` `` | 取得 ServingProfile。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.ServingProfileService.ListServingProfiles` `` | 列出 Location 中的 ServingProfiles。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.ServingProfileService.UpdateServingProfile` `` | 更新 ServingProfile。 |

## `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.SessionService`

| Methods ||
|---|---|
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.SessionService.AppendEvent` `` | 將事件附加至指定的工作階段。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.SessionService.CreateSession` `` | 建立新的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.Session`。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.SessionService.DeleteSession` `` | 刪除指定的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.Session` 的詳細資料。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.SessionService.GetSession` `` | 取得指定的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.Session` 的詳細資料。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.SessionService.ListEvents` `` | 列出指定 Session 中的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.Event`。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.SessionService.ListSessions` `` | 列出指定推理引擎中的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.Session`。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.SessionService.UpdateSession` `` | 更新指定的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.Session`。 |

## `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.SkillRegistryService`

| Methods ||
|---|---|
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.SkillRegistryService.CreateSkill` `` | 建立 Skill。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.SkillRegistryService.DeleteSkill` `` | 刪除 Skill。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.SkillRegistryService.GetSkill` `` | 取得 Skill。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.SkillRegistryService.GetSkillRevision` `` | 取得 Skill 修訂版本。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.SkillRegistryService.ListSkillRevisions` `` | 列出某 Skill 的 Skill 修訂版本。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.SkillRegistryService.ListSkills` `` | 列出 Skill。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.SkillRegistryService.RetrieveSkills` `` | 擷取 Skill。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.SkillRegistryService.UpdateSkill` `` | 更新 Skill。 |

## `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.SpecialistPoolService`

| Methods ||
|---|---|
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.SpecialistPoolService.CreateSpecialistPool` `` | 建立 SpecialistPool。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.SpecialistPoolService.DeleteSpecialistPool` `` | 刪除 SpecialistPool 以及池中所有的 Specialist。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.SpecialistPoolService.GetSpecialistPool` `` | 取得 SpecialistPool。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.SpecialistPoolService.ListSpecialistPools` `` | 列出某個 Location 中的 SpecialistPool。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.SpecialistPoolService.UpdateSpecialistPool` `` | 更新 SpecialistPool。 |

## `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.TensorboardService`

| Methods ||
|---|---|
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.TensorboardService.BatchCreateTensorboardRuns` `` | 批次建立 TensorboardRuns。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.TensorboardService.BatchCreateTensorboardTimeSeries` `` | 批次建立屬於 TensorboardExperiment 的 TensorboardTimeSeries。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.TensorboardService.BatchReadTensorboardTimeSeriesData` `` | 讀取多個 TensorboardTimeSeries 的資料。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.TensorboardService.CreateTensorboard` `` | 建立 Tensorboard。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.TensorboardService.CreateTensorboardExperiment` `` | 建立 TensorboardExperiment。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.TensorboardService.CreateTensorboardRun` `` | 建立 TensorboardRun。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.TensorboardService.CreateTensorboardTimeSeries` `` | 建立 TensorboardTimeSeries。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.TensorboardService.DeleteTensorboard` `` | 刪除 Tensorboard。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.TensorboardService.DeleteTensorboardExperiment` `` | 刪除 TensorboardExperiment。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.TensorboardService.DeleteTensorboardRun` `` | 刪除 TensorboardRun。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.TensorboardService.DeleteTensorboardTimeSeries` `` | 刪除 TensorboardTimeSeries。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.TensorboardService.ExportTensorboardTimeSeriesData` `` | 匯出 TensorboardTimeSeries 的資料。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.TensorboardService.GetTensorboard` `` | 取得 Tensorboard。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.TensorboardService.GetTensorboardExperiment` `` | 取得 TensorboardExperiment。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.TensorboardService.GetTensorboardRun` `` | 取得 TensorboardRun。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.TensorboardService.GetTensorboardTimeSeries` `` | 取得 TensorboardTimeSeries。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.TensorboardService.ListTensorboardExperiments` `` | 列出 Location 中的 TensorboardExperiments。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.TensorboardService.ListTensorboardRuns` `` | 列出 Location 中的 TensorboardRuns。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.TensorboardService.ListTensorboardTimeSeries` `` | 列出 Location 中的 TensorboardTimeSeries。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.TensorboardService.ListTensorboards` `` | 列出位置中的 Tensorboard。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.TensorboardService.ReadTensorboardBlobData` `` | 取得 TensorboardBlobs 的位元組。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.TensorboardService.ReadTensorboardSize` `` | 傳回指定 TensorBoard 執行個體的儲存空間大小。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.TensorboardService.ReadTensorboardTimeSeriesData` `` | 讀取 TensorboardTimeSeries 的資料。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.TensorboardService.ReadTensorboardUsage` `` | 傳回指定 TensorBoard 執行個體的每月活躍使用者清單。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.TensorboardService.UpdateTensorboard` `` | 更新 Tensorboard。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.TensorboardService.UpdateTensorboardExperiment` `` | 更新 TensorboardExperiment。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.TensorboardService.UpdateTensorboardRun` `` | 更新 TensorboardRun。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.TensorboardService.UpdateTensorboardTimeSeries` `` | 更新 TensorboardTimeSeries。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.TensorboardService.WriteTensorboardExperimentData` `` | 寫入多個 TensorboardRun 中多個 TensorboardTimeSeries 的時間序列資料點。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.TensorboardService.WriteTensorboardRunData` `` | 將時間序列資料點寫入 TensorboardRun 下的多個 TensorboardTimeSeries。 |

## `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.VertexRagDataService`

| Methods ||
|---|---|
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.VertexRagDataService.BatchCreateRagDataSchemas` `` | 批次建立一個或多個 RagDataSchemas |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.VertexRagDataService.BatchCreateRagMetadata` `` | 批次建立一或多個 RagMetadata |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.VertexRagDataService.BatchDeleteRagDataSchemas` `` | 批次刪除一個或多個 RagDataSchemas |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.VertexRagDataService.BatchDeleteRagMetadata` `` | 批次刪除一或多個 RagMetadata。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.VertexRagDataService.CreateRagCorpus` `` | 建立 RagCorpus。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.VertexRagDataService.CreateRagDataSchema` `` | 建立 RagDataSchema。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.VertexRagDataService.CreateRagMetadata` `` | 建立 RagMetadata。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.VertexRagDataService.DeleteRagCorpus` `` | 刪除 RagCorpus。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.VertexRagDataService.DeleteRagDataSchema` `` | 刪除 RagDataSchema。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.VertexRagDataService.DeleteRagFile` `` | 刪除 RagFile。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.VertexRagDataService.DeleteRagMetadata` `` | 刪除 RagMetadata。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.VertexRagDataService.GetRagCorpus` `` | 取得 RagCorpus。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.VertexRagDataService.GetRagDataSchema` `` | 取得 RagDataSchema。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.VertexRagDataService.GetRagEngineConfig` `` | 取得 RagEngineConfig。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.VertexRagDataService.GetRagFile` `` | 取得 RagFile。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.VertexRagDataService.GetRagMetadata` `` | 取得 RagMetadata。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.VertexRagDataService.ImportRagFiles` `` | 將檔案從 Google Cloud Storage 或 Google Drive 匯入 RagCorpus。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.VertexRagDataService.ListRagCorpora` `` | 列出 Location 中的 RagCorpora。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.VertexRagDataService.ListRagDataSchemas` `` | 列出 Location 中的 RagDataSchemas。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.VertexRagDataService.ListRagFiles` `` | 列出 RagCorpus 中的 RagFiles。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.VertexRagDataService.ListRagMetadata` `` | 列出 RagFile 中的 RagMetadata。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.VertexRagDataService.UpdateRagCorpus` `` | 更新 RagCorpus。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.VertexRagDataService.UpdateRagEngineConfig` `` | 更新 RagEngineConfig。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.VertexRagDataService.UpdateRagMetadata` `` | 更新 RagMetadata。 |

## `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.VertexRagService`

| Methods ||
|---|---|
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.VertexRagService.AskContexts` `` | RAG 代理式檢索詢問 API。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.VertexRagService.AsyncRetrieveContexts` `` | 為查詢擷取相關上下文的非同步 API。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.VertexRagService.AugmentPrompt` `` | 根據輸入的提示詞，回傳來自 Vertex RagStore 的擴增提示詞，以引導 LLM 產生有根據的回應。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.VertexRagService.CorroborateContent` `` | 根據輸入文字，傳回一個評估該文字事實性的分數。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.VertexRagService.RetrieveContexts` `` | 擷取與查詢相關的上下文。 |

## `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.VizierService`

| Methods ||
|---|---|
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.VizierService.AddTrialMeasurement` `` | 為 Trial 新增目標指標的量測結果。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.VizierService.CheckTrialEarlyStoppingState` `` | 檢查 Trial 是否應停止。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.VizierService.CompleteTrial` `` | 將 Trial 標示為完成。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.VizierService.CreateStudy` `` | 建立 Study。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.VizierService.CreateTrial` `` | 將使用者提供的 Trial 新增至 Study。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.VizierService.DeleteStudy` `` | 刪除 Study。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.VizierService.DeleteTrial` `` | 刪除 Trial。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.VizierService.GetStudy` `` | 依名稱取得 Study。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.VizierService.GetTrial` `` | 取得 Trial。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.VizierService.ListOptimalTrials` `` | 列出多目標 Study 的 Pareto 最佳 Trial，或單目標 Study 的最佳 Trial。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.VizierService.ListStudies` `` | 列出與相關專案關聯的區域中的所有研究。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.VizierService.ListTrials` `` | 列出與 Study 相關聯的 Trial。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.VizierService.LookupStudy` `` | 使用使用者定義的 display_name 欄位（而非完整資源名稱）查詢 Study。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.VizierService.StopTrial` `` | 停止 Trial。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1beta1#google.cloud.aiplatform.v1beta1.VizierService.SuggestTrials` `` | 將一個或多個 Trial 新增至 Study，參數值由 Agent Platform Vizier 建議。 |

## `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.iam.v1#google.iam.v1.IAMPolicy`

| Methods ||
|---|---|
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.iam.v1#google.iam.v1.IAMPolicy.GetIamPolicy` `` | 取得資源的存取控制政策。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.iam.v1#google.iam.v1.IAMPolicy.SetIamPolicy` `` | 在指定資源上設定存取控管政策。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.iam.v1#google.iam.v1.IAMPolicy.TestIamPermissions` `` | 傳回呼叫者在指定資源上擁有的權限。 |

## `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.learning.vertex.api.interactions.v1#google.learning.vertex.api.interactions.v1.InteractionsService`

| Methods ||
|---|---|
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.learning.vertex.api.interactions.v1#google.learning.vertex.api.interactions.v1.InteractionsService.CancelInteraction` `` | 取消互動。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.learning.vertex.api.interactions.v1#google.learning.vertex.api.interactions.v1.InteractionsService.CancelInteractionHttp` `` | 依 ID 取消互動。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.learning.vertex.api.interactions.v1#google.learning.vertex.api.interactions.v1.InteractionsService.CreateInteraction` `` | 建立互動。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.learning.vertex.api.interactions.v1#google.learning.vertex.api.interactions.v1.InteractionsService.CreateInteractionHttp` `` | 建立新的互動。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.learning.vertex.api.interactions.v1#google.learning.vertex.api.interactions.v1.InteractionsService.CreateInteractionStream` `` | 建立互動並串流回應。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.learning.vertex.api.interactions.v1#google.learning.vertex.api.interactions.v1.InteractionsService.DeleteInteraction` (deprecated) `` | 刪除互動。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.learning.vertex.api.interactions.v1#google.learning.vertex.api.interactions.v1.InteractionsService.GetInteraction` `` | 完整型別的 proto，為 GetInteraction 的一元版本，會傳回 Interaction proto。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.learning.vertex.api.interactions.v1#google.learning.vertex.api.interactions.v1.InteractionsService.GetInteractionHttp` `` | 根據其 `Interaction.id` 擷取單一互動的完整詳細資料。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.learning.vertex.api.interactions.v1#google.learning.vertex.api.interactions.v1.InteractionsService.GetInteractionStream` `` | 完整型別的 proto，為 GetInteraction 的串流版本，會傳回 Interaction proto。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.learning.vertex.api.interactions.v1#google.learning.vertex.api.interactions.v1.InteractionsService.ListInteractions` `` | 列出互動。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.learning.vertex.api.interactions.v1#google.learning.vertex.api.interactions.v1.InteractionsService.ListInteractionsHttp` `` | 列出互動。 |

## `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.learning.vertex.api.interactions.v1beta1#google.learning.vertex.api.interactions.v1beta1.InteractionsService`

| Methods ||
|---|---|
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.learning.vertex.api.interactions.v1beta1#google.learning.vertex.api.interactions.v1beta1.InteractionsService.CancelInteraction` `` | 取消互動。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.learning.vertex.api.interactions.v1beta1#google.learning.vertex.api.interactions.v1beta1.InteractionsService.CancelInteractionHttp` `` | 依 ID 取消互動。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.learning.vertex.api.interactions.v1beta1#google.learning.vertex.api.interactions.v1beta1.InteractionsService.CreateInteraction` `` | 建立互動。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.learning.vertex.api.interactions.v1beta1#google.learning.vertex.api.interactions.v1beta1.InteractionsService.CreateInteractionHttp` `` | 建立新的互動。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.learning.vertex.api.interactions.v1beta1#google.learning.vertex.api.interactions.v1beta1.InteractionsService.CreateInteractionStream` `` | 建立互動並串流回應。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.learning.vertex.api.interactions.v1beta1#google.learning.vertex.api.interactions.v1beta1.InteractionsService.DeleteInteraction` (deprecated) `` | 刪除互動。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.learning.vertex.api.interactions.v1beta1#google.learning.vertex.api.interactions.v1beta1.InteractionsService.GetInteraction` `` | 完整型別的 proto，為 GetInteraction 的一元版本，會傳回 Interaction proto。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.learning.vertex.api.interactions.v1beta1#google.learning.vertex.api.interactions.v1beta1.InteractionsService.GetInteractionHttp` `` | 根據其 `Interaction.id` 擷取單一互動的完整詳細資料。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.learning.vertex.api.interactions.v1beta1#google.learning.vertex.api.interactions.v1beta1.InteractionsService.GetInteractionStream` `` | 完整型別的 proto，為 GetInteraction 的串流版本，會傳回 Interaction proto。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.learning.vertex.api.interactions.v1beta1#google.learning.vertex.api.interactions.v1beta1.InteractionsService.ListInteractions` `` | 列出互動。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.learning.vertex.api.interactions.v1beta1#google.learning.vertex.api.interactions.v1beta1.InteractionsService.ListInteractionsHttp` `` | 列出互動。 |

## `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.learning.vertex.api.interactions.v1beta1#google.learning.vertex.api.interactions.v1beta1.VoicesHttpService`

| Methods ||
|---|---|

## `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.learning.vertex.api.interactions.v1beta1#google.learning.vertex.api.interactions.v1beta1.VoicesService`

| Methods ||
|---|---|

## `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.longrunning#google.longrunning.Operations`

| Methods ||
|---|---|
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.longrunning#google.longrunning.Operations.CancelOperation` `` | 對長時間執行的作業啟動非同步取消。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.longrunning#google.longrunning.Operations.DeleteOperation` `` | 刪除長時間執行的作業。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.longrunning#google.longrunning.Operations.GetOperation` `` | 取得長時間執行作業的最新狀態。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.longrunning#google.longrunning.Operations.ListOperations` `` | 列出符合請求中指定篩選條件的作業。 |
| `` `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.longrunning#google.longrunning.Operations.WaitOperation` `` | 等待指定的長時間執行作業完成，或達到指定的逾時上限，並傳回最新狀態。 |