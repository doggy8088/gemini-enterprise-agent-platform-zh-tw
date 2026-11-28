---
title: "方法：projects.locations.dataStores.delete"
original_title: "Method: projects.locations.dataStores.delete"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.dataStores/delete"
lastmod: "2026-10-27T03:41:46+00:00"
---

* [首頁](https://docs.cloud.google.com/)
* [文件](https://docs.cloud.google.com/docs)
* [AI and ML](https://docs.cloud.google.com/docs/ai-ml)
* [Gemini Enterprise Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform)
* [API 參考](https://docs.cloud.google.com/gemini-enterprise-agent-platform/apis)

提供意見回饋

# 方法：projects.locations.dataStores.delete

刪除單一 DataStore。

### HTTP 請求

`DELETE https://vectorsearch.googleapis.com/v1beta/{name}`

### 路徑參數

| 參數 | |
| --- | --- |
| `name` | `string`  必填。資源的名稱 |

### 查詢參數

| 參數 | |
| --- | --- |
| `requestId` | `string`  選填。用來識別請求的選填請求 ID。請指定唯一的請求 ID，如此一來，若您必須重試請求，伺服器就能知道：若該請求已經完成，應忽略本次請求。伺服器保證在首次請求後至少 60 分鐘內有效。  例如，假設您發出初始請求後發生逾時，若您以相同的請求 ID 再次發出請求，伺服器可以檢查是否已收到具有相同請求 ID 的原始作業，若已收到，便會忽略第二次請求。這可防止用戶端意外建立重複的承諾。  請求 ID 必須是有效的 UUID，但不支援全零 UUID（00000000-0000-0000-0000-000000000000）。 |
| `force` | `boolean`  選填。若設為 true，此 DataStore 的所有 Document 也會一併刪除。（否則，僅當 DataStore 沒有任何 Document 時，請求才會成功。） |
| `backingCollectionDeleted` | `boolean`  選填。若設為 true，DataStore 自動建立的備份 Collection 會隨 DataStore 一併拆除，並強制刪除其 DataObject 與 Index。預設為 false，保留 Collection，使其 DataObject 能繼續提供服務。保留的 Collection 存在期間，無法再次建立具有相同 ID 的 DataStore。 |

### 請求主體

請求主體必須為空白。

### 回應主體

若成功，回應主體包含 `Operation` 的執行個體。

### 授權範圍

需要以下其中一個 OAuth 範圍：

* `https://www.googleapis.com/auth/cloud-platform`
* `https://www.googleapis.com/auth/vectorsearch`

詳情請參閱[驗證總覽](/docs/authentication#authorization-gcp)。
