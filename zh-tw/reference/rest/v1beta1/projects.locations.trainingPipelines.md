---
title: "資源：TrainingPipeline"
original_title: "Resource: TrainingPipeline"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.trainingPipelines"
lastmod: "2026-09-01T18:06:28+00:00"
---

## 資源：TrainingPipeline

TrainingPipeline 負責協調與訓練 Model 相關的工作。它一定會執行訓練工作，還可以選擇從 Agent Platform 的 Dataset 匯出資料作為訓練輸入，`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.models/upload#google.cloud.aiplatform.v1beta1.ModelService.UploadModel` 將 Model 上傳至 Agent Platform，並評估 Model。
欄位 `name` `string` 僅供輸出。TrainingPipeline 的資源名稱。
`displayName` `string` 必填。此 TrainingPipeline 的使用者定義名稱。
`inputDataConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.trainingPipelines#InputDataConfig`)`` 指定可能用於訓練 Model 的 Agent Platform 自有輸入資料。TrainingPipeline 的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.trainingPipelines#TrainingPipeline.FIELDS.training_task_definition` 應明確說明是否使用此設定，以及填寫方式是否有任何特殊要求。若 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.trainingPipelines#TrainingPipeline.FIELDS.training_task_definition` 未提及此設定，則應假定 TrainingPipeline 不依賴此設定。
`trainingTaskDefinition` `string` 必填。Google Cloud Storage 路徑，指向定義訓練工作的 YAML 檔案；該訓練工作負責產出模型構件，也可能包含其他輔助工作。可在此使用的定義檔案位於 gs://google-cloud-aiplatform/schema/trainingjob/definition/。注意：輸出時提供的 URI 將不可變更，且可能與輸入時提供的 URI 不同，包括 URI 配置。輸出 URI 將指向使用者僅具備讀取存取權的位置。
`trainingTaskInputs` ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` 必填。訓練工作的參數，詳見 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.trainingPipelines#TrainingPipeline.FIELDS.training_task_definition` 的 `inputs`。
`trainingTaskMetadata` ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` 僅供輸出。`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.trainingPipelines#TrainingPipeline.FIELDS.training_task_definition` 的 `metadata` 所指定的中繼資料資訊。此中繼資料是關於訓練工作的輔助執行階段與最終資訊。管線執行期間，此資訊僅以盡力而為的方式填入。只有在管線的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.trainingPipelines#TrainingPipeline.FIELDS.training_task_definition` 包含 `metadata` 物件時才會出現。
`modelToUpload` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.models#Model`)`` 描述此 TrainingPipeline 可能上傳的 Model（透過 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.models/upload#google.cloud.aiplatform.v1beta1.ModelService.UploadModel`）。TrainingPipeline 的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.trainingPipelines#TrainingPipeline.FIELDS.training_task_definition` 應明確說明是否應填入此 Model 說明，以及填寫方式是否有任何特殊要求。若 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.trainingPipelines#TrainingPipeline.FIELDS.training_task_definition` 未提及，則應假定不應填入此欄位，且訓練工作會在不需要此資訊的情況下上傳 Model，或該訓練工作不支援在管線中上傳 Model。當管線狀態變為 `PIPELINE_STATE_SUCCEEDED`，且訓練完成的 Model 已上傳至 Agent Platform，則會填入 modelToUpload 的資源 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.models#Model.FIELDS.name`。Model 一律會上傳至此管線所在的專案與位置。
`modelId` `string` 選填。要用於上傳 Model 的 ID，將成為模型資源名稱的最後一個組成部分。

此值長度上限為 63 個字元，有效字元為 `[a-z0-9_-]`。第一個字元不得為數字或連字號。
`parentModel` `string` 選填。指定此欄位時，`modelToUpload` 不會以新模型上傳，而是成為此 `parentModel` 的新版本。
`state` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/PipelineState`)`` 僅供輸出。管線的詳細狀態。
`error` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Status`)`` 僅供輸出。僅在管線狀態為 `PIPELINE_STATE_FAILED` 或 `PIPELINE_STATE_CANCELLED` 時才會填入。
`createTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。TrainingPipeline 建立的時間。

使用 RFC 3339，產生的輸出一定會以 Z 為準進行正規化，並使用 0、3、6 或 9 位小數。除了「Z」以外的偏移量也可以接受。範例：`"2014-10-02T15:01:23Z"`, `"2014-10-02T15:01:23.045123456Z"` or `"2014-10-02T15:01:23+05:30"`.
`startTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。TrainingPipeline 首次進入 `PIPELINE_STATE_RUNNING` 狀態的時間。

