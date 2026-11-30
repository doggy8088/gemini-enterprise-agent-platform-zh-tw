---
title: "方法：datasets.assemble"
original_title: "Method: datasets.assemble"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.datasets/assemble"
lastmod: "2026-06-09T17:56:22+00:00"
---

# 方法：datasets.assemble

**完整名稱**：projects.locations.datasets.assemble

將多模態資料集的每一列組裝起來，並將結果寫入 BigQuery 資料表。

### 端點

post `https://{service-endpoint}/v1beta1/{name}:assemble`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`name` `string` 必填。Dataset 資源的名稱（僅用於多模態資料集）。格式：`projects/{project}/locations/{location}/datasets/{dataset}`

### 請求主體

請求主體包含具有下列結構的資料：
欄位 `geminiRequestReadConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/GeminiRequestReadConfig`)`` 選填。資料集的讀取設定。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Operation` 的執行個體。
