---
title: "查詢索引（公開端點）"
original_title: "Query Index Public Endpoint"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/query-index-public-endpoint"
lastmod: "2026-11-20T00:24:58+00:00"
---

建立並部署索引後，您可以執行查詢來取得
最近鄰居。

以下提供一些比對查詢的範例，使用 k 近鄰演算法（k-NN）尋找最接近的近鄰。

## 公開端點的查詢範例

### Python

若要瞭解如何安裝或更新 Vertex AI SDK for Python，請參閱[安裝 Vertex AI SDK for Python](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk)。

如需更多資訊，請參閱
[Python API 參考文件](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest.md.txt)。

    def vector_search_find_neighbors(
        project: str,
        location: str,
        index_endpoint_name: str,
        deployed_index_id: str,
        queries: List[List[float]],
        num_neighbors: int,
    ) -> List[
        List[aiplatform.matching_engine.matching_engine_index_endpoint.MatchNeighbor]
    ]:
        """Query the vector search index.

        Args:
            project (str): Required. Project ID
            location (str): Required. The region name
            index_endpoint_name (str): Required. Index endpoint to run the query
            against.
            deployed_index_id (str): Required. The ID of the DeployedIndex to run
            the queries against.
            queries (List[List[float]]): Required. A list of queries. Each query is
            a list of floats, representing a single embedding.
            num_neighbors (int): Required. The number of neighbors to return.

        Returns:
            List[List[aiplatform.matching_engine.matching_engine_index_endpoint.MatchNeighbor]] - A list of nearest neighbors for each query.
        """
        # Initialize the Vertex AI client
        aiplatform.init(project=project, location=location)

        # Create the index endpoint instance from an existing endpoint.
        my_index_endpoint = aiplatform.MatchingEngineIndexEndpoint(
            index_endpoint_name=index_endpoint_name
        )

        # Query the index endpoint for the nearest neighbors.
        return my_index_endpoint.find_neighbors(
            deployed_index_id=deployed_index_id,
            queries=queries,
            num_neighbors=num_neighbors,
        )

### 命令列


下列的 `publicEndpointDomainName` 可在
[部署](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/deploy-index-public.md.txt)頁面找到，格式為
`<number>.<region>-<number>.vdb.vertexai.goog`。


      $ curl -X POST -H "Content-Type: application/json" -H "Authorization: Bearer `gcloud auth print-access-token`" https://1957880287.us-central1-181224308459.vdb.vertexai.goog/v1/projects/181224308459/locations/us-central1/indexEndpoints/3370566089086861312:findNeighbors -d '{deployed_index_id: "test_index_public1", queries: [{datapoint: {datapoint_id: "0", feature_vector: [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]}, neighbor_count: 5}]}'
      

此 curl 範例示範如何從 `http(s)` 用戶端呼叫，
不過公開端點同時支援 RESTful 與
`grpc_cli` 雙協定。


      $ curl -X POST -H "Content-Type: application/json" -H "Authorization: Bearer `gcloud auth print-access-token`" https://1957880287.us-central1-181224308459.vdb.vertexai.goog/v1/projects/${PROJECT_ID}/locations/us-central1/indexEndpoints/${INDEX_ENDPOINT_ID}:readIndexDatapoints -d '{deployed_index_id:"test_index_public1", ids: ["606431", "896688"]}'
      
此 curl 範例示範如何使用 [token 與數值限制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/filtering.md.txt)進行查詢。


      $ curl -X POST -H "Content-Type: application/json" -H "Authorization: Bearer `gcloud auth print-access-token`"  https://${PUBLIC_ENDPOINT_DOMAIN}/v1/projects/${PROJECT_ID}/locations/${LOCATION}/indexEndpoints/${INDEX_ENDPOINT_ID}:findNeighbors -d '{deployed_index_id:"${DEPLOYED_INDEX_ID}", queries: [{datapoint: {datapoint_id:"x", feature_vector: [1, 1], "sparse_embedding": {"values": [111.0,111.1,111.2], "dimensions": [10,20,30]}, numeric_restricts: [{namespace: "int-ns", value_int: -2, op: "GREATER"}, {namespace: "int-ns", value_int: 4, op: "LESS_EQUAL"}, {namespace: "int-ns", value_int: 0, op: "NOT_EQUAL"}], restricts: [{namespace: "color", allow_list: ["red"]}]}}]}'
      
### 控制台

使用下列指示，從控制台查詢部署到公開端點的索引。

