---
title: "方法：projects.locations.dataStores.patch"
original_title: "Method: projects.locations.dataStores.patch"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.dataStores/patch"
lastmod: "2026-10-27T03:34:54+00:00"
---

* [首頁](https://docs.cloud.google.com/)
* [文件](https://docs.cloud.google.com/docs)
* [AI and ML](https://docs.cloud.google.com/docs/ai-ml)
* [Gemini Enterprise Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform)
* [API 參考](https://docs.cloud.google.com/gemini-enterprise-agent-platform/apis)

提供意見回饋

# 方法：projects.locations.dataStores.patch

更新單一 DataStore 的參數。

`dataStores.patch`、`dataStores.importDocuments` 與 `dataStores.purgeDocuments` 在每個 DataStore 上一次只能執行一個。當一個作業執行時，可以再有一個等待；其後的任何請求都會以 `ABORTED` 失敗，直到執行中的作業完成為止。

### HTTP 請求

`PATCH https://vectorsearch.googleapis.com/v1beta/{dataStore.name}`

### 路徑參數

| 參數 | |
| --- | --- |
| `dataStore.name` | `string`  識別碼。DataStore 的完整資源名稱。  格式：`projects/{project}/locations/{location}/dataStores/{dataStoreId}` |

### 查詢參數

| 參數 | |
| --- | --- |
| `updateMask` | `string (FieldMask format)`  選填。欄位遮罩用來指定更新時要覆寫 DataStore 資源中的哪些欄位。updateMask 中指定的欄位是相對於資源，而非完整請求。欄位若列在遮罩中，便會被覆寫。指向訊息的路徑會取代整個訊息：請求中省略的子欄位會被清除，且在 `processingConfig` 底下會重設回預設值。  若使用者未提供遮罩，請求中設為非預設值的所有欄位都會被覆寫。以空白方式傳送的訊息（例如 `layoutParsingConfig: {}`）與設為預設值的欄位（例如 `false`）不會被套用；請改為在遮罩中指定它們。  以下欄位支援更新：`displayName`、`description`、`labels`、`processingConfig` 與 `documentMetadataSchema`。`documentMetadataSchema` 必須整體更新（遮罩路徑為 `documentMetadataSchema`），且只能新增屬性：既有屬性無法移除或變更。  若 updateMask 中提供 `*`，將執行完整取代。  這是以逗號分隔的欄位完整名稱清單。範例：`"user.displayName,photo"`。 |
| `requestId` | `string`  選填。用來識別請求的選填請求 ID。請指定唯一的請求 ID，如此一來，若您必須重試請求，伺服器就能知道：若該請求已經完成，應忽略本次請求。伺服器保證自首次請求起至少 60 分鐘內有效。  例如，假設您發出初始請求後發生逾時，若您以相同的請求 ID 再次發出請求，伺服器可以檢查是否已收到具有相同請求 ID 的原始作業，若已收到，便會忽略第二次請求。這可防止用戶端意外建立重複的承諾。  請求 ID 必須是有效的 UUID，但不支援全零 UUID（00000000-0000-0000-0000-000000000000）。 |

### 請求主體

請求主體包含 `DataStore` 的執行個體。

### 回應主體

若成功，回應主體包含 `Operation` 的執行個體。

### 授權範圍

需要以下其中一個 OAuth 範圍：

* `https://www.googleapis.com/auth/cloud-platform`
* `https://www.googleapis.com/auth/vectorsearch`

詳情請參閱[驗證總覽](/docs/authentication#authorization-gcp)。
