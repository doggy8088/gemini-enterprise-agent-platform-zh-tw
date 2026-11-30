---
title: "方法：projects.locations.studies.trials.suggest"
original_title: "Method: projects.locations.studies.trials.suggest"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.studies.trials/suggest"
lastmod: "2026-10-22T16:02:37+00:00"
---

**完整名稱**：projects.locations.studies.trials.suggest

將一或多個 Trial 新增至 Study，其參數值由 Agent Platform Vizier 建議。傳回與產生 Trial 建議相關聯的長時間執行作業。當此長時間執行作業成功時，將包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/SuggestTrialsResponse`。

### 端點

post `https://{service-endpoint}/v1beta1/{parent}/trials:suggest`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`parent` `string` 必填。Study 所屬的專案與位置。格式：`projects/{project}/locations/{location}/studies/{study}`

### 請求主體

請求主體包含具有以下結構的資料：
欄位 `suggestionCount` `integer` 必填。請求的建議數量。必須為正數。
`clientId` `string` 必填。請求建議的用戶端識別碼。

若多個 SuggestTrialsRequests 具有相同的 `clientId`，當 Trial 處於待處理狀態時，服務將傳回相同的建議 Trial；若上一個建議的 Trial 已完成，則提供新的 Trial。
`contexts[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.studies.trials/suggest#TrialContext`)`` 選填。您可藉此為 Trial 指定「上下文」；上下文是搜尋空間的一個切片（子空間）。

上下文的典型用途：1) 您使用 Vizier 調整伺服器以獲得最佳效能，但存在強烈的每週週期。上下文指定星期幾。如此一來，星期二便可從星期三推論，而無需假設一切都相同。2) 假設您正在為人們最佳化某種醫療處置。當他們走進門時，您已知道他們的某些事實（例如性別、體重、身高、血壓）。將這些資訊放入上下文，Vizier 便會根據病患調整其建議。3) 您想有效率地進行公平的 A/B 測試。將「A」與「B」條件指定為上下文，Vizier 便會在「A」與「B」條件之間推論。若兩者相似，這將使 Vizier 比「A」與「B」為各自獨立的 Study 時更快收斂至最佳值。注意：您也可以將上下文輸入為 REQUESTED Trial，例如透過 trials.create() RPC；這是非同步選項，您無需讓上下文與建議之間有緊密關聯。

注意：您在上下文中設定的所有 Parameters 都必須在 Study 中定義。注意：您必須提供 0 個或 $suggestionCount 個上下文。若您未提供任何上下文，Vizier 將根據 StudySpec 中指定的完整搜尋空間提出建議；若您提供完整的一組上下文，每個建議將與對應的上下文相符。注意：未設定任何特徵的 Context 可與任何內容相符，並允許從完整搜尋空間提出建議。注意：Context 必須位於 StudySpec 中指定的搜尋空間內，否則會發生錯誤。注意：在產生新的建議之前，Context 會優先比對 ACTIVE Trial，再比對 REQUESTED Trial。注意：建議的產生涉及 Context 與（選擇性的）REQUESTED Trial 之間的比對；若該比對未完整指定，將在合併的子空間中產生建議。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Operation` 的執行個體。

### IAM 權限

在 `parent` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.trials.create`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。

## TrialContext

欄位 `description` `string` 可供人類閱讀的欄位，可儲存此上下文的說明。這將成為產生的 Trial 的 description 欄位的一部分。
`parameters[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.studies.trials#Trial.Parameter`)`` 當 Trial 從此 Context 產生或選出時，其 Parameters 將與此處指定的任何參數相符。（亦即，若此上下文指定參數 name:'a' intValue:3，則產生的 Trial 的名為 'a' 的參數將具有 intValue:3。）請注意，我們會先嘗試將現有的 REQUESTED Trial 與上下文比對，若無相符項目，則在由此處指定的參數所定義的子空間中產生建議。注意：未包含任何 Parameters 的 Context 可與整個可行搜尋空間相符。

| JSON 表示法 |
|---|
| ``` { "description": string, "parameters": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.studies.trials#Trial.Parameter`) } ] } ``` |
