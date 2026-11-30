---
title: "方法：projects.locations.datasets.export"
original_title: "Method: projects.locations.datasets.export"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.datasets/export"
lastmod: "2026-10-22T16:02:37+00:00"
---

**完整名稱**：projects.locations.datasets.export

從資料集匯出資料。

### 端點

post `https://{service-endpoint}/v1beta1/{name}:export`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`name` `string` 必填。資料集資源的名稱。格式：`projects/{project}/locations/{location}/datasets/{dataset}`

### 請求主體

請求主體包含下列結構的資料：
欄位 `exportConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.datasets/export#ExportDataConfig`)`` 必填。所需的輸出位置。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Operation` 的執行個體。

### IAM 權限

在 `name` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.datasets.export`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。

## ExportDataConfig

說明要匯出資料集的哪一部分、匯出的目的地，以及如何匯出。
欄位 `annotationsFilter` `string` 用於篩選要匯出資料集哪一部分的運算式。只有符合此篩選條件的註解才會匯出。篩選語法與 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.datasets.dataItems.annotations/list#google.cloud.aiplatform.v1beta1.DatasetService.ListAnnotations` 中的相同。
`destination` `Union type` 輸出的目的地。以下是互斥欄位清單。在回應中最多只會設定其中一個欄位：`gcsDestination` ``object (`GcsDestination`)`` 要寫入輸出的 Google Cloud Storage 位置。在指定目錄中會建立一個名稱為 `export-data-<dataset-display-name>-<timestamp-of-export-call>` 的新目錄，其中時間戳記採用 YYYY-MM-DDThh:mm:ss.sssZ ISO-8601 格式。所有匯出輸出都會寫入該目錄。在該目錄內，具有相同結構描述的註解會分組到以對應註解結構描述標題命名的子目錄中。在這些子目錄內，會建立 schema.yaml 來說明輸出格式。
互斥欄位清單結束。`split` `Union type` 說明匯出資料應如何在訓練、驗證與測試集之間切分的指示。以下是互斥欄位清單。在回應中最多只會設定其中一個欄位：`fractionSplit` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.datasets/export#ExportFractionSplit`)`` 根據定義各集合大小的比例進行切分。
互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { "annotationsFilter": string, // destination "gcsDestination": { object (`GcsDestination`) } // Union type // split "fractionSplit": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.datasets/export#ExportFractionSplit`) } // Union type } ``` |

## ExportFractionSplit

依給定的比例，將輸入資料指派給訓練、驗證與測試集。`trainingFraction`、`validationFraction` 與 `testFraction` 可選擇性提供，總和不得超過 1。若提供的比例總和小於 1，剩餘部分會依 Agent Platform 的決定指派給各集合。若未設定任何比例，預設約 80% 的資料用於訓練、10% 用於驗證、10% 用於測試。
欄位 `trainingFraction` `number` 要用於訓練模型的輸入資料比例。
`validationFraction` `number` 要用於驗證模型的輸入資料比例。
`testFraction` `number` 要用於評估模型的輸入資料比例。

| JSON 表示法 |
|---|
| ``` { "trainingFraction": number, "validationFraction": number, "testFraction": number } ``` |