使用 RFC 3339，產生的輸出一定會以 Z 為準進行正規化，並使用 0、3、6 或 9 位小數。除了「Z」以外的偏移量也可以接受。範例：`"2014-10-02T15:01:23Z"`, `"2014-10-02T15:01:23.045123456Z"` or `"2014-10-02T15:01:23+05:30"`.
`endTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。TrainingPipeline 進入下列任一狀態的時間：`PIPELINE_STATE_SUCCEEDED`、`PIPELINE_STATE_FAILED`、`PIPELINE_STATE_CANCELLED`。

使用 RFC 3339，產生的輸出一定會以 Z 為準進行正規化，並使用 0、3、6 或 9 位小數。除了「Z」以外的偏移量也可以接受。範例：`"2014-10-02T15:01:23Z"`, `"2014-10-02T15:01:23.045123456Z"` or `"2014-10-02T15:01:23+05:30"`.
`updateTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。TrainingPipeline 最近一次更新的時間。

使用 RFC 3339，產生的輸出一定會以 Z 為準進行正規化，並使用 0、3、6 或 9 位小數。除了「Z」以外的偏移量也可以接受。範例：`"2014-10-02T15:01:23Z"`, `"2014-10-02T15:01:23.045123456Z"` or `"2014-10-02T15:01:23+05:30"`.
`labels` `map (key: string, value: string)` 用來整理 TrainingPipeline 的使用者自訂中繼資料標籤。

標籤鍵與值的長度不得超過 64 個字元（Unicode 碼位），只能包含小寫字母、數字字元、底線與連字號。允許使用國際字元。

如需更多關於標籤的資訊與範例，請參閱 <https://goo.gl/xmQnxf>。
`encryptionSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/EncryptionSpec`)`` TrainingPipeline 的客戶代管加密金鑰規格。若已設定，此 TrainingPipeline 將由此金鑰保護。

注意：由此 TrainingPipeline 訓練的 Model 也會由此金鑰保護，若 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.trainingPipelines#TrainingPipeline.FIELDS.encryption_spec` 未另外設定。

| JSON 表示法 |
|---|
| ``` { "name": string, "displayName": string, "inputDataConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.trainingPipelines#InputDataConfig`) }, "trainingTaskDefinition": string, "trainingTaskInputs": value, "trainingTaskMetadata": value, "modelToUpload": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.models#Model`) }, "modelId": string, "parentModel": string, "state": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/PipelineState`), "error": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Status`) }, "createTime": string, "startTime": string, "endTime": string, "updateTime": string, "labels": { string: string, ... }, "encryptionSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/EncryptionSpec`) } } ``` |

## InputDataConfig

指定要用於訓練 Model（並可能評估 Model）的 Agent Platform 自有輸入資料。
欄位 `datasetId` `string` 必填。Dataset 的 ID，該 Dataset 位於相同的專案與位置，其資料將用於訓練 Model。Dataset 必須使用與所訓練 Model 相容的結構描述，相容的內容應於所用 TrainingPipeline 的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.trainingPipelines#TrainingPipeline.FIELDS.training_task_definition`.。對於表格型 Dataset，其全部資料都會匯出至訓練，供挑選使用。
`annotationsFilter` `string` 僅適用於具有 DataItems 與 Annotations 的 Dataset。

針對 Dataset 的 Annotations 的篩選器。只有同時符合此篩選器、且屬於未被切分方法忽略的 DataItems 的 Annotations，才會分別用於訓練、驗證或測試角色，取決於其所在 DataItem 的角色（對於自動指派的角色，由 Agent Platform 決定）。可使用與 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.datasets.dataItems.annotations/list#google.cloud.aiplatform.v1beta1.DatasetService.ListAnnotations` 所用篩選器語法相同的篩選器，但請注意，此處的篩選範圍是 Dataset 的全部 Annotations，而不只是單一 DataItem 內的 Annotations。
`annotationSchemaUri` `string` 僅適用於使用具有 DataItems 與 Annotations 的 Dataset 的自訂訓練。

