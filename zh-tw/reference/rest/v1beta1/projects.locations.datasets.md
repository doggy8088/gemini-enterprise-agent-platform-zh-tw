---
title: "REST 資源：projects.locations.datasets"
original_title: "REST Resource: projects.locations.datasets"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.datasets"
lastmod: "2026-06-09T17:57:15+00:00"
---

# REST 資源：projects.locations.datasets

## 資源：Dataset

DataItems 及其 Annotation 的集合。
欄位 `name` `string` 僅供輸出。識別碼。Dataset 的資源名稱。格式：`projects/{project}/locations/{location}/datasets/{dataset}`
`displayName` `string` 必填。使用者定義的 Dataset 名稱。名稱最長可為 128 個字元，可由任何 UTF-8 字元組成。
`description` `string` Dataset 的說明。
`metadataSchemaUri` `string` 必填。指向儲存在 Google Cloud Storage 上的 YAML 檔案，說明關於 Dataset 的其他資訊。結構描述定義為 OpenAPI 3.0.2 Schema Object。可在此使用的結構描述檔案位於 gs://google-cloud-aiplatform/schema/dataset/metadata/。
`metadata` ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` 必填。關於 Dataset 的其他資訊。
`dataItemCount` `string (https://developers.google.com/discovery/v1/type-format format)` 僅供輸出。此 Dataset 中的 DataItems 數量。僅適用於非結構化 Dataset。
`createTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 Dataset 建立的時間。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的位移也接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`updateTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 Dataset 最近一次更新的時間。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的位移也接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`etag` `string` 用於執行一致的讀取-修改-寫入更新。若未設定，則會執行盲目「overwrite」更新。
`labels` `map (key: string, value: string)` 用於組織 Datasets 的使用者定義中繼資料標籤。

標籤鍵與值不得超過 64 個字元（Unicode 碼位），只能包含小寫字母、數字字元、底線與連字號。允許國際字元。一個 Dataset 最多可關聯 64 個使用者標籤（系統標籤除外）。

如需更多資訊與標籤範例，請參閱 <https://goo.gl/xmQnxf>。系統保留的標籤鍵會以 "aiplatform.googleapis.com/" 為前綴，且不可變更。每個 Dataset 都有下列系統標籤：

- "aiplatform.googleapis.com/dataset_metadata_schema"：僅供輸出，其值為 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.datasets#Dataset.FIELDS.metadata_schema_uri` 的標題。
`savedQueries[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.datasets#SavedQuery`)`` 屬於此 Dataset 的所有 SavedQueries 都會在 List/Get Dataset 回應中傳回。除了 UI 案例之外，不會填入 annotationSpecs 欄位，UI 案例只會使用 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.datasets#SavedQuery.FIELDS.annotation_spec_count`。在 datasets.create 請求中，若設定此欄位，會同時建立一個 SavedQuery，在 CreateDatasetRequest 中最多可設定一個 SavedQuery。SavedQuery 不應包含任何 AnnotationSpec。
`encryptionSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/EncryptionSpec`)`` Dataset 的客戶自管加密金鑰規格。若設定此項目，此 Dataset 及其所有子資源都將由這個金鑰保護。
`metadataArtifact` `string` 僅供輸出。建立 Dataset 時在 MetadataStore 中建立的 Artifact 資源名稱。Artifact 資源名稱的格式為 `projects/{project}/locations/{location}/metadataStores/{metadataStore}/artifacts/{artifact}`。
`modelReference` `string` 選填。dataset 最後使用的公開基礎模型的參照。僅針對提示詞 dataset 設定。
`satisfiesPzs` `boolean` 僅供輸出。保留供日後使用。
`satisfiesPzi` `boolean` 僅供輸出。保留供日後使用。

| JSON 表示法 |
|---|
| ``` { "name": string, "displayName": string, "description": string, "metadataSchemaUri": string, "metadata": value, "dataItemCount": string, "createTime": string, "updateTime": string, "etag": string, "labels": { string: string, ... }, "savedQueries": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.datasets#SavedQuery`) } ], "encryptionSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/EncryptionSpec`) }, "metadataArtifact": string, "modelReference": string, "satisfiesPzs": boolean, "satisfiesPzi": boolean } ``` |

## SavedQuery

SavedQuery 是 dataset 的檢視。它會依問題類型與篩選器，參照一部分的 annotation。
欄位 `name` `string` 僅供輸出。SavedQuery 的資源名稱。
`displayName` `string` 必填。使用者定義的 SavedQuery 名稱。名稱最長可為 128 個字元，可由任何 UTF-8 字元組成。
`metadata` ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` 關於 SavedQuery 的一些其他資訊。
`createTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 SavedQuery 建立的時間。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的位移也接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`updateTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。SavedQuery 最近一次更新的時間。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的位移也接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`annotationFilter` `string` 僅供輸出。針對 dataset 中 Annotation 的篩選器。
`problemType` `string` 必填。SavedQuery 的問題類型。允許的值：

- IMAGE_CLASSIFICATION_SINGLE_LABEL
- IMAGE_CLASSIFICATION_MULTI_LABEL
- IMAGE_BOUNDING_POLY
- IMAGE_BOUNDING_BOX
- TEXT_CLASSIFICATION_SINGLE_LABEL
- TEXT_CLASSIFICATION_MULTI_LABEL
- TEXT_EXTRACTION
- TEXT_SENTIMENT
- VIDEO_CLASSIFICATION
- VIDEO_OBJECT_TRACKING
`annotationSpecCount` `integer` 僅供輸出。在 SavedQuery 脈絡中的 AnnotationSpec 數量。
`etag` `string` 用於執行一致的讀取-修改-寫入更新。若未設定，則會執行盲目「overwrite」更新。
`supportAutomlTraining` `boolean` 僅供輸出。屬於此 SavedQuery 的 Annotation 是否可用於 AutoML 訓練。

| JSON 表示法 |
|---|
| ``` { "name": string, "displayName": string, "metadata": value, "createTime": string, "updateTime": string, "annotationFilter": string, "problemType": string, "annotationSpecCount": integer, "etag": string, "supportAutomlTraining": boolean } ``` |

| ## 方法 ||
|---|---|
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.datasets/assemble` | 彙整多模態 dataset 的每一列，並將結果寫入 BigQuery 資料表。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.datasets/assess` | 針對特定使用案例，評估 dataset 的狀態或有效性。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.datasets/create` | 建立 Dataset。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.datasets/delete` | 刪除 Dataset。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.datasets/export` | 從 Dataset 匯出資料。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.datasets/get` | 取得 Dataset。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.datasets/import` | 將資料匯入 Dataset。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.datasets/list` | 列出 Location 中的 Datasets。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.datasets/patch` | 更新 Dataset。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.datasets/searchDataItems` | 在 Dataset 中搜尋 DataItems。 |
