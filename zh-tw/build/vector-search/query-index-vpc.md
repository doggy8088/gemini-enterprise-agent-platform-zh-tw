---
title: "查詢索引（VPC）"
original_title: "Query Index VPC"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/query-index-vpc"
lastmod: "2026-11-20T00:25:24+00:00"
---

部署 VPC 網路對等互連或
Private Service Connect 索引端點後，查詢方式會
依其部署方式略有不同：

- [Private Service Connect 自動化](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/query-index-vpc.md.txt#psc-automation)
- [Private Service Connect 手動設定](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/query-index-vpc.md.txt#psc-manual)
- [VPC 網路對等互連](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/query-index-vpc.md.txt#vpc)

## 以 Private Service Connect 自動化部署

對於[以 Private Service Connect 自動化部署](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/private-service-connect.md.txt#deploy-index-automatic)的 `IndexEndpoints`，
Python SDK 會自動將 Private Service Connect
網路對應到適當的端點。如果不使用 Python SDK，您必須
直接連線到為您的端點建立的 IP 位址，並依照
[查詢 Private Service Connect 手動部署](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/query-index-vpc.md.txt#psc-manual)的指示操作。

### Python

若要瞭解如何安裝或更新 Vertex AI SDK for Python，請參閱[安裝 Vertex AI SDK for Python](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk)。

如需更多資訊，請參閱
[Python API 參考文件](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest.md.txt)。

    def vector_search_match_psc_automation(
        project: str,
        location: str,
        index_endpoint_name: str,
        deployed_index_id: str,
        queries: List[List[float]],
        num_neighbors: int,
        psc_network: str,
    ) -> List[List[aiplatform.matching_engine.matching_engine_index_endpoint.MatchNeighbor]]:
        """Query the vector search index deployed with PSC automation.

        Args:
            project (str): Required. Project ID
            location (str): Required. The region name
            index_endpoint_name (str): Required. Index endpoint to run the query
            against. The endpoint must be a private endpoint.
            deployed_index_id (str): Required. The ID of the DeployedIndex to run
            the queries against.
            queries (List[List[float]]): Required. A list of queries. Each query is
            a list of floats, representing a single embedding.
            num_neighbors (int): Required. The number of neighbors to return.
            ip_address (str): Required. The IP address of the PSC endpoint. Obtained
            from the created compute address used in the fordwarding rule to the
            endpoint's service attachment.
            psc_network (str): The network the endpoint was deployed to via PSC
            automation configuration. The format is
            projects/{project_id}/global/networks/{network_name}.

        Returns:
            List[List[aiplatform.matching_engine.matching_engine_index_endpoint.MatchNeighbor]] - A list of nearest neighbors for each query.
        """
        # Initialize the Vertex AI client
        aiplatform.init(project=project, location=location)

        # Create the index endpoint instance from an existing endpoint.
        my_index_endpoint = aiplatform.MatchingEngineIndexEndpoint(
            index_endpoint_name=index_endpoint_name
        )

        # Query the index endpoint for matches.
        resp = my_index_endpoint.match(
            deployed_index_id=deployed_index_id,
            queries=queries,
            num_neighbors=num_neighbors,
            psc_network=psc_network
        )
        return resp

## 以 Private Service Connect 手動設定部署

對於[以手動設定連線部署](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/private-service-connect.md.txt#manual-connect)的 Private Service Connect `IndexEndpoints`，
您的端點是透過轉送到您端點的 Private Service Connect 服務附件的運算位址 IP 位址來存取。

如果尚不知道，您可以使用 [`gcloud ai index-endpoints describe`](https://docs.cloud.google.com/sdk/gcloud/reference/ai/index-endpoints/describe.md.txt)
與 [`gcloud compute forwarding-rules list`](https://docs.cloud.google.com/sdk/gcloud/reference/compute/forwarding-rules/list)
指令，取得轉送到服務附件 URI 的 IP 位址。

請進行下列替換：

- <var translate="no">INDEX_ENDPOINT_ID</var>：完整格式的索引端點 ID。
- <var translate="no">REGION</var>：您的索引端點部署所在的區域。

```bash
SERVICE_ATTACHMENT_URI=`gcloud ai index-endpoints describe INDEX_ENDPOINT_ID \
  --region=REGION \
  --format="value(deployedIndexes.privateEndpoints.serviceAttachment)"`

gcloud compute forwarding-rules list --filter="TARGET:${SERVICE_ATTACHMENT_URI}"
```

輸出會包含查詢
`IndexEndpoint` 時要使用的內部 IP 位址。

### Python

若要瞭解如何安裝或更新 Vertex AI SDK for Python，請參閱[安裝 Vertex AI SDK for Python](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk)。

如需更多資訊，請參閱
[Python API 參考文件](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest.md.txt)。

    def vector_search_match_psc_manual(
        project: str,
        location: str,
        index_endpoint_name: str,
        deployed_index_id: str,
        queries: List[List[float]],
        num_neighbors: int,
        ip_address: str,
    ) -> List[List[aiplatform.matching_engine.matching_engine_index_endpoint.MatchNeighbor]]:
        """Query the vector search index deployed with PSC manual configuration.

        Args:
            project (str): Required. Project ID
            location (str): Required. The region name
            index_endpoint_name (str): Required. Index endpoint to run the query
            against. The endpoint must be a private endpoint.
            deployed_index_id (str): Required. The ID of the DeployedIndex to run
            the queries against.
            queries (List[List[float]]): Required. A list of queries. Each query is
            a list of floats, representing a single embedding.
            num_neighbors (int): Required. The number of neighbors to return.
            ip_address (str): Required. The IP address of the PSC endpoint. Obtained
            from the created compute address used in the forwarding rule to the
            endpoint's service attachment.

        Returns:
            List[List[aiplatform.matching_engine.matching_engine_index_endpoint.MatchNeighbor]] - A list of nearest neighbors for each query.
        """
        # Initialize the Vertex AI client
        aiplatform.init(project=project, location=location)

        # Create the index endpoint instance from an existing endpoint.
        my_index_endpoint = aiplatform.MatchingEngineIndexEndpoint(
            index_endpoint_name=index_endpoint_name
        )

        # Set the IP address of the PSC endpoint.
        my_index_endpoint.private_service_connect_ip_address = ip_address

        # Query the index endpoint for matches.
        resp = my_index_endpoint.match(
            deployed_index_id=deployed_index_id,
            queries=queries,
            num_neighbors=num_neighbors
        )
        return resp

### 命令列


若要查詢 `DeployedIndex`，請連線到其連接埠 `10000` 上的 `TARGET_IP`，並呼叫 `Match` 或
`BatchMatch` 方法。此外，您也可以使用特定的嵌入 ID 進行查詢。


下列範例使用開放原始碼工具 `grpc_cli`，將 gRPC
請求傳送到已部署的索引伺服器。
在第一個範例中，您使用 `Match` 方法傳送單一查詢。

<br />

    ./grpc_cli call ${TARGET_IP}:10000 google.cloud.aiplatform.container.v1.MatchService.Match 'deployed_index_id: "${DEPLOYED_INDEX_ID}", float_val: [-0.1,..]'
      
在第二個範例中，您將兩個獨立的查詢合併到同一個 `BatchMatch` 請求中。

    ./grpc_cli call ${TARGET_IP}:10000 google.cloud.aiplatform.container.v1.MatchService.BatchMatch 'requests: [{deployed_index_id: "${DEPLOYED_INDEX_ID}", requests: [{deployed_index_id: "${DEPLOYED_INDEX_ID}", float_val: [-0.1,..]}, {deployed_index_id: "${DEPLOYED_INDEX_ID}", float_val: [-0.2,..]}]}]'
      
您必須從在與[該服務對等互連的同一個
VPC](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/vpc.md.txt#vpc-network-peering-setup)中執行的用戶端呼叫這些 API。

若要使用 `embedding_id` 執行查詢，請使用下列範例。

    ./grpc_cli call ${TARGET_IP}:10000  google.cloud.aiplatform.container.v1.MatchService.Match "deployed_index_id:'"test_index1"',embedding_id: '"606431"'"

在此範例中，您使用 [token 與數值限制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/filtering.md.txt)傳送查詢。

    ./grpc_cli call ${TARGET_IP}:10000 google.cloud.aiplatform.container.v1.MatchService.Match 'deployed_index_id: "${DEPLOYED_INDEX_ID}", float_val: [1, 1], "sparse_embedding": {"values": [111.0,111.1,111.2], "dimensions": [10,20,30]}, numeric_restricts: [{name: "double-ns", value_double: 0.3, op: LESS_EQUAL}, {name: "double-ns", value_double: -1.2, op: GREATER}, {name: "double-ns", value_double: 0., op: NOT_EQUAL}], restricts: [{name: "color", allow_tokens: ["red"]}]'

如需瞭解詳情，請參閱[用戶端程式庫說明](https://cloud.google.com/apis/docs/client-libraries-explained)。

### 控制台

使用下列指示，從控制台查詢 VPC 索引。

1. 在 Google Cloud 控制台的 Agent Platform 區段中，前往 **Deploy and Use** 區段。選取 **Vector Search**

   [前往
   Vector Search](https://console.cloud.google.com/agent-platform/matching-engine/indexes)
2. 選取您要查詢的 VPC 索引。**Index info** 頁面隨即開啟。
3. 向下捲動至 **Deployed indexes** 區段，選取您要查詢的已部署索引。**Deployed index info** 頁面隨即開啟。
4. 在 **Query index** 區段中，選取您的查詢參數。您可以選擇以向量查詢，或以特定資料點查詢。
5. 使用開放原始碼工具 grpc_cli 執行查詢，或使用 Agent Platform SDK for Python 執行。

## 以 VPC 網路對等互連部署

### Python

若要瞭解如何安裝或更新 Vertex AI SDK for Python，請參閱[安裝 Vertex AI SDK for Python](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk)。

如需更多資訊，請參閱
[Python API 參考文件](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest.md.txt)。

**注意：** Python SDK 會自動查得以 VPC 網路對等互連部署的
`IndexEndpoint` 的 IP 位址。

    def vector_search_match_hybrid_queries(
        project: str,
        location: str,
        index_endpoint_name: str,
        deployed_index_id: str,
        num_neighbors: int,
    ) -> List[List[aiplatform.matching_engine.matching_engine_index_endpoint.MatchNeighbor]]:
        """Query the vector search index.

        Args:
            project (str): Required. Project ID
            location (str): Required. The region name
            index_endpoint_name (str): Required. Index endpoint to run the query
            against. The endpoint must be a private endpoint.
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

        # Example queries containing hybrid datapoints, sparse-only datapoints, and
        # dense-only datapoints.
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

        # Query the index endpoint for matches.
        resp = my_index_endpoint.match(
            deployed_index_id=deployed_index_id,
            queries=hybrid_queries,
            num_neighbors=num_neighbors,
        )
        return resp

### 命令列

每個 `DeployedIndex` 都有一個 `TARGET_IP`，您可以在您的 [`IndexEndpoints` 清單](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/deploy-index-public.md.txt#list-index-endpoints)中擷取。


若要查詢 `DeployedIndex`，請連線到其連接埠 `10000` 上的 `TARGET_IP`，並呼叫 `Match` 或
`BatchMatch` 方法。此外，您也可以使用特定的嵌入 ID 進行查詢。


下列範例使用開放原始碼工具 `grpc_cli`，將 gRPC
請求傳送到已部署的索引伺服器。
在第一個範例中，您使用 `Match` 方法傳送單一查詢。

<br />

    ./grpc_cli call ${TARGET_IP}:10000 google.cloud.aiplatform.container.v1.MatchService.Match 'deployed_index_id: "${DEPLOYED_INDEX_ID}", float_val: [-0.1,..]'
      
在第二個範例中，您將兩個獨立的查詢合併到同一個 `BatchMatch` 請求中。

    ./grpc_cli call ${TARGET_IP}:10000 google.cloud.aiplatform.container.v1.MatchService.BatchMatch 'requests: [{deployed_index_id: "${DEPLOYED_INDEX_ID}", requests: [{deployed_index_id: "${DEPLOYED_INDEX_ID}", float_val: [-0.1,..]}, {deployed_index_id: "${DEPLOYED_INDEX_ID}", float_val: [-0.2,..]}]}]'
      
您必須從在與[該服務對等互連的同一個
VPC](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/vpc.md.txt#vpc-network-peering-setup)中執行的用戶端呼叫這些 API。

若要使用 `embedding_id` 執行查詢，請使用下列範例。

    ./grpc_cli call ${TARGET_IP}:10000  google.cloud.aiplatform.container.v1.MatchService.Match "deployed_index_id:'"test_index1"',embedding_id: '"606431"'"

在此範例中，您使用 [token 與數值限制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/filtering.md.txt)傳送查詢。

    ./grpc_cli call ${TARGET_IP}:10000 google.cloud.aiplatform.container.v1.MatchService.Match 'deployed_index_id: "${DEPLOYED_INDEX_ID}", float_val: [1, 1], "sparse_embedding": {"values": [111.0,111.1,111.2], "dimensions": [10,20,30]}, numeric_restricts: [{name: "double-ns", value_double: 0.3, op: LESS_EQUAL}, {name: "double-ns", value_double: -1.2, op: GREATER}, {name: "double-ns", value_double: 0., op: NOT_EQUAL}], restricts: [{name: "color", allow_tokens: ["red"]}]'

如需瞭解詳情，請參閱[用戶端程式庫說明](https://cloud.google.com/apis/docs/client-libraries-explained)。

### 控制台

使用下列指示，從控制台查詢 VPC 索引。

1. 在 Google Cloud 控制台的 Agent Platform 區段中，前往 **Deploy and Use** 區段。選取 **Vector Search**

   [前往
   Vector Search](https://console.cloud.google.com/agent-platform/matching-engine/indexes)
2. 選取您要查詢的 VPC 索引。**Index info** 頁面隨即開啟。
3. 向下捲動至 **Deployed indexes** 區段，選取您要查詢的已部署索引。**Deployed index info** 頁面隨即開啟。
4. 在 **Query index** 區段中，選取您的查詢參數。您可以選擇以向量查詢，或以特定資料點查詢。
5. 使用開放原始碼工具 grpc_cli 執行查詢，或使用 Agent Platform SDK for Python 執行。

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

## 後續步驟

- 瞭解如何[更新及重建您的索引](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/update-rebuild-index.md.txt)
- 瞭解如何[篩選向量比對結果](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/filtering.md.txt)
- 瞭解如何[監控索引](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/monitor.md.txt)
