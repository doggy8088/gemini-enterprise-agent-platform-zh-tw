---
title: "資源：ModelMonitor"
original_title: "Resource: ModelMonitor"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelMonitors"
lastmod: "2026-09-01T18:06:28+00:00"
---

## 資源：ModelMonitor

Agent Platform 模型監控服務是分析及視覺化呈現與模型相關的資料品質與效能的中央樞紐。ModelMonitor 是監督模型監控工作的頂層資源。
欄位 `name` `string` 不可變更。ModelMonitor 的資源名稱。格式：`projects/{project}/locations/{location}/modelMonitors/{modelMonitor}`.
`displayName` `string` ModelMonitor 的顯示名稱。名稱最長可達 128 個字元，可由任意 UTF-8 字元組成。
`modelMonitoringTarget` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelMonitors#ModelMonitoringTarget`)`` 接受分析的實體。目前僅支援 Agent Platform 模型登錄中的模型。若要分析 Agent Platform 以外的模型，可在 Agent Platform 模型登錄中使用顯示名稱註冊模型。
`trainingDataset` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelMonitoringInput`)`` 選填。用於訓練模型的訓練資料集。可做為參照資料集，以識別正式環境中的變化。
`notificationSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelMonitoringNotificationSpec`)`` 選填。預設通知規格，可在 ModelMonitoringJob 通知規格中覆寫。
`outputSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelMonitoringOutputSpec`)`` 選填。預設監控指標／記錄匯出規格，可在 ModelMonitoringJob 輸出規格中覆寫。若未指定，系統會在您的專案下建立預設的 Google Cloud Storage 值區。
`explanationSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExplanationSpec`)`` 選填。模型解說規格。用於特徵歸因監控。
`modelMonitoringSchema` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelMonitors#ModelMonitoringSchema`)`` 監控結構定義用於指定模型的特徵、預測輸出與真實值屬性。用於從資料集中擷取相關資料，並根據特徵屬性處理特徵。請確保結構定義與您的資料集一致，若不一致，我們將無法從資料集中擷取資料。大多數模型都必須提供此欄位，但若無法取得結構定義資訊，Agent Platform AutoML Tables 可不提供。
`encryptionSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/EncryptionSpec`)`` 客戶自行管理的加密金鑰規格，適用於 ModelMonitor。若已設定，此 ModelMonitor 及其所有子資源都將由此金鑰保護。
`createTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 ModelMonitor 建立的時間戳記。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的位移也接受。範例："2014-10-02T15:01:23Z"、"2014-10-02T15:01:23.045123456Z" 或 "2014-10-02T15:01:23+05:30"。
`updateTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 ModelMonitor 最近一次更新的時間戳記。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的位移也接受。範例："2014-10-02T15:01:23Z"、"2014-10-02T15:01:23.045123456Z" 或 "2014-10-02T15:01:23+05:30"。
`satisfiesPzs` `boolean` 僅供輸出。保留供日後使用。
`satisfiesPzi` `boolean` 僅供輸出。保留供日後使用。
`default_objective` `Union type` 選填。預設監控目標，可在 ModelMonitoringJob 目標規格中覆寫。以下為互斥欄位清單。在回應中，最多只會設定其中一個欄位：`tabularObjective` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/TabularObjective`)`` 選填。預設表格式模型監控目標。
互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { "name": string, "displayName": string, "modelMonitoringTarget": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelMonitors#ModelMonitoringTarget`) }, "trainingDataset": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelMonitoringInput`) }, "notificationSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelMonitoringNotificationSpec`) }, "outputSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelMonitoringOutputSpec`) }, "explanationSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExplanationSpec`) }, "modelMonitoringSchema": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelMonitors#ModelMonitoringSchema`) }, "encryptionSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/EncryptionSpec`) }, "createTime": string, "updateTime": string, "satisfiesPzs": boolean, "satisfiesPzi": boolean, // default_objective "tabularObjective": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/TabularObjective`) } // Union type } ``` |