1. 在 Google Cloud 控制台的 Agent Platform 區段中，前往 **Deploy and Use** 區段。選取 **Vector Search**。

   [前往
   Vector Search](https://console.cloud.google.com/agent-platform/matching-engine/indexes)
2. 選取您要查詢的索引。**Index info** 頁面隨即開啟。
3. 向下捲動至 **Deployed indexes** 區段，選取您要查詢的已部署索引。**Deployed index info** 頁面隨即開啟。
4. 在 **Query index** 區段中，選擇要以稠密嵌入值、稀疏嵌入值、混合嵌入值（稠密與稀疏嵌入）查詢，還是以特定資料點查詢。
5. 輸入您所選查詢類型的查詢參數。例如，如果您以稠密嵌入查詢，請輸入要查詢的嵌入向量。
6. 使用提供的 curl 指令執行查詢，或使用 Cloud Shell 執行。
7. 如果使用 Cloud Shell，請選取 **Run in Cloud Shell**。
8. 在 Cloud Shell 中執行。
9. 結果會傳回最近鄰居。

## 混合查詢

[混合搜尋](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/about-hybrid-search.md.txt)同時使用稠密與
稀疏嵌入，根據關鍵字搜尋與
語意搜尋的組合進行搜尋。

### Python

若要瞭解如何安裝或更新 Vertex AI SDK for Python，請參閱[安裝 Vertex AI SDK for Python](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk)。

如需更多資訊，請參閱
[Python API 參考文件](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest.md.txt)。

    def vector_search_find_neighbors_hybrid_queries(
        project: str,
        location: str,
        index_endpoint_name: str,
        deployed_index_id: str,
        num_neighbors: int,
    ) -> List[
        List[aiplatform.matching_engine.matching_engine_index_endpoint.MatchNeighbor]
    ]:
        """Query the vector search index using example hybrid queries.

        Args:
            project (str): Required. Project ID
            location (str): Required. The region name
            index_endpoint_name (str): Required. Index endpoint to run the query
            against.
            deployed_index_id (str): Required. The ID of the DeployedIndex to run
            the queries against.
            num_neighbors (int): Required. The number of neighbors to return.

        Returns:
            List[List[aiplatform.matching_engine.matching_engine_index_endpoint.MatchNeighbor]] - A list of nearest neighbors for each query.
        """
        # Initialize the Vertex AI client
        aiplatform.init(project=project, location=location)

        # Create the index endpoint instance from an existing endpoint.
        my_index_endpoint = aiplatform.MatchingEngineIndexEndpoint(
            index_endpoint_name=index_endpoint_name
        )

        # Query hybrid datapoints, sparse-only datapoints, and dense-only datapoints.
        hybrid_queries = [
            aiplatform.matching_engine.matching_engine_index_endpoint.HybridQuery(
                dense_embedding=[1, 2, 3],
                sparse_embedding_dimensions=[10, 20, 30],
                sparse_embedding_values=[1.0, 1.0, 1.0],
                rrf_ranking_alpha=0.5,
            ),
            aiplatform.matching_engine.matching_engine_index_endpoint.HybridQuery(
                dense_embedding=[1, 2, 3],
                sparse_embedding_dimensions=[10, 20, 30],
                sparse_embedding_values=[0.1, 0.2, 0.3],
            ),
            aiplatform.matching_engine.matching_engine_index_endpoint.HybridQuery(
                sparse_embedding_dimensions=[10, 20, 30],
                sparse_embedding_values=[0.1, 0.2, 0.3],
            ),
            aiplatform.matching_engine.matching_engine_index_endpoint.HybridQuery(
                dense_embedding=[1, 2, 3]
            ),
        ]

        return my_index_endpoint.find_neighbors(
            deployed_index_id=deployed_index_id,
            queries=hybrid_queries,
            num_neighbors=num_neighbors,
        )

## 含篩選與 crowding 的查詢

[篩選向量比對結果](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/filtering.md.txt)可讓您將
最近鄰居結果限制在特定類別。篩選器也可以指定
要從結果中排除的類別。

[每 crowding 近鄰上限](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/update-rebuild-index.md.txt#upsert-crowding)
可以限制索引資料中任一單一 [crowding 標籤](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/format-structure.md.txt)傳回的結果數量，進而提高結果多樣性。

### Python

若要瞭解如何安裝或更新 Vertex AI SDK for Python，請參閱[安裝 Vertex AI SDK for Python](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk)。

如需更多資訊，請參閱
[Python API 參考文件](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest.md.txt)。

    def vector_search_find_neighbors_filtering_crowding(
        project: str,
        location: str,
        index_endpoint_name: str,
        deployed_index_id: str,
        queries: List[List[float]],
        num_neighbors: int,
        filter: List[aiplatform.matching_engine.matching_engine_index_endpoint.Namespace],
        numeric_filter: List[
            aiplatform.matching_engine.matching_engine_index_endpoint.NumericNamespace
        ],
        per_crowding_attribute_neighbor_count: int,
    ) -> List[
        List[aiplatform.matching_engine.matching_engine_index_endpoint.MatchNeighbor]
    ]:
        """Query the vector search index with filtering and crowding.

        Args:
            project (str): Required. Project ID
            location (str): Required. The region name
            index_endpoint_name (str): Required. Index endpoint to run the query
            against.
            deployed_index_id (str): Required. The ID of the DeployedIndex to run
            the queries against.
            queries (List[List[float]]): Required. A list of queries. Each query is
            a list of floats, representing a single embedding.
            num_neighbors (int): Required. The number of neighbors to return.
            filter (List[Namespace]): Required. A list of Namespaces for filtering
            the matching results. For example,
            [Namespace("color", ["red"], []), Namespace("shape", [], ["square"])]
            will match datapoints that satisfy "red color" but not include
            datapoints with "square shape".
            numeric_filter (List[NumericNamespace]): Required. A list of
            NumericNamespaces for filtering the matching results. For example,
            [NumericNamespace(name="cost", value_int=5, op="GREATER")] will limit
            the matching results to datapoints with cost greater than 5.
            per_crowding_attribute_neighbor_count (int): Required. The maximum
            number of returned matches with the same crowding tag.

        Returns:
            List[List[aiplatform.matching_engine.matching_engine_index_endpoint.MatchNeighbor]] - A list of nearest neighbors for each query.
        """
        # Initialize the Vertex AI client
        aiplatform.init(project=project, location=location)

        # Create the index endpoint instance from an existing endpoint.
        my_index_endpoint = aiplatform.MatchingEngineIndexEndpoint(
            index_endpoint_name=index_endpoint_name
        )

        # Query the index endpoint for the nearest neighbors.
        return my_index_endpoint.find_neighbors(
            deployed_index_id=deployed_index_id,
            queries=queries,
            num_neighbors=num_neighbors,
            filter=filter,
            numeric_filter=numeric_filter,
            per_crowding_attribute_neighbor_count=per_crowding_attribute_neighbor_count,
        )

### 命令列


下列的 `PUBLIC_ENDPOINT_DOMAIN` 可在
[已部署索引](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/deploy-index-public.md.txt)頁面找到，格式為
`<number>.<region>-<number>.vdb.vertexai.goog`。

此 curl 範例示範如何使用 [token 與數值限制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/filtering.md.txt)進行查詢。


      $ curl -X POST -H "Content-Type: application/json" -H "Authorization: Bearer `gcloud auth print-access-token`"  https://${PUBLIC_ENDPOINT_DOMAIN}/v1/projects/${PROJECT_ID}/locations/${LOCATION}/indexEndpoints/${INDEX_ENDPOINT_ID}:findNeighbors -d '{deployed_index_id:"${DEPLOYED_INDEX_ID}", queries: [{datapoint: {datapoint_id:"x", feature_vector: [1, 1], "sparse_embedding": {"values": [111.0,111.1,111.2], "dimensions": [10,20,30]}, numeric_restricts: [{namespace: "int-ns", value_int: -2, op: "GREATER"}, {namespace: "int-ns", value_int: 4, op: "LESS_EQUAL"}, {namespace: "int-ns", value_int: 0, op: "NOT_EQUAL"}], restricts: [{namespace: "color", allow_list: ["red"]}]}}]}'
      
## 影響效能的查詢階段設定

下列查詢階段參數在使用 Vector Search 時可能影響延遲、可用性與
成本。此指引適用於大多數情況。
不過，請務必針對您的設定進行實驗，確保它們符合
您的使用案例。

如需參數定義，請參閱[索引設定
參數](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/configuring-indexes)。

| 參數 | 說明 | 對效能的影響 |
|---|---|---|
| `approximateNeighborsCount` | 告訴演算法要從每個分片擷取的近似結果數量。`approximateNeighborsCount` 的值應永遠大於 `setNeighborsCount` 的值。如果 `setNeighborsCount` 的值較小，建議 `approximateNeighborsCount` 取其 10 倍。對於較大的 `setNeighborsCount` 值，可以使用較小的倍數。此欄位對應的 REST API 名稱是 **`approximate_neighbor_count`**。 | 提高 `approximateNeighborsCount` 的值可能以下列方式影響效能：- 召回率：提高 - 延遲：可能增加 - 可用性：無影響 - 成本：可能增加，因為搜尋期間處理的資料更多 降低 `approximateNeighborsCount` 的值可能以下列方式影響效能：- 召回率：降低 - 延遲：可能減少 - 可用性：無影響 - 成本：可能降低，因為搜尋期間處理的資料更少 |
| `setNeighborCount` | 指定您希望查詢傳回的結果數量。此欄位對應的 REST API 名稱是 **`neighbor_count`**。 | 在大多數使用案例中，小於或等於 300 的值都能保持良好效能。對於更大的值，請針對您的特定使用案例進行測試。 |
| `fractionLeafNodesToSearch` | 控制搜尋最近鄰居時要造訪的葉節點百分比。這與 `leafNodeEmbeddingCount` 有關：每個葉節點的嵌入越多，每個葉節點要檢查的資料就越多。此欄位對應的 REST API 名稱是 **`fraction_leaf_nodes_to_search_override`**。 | *提高* `fractionLeafNodesToSearch` 的值可能以下列方式影響效能：- 召回率：提高 - 延遲：增加 - 可用性：無影響 - 成本：可能增加，因為較高的延遲會佔用更多機器資源 *降低* `fractionLeafNodesToSearch` 的值可能以下列方式影響效能：- 召回率：降低 - 延遲：減少 - 可用性：無影響 - 成本：可能降低，因為較低的延遲佔用的機器資源更少 |
