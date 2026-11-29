---
title: "方法：projects.locations.datasets.export"
original_title: "Method: projects.locations.datasets.export"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.datasets/export"
lastmod: "2026-10-22T16:02:37+00:00"
---

**完整名稱**：projects.locations.datasets.export

從資料集匯出資料。

### 端點

post `https://{service-endpoint}/v1/{name}:export`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`name` `string` 必填。資料集資源的名稱。格式：`projects/{project}/locations/{location}/datasets/{dataset}`

### 請求主體

請求主體包含下列結構的資料：
欄位 `exportConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.datasets/export#ExportDataConfig`)`` 必填。所需的輸出位置。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Operation` 的執行個體。

### IAM 權限

在 `name` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.datasets.export`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。

## ExportDataConfig

說明要匯出資料集的哪一部分、匯出的目的地，以及如何匯出。
欄位 `annotationsFilter` `string` 用於篩選要匯出資料集哪一部分的運算式。只有符合此篩選條件的註解才會匯出。篩選語法與 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.datasets.dataItems.annotations/list#google.cloud.aiplatform.v1.DatasetService.ListAnnotations` 中的相同。
`savedQueryId` `string` 位於 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.datasets/export#body.PATH_PARAMETERS.name` 所指定資料集之下的 SavedQuery（註解集）的 ID，用於篩選訓練用的註解。

僅用於自訂訓練資料匯出用途。僅適用於具有 SavedQueries 的資料集。

只有與此 SavedQuery 相關聯的註解會用於各自的訓練。與 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.datasets/export#ExportDataConfig.FIELDS.annotations_filter` 搭配使用時，訓練用的註解會同時受 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.datasets/export#ExportDataConfig.FIELDS.saved_query_id` 與 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.datasets/export#ExportDataConfig.FIELDS.annotations_filter` 篩選。