Cloud Storage URI，指向描述標註結構描述的 YAML 檔案。該結構描述定義為 OpenAPI 3.0.2 [Schema Object](https://github.com/OAI/OpenAPI-Specification/blob/main/versions/3.0.2.md#schemaObject)。 可在此使用的結構描述檔案位於 gs://google-cloud-aiplatform/schema/dataset/annotation/，請注意，所選結構描述必須與 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.trainingPipelines#InputDataConfig.FIELDS.dataset_id` 所指定 Dataset 的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.datasets#Dataset.FIELDS.metadata_schema_uri` 一致。

只有同時符合此結構描述、且屬於未被切分方法忽略的 DataItems 的 Annotations，才會分別用於訓練、驗證或測試角色，取決於其所在 DataItem 的角色。

若與 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.trainingPipelines#InputDataConfig.FIELDS.annotations_filter` 搭配使用，用於訓練的 Annotations 會同時受到 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.trainingPipelines#InputDataConfig.FIELDS.annotations_filter` 與 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.trainingPipelines#InputDataConfig.FIELDS.annotation_schema_uri` 的篩選。
`savedQueryId` `string` 僅適用於具有 SavedQueries 的 Dataset。

SavedQuery（標註集）的 ID，位於 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.trainingPipelines#InputDataConfig.FIELDS.dataset_id` 所指定的 Dataset 之下，用於篩選訓練用的 Annotations。

只有與此 SavedQuery 相關聯的 Annotations 才會分別用於訓練。若與 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.trainingPipelines#InputDataConfig.FIELDS.annotations_filter` 搭配使用，用於訓練的 Annotations 會同時受到 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.trainingPipelines#InputDataConfig.FIELDS.saved_query_id` 與 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.trainingPipelines#InputDataConfig.FIELDS.annotations_filter` 的篩選。

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.trainingPipelines#InputDataConfig.FIELDS.saved_query_id` 與 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.trainingPipelines#InputDataConfig.FIELDS.annotation_schema_uri` 只能指定其一，因為兩者代表相同的事物：問題類型。
`persistMlUseAssignment` `boolean` 是否要將 ML 用途指派保存至資料項目系統標籤。
`split` `Union type` 說明輸入資料應如何在訓練、驗證與測試集之間切分的指示。若未提供切分類型，`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.trainingPipelines#InputDataConfig.FIELDS.fraction_split` 預設會使用。以下為互斥欄位清單。在回應中，最多只會設定其中一個欄位：`fractionSplit` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.trainingPipelines#FractionSplit`)`` 依據定義各集合大小的比例進行切分。
`filterSplit` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.trainingPipelines#FilterSplit`)`` 依據為各集合提供的篩選器進行切分。
`predefinedSplit` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.trainingPipelines#PredefinedSplit`)`` 僅支援表格型 Dataset。

依據預先定義的鍵進行切分。
`timestampSplit` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.trainingPipelines#TimestampSplit`)`` 僅支援表格型 Dataset。

依據輸入資料片段的時間戳記進行切分。
`stratifiedSplit` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.trainingPipelines#StratifiedSplit`)`` 僅支援表格型 Dataset。

依據指定資料欄的分佈進行切分。
互斥欄位清單結束。 `destination` `Union type` 僅適用於自訂與超參數調校 TrainingPipeline。

訓練資料要寫入的目的地。

支援的目的地檔案格式：\* 非表格型資料："jsonl". \* 表格型資料："csv" 與 "bigquery"。

設定此欄位時，下列 Agent Platform 環境變數會傳遞至訓練工作的容器或 Python 模組：

- AIP_DATA_FORMAT：匯出的資料格式。
- AIP_TRAINING_DATA_URI：已切分之匯出訓練資料的 URI。
- AIP_VALIDATION_DATA_URI：已切分之匯出驗證資料的 URI。
- AIP_TEST_DATA_URI：已切分之匯出測試資料的 URI。以下為互斥欄位清單。在回應中，最多只會設定其中一個欄位：
`gcsDestination` ``object (`GcsDestination`)`` 訓練資料要寫入的 Cloud Storage 位置。在指定目錄中會建立一個新目錄，名稱為 `dataset-<dataset-id>-<annotation-type>-<timestamp-of-training-call>`，其中時間戳記採用 YYYY-MM-DDThh:mm:ss.sssZ ISO-8601 格式。所有訓練輸入資料都會寫入該目錄。

代表 Cloud Storage 資料 URI 的 Agent Platform 環境變數以 Cloud Storage 萬用字元格式表示，以支援切分資料。例如："gs://.../training-\*.jsonl"

- AIP_DATA_FORMAT = "jsonl"（非表格型資料），"csv"（表格型資料）
- AIP_TRAINING_DATA_URI = "gcsDestination/dataset---/training-\*.${AIP_DATA_FORMAT}"
- AIP_VALIDATION_DATA_URI = "gcsDestination/dataset---/validation-\*.${AIP_DATA_FORMAT}"

- AIP_TEST_DATA_URI = "gcsDestination/dataset---/test-\*.${AIP_DATA_FORMAT}"

`bigqueryDestination` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/BigQueryDestination`)`` 僅適用於使用 BigQuery 來源表格型 Dataset 的自訂訓練。

訓練資料要寫入的 BigQuery 專案位置。在指定專案中會建立一個新資料集，名稱為 `dataset_<dataset-id>_<annotation-type>_<timestamp-of-training-call>`，其中時間戳記採用 YYYY_MM_DDThh_mm_ss_sssZ 格式。所有訓練輸入資料都會寫入該資料集。在該資料集中會建立三個資料表：`training`、`validation` 與 `test`。

- AIP_DATA_FORMAT = "bigquery"。
- AIP_TRAINING_DATA_URI = "bigqueryDestination.dataset___.training"
- AIP_VALIDATION_DATA_URI = "bigqueryDestination.dataset___.validation"

- AIP_TEST_DATA_URI = "bigqueryDestination.dataset___.test"

互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { "datasetId": string, "annotationsFilter": string, "annotationSchemaUri": string, "savedQueryId": string, "persistMlUseAssignment": boolean, // split "fractionSplit": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.trainingPipelines#FractionSplit`) }, "filterSplit": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.trainingPipelines#FilterSplit`) }, "predefinedSplit": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.trainingPipelines#PredefinedSplit`) }, "timestampSplit": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.trainingPipelines#TimestampSplit`) }, "stratifiedSplit": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.trainingPipelines#StratifiedSplit`) } // Union type // destination "gcsDestination": { object (`GcsDestination`) }, "bigqueryDestination": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/BigQueryDestination`) } // Union type } ``` |

