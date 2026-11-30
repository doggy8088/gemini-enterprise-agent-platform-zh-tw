---
title: "REST 資源：projects.locations.dataStores"
original_title: "REST Resource: projects.locations.dataStores"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.dataStores"
lastmod: "2026-11-11T17:59:19+00:00"
---

## Resource: DataStore

說明 DataStore 物件的訊息。DataStore 直接由 Project 擁有，保存一組相關的 Documents，這些 Documents 共用單一且不可變的 DocumentType，以及用於處理它們的設定。匯入的 Documents 會被切分為區段、進行嵌入，並儲存在 DataStore 的後端 Collection 中（見 `collectionName`）。

| JSON representation |
|---|
| ``` { "name": string, "displayName": string, "description": string, "createTime": string, "updateTime": string, "labels": { string: string, ... }, "documentType": enum (`DocumentType`), "processingConfig": { object (`ProcessingConfig`) }, "state": enum (`State`), "collectionName": string, "documentMetadataSchema": { object (`DocumentMetadataSchema`) } } ``` |

| Fields ||
|---|---|
| `name` | `string` 識別碼。DataStore 的完整資源名稱。格式：`projects/{project}/locations/{location}/dataStores/{dataStoreId}` |
| `displayName` | `string` 選填。使用者指定的 DataStore 顯示名稱。 |
| `description` | `string` 選填。使用者指定的 DataStore 說明。 |
| `createTime` | ``string (`Timestamp` format)`` 僅供輸出。建立時間戳記，採用 RFC 3339 格式，產生的輸出永遠會正規化為 Z 格式，並使用 0、3、6 或 9 位小數位數。也接受「Z」以外的偏移值。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。 |
| `updateTime` | ``string (`Timestamp` format)`` 僅供輸出。更新時間戳記，採用 RFC 3339 格式，產生的輸出永遠會正規化為 Z 格式，並使用 0、3、6 或 9 位小數位數。也接受「Z」以外的偏移值。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。 |
| `labels` | `map (key: string, value: string)` 選填。以鍵值配對形式表示的標籤。包含一組 `"key": value` 配對清單的物件。範例：`{ "name": "wrench", "mass": "1.3kg", "count": "3" }`。 |
| `documentType` | ``enum (`DocumentType`)`` 必填。不可變更。此 DataStore 中所有 Documents 的不可變內容類型。 |
| `processingConfig` | ``object (`ProcessingConfig`)`` 選填。控管此 DataStore 中的 Documents 如何擷取（剖析、切分與嵌入）的設定。可用 dataStores.patch 變更。變更僅適用於其後處理的 Documents：已在 DataStore 中的 Documents 會保留既有區段，且重新匯入未變更的檔案不會重新處理該檔案。 |
| `state` | ``enum (`State`)`` 僅供輸出。DataStore 的狀態。 |
| `collectionName` | `string` 僅供輸出。作為此 DataStore 後端的 Collection 資源名稱，格式為 `projects/{project}/locations/{location}/collections/{collectionId}`。`collectionId` 為 `google-{dataStoreId}`；若該名稱會超過 63 個字元，則為 `google-` 後接 DataStore ID 的雜湊值。後端 Collection 建立完成後才會填入。 |
| `documentMetadataSchema` | ``object (`DocumentMetadataSchema`)`` 選填。此 DataStore 中 Documents 的使用者自訂中繼資料結構定義。此結構定義會依據 [JSON Schema Draft 7](https://json-schema.org/draft-07/schema) 進行驗證。日後可用 dataStores.patch 新增屬性來擴充此結構定義；既有屬性無法移除或變更。 |

## DocumentType

DataStore 中 Documents 的內容類型。DataStore 中的所有 Documents 共用單一且不可變的 DocumentType。

| Enums ||
|---|---|
| `DOCUMENT_TYPE_UNSPECIFIED` | 預設值，未指定文件類型。 |
| `UNSTRUCTURED` | 文字文件：PDF、HTML、純文字、Markdown、JSON、XML、Word、PowerPoint 與 Excel 檔案，可選擇性附帶中繼資料。 |
| `VIDEO` | 影片文件，可選擇性附帶中繼資料。 |

## ProcessingConfig

ProcessingConfig 控管 DataStore 中的 Documents 如何剖析、切分與嵌入。

| JSON representation |
|---|
| ``` { "videoProcessingConfig": { object (`VideoProcessingConfig`) }, "unstructuredProcessingConfig": { object (`UnstructuredProcessingConfig`) } } ``` |

| Fields ||
|---|---|
| `videoProcessingConfig` | ``object (`VideoProcessingConfig`)`` 選填。影片擷取管線的設定。當 DataStore 的 `documentType` 為 `VIDEO` 時適用。若 `VIDEO` DataStore 未設定此項，管線預設採固定視窗切分、視窗大小為 30 秒，且在逐區段產生嵌入時停用音訊。 |
| `unstructuredProcessingConfig` | ``object (`UnstructuredProcessingConfig`)`` 選填。非結構化文件擷取管線的設定。當 DataStore 的 `documentType` 為 `UNSTRUCTURED` 時適用。若 `UNSTRUCTURED` DataStore 未設定此項，管線預設採區塊切分、`chunkSize` 為 500、數位剖析，且逐區段僅以文字產生嵌入。 |

## VideoProcessingConfig

設定套用至匯入此 DataStore 之 Documents 的影片擷取管線。切分與嵌入設定可各自獨立演進，同時仍歸組於此訊息中。

所有子設定皆為選填。任何省略的子設定都會回退至該欄位所記載的平台預設值。

| JSON representation |
|---|
| ``` { "segmentationConfig": { object (`VideoSegmentationConfig`) }, "embeddingConfig": { object (`VideoEmbeddingGenerationConfig`) } } ``` |

| Fields ||
|---|---|
| `segmentationConfig` | ``object (`VideoSegmentationConfig`)`` 選填。控管影片在嵌入前如何切分為區段。若未設定，預設採固定視窗切分、視窗為 30 秒。若有設定，必須設定某種切分模式（例如 `fixedWindowConfig`）；空白設定會被拒絕。 |
| `embeddingConfig` | ``object (`VideoEmbeddingGenerationConfig`)`` 選填。控管逐區段多模態嵌入的產生方式。 |

## VideoSegmentationConfig

設定影片在嵌入前如何拆解為區段。

| JSON representation |
|---|
| ``` { // The following is a list of mutually exclusive fields. At most one of the // fields will be set in a response: "fixedWindowConfig": { object (`FixedWindowConfig`) } // End of mutually exclusive fields. } ``` |

| Fields ||
|---|---|
| 必填。必須恰好選擇一種切分模式。如此隔離設定，可避免使用者設定不適用於所選模式的欄位。以下為互斥欄位清單。回應中最多只會設定其中一個欄位： ||
| `fixedWindowConfig` | ``object (`FixedWindowConfig`)`` 固定視窗（確定性）切分。 |
| End of mutually exclusive fields. ||

## FixedWindowConfig

設定固定視窗切分。區段以確定性、不重疊的視窗產生，每個視窗長度為 `segmentDuration`。

| JSON representation |
|---|
| ``` { "segmentDuration": string } ``` |

| Fields ||
|---|---|
| `segmentDuration` | ``string (`Duration` format)`` 選填。指定每個輸出區段的固定視窗大小。若未設定，預設為 30 秒。明確設定時，必須大於 5 秒且小於或等於 80 秒。以秒為單位的時長，最多九位小數位數，並以 '`s`' 結尾。範例：`"3.5s"`。 |

## VideoEmbeddingGenerationConfig

設定如何為影片模態產生逐區段多模態嵌入。

| JSON representation |
|---|
| ``` { "audioMode": enum (`AudioMode`) } ``` |

| Fields ||
|---|---|
| `audioMode` | ``enum (`AudioMode`)`` 選填。控管音軌是否納入嵌入。預設為 DISABLED。 |

## AudioMode

指定在產生逐區段嵌入時，應如何處理來源影片的音軌。

此列舉已凍結；預期不會新增值。

| Enums ||
|---|---|
| `AUDIO_MODE_UNSPECIFIED` | 未指定。視為 DISABLED。 |
| `ENABLED` | 將音軌與視訊畫面一併多工合入多模態嵌入。對於依賴口語內容或環境聲音的查詢（例如對話主導的新聞、體育評論），可提升召回率，代價是嵌入請求的 token 大小較大。 |
| `DISABLED` | 捨棄音軌，僅以視覺畫面產生嵌入。預設值。 |

## UnstructuredProcessingConfig

套用至匯入此 DataStore 之 Documents 的非結構化文件擷取管線設定。切分與剖析設定可各自獨立演進，同時仍歸組於此訊息中。

所有子設定皆為選填；任何省略的子設定都會回退至該欄位所記載的平台預設值。

| JSON representation |
|---|
| ``` { "segmentationConfig": { object (`UnstructuredSegmentationConfig`) }, "parsingConfig": { object (`UnstructuredParsingConfig`) }, "embeddingConfig": { object (`UnstructuredEmbeddingConfig`) } } ``` |

| Fields ||
|---|---|
| `segmentationConfig` | ``object (`UnstructuredSegmentationConfig`)`` 選填。控管非結構化文件在嵌入前如何切分為區段。若未設定，預設採區塊切分、`chunkSize` 為 500。若有設定，必須恰好設定 `chunkSegmentationConfig` 或 `pageSegmentationConfig` 其中之一；空白設定會被拒絕。 |
| `parsingConfig` | ``object (`UnstructuredParsingConfig`)`` 選填。剖析設定，套用至非結構化文件剖析的所有檔案類型。純文字（`.txt`）、JSON（`.json`）與 XML（`.xml`）檔案一律以數位方式剖析。Markdown（`.md`）檔案僅支援數位剖析：搭配 `layoutParsingConfig` 時將無法匯入。若未設定，預設採數位（原生文字擷取）剖析。若有設定，必須恰好設定 `digitalParsingConfig` 或 `layoutParsingConfig` 其中之一；空白設定會被拒絕。 |
| `embeddingConfig` | ``object (`UnstructuredEmbeddingConfig`)`` 選填。控管逐區段嵌入的產生方式。 |

## UnstructuredSegmentationConfig

設定非結構化文件在嵌入前如何拆解為區段。

| JSON representation |
|---|
| ``` { // The following is a list of mutually exclusive fields. At most one of the // fields will be set in a response: "chunkSegmentationConfig": { object (`ChunkSegmentationConfig`) }, "pageSegmentationConfig": { object (`PageSegmentationConfig`) } // End of mutually exclusive fields. } ``` |

| Fields ||
|---|---|
| 必填。必須恰好選擇一種切分模式。如此隔離設定，可避免使用者設定不適用於所選模式的欄位。以下為互斥欄位清單。回應中最多只會設定其中一個欄位： ||
| `chunkSegmentationConfig` | ``object (`ChunkSegmentationConfig`)`` 區塊層級切分。 |
| `pageSegmentationConfig` | ``object (`PageSegmentationConfig`)`` 頁面層級切分。 |
| End of mutually exclusive fields. ||

## ChunkSegmentationConfig

非結構化文件的區塊切分設定。區段以語意區塊（例如依段落）產生。

| JSON representation |
|---|
| ``` { "chunkSize": integer, "includeAncestorHeadings": boolean } ``` |

| Fields ||
|---|---|
| `chunkSize` | `integer` 選填。每個區塊的 token 大小上限。支援值：100-500（含）。若未設定，預設為 500。 |
| `includeAncestorHeadings` | `boolean` 選填。每個區塊是否也包含其所屬章節的標題，讓取自章節中段的區塊仍保有脈絡。標題僅能透過版面剖析（`layoutParsingConfig`）偵測。採用數位剖析時，以及對純文字、JSON 與 XML 檔案，此設定不具任何效果。若未設定，預設為 false。 |

## PageSegmentationConfig

此類型沒有欄位。
非結構化文件的頁面切分設定。區段以頁面為單位產生。

請搭配數位剖析使用。搭配 `layoutParsingConfig` 時，檔案將無法匯入；請改用 `chunkSegmentationConfig`。

## UnstructuredParsingConfig

套用至特定類型非結構化文件剖析器的相關設定。

| JSON representation |
|---|
| ``` { // The following is a list of mutually exclusive fields. At most one of the // fields will be set in a response: "digitalParsingConfig": { object (`DigitalParsingConfig`) }, "layoutParsingConfig": { object (`LayoutParsingConfig`) } // End of mutually exclusive fields. } ``` |

| Fields ||
|---|---|
| 必填。必須恰好選擇一種剖析模式。如此隔離設定，可避免使用者設定不適用於所選模式的欄位。以下為互斥欄位清單。回應中最多只會設定其中一個欄位： ||
| `digitalParsingConfig` | ``object (`DigitalParsingConfig`)`` 數位（原生文字擷取）剖析。 |
| `layoutParsingConfig` | ``object (`LayoutParsingConfig`)`` 版面感知剖析。 |
| End of mutually exclusive fields. ||

## DigitalParsingConfig

此類型沒有欄位。
非結構化文件的數位剖析設定。擷取檔案中儲存的文字，不進行 OCR 或版面偵測：僅出現在圖片中的文字不會被擷取，標題與表格也不會被偵測。

## LayoutParsingConfig

此類型沒有欄位。
非結構化文件的版面剖析設定。偵測文件的結構（例如標題與表格），並對 PDF 檔案執行 OCR。`includeAncestorHeadings` 要發揮效果，必須使用此設定。

## UnstructuredEmbeddingConfig

設定如何為非結構化文件模態產生逐區段嵌入。

| JSON representation |
|---|
| ``` { "mode": enum (`EmbeddingMode`) } ``` |

| Fields ||
|---|---|
| `mode` | ``enum (`EmbeddingMode`)`` 選填。控管區段的嵌入以何者計算。預設為 `TEXT`。 |

## EmbeddingMode

區段的嵌入以何者計算。

| Enums ||
|---|---|
| `EMBEDDING_MODE_UNSPECIFIED` | 未指定。視為 TEXT。 |
| `TEXT` | 僅文字。從文件擷取出的圖片不納入嵌入。預設值。 |

## State

DataStore 的狀態。

| Enums ||
|---|---|
| `STATE_UNSPECIFIED` | 預設值。省略狀態時使用此值。 |
| `CREATING` | DataStore 正在建立中。 |
| `ACTIVE` | DataStore 已可使用。 |
| `DELETING` | DataStore 正在刪除中。 |

## DocumentMetadataSchema

DataStore 中 Documents 的使用者自訂中繼資料結構定義。

| JSON representation |
|---|
| ``` { "schema": { object } } ``` |

| Fields ||
|---|---|
| `schema` | ``object (`Struct` format)`` 選填。Document 中繼資料的 JSON 結構定義。此結構定義會依據 [JSON Schema Draft 7](https://json-schema.org/draft-07/schema) 進行驗證。屬性名稱只能包含字母、數字、`_` 與 `-`，且不得以 `google`（不分大小寫）開頭；此前置字串為保留字。`properties` 內不支援 `additionalProperties` 關鍵字。 |

| ## Methods ||
|---|---|
| ### `create` | 在指定專案與位置中建立新的 DataStore。 |
| ### `delete` | 刪除單一 DataStore。 |
| ### `get` | 取得單一 DataStore 的詳細資料。 |
| ### `importDocuments` | 啟動長時間執行作業，將 Documents 匯入 DataStore。 |
| ### `list` | 列出指定專案與位置中的 DataStores。 |
| ### `patch` | 更新單一 DataStore 的參數。 |
| ### `purgeDocuments` | 啟動長時間執行作業，從 DataStore 清除 Documents。 |
