---
title: "方法：projects.locations.instances.updateMetadataItems"
original_title: "Method: projects.locations.instances.updateMetadataItems"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances/updateMetadataItems"
lastmod: "2026-10-05T21:31:03+00:00"
---

為執行個體新增／更新中繼資料項目。

### HTTP 請求

`PATCH https://notebooks.googleapis.com/v1/{name}:updateMetadataItems`

### 路徑參數

| 參數 ||
|---|---|
| `name` | `string` 必填。格式：`projects/{projectId}/locations/{location}/instances/{instanceId}` 在指定的資源 `name` 上，授權需要下列 [IAM](https://cloud.google.com/iam/docs/) 權限： - `notebooks.instances.updateConfig` |

### 請求主體

請求主體包含具有下列結構的資料：

| JSON 表示法 |
|---|
| ``` { "items": { string: string, ... } } ``` |

| 欄位 ||
|---|---|
| `items` | `map (key: string, value: string)` 要為執行個體新增／更新的中繼資料項目。一個包含 `"key": value` 配對清單的物件。範例：`{ "name": "wrench", "mass": "1.3kg", "count": "3" }`。 |

### 回應主體

新增／變更執行個體中繼資料項目的回應。

若成功，回應主體包含的資料結構如下：

| JSON 表示法 |
|---|
| ``` { "items": { string: string, ... } } ``` |

| 欄位 ||
|---|---|
| `items` | `map (key: string, value: string)` 已新增／更新至中繼資料的項目對應。一個包含 `"key": value` 配對清單的物件。範例：`{ "name": "wrench", "mass": "1.3kg", "count": "3" }`。 |

### 授權範圍

需要下列其中一個 OAuth 範圍：

- `https://www.googleapis.com/auth/cloud-platform`
- `
  https://www.googleapis.com/auth/notebooks`

詳情請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication#authorization-gcp)。
