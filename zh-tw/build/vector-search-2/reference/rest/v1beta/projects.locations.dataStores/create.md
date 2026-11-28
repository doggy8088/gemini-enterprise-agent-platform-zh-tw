---
title: "方法：projects.locations.dataStores.create"
original_title: "Method: projects.locations.dataStores.create"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.dataStores/create"
lastmod: "2026-10-27T03:41:42+00:00"
---

* [首頁](https://docs.cloud.google.com/)
* [文件](https://docs.cloud.google.com/docs)
* [AI 和 ML](https://docs.cloud.google.com/docs/ai-ml)
* [Gemini Enterprise Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform)
* [API 參考資料](https://docs.cloud.google.com/gemini-enterprise-agent-platform/apis)

提供意見回饋

# 方法：projects.locations.dataStores.create



在指定的專案和位置中建立新的 DataStore。

DataStore 的後端 Collection（見 `DataStore.collection_name`）會隨之建立。如果已有相同 ID 的 Collection，請求會以 `FAILED_PRECONDITION` 失敗，例如先前刪除同 ID 的 DataStore 時未設定 `backingCollectionDeleted` 而保留下來的 Collection。

### HTTP 請求

`POST https://vectorsearch.googleapis.com/v1beta/{parent}/dataStores`

### 路徑參數

| Parameters | |
| --- | --- |
| `parent` | `string`  必填。parent 的值。 |

### 查詢參數

| Parameters | |
| --- | --- |
| `dataStoreId` | `string`  必填。要建立的 DataStore 的 ID。此 id 的長度必須為 1 到 63 個字元，且符合 [RFC1035](https://www.ietf.org/rfc/rfc1035.txt)。具體而言，其長度必須為 1 到 63 個字元，並符合正規表示式 `[a-z](?:[-a-z0-9]{0,61}[a-z0-9])?`。 |
| `requestId` | `string`  選填。選填的請求 ID，用於識別請求。請指定不重複的請求 ID，這樣當您必須重試請求時，若請求已完成，伺服器就能知道要忽略該請求。伺服器會保證自首次請求起至少 60 分鐘內有效。  例如，假設您提出初始請求，但請求逾時。如果您以相同的請求 ID 再次提出請求，伺服器可以檢查是否已收到具有相同請求 ID 的原始操作，若已收到，便會忽略第二次請求。如此可避免用戶端意外建立重複的承諾。  請求 ID 必須是有效的 UUID，但全零 UUID 不受支援（00000000-0000-0000-0000-000000000000）。 |

### 請求主體

請求主體包含一個 `DataStore` 執行個體。

### 回應主體

若成功，回應主體包含一個新建立的 `Operation` 執行個體。

### 授權範圍

需要下列其中一個 OAuth 範圍：

* `https://www.googleapis.com/auth/cloud-platform`
* `https://www.googleapis.com/auth/vectorsearch`

如需更多資訊，請參閱[驗證總覽](/docs/authentication#authorization-gcp)。




提供意見回饋