## FractionSplit

依據提供的比例，將輸入資料指派至訓練、驗證與測試集。`trainingFraction`、`validationFraction` 與 `testFraction` 可選擇性提供，加總不得超過 1。若提供的比例加總小於 1，剩餘部分由 Agent Platform 決定指派至各集合。若未設定任何比例，預設約 80% 的資料用於訓練、10% 用於驗證、10% 用於測試。
欄位 `trainingFraction` `number` 要用於訓練 Model 的輸入資料比例。
`validationFraction` `number` 要用於驗證 Model 的輸入資料比例。
`testFraction` `number` 要用於評估 Model 的輸入資料比例。

| JSON 表示法 |
|---|
| ``` { "trainingFraction": number, "validationFraction": number, "testFraction": number } ``` |

## FilterSplit

依據提供的篩選器，將輸入資料指派至訓練、驗證與測試集；未符合任何篩選器的資料片段會被忽略。目前僅支援包含 DataItems 的 Dataset。若此訊息中的任何篩選器不應符合任何項目，可將其設為「-」（減號）。

僅支援非結構化 Dataset。
欄位 `trainingFilter` `string` 必填。針對 Dataset 的 DataItems 的篩選器。符合此篩選器的 DataItems 會用於訓練 Model。可使用與 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.datasets.dataItems/list#google.cloud.aiplatform.v1beta1.DatasetService.ListDataItems` 所用篩選器語法相同的篩選器。若單一 DataItem 符合多個 FilterSplit 篩選器，則會依訓練、驗證、測試的順序，指派至第一個適用的集合。
`validationFilter` `string` 必填。針對 Dataset 的 DataItems 的篩選器。符合此篩選器的 DataItems 會用於驗證 Model。可使用與 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.datasets.dataItems/list#google.cloud.aiplatform.v1beta1.DatasetService.ListDataItems` 所用篩選器語法相同的篩選器。若單一 DataItem 符合多個 FilterSplit 篩選器，則會依訓練、驗證、測試的順序，指派至第一個適用的集合。
`testFilter` `string` 必填。針對 Dataset 的 DataItems 的篩選器。符合此篩選器的 DataItems 會用於測試 Model。可使用與 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.datasets.dataItems/list#google.cloud.aiplatform.v1beta1.DatasetService.ListDataItems` 所用篩選器語法相同的篩選器。若單一 DataItem 符合多個 FilterSplit 篩選器，則會依訓練、驗證、測試的順序，指派至第一個適用的集合。