只需指定 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.datasets/export#ExportDataConfig.FIELDS.saved_query_id` 與 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.datasets/export#ExportDataConfig.FIELDS.annotation_schema_uri` 其中之一，因為兩者代表相同的意思：問題類型。
`annotationSchemaUri` `string` 指向描述註解結構描述之 YAML 檔案的 Cloud Storage URI。結構描述定義為 OpenAPI 3.0.2 [Schema Object](https://github.com/OAI/OpenAPI-Specification/blob/main/versions/3.0.2.md#schemaObject)。可在此使用的結構描述檔案位於 gs://google-cloud-aiplatform/schema/dataset/annotation/，請注意，所選結構描述必須與 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.datasets/export#body.PATH_PARAMETERS.name` 所指定資料集的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.datasets#Dataset.FIELDS.metadata_schema_uri` 一致。

僅用於自訂訓練資料匯出用途。僅適用於具有 DataItems 與 Annotations 的資料集。

只有同時符合此結構描述、且屬於未被切分方法忽略之 DataItems 的註解，才會依其所在 DataItem 的角色，用於各自的訓練、驗證或測試角色。

與 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.datasets/export#ExportDataConfig.FIELDS.annotations_filter` 搭配使用時，訓練用的註解會同時受 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.datasets/export#ExportDataConfig.FIELDS.annotations_filter` 與 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.datasets/export#ExportDataConfig.FIELDS.annotation_schema_uri` 篩選。
`exportUse` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.datasets/export#ExportUse`)`` 指出匯出檔案的用途。
`destination` `Union type` 輸出的目的地。以下是互斥欄位清單。在回應中最多只會設定其中一個欄位：`gcsDestination` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/CustomJobSpec#GcsDestination`)`` 要寫入輸出的 Google Cloud Storage 位置。在指定目錄中會建立一個名稱為 `export-data-<dataset-display-name>-<timestamp-of-export-call>` 的新目錄，其中時間戳記採用 YYYY-MM-DDThh:mm:ss.sssZ ISO-8601 格式。所有匯出輸出都會寫入該目錄。在該目錄內，具有相同結構描述的註解會分組到以對應註解結構描述標題命名的子目錄中。在這些子目錄內，會建立 schema.yaml 來說明輸出格式。
互斥欄位清單結束。`split` `Union type` 說明匯出資料應如何在訓練、驗證與測試集之間切分的指示。以下是互斥欄位清單。在回應中最多只會設定其中一個欄位：`fractionSplit` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.datasets/export#ExportFractionSplit`)`` 根據定義各集合大小的比例進行切分。
`filterSplit` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.datasets/export#ExportFilterSplit`)`` 根據為各集合提供的篩選條件進行切分。
互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { "annotationsFilter": string, "savedQueryId": string, "annotationSchemaUri": string, "exportUse": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.datasets/export#ExportUse`), // destination "gcsDestination": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/CustomJobSpec#GcsDestination`) } // Union type // split "fractionSplit": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.datasets/export#ExportFractionSplit`) }, "filterSplit": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.datasets/export#ExportFilterSplit`) } // Union type } ``` |

## ExportFractionSplit

依給定的比例，將輸入資料指派給訓練、驗證與測試集。`trainingFraction`、`validationFraction` 與 `testFraction` 可選擇性提供，總和不得超過 1。若提供的比例總和小於 1，剩餘部分會依 Agent Platform 的決定指派給各集合。若未設定任何比例，預設約 80% 的資料用於訓練、10% 用於驗證、10% 用於測試。
欄位 `trainingFraction` `number` 要用於訓練模型的輸入資料比例。
`validationFraction` `number` 要用於驗證模型的輸入資料比例。
`testFraction` `number` 要用於評估模型的輸入資料比例。

| JSON 表示法 |
|---|
| ``` { "trainingFraction": number, "validationFraction": number, "testFraction": number } ``` |

## ExportFilterSplit

根據給定的篩選條件，將輸入資料指派給訓練、驗證與測試集；未被任何篩選條件比對到的資料片段會被忽略。目前僅支援包含 DataItems 的資料集。若此訊息中的任何篩選條件不應比對任何內容，可將其設為 '-'（減號）。

僅適用於非結構化 Dataset。
欄位 `trainingFilter` `string` 必填。針對資料集 DataItems 的篩選條件。符合此篩選條件的 DataItems 會用於訓練模型。可使用與 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.datasets.dataItems/list#google.cloud.aiplatform.v1.DatasetService.ListDataItems` 相同語法的篩選條件。若單一 DataItem 被多個 FilterSplit 篩選條件比對到，則會依訓練、驗證、測試的順序，指派給第一個適用的集合。
`validationFilter` `string` 必填。針對資料集 DataItems 的篩選條件。符合此篩選條件的 DataItems 會用於驗證模型。可使用與 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.datasets.dataItems/list#google.cloud.aiplatform.v1.DatasetService.ListDataItems` 相同語法的篩選條件。若單一 DataItem 被多個 FilterSplit 篩選條件比對到，則會依訓練、驗證、測試的順序，指派給第一個適用的集合。
`testFilter` `string` 必填。針對資料集 DataItems 的篩選條件。符合此篩選條件的 DataItems 會用於測試模型。可使用與 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.datasets.dataItems/list#google.cloud.aiplatform.v1.DatasetService.ListDataItems` 相同語法的篩選條件。若單一 DataItem 被多個 FilterSplit 篩選條件比對到，則會依訓練、驗證、測試的順序，指派給第一個適用的集合。

| JSON 表示法 |
|---|
| ``` { "trainingFilter": string, "validationFilter": string, "testFilter": string } ``` |

## ExportUse

ExportUse 指出匯出檔案的用途。它會限制檔案目的地、格式、要匯出的註解、是否允許匯出未註解的資料，以及是否要將檔案複製到暫存 Cloud Storage bucket。

| Enums ||
|---|---|
| `EXPORT_USE_UNSPECIFIED` | 一般使用者匯出。 |
| `CUSTOM_CODE_TRAINING` | 自訂程式碼訓練用匯出。 |
