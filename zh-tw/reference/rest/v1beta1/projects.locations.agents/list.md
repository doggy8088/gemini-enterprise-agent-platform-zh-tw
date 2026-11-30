---
title: "方法：projects.locations.agents.list"
original_title: "Method: projects.locations.agents.list"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.agents/list"
lastmod: "2026-10-22T16:02:37+00:00"
---

**完整名稱**：projects.locations.agents.list

列出該位置中屬於呼叫者的 agent。

agent 在建立時，其擁有者會記錄為終端使用者，因此回應僅包含該呼叫者的 agent，不包含其他 agent。若呼叫者不是終端使用者，回應為空；未記錄擁有者的 agent 不會列給任何人。

### 端點

get `https://{service-endpoint}/v1beta1/{parent}/agents`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`parent` `string` 必填。要列出 agent 的位置資源名稱。格式：`projects/{project}/locations/{location}`

### 查詢參數

`pageSize` `integer` 選填。要傳回的 agent 數量上限。服務傳回的數量可能少於此值。頁面大小上限為 100；超過 100 的值會強制調整為 100。若未指定，預設頁面大小為 10。
`pageToken` `string` 選填。頁面 token，取自前一次 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.agents/list#google.cloud.aiplatform.v1beta1.AgentService.ListAgents` 呼叫。提供此值可擷取下一頁。
`filter` `string` 選填。針對傳回的 agent 的 [AIP-160](https://google.aip.dev/160) 篩選器。空白篩選器會傳回未經篩選的集合。

支援的欄位，以及各欄位接受的運算子：

- `created`
- `updated`
- `baseAgent`
- `metadata.agent_type`

`created` 與 `updated` 為時間戳記，採用 RFC-3339 值，例如 `2026-08-01T00:00:00Z`。支援的運算子：`=`、`!=`、`<`、`>`、`<=`、`>=`、`:`、`AND`、`OR`、`NOT`（等同於 `-`）與括號。請注意，`OR` 的結合順序比 `AND` 緊密，因此 `a AND b OR c` 的意思是 `a AND (b OR c)`；建議使用括號，但並非必要。

`metadata.agent_type` 僅接受 `"default_agent"` 這個值，且須完全相符：`metadata.agent_type:"default_agent"` 會選取呼叫者的預設 agent（最多只有一個），否定形式則選取其餘 agent。任何其他值都會傳回 `INVALID_ARGUMENT`，而非空白頁面——`metadata` 是不透明的 blob，因此只有這一個標記有建立索引，伺服器無法回答關於其他標記的問題。在伺服器開始記錄此標記之前指定的 agent，無法以肯定形式比對；沒有回填。

`baseAgent` 接受 `=` 與 `!=`，比對 agent 建立時所用的值，且僅在您擁有的 agent 中選取：屬於專案而非使用者的 agent，絕不會因指定該 agent 的篩選器而傳回，包括否定形式。在伺服器開始記錄此值之前建立的 agent，同樣無法比對。

範例：`created > "2026-08-01T00:00:00Z" AND updated < "2026-08-09T00:00:00Z"`。

**重要事項：**`baseAgent` 與 `metadata.agent_type` 僅在您擁有的 agent 中選取。屬於專案而非使用者的 agent，絕不會因指定其中任一欄位的篩選器而傳回，包括否定形式：`baseAgent != "some-value"` 僅會傳回您相符的 agent，完全不會傳回專案擁有的 agent。僅依 `created` 或 `updated` 篩選不受影響，仍涵蓋兩者。若要取得專案中的所有 agent，請勿依這兩個欄位篩選。

不支援的項目：上述未列出的任何欄位、`field:*` 以外的萬用字元、沒有欄位名稱的純字面值、函式，以及規則運算式運算子 `=~` 與 `!~`。篩選器若指定不支援的欄位、超過 1000 個字元，或括號巢狀超過 5 層，會傳回 `INVALID_ARGUMENT` 錯誤。
`orderBy` `string` 選填。要排序的欄位清單，以逗號分隔。支援的欄位：

- `created`
- `updated`

在欄位名稱後加上 `desc` 可使用遞減排序。範例：`created desc`。

### 請求主體

請求主體必須為空。

### 回應主體

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.agents/list#google.cloud.aiplatform.v1beta1.AgentService.ListAgents` 的回應訊息

若成功，回應主體包含下列結構的資料：
欄位 `agents[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.agents#Agent`)`` 符合請求的 agent。
`nextPageToken` `string` 用來擷取下一頁結果的 token。請在後續呼叫中將此值傳遞為 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.agents/list#body.QUERY_PARAMETERS.page_token`。

| JSON 表示法 |
|---|
| ``` { "agents": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.agents#Agent`) } ], "nextPageToken": string } ``` |

### IAM 權限

在 `parent` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.agents.list`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs).
