---
title: "方法：projects.locations.generateSyntheticData"
original_title: "Method: projects.locations.generateSyntheticData"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/generateSyntheticData"
lastmod: "2026-09-01T18:06:28+00:00"
---

**完整名稱**： projects.locations.generateSyntheticData

根據描述產生合成（人工）資料

### 端點

post `https://{service-endpoint}/v1beta1/{location}:generateSyntheticData`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`location` `string` 必填。 處理合成資料產生請求的地理位置。格式應為 `projects/{project}/locations/{location}`。 例如，`projects/my-project/locations/us-central1`。

### 請求主體

請求主體包含下列結構的資料：
欄位 `count` `integer` 必填。 要產生的合成範例數量。對於此無狀態 API，您可以在單一請求中產生最多 50 個範例。
`outputFieldSpecs[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/generateSyntheticData#OutputFieldSpec`)`` 必填。 定義要產生的每個合成範例的結構描述，以欄位清單定義。
`examples[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/generateSyntheticData#SyntheticExample`)`` 選填。 少樣本範例清單，可協助模型瞭解所產生合成資料期望的風格、語氣與格式。提供這些少樣本範例可大幅提升輸出的品質與相關性。
`strategy` `Union type` 指定應如何產生合成資料。請選擇其中一種可用策略。 以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `taskDescription` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/generateSyntheticData#TaskDescriptionStrategy`)`` 根據您想要的任務或資料的高階描述產生合成資料。
互斥欄位清單結束。

### 回應主體

`locations.generateSyntheticData` 方法的回應訊息，包含 Gen AI 評估服務產生的合成範例。

若成功，回應主體包含下列結構的資料：
欄位 `syntheticExamples[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/generateSyntheticData#SyntheticExample`)`` 產生的合成範例清單，每個範例都包含一個根據您的請求產生的完整合成資料執行個體。

| JSON 表示法 |
|---|
| ``` { "syntheticExamples": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/generateSyntheticData#SyntheticExample`) } ] } ``` |

## TaskDescriptionStrategy

根據一般任務描述定義產生策略。
欄位 `taskDescription` `string` 必填。 您想產生的合成資料類型的一般描述。例如，"Generate customer reviews for a new smartphone."

| JSON 表示法 |
|---|
| ``` { "taskDescription": string } ``` |

## OutputFieldSpec

指定每個產生的合成範例中所含單一欄位的屬性。這可協助模型瞭解應為每個欄位產生何種資料。
欄位 `fieldName` `string` 必填。 此欄位在產生的合成資料中的名稱，例如 "emailSubject" 或 "customer_review"。
`guidance` `string` 選填。 針對大型語言模型、說明如何為此特定欄位產生內容的具體指示。雖然 LLM 有時可從欄位名稱推斷內容，但建議提供明確的指引。例如，對於名為 "review" 的欄位，指引可以是 "A positive review about a coffee maker."
`fieldType` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/generateSyntheticData#FieldType`)`` 選填。 欄位的資料型別。若未設定，預設為 CONTENT。

| JSON 表示法 |
|---|
| ``` { "fieldName": string, "guidance": string, "fieldType": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/generateSyntheticData#FieldType`) } ``` |

## FieldType

此欄位預期的資料型別。這可協助模型以正確的格式產生內容。

| 列舉 ||
|---|---|
| `FIELD_TYPE_UNSPECIFIED` | 未指定欄位型別。預設為 CONTENT。 |
| `CONTENT` | 欄位可包含任何型別的內容，包括文字、圖片與音訊。 |
| `TEXT` | 欄位僅包含文字。 |
| `IMAGE` | 欄位包含圖片資料。 |
| `AUDIO` | 欄位包含音訊資料。 |

## SyntheticExample

產生的合成資料的單一執行個體。每個範例由一或多個具名欄位組成，如 `OutputFieldSpec`所定義。這些範例會用作少樣本範例，向模型展示您想要的內容（位於 `GenerateSyntheticDataRequest.examples`中），並在回應中回傳產生的範例（位於 `GenerateSyntheticDataResponse.synthetic_examples`）。
欄位 `fields[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/generateSyntheticData#SyntheticField`)`` 必填。 構成一個範例的欄位清單。

| JSON 表示法 |
|---|
| ``` { "fields": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/generateSyntheticData#SyntheticField`) } ] } ``` |

## SyntheticField

代表合成範例中的單一具名字段，由名稱與實際內容組成。
欄位 `fieldName` `string` 選填。 特定欄位的名稱，例如 "productName" 或 "reviewText"。
`content` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/Content`)`` 必填。 此欄位的實際內容或值。可以是文字、圖片或其他型別的資料。

| JSON 表示法 |
|---|
| ``` { "fieldName": string, "content": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/Content`) } } ``` |