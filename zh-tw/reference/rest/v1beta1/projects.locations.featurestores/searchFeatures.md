---
title: "方法：projects.locations.featurestores.searchFeatures"
original_title: "Method: projects.locations.featurestores.searchFeatures"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featurestores/searchFeatures"
lastmod: "2026-10-22T16:02:37+00:00"
---

**完整名稱**：projects.locations.featurestores.searchFeatures

搜尋指定專案中符合查詢條件的特徵。

### 端點

get `https://{service-endpoint}/v1beta1/{location}/featurestores:searchFeatures`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`location` `string` 必填。要搜尋特徵的位置資源名稱。格式：`projects/{project}/locations/{location}`

### 查詢參數

`query` `string` 由欄位限定查詢及／或欄位限定篩選條件以連接詞結合而成的查詢字串。欄位限定查詢與篩選條件可使用 `AND` 結合，形成連接詞。

欄位查詢的格式為 FIELD:QUERY。這會隱含檢查 QUERY 是否以子字串形式存在於特徵的 FIELD 之中。QUERY 與 FIELD 會轉換為一連串單字（亦即 token）以供比對。轉換方式如下：

- 移除前後空白，並將搜尋值切分為 token。非英數字元 `[a-zA-Z0-9]`、底線 `_` 或星號 `*` 的字元，皆視為 token 的分隔符號。`*` 視為萬用字元，可比對 token 內的字元。
- 忽略大小寫。
- 在 QUERY 的第一個 token 前方加上星號，並在最後一個 token 後方加上星號。

QUERY 必須是單一 token 或片語。片語是指以雙引號 (") 括住的一個或多個單字。使用片語時，單字的順序很重要。片語中的單字必須依序且連續比對。

欄位限定查詢支援下列 FIELD：

- `featureId`
- `description`
- `entityTypeId`

範例：

- `featureId: foo` --\> 比對 id 含有子字串 `foo` 的特徵（例如 `foo`、`foofeature`、`barfoo`）。
- `featureId: foo*feature` --\> 比對 id 含有子字串 `foo*feature` 的特徵（例如 `foobarfeature`）。
- `featureId: foo AND description: bar` --\> 比對 id 含有子字串 `foo` 且描述含有子字串 `bar` 的特徵。

除了欄位查詢外，也支援下列完全比對篩選條件。完全比對篩選條件不支援萬用字元。與欄位限定查詢不同，完全比對篩選條件會區分大小寫。

- `featureId`：支援 = 比較。
- `description`：支援 = 比較。多 token 篩選條件應以引號括住。
- `entityTypeId`：支援 = 比較。
- `valueType`：支援 = 與 != 比較。
- `labels`：支援鍵值相等以及鍵存在與否。
- `featurestoreId`：支援 = 比較。

範例：

- `description = "foo bar"` --\> 描述完全等於 `foo bar` 的任何特徵
- `valueType = DOUBLE` --\> 類型為 DOUBLE 的特徵。
- `labels.active = yes AND labels.env = prod` --\> 同時具有 (active: yes) 與 (env: prod) 標籤的特徵。
- `labels.env: *` --\> 任何具有以 `env` 為鍵的標籤的特徵。
`pageSize` `integer` 要傳回的特徵數量上限。服務傳回的數量可能少於此值。若未指定，最多傳回 100 個特徵。最大值為 100；任何大於 100 的值都會被強制設為 100。
`pageToken` `string` 從先前的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featurestores/searchFeatures#google.cloud.aiplatform.v1beta1.FeaturestoreService.SearchFeatures` 呼叫收到的分頁 token。提供此 token 以擷取下一頁。

進行分頁時，除了 `pageSize` 以外，提供給 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featurestores/searchFeatures#google.cloud.aiplatform.v1beta1.FeaturestoreService.SearchFeatures` 的所有其他參數，都必須與提供分頁 token 的那次呼叫相同。

### 請求主體

請求主體必須為空。

### 回應主體

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featurestores/searchFeatures#google.cloud.aiplatform.v1beta1.FeaturestoreService.SearchFeatures` 的回應訊息。

若成功，回應主體包含的資料結構如下：
欄位 `features[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureGroups.features#Feature`)`` 符合請求的特徵。

傳回的欄位：

- `name`
- `description`
- `labels`
- `createTime`
- `updateTime`
`nextPageToken` `string` 可傳送為 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featurestores/searchFeatures#body.QUERY_PARAMETERS.page_token` 以擷取下一頁的 token。若省略此欄位，表示沒有後續頁面。

| JSON 表示法 |
|---|
| ``` { "features": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureGroups.features#Feature`) } ], "nextPageToken": string } ``` |

### IAM 權限

需要在 `location` 資源上具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.features.list`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。
