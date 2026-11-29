---
title: "方法：projects.locations.instances.checkUpgradability"
original_title: "Method: projects.locations.instances.checkUpgradability"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances/checkUpgradability"
lastmod: "2026-10-05T21:23:09+00:00"
---

檢查 notebook 執行個體是否可升級。

### HTTP 請求

`GET https://notebooks.googleapis.com/v2/{notebookInstance}:checkUpgradability`

### 路徑參數

| 參數 ||
|---|---|
| `notebookInstance` | `string` 必填。格式：`projects/{projectId}/locations/{location}/instances/{instanceId}` 針對指定的資源 `notebookInstance`，授權需要下列 [IAM](https://cloud.google.com/iam/docs/) 權限： - `notebooks.instances.checkUpgradability` |

### 請求主體

請求主體必須為空白。

### 回應主體

檢查 notebook 執行個體是否可升級的回應。

若成功，回應主體將包含以下結構的資料：

| JSON 表示法 |
|---|
| ``` { "upgradeable": boolean, "upgradeVersion": string, "upgradeInfo": string, "upgradeImage": string } ``` |

| 欄位 ||
|---|---|
| `upgradeable` | `boolean` 執行個體是否可升級。 |
| `upgradeVersion` | `string` 呼叫升級端點時，此執行個體將升級到的版本。只有在 upgradeable 欄位為 true 時，才會填入此欄位。 |
| `upgradeInfo` | `string` 關於升級的其他資訊。 |
| `upgradeImage` | `string` 呼叫升級端點時，此執行個體將升級到的新映像檔 self link。只有在 upgradeable 欄位為 true 時，才會填入此欄位。 |

### 授權範圍

需要下列其中一個 OAuth 範圍：

- `https://www.googleapis.com/auth/cloud-platform`
- `
  https://www.googleapis.com/auth/notebooks`

詳情請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication#authorization-gcp)。
