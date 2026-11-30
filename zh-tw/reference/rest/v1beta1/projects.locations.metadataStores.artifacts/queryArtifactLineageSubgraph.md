---
title: "方法：projects.locations.metadataStores.artifacts.queryArtifactLineageSubgraph"
original_title: "Method: projects.locations.metadataStores.artifacts.queryArtifactLineageSubgraph"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.metadataStores.artifacts/queryArtifactLineageSubgraph"
lastmod: "2026-10-22T16:02:32+00:00"
---

**完整名稱**：projects.locations.metadataStores.artifacts.queryArtifactLineageSubgraph

擷取 Artifact 的血緣，該血緣以透過 Event 邊連接的 Artifacts 與 Executions 表示，並以 LineageSubgraph 傳回。

### 端點

get `https://{service-endpoint}/v1beta1/{artifact}:queryArtifactLineageSubgraph`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`artifact` `string` 必填。要擷取其 Lineage（以 LineageSubgraph 形式）的 Artifact 資源名稱。格式：`projects/{project}/locations/{location}/metadataStores/{metadatastore}/artifacts/{artifact}`

若要為 Context 傳回的 Artifact 數量、Execution 數量或事件數量超過 1000，請求可能會失敗並傳回 FAILED_PRECONDITION 錯誤。

### 查詢參數

`maxHops` `integer` 以距離指定 Artifact 的躍點數指定血緣圖的大小。負值：傳回 INVALID_ARGUMENT 錯誤。0：僅傳回輸入的 Artifact。未指定值：執行遞移閉包以傳回完整圖。
`filter` `string` 指定 Artifacts 須滿足才能納入 Lineage Subgraph 的布林條件之篩選器。定義篩選器查詢的語法以 <https://google.aip.dev/160> 為依據。支援的篩選器組如下：

- **attribute filtering**：例如：`display_name = "test"`。支援的欄位包括：`name`、`display_name`、`uri`、`state`、`schema_title`、`create_time` 與 `update_time`。時間欄位（例如 `create_time` 與 `update_time`）的值必須以 RFC-3339 格式指定。例如：`create_time = "2020-11-19T11:30:00-04:00"`
- **metadata field**：若要依中繼資料欄位篩選，請使用如下的走訪運算：`metadata.<fieldName>.<typeValue>`。例如：`metadata.field_1.number_value = 10.0`。若欄位名稱包含特殊字元（例如冒號），可將其嵌入雙引號內。例如：`metadata."field:1".number_value = 10.0`

上述各支援的篩選器類型可使用邏輯運算子 (`AND` \& `OR`) 組合。允許的最大巢狀運算式深度為 5。

例如：`display_name = "test" AND metadata.field1.bool_value = true`。

### 請求主體

請求主體必須為空。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/LineageSubgraph` 的執行個體。

### IAM 權限

在 `artifact` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.artifacts.get`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。