## ModelMonitoringTarget

監控目標是指接受分析的實體。例如 Agent Platform 模型版本。
欄位 `source` `Union type` 以下為互斥欄位清單。在回應中，最多只會設定其中一個欄位：`vertexModel` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelMonitors#VertexModelSource`)`` Agent Platform 模型登錄中的模型。
互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { // source "vertexModel": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelMonitors#VertexModelSource`) } // Union type } ``` |

## VertexModelSource

Agent Platform 模型登錄中的模型。
欄位 `model` `string` 模型資源名稱。格式：projects/{project}/locations/{location}/models/{model}.
`modelVersionId` `string` 模型版本 ID。

| JSON 表示法 |
|---|
| ``` { "model": string, "modelVersionId": string } ``` |

## ModelMonitoringSchema

模型監控結構定義。
欄位 `featureFields[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelMonitors#FieldSchema`)`` 模型的特徵名稱。Agent Platform 會嘗試依照下列方式，從您的資料集中比對特徵：\* 針對「csv」檔案，必須提供標頭名稱，當標頭名稱與特徵名稱一致時，我們會擷取對應的特徵值。\* 針對「jsonl」檔案，若索引鍵名稱與特徵名稱相符，我們會擷取對應的特徵值。注意：不支援巢狀特徵，請確保您的特徵已扁平化。請確保特徵值為純量或純量陣列。\* 針對「bigquery」資料集，若資料欄名稱與特徵名稱相符，我們會擷取對應的特徵值。注意：資料欄類型可以是純量或純量陣列。不支援 STRUCT 或 JSON 類型。您可以使用 SQL 查詢，從原始資料表中選取或彙總相關特徵。但請確保查詢結果的「schema」符合我們的要求。\* 針對 Agent Platform 端點請求回應記錄資料表或 Agent Platform 批次預測作業結果。若 `instanceType` 為陣列，請確保 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelMonitors#ModelMonitoringSchema.FIELDS.feature_fields` 中的順序與預測執行個體中的特徵順序一致。我們會依照 \[featureFields\] 中指定的順序，將特徵與陣列進行比對。
`predictionFields[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelMonitors#FieldSchema`)`` 模型的預測輸出名稱。要求與 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelMonitors#ModelMonitoringSchema.FIELDS.feature_fields` 相同。針對 AutoML Tables，結構定義中呈現的預測輸出名稱為：`predicted_{targetColumn}`，其中 `targetColumn` 是您訓練模型時指定的目標資料欄。針對預測輸出偏移分析：\* AutoML 分類：將分析 argmax 標籤的分佈。\* AutoML 迴歸：將分析值的分佈。
`groundTruthFields[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelMonitors#FieldSchema`)`` 模型的目標／真實值名稱。

| JSON 表示法 |
|---|
| ``` { "featureFields": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelMonitors#FieldSchema`) } ], "predictionFields": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelMonitors#FieldSchema`) } ], "groundTruthFields": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelMonitors#FieldSchema`) } ] } ``` |

## FieldSchema

結構定義欄位定義。
欄位 `name` `string` 欄位名稱。
`dataType` `string` 支援的資料類型有：`float` `integer` `boolean` `string` `categorical`
`repeated` `boolean` 說明結構定義欄位是否為指定資料類型的陣列。

| JSON 表示法 |
|---|
| ``` { "name": string, "dataType": string, "repeated": boolean } ``` |

| ## 方法 ||
|---|---|
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelMonitors/create` | 建立 ModelMonitor。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelMonitors/delete` | 刪除 ModelMonitor。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelMonitors/get` | 取得 ModelMonitor。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelMonitors/list` | 列出指定位置中的 ModelMonitor。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelMonitors/patch` | 更新 ModelMonitor。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelMonitors/searchModelMonitoringAlerts` | 傳回模型監控快訊。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelMonitors/searchModelMonitoringStats` | 搜尋在指定時間範圍內產生的模型監控統計資料。 |