| JSON 表示法 |
|---|
| ``` { "trainingFilter": string, "validationFilter": string, "testFilter": string } ``` |

## PredefinedSplit

依據提供的鍵的值，將輸入資料指派至訓練、驗證與測試集。

僅支援表格型 Dataset。
欄位 `key` `string` 必填。此鍵是 Dataset 其中一個資料欄的名稱。鍵的值（標籤值或資料欄中的值）必須為 {`training`、`validation`、`test`} 其中之一，並決定該筆資料指派至哪個集合。若某筆資料缺少此鍵或值無效，該筆資料會被管線忽略。

| JSON 表示法 |
|---|
| ``` { "key": string } ``` |

## TimestampSplit

依據提供的時間戳記，將輸入資料指派至訓練、驗證與測試集。最新的資料片段指派至訓練集，其次指派至驗證集，最舊的指派至測試集。

僅支援表格型 Dataset。
欄位 `trainingFraction` `number` 要用於訓練 Model 的輸入資料比例。
`validationFraction` `number` 要用於驗證 Model 的輸入資料比例。
`testFraction` `number` 要用於評估 Model 的輸入資料比例。
`key` `string` 必填。此鍵是 Dataset 其中一個資料欄的名稱。鍵的值（資料欄中的值）必須為 RFC 3339 `date-time` 格式，其中 `time-offset` = `"Z"`（例如 1985-04-12T23:20:50.52Z）。若某筆資料缺少此鍵或值無效，該筆資料會被管線忽略。

| JSON 表示法 |
|---|
| ``` { "trainingFraction": number, "validationFraction": number, "testFraction": number, "key": string } ``` |

## StratifiedSplit

將輸入資料指派至訓練、驗證與測試集，使類別資料欄（如 `key` 欄位所指定）中各值的分佈在每個切分中都能反映。比例值決定各切分的相對大小。

例如，若指定資料欄有三個值，其中 50% 的資料列值為「A」、25% 為「B」、25% 為「C」，且切分比例指定為 80/10/10，則訓練集將佔訓練資料的 80%，其中約 50% 的訓練集資料列在指定資料欄的值為「A」、約 25% 為「B」、約 25% 為「C」。

僅使用出現次數最多的前 500 個值；不在前 500 個值之內的值會隨機指派至某個切分。若特定值出現的資料列少於三列，這些資料列會隨機指派。

僅支援表格型 Dataset。
欄位 `trainingFraction` `number` 要用於訓練 Model 的輸入資料比例。
`validationFraction` `number` 要用於驗證 Model 的輸入資料比例。
`testFraction` `number` 要用於評估 Model 的輸入資料比例。
`key` `string` 必填。此鍵是 Dataset 其中一個資料欄的名稱。提供的鍵必須是類別資料欄。

| JSON 表示法 |
|---|
| ``` { "trainingFraction": number, "validationFraction": number, "testFraction": number, "key": string } ``` |

| ## 方法 ||
|---|---|
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.trainingPipelines/cancel` | 取消 TrainingPipeline。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.trainingPipelines/create` | 建立 TrainingPipeline。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.trainingPipelines/delete` | 刪除 TrainingPipeline。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.trainingPipelines/get` | 取得 TrainingPipeline。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.trainingPipelines/list` | 列出某個位置中的 TrainingPipeline。 |